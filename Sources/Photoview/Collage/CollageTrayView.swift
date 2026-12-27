import AppKit
import Foundation

/// 捕获入口处的列表快照，直到显式选择追加时才在后台遍历。
struct CollageTraySource {
    let filtered: () -> [URL]
    let folder: () -> [URL]
}

/// 底部「照片盒 / 成品盒」共享素材坞里的可拖拽缩略图卡片
final class CollageTrayItemView: NSView, NSDraggingSource {
    let url: URL
    let subtitle: String
    let isOutput: Bool
    let outputEntryID: UUID?
    let isReusableGroup: Bool
    var onDoubleClick: (() -> Void)?
    var onDelete: (() -> Void)?
    var onSelect: ((NSEvent.ModifierFlags) -> Void)?
    var onUseAsBackground: (() -> Void)?
    /// 有空相框时，右键菜单里的「按顺序填入」。标题由托盘按当前选中张数给出，nil 表示不显示。
    var fillMenuTitle: (() -> String?)?
    var onFillInOrder: (() -> Void)?
    var dragURLs: (() -> [URL])?
    private var pendingSingleClick = false
    private(set) var selected = false
    private let usedBadge = NSImageView()
    private static let thumbQueue: OperationQueue = {
        let q = OperationQueue()
        q.qualityOfService = .userInitiated
        q.maxConcurrentOperationCount = 3
        return q
    }()
    private var thumbOp: Operation?

    private let imageView = NSImageView()
    private let badgeLabel = NSTextField(labelWithString: "")
    private let groupTagLabel = NSTextField(labelWithString: "")
    private let deleteBtn = NSButton()
    private var mouseDownPt: NSPoint = .zero
    private var didStartDrag = false
    private var trackingArea: NSTrackingArea?

