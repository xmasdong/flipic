import AppKit
import ImageIO
import UniformTypeIdentifiers

/// 拼图照片盒内置「大图选图器」Sheet：
/// 解决 macOS 系统 NSOpenPanel 图标视图锁死 64pt 无法放大的痛点。
/// 支持 100–280pt 自由缩放缩略图、切换目录、多选、空格看大图预览，同时保留「用系统访达打开…」入口。
final class CollagePhotoPickerSheet: NSWindowController, NSCollectionViewDataSource, NSCollectionViewDelegate {
    private static let lastFolderKey = "collage.picker.lastFolder"
    private static let thumbSizeKey = "collage.picker.thumbSize"
    private static let itemID = NSUserInterfaceItemIdentifier("CollagePickerCell")

    private(set) var folderURL: URL?
    private(set) var photos: [URL] = []
    private(set) var selectedURLs: Set<URL> = []
    private let existingInBox: Set<URL>
    private let onConfirm: ([URL]) -> Void
    private let onSystemOpenPanel: () -> Void

    private(set) var thumbSide: CGFloat
    private let folderLabel = NSTextField(labelWithString: "")
    private let countLabel = NSTextField(labelWithString: "")
    private let sizeSlider = NSSlider(value: 168, minValue: 100, maxValue: 280, target: nil, action: nil)
    private let selectAllBtn = NSButton(title: "", target: nil, action: nil)
    private let importBtn = NSButton(title: "", target: nil, action: nil)
    private let emptyLabel = NSTextField(wrappingLabelWithString: "")
    private let scroll = NSScrollView()
    private let grid = CollagePickerGridView()

    // 空格键大图预览叠层
    private let previewOverlay = NSView()
    private let previewImageView = NSImageView()
    private let previewNameLabel = NSTextField(labelWithString: "")
    private var previewedURL: URL?

    private let thumbCache = NSCache<NSString, NSImage>()
    private let decodeQueue: OperationQueue = {
        let q = OperationQueue()
        q.name = "flipic.collage.picker.thumbs"
        q.maxConcurrentOperationCount = 4
        q.qualityOfService = .userInitiated
        return q
    }()
    private var loadGeneration = 0

    init(
        initialFolder: URL?,
        existingInBox: Set<URL>,
        onConfirm: @escaping ([URL]) -> Void,
        onSystemOpenPanel: @escaping () -> Void
    ) {
        self.existingInBox = existingInBox
        self.onConfirm = onConfirm
        self.onSystemOpenPanel = onSystemOpenPanel
        let savedSize = CGFloat(UserDefaults.standard.double(forKey: Self.thumbSizeKey))
        self.thumbSide = savedSize >= 100 && savedSize <= 280 ? savedSize : 168
        self.thumbCache.countLimit = 400

        let win = NSPanel(
            contentRect: NSRect(x: 0, y: 0, width: 960, height: 640),
            styleMask: [.titled, .closable, .resizable],
            backing: .buffered,
            defer: false
        )
        win.title = L10n.t("collage.picker.title", "选择照片导入照片盒")
        win.minSize = NSSize(width: 680, height: 460)
        super.init(window: win)
        buildUI()

        if let folder = Self.resolveInitialFolder(preferred: initialFolder) {
            loadFolder(folder)
        } else {
            updateEmptyState()
        }
    }

    required init?(coder: NSCoder) { fatalError() }

    private static func resolveInitialFolder(preferred: URL?) -> URL? {
        let fm = FileManager.default
        var candidates: [URL] = []
        if let saved = UserDefaults.standard.string(forKey: lastFolderKey), !saved.isEmpty {
            candidates.append(URL(fileURLWithPath: saved))
        }
        if let preferred { candidates.append(preferred) }
        if let pics = fm.urls(for: .picturesDirectory, in: .userDomainMask).first { candidates.append(pics) }
        if let desk = fm.urls(for: .desktopDirectory, in: .userDomainMask).first { candidates.append(desk) }
        for u in candidates {
            var isDir: ObjCBool = false
            if fm.fileExists(atPath: u.path, isDirectory: &isDir), isDir.boolValue, fm.isReadableFile(atPath: u.path) {
                return u
            }
        }
        return nil
    }

    // MARK: - 界面搭建

    private func buildUI() {
        guard let content = window?.contentView else { return }

        // 顶部栏：文件夹名 + 切换文件夹 + 缩略图缩放滑块 + 全选
        let topBar = NSView()
        topBar.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(topBar)

        let folderIcon = NSImageView()
        folderIcon.image = NSImage(systemSymbolName: "folder.fill", accessibilityDescription: nil)?
            .withSymbolConfiguration(.init(pointSize: 14, weight: .medium))
        folderIcon.contentTintColor = .controlAccentColor

        folderLabel.font = .systemFont(ofSize: 13.5, weight: .semibold)
        folderLabel.lineBreakMode = .byTruncatingMiddle
        folderLabel.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)

        countLabel.font = .monospacedDigitSystemFont(ofSize: 11.5, weight: .regular)
        countLabel.textColor = .secondaryLabelColor
        countLabel.setContentHuggingPriority(.required, for: .horizontal)

        let switchBtn = NSButton(title: L10n.t("collage.picker.switchFolder", "切换文件夹…"), target: self, action: #selector(switchFolderClicked))
        switchBtn.bezelStyle = .rounded
        switchBtn.controlSize = .small
        switchBtn.refusesFirstResponder = true

        let smallIcon = NSImageView()
        smallIcon.image = NSImage(systemSymbolName: "photo", accessibilityDescription: nil)?
            .withSymbolConfiguration(.init(pointSize: 10, weight: .regular))
        smallIcon.contentTintColor = .tertiaryLabelColor
        let largeIcon = NSImageView()
        largeIcon.image = NSImage(systemSymbolName: "photo", accessibilityDescription: nil)?
            .withSymbolConfiguration(.init(pointSize: 15, weight: .regular))
        largeIcon.contentTintColor = .tertiaryLabelColor

        sizeSlider.doubleValue = Double(thumbSide)
        sizeSlider.controlSize = .small
        sizeSlider.isContinuous = true
        sizeSlider.target = self
        sizeSlider.action = #selector(sizeSliderChanged)
        sizeSlider.toolTip = L10n.t("collage.picker.sizeTip", "拖动自由放大或缩小照片缩略图")
        sizeSlider.translatesAutoresizingMaskIntoConstraints = false
        sizeSlider.widthAnchor.constraint(equalToConstant: 120).isActive = true

        selectAllBtn.title = L10n.t("collage.picker.selectAll", "全选")
        selectAllBtn.bezelStyle = .rounded
        selectAllBtn.controlSize = .small
        selectAllBtn.target = self
        selectAllBtn.action = #selector(toggleSelectAll)
        selectAllBtn.refusesFirstResponder = true

        let topLeft = NSStackView(views: [folderIcon, folderLabel, countLabel, switchBtn])
        topLeft.orientation = .horizontal
        topLeft.alignment = .centerY
        topLeft.spacing = 7
        topLeft.translatesAutoresizingMaskIntoConstraints = false

        let topRight = NSStackView(views: [smallIcon, sizeSlider, largeIcon, selectAllBtn])
        topRight.orientation = .horizontal
        topRight.alignment = .centerY
        topRight.spacing = 6
        topRight.translatesAutoresizingMaskIntoConstraints = false

        topBar.addSubview(topLeft)
        topBar.addSubview(topRight)

        let topSep = NSBox()
        topSep.boxType = .separator
        topSep.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(topSep)

        // 中部大图网格
        let layout = NSCollectionViewFlowLayout()
        layout.minimumInteritemSpacing = 12
        layout.minimumLineSpacing = 12
        layout.sectionInset = NSEdgeInsets(top: 14, left: 16, bottom: 14, right: 16)
        layout.itemSize = cellSize(for: thumbSide)
        grid.collectionViewLayout = layout
        grid.dataSource = self
        grid.delegate = self
        grid.isSelectable = true
        grid.allowsMultipleSelection = true
        grid.backgroundColors = [.clear]
        grid.register(CollagePickerCell.self, forItemWithIdentifier: Self.itemID)
        grid.onSpaceKey = { [weak self] in self?.toggleQuickPreview() }
        grid.onReturnKey = { [weak self] in self?.confirmClicked() }
        grid.onEscapeKey = { [weak self] in self?.handleEscape() }

        scroll.documentView = grid
        scroll.hasVerticalScroller = true
        scroll.autohidesScrollers = true
        scroll.drawsBackground = false
        scroll.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(scroll)

        emptyLabel.font = .systemFont(ofSize: 13)
        emptyLabel.textColor = .secondaryLabelColor
        emptyLabel.alignment = .center
        emptyLabel.isHidden = true
        emptyLabel.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(emptyLabel)

        // 空格大图预览叠层
        previewOverlay.wantsLayer = true
        previewOverlay.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.86).cgColor
        previewOverlay.isHidden = true
        previewOverlay.translatesAutoresizingMaskIntoConstraints = false
        previewImageView.imageScaling = .scaleProportionallyUpOrDown
        previewImageView.translatesAutoresizingMaskIntoConstraints = false
        previewNameLabel.font = .systemFont(ofSize: 12, weight: .medium)
        previewNameLabel.textColor = .white
        previewNameLabel.alignment = .center
        previewNameLabel.translatesAutoresizingMaskIntoConstraints = false
        previewOverlay.addSubview(previewImageView)
        previewOverlay.addSubview(previewNameLabel)
        let closePreviewClick = NSClickGestureRecognizer(target: self, action: #selector(closeQuickPreview))
        previewOverlay.addGestureRecognizer(closePreviewClick)
        content.addSubview(previewOverlay)

        // 底部操作条
        let bottomSep = NSBox()
        bottomSep.boxType = .separator
        bottomSep.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(bottomSep)

        let bottomBar = NSView()
        bottomBar.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(bottomBar)

        let finderBtn = NSButton(title: L10n.t("collage.picker.useFinder", "用系统访达打开…"), target: self, action: #selector(useFinderClicked))
        finderBtn.bezelStyle = .rounded
        finderBtn.controlSize = .regular
        finderBtn.refusesFirstResponder = true
        finderBtn.translatesAutoresizingMaskIntoConstraints = false

        let hintLabel = NSTextField(labelWithString: L10n.t("collage.picker.hint", "点击勾选 · 空格看原图"))
        hintLabel.font = .systemFont(ofSize: 11)
        hintLabel.textColor = .tertiaryLabelColor
        hintLabel.translatesAutoresizingMaskIntoConstraints = false

        let cancelBtn = NSButton(title: L10n.t("bc.cancel", "取消"), target: self, action: #selector(cancelClicked))
        cancelBtn.bezelStyle = .rounded
        cancelBtn.keyEquivalent = "\u{1b}"
        cancelBtn.translatesAutoresizingMaskIntoConstraints = false

        importBtn.title = L10n.t("collage.picker.importEmpty", "导入照片")
        importBtn.bezelStyle = .rounded
        importBtn.keyEquivalent = "\r"
        importBtn.target = self
        importBtn.action = #selector(confirmClicked)
        importBtn.isEnabled = false
        importBtn.translatesAutoresizingMaskIntoConstraints = false

        bottomBar.addSubview(finderBtn)
        bottomBar.addSubview(hintLabel)
        bottomBar.addSubview(cancelBtn)
        bottomBar.addSubview(importBtn)

        NSLayoutConstraint.activate([
            topBar.topAnchor.constraint(equalTo: content.topAnchor),
            topBar.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            topBar.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            topBar.heightAnchor.constraint(equalToConstant: 46),

            topLeft.leadingAnchor.constraint(equalTo: topBar.leadingAnchor, constant: 16),
            topLeft.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),
            topLeft.trailingAnchor.constraint(lessThanOrEqualTo: topRight.leadingAnchor, constant: -14),

            topRight.trailingAnchor.constraint(equalTo: topBar.trailingAnchor, constant: -16),
            topRight.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            topSep.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            topSep.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            topSep.trailingAnchor.constraint(equalTo: content.trailingAnchor),

            scroll.topAnchor.constraint(equalTo: topSep.bottomAnchor),
            scroll.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            scroll.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            scroll.bottomAnchor.constraint(equalTo: bottomSep.topAnchor),

            emptyLabel.centerXAnchor.constraint(equalTo: scroll.centerXAnchor),
            emptyLabel.centerYAnchor.constraint(equalTo: scroll.centerYAnchor),

            previewOverlay.topAnchor.constraint(equalTo: scroll.topAnchor),
            previewOverlay.leadingAnchor.constraint(equalTo: scroll.leadingAnchor),
            previewOverlay.trailingAnchor.constraint(equalTo: scroll.trailingAnchor),
            previewOverlay.bottomAnchor.constraint(equalTo: scroll.bottomAnchor),

            previewImageView.topAnchor.constraint(equalTo: previewOverlay.topAnchor, constant: 24),
            previewImageView.leadingAnchor.constraint(equalTo: previewOverlay.leadingAnchor, constant: 32),
            previewImageView.trailingAnchor.constraint(equalTo: previewOverlay.trailingAnchor, constant: -32),
            previewImageView.bottomAnchor.constraint(equalTo: previewNameLabel.topAnchor, constant: -10),

            previewNameLabel.centerXAnchor.constraint(equalTo: previewOverlay.centerXAnchor),
            previewNameLabel.bottomAnchor.constraint(equalTo: previewOverlay.bottomAnchor, constant: -14),

            bottomSep.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            bottomSep.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            bottomSep.bottomAnchor.constraint(equalTo: bottomBar.topAnchor),

            bottomBar.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            bottomBar.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            bottomBar.bottomAnchor.constraint(equalTo: content.bottomAnchor),
            bottomBar.heightAnchor.constraint(equalToConstant: 50),

            finderBtn.leadingAnchor.constraint(equalTo: bottomBar.leadingAnchor, constant: 16),
            finderBtn.centerYAnchor.constraint(equalTo: bottomBar.centerYAnchor),
            hintLabel.leadingAnchor.constraint(equalTo: finderBtn.trailingAnchor, constant: 12),
            hintLabel.centerYAnchor.constraint(equalTo: bottomBar.centerYAnchor),

            importBtn.trailingAnchor.constraint(equalTo: bottomBar.trailingAnchor, constant: -16),
            importBtn.centerYAnchor.constraint(equalTo: bottomBar.centerYAnchor),
            cancelBtn.trailingAnchor.constraint(equalTo: importBtn.leadingAnchor, constant: -10),
            cancelBtn.centerYAnchor.constraint(equalTo: bottomBar.centerYAnchor),
        ])
    }

    private func cellSize(for side: CGFloat) -> NSSize {
        NSSize(width: side, height: side + 24)
    }

    // MARK: - 目录加载

    func loadFolder(_ dir: URL) {
        folderURL = dir
        UserDefaults.standard.set(dir.path, forKey: Self.lastFolderKey)
        folderLabel.stringValue = dir.lastPathComponent
        folderLabel.toolTip = dir.path
        selectedURLs.removeAll()
        closeQuickPreview()
        loadGeneration += 1
        let gen = loadGeneration
        decodeQueue.cancelAllOperations()

        DispatchQueue.global(qos: .userInitiated).async { [weak self] in
            let fm = FileManager.default
            let items = (try? fm.contentsOfDirectory(at: dir, includingPropertiesForKeys: [.isRegularFileKey], options: [.skipsHiddenFiles])) ?? []
            let imgs = items
                .filter { ImageLoader.isSupportedExtension($0.lastPathComponent) }
                .sorted { $0.lastPathComponent.localizedStandardCompare($1.lastPathComponent) == .orderedAscending }
            DispatchQueue.main.async {
                guard let self, self.loadGeneration == gen else { return }
                self.photos = imgs
                self.countLabel.stringValue = L10n.f("collage.picker.count", "%d 张照片", imgs.count)
                self.grid.reloadData()
                self.updateEmptyState()
                self.updateSelectionButtons()
            }
        }
    }

    private func updateEmptyState() {
        if folderURL == nil {
            emptyLabel.stringValue = L10n.t("collage.picker.noFolder", "请点左上角「切换文件夹…」选择照片所在文件夹")
            emptyLabel.isHidden = false
        } else if photos.isEmpty {
            emptyLabel.stringValue = L10n.t("collage.picker.emptyFolder", "当前文件夹里没有可导入的照片，点左上角「切换文件夹…」换一个目录")
            emptyLabel.isHidden = false
        } else {
            emptyLabel.isHidden = true
        }
    }

    private func updateSelectionButtons() {
        let n = selectedURLs.count
        importBtn.isEnabled = n > 0
        importBtn.title = n > 0
            ? L10n.f("collage.picker.importN", "导入 %d 张照片", n)
            : L10n.t("collage.picker.importEmpty", "导入照片")
        let allSelected = !photos.isEmpty && n == photos.count
        selectAllBtn.isEnabled = !photos.isEmpty
        selectAllBtn.title = allSelected
            ? L10n.t("collage.picker.clearAll", "取消全选")
            : L10n.t("collage.picker.selectAll", "全选")
    }

    // MARK: - 动作

    @objc private func switchFolderClicked() {
        let p = NSOpenPanel()
        p.title = L10n.t("collage.picker.switchFolder", "切换文件夹…")
        p.canChooseFiles = false
        p.canChooseDirectories = true
        p.allowsMultipleSelection = false
        p.directoryURL = folderURL
        guard let w = window else { return }
        p.beginSheetModal(for: w) { [weak self] resp in
            guard resp == .OK, let dir = p.url else { return }
            self?.loadFolder(dir)
        }
    }

    @objc private func sizeSliderChanged() {
        setThumbSide(CGFloat(sizeSlider.doubleValue.rounded()))
    }

    func setThumbSide(_ side: CGFloat) {
        let clamped = min(280, max(100, side))
        thumbSide = clamped
        sizeSlider.doubleValue = Double(clamped)
        UserDefaults.standard.set(Double(clamped), forKey: Self.thumbSizeKey)
        if let layout = grid.collectionViewLayout as? NSCollectionViewFlowLayout {
            layout.itemSize = cellSize(for: clamped)
            layout.invalidateLayout()
        }
        // 高倍放大时按需重解清晰缩略图
        for case let cell as CollagePickerCell in grid.visibleItems() {
            if let ip = grid.indexPath(for: cell), photos.indices.contains(ip.item) {
                requestThumb(for: photos[ip.item], into: cell)
            }
        }
    }

    @objc private func toggleSelectAll() {
        guard !photos.isEmpty else { return }
        if selectedURLs.count == photos.count {
            selectedURLs.removeAll()
        } else {
            selectedURLs = Set(photos)
        }
        syncVisibleCellsSelection()
        updateSelectionButtons()
    }

    func toggleSelection(for url: URL) {
        if selectedURLs.contains(url) { selectedURLs.remove(url) } else { selectedURLs.insert(url) }
        syncVisibleCellsSelection()
        updateSelectionButtons()
    }

    private func syncVisibleCellsSelection() {
        for case let cell as CollagePickerCell in grid.visibleItems() {
            if let ip = grid.indexPath(for: cell), photos.indices.contains(ip.item) {
                cell.setChecked(selectedURLs.contains(photos[ip.item]))
            }
        }
    }

    private func toggleQuickPreview() {
        if !previewOverlay.isHidden {
            closeQuickPreview()
            return
        }
        let target: URL? = {
            if let ip = grid.selectionIndexPaths.first, photos.indices.contains(ip.item) { return photos[ip.item] }
            if let first = photos.first(where: { selectedURLs.contains($0) }) { return first }
            return photos.first
        }()
        guard let url = target else { return }
        showQuickPreview(for: url)
    }

    private func showQuickPreview(for url: URL) {
        previewedURL = url
        previewNameLabel.stringValue = url.lastPathComponent
        previewOverlay.isHidden = false
        previewImageView.image = nil
        DispatchQueue.global(qos: .userInitiated).async { [weak self] in
            let img = Self.decodeThumb(url: url, maxPixel: 1600)
            DispatchQueue.main.async {
                guard let self, self.previewedURL == url else { return }
                self.previewImageView.image = img
            }
        }
    }

    @objc private func closeQuickPreview() {
        previewedURL = nil
        previewOverlay.isHidden = true
        previewImageView.image = nil
    }

    private func handleEscape() {
        if !previewOverlay.isHidden {
            closeQuickPreview()
        } else {
            cancelClicked()
        }
    }

    @objc private func useFinderClicked() {
        dismissSheet()
        onSystemOpenPanel()
    }

    @objc private func cancelClicked() {
        dismissSheet()
    }

    @objc private func confirmClicked() {
        let ordered = photos.filter { selectedURLs.contains($0) }
        guard !ordered.isEmpty else { return }
        dismissSheet()
        onConfirm(ordered)
    }

    private func dismissSheet() {
        decodeQueue.cancelAllOperations()
        guard let w = window else { return }
        if let parent = w.sheetParent {
            parent.endSheet(w)
        } else {
            w.close()
        }
    }

    // MARK: - NSCollectionViewDataSource & Delegate

    func collectionView(_ collectionView: NSCollectionView, numberOfItemsInSection section: Int) -> Int {
        photos.count
    }

    func collectionView(_ collectionView: NSCollectionView, itemForRepresentedObjectAt indexPath: IndexPath) -> NSCollectionViewItem {
        let item = collectionView.makeItem(withIdentifier: Self.itemID, for: indexPath)
        guard let cell = item as? CollagePickerCell, photos.indices.contains(indexPath.item) else { return item }
        let url = photos[indexPath.item]
        cell.configure(
            url: url,
            checked: selectedURLs.contains(url),
            alreadyInBox: existingInBox.contains(url),
            onToggle: { [weak self] in self?.toggleSelection(for: url) },
            onPreview: { [weak self] in self?.showQuickPreview(for: url) }
        )
        requestThumb(for: url, into: cell)
        return cell
    }

    private func requestThumb(for url: URL, into cell: CollagePickerCell) {
        let scale = window?.backingScaleFactor ?? 2.0
        let px = Int((thumbSide * scale).rounded())
        let bucket = px <= 260 ? 260 : (px <= 420 ? 420 : 600)
        let key = "\(url.path)#\(bucket)" as NSString
        if let hit = thumbCache.object(forKey: key) {
            cell.setThumbnail(hit)
            return
        }
        cell.setThumbnail(nil)
        let gen = loadGeneration
        decodeQueue.addOperation { [weak self, weak cell] in
            guard let self, self.loadGeneration == gen else { return }
            guard let img = Self.decodeThumb(url: url, maxPixel: bucket) else { return }
            self.thumbCache.setObject(img, forKey: key)
            DispatchQueue.main.async {
                guard self.loadGeneration == gen, let cell, cell.representedURL == url else { return }
                cell.setThumbnail(img)
            }
        }
    }

    private static func decodeThumb(url: URL, maxPixel: Int) -> NSImage? {
        guard let src = CGImageSourceCreateWithURL(url as CFURL, [kCGImageSourceShouldCache: false] as CFDictionary) else { return nil }
        let opts: [CFString: Any] = [
            kCGImageSourceCreateThumbnailFromImageAlways: true,
            kCGImageSourceCreateThumbnailWithTransform: true,
            kCGImageSourceThumbnailMaxPixelSize: maxPixel,
            kCGImageSourceShouldCacheImmediately: true,
        ]
        guard let cg = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary) else { return nil }
        return NSImage(cgImage: cg, size: NSSize(width: cg.width, height: cg.height))
    }