    init(
        url: URL,
        subtitle: String,
        isOutput: Bool,
        outputEntryID: UUID? = nil,
        isReusableGroup: Bool = false
    ) {
        self.url = url
        self.subtitle = subtitle
        self.isOutput = isOutput
        self.outputEntryID = outputEntryID
        self.isReusableGroup = isReusableGroup
        super.init(frame: NSRect(x: 0, y: 0, width: 78, height: 74))
        wantsLayer = true
        layer?.cornerRadius = 7
        layer?.masksToBounds = true
        layer?.backgroundColor = NSColor(white: 0.16, alpha: 1).cgColor
        layer?.borderWidth = isOutput ? 1.4 : 1.0
        layer?.borderColor = defaultBorderColor().cgColor

        imageView.imageScaling = .scaleProportionallyUpOrDown
        imageView.translatesAutoresizingMaskIntoConstraints = false
        addSubview(imageView)

        badgeLabel.cell = VerticallyCenteredTextFieldCell()
        badgeLabel.font = .monospacedDigitSystemFont(ofSize: 9.5, weight: .medium)
        badgeLabel.textColor = .white
        badgeLabel.alignment = .center
        badgeLabel.lineBreakMode = .byTruncatingMiddle
        badgeLabel.drawsBackground = true
        badgeLabel.backgroundColor = NSColor(white: 0, alpha: 0.58)
        badgeLabel.stringValue = subtitle
        badgeLabel.translatesAutoresizingMaskIntoConstraints = false
        addSubview(badgeLabel)

        if isReusableGroup {
            let groupCell = VerticallyCenteredTextFieldCell()
            groupCell.horizontalInset = 4
            groupTagLabel.cell = groupCell
            groupTagLabel.font = .systemFont(ofSize: 8.5, weight: .bold)
            groupTagLabel.textColor = .white
            groupTagLabel.alignment = .center
            groupTagLabel.wantsLayer = true
            groupTagLabel.layer?.cornerRadius = 4
            groupTagLabel.layer?.backgroundColor = NSColor(srgbRed: 0.08, green: 0.62, blue: 0.60, alpha: 0.92).cgColor
            groupTagLabel.stringValue = L10n.t("collage.badge.group", "组合")
            groupTagLabel.translatesAutoresizingMaskIntoConstraints = false
            addSubview(groupTagLabel)
        }

        deleteBtn.bezelStyle = .regularSquare
        deleteBtn.isBordered = false
        deleteBtn.wantsLayer = true
        deleteBtn.layer?.cornerRadius = 8
        deleteBtn.layer?.backgroundColor = NSColor(white: 0, alpha: 0.72).cgColor
        deleteBtn.title = "×"
        deleteBtn.font = .systemFont(ofSize: 11, weight: .bold)
        deleteBtn.contentTintColor = .white
        deleteBtn.target = self
        deleteBtn.action = #selector(clickedDelete)
        deleteBtn.isHidden = true
        deleteBtn.translatesAutoresizingMaskIntoConstraints = false
        addSubview(deleteBtn)

        usedBadge.image = NSImage(systemSymbolName: "checkmark.circle.fill", accessibilityDescription: nil)
        usedBadge.contentTintColor = .systemGreen
        usedBadge.translatesAutoresizingMaskIntoConstraints = false
        usedBadge.isHidden = true
        addSubview(usedBadge)
        var constraints: [NSLayoutConstraint] = [
            usedBadge.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 2),
            usedBadge.centerYAnchor.constraint(equalTo: badgeLabel.centerYAnchor),
            usedBadge.widthAnchor.constraint(equalToConstant: 12),
            usedBadge.heightAnchor.constraint(equalToConstant: 12),

            imageView.topAnchor.constraint(equalTo: topAnchor),
            imageView.leadingAnchor.constraint(equalTo: leadingAnchor),
            imageView.trailingAnchor.constraint(equalTo: trailingAnchor),
            imageView.bottomAnchor.constraint(equalTo: badgeLabel.topAnchor),

            badgeLabel.leadingAnchor.constraint(equalTo: leadingAnchor, constant: isOutput ? 0 : 14),
            badgeLabel.trailingAnchor.constraint(equalTo: trailingAnchor),
            badgeLabel.bottomAnchor.constraint(equalTo: bottomAnchor),
            badgeLabel.heightAnchor.constraint(equalToConstant: 16),

            deleteBtn.topAnchor.constraint(equalTo: topAnchor, constant: 3),
            deleteBtn.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -3),
            deleteBtn.widthAnchor.constraint(equalToConstant: 16),
            deleteBtn.heightAnchor.constraint(equalToConstant: 16),
        ]
        if isReusableGroup {
            constraints += [
                groupTagLabel.topAnchor.constraint(equalTo: topAnchor, constant: 3),
                groupTagLabel.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 3),
                groupTagLabel.heightAnchor.constraint(equalToConstant: 14),
            ]
        }
        NSLayoutConstraint.activate(constraints)

        toolTip = isReusableGroup
            ? "\(subtitle) — \(L10n.t("collage.tip.reusableGroup", "拖回自由画布可直接还原为可编辑组合，也可拖进长图拼接"))"
            : url.lastPathComponent
        loadThumbAsync()
    }

    required init?(coder: NSCoder) { fatalError() }

    private func defaultBorderColor() -> NSColor {
        if isReusableGroup {
            return NSColor(srgbRed: 0.16, green: 0.80, blue: 0.76, alpha: 0.86)
        }
        if isOutput {
            return NSColor.systemOrange.withAlphaComponent(0.75)
        }
        return NSColor(white: 1, alpha: 0.12)
    }

    private(set) var thumbPixel = 200

    /// 托盘拉高后缩略图跟着放大，只升不降。
    func raiseThumbPixel(_ pixel: Int) {
        guard pixel > thumbPixel else { return }
        thumbPixel = pixel
        loadThumbAsync()
    }

    private func loadThumbAsync() {
        let u = url, px = thumbPixel
        thumbOp?.cancel()
        if let cg = CollageRenderer.cachedPreview(url: u, minPixel: px) {
            imageView.image = NSImage(cgImage: cg, size: NSSize(width: cg.width, height: cg.height))
            return
        }
        if imageView.image == nil, let cg = CollageRenderer.cachedThumbnail(for: u) {
            imageView.image = NSImage(cgImage: cg, size: NSSize(width: cg.width, height: cg.height))
        }
        let op = BlockOperation()
        op.addExecutionBlock { [weak self, weak op] in
            guard op?.isCancelled == false,
                  let cg = CollageRenderer.loadCGImage(url: u, maxPixel: px, useCache: true) else { return }
            DispatchQueue.main.async { [weak self] in
                self?.imageView.image = NSImage(cgImage: cg, size: NSSize(width: cg.width, height: cg.height))
            }
        }
        thumbOp = op
        Self.thumbQueue.addOperation(op)
    }

    deinit { thumbOp?.cancel() }

    func setState(selected: Bool, used: Bool) {
        let wasUsed = !usedBadge.isHidden
        guard self.selected != selected || wasUsed != used else { return }
        self.selected = selected
        usedBadge.isHidden = !used
        layer?.borderWidth = selected ? 2.5 : (isOutput ? 1.4 : 1)
        layer?.borderColor = (selected || !deleteBtn.isHidden ? NSColor.controlAccentColor : defaultBorderColor()).cgColor
        badgeLabel.backgroundColor = selected ? NSColor.controlAccentColor : NSColor(white: 0, alpha: 0.58)
    }

    override func hitTest(_ point: NSPoint) -> NSView? {
        guard let hit = super.hitTest(point) else { return nil }
        return hit == deleteBtn ? hit : self
    }

    // 从工作台切回拼图时，第一次点击即可选图或开始拖动。
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }

    override func menu(for event: NSEvent) -> NSMenu? {
        if event.type == .leftMouseDown && event.modifierFlags.contains(.control) { return nil }
        guard !isOutput, onUseAsBackground != nil else { return nil }
        let menu = NSMenu()
        if let title = fillMenuTitle?() {
            menu.addItem(withTitle: title, action: #selector(fillInOrder), keyEquivalent: "").target = self
            menu.addItem(.separator())
        }
        let action = menu.addItem(withTitle: L10n.t("collage.trayFix.backdrop", "设为底图"), action: #selector(useAsBackdrop), keyEquivalent: "")
        action.target = self
        return menu
    }

    @objc private func fillInOrder() { onFillInOrder?() }

    @objc private func useAsBackdrop() { onUseAsBackground?() }

    override func updateTrackingAreas() {
        super.updateTrackingAreas()
        if let ta = trackingArea { removeTrackingArea(ta) }
        let ta = NSTrackingArea(rect: bounds, options: [.mouseEnteredAndExited, .activeInKeyWindow], owner: self, userInfo: nil)
        addTrackingArea(ta)
        trackingArea = ta
    }

    override func mouseEntered(with event: NSEvent) {
        deleteBtn.isHidden = false
        layer?.borderColor = NSColor.controlAccentColor.cgColor
    }

    override func mouseExited(with event: NSEvent) {
        deleteBtn.isHidden = true
        layer?.borderColor = (selected ? NSColor.controlAccentColor : defaultBorderColor()).cgColor
    }

    @objc private func clickedDelete() {
        onDelete?()
    }

    override func mouseDown(with event: NSEvent) {
        mouseDownPt = convert(event.locationInWindow, from: nil)
        didStartDrag = false
        let modifiers = event.modifierFlags.intersection([.shift, .command, .control])
        pendingSingleClick = selected && modifiers.isEmpty && event.clickCount == 1
        if !pendingSingleClick { onSelect?(modifiers) }
        if event.clickCount == 2 && modifiers.isEmpty {
            onDoubleClick?()
        }
    }

    override func mouseUp(with event: NSEvent) {
        if pendingSingleClick && !didStartDrag { onSelect?([]) }
        pendingSingleClick = false
    }

    func pasteboardItem() -> NSPasteboardItem {
        let pbItem = NSPasteboardItem()
        let urls = dragURLs?() ?? [url]
        // 保留旧的单图和成品盒类型。多张通过属性列表传递，以支持路径中有换行符。
        if urls.count > 1 {
            pbItem.setPropertyList(urls.map(\.path), forType: CollageDragType.trayURLs)
        } else {
            pbItem.setString(url.path, forType: CollageDragType.internalURL)
            pbItem.setString(url.absoluteString, forType: .fileURL)
        }
        if let oid = outputEntryID {
            pbItem.setString(oid.uuidString, forType: CollageDragType.outputEntryID)
        }
        return pbItem
    }

    override func mouseDragged(with event: NSEvent) {
        guard !didStartDrag else { return }
        let pt = convert(event.locationInWindow, from: nil)
        guard hypot(pt.x - mouseDownPt.x, pt.y - mouseDownPt.y) >= 4 else { return }
        didStartDrag = true
        let dragItem = NSDraggingItem(pasteboardWriter: pasteboardItem())
        let preview = imageView.image ?? NSImage(size: bounds.size)
        dragItem.setDraggingFrame(bounds, contents: preview)
        beginDraggingSession(with: [dragItem], event: event, source: self)
    }

    func draggingSession(_ session: NSDraggingSession, sourceOperationMaskFor context: NSDraggingContext) -> NSDragOperation {
        .copy
    }
}

private final class CollageTrayScrollView: NSScrollView {
    let inset: CGFloat = 12
    var cardWidth: CGFloat = CollageTrayScrollView.baseCardWidth
    static let baseCardWidth: CGFloat = 78
    static let baseCardHeight: CGFloat = 74
    let spacing: CGFloat = 8
    var isVertical = false
    var pitch: CGFloat { cardWidth + spacing }

    override func scrollWheel(with event: NSEvent) {
        if !scrollThumbnailStrip(with: event, pitch: pitch, vertical: isVertical) { super.scrollWheel(with: event) }
    }
}

private final class CollageTrayContentView: NSView {
    override var isFlipped: Bool { true }
}

/// 底部共享双标签素材坞：左侧「照片盒 / 成品盒」切换，右侧支持拖拽进画布与访达直接拖入
final class CollageTrayDockView: NSView {
    enum Tab: Int {
        case photoBox = 0
        case outputBox = 1
    }

    var onImportPhotos: (() -> Void)?
    var onAddAllToCanvas: (() -> Void)?
    var onAddSelected: (([URL]) -> Void)?
    var onUseAsBackground: ((URL) -> Void)?
    var onAddSource: (([URL]) -> Void)?
    var onClearCurrentTab: (() -> Void)?
    var onRevealOutputs: (() -> Void)?
    /// (文件 URL, 成品盒条目 ID — nil 表示来自照片盒)
    var onDoubleClickItem: ((URL, UUID?) -> Void)?
    var onDeletePhotoBoxURL: ((URL) -> Void)?
    /// 选中了照片时，按删除键一次删掉所有选中的。卡片上的删除按钮只删它自己。
    var onDeletePhotoBoxURLs: (([URL]) -> Void)?
    var onDeleteOutputID: ((UUID) -> Void)?
    var onDropExternalToPhotoBox: (([URL]) -> Void)?
    var onSelectTab: ((Tab) -> Void)?
    /// 按顺序填入空相框（我的模板）。有选中的照片就只用选中的，否则用盒里还没上画布的全部照片。
    var onFillInOrder: (() -> Void)?
    /// 当前项目里的空相框数。大于 0 时托盘才显示「按顺序填入」。
    var emptyFrameCount = 0 {
        didSet { if emptyFrameCount != oldValue { updateHeader() } }
    }
    private let fillBtn = NSButton()
    private let matchBtn = NSButton(checkboxWithTitle: "", target: nil, action: nil)
    private let fillGroup = NSStackView()

    private(set) var activeTab: Tab = .photoBox
    /// 当前显示顺序（已按排序方式排好）。
    private(set) var photoURLs: [URL] = []
    /// 照片盒里的原始加入顺序。
    private var rawPhotoURLs: [URL] = []
    private(set) var sortMode: CollageTraySort = CollageTraySort.saved.sort
    private(set) var sortAscending: Bool = CollageTraySort.saved.ascending
    private var captureDates: [URL: Date] = [:]
    private var dateRequest = UUID()
    /// 拍摄时间正在后台读取。
    private(set) var datesPending = false
    var onSortResolved: (() -> Void)?
    private var outputs: [CollageOutputEntry] = []

    private let tabSeg = NSSegmentedControl(labels: ["", ""], trackingMode: .selectOne, target: nil, action: nil)
    private let importBtn = NSButton()
    private let addAllBtn = NSButton()
    private let revealBtn = NSButton()
    private let clearBtn = NSButton()

    static var isVerticalPref: Bool {
        get { UserDefaults.standard.bool(forKey: "collageTrayVertical") }
        set { UserDefaults.standard.set(newValue, forKey: "collageTrayVertical") }
    }
    private(set) var isVertical: Bool = false
    var onToggleVertical: ((Bool) -> Void)?
    private let dockToggleBtn = NSButton()
    private var dockLayoutConstraints: [NSLayoutConstraint] = []
    private let topLine = NSView()
    private let sideLine = NSBox()
    private let sideDivider = CollageTrayVerticalDivider()

    private let scrollView = CollageTrayScrollView()
    private let content = CollageTrayContentView()
    private let counts = NSTextField(labelWithString: "")
    private let unusedBtn = NSButton()
    private(set) var hideUsed = false
    private let sourceBtn = NSPopUpButton(frame: .zero, pullsDown: true)
    private let sortPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    private let sortDirBtn = NSButton()
    private let divider = CollageTrayDivider()
    private(set) var previewView: CollageTrayPreviewView?
    /// 由窗口控制器设置，拖动分隔条时修改。
    var heightConstraint: NSLayoutConstraint?
    var widthConstraint: NSLayoutConstraint?
    static let minHeight: CGFloat = 118
    static let maxHeight: CGFloat = 300
    static let minCanvasHeight: CGFloat = 280
    static let minWidth: CGFloat = 108
    static let maxWidth: CGFloat = 360
    static let minCanvasWidth: CGFloat = 320
    static let widthKey = "collageTrayWidth"
    static let toolbarInset: CGFloat = 48
    private(set) var heightPreference: CGFloat = {
        let saved = CGFloat(UserDefaults.standard.double(forKey: CollageTraySort.heightKey))
        return saved >= CollageTrayDockView.minHeight ? min(saved, CollageTrayDockView.maxHeight) : CollageTrayDockView.minHeight
    }()
    private(set) var widthPreference: CGFloat = {
        let saved = CGFloat(UserDefaults.standard.double(forKey: CollageTrayDockView.widthKey))
        return saved >= CollageTrayDockView.minWidth ? min(saved, CollageTrayDockView.maxWidth) : CollageTrayDockView.minWidth
    }()
    private var verticalCardWidth: CGFloat = CollageTrayScrollView.baseCardWidth
    private var lastVerticalWideLabels: Bool = false
    private var source: CollageTraySource?
    private var sourceRequest = UUID()
    private(set) var selectedIndices = IndexSet()
    private var anchor: Int?
    private var usedURLs = Set<URL>()
    private(set) var canvasCount = 0
    private(set) var canvasSelectionCount = 0
    private(set) var visibleCards = [Int: CollageTrayItemView]()
    private var adjustingStrip = false
    private var strideWidth: CGFloat { scrollView.pitch }
    var selectedURLs: [URL] { selectedIndices.map { photoURLs[$0] } }
    override var acceptsFirstResponder: Bool { activeTab == .photoBox }
    /// 自测用：这张照片的卡片是否带「已放入画布」标记。
    func debugIsUsed(_ url: URL) -> Bool { usedURLs.contains(url) }
    var hasPhotoFocus: Bool { activeTab == .photoBox && window?.firstResponder === self }
    private let emptyLabel = NSTextField(labelWithString: "")

    override init(frame frameRect: NSRect) {
        super.init(frame: frameRect)
        wantsLayer = true
        layer?.backgroundColor = NSColor(white: 0.11, alpha: 1).cgColor
        registerForDraggedTypes([.fileURL])
        buildUI()
    }

    required init?(coder: NSCoder) { fatalError() }

    private func buildUI() {
        topLine.wantsLayer = true
        topLine.layer?.backgroundColor = NSColor(white: 1, alpha: 0.08).cgColor
        topLine.translatesAutoresizingMaskIntoConstraints = false
        addSubview(topLine)

        tabSeg.segmentStyle = .texturedRounded
        tabSeg.selectedSegment = 0
        tabSeg.target = self
        tabSeg.action = #selector(tabChanged)
        tabSeg.translatesAutoresizingMaskIntoConstraints = false
        addSubview(tabSeg)

        func styleMiniBtn(_ b: NSButton, title: String, action: Selector) {
            b.title = title
            b.bezelStyle = .rounded
            b.controlSize = .small
            b.font = .systemFont(ofSize: 11.5, weight: .medium)
            b.target = self
            b.action = action
            b.translatesAutoresizingMaskIntoConstraints = false
            addSubview(b)
        }
        styleMiniBtn(importBtn, title: L10n.t("collage.tray.import", "+ 导入照片…"), action: #selector(clickedImport))
        styleMiniBtn(addAllBtn, title: L10n.t("collage.tray.addAll", "全部放入画布"), action: #selector(clickedAddAll))
        styleMiniBtn(revealBtn, title: L10n.t("collage.tray.revealOutputs", "在 Finder 中显示"), action: #selector(clickedReveal))
        styleMiniBtn(clearBtn, title: L10n.t("collage.tray.clear", "清空"), action: #selector(clickedClear))
        styleMiniBtn(fillBtn, title: L10n.t("tpl.fill", "按顺序填入"), action: #selector(clickedFill))
        fillBtn.removeFromSuperview()
        matchBtn.title = L10n.t("tpl.match", "横竖匹配")
        matchBtn.controlSize = .small
        matchBtn.font = .systemFont(ofSize: 11.5)
        matchBtn.toolTip = L10n.t("tpl.match.tip", "横图优先放进横向相框，竖图优先放进竖向相框，其余按顺序")
        matchBtn.state = CollageFillOrder.matchOrientation ? .on : .off
        matchBtn.target = self
        matchBtn.action = #selector(toggledMatch)
        fillGroup.orientation = .horizontal
        fillGroup.spacing = 8
        fillGroup.alignment = .centerY
        fillGroup.addArrangedSubview(matchBtn)
        fillGroup.addArrangedSubview(fillBtn)
        fillGroup.translatesAutoresizingMaskIntoConstraints = false
        addSubview(fillGroup)

        counts.font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium)
        counts.textColor = .secondaryLabelColor
        counts.lineBreakMode = .byTruncatingTail
        counts.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        counts.translatesAutoresizingMaskIntoConstraints = false
        addSubview(counts)

        unusedBtn.title = L10n.t("collage.tray.unusedOnly", "只看未用")
        unusedBtn.bezelStyle = .rounded
        unusedBtn.setButtonType(.pushOnPushOff)
        unusedBtn.controlSize = .small
        unusedBtn.font = .systemFont(ofSize: 11.5, weight: .medium)
        unusedBtn.toolTip = L10n.t("collage.tray.unusedOnlyTip", "隐藏已放入任意页面的照片，避免多页画册重复放图")
        unusedBtn.target = self
        unusedBtn.action = #selector(clickedToggleUnused)
        unusedBtn.translatesAutoresizingMaskIntoConstraints = false
        addSubview(unusedBtn)

        sourceBtn.controlSize = .small
        sourceBtn.font = .systemFont(ofSize: 11.5, weight: .medium)
        sourceBtn.addItems(withTitles: [
            L10n.t("collage.trayFix.source", "从来源添加"),
            L10n.t("collage.trayFix.filtered", "添加当前筛选结果"),
            L10n.t("collage.trayFix.folder", "添加整个文件夹")
        ])
        for index in 1...2 {
            let item = sourceBtn.item(at: index)
            item?.tag = index
            item?.target = self
            item?.action = #selector(clickedSource(_:))
        }
        sourceBtn.translatesAutoresizingMaskIntoConstraints = false
        addSubview(sourceBtn)

        sortPopup.controlSize = .small
        sortPopup.font = .systemFont(ofSize: 11.5, weight: .medium)
        sortPopup.addItems(withTitles: CollageTraySort.allCases.map(\.title))
        sortPopup.selectItem(at: sortMode.rawValue)
        sortPopup.target = self
        sortPopup.action = #selector(sortPopupChanged)
        sortPopup.toolTip = L10n.t("collage.tray.sort.tip", "照片盒排序")
        sortPopup.setAccessibilityLabel(sortPopup.toolTip)
        sortPopup.translatesAutoresizingMaskIntoConstraints = false
        addSubview(sortPopup)
        sortDirBtn.bezelStyle = .rounded
        sortDirBtn.controlSize = .small
        sortDirBtn.imagePosition = .imageOnly
        sortDirBtn.target = self
        sortDirBtn.action = #selector(sortDirectionToggled)
        sortDirBtn.translatesAutoresizingMaskIntoConstraints = false
        addSubview(sortDirBtn)
        updateSortControls()

        sideLine.boxType = .separator
        sideLine.isHidden = true
        sideLine.translatesAutoresizingMaskIntoConstraints = false
        addSubview(sideLine)

        dockToggleBtn.bezelStyle = .rounded
        dockToggleBtn.controlSize = .small
        dockToggleBtn.font = .systemFont(ofSize: 11.5, weight: .medium)
        dockToggleBtn.imagePosition = .imageLeading
        dockToggleBtn.target = self
        dockToggleBtn.action = #selector(clickedToggleVertical)
        dockToggleBtn.toolTip = L10n.t("collage.tray.dockToggle", "切换照片盒位置（底部 / 左侧）")
        dockToggleBtn.setAccessibilityLabel(dockToggleBtn.toolTip)
        dockToggleBtn.translatesAutoresizingMaskIntoConstraints = false
        addSubview(dockToggleBtn)

        divider.onDrag = { [weak self] delta, ended in self?.dragHeight(delta: delta, ended: ended) }
        divider.translatesAutoresizingMaskIntoConstraints = false
        addSubview(divider)

        scrollView.drawsBackground = false
        scrollView.hasHorizontalScroller = true
        scrollView.hasVerticalScroller = false
        scrollView.autohidesScrollers = true
        scrollView.documentView = content
        scrollView.translatesAutoresizingMaskIntoConstraints = false
        addSubview(scrollView)
        let clip = scrollView.contentView
        clip.postsBoundsChangedNotifications = true
        clip.postsFrameChangedNotifications = true
        for name in [NSView.boundsDidChangeNotification, NSView.frameDidChangeNotification] {
            NotificationCenter.default.addObserver(self, selector: #selector(updateVisibleCards), name: name, object: clip)
        }

        sideDivider.onDrag = { [weak self] delta, ended in self?.dragWidth(delta: delta, ended: ended) }
        sideDivider.isHidden = true
        sideDivider.translatesAutoresizingMaskIntoConstraints = false
        addSubview(sideDivider)

        emptyLabel.font = .systemFont(ofSize: 12)
        emptyLabel.textColor = .secondaryLabelColor
        emptyLabel.alignment = .center
        emptyLabel.translatesAutoresizingMaskIntoConstraints = false
        addSubview(emptyLabel)

        NSLayoutConstraint.activate([
            topLine.topAnchor.constraint(equalTo: topAnchor),
            topLine.leadingAnchor.constraint(equalTo: leadingAnchor),
            topLine.trailingAnchor.constraint(equalTo: trailingAnchor),
            topLine.heightAnchor.constraint(equalToConstant: 1),

            sideLine.topAnchor.constraint(equalTo: topAnchor),
            sideLine.trailingAnchor.constraint(equalTo: trailingAnchor),
            sideLine.bottomAnchor.constraint(equalTo: bottomAnchor),
            sideLine.widthAnchor.constraint(equalToConstant: 1),

            divider.topAnchor.constraint(equalTo: topAnchor),
            divider.leadingAnchor.constraint(equalTo: leadingAnchor),
            divider.trailingAnchor.constraint(equalTo: trailingAnchor),
            divider.heightAnchor.constraint(equalToConstant: 7),

            sideDivider.topAnchor.constraint(equalTo: topAnchor),
            sideDivider.trailingAnchor.constraint(equalTo: trailingAnchor),
            sideDivider.bottomAnchor.constraint(equalTo: bottomAnchor),
            sideDivider.widthAnchor.constraint(equalToConstant: 6),

            emptyLabel.centerXAnchor.constraint(equalTo: scrollView.centerXAnchor),
            emptyLabel.centerYAnchor.constraint(equalTo: scrollView.centerYAnchor),
        ])
        applyDockOrientation(Self.isVerticalPref)

        refreshUI()
    }

    @objc private func clickedToggleVertical() {
        let next = !isVertical
        Self.isVerticalPref = next
        applyDockOrientation(next)
        onToggleVertical?(next)
    }

    func applyDockOrientation(_ vertical: Bool) {
        isVertical = vertical
        scrollView.isVertical = vertical
        let sym = vertical ? "rectangle.bottomthird.inset.filled" : "rectangle.leftthird.inset.filled"
        dockToggleBtn.image = NSImage(systemSymbolName: sym, accessibilityDescription: dockToggleBtn.toolTip)
        dockToggleBtn.title = vertical
            ? L10n.t("collage.tray.dockBottomShort", "放到底部")
            : L10n.t("collage.tray.dockLeftShort", "左侧竖排")
        dockToggleBtn.toolTip = vertical
            ? L10n.t("collage.tray.dockBottom", "放到底部横向显示")
            : L10n.t("collage.tray.dockLeft", "放到左侧竖向显示")

        topLine.isHidden = vertical
        sideLine.isHidden = !vertical
        divider.isHidden = vertical
        sideDivider.isHidden = !vertical
        sourceBtn.isHidden = vertical
        sortPopup.isHidden = vertical
        sortDirBtn.isHidden = vertical
        unusedBtn.isHidden = vertical || activeTab != .photoBox
        fillGroup.isHidden = vertical
        counts.isHidden = vertical
        revealBtn.isHidden = vertical || activeTab != .outputBox
        addAllBtn.isHidden = vertical || activeTab != .photoBox
        importBtn.isHidden = vertical
        clearBtn.isHidden = vertical

        scrollView.hasHorizontalScroller = !vertical
        scrollView.hasVerticalScroller = vertical

        NSLayoutConstraint.deactivate(dockLayoutConstraints)
        if vertical {
            tabSeg.segmentCount = 2
            dockLayoutConstraints = [
                dockToggleBtn.topAnchor.constraint(equalTo: topAnchor, constant: 8),
                dockToggleBtn.centerXAnchor.constraint(equalTo: centerXAnchor),
                dockToggleBtn.widthAnchor.constraint(lessThanOrEqualTo: widthAnchor, constant: -10),

                tabSeg.topAnchor.constraint(equalTo: dockToggleBtn.bottomAnchor, constant: 6),
                tabSeg.centerXAnchor.constraint(equalTo: centerXAnchor),
                tabSeg.widthAnchor.constraint(lessThanOrEqualTo: widthAnchor, constant: -10),

                scrollView.topAnchor.constraint(equalTo: tabSeg.bottomAnchor, constant: 6),
                scrollView.leadingAnchor.constraint(equalTo: leadingAnchor),
                scrollView.trailingAnchor.constraint(equalTo: sideDivider.leadingAnchor),
                scrollView.bottomAnchor.constraint(equalTo: bottomAnchor, constant: -4),
            ]
        } else {
            tabSeg.segmentCount = 2
            dockLayoutConstraints = [
                tabSeg.topAnchor.constraint(equalTo: topAnchor, constant: 6),
                tabSeg.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 12),

                dockToggleBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                dockToggleBtn.leadingAnchor.constraint(equalTo: tabSeg.trailingAnchor, constant: 8),

                clearBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                clearBtn.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -12),

                revealBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                revealBtn.trailingAnchor.constraint(equalTo: clearBtn.leadingAnchor, constant: -6),

                addAllBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                addAllBtn.trailingAnchor.constraint(equalTo: clearBtn.leadingAnchor, constant: -6),

                importBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                fillGroup.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                fillGroup.trailingAnchor.constraint(equalTo: addAllBtn.leadingAnchor, constant: -6),
                importBtn.trailingAnchor.constraint(equalTo: fillGroup.leadingAnchor, constant: -6),

                scrollView.topAnchor.constraint(equalTo: tabSeg.bottomAnchor, constant: 4),
                scrollView.leadingAnchor.constraint(equalTo: leadingAnchor),
                scrollView.trailingAnchor.constraint(equalTo: trailingAnchor),
                scrollView.bottomAnchor.constraint(equalTo: bottomAnchor, constant: -4),

                sourceBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                sourceBtn.trailingAnchor.constraint(equalTo: importBtn.leadingAnchor, constant: -6),
                sortDirBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                sortDirBtn.trailingAnchor.constraint(equalTo: sourceBtn.leadingAnchor, constant: -6),
                sortDirBtn.widthAnchor.constraint(equalToConstant: 28),
                sortPopup.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                sortPopup.trailingAnchor.constraint(equalTo: sortDirBtn.leadingAnchor, constant: -2),
                unusedBtn.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                unusedBtn.trailingAnchor.constraint(equalTo: sortPopup.leadingAnchor, constant: -6),
                counts.leadingAnchor.constraint(equalTo: dockToggleBtn.trailingAnchor, constant: 10),
                counts.centerYAnchor.constraint(equalTo: tabSeg.centerYAnchor),
                counts.trailingAnchor.constraint(lessThanOrEqualTo: unusedBtn.leadingAnchor, constant: -6),
            ]
        }
        NSLayoutConstraint.activate(dockLayoutConstraints)
        if vertical { applyWidthPreference() }
        visibleCards.values.forEach { $0.removeFromSuperview() }
        visibleCards.removeAll()
        scrollView.contentView.scroll(to: .zero)
        refreshUI()
        layoutSubtreeIfNeeded()
        updateVisibleCards()
    }

    /// 即便重新打开的路径列表完全相同，旧卡片持有的位图也不能复用。
    private var previewsSuspended = false
    func discardPreviews(suspended: Bool) {
        previewsSuspended = suspended
        closePreview()
        visibleCards.values.forEach { $0.removeFromSuperview() }
        visibleCards.removeAll()
    }

    func beginSession(source: CollageTraySource?) {
        self.source = source
        cancelSourceImport()
        if window?.firstResponder === self { window?.makeFirstResponder(nil) }
        selectedIndices.removeAll()
        anchor = nil
        hideUsed = false
        unusedBtn.state = .off
        activeTab = .photoBox
        tabSeg.selectedSegment = 0
        scrollView.contentView.scroll(to: .zero)
    }

    func cancelSourceImport() {
        sourceRequest = UUID()
        sourceBtn.isEnabled = true
    }

    @objc private func clickedToggleUnused() {
        setHideUsed(unusedBtn.state == .on)
    }

    func setHideUsed(_ on: Bool) {
        guard hideUsed != on else { return }
        hideUsed = on
        unusedBtn.state = on ? .on : .off
        orderDirty = true
        let next = orderedForDisplay(rawPhotoURLs)
        let prior = Set(selectedURLs)
        let anchorURL = anchor.flatMap { photoURLs.indices.contains($0) ? photoURLs[$0] : nil }
        selectedIndices = IndexSet(next.indices.filter { prior.contains(next[$0]) })
        anchor = anchorURL.flatMap { next.firstIndex(of: $0) }
        photoURLs = next
        scrollView.contentView.scroll(to: .zero)
        refreshUI(reset: true)
        if previewView != nil { refreshPreview() }
    }

    func update(photoURLs rawURLs: [URL], outputs: [CollageOutputEntry], canvas: [URL], projectUsed: Set<URL>? = nil, selectionCount: Int) {
        let nextUsed = projectUsed ?? Set(canvas)
        let usedChanged = nextUsed != usedURLs
        usedURLs = nextUsed
        if hideUsed && usedChanged { orderDirty = true }
        let photoURLs = orderedForDisplay(rawURLs)
        let changed = activeTab == .photoBox ? photoURLs != self.photoURLs : outputs != self.outputs
        if photoURLs != self.photoURLs, !selectedIndices.isEmpty {
            let prior = Set(selectedURLs)
            let anchorURL = anchor.map { self.photoURLs[$0] }
            selectedIndices = IndexSet(photoURLs.indices.filter { prior.contains(photoURLs[$0]) })
            anchor = anchorURL.flatMap { photoURLs.firstIndex(of: $0) }
        } else if selectedIndices.isEmpty {
            anchor = nil
        }
        self.photoURLs = photoURLs
        self.rawPhotoURLs = rawURLs
        self.outputs = outputs
        canvasCount = canvas.count
        canvasSelectionCount = selectionCount
        refreshUI(reset: changed || usedChanged || visibleCards.values.first.map { $0.isOutput != (activeTab == .outputBox) } == true)
        if previewView != nil { refreshPreview() }
        loadCaptureDatesIfNeeded()
    }

    // MARK: - 排序

    /// 按当前排序方式排列一份照片列表（开启「只看未用」时同步过滤已放入任意页面的照片）。
    func orderedForDisplay(_ raw: [URL]) -> [URL] {
        if !orderDirty, raw == rawPhotoURLs { return photoURLs }
        orderDirty = false
        let sorted = CollageTraySort.sorted(raw, by: sortMode, ascending: sortAscending, dates: captureDates)
        return hideUsed ? sorted.filter { !usedURLs.contains($0) } : sorted
    }
    private var orderDirty = false

    func setSort(_ mode: CollageTraySort, ascending: Bool) {
        guard mode != sortMode || ascending != sortAscending else { return }
        sortMode = mode
        sortAscending = ascending
        CollageTraySort.save(mode, ascending: ascending)
        updateSortControls()
        reorder()
        loadCaptureDatesIfNeeded()
    }

    /// 按新顺序重排，选中项按文件保留。
    private func reorder() {
        orderDirty = true
        let list = orderedForDisplay(rawPhotoURLs)
        guard list != photoURLs else { return }
        let prior = Set(selectedURLs)
        let anchorURL = anchor.flatMap { photoURLs.indices.contains($0) ? photoURLs[$0] : nil }
        selectedIndices = IndexSet(list.indices.filter { prior.contains(list[$0]) })
        anchor = anchorURL.flatMap { list.firstIndex(of: $0) }
        photoURLs = list
        refreshUI(reset: true)
        if previewView != nil { refreshPreview() }
        // 选中项排序后可能跑出可见范围，滚回去。
        if let first = anchor ?? selectedIndices.first { scrollIndexIntoView(first) }
    }

    private func updateSortControls() {
        sortPopup.selectItem(at: sortMode.rawValue)
        let name = sortAscending ? "arrow.up" : "arrow.down"
        sortDirBtn.image = NSImage(systemSymbolName: name, accessibilityDescription: nil)
        sortDirBtn.toolTip = sortAscending ? L10n.t("collage.tray.sort.asc", "升序，点按改为降序")
                                           : L10n.t("collage.tray.sort.desc", "降序，点按改为升序")
        sortDirBtn.setAccessibilityLabel(sortDirBtn.toolTip)
    }

    @objc private func sortPopupChanged() {
        setSort(CollageTraySort(rawValue: sortPopup.indexOfSelectedItem) ?? .name, ascending: sortAscending)
    }

    @objc private func sortDirectionToggled() {
        setSort(sortMode, ascending: !sortAscending)
    }

    /// 拍摄时间在后台读（EXIF，缺省用文件日期），读完再按时间重排。
    private func loadCaptureDatesIfNeeded() {
        guard sortMode == .captureDate else { return }
        let missing = rawPhotoURLs.filter { captureDates[$0] == nil }
        guard !missing.isEmpty else {
            datesPending = false
            return
        }
        let request = UUID()
        dateRequest = request
        datesPending = true
        DispatchQueue.global(qos: .userInitiated).async { [weak self] in
            var found = [URL: Date](minimumCapacity: missing.count)
            let lock = NSLock()
            DispatchQueue.concurrentPerform(iterations: missing.count) { i in
                let date = CollageTraySort.captureDate(of: missing[i]) ?? Date(timeIntervalSince1970: 0)
                lock.lock(); found[missing[i]] = date; lock.unlock()
            }
            DispatchQueue.main.async { [weak self] in
                guard let self else { return }
                self.captureDates.merge(found) { _, new in new }
                guard self.dateRequest == request else { return }
                self.datesPending = false
                if self.sortMode == .captureDate { self.reorder() }
                self.onSortResolved?()
            }
        }
    }

    func updateSelectionCount(_ n: Int) {
        canvasSelectionCount = n
        updateHeader()
    }

    func switchTab(_ tab: Tab) {
        let changed = activeTab != tab
        if changed { closePreview() }
        if changed && hasPhotoFocus { window?.makeFirstResponder(nil) }
        activeTab = tab
        tabSeg.selectedSegment = tab.rawValue
        if changed { scrollView.contentView.scroll(to: .zero) }
        refreshUI(reset: changed)
    }

    private func updateTabSegLabels() {
        let wide = !isVertical || max(bounds.width, widthConstraint?.constant ?? widthPreference) >= 196
        lastVerticalWideLabels = wide
        if isVertical && !wide {
            tabSeg.setLabel(L10n.t("collage.tray.photosShort", "图"), forSegment: 0)
            tabSeg.setLabel(L10n.t("collage.tray.outputsShort", "品"), forSegment: 1)
        } else {
            tabSeg.setLabel(L10n.f("collage.tray.photoBoxCount", "照片盒 (%d)", photoURLs.count), forSegment: 0)
            tabSeg.setLabel(L10n.f("collage.tray.outputBoxCount", "成品盒 (%d)", outputs.count), forSegment: 1)
        }
    }

    private func refreshUI(reset: Bool = false) {
        updateTabSegLabels()
        sourceBtn.isHidden = isVertical || activeTab != .photoBox || source == nil
        importBtn.isHidden = isVertical || activeTab != .photoBox
        addAllBtn.isHidden = isVertical || activeTab != .photoBox
        revealBtn.isHidden = isVertical || activeTab != .outputBox || outputs.isEmpty
        clearBtn.isHidden = isVertical
        fillGroup.isHidden = isVertical
        counts.isHidden = isVertical || activeTab != .photoBox
        unusedBtn.isHidden = isVertical || activeTab != .photoBox || rawPhotoURLs.isEmpty
        unusedBtn.state = hideUsed ? .on : .off
        sortPopup.isHidden = isVertical || activeTab != .photoBox
        sortDirBtn.isHidden = isVertical || activeTab != .photoBox
        emptyLabel.isHidden = activeTab == .photoBox ? !photoURLs.isEmpty : !outputs.isEmpty
        emptyLabel.stringValue = activeTab == .photoBox
            ? (hideUsed && !rawPhotoURLs.isEmpty
                ? L10n.t("collage.tray.allUsed", "照片盒里的照片已全部放入画布")
                : (isVertical
                    ? L10n.t("collage.tray.emptyPhotosShort", "拖入照片")
                    : L10n.t("collage.tray.emptyPhotos", "把照片从访达拖到这里，或点右上角「+ 导入照片…」")))
            : (isVertical
                ? L10n.t("collage.tray.emptyOutputsShort", "暂无成品")
                : L10n.t("collage.tray.emptyOutputs", "存入成品盒后可拖回画布复用"))
        if reset {
            visibleCards.values.forEach { $0.removeFromSuperview() }
            visibleCards.removeAll()
        }
        updateHeader()
        updateVisibleCards()
    }

    private func updateHeader() {
        counts.stringValue = L10n.f("collage.trayFix.counts", "画布 %d · 选中 %d", canvasCount, canvasSelectionCount)
        counts.toolTip = counts.stringValue
        addAllBtn.title = selectedIndices.isEmpty
            ? L10n.t("collage.tray.addAll", "全部放入画布")
            : L10n.f("collage.trayFix.place", "放入选中 %d 张", selectedIndices.count)
        addAllBtn.isEnabled = !photoURLs.isEmpty
        let canFill = activeTab == .photoBox && emptyFrameCount > 0
        fillBtn.isHidden = !canFill
        matchBtn.isHidden = !canFill
        fillBtn.title = selectedIndices.isEmpty
            ? L10n.t("tpl.fill", "按顺序填入")
            : L10n.f("tpl.fill.selected", "按顺序填入选中 %d 张", selectedIndices.count)
        fillBtn.isEnabled = !photoURLs.isEmpty
        fillBtn.toolTip = L10n.f("tpl.fill.tip", "还有 %d 个空相框，按编号依次放入照片", emptyFrameCount)
    }

    override func layout() {
        super.layout()
        if isVertical {
            let wide = bounds.width >= 196
            if wide != lastVerticalWideLabels { updateTabSegLabels() }
        }
        updateVisibleCards()
    }

    /// 以可见区高度扣除常驻滚动条，只创建可见范围及两侧少量预加载卡片。
    @objc private func updateVisibleCards() {
        let clip = scrollView.contentView
        guard !previewsSuspended, !adjustingStrip, clip.bounds.width > 0, clip.bounds.height > 0 else { return }
        adjustingStrip = true
        defer { adjustingStrip = false }
        let n = activeTab == .photoBox ? photoURLs.count : outputs.count
        if isVertical {
            let edge: CGFloat = 8
            let spacing: CGFloat = 8
            let cardW: CGFloat = max(68, min(340, floor(clip.bounds.width - 16)))
            let cardH: CGFloat = (cardW * CollageTrayScrollView.baseCardHeight / CollageTrayScrollView.baseCardWidth).rounded()
            let strideY: CGFloat = cardH + spacing
            var scrollRatio: CGFloat?
            if abs(cardW - verticalCardWidth) > 0.5 {
                let oldH = (verticalCardWidth * CollageTrayScrollView.baseCardHeight / CollageTrayScrollView.baseCardWidth).rounded()
                let oldStride = max(1, oldH + spacing)
                scrollRatio = strideY / oldStride
                verticalCardWidth = cardW
            }
            let thumbPixel = cardW * 2 > 420 ? 640 : (cardW * 2 > 200 ? 400 : 200)
            let totalH = max(clip.bounds.height, CGFloat(n) * strideY - spacing + edge * 2)
            let size = NSSize(width: clip.bounds.width, height: totalH)
            if content.frame.size != size {
                content.setFrameSize(size)
                scrollView.reflectScrolledClipView(clip)
            }
            if let scrollRatio {
                let maxY = max(0, totalH - clip.bounds.height)
                clip.scroll(to: NSPoint(x: 0, y: min(maxY, max(0, clip.bounds.minY * scrollRatio))))
                scrollView.reflectScrolledClipView(clip)
            }
            let lo = max(0, min(n, Int((clip.bounds.minY - edge) / strideY) - 2))
            let hi = max(lo, min(n, Int(clip.bounds.maxY / strideY) + 3))
            let range = lo..<hi
            for i in visibleCards.keys where !range.contains(i) {
                visibleCards.removeValue(forKey: i)?.removeFromSuperview()
            }
            for i in range {
                let card: CollageTrayItemView
                if let existing = visibleCards[i] { card = existing }
                else {
                    card = makeCard(at: i)
                    visibleCards[i] = card
                    content.addSubview(card)
                }
                let frame = NSRect(x: floor((size.width - cardW) / 2), y: edge + CGFloat(i) * strideY,
                                   width: cardW, height: cardH)
                if card.frame != frame { card.frame = frame }
                card.raiseThumbPixel(thumbPixel)
                card.setState(selected: activeTab == .photoBox && selectedIndices.contains(i),
                              used: activeTab == .photoBox && usedURLs.contains(card.url))
            }
            return
        }
        let edge = scrollView.inset
        // 托盘拉高后卡片按高度放大，宽度不小于原来的 78。
        let height = min(280, max(1, clip.bounds.height - 4))
        let newCardWidth = max(CollageTrayScrollView.baseCardWidth,
                               (height * CollageTrayScrollView.baseCardWidth / CollageTrayScrollView.baseCardHeight).rounded())
        var scrollRatio: CGFloat?
        if abs(newCardWidth - scrollView.cardWidth) > 0.5 {
            scrollRatio = (newCardWidth + scrollView.spacing) / strideWidth
            scrollView.cardWidth = newCardWidth
        }
        let thumbPixel = newCardWidth * 2 > 420 ? 640 : (newCardWidth * 2 > 200 ? 400 : 200)
        let width = CGFloat(n) * strideWidth - scrollView.spacing + 2 * edge
        let size = NSSize(width: max(clip.bounds.width, width), height: clip.bounds.height)
        if content.frame.size != size { content.setFrameSize(size) }
        if let scrollRatio {
            clip.scroll(to: NSPoint(x: max(0, clip.bounds.minX * scrollRatio), y: clip.bounds.minY))
            scrollView.reflectScrolledClipView(clip)
        }
        let lo = max(0, min(n, Int((clip.bounds.minX - edge) / strideWidth) - 2))
        let hi = max(lo, min(n, Int(clip.bounds.maxX / strideWidth) + 3))
        let range = lo..<hi
        for i in visibleCards.keys where !range.contains(i) {
            visibleCards.removeValue(forKey: i)?.removeFromSuperview()
        }
        for i in range {
            let card: CollageTrayItemView
            if let existing = visibleCards[i] { card = existing }
            else {
                card = makeCard(at: i)
                visibleCards[i] = card
                content.addSubview(card)
            }
            let frame = NSRect(x: edge + CGFloat(i) * strideWidth, y: floor((size.height - height) / 2),
                               width: scrollView.cardWidth, height: height)
            if card.frame != frame { card.frame = frame }
            card.raiseThumbPixel(thumbPixel)
            card.setState(selected: activeTab == .photoBox && selectedIndices.contains(i),
                          used: activeTab == .photoBox && usedURLs.contains(card.url))
        }
    }

    private func makeCard(at index: Int) -> CollageTrayItemView {
        if activeTab == .outputBox {
            let e = outputs[index]
            let card = CollageTrayItemView(url: e.url, subtitle: e.name, isOutput: true,
                                           outputEntryID: e.id, isReusableGroup: e.reusableGroup != nil)
            card.onDoubleClick = { [weak self] in self?.onDoubleClickItem?(e.url, e.id) }
            card.onDelete = { [weak self] in self?.onDeleteOutputID?(e.id) }
            return card
        }
        let url = photoURLs[index]
        let card = CollageTrayItemView(url: url, subtitle: url.deletingPathExtension().lastPathComponent, isOutput: false)
        card.onDoubleClick = { [weak self] in self?.onDoubleClickItem?(url, nil) }
        card.onDelete = { [weak self] in self?.onDeletePhotoBoxURL?(url) }
        card.onUseAsBackground = { [weak self] in self?.onUseAsBackground?(url) }
        card.fillMenuTitle = { [weak self] in
            guard let self, self.emptyFrameCount > 0 else { return nil }
            return L10n.t("tpl.fill", "按顺序填入")
        }
        card.onFillInOrder = { [weak self] in
            guard let self else { return }
            if !self.selectedIndices.contains(index) { self.selectPhoto(index, modifiers: []) }
            self.onFillInOrder?()
        }
        card.onSelect = { [weak self] modifiers in self?.selectPhoto(index, modifiers: modifiers) }
        card.dragURLs = { [weak self] in
            guard let self, self.selectedIndices.contains(index) else { return [url] }
            return self.selectedURLs
        }
        return card
    }

    private func selectPhoto(_ index: Int, modifiers: NSEvent.ModifierFlags) {
        guard activeTab == .photoBox, photoURLs.indices.contains(index) else { return }
        window?.makeFirstResponder(self)
        let additive = modifiers.contains(.command) || modifiers.contains(.control)
        if modifiers.contains(.shift), let anchor {
            if !additive { selectedIndices.removeAll() }
            selectedIndices.insert(integersIn: min(index,anchor)...max(index,anchor))
        } else {
            if !additive { selectedIndices.removeAll() }
            if additive && selectedIndices.contains(index) { selectedIndices.remove(index) }
            else { selectedIndices.insert(index) }
            anchor = index
        }
        updateHeader()
        updateVisibleCards()
        if previewView != nil { refreshPreview() }
    }

    func selectAllPhotos() {
        selectedIndices = IndexSet(integersIn: photoURLs.indices)
        anchor = selectedIndices.first
        updateHeader()
        updateVisibleCards()
    }

    private func movePhotoSelection(right: Bool) {
        guard !photoURLs.isEmpty else { return }
        let index: Int
        if previewView != nil, let current = previewIndex {
            index = current + (right ? 1 : -1)
        } else if let current = right ? selectedIndices.last : selectedIndices.first {
            index = current + (right ? 1 : -1)
        } else {
            // Esc 清空选区后，从当前可见的照片开始，不跳回列表开头。
            let visible = scrollView.contentView.bounds
            let edge = right ? visible.minX : visible.maxX - scrollView.cardWidth
            let position = (edge - scrollView.inset) / strideWidth
            index = Int(right ? ceil(position) : floor(position))
        }
        let target = min(photoURLs.count - 1, max(0, index))
        selectPhoto(target, modifiers: [])
        scrollIndexIntoView(target)
    }

    private func scrollIndexIntoView(_ target: Int) {
        // 目标可能在虚拟化范围外，用文档坐标滚动并给选中框留出间距。
        if isVertical {
            let cardH = (verticalCardWidth * CollageTrayScrollView.baseCardHeight / CollageTrayScrollView.baseCardWidth).rounded()
            let strideY = cardH + 8
            let y = 8 + CGFloat(target) * strideY - 4
            content.scrollToVisible(NSRect(x: 0, y: y, width: content.bounds.width, height: strideY))
            return
        }
        let x = scrollView.inset + CGFloat(target) * strideWidth - scrollView.spacing / 2
        content.scrollToVisible(NSRect(x: x, y: 0,
                                       width: strideWidth, height: content.bounds.height))
    }

    // MARK: - 大图预览（空格）

    var isPreviewOpen: Bool { previewView != nil }
    var previewURL: URL? { previewView?.url }

    private var previewIndex: Int? {
        if let anchor, photoURLs.indices.contains(anchor), selectedIndices.contains(anchor) { return anchor }
        return selectedIndices.first(where: { photoURLs.indices.contains($0) })
    }

    func togglePreview() { previewView == nil ? openPreview() : closePreview() }

    func openPreview() {
        guard previewView == nil, activeTab == .photoBox, !photoURLs.isEmpty, let host = superview else { return }
        if selectedIndices.isEmpty {
            window?.makeFirstResponder(self)
            movePhotoSelection(right: true)
        }
        guard previewIndex != nil else { return }
        let view = CollageTrayPreviewView()
        view.onClose = { [weak self] in self?.closePreview() }
        view.translatesAutoresizingMaskIntoConstraints = false
        host.addSubview(view, positioned: .above, relativeTo: nil)
        if isVertical {
            NSLayoutConstraint.activate([
                view.topAnchor.constraint(equalTo: host.topAnchor, constant: Self.toolbarInset),
                view.leadingAnchor.constraint(equalTo: trailingAnchor),
                view.trailingAnchor.constraint(equalTo: host.trailingAnchor),
                view.bottomAnchor.constraint(equalTo: host.bottomAnchor),
            ])
        } else {
            NSLayoutConstraint.activate([
                view.topAnchor.constraint(equalTo: host.topAnchor, constant: Self.toolbarInset),
                view.leadingAnchor.constraint(equalTo: host.leadingAnchor),
                view.trailingAnchor.constraint(equalTo: host.trailingAnchor),
                view.bottomAnchor.constraint(equalTo: topAnchor),
            ])
        }
        previewView = view
        refreshPreview()
    }

    func closePreview() {
        guard let view = previewView else { return }
        previewView = nil
        view.cancel()
        view.removeFromSuperview()
    }

    private func refreshPreview() {
        guard let view = previewView else { return }
        guard let index = previewIndex else { closePreview(); return }
        view.show(url: photoURLs[index], position: index + 1, total: photoURLs.count)
        view.prefetch([index + 1, index - 1].filter { photoURLs.indices.contains($0) }.map { photoURLs[$0] })
    }

    override func resignFirstResponder() -> Bool {
        closePreview()
        return super.resignFirstResponder()
    }

    // MARK: - 拖动分隔条调整托盘高度

    /// 当前窗口允许的最大高度，保证画布区至少还剩 minCanvasHeight。
    var maxAllowedHeight: CGFloat {
        let content = window?.contentView?.bounds.height ?? 900
        return max(Self.minHeight, min(Self.maxHeight, content - Self.toolbarInset - Self.minCanvasHeight))
    }

    /// 偏好高度夹在当前窗口允许范围内后应用。
    func applyHeightPreference() {
        let h = min(max(Self.minHeight, heightPreference), maxAllowedHeight)
        if let c = heightConstraint, abs(c.constant - h) > 0.5 { c.constant = h }
    }

    /// 自测用：把托盘横向滚到指定位置，等同用户拖滚动条。
    func debugScroll(toX x: CGFloat) {
        let clip = scrollView.contentView
        clip.scroll(to: NSPoint(x: x, y: clip.bounds.origin.y))
        scrollView.reflectScrolledClipView(clip)
    }
    var debugContentWidth: CGFloat { (scrollView.documentView?.frame.width ?? 0) - scrollView.contentView.bounds.width }

    #if DEBUG
    var debugScrollY: CGFloat { scrollView.contentView.bounds.origin.y }
    var debugMaxScrollY: CGFloat { max(0, (scrollView.documentView?.frame.height ?? 0) - scrollView.contentView.bounds.height) }
    func debugScrollVertical(toY y: CGFloat) {
        let clip = scrollView.contentView
        let clamped = min(max(0, y), debugMaxScrollY)
        clip.scroll(to: NSPoint(x: 0, y: clamped))
        scrollView.reflectScrolledClipView(clip)
        updateVisibleCards()
    }
    #endif

    func setTrayHeight(_ height: CGFloat) {
        heightPreference = min(max(Self.minHeight, height), Self.maxHeight)
        UserDefaults.standard.set(Double(heightPreference), forKey: CollageTraySort.heightKey)
        applyHeightPreference()
    }

    private var dragStartHeight: CGFloat = 0
    private func dragHeight(delta: CGFloat, ended: Bool) {
        if delta == 0, !ended { dragStartHeight = heightConstraint?.constant ?? bounds.height; return }
        setTrayHeight(min(dragStartHeight + delta, maxAllowedHeight))
    }

    // MARK: - 拖动竖向分隔条调整托盘宽度

    /// 当前窗口允许的最大宽度，保证画布区至少还剩 minCanvasWidth。
    var maxAllowedWidth: CGFloat {
        let contentW = window?.contentView?.bounds.width ?? 1280
        let leftOffset = max(frame.minX, 243)
        let rightInspector: CGFloat = 269
        return max(Self.minWidth, min(Self.maxWidth, contentW - leftOffset - rightInspector - Self.minCanvasWidth))
    }

    func applyWidthPreference() {
        let w = min(max(Self.minWidth, widthPreference), maxAllowedWidth)
        if let c = widthConstraint, abs(c.constant - w) > 0.5 { c.constant = w }
    }

    func setTrayWidth(_ width: CGFloat) {
        widthPreference = min(max(Self.minWidth, width), Self.maxWidth)
        UserDefaults.standard.set(Double(widthPreference), forKey: Self.widthKey)
        applyWidthPreference()
    }

    private var dragStartWidth: CGFloat = 0
    private func dragWidth(delta: CGFloat, ended: Bool) {
        if delta == 0, !ended { dragStartWidth = widthConstraint?.constant ?? bounds.width; return }
        setTrayWidth(min(dragStartWidth + delta, maxAllowedWidth))
    }

    override func viewDidMoveToWindow() {
        super.viewDidMoveToWindow()
        NotificationCenter.default.removeObserver(self, name: NSWindow.didResizeNotification, object: nil)
        guard let window else { return }
        NotificationCenter.default.addObserver(self, selector: #selector(windowResized),
                                               name: NSWindow.didResizeNotification, object: window)
        applyHeightPreference()
        applyWidthPreference()
    }

    @objc private func windowResized() {
        applyHeightPreference()
        applyWidthPreference()
    }

    override func keyDown(with event: NSEvent) {
        let plain = event.modifierFlags.intersection([.shift, .control, .option, .command]).isEmpty
        if event.keyCode == 49, plain, hasPhotoFocus, !event.isARepeat {
            togglePreview()
        } else if event.keyCode == 53, previewView != nil {
            closePreview()
        } else if hasPhotoFocus, plain,
                  event.keyCode == 123 || event.keyCode == 124 || (isVertical && (event.keyCode == 125 || event.keyCode == 126)) {
            let next = event.keyCode == 124 || event.keyCode == 125
            movePhotoSelection(right: next)
        } else if event.keyCode == 53 {
            selectedIndices.removeAll()
            anchor = nil
            updateHeader()
            updateVisibleCards()
        } else if event.keyCode == 36 && !selectedIndices.isEmpty { clickedAddAll() }
        else if (event.keyCode == 51 || event.keyCode == 117), plain, hasPhotoFocus, !selectedIndices.isEmpty {
            onDeletePhotoBoxURLs?(selectedURLs)
        }
        else { super.keyDown(with: event) }
    }

    @objc private func tabChanged() {
        let tab = Tab(rawValue: tabSeg.selectedSegment) ?? .photoBox
        switchTab(tab)
        onSelectTab?(tab)
    }

    @objc private func clickedSource(_ item: NSMenuItem) {
        guard let source, sourceBtn.isEnabled else { return }
        let filtered = item.tag == 1
        sourceBtn.isEnabled = false
        let request = UUID()
        sourceRequest = request
        DispatchQueue.global(qos: .userInitiated).async { [weak self] in
            let list = (filtered ? source.filtered() : source.folder()).filter { !Video.isVideo($0) }
            DispatchQueue.main.async { [weak self] in
                guard let self, self.sourceRequest == request else { return }
                self.sourceBtn.isEnabled = true
                self.onAddSource?(list)
            }
        }
    }

    @objc private func clickedImport() { onImportPhotos?() }
    @objc private func clickedAddAll() {
        if selectedIndices.isEmpty { onAddAllToCanvas?() }
        else { onAddSelected?(selectedURLs) }
    }
    @objc private func clickedFill() { onFillInOrder?() }
    @objc private func toggledMatch() { CollageFillOrder.matchOrientation = matchBtn.state == .on }
    @objc private func clickedReveal() { onRevealOutputs?() }
    @objc private func clickedClear() { onClearCurrentTab?() }

    // MARK: - 访达直接拖图进照片盒

    override func draggingEntered(_ sender: NSDraggingInfo) -> NSDragOperation {
        let urls = droppedFileURLs(from: sender)
        guard !urls.isEmpty else { return [] }
        layer?.borderWidth = 2
        layer?.borderColor = NSColor.controlAccentColor.cgColor
        return .copy
    }

    override func draggingExited(_ sender: NSDraggingInfo?) {
        layer?.borderWidth = 0
    }

    override func performDragOperation(_ sender: NSDraggingInfo) -> Bool {
        layer?.borderWidth = 0
        let urls = droppedFileURLs(from: sender)
        guard !urls.isEmpty else { return false }
        onDropExternalToPhotoBox?(urls)
        return true
    }

    private func droppedFileURLs(from info: NSDraggingInfo) -> [URL] {
        guard let objs = info.draggingPasteboard.readObjects(forClasses: [NSURL.self],
                                                             options: [.urlReadingFileURLsOnly: true]) as? [URL] else {
            return []
        }
        return objs.filter { u in
            var isDir: ObjCBool = false
            return !Video.isVideo(u) && FileManager.default.fileExists(atPath: u.path, isDirectory: &isDir) && !isDir.boolValue
        }
    }
}

/// 画布与托盘之间的分隔条，上下拖动调整托盘高度。
final class CollageTrayDivider: NSView {
    /// (相对按下位置向上的位移, 是否结束)。按下时回调 (0, false)。
    var onDrag: ((CGFloat, Bool) -> Void)?
    private var startY: CGFloat = 0

    override var acceptsFirstResponder: Bool { false }
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }
    override func resetCursorRects() { addCursorRect(bounds, cursor: .resizeUpDown) }

    override func mouseDown(with event: NSEvent) {
        startY = event.locationInWindow.y
        onDrag?(0, false)
    }

    override func mouseDragged(with event: NSEvent) {
        onDrag?(event.locationInWindow.y - startY, false)
    }

    override func mouseUp(with event: NSEvent) {
        onDrag?(event.locationInWindow.y - startY, true)
    }
}

/// 竖向照片盒与画布之间的分隔条，左右拖动调整宽度并缩放缩略图。
final class CollageTrayVerticalDivider: NSView {
    /// (相对按下位置向右的位移, 是否结束)。按下时回调 (0, false)。
    var onDrag: ((CGFloat, Bool) -> Void)?
    private var startX: CGFloat = 0
    private var hovered = false { didSet { needsDisplay = true } }
    private var dragging = false { didSet { needsDisplay = true } }
    private var trackingArea: NSTrackingArea?

    override var acceptsFirstResponder: Bool { false }
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }
    override func resetCursorRects() { addCursorRect(bounds, cursor: .resizeLeftRight) }

    override func updateTrackingAreas() {
        super.updateTrackingAreas()
        if let ta = trackingArea { removeTrackingArea(ta) }
        let ta = NSTrackingArea(rect: bounds, options: [.mouseEnteredAndExited, .activeInKeyWindow], owner: self, userInfo: nil)
        addTrackingArea(ta)
        trackingArea = ta
    }

    override func mouseEntered(with event: NSEvent) { hovered = true }
    override func mouseExited(with event: NSEvent) { hovered = false }

    override func draw(_ dirtyRect: NSRect) {
        if hovered || dragging {
            let bar = NSRect(x: bounds.maxX - 2, y: 0, width: 2, height: bounds.height)
            NSColor.controlAccentColor.withAlphaComponent(dragging ? 0.9 : 0.65).setFill()
            bar.fill()
        }
        let pillH: CGFloat = 28
        let pill = NSRect(x: bounds.maxX - 3.5, y: (bounds.height - pillH) / 2, width: 2.5, height: pillH)
        let color = (hovered || dragging)
            ? NSColor.controlAccentColor.withAlphaComponent(0.95)
            : NSColor(white: 1, alpha: 0.24)
        color.setFill()
        NSBezierPath(roundedRect: pill, xRadius: 1.25, yRadius: 1.25).fill()
    }

    override func mouseDown(with event: NSEvent) {
        startX = event.locationInWindow.x
        dragging = true
        onDrag?(0, false)
    }

    override func mouseDragged(with event: NSEvent) {
        onDrag?(event.locationInWindow.x - startX, false)
    }

    override func mouseUp(with event: NSEvent) {
        dragging = false
        onDrag?(event.locationInWindow.x - startX, true)
    }
}