    // MARK: - 测试辅助

    var debugPhotoCount: Int { photos.count }
    var debugSelectedCount: Int { selectedURLs.count }
    func debugSelectAllAndConfirm() {
        selectedURLs = Set(photos)
        updateSelectionButtons()
        confirmClicked()
    }
}

private final class CollagePickerGridView: NSCollectionView {
    var onSpaceKey: (() -> Void)?
    var onReturnKey: (() -> Void)?
    var onEscapeKey: (() -> Void)?

    override func keyDown(with event: NSEvent) {
        switch event.keyCode {
        case 49: onSpaceKey?()
        case 36, 76: onReturnKey?()
        case 53: onEscapeKey?()
        default: super.keyDown(with: event)
        }
    }
}

private final class CollagePickerCell: NSCollectionViewItem {
    private(set) var representedURL: URL?
    private var onToggle: (() -> Void)?
    private var onPreview: (() -> Void)?

    private let thumbBox = NSView()
    private let thumbLayer = CALayer()
    private let borderLayer = CALayer()
    private let checkBadge = NSImageView()
    private let inBoxPill = NSTextField(labelWithString: "")
    private let nameLabel = NSTextField(labelWithString: "")

    override func loadView() {
        let root = NSView(frame: NSRect(x: 0, y: 0, width: 168, height: 192))
        root.wantsLayer = true
        view = root

        thumbBox.wantsLayer = true
        thumbBox.layer?.cornerRadius = 8
        thumbBox.layer?.masksToBounds = true
        thumbBox.layer?.backgroundColor = NSColor.labelColor.withAlphaComponent(0.06).cgColor
        thumbBox.translatesAutoresizingMaskIntoConstraints = false

        thumbLayer.contentsGravity = .resizeAspectFill
        thumbLayer.masksToBounds = true
        thumbBox.layer?.addSublayer(thumbLayer)

        borderLayer.cornerRadius = 8
        borderLayer.borderWidth = 2.5
        borderLayer.borderColor = NSColor.controlAccentColor.cgColor
        borderLayer.isHidden = true
        thumbBox.layer?.addSublayer(borderLayer)

        checkBadge.wantsLayer = true
        checkBadge.layer?.cornerRadius = 11
        checkBadge.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.45).cgColor
        checkBadge.translatesAutoresizingMaskIntoConstraints = false
        thumbBox.addSubview(checkBadge)

        let pillCell = VerticallyCenteredTextFieldCell()
        pillCell.horizontalInset = 5
        inBoxPill.cell = pillCell
        inBoxPill.stringValue = L10n.t("collage.picker.inBox", "已在盒中")
        inBoxPill.font = .systemFont(ofSize: 9.5, weight: .medium)
        inBoxPill.textColor = .white
        inBoxPill.alignment = .center
        inBoxPill.wantsLayer = true
        inBoxPill.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.68).cgColor
        inBoxPill.layer?.cornerRadius = 4
        inBoxPill.isHidden = true
        inBoxPill.translatesAutoresizingMaskIntoConstraints = false
        thumbBox.addSubview(inBoxPill)

        nameLabel.font = .systemFont(ofSize: 11)
        nameLabel.textColor = .secondaryLabelColor
        nameLabel.alignment = .center
        nameLabel.lineBreakMode = .byTruncatingMiddle
        nameLabel.translatesAutoresizingMaskIntoConstraints = false

        root.addSubview(thumbBox)
        root.addSubview(nameLabel)

        NSLayoutConstraint.activate([
            thumbBox.topAnchor.constraint(equalTo: root.topAnchor),
            thumbBox.leadingAnchor.constraint(equalTo: root.leadingAnchor),
            thumbBox.trailingAnchor.constraint(equalTo: root.trailingAnchor),
            thumbBox.bottomAnchor.constraint(equalTo: nameLabel.topAnchor, constant: -4),

            checkBadge.topAnchor.constraint(equalTo: thumbBox.topAnchor, constant: 6),
            checkBadge.trailingAnchor.constraint(equalTo: thumbBox.trailingAnchor, constant: -6),
            checkBadge.widthAnchor.constraint(equalToConstant: 22),
            checkBadge.heightAnchor.constraint(equalToConstant: 22),

            inBoxPill.leadingAnchor.constraint(equalTo: thumbBox.leadingAnchor, constant: 6),
            inBoxPill.bottomAnchor.constraint(equalTo: thumbBox.bottomAnchor, constant: -6),
            inBoxPill.heightAnchor.constraint(equalToConstant: 17),

            nameLabel.leadingAnchor.constraint(equalTo: root.leadingAnchor, constant: 2),
            nameLabel.trailingAnchor.constraint(equalTo: root.trailingAnchor, constant: -2),
            nameLabel.bottomAnchor.constraint(equalTo: root.bottomAnchor, constant: -2),
            nameLabel.heightAnchor.constraint(equalToConstant: 18),
        ])
    }

    override func viewDidLayout() {
        super.viewDidLayout()
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        thumbLayer.frame = thumbBox.bounds
        borderLayer.frame = thumbBox.bounds
        CATransaction.commit()
    }

    func configure(url: URL, checked: Bool, alreadyInBox: Bool, onToggle: @escaping () -> Void, onPreview: @escaping () -> Void) {
        self.representedURL = url
        self.onToggle = onToggle
        self.onPreview = onPreview
        nameLabel.stringValue = url.lastPathComponent
        inBoxPill.isHidden = !alreadyInBox
        setChecked(checked)
    }

    func setChecked(_ on: Bool) {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        borderLayer.isHidden = !on
        borderLayer.borderColor = NSColor.controlAccentColor.cgColor
        CATransaction.commit()
        if on {
            checkBadge.image = NSImage(systemSymbolName: "checkmark.circle.fill", accessibilityDescription: nil)?
                .withSymbolConfiguration(.init(pointSize: 18, weight: .semibold))
            checkBadge.contentTintColor = .controlAccentColor
            checkBadge.layer?.backgroundColor = NSColor.white.cgColor
        } else {
            checkBadge.image = NSImage(systemSymbolName: "circle", accessibilityDescription: nil)?
                .withSymbolConfiguration(.init(pointSize: 16, weight: .regular))
            checkBadge.contentTintColor = NSColor.white.withAlphaComponent(0.85)
            checkBadge.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.35).cgColor
        }
    }

    func setThumbnail(_ image: NSImage?) {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        thumbLayer.contents = image
        CATransaction.commit()
    }

    override func mouseDown(with event: NSEvent) {
        if event.clickCount == 2 {
            onPreview?()
        } else {
            onToggle?()
        }
    }
}
