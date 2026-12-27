import AppKit
import CoreGraphics
import Foundation

/// 顶栏蓝色主按钮：无边框自绘圆角底色，左右对称内边距 10pt，避免图标贴边。
private final class CollagePrimaryButtonCell: NSButtonCell {
    override func drawInterior(withFrame cellFrame: NSRect, in controlView: NSView) {
        super.drawInterior(withFrame: cellFrame.insetBy(dx: 10, dy: 0), in: controlView)
    }
}

private final class CollagePrimaryButton: NSButton {
    override class var cellClass: AnyClass? {
        get { CollagePrimaryButtonCell.self }
        set {}
    }

    override var intrinsicContentSize: NSSize {
        let s = super.intrinsicContentSize
        return NSSize(width: max(74, ceil(s.width) + 20), height: 24)
    }
}

/// 拼图工作台主窗口（三模式：模板网格 / 底图自由拼 / 长图拼接 + 底部共享照片盒与成品盒）
final class CollageWindowController: NSWindowController, CollageCanvasViewDelegate, NSWindowDelegate {
    static let shared = CollageWindowController()

    /// 对外统一入口（看图菜单、胶片条右键、工作台右键均从这里进入）
    static func open(photoURLs: [URL], initialCanvasURLs: [URL]? = nil, from parentWindow: NSWindow? = nil, source: CollageTraySource? = nil) {
        shared.openPrepared(photoURLs: photoURLs, initialCanvasURLs: initialCanvasURLs, parent: parentWindow, source: source)
    }

    // MARK: - 文档与历史栈

    /// 当前页（或正在编辑的模板页）。多页项目里的其他页由 `pages` 管理。
    internal(set) var state = CollageDocumentState() {
        didSet {
            // 重新打开草稿或撤销、重做时，纸纹选择器跟随文档。单独浏览分组不改文档。
            if state.background != oldValue.background, case .paper(let style) = state.background {
                showFestivePapers = style.isFestive
            }
            // 模板页副本只由页面管理器给出，不随撤销回到旧版本。
            let layer = pages.layerForCurrent()
            if state.masterLayer != layer { state.masterLayer = layer }
            pages.currentStateChanged()
        }
    }
    /// 多页项目：页面、模板页、页面级撤销。
    private(set) lazy var pages = CollagePageManager(controller: self)
    var undoStack: [CollageDocumentState] = [] {
        didSet { pages.undoStackChanged(old: oldValue.count, new: undoStack.count) }
    }
    var redoStack: [CollageDocumentState] = []
    /// 最近一次「用模板新建」记下的撤销步骤，提示条上的「撤销」用它。
    var lastDocumentStepID: UUID?
    private(set) var photoBoxURLs: [URL] = []
    private var photoBoxPaths = Set<String>()

    /// 自由拼模式多选集合；模板/长图单选索引；组合内部编辑 ID
    private(set) var selectedIDs: Set<UUID> = []
    private(set) var selectedIndex: Int? = nil
    private(set) var editingGroupID: UUID? = nil

    /// 连续滑块拖拽起始快照（修复滑块拖拽撤销丢失或爆炸的问题）
    var sliderDragStartState: CollageDocumentState? = nil
    var bgColorSessionID: UUID? = nil
    var bgColorDragStartState: CollageDocumentState? = nil
    weak var bgColorSwatchRef: CollageColorSwatchButton?
    weak var bgHexFieldRef: NSTextField?

    /// 自由画布内局部自定义行列与默认间距
    private var selectionScale: (ids: Set<UUID>, frames: [CGRect], percent: CGFloat)?
    private var selectionAspectBounds: (original: [UUID: CGRect], result: [UUID: CGRect])?
    private var scaleFromPage = false
    private var localSpacingH: CGFloat = 24
    private var localSpacingV: CGFloat = 24
    private var positionFields: [CollagePositionField: CollageNumericField] = [:]
    private var sizeRatioLocked = false
    private var lockSelection: Set<UUID> = []

    var undoCount: Int { undoStack.count }
    var redoCount: Int { redoStack.count }

    private enum BgTab: Int {
        case paper = 0
        case solid = 1
        case gradient = 2
        case local = 3
    }
    private var activeBgTab: BgTab = .paper
    private var showFestivePapers = false
    private static let backgroundsPerPage = 36
    private var backgroundPage = 0

    // MARK: - 核心子视图

    private let topBar = NSView()
    private let modeSeg = NSSegmentedControl(labels: ["", "", ""], trackingMode: .selectOne, target: nil, action: nil)
    private let ratioPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    private let stripDirTopSeg = NSSegmentedControl(labels: ["", ""], trackingMode: .selectOne, target: nil, action: nil)
    private let sizeReadout = NSTextField(labelWithString: "")

    private let zoomOutBtn = NSButton()
    private let zoomReadoutBtn = NSButton()
    private let zoomInBtn = NSButton()
    private let zoomFitBtn = NSButton()

    private let undoBtn = NSButton()
    private let redoBtn = NSButton()
    private let rulersBtn = NSButton()
    private let previewBtn = NSButton()
    private let copyBtn = NSButton()
    private let toOutputBoxBtn = NSButton()
    let exportBtn: NSButton = CollagePrimaryButton()
    private var toolbarTitleWidths = [NSButton: CGFloat]()
    private var expandedDirectionWidth: CGFloat = 0

    private let leftScroll = NSScrollView()
    private let leftStack = NSStackView()
    private let rightScroll = NSScrollView()
    let rightStack = NSStackView()

    let canvasView = CollageCanvasView()
    private let canvasHintLabel = NSTextField(labelWithString: "")
    let toastPill = NSView()
    let toastLabel = NSTextField(labelWithString: "")
    /// 带「撤销」按钮的提示条，删除类操作用。
    let undoToast = CollageUndoToastView()
    private var toastTimer: Timer?

    let trayDock = CollageTrayDockView()

    // 自测的右键菜单和窗口按键也必须使用独立剪贴板。
    let imagePasteboard: NSPasteboard = QuietTest.on ? .withUniqueName() : .general
    // 高分辨率 PNG 和 TIFF 编码可能占用较多内存。串行处理，快速连按时只保留最后一次等待中的请求。
    let copyQueue: OperationQueue = {
        let queue = OperationQueue()
        queue.maxConcurrentOperationCount = 1
        queue.qualityOfService = .userInitiated
        return queue
    }()
    private var copyRequest = 0
    private var localCopy: CollageLocalCopy?
    private var pendingCopy: (name: NSPasteboard.Name, change: Int)?
    private var pendingPaste: URL?
    private(set) var copyProgressVisible = false
    var copyInProgress: Bool { pendingCopy != nil }
    var lastCopyMessage = ""
    private var showingSelectionActions: Bool?
    private(set) var activeExportPanel: CollageExportPanel?

    private var isBuilt = false
    private var cachePressureSource: DispatchSourceMemoryPressure?

    private init() {
        let win = CollageWindow(
            contentRect: NSRect(x: 0, y: 0, width: 1320, height: 840),
            styleMask: [.titled, .closable, .miniaturizable, .resizable],
            backing: .buffered,
            defer: false
        )
        win.title = L10n.t("collage.winTitle", "拼图工作台")
        win.minSize = NSSize(width: 1060, height: 680)
        win.isReleasedWhenClosed = false
        win.appearance = NSAppearance(named: .darkAqua)
        super.init(window: win)
        win.collageController = self
        win.delegate = self
        NotificationCenter.default.addObserver(self, selector: #selector(closeDraft), name: NSWindow.willCloseNotification, object: win)
        NotificationCenter.default.addObserver(self, selector: #selector(closeDraft), name: NSApplication.willTerminateNotification, object: nil)
        let pressure = DispatchSource.makeMemoryPressureSource(eventMask: [.warning, .critical], queue: .main)
        pressure.setEventHandler { [weak self, weak pressure] in
            self?.handlePreviewPressure(critical: pressure?.data.contains(.critical) == true)
        }
        pressure.resume()
        cachePressureSource = pressure
        buildUI()

        NotificationCenter.default.addObserver(
            self, selector: #selector(bgLibraryDidChange),
            name: CollageBackgroundLibrary.didChangeNotification, object: nil
        )
        NotificationCenter.default.addObserver(
            self, selector: #selector(outputStoreDidChange),
            name: CollageOutputStore.didChangeNotification, object: nil
        )
    }

    required init?(coder: NSCoder) { fatalError() }

    // MARK: - 启动并装入当前照片（修复 Bug 2：绝不截断用户选中的多张照片）

    // MARK: - 最近在拼

    private(set) var draftInfo: CollageDraftInfo?
    private static weak var activeEditor: CollageWindowController?
    static var activeDraftID: UUID? { activeEditor?.draftInfo?.id }

    private func updateDraftTitle() {
        let title = L10n.t("collage.winTitle", "拼图工作台")
        window?.title = draftInfo.map { $0.name + " — " + title } ?? title
    }

    private func beginDraft(_ info: CollageDraftInfo) {
        draftInfo = info
        Self.activeEditor = self
        updateDraftTitle()
        window?.subtitle = L10n.t("draft.saved", "已存到本机")
    }

    // Commit edits, not the intermediate frames of a drag. Only the preview is debounced.
    func checkpoint() {
        guard let store = CollageDraftStore.shared, var info = draftInfo else { return }
        info.mode = state.mode
        info.pageCount = pages.pageCount > 1 ? pages.pageCount : nil
        info.edited = Date()
        info.revision = UUID()
        draftInfo = info
        window?.subtitle = L10n.t("draft.saving", "正在保存…")
        var snapshot = CollageDraft(info: info, state: state, photos: photoBoxURLs)
        snapshot.state.masterLayer = nil
        snapshot.project = pages.persistableProject()
        store.save(snapshot) { [weak self] error in
            guard let self, self.draftInfo?.revision == snapshot.info.revision else { return }
            self.window?.subtitle = error == nil ? L10n.t("draft.saved", "已存到本机")
                                                 : L10n.t("draft.failed", "草稿未能保存")
            if let error { self.showToast(error.localizedDescription) }
            CollageDraftBrowser.refreshIfVisible()
        }
    }

    private func flushDraft() -> Bool {
        guard let store = CollageDraftStore.shared, draftInfo != nil else { return true }
        do {
            do { try store.flush() }
            catch { checkpoint(); try store.flush() }
            return true
        } catch {
            let alert = NSAlert()
            alert.messageText = L10n.t("draft.failed", "草稿未能保存")
            alert.informativeText = error.localizedDescription
            alert.addButton(withTitle: L10n.t("alert.cancel", "取消"))
            alert.addButton(withTitle: L10n.t("draft.discard", "放弃未保存的修改"))
            return alert.runModal() == .alertSecondButtonReturn
        }
    }

    private func endDraft() {
        pendingPaste = nil
        guard let info = draftInfo else { return }
        CollageDraftStore.shared?.finish(info.id)
        draftInfo = nil
        Self.activeEditor = nil
        window?.subtitle = ""
        updateDraftTitle()
    }

    static func canQuit() -> Bool { activeEditor?.flushDraft() ?? true }

    func windowShouldClose(_ sender: NSWindow) -> Bool { flushDraft() }

    /// 切到别的窗口时松开的空格收不到 keyUp。
    func windowDidResignKey(_ notification: Notification) { canvasView.endSpacePan() }

    @objc private func closeDraft() {
        cancelOpening()
        trayDock.cancelSourceImport()
        endDraft()
        resetDocumentPreviews(closing: true)
        CollageDraftBrowser.refreshIfVisible()
    }

    private func resetDocumentPreviews(closing: Bool = false) {
        // willClose 之后 AppKit 还可能执行最后一次 layout/draw，直到新文档装入前不再请求图片。
        canvasView.previewsSuspended = closing
        trayDock.discardPreviews(suspended: closing)
        pages.discardThumbnails()
        canvasView.discardMasterPreview()
        CollageRenderer.clearPreviewCache()
    }

    func handlePreviewPressure(critical: Bool) {
        // 警告时让系统按需淘汰共享缓存。严重时才清空共享缓存并中止旧解码。
        CollageRenderer.releasePinned()
        if critical {
            let needsReload = CollageRenderer.hasPendingPreviews || !canvasView.masterLayerReady
            CollageRenderer.clearPreviewCache()
            canvasView.discardMasterPreview()
            if needsReload && window?.isVisible == true { canvasView.needsDisplay = true }
        }
    }

    func didRenameDraft(_ info: CollageDraftInfo) {
        guard draftInfo?.id == info.id else { return }
        draftInfo?.name = info.name
        updateDraftTitle()
    }

    func didDeleteDraft(_ id: UUID) {
        guard draftInfo?.id == id else { return }
        endDraft()
        window?.orderOut(nil)
        cancelOpening()
        resetDocumentPreviews(closing: true)
        trayDock.beginSession(source: nil)
        photoBoxURLs.removeAll()
        photoBoxPaths.removeAll()
        resetEditingState()
        state = CollageDocumentState()
        canvasView.state = state
        refreshTray()
    }

    func resetEditingState() {
        closeCanvasTextEditor(refocusCanvas: false)
        pendingPaste = nil
        pages.reset()
        undoStack.removeAll()
        redoStack.removeAll()
        selectedIDs = []
        selectedIndex = nil
        editingGroupID = nil
        sliderDragStartState = nil
        selectionScale = nil
        selectionAspectBounds = nil
        canvasView.isEditingContent = false
    }

    func resumeDraft(_ id: UUID, from parent: NSWindow?) throws {
        guard let store = CollageDraftStore.shared, window?.attachedSheet == nil else {
            throw CocoaError(.userCancelled)
        }
        if draftInfo?.id == id {
            cancelOpening()
            resetDocumentPreviews()
            pages.scheduleThumbs()
            refreshTray()
            canvasView.needsDisplay = true
            showWindowNear(parent)
            return
        }
        let result = try store.load(id)
        let doc = result.draft.state
        if !CollageProGate.isUnlocked && (doc.mode.isPro || doc.background.isPro ||
            (doc.mode == .template && doc.activeTemplateSpec.isPro)) {
            CollageProGate.require(in: parent) { [weak self] in
                guard CollageProGate.isUnlocked else { return }
                do { try self?.resumeDraft(id, from: parent); parent?.orderOut(nil) }
                catch { NSApp.presentError(error) }
            }
            throw CocoaError(.userCancelled)
        }
        guard flushDraft() else { throw CocoaError(.userCancelled) }
        cancelOpening()
        endDraft()
        resetEditingState()
        toastTimer?.invalidate()
        toastPill.isHidden = true
        undoToast.hide()
        resetDocumentPreviews()
        trayDock.beginSession(source: nil)
        state = doc
        pages.load(result.draft.project, fallback: doc)
        if case .paper(let style) = doc.background {
            activeBgTab = .paper
            showFestivePapers = style.isFestive
        }
        photoBoxURLs = result.draft.photos
        photoBoxPaths = Set(photoBoxURLs.map(\.path))
        beginDraft(result.draft.info)
        canvasView.fitCanvasToWindow()
        refreshAllUI()
        window?.initialFirstResponder = canvasView
        window?.makeFirstResponder(canvasView)
        showWindowNear(parent)
        if result.backup { showToast(L10n.t("draft.backup", "已恢复上一份可用的自动保存")) }
        // A detached disk must not cause us to silently prune photos from this document.
        let photos = photoBoxURLs
        DispatchQueue.global(qos: .utility).async { [weak self] in
            let missing = CollageRenderer.missingSourceURLs(in: doc).first ??
                photos.first { !FileManager.default.isReadableFile(atPath: $0.path) }
            guard let url = missing else { return }
            DispatchQueue.main.async { [weak self] in
                guard self?.draftInfo?.id == id else { return }
                self?.showToast(L10n.f("draft.missing", "找不到「%@」，请接入原磁盘或将文件放回原位", url.lastPathComponent))
            }
        }
    }

    /// 装入一个现成的项目作为新文档（我的模板、用这个排版新建）。当前文档已自动保存，仍留在「最近在拼」。
    /// photos 为 nil 时保留照片盒里现有的照片，方便接着「按顺序填入」。
    @discardableResult
    func openProject(_ project: CollageProject, name: String, photos: [URL]? = nil, from parent: NSWindow? = nil, undoName: String? = nil) -> Bool {
        guard let first = project.pages.first, window?.attachedSheet == nil else { return false }
        if !CollageProGate.isUnlocked && project.allStates.contains(where: {
            $0.mode.isPro || $0.background.isPro || ($0.mode == .template && $0.activeTemplateSpec.isPro)
        }) {
            CollageProGate.require(in: parent) { [weak self] in
                guard CollageProGate.isUnlocked else { return }
                self?.openProject(project, name: name, photos: photos, from: parent, undoName: undoName)
            }
            return false
        }
        guard flushDraft() else { return false }
        // 记下旧文档（所有页、模板页、历史、照片盒、草稿身份），撤销时原样换回。
        let previous = undoName == nil ? nil : captureDocument()
        let tray = photos ?? photoBoxURLs
        cancelOpening()
        endDraft()
        resetEditingState()
        toastTimer?.invalidate()
        toastPill.isHidden = true
        undoToast.hide()
        resetDocumentPreviews()
        trayDock.beginSession(source: nil)
        let repaired = project.repaired(fallback: first.state)
        let doc = repaired.entry(repaired.currentID)?.state ?? first.state
        state = doc
        pages.load(repaired, fallback: doc)
        if case .paper(let style) = doc.background {
            activeBgTab = .paper
            showFestivePapers = style.isFestive
        }
        photoBoxURLs = tray
        photoBoxPaths = Set(tray.map(\.path))
        if CollageDraftStore.shared != nil {
            beginDraft(CollageDraftInfo(id: UUID(), name: name, edited: Date(), mode: doc.mode))
            checkpoint()
        }
        canvasView.fitCanvasToWindow()
        refreshAllUI()
        window?.initialFirstResponder = canvasView
        window?.makeFirstResponder(canvasView)
        showWindowNear(parent)
        if let previous, let undoName {
            let step = CollageTrayStep(name: undoName, kind: .document(CollageDocumentSwap(before: previous)))
            pages.recordTray(step)
            lastDocumentStepID = step.id
        }
        return true
    }

    private var loadingView: NSView?
    private var opening: Operation?
    var isOpening: Bool { loadingView != nil }

    private func openPrepared(photoURLs: [URL], initialCanvasURLs: [URL]?, parent: NSWindow?, source: CollageTraySource?) {
        guard let win = window, let content = win.contentView, win.attachedSheet == nil else { return }
        cancelOpening()
        let cover = NSView(frame: content.bounds)
        cover.autoresizingMask = [.width, .height]
        cover.wantsLayer = true
        cover.layer?.backgroundColor = NSColor(white: 0.105, alpha: 1).cgColor
        let spinner = NSProgressIndicator()
        spinner.style = .spinning
        spinner.startAnimation(nil)
        let message = NSTextField(labelWithString: L10n.t("collage.edit.loading", "正在准备照片…"))
        let row = NSStackView(views: [spinner, message])
        row.spacing = 12
        row.translatesAutoresizingMaskIntoConstraints = false
        cover.addSubview(row)
        row.centerXAnchor.constraint(equalTo: cover.centerXAnchor).isActive = true
        row.centerYAnchor.constraint(equalTo: cover.centerYAnchor).isActive = true
        content.addSubview(cover)
        loadingView = cover
        showWindowNear(parent)

        let operation = BlockOperation()
        opening = operation
        operation.addExecutionBlock { [weak operation, weak self] in
            let box = Self.deduplicatedImages(photoURLs)
            let canvas = initialCanvasURLs.map(Self.deduplicatedImages) ?? box
            var aspects: [CGFloat] = []
            for url in canvas {
                guard operation?.isCancelled == false else { return }
                aspects.append(autoreleasepool { CollageRenderer.readImageAspect(for: url) ?? 1.5 })
            }
            let prepared = aspects
            DispatchQueue.main.async { [weak self, weak operation] in
                guard let self, let operation, self.opening === operation, !operation.isCancelled else { return }
                self.cancelOpening()
                guard self.window?.isVisible == true else { return }
                self.installPhotos(box, canvas: canvas, source: source, aspects: prepared)
            }
        }
        Self.openQueue.addOperation(operation)
    }

    private static let openQueue: OperationQueue = {
        let queue = OperationQueue()
        queue.qualityOfService = .userInitiated
        queue.maxConcurrentOperationCount = 2
        return queue
    }()

    @objc private func cancelOpening() {
        opening?.cancel()
        opening = nil
        loadingView?.removeFromSuperview()
        loadingView = nil
    }

    func present(photoURLs: [URL], initialCanvasURLs: [URL]? = nil, from parentWindow: NSWindow? = nil, source: CollageTraySource? = nil) {
        cancelOpening()
        let validBox = Self.deduplicatedImages(photoURLs)
        let validCanvas = initialCanvasURLs.map(Self.deduplicatedImages) ?? validBox
        installPhotos(validBox, canvas: validCanvas, source: source, aspects: nil)
        showWindowNear(parentWindow)
    }

    private func installPhotos(_ validBox: [URL], canvas validCanvas: [URL], source: CollageTraySource?, aspects: [CGFloat]?) {
        if !validCanvas.isEmpty {
            guard flushDraft() else { return }
            endDraft()
        }
        resetDocumentPreviews()
        if validCanvas.isEmpty { pages.scheduleThumbs() }
        toastTimer?.invalidate()
        toastTimer = nil
        toastPill.isHidden = true
        undoToast.hide()

        if !validBox.isEmpty {
            photoBoxURLs = validBox
        } else if !validCanvas.isEmpty {
            photoBoxURLs = validCanvas
        }
        photoBoxPaths = Set(photoBoxURLs.map(\.path))
        trayDock.beginSession(source: source)

        if !validCanvas.isEmpty {
            seedInitialDocument(with: validCanvas, preparedAspects: aspects)
            if CollageDraftStore.shared != nil, let first = validCanvas.first {
                let name = first.deletingPathExtension().lastPathComponent
                beginDraft(CollageDraftInfo(id: UUID(), name: name, edited: Date(), mode: state.mode))
                checkpoint()
            }
        } else if !validBox.isEmpty {
            checkpoint()
        }

        window?.initialFirstResponder = canvasView
        window?.makeFirstResponder(canvasView)
        refreshAllUI()
    }

    private func showWindowNear(_ parentWindow: NSWindow?) {
        if let win = window {
            if !win.isVisible {
                if let p = parentWindow {
                    let pf = p.frame
                    let x = pf.midX - win.frame.width * 0.5
                    let y = pf.midY - win.frame.height * 0.5
                    win.setFrameOrigin(NSPoint(x: max(20, x), y: max(20, y)))
                } else {
                    win.center()
                }
            }
            win.makeKeyAndOrderFront(nil)
            NSApp.activate(ignoringOtherApps: true)
        }
    }

    private static func deduplicatedImages(_ urls: [URL]) -> [URL] {
        var seen = Set<String>()
        var out: [URL] = []
        for u in urls where !Video.isVideo(u) && FileManager.default.fileExists(atPath: u.path) {
            if seen.insert(u.path).inserted { out.append(u) }
        }
        return out
    }

    private func seedInitialDocument(with urls: [URL], preparedAspects: [CGFloat]?) {
        resetEditingState()

        var s = CollageDocumentState()
        s.mode = .template
        s.canvasPreset = .r3x4
        s.background = .solid("#FFFFFF")
        s.templateMarginH = 48
        s.templateMarginV = 48
        s.templateSpacingH = 20
        s.templateSpacingV = 20

        // 根据初始照片数量与横竖自动挑最贴合的内置模板
        let aspects = preparedAspects ?? urls.map { CollageRenderer.imageAspect(for: $0) }
        let candidates = CollageTemplates.allBuiltIn.filter { !$0.isPro || CollageProGate.isUnlocked }
        // 初次打开应容纳全部明选项，不能让构图匹配分数把部分照片藏在模板外。
        let targetCount = candidates.map(\.count).filter { $0 >= urls.count }.min()
        let fitting = candidates.filter { $0.count == targetCount }
        if let best = (fitting.isEmpty ? candidates : fitting).max(by: {
            $0.matchScore(for: aspects, canvasAspect: 0.75) < $1.matchScore(for: aspects, canvasAspect: 0.75)
        }) {
            s.templateID = best.id
        }

        if urls.count == 1 || (targetCount == nil && urls.count <= 36) {
            s.useCustomGrid = true
            s.customCols = max(1, Int(ceil(sqrt(Double(urls.count)))))
            s.customRows = (urls.count + s.customCols - 1) / s.customCols
        } else if targetCount == nil {
            // 超过整页自定义网格容量时选用可以完整承载的模式。
            s.mode = CollageProGate.isUnlocked ? .freeform : .strip
        }
        let spec = s.activeTemplateSpec
        let slotIDs = urls.map { _ in UUID() }
        s.photoSlots = urls.enumerated().map { idx, u in
            CollagePhotoSlot(slotID: slotIDs[idx], url: u, imageAspect: aspects[idx])
        }
        s.userClearedCanvas = false

        var tplItems: [CollageItem?] = Array(repeating: nil, count: spec.count)
        for i in 0..<min(spec.count, urls.count) {
            tplItems[i] = makeItem(url: urls[i], frame: spec.cells[i], sourceSlotID: slotIDs[i], knownAspect: aspects[i])
        }
        s.templateItems = tplItems

        // 完整加载全部选中照片到自由拼和长图，并共享稳定的 sourceSlotID（跨模式换图/删图绝不串图或重复！）
        let rawFree = urls.enumerated().map { idx, u in
            makeItem(url: u, frame: CGRect(x: 0.1, y: 0.1, width: 0.3, height: 0.3), sourceSlotID: slotIDs[idx], knownAspect: aspects[idx])
        }
        s.freeformItems = CollageTemplates.autoLayoutFreeform(
            items: rawFree,
            canvasAspect: 0.75,
            landscapeBias: false,
            preserveCrops: false
        )
        s.stripItems = urls.enumerated().map { idx, u in
            makeItem(url: u, frame: CGRect(x: 0, y: 0, width: 1, height: 1), sourceSlotID: slotIDs[idx], knownAspect: aspects[idx])
        }

        state = s
        canvasView.selectedIDs = []
        canvasView.selectedIndex = nil
        canvasView.editingGroupID = nil
        canvasView.fitCanvasToWindow()
        canvasView.state = s
    }

    private func makeItem(url: URL, frame: CGRect, sourceSlotID: UUID? = nil, knownAspect: CGFloat? = nil) -> CollageItem {
        let ar = knownAspect ?? CollageRenderer.imageAspect(for: url)
        var it = CollageItem(url: url, frame: frame)
        if let sid = sourceSlotID { it.sourceSlotID = sid }
        it.imageAspect = ar
        return it
    }

    // MARK: - 窗口级快捷键（确保 ⌘A / ⌘0 / ⌘+ / ⌘- / ⌘G / ⇧⌘G / ⌘Z 不被主菜单抢占）

    @objc override func selectAll(_ sender: Any?) {
        if pages.hasPageFocus { pages.selectAllPages(); return }
        if trayDock.hasPhotoFocus { trayDock.selectAllPhotos(); return }
        if state.mode == .freeform {
            canvasView.selectAllFreeformItems()
        }
    }

    static func isControlCopy(_ event: NSEvent) -> Bool {
        event.type == .keyDown && event.modifierFlags.intersection([.command, .control, .shift, .option]) == .control
            && (event.charactersIgnoringModifiers?.lowercased() == "c" || event.characters == "\u{3}")
    }

    static func isControlPaste(_ event: NSEvent) -> Bool {
        event.type == .keyDown && event.modifierFlags.intersection([.command, .control, .shift, .option]) == .control
            && (event.charactersIgnoringModifiers?.lowercased() == "v" || event.characters == "\u{16}")
    }

    func handleWindowKeyEquivalent(_ event: NSEvent, pasteboard: NSPasteboard? = nil) -> Bool {
        if isOpening {
            return !(event.modifierFlags.contains(.command) && ["w", "q", "m", "h"].contains(event.charactersIgnoringModifiers?.lowercased() ?? ""))
        }
        if window?.firstResponder is NSTextView || window?.attachedSheet != nil { return false }
        let mods = event.modifierFlags.intersection([.command, .shift, .option, .control])
        let chars = event.charactersIgnoringModifiers?.lowercased() ?? ""
        if (mods == .command && chars == "c") || Self.isControlCopy(event) {
            if !event.isARepeat {
                if pages.hasPageFocus { pages.copySelectedPages() }
                else { copyCurrentImage(to: pasteboard ?? imagePasteboard) }
            }
            return true
        }
        if (mods == .command && chars == "v") || Self.isControlPaste(event) {
            if pages.hasPageFocus && pages.hasCopiedPages {
                _ = pages.pasteCopiedPages()
            } else {
                pasteImages(from: pasteboard ?? imagePasteboard)
            }
            return true
        }
        if (mods == .command || mods == .control) && chars == "d" && pages.hasPageFocus {
            if pages.editingMaster { pages.duplicateMaster(pages.currentID) }
            else { pages.duplicatePages(pages.selection) }
            return true
        }
        if state.mode == .freeform, chars == "l" {
            if mods == .command { canvasView.lockSelection(); return true }
            if mods == [.command, .option] { canvasView.unlockAll(); return true }
        }
        if (mods == .command || mods == .control) && chars == "a" && pages.hasPageFocus {
            pages.selectAllPages()
            return true
        }
        if mods == .command && chars == "a" && trayDock.hasPhotoFocus {
            trayDock.selectAllPhotos()
            return true
        }
        if mods == .command && chars == "a" && state.mode == .freeform {
            if window?.firstResponder is NSTextView { return false }
            canvasView.selectAllFreeformItems()
            return true
        }
        if mods == .command && chars == "0" {
            canvasView.fitCanvasToWindow()
            return true
        }
        if mods == .command && chars == "r" && state.mode == .freeform {
            toggleRulers(nil)
            return true
        }
        // ⌘↑ / ⌘↓ 切换上一页、下一页。方向键本身用于微调选区，不受影响。
        if mods == .command && (event.keyCode == 126 || event.keyCode == 125) {
            pages.step(event.keyCode == 126 ? -1 : 1)
            return true
        }
        if mods == .command && (chars == "=" || chars == "+") {
            canvasView.setCanvasZoom(canvasView.canvasZoom * 1.2)
            return true
        }
        if mods == .command && chars == "-" {
            canvasView.setCanvasZoom(canvasView.canvasZoom / 1.2)
            return true
        }
        if mods == .command && chars == "g" && state.mode == .freeform {
            groupSelectedItems()
            return true
        }
        if mods == [.command, .shift] && chars == "g" && state.mode == .freeform {
            ungroupSelectedItems()
            return true
        }
        // 旋转与翻转：⌘[ ⌘] 左右转 90°，⇧⌘H 水平翻转，⇧⌘V 垂直翻转
        if canvasView.handleRotateFlipKey(event) { return true }
        // 多选对齐与分布：⌥⌘ 方向键（⇧ 居中与分布，⌃ 统一尺寸）
        if state.mode == .freeform, let op = CollageArrangeOp(keyCode: event.keyCode, modifiers: event.modifierFlags),
           canvasView.canArrange(op) {
            canvasView.arrange(op)
            return true
        }
        if mods == .command && chars == "z" {
            performUndo()
            return true
        }
        if mods == [.command, .shift] && chars == "z" {
            performRedo()
            return true
        }
        return false
    }

    // MARK: - 保护正在使用中的成品盒文件（修复 Bug 1：清空成品盒绝不影响画布预览与高清导出！）

    func allProtectedFilePaths() -> Set<String> {
        var paths = state.allReferencedFilePaths()
        paths.formUnion(photoBoxPaths)
        if let copy = localCopy, copy.matches(copy.board) {
            paths.formUnion(copy.selection.items.filter { $0.isPhotoItem }.map { $0.url.path })
        }
        for s in undoStack { paths.formUnion(s.allReferencedFilePaths()) }
        for s in redoStack { paths.formUnion(s.allReferencedFilePaths()) }
        paths.formUnion(pages.allReferencedPaths())
        return paths
    }

    // MARK: - 搭建原生 macOS 界面

    private func buildUI() {
        guard !isBuilt, let content = window?.contentView else { return }
        isBuilt = true
        content.wantsLayer = true
        content.layer?.backgroundColor = NSColor(white: 0.10, alpha: 1).cgColor

        // ---- 1. 顶部工具栏 ----
        topBar.wantsLayer = true
        topBar.layer?.backgroundColor = NSColor(white: 0.135, alpha: 1).cgColor
        topBar.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(topBar)

        let topSep = makeDivider()
        topBar.addSubview(topSep)

        modeSeg.segmentStyle = .texturedRounded
        for (i, m) in CollageMode.allCases.enumerated() {
            let label = (m.isPro && !CollageProGate.isUnlocked) ? "\(m.title) Pro" : m.title
            modeSeg.setLabel(label, forSegment: i)
        }
        modeSeg.selectedSegment = 0
        modeSeg.target = self
        modeSeg.action = #selector(modeChanged)
        modeSeg.translatesAutoresizingMaskIntoConstraints = false
        topBar.addSubview(modeSeg)

        ratioPopup.controlSize = .regular
        ratioPopup.toolTip = L10n.t("collage.layoutFix.pageRatio", "整页比例")
        ratioPopup.font = .systemFont(ofSize: 12, weight: .medium)
        for preset in CollageCanvasPreset.allCases {
            ratioPopup.addItem(withTitle: preset.subtitle)
        }
        ratioPopup.target = self
        ratioPopup.action = #selector(ratioChanged)
        ratioPopup.translatesAutoresizingMaskIntoConstraints = false

        stripDirTopSeg.segmentStyle = .texturedRounded
        stripDirTopSeg.setLabel(CollageStripDirection.vertical.label, forSegment: 0)
        stripDirTopSeg.setLabel(CollageStripDirection.horizontal.label, forSegment: 1)
        stripDirTopSeg.selectedSegment = 0
        stripDirTopSeg.target = self
        stripDirTopSeg.action = #selector(stripDirTopChanged)
        expandedDirectionWidth = stripDirTopSeg.intrinsicContentSize.width
        stripDirTopSeg.isHidden = true
        stripDirTopSeg.translatesAutoresizingMaskIntoConstraints = false

        sizeReadout.font = .monospacedDigitSystemFont(ofSize: 11.5, weight: .regular)
        sizeReadout.textColor = .secondaryLabelColor
        sizeReadout.lineBreakMode = .byTruncatingTail
        sizeReadout.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        sizeReadout.translatesAutoresizingMaskIntoConstraints = false

        // 画布缩放控件（P1 #5：顶部实时显示缩放比例 + 一键适合窗口 ⌘0）
        configureZoomButton(zoomOutBtn, title: "−", tooltip: L10n.t("collage.zoom.out", "缩小画布 (⌘-)"), action: #selector(zoomOutCanvas))
        configureZoomButton(zoomReadoutBtn, title: "100%", tooltip: L10n.t("collage.zoom.fit", "恢复适合窗口 (⌘0)"), action: #selector(fitCanvasWindow))
        configureZoomButton(zoomInBtn, title: "+", tooltip: L10n.t("collage.zoom.in", "放大画布 (⌘+)"), action: #selector(zoomInCanvas))
        configureZoomButton(zoomFitBtn, title: L10n.t("collage.zoom.fitShort", "适合"), tooltip: L10n.t("collage.zoom.fit", "恢复适合窗口 (⌘0)"), action: #selector(fitCanvasWindow))
        zoomReadoutBtn.font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium)
        zoomFitBtn.keyEquivalent = "0"
        zoomFitBtn.keyEquivalentModifierMask = .command

        let zoomGroup = NSStackView(views: [zoomOutBtn, zoomReadoutBtn, zoomInBtn, zoomFitBtn])
        zoomGroup.orientation = .horizontal
        zoomGroup.alignment = .centerY
        zoomGroup.spacing = 2
        zoomGroup.translatesAutoresizingMaskIntoConstraints = false

        let centerGroup = NSStackView(views: [ratioPopup, stripDirTopSeg, sizeReadout, zoomGroup])
        centerGroup.orientation = .horizontal
        centerGroup.alignment = .centerY
        centerGroup.spacing = 10
        centerGroup.translatesAutoresizingMaskIntoConstraints = false
        topBar.addSubview(centerGroup)

        configureTopButton(undoBtn, title: L10n.t("collage.btn.undo", "撤销"), symbol: "arrow.uturn.backward", action: #selector(performUndo))
        configureTopButton(redoBtn, title: L10n.t("collage.btn.redo", "重做"), symbol: "arrow.uturn.forward", action: #selector(performRedo))
        configureTopButton(rulersBtn, title: L10n.t("collage.guides.section", "标尺与辅助线"), symbol: "ruler", action: #selector(toggleRulers(_:)))
        rulersBtn.setButtonType(.pushOnPushOff)
        rulersBtn.title = ""
        rulersBtn.imagePosition = .imageOnly
        rulersBtn.toolTip = L10n.t("collage.guides.tooltip", "显示/隐藏标尺与参考线 (⌘R)")
        rulersBtn.setAccessibilityLabel(L10n.t("collage.guides.section", "标尺与辅助线"))
        rulersBtn.state = canvasView.showRulers ? .on : .off
        canvasView.rulersChanged = { [weak self] on in
            guard let self else { return }
            self.rulersBtn.state = on ? .on : .off
            if self.canvasSelectionCount == 0 { self.rebuildRightInspector() }
        }
        canvasView.snapChanged = { [weak self] _ in
            guard let self else { return }
            if self.canvasSelectionCount == 0 { self.rebuildRightInspector() }
        }
        configureTopButton(previewBtn, title: CollagePreviewText.title, symbol: "eye", action: #selector(toggleFinalPreview(_:)))
        previewBtn.setButtonType(.pushOnPushOff)
        previewBtn.title = ""
        previewBtn.imagePosition = .imageOnly
        previewBtn.toolTip = CollagePreviewText.tooltip
        previewBtn.setAccessibilityLabel(CollagePreviewText.title)
        canvasView.previewChanged = { [weak self] on in self?.finalPreviewChanged(on) }
        NotificationCenter.default.addObserver(forName: CollagePasteboard.didChange, object: nil, queue: .main) { [weak self] _ in
            self?.canvasHintLabel.textColor = CollagePasteboard.current.hintTextColor
        }
        canvasHintLabel.textColor = CollagePasteboard.current.hintTextColor
        configureTopButton(copyBtn, title: L10n.t("collage.btn.copy", "复制"), symbol: "doc.on.doc", action: #selector(copyCollageImage))
        configureTopButton(toOutputBoxBtn, title: L10n.t("collage.btn.saveToBox", "存入成品盒"), symbol: "tray.and.arrow.down", action: #selector(saveToOutputBox))
        configureTopButton(exportBtn, title: L10n.t("collage.btn.export", "导出…"), symbol: "square.and.arrow.up", action: #selector(exportCollage), primary: true)

        let copyMenu = NSMenu()
        for (title, action) in [
            (L10n.t("collage.png.canvas", "复制整张画布为透明 PNG"), #selector(copyTransparentCanvas)),
            (L10n.t("collage.png.withBackground", "复制整张画布（含背景）"), #selector(copyWithBackground))
        ] {
            copyMenu.addItem(withTitle: title, action: action, keyEquivalent: "").target = self
        }
        CollageCopyScale.addMenuItems(to: copyMenu, target: self)
        copyBtn.menu = copyMenu
        let saveMenu = NSMenu()
        saveMenu.addItem(withTitle: L10n.t("collage.flow.savePage", "存整页到成品盒"),
                         action: #selector(savePageToBox), keyEquivalent: "").target = self
        toOutputBoxBtn.menu = saveMenu
        undoBtn.keyEquivalent = "z"
        undoBtn.keyEquivalentModifierMask = .command
        redoBtn.keyEquivalent = "z"
        redoBtn.keyEquivalentModifierMask = [.command, .shift]
        exportBtn.keyEquivalent = "e"
        exportBtn.keyEquivalentModifierMask = .command

        // ---- 2. 左侧模式面板 ----
        let leftPane = makeSidebarContainer(scroll: leftScroll, stack: leftStack)
        content.addSubview(leftPane)
        let leftSep = makeDivider()
        content.addSubview(leftSep)

        // ---- 3. 右侧属性检查器 ----
        let rightPane = makeSidebarContainer(scroll: rightScroll, stack: rightStack)
        content.addSubview(rightPane)
        let rightSep = makeDivider()
        content.addSubview(rightSep)

        // ---- 4. 中央画布区 ----
        canvasView.delegate = self
        canvasView.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(canvasView)

        canvasHintLabel.font = .systemFont(ofSize: 11)
        canvasHintLabel.textColor = NSColor(white: 0.68, alpha: 0.92)
        canvasHintLabel.alignment = .center
        canvasHintLabel.lineBreakMode = .byTruncatingTail
        canvasHintLabel.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        canvasHintLabel.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(canvasHintLabel)

        toastPill.wantsLayer = true
        toastPill.layer?.cornerRadius = 14
        toastPill.layer?.backgroundColor = NSColor(srgbRed: 0.12, green: 0.52, blue: 0.96, alpha: 0.94).cgColor
        toastPill.isHidden = true
        toastPill.translatesAutoresizingMaskIntoConstraints = false
        toastLabel.font = .systemFont(ofSize: 12, weight: .semibold)
        toastLabel.textColor = .white
        toastLabel.alignment = .center
        toastLabel.drawsBackground = false
        toastLabel.translatesAutoresizingMaskIntoConstraints = false
        toastPill.addSubview(toastLabel)
        content.addSubview(toastPill)
        undoToast.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(undoToast)

        // ---- 5. 底部共享素材坞（照片盒 + 成品盒）----
        trayDock.translatesAutoresizingMaskIntoConstraints = false
        trayDock.onImportPhotos = { [weak self] in self?.importPhotosIntoBox() }
        trayDock.onAddAllToCanvas = { [weak self] in self?.addAllPhotoBoxToCanvas() }
        trayDock.onFillInOrder = { [weak self] in self?.fillEmptyFramesInOrder() }
        trayDock.onAddSelected = { [weak self] urls in
            self?.placePhotosOnCanvas(urls, replaceIndex: nil, insertIndex: nil)
        }
        trayDock.onUseAsBackground = { [weak self] url in self?.setPhotoBoxBackground(url) }
        trayDock.onAddSource = { [weak self] urls in
            guard let self else { return }
            let count = self.appendToPhotoBox(urls, trustedSource: true)
            self.showToast(L10n.f("collage.toast.addedBox", "已加入照片盒（+%d 张）", count))
        }
        trayDock.onClearCurrentTab = { [weak self] in self?.clearActiveTrayTab() }
        trayDock.onRevealOutputs = { [weak self] in self?.revealFirstOutputInFinder() }
        trayDock.onDoubleClickItem = { [weak self] url, outID in self?.handleTrayDoubleClick(url: url, outputEntryID: outID) }
        trayDock.onDeletePhotoBoxURL = { [weak self] url in self?.removeFromPhotoBox([url]) }
        trayDock.onDeletePhotoBoxURLs = { [weak self] urls in self?.removeFromPhotoBox(urls) }
        trayDock.onDeleteOutputID = { [weak self] id in self?.removeFromOutputBox([id]) }
        trayDock.onDropExternalToPhotoBox = { [weak self] urls in
            guard let self else { return }
            let count = self.appendToPhotoBox(urls)
            self.showToast(L10n.f("collage.toast.addedBox", "已加入照片盒（+%d 张）", count))
        }
        content.addSubview(trayDock)
        let pageStripSeparator = pages.install(in: content, canvas: canvasView, leftSeparator: leftSep)

        let trayHeight = trayDock.heightAnchor.constraint(equalToConstant: CollageTrayDockView.minHeight)
        trayDock.heightConstraint = trayHeight
        let trayWidth = trayDock.widthAnchor.constraint(equalToConstant: trayDock.widthPreference)
        trayDock.widthConstraint = trayWidth
        var trayDockConstraints: [NSLayoutConstraint] = []
        let applyTrayDockPlacement: (Bool) -> Void = { [weak self] vertical in
            guard let self else { return }
            NSLayoutConstraint.deactivate(trayDockConstraints)
            if vertical {
                trayDockConstraints = [
                    self.trayDock.topAnchor.constraint(equalTo: self.topBar.bottomAnchor),
                    self.trayDock.leadingAnchor.constraint(equalTo: pageStripSeparator.trailingAnchor),
                    self.trayDock.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                    trayWidth,

                    leftPane.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                    leftSep.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                    rightPane.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                    rightSep.bottomAnchor.constraint(equalTo: content.bottomAnchor),

                    self.canvasView.leadingAnchor.constraint(equalTo: self.trayDock.trailingAnchor),
                    self.canvasView.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                ]
            } else {
                trayDockConstraints = [
                    self.trayDock.leadingAnchor.constraint(equalTo: content.leadingAnchor),
                    self.trayDock.trailingAnchor.constraint(equalTo: content.trailingAnchor),
                    self.trayDock.bottomAnchor.constraint(equalTo: content.bottomAnchor),
                    trayHeight,

                    leftPane.bottomAnchor.constraint(equalTo: self.trayDock.topAnchor),
                    leftSep.bottomAnchor.constraint(equalTo: self.trayDock.topAnchor),
                    rightPane.bottomAnchor.constraint(equalTo: self.trayDock.topAnchor),
                    rightSep.bottomAnchor.constraint(equalTo: self.trayDock.topAnchor),

                    self.canvasView.leadingAnchor.constraint(equalTo: pageStripSeparator.trailingAnchor),
                    self.canvasView.bottomAnchor.constraint(equalTo: self.trayDock.topAnchor),
                ]
            }
            NSLayoutConstraint.activate(trayDockConstraints)
            content.layoutSubtreeIfNeeded()
        }
        trayDock.onToggleVertical = applyTrayDockPlacement
        applyTrayDockPlacement(trayDock.isVertical)
        trayDock.applyHeightPreference()
        trayDock.applyWidthPreference()
        NSLayoutConstraint.activate([
            topBar.topAnchor.constraint(equalTo: content.topAnchor),
            topBar.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            topBar.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            topBar.heightAnchor.constraint(equalToConstant: 48),

            topSep.bottomAnchor.constraint(equalTo: topBar.bottomAnchor),
            topSep.leadingAnchor.constraint(equalTo: topBar.leadingAnchor),
            topSep.trailingAnchor.constraint(equalTo: topBar.trailingAnchor),
            topSep.heightAnchor.constraint(equalToConstant: 1),

            modeSeg.leadingAnchor.constraint(equalTo: topBar.leadingAnchor, constant: 12),
            modeSeg.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            centerGroup.leadingAnchor.constraint(equalTo: modeSeg.trailingAnchor, constant: 12),
            centerGroup.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            exportBtn.trailingAnchor.constraint(equalTo: topBar.trailingAnchor, constant: -12),
            exportBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            toOutputBoxBtn.trailingAnchor.constraint(equalTo: exportBtn.leadingAnchor, constant: -6),
            toOutputBoxBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            copyBtn.trailingAnchor.constraint(equalTo: toOutputBoxBtn.leadingAnchor, constant: -6),
            copyBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            redoBtn.trailingAnchor.constraint(equalTo: copyBtn.leadingAnchor, constant: -8),
            redoBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            undoBtn.trailingAnchor.constraint(equalTo: redoBtn.leadingAnchor, constant: -4),
            undoBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            previewBtn.trailingAnchor.constraint(equalTo: undoBtn.leadingAnchor, constant: -8),
            previewBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            rulersBtn.trailingAnchor.constraint(equalTo: previewBtn.leadingAnchor, constant: -4),
            rulersBtn.centerYAnchor.constraint(equalTo: topBar.centerYAnchor),

            leftPane.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            leftPane.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            leftPane.widthAnchor.constraint(equalToConstant: 242),

            leftSep.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            leftSep.leadingAnchor.constraint(equalTo: leftPane.trailingAnchor),
            leftSep.widthAnchor.constraint(equalToConstant: 1),

            rightPane.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            rightPane.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            rightPane.widthAnchor.constraint(equalToConstant: 268),

            rightSep.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            rightSep.trailingAnchor.constraint(equalTo: rightPane.leadingAnchor),
            rightSep.widthAnchor.constraint(equalToConstant: 1),

            canvasView.topAnchor.constraint(equalTo: topBar.bottomAnchor),
            canvasView.trailingAnchor.constraint(equalTo: rightSep.leadingAnchor),

            canvasHintLabel.centerXAnchor.constraint(equalTo: canvasView.centerXAnchor),
            canvasHintLabel.leadingAnchor.constraint(greaterThanOrEqualTo: canvasView.leadingAnchor, constant: 12),
            canvasHintLabel.trailingAnchor.constraint(lessThanOrEqualTo: canvasView.trailingAnchor, constant: -12),
            canvasHintLabel.bottomAnchor.constraint(equalTo: canvasView.bottomAnchor, constant: -6),

            toastPill.centerXAnchor.constraint(equalTo: canvasView.centerXAnchor),
            toastPill.bottomAnchor.constraint(equalTo: canvasHintLabel.topAnchor, constant: -8),
            toastPill.heightAnchor.constraint(equalToConstant: 28),
            toastPill.widthAnchor.constraint(greaterThanOrEqualToConstant: 120),
            toastLabel.leadingAnchor.constraint(equalTo: toastPill.leadingAnchor, constant: 16),
            toastLabel.trailingAnchor.constraint(equalTo: toastPill.trailingAnchor, constant: -16),
            toastLabel.centerYAnchor.constraint(equalTo: toastPill.centerYAnchor),
            undoToast.centerXAnchor.constraint(equalTo: canvasView.centerXAnchor),
            undoToast.bottomAnchor.constraint(equalTo: canvasHintLabel.topAnchor, constant: -8),
        ])
        applyTrayDockPlacement(trayDock.isVertical)
        for button in [undoBtn, redoBtn, copyBtn, toOutputBoxBtn] {
            toolbarTitleWidths[button] = button.intrinsicContentSize.width
            button.toolTip = button.title
        }
        NotificationCenter.default.addObserver(self, selector: #selector(fitToolbarContents),
                                               name: NSWindow.didResizeNotification, object: window)
    }

    /// 按本地化后控件的自然宽度逐组收起文字。窗口变宽时还原，中英文常规尺寸保留完整标题。
    @objc private func fitToolbarContents() {
        guard !toolbarTitleWidths.isEmpty, let width = window?.contentView?.bounds.width, width > 0 else { return }
        let pageWidth = state.mode == .strip ? expandedDirectionWidth : ratioPopup.intrinsicContentSize.width
        let zoom = [zoomOutBtn, zoomReadoutBtn, zoomInBtn, zoomFitBtn].reduce(CGFloat(6)) { $0 + $1.intrinsicContentSize.width }
        let left = 12 + modeSeg.intrinsicContentSize.width + 12 + pageWidth +
                   10 + sizeReadout.intrinsicContentSize.width + 10 + zoom
        let rulersW = state.mode == .freeform ? (rulersBtn.intrinsicContentSize.width + 4) : 0
        let right = 12 + max(74, exportBtn.intrinsicContentSize.width) + 6 + 6 + 8 + 4 + 8 + previewBtn.intrinsicContentSize.width + rulersW
        var needed = left + 8 + right + toolbarTitleWidths.values.reduce(0, +)
        for group in [[undoBtn, redoBtn], [copyBtn], [toOutputBoxBtn]] {
            let compact = needed > width
            for button in group where button.image != nil {
                let position: NSControl.ImagePosition = compact ? .imageOnly : .imageLeading
                if button.imagePosition != position { button.imagePosition = position }
                if compact { needed -= (toolbarTitleWidths[button] ?? 0) - button.intrinsicContentSize.width }
            }
        }
        if state.mode == .strip {
            let compact = needed > width
            if compact != (stripDirTopSeg.image(forSegment: 0) != nil) {
                for direction in CollageStripDirection.allCases {
                    let i = direction.rawValue
                    let symbol = direction == .vertical ? "arrow.up.and.down" : "arrow.left.and.right"
                    let image = compact ? NSImage(systemSymbolName: symbol, accessibilityDescription: direction.label) : nil
                    stripDirTopSeg.setImage(image, forSegment: i)
                    stripDirTopSeg.setLabel(image == nil ? direction.label : "", forSegment: i)
                    stripDirTopSeg.setToolTip(direction.label, forSegment: i)
                }
            }
            needed -= expandedDirectionWidth - stripDirTopSeg.intrinsicContentSize.width
        }
        let hideSize = needed > width
        if sizeReadout.isHidden != hideSize { sizeReadout.isHidden = hideSize }
        // 极窄窗口仍可点百分比或按 ⌘0 适合窗口。
        let hideFit = needed - sizeReadout.intrinsicContentSize.width - 10 > width
        if zoomFitBtn.isHidden != hideFit { zoomFitBtn.isHidden = hideFit }
        let size = CollageRenderer.outputSize(for: state, scope: outputScope).size
        exportBtn.toolTip = exportBtn.title.trimmingCharacters(in: .whitespaces) + "  ·  " +
            "\(Int(size.width)) × \(Int(size.height)) px"
    }

    // MARK: - 预览成品与画布外背景

    @objc func toggleRulers(_ sender: Any?) {
        guard state.mode == .freeform else { return }
        canvasView.showRulers.toggle()
        showToast(canvasView.showRulers ? L10n.t("collage.guides.shown", "已显示标尺与参考线")
                                        : L10n.t("collage.guides.hidden", "已隐藏标尺与参考线"))
    }

    @objc func toggleFinalPreview(_ sender: Any?) {
        if !canvasView.isPreviewingFinal { window?.makeFirstResponder(canvasView) }
        canvasView.isPreviewingFinal.toggle()
    }

    @objc func setPasteboardColor(_ sender: NSMenuItem) {
        if let option = CollagePasteboard(rawValue: sender.tag) { CollagePasteboard.current = option }
    }

    private func finalPreviewChanged(_ on: Bool) {
        // 进入预览前收起原位文字编辑框，它不属于「导出的样子」，还会抢走键盘。
        if on { closeCanvasTextEditor(refocusCanvas: false) }
        previewBtn.state = on ? .on : .off
        canvasHintLabel.isHidden = on
    }

    /// 菜单打勾状态由 CollageCopyScale.swift 里的 validateMenuItem 统一处理。
    var finalPreviewActive: Bool { canvasView.isPreviewingFinal }

    private func configureZoomButton(_ btn: NSButton, title: String, tooltip: String, action: Selector) {
        btn.title = title
        btn.bezelStyle = .rounded
        btn.controlSize = .small
        btn.font = .systemFont(ofSize: 11, weight: .medium)
        btn.toolTip = tooltip
        btn.target = self
        btn.action = action
        btn.translatesAutoresizingMaskIntoConstraints = false
    }

    private func makeDivider() -> NSView {
        let v = NSView()
        v.wantsLayer = true
        v.layer?.backgroundColor = NSColor(white: 1, alpha: 0.08).cgColor
        v.translatesAutoresizingMaskIntoConstraints = false
        return v
    }

    private func makeSidebarContainer(scroll: NSScrollView, stack: NSStackView) -> NSView {
        let container = NSView()
        container.wantsLayer = true
        container.layer?.backgroundColor = NSColor(white: 0.125, alpha: 1).cgColor
        container.translatesAutoresizingMaskIntoConstraints = false

        stack.orientation = .vertical
        stack.alignment = .leading
        stack.spacing = 11
        stack.edgeInsets = NSEdgeInsets(top: 12, left: 12, bottom: 16, right: 12)
        stack.translatesAutoresizingMaskIntoConstraints = false

        let doc = FlippedClipContentView()
        doc.translatesAutoresizingMaskIntoConstraints = false
        doc.addSubview(stack)

        scroll.drawsBackground = false
        scroll.hasVerticalScroller = true
        scroll.hasHorizontalScroller = false
        scroll.autohidesScrollers = true
        scroll.documentView = doc
        scroll.translatesAutoresizingMaskIntoConstraints = false
        container.addSubview(scroll)

        NSLayoutConstraint.activate([
            scroll.topAnchor.constraint(equalTo: container.topAnchor),
            scroll.leadingAnchor.constraint(equalTo: container.leadingAnchor),
            scroll.trailingAnchor.constraint(equalTo: container.trailingAnchor),
            scroll.bottomAnchor.constraint(equalTo: container.bottomAnchor),

            doc.widthAnchor.constraint(equalTo: scroll.widthAnchor),
            stack.topAnchor.constraint(equalTo: doc.topAnchor),
            stack.leadingAnchor.constraint(equalTo: doc.leadingAnchor),
            stack.trailingAnchor.constraint(equalTo: doc.trailingAnchor),
            stack.bottomAnchor.constraint(equalTo: doc.bottomAnchor),
        ])
        return container
    }

    private func configureTopButton(_ btn: NSButton, title: String, symbol: String, action: Selector, primary: Bool = false) {
        btn.title = title
        btn.font = .systemFont(ofSize: 12, weight: primary ? .semibold : .medium)
        if let img = NSImage(systemSymbolName: symbol, accessibilityDescription: title) {
            btn.image = img
            btn.imagePosition = .imageLeading
        }
        if primary {
            btn.isBordered = false
            btn.wantsLayer = true
            btn.layer?.cornerRadius = 6
            btn.layer?.backgroundColor = NSColor(srgbRed: 0.04, green: 0.518, blue: 1.0, alpha: 1.0).cgColor
            btn.contentTintColor = .white
            let attr = NSAttributedString(string: title, attributes: [
                .font: NSFont.systemFont(ofSize: 12, weight: .semibold),
                .foregroundColor: NSColor.white,
            ])
            btn.attributedTitle = attr
        } else {
            btn.bezelStyle = .rounded
        }
        btn.target = self
        btn.action = action
        btn.translatesAutoresizingMaskIntoConstraints = false
        topBar.addSubview(btn)
    }

    // MARK: - 统一刷新

    func refreshAllUI() {
        // 清理已不存在的选中 ID 或组合编辑态
        if state.mode == .freeform {
            let validIDs = Set(state.freeformItems.filter { !$0.isLocked }.map(\.id))
            selectedIDs = selectedIDs.intersection(validIDs)
            if let egid = editingGroupID,
               !state.itemIndices(inGroup: egid).contains(where: { !state.freeformItems[$0].isLocked }) {
                editingGroupID = nil
            }
            if selectedIDs.count == 1, let only = selectedIDs.first {
                selectedIndex = state.freeformItems.firstIndex { $0.id == only }
            } else {
                selectedIndex = nil
            }
        } else {
            selectedIDs = []
            editingGroupID = nil
        }

        canvasView.state = state
        canvasView.selectedIDs = selectedIDs
        canvasView.selectedIndex = selectedIndex
        canvasView.editingGroupID = editingGroupID
        refreshTopBar()
        rebuildLeftSidebar()
        rebuildRightInspector()
        refreshTray()
        pages.reloadUI()
    }

    private var outputScope: CollageRenderer.OutputScope {
        let selection = selectedFreeformItems()
        return selection.isEmpty ? .canvas : .selection(selection)
    }

    private func refreshOutputButtons() {
        let selected = state.mode == .freeform && !selectedIDs.isEmpty
        guard showingSelectionActions != selected else { return }
        showingSelectionActions = selected
        func update(_ button: NSButton, _ title: String, _ tip: String) {
            button.title = title
            button.toolTip = tip
            button.setAccessibilityLabel(tip)
            if button.image != nil { button.imagePosition = .imageLeading }
            toolbarTitleWidths[button] = button.intrinsicContentSize.width
        }
        update(copyBtn, selected ? L10n.t("collage.flow.copySel", "复制选区") : L10n.t("collage.flow.copyPage", "复制画布"),
               selected ? L10n.t("collage.png.copy", "复制选区为透明 PNG") : L10n.t("collage.png.withBackground", "复制整张画布（含背景）"))
        update(toOutputBoxBtn, selected ? L10n.t("collage.flow.saveSel", "存为组合") : L10n.t("collage.btn.saveToBox", "存入成品盒"),
               selected ? L10n.t("collage.btn.saveSelBox", "存入成品盒（可复用组合）") : L10n.t("collage.flow.savePage", "存整页到成品盒"))
        let title = selected ? L10n.t("collage.flow.exportSel", "导出选区…") : L10n.t("collage.flow.exportPage", "导出整页…")
        exportBtn.attributedTitle = NSAttributedString(string: title, attributes: [
            .font: NSFont.systemFont(ofSize: 12, weight: .semibold), .foregroundColor: NSColor.white
        ])
        exportBtn.setAccessibilityLabel(title)
    }

    private func refreshTopBar() {
        refreshOutputButtons()
        // 底栏「画布 N · 选中 M」跟随真实选区：程序化选择（selectFreeformItems、全选、撤销）也走这里。
        trayDock.updateSelectionCount(canvasSelectionCount)
        modeSeg.selectedSegment = state.mode.rawValue
        ratioPopup.isHidden = (state.mode == .strip)
        stripDirTopSeg.isHidden = (state.mode != .strip)
        rulersBtn.isHidden = (state.mode != .freeform)
        rulersBtn.state = canvasView.showRulers ? .on : .off
        if let idx = CollageCanvasPreset.allCases.firstIndex(of: state.canvasPreset) {
            ratioPopup.selectItem(at: idx)
        }
        stripDirTopSeg.selectedSegment = state.stripDirection.rawValue

        let eff = CollageRenderer.effectiveExportSize(for: state, highResScale: 1.0)
        sizeReadout.stringValue = eff.wasCapped
            ? L10n.f("collage.size.cappedFmt", "%d × %d px (适配)", Int(eff.size.width), Int(eff.size.height))
            : "\(Int(eff.size.width)) × \(Int(eff.size.height)) px"
        zoomReadoutBtn.title = "\(Int((canvasView.canvasZoom * 100).rounded()))%"
        fitToolbarContents()

        undoBtn.isEnabled = pages.canUndo
        redoBtn.isEnabled = pages.canRedo

        switch state.mode {
        case .template:
            canvasHintLabel.stringValue = L10n.t("collage.hint.barTemplate", "拖动格内平移构图 · 滚轮缩放 · 拖到另一格互换 · 从照片盒拖入即替换")
        case .freeform:
            if editingGroupID != nil {
                canvasHintLabel.stringValue = L10n.t("collage.hint.barInGroupNested", "正在组合内部编辑 · 单击选中下一层 · 双击再进一层或调构图 · 按 Esc 返回上一层")
            } else if canvasSelectionCount > 0 {
                canvasHintLabel.stringValue = frameScaleHint
            } else {
                canvasHintLabel.stringValue = L10n.t("collage.hint.barFreeformV2", "空白处拖动框选多图 · ⇧/⌘/⌃ 追加 · ⌘G 组合 · 双击进组合或调构图 · 空格+拖平移画布 · ⌘0 适合窗口")
            }
        case .strip:
            let hint = L10n.t("collage.viewportFix.stripHint", "滚轮浏览 · ⌘＋滚轮缩放 · ⌘0 适合窗口 · 拖动排序，拖到中间替换")
            canvasHintLabel.stringValue = canvasView.isEditingContent
                ? L10n.t("collage.ctx.editContent", "调整框内构图") + "  ·  Esc " + L10n.t("collage.ctx.exitContent", "退出框内构图")
                : L10n.t("collage.strip.doubleClick", "双击调整构图") + " · " + hint
        }
        canvasHintLabel.toolTip = canvasHintLabel.stringValue
    }

    private var canvasSelectionCount: Int {
        switch state.mode {
        case .freeform:
            return state.freeformItems.reduce(0) { n, item in
                item.isPhotoItem && selectedIDs.contains(item.id) ? n + 1 : n
            }
        case .template:
            guard let idx = selectedIndex, state.templateItems.indices.contains(idx) else { return 0 }
            return state.templateItems[idx] == nil ? 0 : 1
        case .strip:
            return selectedIndex.map { state.stripItems.indices.contains($0) ? 1 : 0 } ?? 0
        }
    }

    private func refreshTray() {
        trayDock.emptyFrameCount = pages.project.emptyFrameCount
        trayDock.update(photoURLs: photoBoxURLs, outputs: CollageOutputStore.shared.entries,
                        canvas: currentCanvasPhotoURLs(), projectUsed: allProjectUsedPhotoURLs(),
                        selectionCount: canvasSelectionCount)
    }

    // MARK: - 状态提交与精确原子撤销重做栈（修复 Bug 4）

    /// 记录一次精确的 before → after 状态跃迁（保证拖拽、滑块、排版、组合及跨模式版本号全部原子可撤销！）
    func commitTransition(from before: CollageDocumentState, to after: CollageDocumentState, actionName: String, photosMutated: Bool = false) {
        var cleaned = after
        if cleaned.mode == .template {
            cleaned.syncTemplateCropsToPhotoSlots()
        }
        cleaned.pruneEmptyGroups()
        guard before != cleaned else {
            state = cleaned
            refreshAllUI()
            return
        }
        undoStack.append(before)
        if undoStack.count > 60 { undoStack.removeFirst() }
        redoStack.removeAll()
        state = cleaned
        pages.syncGuidesIfNeeded(from: before, to: cleaned)
        checkpoint()
        refreshAllUI()
        CollageOutputStore.shared.purgeUnreferencedDeferred(keepingInUsePaths: allProtectedFilePaths())
    }

    func commitState(_ newState: CollageDocumentState, actionName: String, photosMutated: Bool = false) {
        commitTransition(from: state, to: newState, actionName: actionName, photosMutated: photosMutated)
    }

    @objc func performUndo() {
        if pages.undo() { return }
        stepUndo()
    }

    @objc func performRedo() {
        if pages.redo() { return }
        stepRedo()
    }

    /// 切页前后清掉与具体页面绑定的编辑态，避免复制出来的页面带着上一页的选中状态。
    func clearEditingForPageSwitch() {
        // 画布上正在原位编辑的文字框先收起（提交），否则它会盖在新页面上并继续写进旧页的文字。
        closeCanvasTextEditor(refocusCanvas: false)
        pendingPaste = nil
        selectedIDs = []
        selectedIndex = nil
        editingGroupID = nil
        sliderDragStartState = nil
        selectionScale = nil
        selectionAspectBounds = nil
        canvasView.isEditingContent = false
    }

    /// 只撤销当前页自己的一步编辑。
    func stepUndo() {
        guard let prev = undoStack.popLast() else { return }
        let before = state
        redoStack.append(before)
        state = prev
        pages.syncGuidesIfNeeded(from: before, to: state)
        sliderDragStartState = nil
        checkpoint()
        refreshAllUI()
    }

    func stepRedo() {
        guard let next = redoStack.popLast() else { return }
        let before = state
        undoStack.append(before)
        state = next
        pages.syncGuidesIfNeeded(from: before, to: state)
        sliderDragStartState = nil
        checkpoint()
        refreshAllUI()
    }

    // MARK: - 顶部栏与视口缩放事件

    @objc private func zoomOutCanvas() {
        canvasView.setCanvasZoom(canvasView.canvasZoom / 1.2)
    }

    @objc private func zoomInCanvas() {
        canvasView.setCanvasZoom(canvasView.canvasZoom * 1.2)
    }

    @objc private func fitCanvasWindow() {
        canvasView.fitCanvasToWindow()
    }

    @objc private func modeChanged() {
        let target = CollageMode(rawValue: modeSeg.selectedSegment) ?? .template
        guard target != state.mode else { return }
        if target.isPro && !CollageProGate.isUnlocked {
            modeSeg.selectedSegment = state.mode.rawValue
            CollageProGate.require(in: window) { [weak self] in
                self?.switchMode(to: target)
            }
            return
        }
        switchMode(to: target)
    }

    func activeOrderedItems(for mode: CollageMode, in doc: CollageDocumentState) -> [CollageItem] {
        switch mode {
        case .template: return doc.templateItems.compactMap { $0 }
        case .freeform: return doc.freeformItems
        case .strip:    return doc.stripItems
        }
    }

    /// 切换模式并严格以文档权威账本 `photoSlots` 同步目标视图（独立于模板容量上限，绝不解散组合、不覆盖换图、不擅自拉回已清空画布或改底色！）
    func switchMode(to mode: CollageMode) {
        guard mode != state.mode else { return }
        var next = state
        next.mode = mode
        let slotMap = Dictionary(next.photoSlots.map { ($0.slotID, $0) }, uniquingKeysWith: { first, _ in first })

        switch mode {
        case .template:
            let spec = next.activeTemplateSpec
            var cells: [CollageItem?] = Array(repeating: nil, count: spec.count)
            var placedSlots = Set<UUID>()
            // 1. 保留现有模板格位中仍在文档账本内的槽位（原位更新换图后的 URL，未换图格位保留原构图）
            for i in 0..<min(spec.count, next.templateItems.count) {
                guard var cur = next.templateItems[i] else { continue }
                if let slot = slotMap[cur.sourceSlotID] {
                    if cur.url != slot.url {
                        cur.url = slot.url
                        cur.imageAspect = slot.imageAspect
                        cur.contentScale = slot.contentScale
                        cur.contentOffset = slot.contentOffset
                    }
                    cur.frame = spec.cells[i]
                    cur.groupID = nil
                    cells[i] = cur
                    placedSlots.insert(cur.sourceSlotID)
                }
            }
            // 2. 将账本中尚未放入格子的槽位顺次补入空位（不超过当前模板格数上限；超出的槽位保留在 photoSlots 中绝不视为删除）
            for slot in next.photoSlots where !placedSlots.contains(slot.slotID) {
                guard let emptyIdx = cells.firstIndex(where: { $0 == nil }) else { break }
                var it = makeItem(url: slot.url, frame: spec.cells[emptyIdx], sourceSlotID: slot.slotID, knownAspect: slot.imageAspect)
                it.opacity = slot.opacity
                it.brightness = slot.brightness
                it.monochrome = slot.monochrome
                it.film = slot.film
                it.contentScale = slot.contentScale
                it.contentOffset = slot.contentOffset
                it.fitMode = slot.fitMode
                cells[emptyIdx] = it
                placedSlots.insert(slot.slotID)
            }
            next.templateItems = cells

        case .freeform:
            if next.freeformItems.isEmpty && !next.photoSlots.isEmpty {
                let raw = next.photoSlots.map { slot -> CollageItem in
                    var it = makeItem(url: slot.url, frame: CGRect(x: 0.1, y: 0.1, width: 0.3, height: 0.3), sourceSlotID: slot.slotID, knownAspect: slot.imageAspect)
                    it.opacity = slot.opacity
                    it.brightness = slot.brightness
                    it.monochrome = slot.monochrome
                    it.film = slot.film
                    it.contentScale = slot.contentScale
                    it.contentOffset = slot.contentOffset
                    return it
                }
                let px = CollageRenderer.canvasPixelSize(for: next)
                next.freeformItems = CollageTemplates.autoLayoutFreeform(
                    items: raw,
                    canvasAspect: px.width / max(1, px.height),
                    landscapeBias: px.width > px.height,
                    preserveCrops: true
                )
            } else {
                // 1. 仅移除已显式从文档账本删除的槽位（绝不因小模板容量不足而误删隐藏图或解散组合！）
                let removedItems = next.freeformItems.filter { $0.isPhotoItem && slotMap[$0.sourceSlotID] == nil }
                let affectedGroups = Set(removedItems.compactMap(\.groupID))
                next.freeformItems.removeAll { $0.isPhotoItem && slotMap[$0.sourceSlotID] == nil }
                for gid in affectedGroups {
                    if let gi = next.freeformGroups.firstIndex(where: { $0.id == gid }) {
                        next.freeformGroups[gi].layoutMeta = nil
                    }
                }

                // 2. 换图同步：严格按 sourceSlotID 原位更新，保留原有相框坐标、z 序、组归属、描边与未换图的构图
                var presentSlots = Set<UUID>()
                for i in next.freeformItems.indices {
                    let sid = next.freeformItems[i].sourceSlotID
                    presentSlots.insert(sid)
                    if let slot = slotMap[sid], next.freeformItems[i].url != slot.url {
                        next.freeformItems[i].url = slot.url
                        next.freeformItems[i].imageAspect = slot.imageAspect
                        next.freeformItems[i].contentScale = slot.contentScale
                        next.freeformItems[i].contentOffset = slot.contentOffset
                    }
                }

                // 3. 新增同步：把其他模式中新加入文档账本的槽位补放到画布上
                let newlyAdded = next.photoSlots.filter { !presentSlots.contains($0.slotID) }
                if !newlyAdded.isEmpty {
                    let px = CollageRenderer.canvasPixelSize(for: next)
                    let canvasAR = px.width / max(1, px.height)
                    for (idx, slot) in newlyAdded.enumerated() {
                        let normAR = max(0.2, slot.imageAspect) / max(0.2, canvasAR)
                        var w: CGFloat = 0.34
                        var h = w / normAR
                        if h > 0.42 { h = 0.42; w = h * normAR }
                        let jitter = CGFloat((next.freeformItems.count + idx) % 5) * 0.035
                        var item = makeItem(url: slot.url,
                                            frame: CGRect(x: max(0.05, min(0.95 - w, 0.28 + jitter)),
                                                          y: max(0.05, min(0.95 - h, 0.24 + jitter)),
                                                          width: w, height: h),
                                            sourceSlotID: slot.slotID, knownAspect: slot.imageAspect)
                        item.opacity = slot.opacity
                        item.brightness = slot.brightness
                        item.monochrome = slot.monochrome
                        item.film = slot.film
                        item.contentScale = slot.contentScale
                        item.contentOffset = slot.contentOffset
                        next.freeformItems.append(item)
                    }
                }
                next.pruneEmptyGroups()
            }

        case .strip:
            // 1. 移除已从文档账本删除的槽位
            next.stripItems.removeAll { $0.textLayer == nil && slotMap[$0.sourceSlotID] == nil }
            // 2. 原位更新换图后的 URL，保留长图已有排序
            var presentSlots = Set<UUID>()
            for i in next.stripItems.indices {
                let sid = next.stripItems[i].sourceSlotID
                presentSlots.insert(sid)
                if let slot = slotMap[sid], next.stripItems[i].url != slot.url {
                    next.stripItems[i].url = slot.url
                    next.stripItems[i].imageAspect = slot.imageAspect
                    next.stripItems[i].contentScale = 1
                    next.stripItems[i].contentOffset = .zero
                }
            }
            // 3. 将新槽位顺次追加到长图末尾
            for slot in next.photoSlots where !presentSlots.contains(slot.slotID) {
                var it = makeItem(url: slot.url, frame: CGRect(x: 0, y: 0, width: 1, height: 1), sourceSlotID: slot.slotID, knownAspect: slot.imageAspect)
                it.opacity = slot.opacity
                it.brightness = slot.brightness
                it.monochrome = slot.monochrome
                it.film = slot.film
                next.stripItems.append(it)
            }
        }

        selectedIDs = []
        selectedIndex = nil
        editingGroupID = nil
        commitState(next, actionName: mode.title)
    }

    /// 切换画布比例时同步按新画布像素尺寸重排所有参数化组合，确保右栏 px 读数与实际像素间距 1:1 严格一致！
    func reflowAllParameterizedGroups(in next: inout CollageDocumentState) {
        let canvasPx = CollageRenderer.canvasPixelSize(for: next)
        let groupsSnapshot = next.freeformGroups
        for g in groupsSnapshot {
            guard let meta = g.layoutMeta, !next.freeformItems.contains(where: { $0.groupID == g.id && $0.isLocked }) else { continue }
            let memberIDs = next.freeformItems.filter { $0.groupID == g.id }.map(\.id)
            guard memberIDs.count >= 2 else { continue }
            let res = CollageTemplates.applyLocalTemplate(
                kind: meta.kind,
                to: memberIDs,
                in: next,
                canvasSize: canvasPx,
                spacingH: meta.spacingH,
                spacingV: meta.spacingV,
                explicitBounds: meta.bounds,
                existingGroupID: g.id,
                bringToFront: false
            )
            next = res.newState
        }
    }

    private static let lastCustomWKey = "flipic.collage.lastCustomCanvasW"
    private static let lastCustomHKey = "flipic.collage.lastCustomCanvasH"

    func setCanvasPreset(_ preset: CollageCanvasPreset) {
        guard preset != state.canvasPreset else { return }
        var next = state
        if preset == .custom {
            let cur = CollageRenderer.canvasPixelSize(for: state)
            let savedW = UserDefaults.standard.integer(forKey: Self.lastCustomWKey)
            let savedH = UserDefaults.standard.integer(forKey: Self.lastCustomHKey)
            let lo = CollageCanvasPreset.minCustomSide, hi = CollageCanvasPreset.maxCustomSide
            if next.customCanvasWidth == nil || next.customCanvasHeight == nil {
                if savedW >= lo && savedW <= hi && savedH >= lo && savedH <= hi {
                    next.customCanvasWidth = savedW
                    next.customCanvasHeight = savedH
                } else {
                    next.customCanvasWidth = min(hi, max(lo, Int(cur.width.rounded())))
                    next.customCanvasHeight = min(hi, max(lo, Int(cur.height.rounded())))
                }
            }
        }
        next.canvasPreset = preset
        next.retainedBackgroundAspect = nil
        reflowAllParameterizedGroups(in: &next)
        commitState(next, actionName: L10n.t("collage.undo.ratio", "更改画布比例"))
        canvasView.fitCanvasToWindow()
    }

    /// 自定义画布宽 × 高（像素 300...12000）。done == false 时用于拖拽实时预览，done == true 时合并为单步撤销。
    func setCustomCanvasSize(width: Int, height: Int, done: Bool = true) {
        let lo = CollageCanvasPreset.minCustomSide, hi = CollageCanvasPreset.maxCustomSide
        let cw = min(hi, max(lo, width))
        let ch = min(hi, max(lo, height))
        if sliderDragStartState == nil && !done { sliderDragStartState = state }
        var next = state
        next.canvasPreset = .custom
        next.customCanvasWidth = cw
        next.customCanvasHeight = ch
        next.retainedBackgroundAspect = nil
        reflowAllParameterizedGroups(in: &next)
        if done {
            UserDefaults.standard.set(cw, forKey: Self.lastCustomWKey)
            UserDefaults.standard.set(ch, forKey: Self.lastCustomHKey)
            let origin = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: origin, to: next, actionName: L10n.t("collage.undo.customSize", "自定义画布尺寸"))
            canvasView.fitCanvasToWindow()
        } else {
            state = next
            refreshAllUI()
        }
    }

    /// 一键互换当前画布宽与高（2:3 ↔ 3:2、16:9 ↔ 9:16 直接切预设，其余切为自定义并互换像素宽高）。
    func swapCanvasOrientation() {
        switch state.canvasPreset {
        case .r2x3: setCanvasPreset(.r3x2); return
        case .r3x2: setCanvasPreset(.r2x3); return
        case .r16x9: setCanvasPreset(.r9x16); return
        case .r9x16: setCanvasPreset(.r16x9); return
        case .r1x1: return
        default:
            let cur = CollageRenderer.canvasPixelSize(for: state)
            setCustomCanvasSize(width: Int(cur.height.rounded()), height: Int(cur.width.rounded()), done: true)
        }
    }

    @objc private func ratioChanged() {
        let idx = ratioPopup.indexOfSelectedItem
        guard idx >= 0, idx < CollageCanvasPreset.allCases.count else { return }
        setCanvasPreset(CollageCanvasPreset.allCases[idx])
    }

    @objc private func stripDirTopChanged() {
        var next = state
        next.stripDirection = CollageStripDirection(rawValue: stripDirTopSeg.selectedSegment) ?? .vertical
        commitState(next, actionName: L10n.t("collage.undo.stripDir", "切换长图方向"))
    }

    // MARK: - 选区 / 组合 / 局部模板 / 对齐分布 公开方法（支持 UI 与自动化验收调用）

    func selectedFreeformItems() -> [CollageItem] {
        guard state.mode == .freeform else { return [] }
        return state.freeformItems.filter { selectedIDs.contains($0.id) }
    }

    /// 返回当前选区是否刚好涵盖某个组合的全部成员（含其下各层子组合；有多个匹配时取最外层）。
    private func fullMemberSelectedGroup() -> CollageGroup? {
        guard state.mode == .freeform else { return nil }
        return state.groupMatching(selection: selectedIDs)
    }

    /// 返回当前选区是否刚好对应当前这一层的一个完整组合（不含正在编辑的那个）
    private func activeSelectedGroup() -> CollageGroup? {
        guard let g = fullMemberSelectedGroup(), g.id != editingGroupID else { return nil }
        return g
    }

    func selectFreeformItems(ids: Set<UUID>, editingGroup: UUID? = nil) {
        guard state.mode == .freeform else { return }
        textSession.baseline = nil
        editingGroupID = editingGroup
        selectedIDs = ids.subtracting(state.freeformItems.filter(\.isLocked).map(\.id))
        if selectedIDs.count == 1, let only = selectedIDs.first {
            selectedIndex = state.freeformItems.firstIndex { $0.id == only }
        } else {
            selectedIndex = nil
        }
        canvasView.editingGroupID = editingGroupID
        canvasView.selectedIDs = selectedIDs
        canvasView.selectedIndex = selectedIndex
        refreshTopBar()
        rebuildRightInspector()
    }

    /// 进入组合编辑。选中该组合里第一个整体（子组合算一个整体，否则是第一张照片）。
    func enterGroupEdit(_ groupID: UUID) {
        guard state.mode == .freeform, let first = state.itemIndices(inGroup: groupID).first else { return }
        selectFreeformItems(ids: state.unitSelection(forItemAt: first, editing: groupID), editingGroup: groupID)
    }

    /// 退回上一层：选中刚才编辑的组合，编辑态回到它的外层组合（没有外层就回到画布）。
    func exitGroupEdit() {
        guard let egid = editingGroupID else { return }
        let memberIDs = state.itemIDs(inGroup: egid).subtracting(state.freeformItems.filter(\.isLocked).map(\.id))
        selectFreeformItems(ids: memberIDs, editingGroup: state.groupParent(of: egid))
    }

    /// ⌘G 组合（非破坏性：完整保留每张原图与构图参数）。
    /// 选中的整组合会作为子组合放进新组合里（可嵌套，⇧⌘G 一次只拆一层）；散照片直接成为新组合成员。
    func groupSelectedItems() {
        guard state.mode == .freeform else { return }
        let items = selectedFreeformItems()
        guard items.count >= 2 else {
            showToast(L10n.t("collage.toast.needTwoToGroup", "请先选中至少 2 张照片再组合"))
            return
        }
        if fullMemberSelectedGroup() != nil {
            if editingGroupID != nil {
                selectFreeformItems(ids: selectedIDs, editingGroup: nil)
            }
            showToast(L10n.t("collage.toast.alreadyGrouped", "选中的照片已经是一个组合"))
            return
        }
        var next = state
        let level = editingGroupID
        let selected = selectedIDs
        let gid = UUID()
        var wholeUnits: [UUID] = []
        var loose: [Int] = []
        for i in next.freeformItems.indices where selected.contains(next.freeformItems[i].id) {
            if wholeUnits.contains(where: { next.itemIndices(inGroup: $0).contains(i) }) { continue }
            let chain = next.groupChain(of: next.freeformItems[i])
            let below = level.flatMap { chain.firstIndex(of: $0) }.map { Array(chain[($0 + 1)...]) } ?? chain
            if let unit = below.first(where: { next.itemIDs(inGroup: $0).isSubset(of: selected) }) {
                wholeUnits.append(unit)
            } else {
                loose.append(i)
            }
        }
        let withinLevel = level.map { lv in items.allSatisfy { next.groupChain(of: $0).contains(lv) } } ?? false
        let parent = withinLevel ? level : nil
        let gName = L10n.f("collage.group.customFmt", "组合 (%d图)", items.count)
        next.freeformGroups.append(CollageGroup(id: gid, name: gName, layoutMeta: nil, parentID: parent))
        for u in wholeUnits {
            if let gi = next.freeformGroups.firstIndex(where: { $0.id == u }) { next.freeformGroups[gi].parentID = gid }
        }
        let affectedOldGroups = Set(loose.compactMap { next.freeformItems[$0].groupID })
        for i in loose { next.freeformItems[i].groupID = gid }
        for oldGID in affectedOldGroups {
            if let gi = next.freeformGroups.firstIndex(where: { $0.id == oldGID }) {
                next.freeformGroups[gi].layoutMeta = nil
            }
        }
        next.pruneEmptyGroups()
        editingGroupID = parent
        commitState(next, actionName: L10n.t("collage.ctx.group", "组合"))
        showToast(L10n.f("collage.toast.grouped", "已将 %d 张照片组合（双击可进入组合编辑）", items.count))
    }

    /// ⇧⌘G 取消组合：一次只拆一层。选中的是整组合就拆它；在组合内选了单张照片就拆正在编辑的这个组合。
    func ungroupSelectedItems() {
        guard state.mode == .freeform else { return }
        var targets: [UUID] = []
        for it in selectedFreeformItems() {
            if let u = state.unitGroupID(of: it, editing: editingGroupID), !targets.contains(u) { targets.append(u) }
        }
        if targets.isEmpty, let e = editingGroupID { targets = [e] }
        guard !targets.isEmpty else { return }
        var next = state
        var releasedIDs = Set<UUID>()
        var editing = editingGroupID
        for t in targets {
            releasedIDs.formUnion(next.itemIDs(inGroup: t))
            let up = next.groupParent(of: t)
            for i in next.freeformItems.indices where next.freeformItems[i].groupID == t { next.freeformItems[i].groupID = up }
            for i in next.freeformGroups.indices where next.freeformGroups[i].parentID == t { next.freeformGroups[i].parentID = up }
            next.freeformGroups.removeAll { $0.id == t }
            if editing == t { editing = up }
        }
        next.pruneEmptyGroups()
        editingGroupID = editing
        selectedIDs = releasedIDs
        commitState(next, actionName: L10n.t("collage.ctx.ungroup", "取消组合"))
        showToast(L10n.t("collage.toast.ungrouped", "已取消组合"))
    }

    /// 自由画布内局部套用模板（P0 #2 核心能力：只排选中照片，保留画布尺寸、底图、其他照片与构图！）
    @discardableResult
    func applyLocalTemplateToSelection(
        kind: CollageLocalTemplateKind,
        spacingH: CGFloat? = nil,
        spacingV: CGFloat? = nil,
        explicitBounds: CGRect? = nil
    ) -> UUID? {
        guard state.mode == .freeform else { return nil }
        let orderedSelected = state.freeformItems.filter { selectedIDs.contains($0.id) }
        guard orderedSelected.count >= 2 else {
            showToast(L10n.t("collage.toast.needTwoForLocal", "请框选或 ⇧/⌘/⌃ 多选至少 2 张照片再套用局部模板"))
            return nil
        }
        guard orderedSelected.allSatisfy({ $0.isPhotoItem }) else { return nil }
        let missing = orderedSelected.count - kind.spec.count
        guard missing <= 0 else {
            showToast(L10n.f("collage.layoutFix.short", "还差 %d 格，请增加行列", missing))
            return nil
        }
        let existingGroup = fullMemberSelectedGroup()
        let spH = spacingH ?? existingGroup?.layoutMeta?.spacingH ?? localSpacingH
        let spV = spacingV ?? existingGroup?.layoutMeta?.spacingV ?? localSpacingV
        localSpacingH = spH
        localSpacingV = spV

        let canvasPx = CollageRenderer.canvasPixelSize(for: state)
        let res = CollageTemplates.applyLocalTemplate(
            kind: kind,
            to: orderedSelected.map(\.id),
            in: state,
            canvasSize: canvasPx,
            spacingH: spH,
            spacingV: spV,
            explicitBounds: explicitBounds ?? existingGroup?.layoutMeta?.bounds,
            existingGroupID: existingGroup?.id,
            bringToFront: (existingGroup == nil),
            preserveOrder: false
        )
        editingGroupID = nil
        selectedIDs = Set(orderedSelected.map(\.id))
        commitState(res.newState, actionName: L10n.f("collage.undo.localTemplate", "局部排版 %@", kind.title))
        return res.groupID
    }

    /// 自由画布选中恰好 2 个未锁定图层时：一键互换两者的相框位置、所属组合与数组顺序（保留各自构图/滤镜/亮度与网格 layoutMeta）。
    func swapSelectedTwoFreeformItems() {
        guard state.mode == .freeform else { return }
        let indices = state.freeformItems.indices.filter { selectedIDs.contains(state.freeformItems[$0].id) && !state.freeformItems[$0].isLocked }
        guard indices.count == 2 else { return }
        let a = indices[0], b = indices[1]
        var next = state
        let frameA = next.freeformItems[a].frame
        let groupA = next.freeformItems[a].groupID
        next.freeformItems[a].frame = next.freeformItems[b].frame
        next.freeformItems[a].groupID = next.freeformItems[b].groupID
        next.freeformItems[b].frame = frameA
        next.freeformItems[b].groupID = groupA
        next.freeformItems.swapAt(a, b)
        commitState(next, actionName: L10n.t("collage.undo.swap", "互换照片位置"))
    }

    /// 实时调节已局部排版组合的横向/纵向真实像素间距（严格仅在选中完整网格组合时实时重排；部分多选仅更新预设间距，绝不误改未选照片！）
    func updateSelectedGroupSpacing(spacingH: CGFloat, spacingV: CGFloat, commit: Bool) {
        localSpacingH = spacingH
        localSpacingV = spacingV
        guard state.mode == .freeform else { return }

        guard let group = fullMemberSelectedGroup(), let meta = group.layoutMeta else {
            if commit { rebuildRightInspector() }
            return
        }

        if sliderDragStartState == nil && !commit {
            sliderDragStartState = state
        }
        let memberIDs = state.freeformItems.filter { $0.groupID == group.id }.map(\.id)
        let canvasPx = CollageRenderer.canvasPixelSize(for: state)
        let res = CollageTemplates.applyLocalTemplate(
            kind: meta.kind,
            to: memberIDs,
            in: state,
            canvasSize: canvasPx,
            spacingH: spacingH,
            spacingV: spacingV,
            explicitBounds: meta.bounds,
            existingGroupID: group.id,
            bringToFront: false
        )
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: res.newState, actionName: L10n.t("collage.undo.groupSpacing", "调整组合间距"))
        } else {
            state = res.newState
            canvasView.state = res.newState
        }
    }

    /// Changing a frame's ratio is independent of resetting its photo's crop.
    func setSelectedFrameAspect(_ aspect: CollageFrameAspect) {
        guard state.mode == .freeform, !selectedIDs.isEmpty,
              selectedFreeformItems().allSatisfy({ $0.isPhotoItem }) else { return }
        // Keep loose frames within their starting boxes. Reuse those boxes
        // while trying different ratios so switching back does not shrink them.
        func frames(in document: CollageDocumentState) -> [UUID: CGRect] {
            var boxes: [UUID: CGRect] = [:]
            for item in document.freeformItems where selectedIDs.contains(item.id) { boxes[item.id] = item.frame }
            return boxes
        }
        let current = frames(in: state)
        let boxes = selectionAspectBounds.flatMap { $0.result == current ? $0.original : nil } ?? current
        let next = CollageTemplates.editSelectionGeometry(in: state, ids: selectedIDs,
                                                          canvas: CollageRenderer.canvasPixelSize(for: state),
                                                          aspect: aspect, frameBounds: boxes)
        selectionAspectBounds = (boxes, frames(in: next))
        commitState(next, actionName: L10n.t("collage.layoutFix.aspect", "每格比例"))
    }

    func resetSelectedCrops(fitMode: CollageFitMode? = nil) {
        applyBatchStyleToSelection(actionName: L10n.t("collage.ctx.resetCrop", "重置框内构图")) {
            guard $0.isPhotoItem else { return }
            if let mode = fitMode { $0.fitMode = mode }
            $0.contentScale = 1
            $0.contentOffset = .zero
        }
    }

    private func currentSelectionPercent(in document: CollageDocumentState) -> CGFloat {
        guard let last = selectionScale, last.ids == selectedIDs,
              last.frames == document.freeformItems.filter({ selectedIDs.contains($0.id) }).map(\.frame)
        else { return 100 }
        return last.percent
    }

    /// Recalculate from the start of the drag. Repeated changes to the slider
    /// must neither compound the scale nor generate intermediate undo entries.
    func scaleSelection(to percent: CGFloat, fromPage: Bool, commit: Bool) {
        guard state.mode == .freeform, !selectedIDs.isEmpty else { return }
        let before = sliderDragStartState ?? state
        let target = min(200, max(20, percent.rounded()))
        let next = CollageTemplates.editSelectionGeometry(
            in: before, ids: selectedIDs, canvas: CollageRenderer.canvasPixelSize(for: before),
            scale: target / currentSelectionPercent(in: before), fromPage: fromPage
        )
        if commit {
            sliderDragStartState = nil
            selectionScale = (selectedIDs, next.freeformItems.filter { selectedIDs.contains($0.id) }.map(\.frame), target)
            commitTransition(from: before, to: next, actionName: L10n.t("collage.layoutFix.scale", "整体大小"))
        } else {
            sliderDragStartState = before
            state = next
            canvasView.state = next
        }
    }

    private var frameScaleHint: String {
        L10n.t("collage.layoutFix.scaleHint", "按住 ⌥ 拖手柄可原地等比缩放，⇧ 或 Ctrl 可自由拉伸。框内缩放只调整构图。")
    }

    private func addScaleControls(width: CGFloat) {
        let anchor = NSSegmentedControl(labels: [
            L10n.t("collage.layoutFix.selectionCenter", "选区中心"),
            L10n.t("collage.layoutFix.pageCenter", "画布中心"),
        ], trackingMode: .selectOne, target: nil, action: nil)
        anchor.controlSize = .small
        anchor.selectedSegment = scaleFromPage ? 1 : 0
        anchor.widthAnchor.constraint(equalToConstant: width).isActive = true
        anchor.onSegment { [weak self] sender in self?.scaleFromPage = sender.selectedSegment == 1 }
        let slider = makeSliderRow(title: L10n.t("collage.layoutFix.scale", "整体大小"),
                                   value: currentSelectionPercent(in: state), range: 20...200,
                                   unit: "%", width: width) { [weak self] value, done in
            guard let self else { return }
            self.scaleSelection(to: value, fromPage: self.scaleFromPage, commit: done)
        }
        slider.toolTip = frameScaleHint
        rightStack.addArrangedSubview(slider)
        rightStack.addArrangedSubview(anchor)
    }

    private func addCellControls(selected: [CollageItem], width: CGFloat) {
        // 与单张「相框比例」同一组选项、同一顺序：自由 / 原图 / 1:1 / 3:4 / 4:5 / 2:3 / 3:2 / 16:9 / 9:16。
        // 「原图」即各自原图比例；「自由」不再套用固定比例。
        let allAspects = CollageFrameAspect.allCases
        for r in stride(from: 0, to: allAspects.count, by: 3) {
            var buttons: [NSView] = []
            for c in 0..<3 where r + c < allAspects.count {
                let asp = allAspects[r + c]
                buttons.append(makeMiniActionButton(asp.label, active: selected.allSatisfy { $0.aspectLock == asp }) { [weak self] in
                    self?.setSelectedFrameAspect(asp)
                })
            }
            rightStack.addArrangedSubview(makeButtonRow(buttons, spacing: 4, width: width))
        }
        let fit = NSSegmentedControl(labels: [
            L10n.t("collage.fit.fill", "填满相框"), L10n.t("collage.fit.contain", "完整显示")
        ], trackingMode: .selectOne, target: nil, action: nil)
        fit.controlSize = .small
        fit.selectedSegment = selected.allSatisfy { $0.fitMode == selected[0].fitMode } ? selected[0].fitMode.rawValue : -1
        fit.widthAnchor.constraint(equalToConstant: width).isActive = true
        fit.onSegment { [weak self] sender in
            self?.resetSelectedCrops(fitMode: CollageFitMode(rawValue: sender.selectedSegment))
        }
        rightStack.addArrangedSubview(fit)
        let reset = makeMiniActionButton(L10n.t("collage.ctx.resetCrop", "重置框内构图"), active: false) { [weak self] in
            self?.resetSelectedCrops()
        }
        reset.widthAnchor.constraint(equalToConstant: width).isActive = true
        rightStack.addArrangedSubview(reset)
    }

    private func addLocalGridOptions(to stack: NSStackView, count: Int, current: CollageLocalTemplateKind?, width: CGFloat) {
        let layouts = CollageTemplates.recommendedLocalTemplates(for: count)
        // Never show an undersized shortcut. Empty slots are disclosed next
        // to the layout, including before the user chooses a custom grid.
        let buttons = layouts.map { kind -> NSButton in
            let spec = kind.spec
            let title: String
            if case .grid(_, 1) = kind {
                title = L10n.t("collage.layoutFix.row", "选中横排")
            } else if case .grid(1, _) = kind {
                title = L10n.t("collage.layoutFix.column", "选中竖排")
            } else if spec.count > count {
                title = kind.title + " · " + L10n.f("collage.layoutFix.spare", "空 %d 格", spec.count - count)
            } else {
                title = kind.title
            }
            let btn = makeMiniActionButton(title, active: kind == current) { [weak self] in
                self?.applyLocalTemplateToSelection(kind: kind)
            }
            btn.font = .systemFont(ofSize: 10.5)
            btn.toolTip = title + " · " + kind.title
            btn.image = Self.layoutPreview(spec)
            btn.imagePosition = .imageLeading
            return btn
        }
        var offset = 0
        while offset < buttons.count {
            let row = NSStackView()
            row.orientation = .horizontal
            row.distribution = .fillEqually
            row.spacing = 4
            row.widthAnchor.constraint(equalToConstant: width).isActive = true
            let pair = buttons.dropFirst(offset).prefix(2)
            let fits = pair.allSatisfy { $0.intrinsicContentSize.width <= (width - row.spacing) / 2 }
            let count = fits ? pair.count : 1
            for button in pair.prefix(count) { row.addArrangedSubview(button) }
            offset += count
            stack.addArrangedSubview(row)
        }

        let suggested = layouts.first { ($0.spec.regularGrid?.rows ?? 0) > 1 && ($0.spec.regularGrid?.cols ?? 0) > 1 }
        let initial = current?.spec.regularGrid ?? suggested?.spec.regularGrid ?? layouts.first?.spec.regularGrid
        let cols = NSStepper(), rows = NSStepper()
        for step in [cols, rows] {
            step.minValue = 1
            step.maxValue = Double(CollageTemplates.localAxisLimit)
            step.controlSize = .small
        }
        cols.identifier = NSUserInterfaceItemIdentifier("collage.local.cols")
        rows.identifier = NSUserInterfaceItemIdentifier("collage.local.rows")
        cols.integerValue = initial?.cols ?? CollageTemplates.localAxisLimit
        rows.integerValue = initial?.rows ?? CollageTemplates.localAxisLimit
        let columnsLabel = NSTextField(labelWithString: "")
        let rowsLabel = NSTextField(labelWithString: "")
        let note = NSTextField(wrappingLabelWithString: "")
        note.preferredMaxLayoutWidth = width
        for label in [columnsLabel, rowsLabel, note] {
            label.font = .monospacedDigitSystemFont(ofSize: 10.5, weight: .medium)
        }
        let apply = makeMiniActionButton(L10n.t("collage.local.apply", "套用"), active: false) { [weak self] in
            self?.applyLocalTemplateToSelection(kind: .grid(cols: cols.integerValue, rows: rows.integerValue))
        }
        apply.identifier = NSUserInterfaceItemIdentifier("collage.local.apply")
        let custom = NSStackView(views: [columnsLabel, cols, rowsLabel, rows, apply])
        custom.orientation = .horizontal
        custom.alignment = .centerY
        custom.spacing = 4
        custom.widthAnchor.constraint(equalToConstant: width).isActive = true
        custom.distribution = .equalSpacing
        stack.addArrangedSubview(custom)
        stack.addArrangedSubview(note)
        let update = { [weak cols, weak rows, weak apply] in
            guard let cols, let rows, let apply else { return }
            columnsLabel.stringValue = L10n.f("collage.grid.cols", "%d 列", cols.integerValue)
            rowsLabel.stringValue = L10n.f("collage.grid.rows", "%d 行", rows.integerValue)
            let extra = cols.integerValue * rows.integerValue - count
            apply.isEnabled = extra >= 0
            note.isHidden = extra == 0
            note.textColor = extra < 0 ? .systemOrange : .secondaryLabelColor
            note.stringValue = extra < 0
                ? L10n.f("collage.layoutFix.short", "还差 %d 格，请增加行列", -extra)
                : L10n.f("collage.layoutFix.spare", "空 %d 格", extra)
        }
        cols.bindClosure { _ in update() }
        rows.bindClosure { _ in update() }
        update()
    }

    private static func layoutPreview(_ spec: CollageTemplateSpec) -> NSImage {
        let image = NSImage(size: NSSize(width: 16, height: 13), flipped: true) { box in
            NSColor.black.setFill()
            for cell in spec.cells {
                let rect = CGRect(x: cell.minX * box.width, y: cell.minY * box.height,
                                  width: cell.width * box.width, height: cell.height * box.height)
                NSBezierPath(rect: rect.insetBy(dx: min(0.6, rect.width / 5), dy: min(0.6, rect.height / 5))).fill()
            }
            return true
        }
        image.isTemplate = true
        return image
    }

    /// 批量设置选中照片样式（描边/圆角/投影）
    func applyBatchStyleToSelection(actionName: String, commit: Bool = true, mutate: (inout CollageItem) -> Void) {
        guard state.mode == .freeform, !selectedIDs.isEmpty else { return }
        if sliderDragStartState == nil && !commit {
            sliderDragStartState = state
        }
        var next = state
        for i in next.freeformItems.indices where selectedIDs.contains(next.freeformItems[i].id) {
            mutate(&next.freeformItems[i])
        }
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: actionName)
        } else {
            state = next
            canvasView.state = next
        }
    }

    func applyAlignAction(_ action: CollageAlignAction) {
        guard state.mode == .freeform, !selectedIDs.isEmpty else { return }
        let next = CollageTemplates.applyAlign(action, in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID)
        commitState(next, actionName: L10n.t("collage.sec.alignDist", "对齐与分布"))
    }

    func applyDistributeAction(_ action: CollageDistributeAction) {
        guard state.mode == .freeform else { return }
        let units = CollageTemplates.selectionUnits(in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID)
        guard units.count >= 3 else {
            showToast(L10n.t("collage.toast.needThreeDist", "等距分布需要选中至少 3 张照片或组合"))
            return
        }
        let next = CollageTemplates.applyDistribute(action, in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID)
        commitState(next, actionName: L10n.t("collage.sec.alignDist", "等距分布"))
    }

    func applyUniformSizeAction(_ action: CollageUniformSizeAction) {
        guard state.mode == .freeform, selectedIDs.count >= 2 else { return }
        let next = CollageTemplates.applyUniformSize(action, in: state, selectedIDs: selectedIDs)
        commitState(next, actionName: L10n.t("collage.sec.uniformSize", "统一尺寸"))
    }

    /// 将当前选中的部分照片/组合作为「非破坏性可复用组合」存入成品盒（P1 #7）
    @discardableResult
    func saveSelectionToOutputBox(preferredName: String? = nil, synchronous: Bool = false) -> CollageOutputEntry? {
        let snapshot = state
        let selected = selectedFreeformItems()
        guard let selection = CollageSelection(selected, in: snapshot) else { return nil }
        let missing = CollageRenderer.missingSourceURLs(for: selected)
        guard missing.isEmpty else { showMissingSourceToast(missing); return nil }
        let payload = selection.reusableGroup(named: preferredName)
        let groupName = payload.groupName

        if synchronous {
            guard let cg = CollageRenderer.renderFinalCGImage(state: snapshot, scope: .selection(selected)),
                  let entry = CollageOutputStore.shared.save(cgImage: cg, preferredName: groupName, reusableGroup: payload) else {
                return nil
            }
            trayDock.switchTab(.outputBox)
            showToast(L10n.f("collage.toast.savedGroupBox", "已将组合「%@」存入成品盒，可拖回画布或长图复用", entry.name))
            return entry
        }

        guard toOutputBoxBtn.isEnabled else { return nil }
        toOutputBoxBtn.isEnabled = false
        DispatchQueue.global(qos: .userInitiated).async { [weak self] in
            let cg = CollageRenderer.renderFinalCGImage(state: snapshot, scope: .selection(selected))
            DispatchQueue.main.async {
                guard let self else { return }
                self.toOutputBoxBtn.isEnabled = true
                guard let cg, let entry = CollageOutputStore.shared.save(cgImage: cg, preferredName: groupName, reusableGroup: payload) else {
                    self.showToast(L10n.t("collage.outputs.writeError", "无法更新成品盒，请检查磁盘空间与权限"))
                    return
                }
                self.trayDock.switchTab(.outputBox)
                self.showToast(L10n.f("collage.toast.savedGroupBox", "已将组合「%@」存入成品盒，可拖回画布或长图复用", entry.name))
            }
        }
        return nil
    }

    /// 将成品盒里的可复用组合无损解包回自由画布（保留全部原图、裁切、描边与参数化间距！）
    @discardableResult
    func unpackReusableGroup(_ payload: CollageReusableGroupPayload, at normalizedCenter: CGPoint? = nil) -> UUID? {
        guard state.mode == .freeform, !payload.items.isEmpty else { return nil }
        var next = state
        let px = CollageRenderer.canvasPixelSize(for: next)
        let canvasAR = px.width / max(1, px.height)
        let normAR = max(0.2, min(4.5, payload.aspectRatio / max(0.2, canvasAR)))

        var w: CGFloat = 0.44
        var h = w / normAR
        if h > 0.48 { h = 0.48; w = h * normAR }
        if w > 0.72 { w = 0.72; h = w / normAR }

        let center = normalizedCenter ?? CGPoint(x: 0.66, y: 0.66)
        let bx = max(0.04, min(0.96 - w, center.x - w * 0.5))
        let by = max(0.04, min(0.96 - h, center.y - h * 0.5))
        let targetBounds = CGRect(x: bx, y: by, width: w, height: h)

        let newGroupID = UUID()
        var newMeta = payload.layoutMeta
        if newMeta != nil { newMeta?.bounds = targetBounds }
        next.freeformGroups.append(CollageGroup(id: newGroupID, name: payload.groupName, layoutMeta: newMeta))

        // 嵌套组合：还原整套层级。旧成品盒条目没有 nestedGroups，仍按单层组合解包。
        var groupRemap: [UUID: UUID] = [:]
        var innerReflow: [(gid: UUID, meta: CollageGroupLayoutMeta, bounds: CGRect)] = []
        if let nested = payload.nestedGroups, !nested.isEmpty {
            let known = Set(nested.map(\.id))
            let roots = nested.filter { $0.parentID.map(known.contains) != true }
            if roots.count == 1, payload.items.allSatisfy({ $0.groupID.map(known.contains) == true }) {
                groupRemap[roots[0].id] = newGroupID
            }
            for g in nested where groupRemap[g.id] == nil { groupRemap[g.id] = UUID() }
            for g in nested where groupRemap[g.id] != newGroupID {
                var meta = g.layoutMeta
                if var m = meta {
                    m.bounds = CGRect(x: targetBounds.minX + m.bounds.minX * targetBounds.width,
                                      y: targetBounds.minY + m.bounds.minY * targetBounds.height,
                                      width: m.bounds.width * targetBounds.width,
                                      height: m.bounds.height * targetBounds.height)
                    meta = m
                }
                let gid = groupRemap[g.id]!
                next.freeformGroups.append(CollageGroup(id: gid, name: g.name, layoutMeta: meta,
                                                        parentID: g.parentID.flatMap { groupRemap[$0] } ?? newGroupID))
                if let meta { innerReflow.append((gid, meta, meta.bounds)) }
            }
        }

        var newOrderedIDs: [UUID] = []
        var newIDs = Set<UUID>()
        for tpl in payload.items {
            var it = tpl
            it.id = UUID()
            // 复用的副本拥有独立 sourceSlotID，后续编辑原图或跨模式换图不互相误伤
            it.sourceSlotID = UUID()
            it.groupID = tpl.groupID.flatMap { groupRemap[$0] } ?? newGroupID
            it.frame = CGRect(
                x: targetBounds.minX + tpl.frame.minX * targetBounds.width,
                y: targetBounds.minY + tpl.frame.minY * targetBounds.height,
                width: tpl.frame.width * targetBounds.width,
                height: tpl.frame.height * targetBounds.height
            )
            next.freeformItems.append(it)
            next.upsertPhotoSlot(
                slotID: it.sourceSlotID,
                url: it.url,
                imageAspect: it.imageAspect,
                contentScale: it.contentScale,
                contentOffset: it.contentOffset, fitMode: it.fitMode, opacity: it.opacity, monochrome: it.monochrome
            )
            newOrderedIDs.append(it.id)
            newIDs.insert(it.id)
        }

        // 若携带参数化网格元信息，立即在新目标边界内按原真实像素间距重排，保证滑块读数与成片实际像素间距 100% 一致！
        if let meta = newMeta {
            let reflowed = CollageTemplates.applyLocalTemplate(
                kind: meta.kind,
                to: newOrderedIDs,
                in: next,
                canvasSize: px,
                spacingH: meta.spacingH,
                spacingV: meta.spacingV,
                explicitBounds: targetBounds,
                existingGroupID: newGroupID,
                bringToFront: false
            )
            next = reflowed.newState
        }
        for inner in innerReflow {
            let members = next.freeformItems.filter { $0.groupID == inner.gid }.map(\.id)
            guard members.count >= 2 else { continue }
            next = CollageTemplates.applyLocalTemplate(
                kind: inner.meta.kind, to: members, in: next, canvasSize: px,
                spacingH: inner.meta.spacingH, spacingV: inner.meta.spacingV,
                explicitBounds: inner.bounds, existingGroupID: inner.gid, bringToFront: false).newState
        }

        editingGroupID = nil
        selectedIDs = newIDs
        commitState(next, actionName: L10n.t("collage.undo.unpackGroup", "放入可复用组合"), photosMutated: true)
        showToast(L10n.f("collage.toast.unpackedGroup", "已放回可编辑组合「%@」（%d 张）", payload.groupName, payload.items.count))
        return newGroupID
    }

    func clearOutputBoxSafely() {
        if !CollageOutputStore.shared.clearAll(keepingInUsePaths: allProtectedFilePaths()) {
            showToast(L10n.t("collage.outputs.writeError", "无法更新成品盒，请检查磁盘空间与权限"))
        }
        refreshTray()
    }

    // MARK: - 左侧模式面板动态构建

    private func clearStack(_ stack: NSStackView) {
        for v in stack.arrangedSubviews {
            stack.removeArrangedSubview(v)
            v.removeFromSuperview()
        }
    }

    private func sectionHeader(_ text: String) -> NSTextField {
        let lbl = NSTextField(labelWithString: text)
        lbl.font = .systemFont(ofSize: 11.5, weight: .semibold)
        lbl.textColor = .secondaryLabelColor
        return lbl
    }

    func rebuildLeftSidebar() {
        clearStack(leftStack)
        let innerW: CGFloat = 212
        let recent = CollageDraftBrowser.button()
        recent.widthAnchor.constraint(equalToConstant: innerW).isActive = true
        leftStack.addArrangedSubview(recent)
        leftStack.addArrangedSubview(CollageTemplateLibraryView(width: innerW))

        switch state.mode {
        case .template:
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.customGrid", "自定义网格")))
            let gridBox = makeCard(width: innerW)
            let row1 = NSStackView()
            row1.orientation = .horizontal
            row1.spacing = 6
            row1.alignment = .centerY

            let colLbl = NSTextField(labelWithString: L10n.f("collage.grid.cols", "%d 列", state.customCols))
            colLbl.font = .monospacedDigitSystemFont(ofSize: 12, weight: .medium)
            let colStep = NSStepper()
            colStep.minValue = 1; colStep.maxValue = 6; colStep.integerValue = state.customCols
            colStep.target = self; colStep.action = #selector(customColsChanged(_:))

            let xLbl = NSTextField(labelWithString: "×")
            xLbl.textColor = .secondaryLabelColor

            let rowLbl = NSTextField(labelWithString: L10n.f("collage.grid.rows", "%d 行", state.customRows))
            rowLbl.font = .monospacedDigitSystemFont(ofSize: 12, weight: .medium)
            let rowStep = NSStepper()
            rowStep.minValue = 1; rowStep.maxValue = 6; rowStep.integerValue = state.customRows
            rowStep.target = self; rowStep.action = #selector(customRowsChanged(_:))

            row1.addArrangedSubview(colLbl); row1.addArrangedSubview(colStep)
            row1.addArrangedSubview(xLbl)
            row1.addArrangedSubview(rowLbl); row1.addArrangedSubview(rowStep)

            let quickRow = NSStackView()
            quickRow.orientation = .horizontal
            quickRow.distribution = .fillEqually
            quickRow.spacing = 5
            quickRow.addArrangedSubview(makeMiniActionButton("1:1", active: state.useCustomGrid && state.customCols == 1 && state.customRows == 1) { [weak self] in
                self?.applyCustomGrid(cols: 1, rows: 1, alsoRatio: .r1x1)
            })
            quickRow.addArrangedSubview(makeMiniActionButton("2×2", active: state.useCustomGrid && state.customCols == 2 && state.customRows == 2) { [weak self] in
                self?.applyCustomGrid(cols: 2, rows: 2, alsoRatio: nil)
            })
            quickRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.grid.9grid", "九宫格"), active: state.useCustomGrid && state.customCols == 3 && state.customRows == 3) { [weak self] in
                self?.applyCustomGrid(cols: 3, rows: 3, alsoRatio: .r1x1)
            })

            let boxStack = NSStackView(views: [row1, quickRow])
            boxStack.orientation = .vertical
            boxStack.alignment = .leading
            boxStack.spacing = 8
            boxStack.translatesAutoresizingMaskIntoConstraints = false
            gridBox.addSubview(boxStack)
            NSLayoutConstraint.activate([
                boxStack.topAnchor.constraint(equalTo: gridBox.topAnchor, constant: 8),
                boxStack.leadingAnchor.constraint(equalTo: gridBox.leadingAnchor, constant: 8),
                boxStack.trailingAnchor.constraint(equalTo: gridBox.trailingAnchor, constant: -8),
                boxStack.bottomAnchor.constraint(equalTo: gridBox.bottomAnchor, constant: -8),
                quickRow.widthAnchor.constraint(equalTo: boxStack.widthAnchor),
            ])
            leftStack.addArrangedSubview(gridBox)

            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.templates", "精选版式与横竖混排")))
            leftStack.addArrangedSubview(buildTemplateThumbnailGrid(width: innerW))

            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.bgQuick", "画布底色")))
            leftStack.addArrangedSubview(buildQuickBackgroundStrip(width: innerW))

        case .freeform:
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.layoutFix.pageRatio", "整页比例") + " · " + state.canvasPreset.label))
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.layoutFix.pageLayout", "整页重排")))
            let autoRow = NSStackView()
            autoRow.orientation = .horizontal
            autoRow.distribution = .fillEqually
            autoRow.spacing = 6
            autoRow.translatesAutoresizingMaskIntoConstraints = false
            autoRow.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            autoRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.auto.portrait", "竖版排版"), active: false) { [weak self] in
                self?.runAutoLayout(landscape: false)
            })
            autoRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.auto.landscape", "横版排版"), active: false) { [weak self] in
                self?.runAutoLayout(landscape: true)
            })
            leftStack.addArrangedSubview(autoRow)

            let utilRow = NSStackView()
            utilRow.orientation = .horizontal
            utilRow.distribution = .fillEqually
            utilRow.spacing = 6
            utilRow.translatesAutoresizingMaskIntoConstraints = false
            utilRow.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            utilRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.btn.selectAll", "全选 (⌘A)"), active: false) { [weak self] in
                self?.canvasView.selectAllFreeformItems()
            })
            utilRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.auto.clearCanvas", "清空画布"), active: false) { [weak self] in
                self?.clearCurrentCanvas()
            })
            leftStack.addArrangedSubview(utilRow)
            if state.freeformItems.contains(where: { $0.isLocked }) {
                let unlock = makeMiniActionButton(L10n.t("collage.layers.unlockAll", "全部解锁") + "  ⌥⌘L", active: false) { [weak self] in
                    self?.canvasView.unlockAll()
                }
                unlock.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                leftStack.addArrangedSubview(unlock)
            }
            let offPaper = canvasView.offPaperCount
            if offPaper > 0 {
                let reveal = makeMiniActionButton(L10n.f("collage.viewportFix.reveal", "找回纸外素材 (%d)", offPaper), active: false) { [weak self] in
                    self?.canvasView.revealOffPaperItems()
                }
                reveal.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                reveal.toolTip = L10n.t("collage.viewportFix.note", "纸外部分只在编辑时显示，不会导出。点此查看全部素材，不改变排版。")
                leftStack.addArrangedSubview(reveal)
            }

            let addText = makeMiniActionButton(L10n.t("collage.edit.textAdd", "添加文字…"), active: false) { [weak self] in
                self?.beginNewCaption()
            }
            let paste = makeMiniActionButton(L10n.t("menu.paste", "粘贴") + " ⌘V", active: false) { [weak self] in
                guard let self else { return }
                self.pasteImages(from: self.imagePasteboard)
            }
            paste.toolTip = L10n.t("menu.paste", "粘贴") + "  ⌘V / ⌃V"
            let addRow = NSStackView(views: [addText, paste])
            addRow.distribution = .fillEqually
            addRow.spacing = 6
            addRow.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            leftStack.addArrangedSubview(addRow)

            // 形状工具（可做海报底块/细线/点缀，闭合形状拖入照片即变异形相框）
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.shapes", "形状与相框（拖图入框）")))
            let allShapes = CollageShapeKind.allCases
            for r in stride(from: 0, to: allShapes.count, by: 4) {
                var btns: [NSView] = []
                for c in 0..<4 where r + c < allShapes.count {
                    let kind = allShapes[r + c]
                    let b = makeMiniActionButton(kind.label, active: false) { [weak self] in
                        self?.addShapeToCanvas(kind: kind, hollow: false)
                    }
                    b.image = kind.templateIcon(size: 12)
                    b.imagePosition = .imageAbove
                    b.font = .systemFont(ofSize: 10, weight: .medium)
                    b.toolTip = kind.canHoldPhoto
                        ? L10n.f("collage.shape.tipPhoto", "添加%@（可独立装饰，也可把照片拖进框里裁剪）", kind.label)
                        : L10n.t("collage.shape.tipLine", "添加装饰直线（支持虚线、粗细与旋转）")
                    btns.append(b)
                }
                leftStack.addArrangedSubview(makeButtonRow(btns, spacing: 4, width: innerW))
            }
            let hollowBtn = makeMiniActionButton(L10n.t("collage.shape.hollowFrame", "空心细线框"), active: false) { [weak self] in
                self?.addShapeToCanvas(kind: .rectangle, hollow: true)
            }
            hollowBtn.image = CollageShapeKind.rectangle.templateIcon(size: 12)
            hollowBtn.imagePosition = .imageLeading
            hollowBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            leftStack.addArrangedSubview(hollowBtn)

            // 一键海报字组预设（含自动读取当前照片 EXIF 参数条）
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.posterPresets", "海报字组预设")))
            let presets = CollagePosterPreset.allCases
            for r in stride(from: 0, to: presets.count, by: 2) {
                var btns: [NSView] = []
                for c in 0..<2 where r + c < presets.count {
                    let preset = presets[r + c]
                    btns.append(makeMiniActionButton(preset.label, active: false) { [weak self] in
                        self?.addPosterPreset(preset)
                    })
                }
                leftStack.addArrangedSubview(makeButtonRow(btns, spacing: 5, width: innerW))
            }

            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.canvasBg", "画布底图与基底")))
            let bgSeg = NSSegmentedControl(labels: [
                L10n.t("collage.bgTab.paper", "纸纹"),
                L10n.t("collage.bgTab.solid", "纯色"),
                L10n.t("collage.bgTab.gradient", "渐变"),
                L10n.t("collage.bgTab.local", "底图库"),
            ], trackingMode: .selectOne, target: self, action: #selector(bgTabChanged(_:)))
            bgSeg.controlSize = .small
            bgSeg.selectedSegment = activeBgTab.rawValue
            bgSeg.translatesAutoresizingMaskIntoConstraints = false
            bgSeg.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            leftStack.addArrangedSubview(bgSeg)

            leftStack.addArrangedSubview(buildFreeformBgPicker(width: innerW))

        case .strip:
            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.stripBase", "输出基准分辨率")))
            let resRow = NSStackView()
            resRow.orientation = .horizontal
            resRow.distribution = .fillEqually
            resRow.spacing = 5
            resRow.translatesAutoresizingMaskIntoConstraints = false
            resRow.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            for px in [1600, 2160, 3000] {
                resRow.addArrangedSubview(makeMiniActionButton("\(px)px", active: state.stripBasePixels == px) { [weak self] in
                    guard let self else { return }
                    var next = self.state
                    next.stripBasePixels = px
                    self.commitState(next, actionName: L10n.t("collage.sec.stripBase", "输出基准分辨率"))
                })
            }
            leftStack.addArrangedSubview(resRow)

            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.stripActions", "快捷操作")))
            let actStack = NSStackView()
            actStack.orientation = .vertical
            actStack.spacing = 6
            actStack.translatesAutoresizingMaskIntoConstraints = false
            actStack.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            let fitTitle = state.stripDirection == .vertical
                ? L10n.t("collage.viewportFix.fitWidth", "适合宽度")
                : L10n.t("collage.viewportFix.fitHeight", "适合高度")
            let fitButton = makeMiniActionButton(fitTitle, active: false) { [weak self] in
                self?.canvasView.fitStripCrossAxis()
            }
            fitButton.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            actStack.addArrangedSubview(fitButton)
            let loadAllBtn = makeMiniActionButton(L10n.t("collage.strip.loadBox", "导入照片盒全部照片"), active: false) { [weak self] in
                self?.addAllPhotoBoxToCanvas()
            }
            loadAllBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            let clrBtn = makeMiniActionButton(L10n.t("collage.strip.clear", "清空拼接队列"), active: false) { [weak self] in
                self?.clearCurrentCanvas()
            }
            clrBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            actStack.addArrangedSubview(loadAllBtn)
            actStack.addArrangedSubview(clrBtn)
            leftStack.addArrangedSubview(actStack)

            leftStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.bgQuick", "画布底色")))
            leftStack.addArrangedSubview(buildQuickBackgroundStrip(width: innerW))
        }
    }

    private func buildTemplateThumbnailGrid(width: CGFloat) -> NSView {
        let grid = NSStackView()
        grid.orientation = .vertical
        grid.spacing = 6
        grid.translatesAutoresizingMaskIntoConstraints = false

        let templates = CollageTemplates.allBuiltIn
        let cols = 2
        let cardW = floor((width - 6) / 2.0)

        var idx = 0
        while idx < templates.count {
            let row = NSStackView()
            row.orientation = .horizontal
            row.spacing = 6
            for c in 0..<cols where idx + c < templates.count {
                let spec = templates[idx + c]
                let active = (!state.useCustomGrid && state.templateID == spec.id)
                let btn = CollageTemplateCardView(spec: spec, active: active, showProBadge: spec.isPro && !CollageProGate.isUnlocked, width: cardW) { [weak self] in
                    self?.selectTemplate(spec)
                }
                row.addArrangedSubview(btn)
            }
            grid.addArrangedSubview(row)
            idx += cols
        }
        return grid
    }

    private func buildQuickBackgroundStrip(width: CGFloat) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.spacing = 8
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        if state.background.canRemove { wrap.addArrangedSubview(removeBackgroundButton(width: width)) }
        wrap.addArrangedSubview(buildUnifiedSolidColorPanel(width: width, twoRowPresets: false))
        return wrap
    }

    private func removeBackgroundButton(width: CGFloat) -> NSButton {
        let button = makeMiniActionButton(L10n.t("collage.bg.remove", "移除底图"), active: false) { [weak self] in
            self?.removeBackground()
        }
        button.image = NSImage(systemSymbolName: "xmark.circle", accessibilityDescription: nil)
        button.imagePosition = .imageLeading
        button.isEnabled = state.background.canRemove
        button.widthAnchor.constraint(equalToConstant: width).isActive = true
        return button
    }

    private func buildFreeformBgPicker(width: CGFloat) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.spacing = 8
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        wrap.addArrangedSubview(removeBackgroundButton(width: width))
        switch activeBgTab {
        case .paper:
            let group = NSSegmentedControl(labels: [
                L10n.t("collage.paper.classic", "经典"), L10n.t("collage.paper.festive", "喜庆")
            ], trackingMode: .selectOne, target: nil, action: nil)
            group.controlSize = .small
            group.selectedSegment = showFestivePapers ? 1 : 0
            group.widthAnchor.constraint(equalToConstant: width).isActive = true
            group.onSegment { [weak self] sender in
                self?.showFestivePapers = sender.selectedSegment == 1
                self?.rebuildLeftSidebar()
            }
            wrap.addArrangedSubview(group)
            let cardW = floor((width - 6) / 2.0)
            let styles = CollagePaperStyle.allCases.filter { $0.isFestive == showFestivePapers }
            for r in stride(from: 0, to: styles.count, by: 2) {
                let row = NSStackView()
                row.orientation = .horizontal
                row.spacing = 6
                for c in 0..<2 where r + c < styles.count {
                    let st = styles[r + c]
                    let active = (state.background == .paper(st))
                    row.addArrangedSubview(makePaperCard(style: st, active: active, width: cardW))
                }
                wrap.addArrangedSubview(row)
            }

        case .solid:
            wrap.addArrangedSubview(buildUnifiedSolidColorPanel(width: width, twoRowPresets: true))

        case .gradient:
            let cardW = floor((width - 6) / 2.0)
            let grads = CollageBackgrounds.gradientPresets
            for r in stride(from: 0, to: grads.count, by: 2) {
                let row = NSStackView(); row.orientation = .horizontal; row.spacing = 6
                for c in 0..<2 where r + c < grads.count {
                    let g = grads[r + c]
                    let active = (state.background == .gradient(g.startHex, g.endHex, g.angleDeg))
                    row.addArrangedSubview(makeGradientCard(g, active: active, width: cardW))
                }
                wrap.addArrangedSubview(row)
            }

        case .local:
            let btnRow = NSStackView()
            btnRow.orientation = .horizontal
            btnRow.distribution = .fillEqually
            btnRow.spacing = 5
            btnRow.widthAnchor.constraint(equalToConstant: width).isActive = true
            btnRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.bg.addFolder", "+ 挂载目录"), active: false) { [weak self] in
                self?.importBackgroundFolder()
            })
            btnRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.bg.addFile", "+ 单张底图"), active: false) { [weak self] in
                self?.importBackgroundImages()
            })
            wrap.addArrangedSubview(btnRow)

            let library = CollageBackgroundLibrary.shared
            let imgs = library.imageURLs
            if !imgs.isEmpty || !library.folderURLs.isEmpty {
                let menu = NSPopUpButton(frame: .zero, pullsDown: true)
                menu.controlSize = .small
                menu.identifier = .init("collage.library.manage")
                menu.addItem(withTitle: L10n.t("collage.library.manage", "管理底图库"))
                for url in library.folderURLs {
                    let item = NSMenuItem(title: L10n.t("collage.library.unmount", "移除目录") + " · " + url.lastPathComponent,
                                          action: #selector(unmountBackgroundFolder(_:)), keyEquivalent: "")
                    item.representedObject = url
                    item.toolTip = url.path
                    item.target = self
                    menu.menu?.addItem(item)
                }
                let clear = NSMenuItem(title: L10n.t("collage.library.clear", "清空底图库…"),
                                       action: #selector(confirmClearLibrary), keyEquivalent: "")
                clear.target = self
                menu.menu?.addItem(clear)
                menu.widthAnchor.constraint(equalToConstant: width).isActive = true
                wrap.addArrangedSubview(menu)
            }
            if imgs.isEmpty {
                let hint = NSTextField(wrappingLabelWithString: L10n.t("collage.bg.localEmpty", "挂载本地底图文件夹后将自动记忆，下次打开立即可用，且输出分辨率保底 ≥2160px 不糊图。"))
                hint.font = .systemFont(ofSize: 11)
                hint.textColor = .secondaryLabelColor
                hint.preferredMaxLayoutWidth = width
                wrap.addArrangedSubview(hint)
            } else {
                let countLbl = NSTextField(labelWithString: L10n.f("collage.bg.localCount", "本地底图库（%d 张）", imgs.count))
                countLbl.font = .systemFont(ofSize: 11)
                countLbl.textColor = .secondaryLabelColor
                wrap.addArrangedSubview(countLbl)

                let cols = 3
                let thumbW = floor((width - 10) / 3.0)
                let pageSize = Self.backgroundsPerPage
                let lastPage = (imgs.count - 1) / pageSize
                backgroundPage = max(0, min(backgroundPage, lastPage))
                if lastPage > 0 {
                    let page = backgroundPage
                    let previous = makeMiniActionButton(L10n.t("collage.bg.previousPage", "上一页"), active: false) { [weak self] in
                        self?.backgroundPage = page - 1
                        self?.rebuildLeftSidebar()
                    }
                    let next = makeMiniActionButton(L10n.t("collage.bg.nextPage", "下一页"), active: false) { [weak self] in
                        self?.backgroundPage = page + 1
                        self?.rebuildLeftSidebar()
                    }
                    previous.isEnabled = page > 0
                    next.isEnabled = page < lastPage
                    let number = NSTextField(labelWithString: "\(page + 1) / \(lastPage + 1)")
                    number.font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium)
                    number.alignment = .center
                    let pager = NSStackView(views: [previous, number, next])
                    pager.orientation = .horizontal
                    pager.distribution = .fillEqually
                    pager.spacing = 5
                    pager.widthAnchor.constraint(equalToConstant: width).isActive = true
                    wrap.addArrangedSubview(pager)
                }
                let shown = Array(imgs.dropFirst(backgroundPage * pageSize).prefix(pageSize))
                for r in stride(from: 0, to: shown.count, by: cols) {
                    let row = NSStackView(); row.orientation = .horizontal; row.spacing = 5
                    for c in 0..<cols where r + c < shown.count {
                        let u = shown[r + c]
                        let active = (state.background == .image(u))
                        row.addArrangedSubview(makeLocalBgCard(url: u, active: active, size: thumbW))
                    }
                    wrap.addArrangedSubview(row)
                }
            }
        }
        return wrap
    }

    // MARK: - 右侧属性检查器（全面支持单选 / 多选 / 局部套用模板 / 组合 / 对齐分布！）

    private func buildTemplateSpacing(width: CGFloat) {
        let link = state.templateLink
        let linkIcon = NSImageView()
        linkIcon.image = NSImage(systemSymbolName: "link", accessibilityDescription: nil)
        linkIcon.contentTintColor = link != nil ? .controlAccentColor : .secondaryLabelColor
        linkIcon.translatesAutoresizingMaskIntoConstraints = false
        linkIcon.widthAnchor.constraint(equalToConstant: 12).isActive = true
        linkIcon.heightAnchor.constraint(equalToConstant: 12).isActive = true

        let linkLabel = NSTextField(labelWithString: L10n.t("collage.precise.linkShort", "联动"))
        linkLabel.font = .systemFont(ofSize: 11, weight: .medium)
        linkLabel.textColor = link != nil ? .labelColor : .secondaryLabelColor
        linkLabel.setContentHuggingPriority(.required, for: .horizontal)
        linkLabel.setContentCompressionResistancePriority(.required, for: .horizontal)

        let controls = NSStackView()
        controls.spacing = 4
        controls.distribution = .fillEqually
        for mode in CollageSpacingLink.allCases {
            let b = makeMiniActionButton(mode.label, active: link == mode) { [weak self] in
                guard let self else { return }
                var next = self.state
                next.templateLink = link == mode ? nil : mode
                next.templateLink?.apply(mode == .gaps ? next.templateSpacingH : next.templateMarginV, to: &next)
                self.commitState(next, actionName: L10n.t("collage.precise.sync", "联动调整边距"))
            }
            b.identifier = NSUserInterfaceItemIdentifier("collage.link." + mode.rawValue)
            b.setAccessibilityValue(link == mode)
            b.toolTip = L10n.t("collage.precise.sync", "联动调整边距") + " · " + mode.label
            controls.addArrangedSubview(b)
        }
        let row = NSStackView(views: [linkIcon, linkLabel, controls])
        row.orientation = .horizontal
        row.alignment = .centerY
        row.spacing = 6
        row.widthAnchor.constraint(equalToConstant: width).isActive = true
        rightStack.addArrangedSubview(row)
        func slider(_ title: String, _ key: WritableKeyPath<CollageDocumentState, CGFloat>, _ limit: CGFloat) {
            rightStack.addArrangedSubview(makeSliderRow(title: title, value: state[keyPath: key], range: 0...limit, unit: "px", width: width) { [weak self] v, done in
                self?.updateTemplateParam(key, value: v.rounded(), commit: done)
            })
        }
        if link == .all {
            slider(L10n.t("collage.precise.sync", "联动调整边距"), \.templateMarginV, 160)
        } else {
            if link == .margins {
                slider(CollageSpacingLink.margins.label, \.templateMarginV, 240)
            } else {
                slider(L10n.t("collage.param.marginV", "上下边距"), \.templateMarginV, 240)
                slider(L10n.t("collage.param.marginH", "左右边距"), \.templateMarginH, 240)
            }
            if link == .gaps {
                slider(CollageSpacingLink.gaps.label, \.templateSpacingH, 160)
            } else {
                slider(L10n.t("collage.param.spacingH", "横向间距"), \.templateSpacingH, 160)
                slider(L10n.t("collage.param.spacingV", "纵向间距"), \.templateSpacingV, 160)
            }
        }
    }

    /// 自定义画布像素宽高输入行 + 常用印刷/社媒快捷预设（模板网格与自由拼通用）。
    private func addCustomCanvasInputs(width innerW: CGFloat, canvasPx: CGSize) {
        let lo = CGFloat(CollageCanvasPreset.minCustomSide)
        let hi = CGFloat(CollageCanvasPreset.maxCustomSide)
        let curW = Int(canvasPx.width.rounded())
        let curH = Int(canvasPx.height.rounded())
        let wLbl = NSTextField(labelWithString: L10n.t("collage.canvas.widthShort", "宽"))
        wLbl.font = .systemFont(ofSize: 11)
        wLbl.textColor = .secondaryLabelColor
        let wField = CollageNumericField(
            title: L10n.t("collage.canvas.width", "画布宽度"),
            value: CGFloat(curW), range: lo...hi, unit: "", step: 10, decimals: 0, width: 64
        ) { [weak self] val, done in
            guard let self else { return }
            let h = Int(CollageRenderer.canvasPixelSize(for: self.state).height.rounded())
            self.setCustomCanvasSize(width: Int(val.rounded()), height: h, done: done)
        }
        let xLbl = NSTextField(labelWithString: "×")
        xLbl.font = .systemFont(ofSize: 11, weight: .medium)
        xLbl.textColor = .tertiaryLabelColor
        let hLbl = NSTextField(labelWithString: L10n.t("collage.canvas.heightShort", "高"))
        hLbl.font = .systemFont(ofSize: 11)
        hLbl.textColor = .secondaryLabelColor
        let hField = CollageNumericField(
            title: L10n.t("collage.canvas.height", "画布高度"),
            value: CGFloat(curH), range: lo...hi, unit: "", step: 10, decimals: 0, width: 64
        ) { [weak self] val, done in
            guard let self else { return }
            let w = Int(CollageRenderer.canvasPixelSize(for: self.state).width.rounded())
            self.setCustomCanvasSize(width: w, height: Int(val.rounded()), done: done)
        }
        let pxLbl = NSTextField(labelWithString: "px")
        pxLbl.font = .systemFont(ofSize: 10.5)
        pxLbl.textColor = .tertiaryLabelColor
        let dimRow = NSStackView(views: [wLbl, wField, xLbl, hLbl, hField, pxLbl])
        dimRow.orientation = .horizontal
        dimRow.alignment = .centerY
        dimRow.spacing = 4
        dimRow.translatesAutoresizingMaskIntoConstraints = false
        dimRow.widthAnchor.constraint(equalToConstant: innerW).isActive = true
        rightStack.addArrangedSubview(dimRow)

        let quickSizes: [(String, Int, Int, String)] = [
            ("A4", 2480, 3508, "A4 · 300 dpi (2480 × 3508 px)"),
            ("A3", 3508, 4961, "A3 · 300 dpi (3508 × 4961 px)"),
            (L10n.t("collage.canvas.spread2x1", "跨页 2:1"), 4320, 2160, L10n.t("collage.canvas.spread2x1Tip", "相册跨页 2:1 (4320 × 2160 px)")),
            (L10n.t("collage.canvas.banner", "横幅"), 1800, 766, L10n.t("collage.canvas.bannerTip", "公众号首图 / 横幅 2× (1800 × 766 px)")),
        ]
        let quickBtns: [NSView] = quickSizes.map { label, qw, qh, tip in
            let active = curW == qw && curH == qh
            let b = makeMiniActionButton(label, active: active) { [weak self] in
                self?.setCustomCanvasSize(width: qw, height: qh, done: true)
            }
            b.toolTip = tip
            return b
        }
        rightStack.addArrangedSubview(makeButtonRow(quickBtns, spacing: 4, width: innerW))
    }

    func rebuildRightInspector() {
        inlineText = nil
        unbindTextOverlayForRebuild()
        positionFields.removeAll()
        clearStack(rightStack)
        let innerW: CGFloat = 242

        switch state.mode {
        case .template:
            if state.canvasPreset == .custom {
                let tplPx = CollageRenderer.canvasPixelSize(for: state)
                inspectorSection("canvas.page", L10n.t("collage.insp.canvas", "画布"), width: innerW) {
                    addCustomCanvasInputs(width: innerW, canvasPx: tplPx)
                }
            }
            rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.layoutParams", "模板排版参数（1× 真实像素）")))
            buildTemplateSpacing(width: innerW)
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.radius", "圆角"), value: state.templateCornerRadius, range: 0...120, unit: "px", width: innerW) { [weak self] v, done in
                self?.updateTemplateParam(\.templateCornerRadius, value: v, commit: done)
            })

            rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.stroke", "细描边（常用黑/白边）")))
            rightStack.addArrangedSubview(buildStrokeControls(
                preset: state.templateStroke,
                colorHex: state.templateStrokeColorHex,
                width: innerW,
                onPreset: { [weak self] p in
                    guard let self else { return }
                    var next = self.state; next.templateStroke = p
                    self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                },
                onColor: { [weak self] hex in
                    guard let self else { return }
                    var next = self.state
                    next.templateStrokeColorHex = hex
                    if next.templateStroke == .none { next.templateStroke = .thin }
                    self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                }
            ))

            if let sel = selectedIndex, sel < state.templateItems.count, let item = state.templateItems[sel] {
                rightStack.addArrangedSubview(makeSpacerDivider(width: innerW))
                rightStack.addArrangedSubview(sectionHeader(L10n.f("collage.sec.selectedCell", "第 %d 格照片", sel + 1)))
                addPhotoEffects(items: [item], width: innerW)
                rightStack.addArrangedSubview(buildSelectedPhotoCropControls(item: item, index: sel, isFreeform: false, width: innerW))
                addRotateFlipControls(width: innerW, showAngle: false)
            }
            addPageFilmSection(width: innerW)

        case .freeform:
            buildFreeformRightInspector(width: innerW)

        case .strip:
            rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.stripParams", "长图拼接参数（1× 真实像素）")))
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.marginV", "上下边距"), value: state.stripMarginV, range: 0...240, unit: "px", width: innerW) { [weak self] v, done in
                self?.updateStripParam(\.stripMarginV, value: v, commit: done)
            })
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.marginH", "左右边距"), value: state.stripMarginH, range: 0...240, unit: "px", width: innerW) { [weak self] v, done in
                self?.updateStripParam(\.stripMarginH, value: v, commit: done)
            })
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.gap", "图片缝隙"), value: state.stripSpacing, range: 0...160, unit: "px", width: innerW) { [weak self] v, done in
                self?.updateStripParam(\.stripSpacing, value: v, commit: done)
            })
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.radius", "圆角"), value: state.stripCornerRadius, range: 0...120, unit: "px", width: innerW) { [weak self] v, done in
                self?.updateStripParam(\.stripCornerRadius, value: v, commit: done)
            })

            rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.stroke", "细描边（常用黑/白边）")))
            rightStack.addArrangedSubview(buildStrokeControls(
                preset: state.stripStroke,
                colorHex: state.stripStrokeColorHex,
                width: innerW,
                onPreset: { [weak self] p in
                    guard let self else { return }
                    var next = self.state; next.stripStroke = p
                    self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                },
                onColor: { [weak self] hex in
                    guard let self else { return }
                    var next = self.state
                    next.stripStrokeColorHex = hex
                    if next.stripStroke == .none { next.stripStroke = .thin }
                    self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                }
            ))

            if let sel = selectedIndex, state.stripItems.indices.contains(sel) {
                rightStack.addArrangedSubview(makeSpacerDivider(width: innerW))
                let item = state.stripItems[sel]
                rightStack.addArrangedSubview(sectionHeader(L10n.f("collage.sec.stripItem", "第 %d 张照片", sel + 1)))
                rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.strip.itemSize", "单张大小"),
                    value: item.stripSize * 100, range: 10...100, unit: "%", width: innerW) { [weak self] v, done in
                    self?.mutateSelectedItem(at: sel, commit: done) { $0.stripScale = v == 100 ? nil : v / 100 }
                })
                rightStack.addArrangedSubview(buildSelectedPhotoCropControls(item: item, index: sel, isFreeform: true, width: innerW))
                addRotateFlipControls(width: innerW, showAngle: false)
                addPhotoEffects(items: [item], width: innerW)
                let row = NSStackView()
                row.orientation = .horizontal
                row.distribution = .fillEqually
                row.spacing = 5
                row.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                row.addArrangedSubview(makeMiniActionButton(L10n.t("collage.btn.replace", "更换…"), active: false) { [weak self] in
                    self?.promptReplacePhoto(at: sel)
                })
                row.addArrangedSubview(makeMiniActionButton("↑", active: false) { [weak self] in
                    self?.moveStripItem(at: sel, delta: -1)
                })
                row.addArrangedSubview(makeMiniActionButton("↓", active: false) { [weak self] in
                    self?.moveStripItem(at: sel, delta: 1)
                })
                row.addArrangedSubview(makeMiniActionButton(L10n.t("collage.btn.del", "删除"), active: false) { [weak self] in
                    self?.canvasView.deleteSelectedItems()
                })
                rightStack.addArrangedSubview(row)
            }
            addPageFilmSection(width: innerW)
        }
        pages.decorateInspector(rightStack)
    }

    private func addLocalLayoutCard(selected: [CollageItem], liveGrp: CollageGroup?, innerW: CGFloat) {
        // 局部布局与横纵间距独立于整页画布。
        let localCard = makeCard(width: innerW)
        let lStack = NSStackView()
        lStack.orientation = .vertical
        lStack.alignment = .leading
        lStack.spacing = 7
        lStack.translatesAutoresizingMaskIntoConstraints = false
        localCard.addSubview(lStack)
        NSLayoutConstraint.activate([
            lStack.topAnchor.constraint(equalTo: localCard.topAnchor, constant: 8),
            lStack.leadingAnchor.constraint(equalTo: localCard.leadingAnchor, constant: 8),
            lStack.trailingAnchor.constraint(equalTo: localCard.trailingAnchor, constant: -8),
            lStack.bottomAnchor.constraint(equalTo: localCard.bottomAnchor, constant: -8),
        ])
        let cardInnerW = innerW - 16

        addLocalGridOptions(to: lStack, count: selected.count, current: liveGrp?.layoutMeta?.kind, width: cardInnerW)

        // 横向 / 纵向真实像素间距：只在选中一个完整网格组合时生效，并实时重排；否则灰显并说明原因。
        let hasLiveGrid = (liveGrp?.layoutMeta != nil)
        let curSpH = liveGrp?.layoutMeta?.spacingH ?? localSpacingH
        let curSpV = liveGrp?.layoutMeta?.spacingV ?? localSpacingV
        let spH = makeSliderRow(title: L10n.t("collage.param.spacingH", "横向间距"), value: curSpH, range: 0...160, unit: "px", width: cardInnerW) { [weak self] v, done in
            guard let self else { return }
            let sv = self.fullMemberSelectedGroup()?.layoutMeta?.spacingV ?? self.localSpacingV
            self.updateSelectedGroupSpacing(spacingH: v, spacingV: sv, commit: done)
        }
        let spV = makeSliderRow(title: L10n.t("collage.param.spacingV", "纵向间距"), value: curSpV, range: 0...160, unit: "px", width: cardInnerW) { [weak self] v, done in
            guard let self else { return }
            let sh = self.fullMemberSelectedGroup()?.layoutMeta?.spacingH ?? self.localSpacingH
            self.updateSelectedGroupSpacing(spacingH: sh, spacingV: v, commit: done)
        }
        if !hasLiveGrid {
            let reason = L10n.t("collage.local.spacingNeedsGrid", "先点上方的网格，间距才会生效")
            let spHint = NSTextField(wrappingLabelWithString: reason)
            spHint.font = .systemFont(ofSize: 10.5)
            spHint.textColor = .secondaryLabelColor
            spHint.preferredMaxLayoutWidth = cardInnerW
            lStack.addArrangedSubview(spHint)
            for row in [spH, spV] { setRowEnabled(row, false); row.toolTip = reason }
        }
        lStack.addArrangedSubview(spH)
        lStack.addArrangedSubview(spV)

        rightStack.addArrangedSubview(localCard)
    }

    // MARK: - 右栏：按选区切换的分区、数值与按钮工厂

    /// 可折叠分区：build 里往 rightStack 追加的控件会被收进这个分区；展开状态记在偏好里。
    func inspectorSection(_ key: String, _ title: String, open defaultOpen: Bool = true,
                                  width: CGFloat, _ build: () -> Void) {
        let defaultsKey = "collage.inspector.open." + key
        let isOpen = UserDefaults.standard.object(forKey: defaultsKey) as? Bool ?? defaultOpen
        let start = rightStack.arrangedSubviews.count
        build()
        let added = Array(rightStack.arrangedSubviews[start...])
        let body = NSStackView()
        body.orientation = .vertical
        body.alignment = .leading
        body.spacing = 8
        for v in added {
            rightStack.removeArrangedSubview(v)
            v.removeFromSuperview()
            body.addArrangedSubview(v)
        }
        body.isHidden = !isOpen

        let header = NSButton(title: "", target: nil, action: nil)
        header.isBordered = false
        header.alignment = .left
        header.imagePosition = .imageLeading
        header.imageHugsTitle = true
        header.lineBreakMode = .byTruncatingTail
        header.translatesAutoresizingMaskIntoConstraints = false
        header.widthAnchor.constraint(equalToConstant: width).isActive = true
        header.identifier = NSUserInterfaceItemIdentifier("collage.section." + key)
        func style(_ open: Bool) {
            header.attributedTitle = NSAttributedString(string: " " + title, attributes: [
                .font: NSFont.systemFont(ofSize: 11.5, weight: .semibold),
                .foregroundColor: NSColor.secondaryLabelColor,
            ])
            header.image = NSImage(systemSymbolName: open ? "chevron.down" : "chevron.right", accessibilityDescription: nil)
            header.contentTintColor = .secondaryLabelColor
            header.setAccessibilityLabel(title)
            header.setAccessibilityValue(open ? "expanded" : "collapsed")
            header.toolTip = title
        }
        style(isOpen)
        header.onClick { [weak body] _ in
            guard let body else { return }
            let nowOpen = body.isHidden
            body.isHidden = !nowOpen
            UserDefaults.standard.set(nowOpen, forKey: defaultsKey)
            style(nowOpen)
        }
        rightStack.addArrangedSubview(header)
        rightStack.addArrangedSubview(body)
    }

    func makeButtonRow(_ views: [NSView], spacing: CGFloat = 5, width: CGFloat) -> NSStackView {
        let row = NSStackView(views: views)
        row.orientation = .horizontal
        row.distribution = .fillEqually
        row.spacing = spacing
        row.widthAnchor.constraint(equalToConstant: width).isActive = true
        return row
    }

    private func makeDangerButton(_ title: String, width: CGFloat, onTap: @escaping () -> Void) -> NSButton {
        let b = makeMiniActionButton(title, active: false, onTap: onTap)
        b.contentTintColor = .systemRed
        b.widthAnchor.constraint(equalToConstant: width).isActive = true
        return b
    }

    private func makeIconButton(symbol: String, fallback: String, tip: String, enabled: Bool = true,
                                onTap: @escaping () -> Void) -> NSButton {
        let b = NSButton(title: "", target: nil, action: nil)
        b.bezelStyle = .rounded
        b.controlSize = .small
        if let img = NSImage(systemSymbolName: symbol, accessibilityDescription: tip) {
            b.image = img
            b.imagePosition = .imageOnly
        } else {
            b.title = fallback
            b.font = .systemFont(ofSize: 11)
        }
        b.toolTip = tip
        b.setAccessibilityLabel(tip)
        b.isEnabled = enabled
        b.onClick { _ in onTap() }
        return b
    }

    private func setRowEnabled(_ view: NSView, _ enabled: Bool) {
        if let c = view as? NSControl { c.isEnabled = enabled }
        view.subviews.forEach { setRowEnabled($0, enabled) }
        if view is NSSlider || view is CollageNumericField || view is CollageScrubLabel { view.alphaValue = enabled ? 1 : 0.45 }
    }

    private func pixelValue(of field: CollagePositionField, in b: CGRect) -> CGFloat {
        switch field {
        case .x: return b.minX
        case .y: return b.minY
        case .w: return b.width
        case .h: return b.height
        }
    }

    /// 一张照片或一个组合的 X / Y / 宽 / 高（输出像素），含比例锁。
    private func addPositionFields(width: CGFloat) {
        guard let b = CollageInspectorGeometry.selectionBounds(in: state, ids: selectedIDs) else { return }
        let px = CollageRenderer.canvasPixelSize(for: state)
        let single = selectedFreeformItems().count == 1 ? selectedFreeformItems().first : nil
        if lockSelection != selectedIDs {
            lockSelection = selectedIDs
            sizeRatioLocked = (single?.aspectLock ?? .free) != .free
        }
        let titles: [CollagePositionField: String] = [
            .x: L10n.t("collage.insp.x", "X"), .y: L10n.t("collage.insp.y", "Y"),
            .w: L10n.t("collage.insp.w", "宽"), .h: L10n.t("collage.insp.h", "高"),
        ]
        func ranges(_ f: CollagePositionField) -> ClosedRange<CGFloat> {
            switch f {
            case .x: return min(0, b.minX)...max(px.width - b.width, b.minX, 0)
            case .y: return min(0, b.minY)...max(px.height - b.height, b.minY, 0)
            case .w: return CollageInspectorGeometry.minSide...max(px.width, b.width)
            case .h: return CollageInspectorGeometry.minSide...max(px.height, b.height)
            }
        }
        func cell(_ f: CollagePositionField, _ cellW: CGFloat) -> NSView {
            let title = titles[f] ?? ""
            let field = CollageNumericField(title: title, value: pixelValue(of: f, in: b), range: ranges(f), unit: "px",
                                            width: cellW - 34) { [weak self] v, done in
                self?.setSelectionBounds(f, value: v, commit: done)
            }
            positionFields[f] = field
            let label = CollageScrubLabel(title: title, field: field)
            label.font = .systemFont(ofSize: 11)
            label.textColor = .secondaryLabelColor
            label.lineBreakMode = .byTruncatingTail
            label.toolTip = title
            label.translatesAutoresizingMaskIntoConstraints = false
            label.widthAnchor.constraint(equalToConstant: 30).isActive = true
            let s = NSStackView(views: [label, field])
            s.orientation = .horizontal
            s.spacing = 4
            s.alignment = .centerY
            return s
        }
        let lockW: CGFloat = 26
        let cellW = floor((width - lockW - 12) / 2)
        func spacer() -> NSView {
            let v = NSView()
            v.translatesAutoresizingMaskIntoConstraints = false
            v.widthAnchor.constraint(equalToConstant: lockW).isActive = true
            v.heightAnchor.constraint(equalToConstant: 1).isActive = true
            return v
        }
        let lockTip = sizeRatioLocked ? L10n.t("collage.insp.unlockRatio", "已锁定宽高比，点击解除")
                                      : L10n.t("collage.insp.lockRatio", "锁定宽高比")
        let lock = makeIconButton(symbol: sizeRatioLocked ? "lock.fill" : "lock.open", fallback: "=", tip: lockTip) { [weak self] in
            guard let self else { return }
            self.sizeRatioLocked.toggle()
            if !self.sizeRatioLocked, let it = self.selectedFreeformItems().first, self.selectedFreeformItems().count == 1,
               it.aspectLock != .free, let idx = self.selectedIndex {
                self.applyFrameAspect(.free, at: idx)
            } else {
                self.rebuildRightInspector()
            }
        }
        lock.identifier = NSUserInterfaceItemIdentifier("collage.insp.lockRatio")
        lock.setAccessibilityValue(sizeRatioLocked)
        lock.widthAnchor.constraint(equalToConstant: lockW).isActive = true
        let row1 = NSStackView(views: [cell(.x, cellW), spacer(), cell(.y, cellW)])
        let row2 = NSStackView(views: [cell(.w, cellW), lock, cell(.h, cellW)])
        for r in [row1, row2] {
            r.orientation = .horizontal
            r.spacing = 6
            r.alignment = .centerY
            r.widthAnchor.constraint(equalToConstant: width).isActive = true
            rightStack.addArrangedSubview(r)
        }
    }

    private func refreshPositionFields() {
        guard !positionFields.isEmpty,
              let b = CollageInspectorGeometry.selectionBounds(in: state, ids: selectedIDs) else { return }
        for (f, field) in positionFields where field.currentEditor() == nil {
            field.displayValue(pixelValue(of: f, in: b))
        }
    }

    /// 改选区的 X / Y / 宽 / 高。拖动或方向键期间只预览，commit 时合并成一次撤销。
    func setSelectionBounds(_ field: CollagePositionField, value: CGFloat, commit: Bool) {
        guard state.mode == .freeform, !selectedIDs.isEmpty else { return }
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        let base = sliderDragStartState ?? state
        let next = CollageInspectorGeometry.apply(field, value: value, to: base, ids: selectedIDs, lockRatio: sizeRatioLocked)
        if commit {
            sliderDragStartState = nil
            commitTransition(from: base, to: next, actionName: L10n.t("collage.insp.undoGeometry", "调整位置与大小"))
        } else {
            state = next
            canvasView.state = next
            refreshPositionFields()
        }
    }

    private func buildFreeformRightInspector(width innerW: CGFloat) {
        // 若正处于组合内部编辑态，顶部显示醒目青色横幅 + 一键退出按钮
        if let egid = editingGroupID, let grp = state.freeformGroups.first(where: { $0.id == egid }) {
            let banner = makeCard(width: innerW)
            banner.layer?.backgroundColor = NSColor(srgbRed: 0.08, green: 0.36, blue: 0.36, alpha: 0.92).cgColor
            banner.layer?.borderColor = NSColor(srgbRed: 0.22, green: 0.84, blue: 0.80, alpha: 0.85).cgColor
            let lbl = NSTextField(labelWithString: L10n.f("collage.group.editingBanner", "组合内编辑：%@", grp.name))
            lbl.font = .systemFont(ofSize: 11.5, weight: .semibold)
            lbl.textColor = .white
            lbl.lineBreakMode = .byTruncatingTail
            let exitBtn = makeMiniActionButton(L10n.t("collage.insp.exitGroup", "退出组合编辑 (Esc)"), active: false) { [weak self] in
                self?.exitGroupEdit()
            }
            let bStack = NSStackView(views: [lbl, exitBtn])
            bStack.orientation = .vertical
            bStack.alignment = .leading
            bStack.spacing = 6
            bStack.translatesAutoresizingMaskIntoConstraints = false
            banner.addSubview(bStack)
            NSLayoutConstraint.activate([
                bStack.topAnchor.constraint(equalTo: banner.topAnchor, constant: 7),
                bStack.leadingAnchor.constraint(equalTo: banner.leadingAnchor, constant: 8),
                bStack.trailingAnchor.constraint(equalTo: banner.trailingAnchor, constant: -8),
                bStack.bottomAnchor.constraint(equalTo: banner.bottomAnchor, constant: -7),
                exitBtn.widthAnchor.constraint(equalTo: bStack.widthAnchor),
            ])
            rightStack.addArrangedSubview(banner)
        }

        let selected = selectedFreeformItems()

        if !selected.isEmpty {
            let drag = CollagePNGDragButton(title: L10n.t("collage.flow.drag", "拖出透明 PNG"),
                                           target: self, action: #selector(canvasDidRequestExportSelection))
            drag.bezelStyle = .rounded
            drag.controlSize = .small
            drag.image = NSImage(systemSymbolName: "arrow.up.right.square", accessibilityDescription: nil)
            drag.imagePosition = .imageLeading
            drag.toolTip = L10n.t("collage.flow.dragTip", "拖到访达或其他软件，点击可另存为 PNG")
            drag.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            drag.makeDrag = { [weak self] in
                guard let self else { return nil }
                let items = self.selectedFreeformItems()
                guard !items.isEmpty else { return nil }
                let missing = CollageRenderer.missingSourceURLs(for: items)
                guard missing.isEmpty else { self.showMissingSourceToast(missing); return nil }
                let snapshot = self.state
                return CollagePNGDrag(state: snapshot, selection: items) { [weak self] in
                    self?.showRenderError(snapshot, scope: .selection(items))
                }
            }
            rightStack.addArrangedSubview(drag)
        }

        // ---- 多选或选中完整组合 ----
        if selected.count >= 2 || fullMemberSelectedGroup() != nil {
            let activeGrp = activeSelectedGroup()
            let liveGrp = fullMemberSelectedGroup()
            let titleText = liveGrp != nil
                ? L10n.f("collage.sec.selectedGroup", "选中组合 · %d 张", selected.count)
                : L10n.f("collage.sec.multiSelected", "已选中 %d 张照片", selected.count)
            rightStack.addArrangedSubview(sectionHeader(titleText))

            // 主操作：组合 / 进入组合编辑 / 取消组合 / 存为可复用组合
            var grpButtons: [NSView] = []
            if let g = activeGrp {
                grpButtons.append(makeMiniActionButton(L10n.t("collage.insp.enterGroup", "进入组合编辑"), active: true) { [weak self] in
                    self?.enterGroupEdit(g.id)
                })
                grpButtons.append(makeMiniActionButton(L10n.t("collage.insp.ungroup", "取消组合"), active: false) { [weak self] in
                    self?.ungroupSelectedItems()
                })
            } else {
                grpButtons.append(makeMiniActionButton(L10n.t("collage.insp.group", "组合 (⌘G)"), active: true) { [weak self] in
                    self?.groupSelectedItems()
                })
                if selected.contains(where: { $0.groupID != nil }) {
                    grpButtons.append(makeMiniActionButton(L10n.t("collage.insp.ungroup", "取消组合"), active: false) { [weak self] in
                        self?.ungroupSelectedItems()
                    })
                }
            }
            rightStack.addArrangedSubview(makeButtonRow(grpButtons, width: innerW))
            if selected.count == 2 && selected.allSatisfy({ !$0.isLocked }) {
                let swapBtn = makeMiniActionButton(L10n.t("collage.btn.swapTwo", "⇄ 互换两图位置"), active: false) { [weak self] in
                    self?.swapSelectedTwoFreeformItems()
                }
                swapBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                rightStack.addArrangedSubview(swapBtn)
            }
            let saveSelBtn = makeMiniActionButton(L10n.t("collage.insp.saveGroup", "存为可复用组合"), active: false) { [weak self] in
                self?.saveSelectionToOutputBox()
            }
            saveSelBtn.toolTip = L10n.t("collage.btn.saveSelBox", "存入成品盒（可复用组合）")
            saveSelBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
            rightStack.addArrangedSubview(saveSelBtn)

            inspectorSection("multi.position", L10n.t("collage.insp.position", "位置与大小"), width: innerW) {
                addPositionFields(width: innerW)
            }

            inspectorSection("multi.align", L10n.t("collage.sec.alignDist", "对齐与等距分布"), width: innerW) {
                let alignRow = makeButtonRow([
                    makeIconButton(symbol: "align.horizontal.left", fallback: "L", tip: L10n.t("collage.align.left", "左对齐")) { [weak self] in self?.applyAlignAction(.left) },
                    makeIconButton(symbol: "align.horizontal.center", fallback: "C", tip: L10n.t("collage.align.midH", "水平居中")) { [weak self] in self?.applyAlignAction(.centerH) },
                    makeIconButton(symbol: "align.horizontal.right", fallback: "R", tip: L10n.t("collage.align.right", "右对齐")) { [weak self] in self?.applyAlignAction(.right) },
                    makeIconButton(symbol: "align.vertical.top", fallback: "T", tip: L10n.t("collage.align.top", "顶对齐")) { [weak self] in self?.applyAlignAction(.top) },
                    makeIconButton(symbol: "align.vertical.center", fallback: "M", tip: L10n.t("collage.align.midV", "垂直居中")) { [weak self] in self?.applyAlignAction(.centerV) },
                    makeIconButton(symbol: "align.vertical.bottom", fallback: "B", tip: L10n.t("collage.align.bottom", "底对齐")) { [weak self] in self?.applyAlignAction(.bottom) },
                ], spacing: 3, width: innerW)
                rightStack.addArrangedSubview(alignRow)
                let unitCount = CollageTemplates.selectionUnits(in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID).count
                let distTip = unitCount >= 3 ? "" : "  (" + L10n.t("collage.toast.needThreeDist", "等距分布需要选中至少 3 张照片或组合") + ")"
                let distRow = makeButtonRow([
                    makeIconButton(symbol: "distribute.horizontal.center", fallback: "H", tip: L10n.t("collage.dist.h", "水平等距") + distTip, enabled: unitCount >= 3) { [weak self] in self?.applyDistributeAction(.horizontal) },
                    makeIconButton(symbol: "distribute.vertical.center", fallback: "V", tip: L10n.t("collage.dist.v", "垂直等距") + distTip, enabled: unitCount >= 3) { [weak self] in self?.applyDistributeAction(.vertical) },
                    makeIconButton(symbol: "arrow.left.and.right", fallback: "W", tip: L10n.t("collage.size.sameW", "同宽")) { [weak self] in self?.applyUniformSizeAction(.width) },
                    makeIconButton(symbol: "arrow.up.and.down", fallback: "H", tip: L10n.t("collage.size.sameH", "同高")) { [weak self] in self?.applyUniformSizeAction(.height) },
                    makeIconButton(symbol: "square.on.square", fallback: "WH", tip: L10n.t("collage.size.sameBoth", "同尺寸")) { [weak self] in self?.applyUniformSizeAction(.both) },
                ], spacing: 3, width: innerW)
                rightStack.addArrangedSubview(distRow)
            }

            if selected.allSatisfy({ $0.isPhotoItem }) {
                inspectorSection("multi.local", L10n.t("collage.sec.localTemplate", "局部套用模板（不改其他照片）"), width: innerW) {
                    addLocalLayoutCard(selected: selected, liveGrp: liveGrp, innerW: innerW)
                }
                let current = selected.first?.aspectLock
                let uniform = selected.allSatisfy { $0.aspectLock == current }
                let cellTitle = L10n.t("collage.layoutFix.aspect", "每格比例") + (uniform ? " · " + (current?.label ?? "") : "")
                inspectorSection("multi.cells", cellTitle, width: innerW) {
                    addCellControls(selected: selected, width: innerW)
                }
            }
            inspectorSection("multi.scale", L10n.t("collage.layoutFix.scale", "整体大小"), open: false, width: innerW) {
                addScaleControls(width: innerW)
            }
            inspectorSection("multi.rotate", L10n.t("collage.sec.rotateFlip", "旋转与翻转"), open: false, width: innerW) {
                addRotateFlipControls(width: innerW, showAngle: false)
            }

            let firstItem = selected[0]
            inspectorSection("multi.style", L10n.t("collage.sec.batchStyle", "统一描边与样式"), open: false, width: innerW) {
                addPhotoEffects(items: selected, width: innerW)
                rightStack.addArrangedSubview(buildStrokeControls(
                    preset: firstItem.strokePreset,
                    colorHex: firstItem.strokeColorHex,
                    width: innerW,
                    onPreset: { [weak self] p in
                        self?.applyBatchStyleToSelection(actionName: L10n.t("collage.undo.stroke", "调整描边")) {
                            $0.strokePreset = p
                            if $0.isPhotoItem { $0.shapeLayer?.strokeWidth = 0 }
                        }
                    },
                    onColor: { [weak self] hex in
                        self?.applyBatchStyleToSelection(actionName: L10n.t("collage.undo.stroke", "调整描边")) {
                            $0.strokeColorHex = hex
                            if $0.strokePreset == .none { $0.strokePreset = .thin }
                            if $0.isPhotoItem { $0.shapeLayer?.strokeWidth = 0 }
                        }
                    }
                ))
                rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.radius", "统一圆角"), value: firstItem.cornerRadius, range: 0...120, unit: "px", width: innerW) { [weak self] v, done in
                    self?.applyBatchStyleToSelection(actionName: L10n.t("collage.param.radius", "圆角"), commit: done) { $0.cornerRadius = v }
                })
                let shadowCheck = NSButton(checkboxWithTitle: L10n.t("collage.param.shadow", "柔和展陈投影"), target: nil, action: nil)
                shadowCheck.state = selected.allSatisfy(\.shadowEnabled) ? .on : .off
                shadowCheck.font = .systemFont(ofSize: 12)
                shadowCheck.onClick { [weak self] btn in
                    let on = (btn.state == .on)
                    self?.applyBatchStyleToSelection(actionName: L10n.t("collage.param.shadow", "柔和展陈投影")) { $0.shadowEnabled = on }
                }
                rightStack.addArrangedSubview(shadowCheck)
            }

            rightStack.addArrangedSubview(makeSpacerDivider(width: innerW))
            rightStack.addArrangedSubview(makeDangerButton(L10n.f("collage.btn.delN", "删除选中 (%d 张)", selected.count), width: innerW) { [weak self] in
                self?.canvasView.deleteSelectedItems()
            })
            return
        }

        // ---- 单选照片 / 文字 / 形状（含组合内部单选成员）----
        if let sel = selectedIndex, sel < state.freeformItems.count {
            let item = state.freeformItems[sel]
            if item.textLayer != nil {
                buildTextTools(item: item, index: sel, width: innerW)
                return
            }
            if item.isShapeOnly {
                buildShapeInspector(item: item, index: sel, width: innerW)
                return
            }
            rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.selectedFrame", "选中相框")))
            rightStack.addArrangedSubview(makeButtonRow([
                makeMiniActionButton(L10n.t("collage.btn.replace", "更换照片…"), active: false) { [weak self] in
                    self?.promptReplacePhoto(at: sel)
                },
                makeMiniActionButton(L10n.t("collage.btn.dup", "复制"), active: false) { [weak self] in
                    self?.duplicateFreeform(at: sel)
                },
            ], width: innerW))
            if let s = item.shapeLayer, s.kind != .rectangle {
                let revertBtn = makeMiniActionButton(L10n.t("collage.shape.clearPhoto", "移除照片，还原为空白形状"), active: false) { [weak self] in
                    self?.revertPhotoToShape(at: sel)
                }
                revertBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                rightStack.addArrangedSubview(revertBtn)
            }

            inspectorSection("photo.position", L10n.t("collage.insp.position", "位置与大小"), width: innerW) {
                addPositionFields(width: innerW)
                addRotateFlipControls(width: innerW, showAngle: true)
            }

            inspectorSection("photo.crop", L10n.t("collage.insp.crop", "裁剪与填充"), width: innerW) {
                rightStack.addArrangedSubview(buildSelectedPhotoCropControls(item: item, index: sel, isFreeform: true, width: innerW))
            }

            inspectorSection("photo.aspect", L10n.t("collage.sec.frameAspect", "相框比例"), width: innerW) {
                let allAspects = CollageFrameAspect.allCases
                for r in stride(from: 0, to: allAspects.count, by: 3) {
                    var buttons: [NSView] = []
                    for c in 0..<3 where r + c < allAspects.count {
                        let asp = allAspects[r + c]
                        buttons.append(makeMiniActionButton(asp.label, active: item.aspectLock == asp) { [weak self] in
                            self?.applyFrameAspect(asp, at: sel)
                        })
                    }
                    rightStack.addArrangedSubview(makeButtonRow(buttons, spacing: 4, width: innerW))
                }
            }

            inspectorSection("photo.shape", L10n.t("collage.shape.maskSection", "相框形状"), width: innerW) {
                let curKind = item.shapeLayer?.kind ?? .rectangle
                let maskKinds = CollageShapeKind.photoMaskKinds
                for r in stride(from: 0, to: maskKinds.count, by: 4) {
                    var buttons: [NSView] = []
                    for c in 0..<4 where r + c < maskKinds.count {
                        let k = maskKinds[r + c]
                        let b = makeMiniActionButton(k.label, active: curKind == k) { [weak self] in
                            self?.applyShapeMask(k, at: sel)
                        }
                        b.image = k.templateIcon(size: 11)
                        b.imagePosition = .imageLeading
                        b.font = .systemFont(ofSize: 10.5, weight: .medium)
                        buttons.append(b)
                    }
                    rightStack.addArrangedSubview(makeButtonRow(buttons, spacing: 4, width: innerW))
                }
            }

            inspectorSection("photo.look", L10n.t("collage.insp.appearance", "外观"), width: innerW) {
                addPhotoEffects(items: [item], width: innerW)
                rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.radius", "圆角"), value: item.cornerRadius, range: 0...120, unit: "px", width: innerW) { [weak self] v, done in
                    self?.updateFreeformItem(at: sel, commit: done) { $0.cornerRadius = v }
                })
                let shadowCheck = NSButton(checkboxWithTitle: L10n.t("collage.param.shadow", "柔和展陈投影"), target: nil, action: nil)
                shadowCheck.state = item.shadowEnabled ? .on : .off
                shadowCheck.font = .systemFont(ofSize: 12)
                shadowCheck.onClick { [weak self] btn in
                    guard let self, sel < self.state.freeformItems.count else { return }
                    var next = self.state; next.freeformItems[sel].shadowEnabled = (btn.state == .on)
                    self.commitState(next, actionName: L10n.t("collage.param.shadow", "柔和展陈投影"))
                }
                rightStack.addArrangedSubview(shadowCheck)
            }

            inspectorSection("photo.stroke", L10n.t("collage.sec.stroke", "细描边（常用黑/白边）"), open: false, width: innerW) {
                rightStack.addArrangedSubview(buildStrokeControls(
                    preset: item.strokePreset,
                    colorHex: item.strokeColorHex,
                    width: innerW,
                    onPreset: { [weak self] p in
                        guard let self, sel < self.state.freeformItems.count else { return }
                        var next = self.state
                        next.freeformItems[sel].strokePreset = p
                        next.freeformItems[sel].shapeLayer?.strokeWidth = 0
                        self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                    },
                    onColor: { [weak self] hex in
                        guard let self, sel < self.state.freeformItems.count else { return }
                        var next = self.state
                        next.freeformItems[sel].strokeColorHex = hex
                        if next.freeformItems[sel].strokePreset == .none { next.freeformItems[sel].strokePreset = .thin }
                        next.freeformItems[sel].shapeLayer?.strokeWidth = 0
                        self.commitState(next, actionName: L10n.t("collage.undo.stroke", "调整描边"))
                    }
                ))
            }

            inspectorSection("photo.layer", L10n.t("collage.sec.alignLayer", "对齐与层级"), open: false, width: innerW) {
                rightStack.addArrangedSubview(makeButtonRow([
                    makeMiniActionButton(L10n.t("collage.align.centerH", "水平居中"), active: false) { [weak self] in
                        self?.alignFreeform(at: sel, horizontal: true)
                    },
                    makeMiniActionButton(L10n.t("collage.align.centerV", "垂直居中"), active: false) { [weak self] in
                        self?.alignFreeform(at: sel, horizontal: false)
                    },
                ], width: innerW))
                rightStack.addArrangedSubview(makeButtonRow([
                    makeMiniActionButton(L10n.t("collage.layer.up", "上移一层"), active: false) { [weak self] in
                        self?.moveLayer(at: sel, delta: 1)
                    },
                    makeMiniActionButton(L10n.t("collage.layer.down", "下移一层"), active: false) { [weak self] in
                        self?.moveLayer(at: sel, delta: -1)
                    },
                ], width: innerW))
                if item.groupID == nil {
                    let fill = makeMiniActionButton(L10n.t("collage.layers.fill", "铺满画布并置底"), active: false) { [weak self] in
                        self?.canvasView.fillAndSendToBack()
                    }
                    fill.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                    rightStack.addArrangedSubview(fill)
                }
            }

            rightStack.addArrangedSubview(makeSpacerDivider(width: innerW))
            rightStack.addArrangedSubview(makeDangerButton(L10n.t("collage.btn.del", "删除"), width: innerW) { [weak self] in
                self?.canvasView.deleteSelectedItems()
            })
            return
        }

        // ---- 未选中任何照片：整张画布 ----
        let canvasPx = CollageRenderer.canvasPixelSize(for: state)
        inspectorSection("canvas.page", L10n.t("collage.insp.canvas", "画布"), width: innerW) {
            let size = NSTextField(labelWithString: L10n.t("collage.insp.outputSize", "输出尺寸") + "  "
                                   + String(Int(canvasPx.width.rounded())) + " × " + String(Int(canvasPx.height.rounded())) + " px")
            size.font = .monospacedDigitSystemFont(ofSize: 11.5, weight: .medium)
            size.textColor = .labelColor
            size.lineBreakMode = .byTruncatingTail
            size.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
            size.setAccessibilityLabel(size.stringValue)
            rightStack.addArrangedSubview(size)
            let standardPresets: [CollageCanvasPreset] = [.r3x4, .r4x5, .r1x1, .r2x3, .r3x2, .r16x9, .r9x16, .followBackground]
            for r in stride(from: 0, to: standardPresets.count, by: 4) {
                var buttons: [NSView] = []
                for c in 0..<4 where r + c < standardPresets.count {
                    let p = standardPresets[r + c]
                    let b = makeMiniActionButton(p.label, active: state.canvasPreset == p) { [weak self] in
                        self?.setCanvasPreset(p)
                    }
                    b.toolTip = p.subtitle
                    buttons.append(b)
                }
                rightStack.addArrangedSubview(makeButtonRow(buttons, spacing: 4, width: innerW))
            }
            let customBtn = makeMiniActionButton(CollageCanvasPreset.custom.label, active: state.canvasPreset == .custom) { [weak self] in
                self?.setCanvasPreset(.custom)
            }
            customBtn.toolTip = CollageCanvasPreset.custom.subtitle
            let swapBtn = makeMiniActionButton(L10n.t("collage.canvas.swap", "⇄ 互换宽高"), active: false) { [weak self] in
                self?.swapCanvasOrientation()
            }
            swapBtn.isEnabled = Int(canvasPx.width.rounded()) != Int(canvasPx.height.rounded())
            swapBtn.toolTip = L10n.t("collage.canvas.swapTip", "一键互换画布的宽度和高度")
            rightStack.addArrangedSubview(makeButtonRow([customBtn, swapBtn], spacing: 4, width: innerW))

            if state.canvasPreset == .custom {
                addCustomCanvasInputs(width: innerW, canvasPx: canvasPx)
            }

            if pages.pageCount > 1 {
                let applyAllBtn = makeMiniActionButton(L10n.t("collage.canvas.applyAllPages", "将当前尺寸应用到全部页面"), active: false) { [weak self] in
                    self?.pages.applyCurrentCanvasSizeToAllPages()
                }
                applyAllBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                rightStack.addArrangedSubview(applyAllBtn)
            }
        }
        inspectorSection("canvas.relayout", L10n.t("collage.layoutFix.pageLayout", "整页重排"), width: innerW) {
            rightStack.addArrangedSubview(makeButtonRow([
                makeMiniActionButton(L10n.t("collage.auto.portrait", "竖版排版"), active: false) { [weak self] in
                    self?.runAutoLayout(landscape: false)
                },
                makeMiniActionButton(L10n.t("collage.auto.landscape", "横版排版"), active: false) { [weak self] in
                    self?.runAutoLayout(landscape: true)
                },
            ], width: innerW))
        }
        inspectorSection("canvas.bg", L10n.t("collage.insp.background", "背景"), width: innerW) {
            let swatches = NSStackView()
            swatches.orientation = .horizontal
            swatches.spacing = 6
            for preset in CollageBackgrounds.solidPresets.prefix(6) {
                let isSel: Bool = {
                    if case .solid(let h) = state.background { return h.caseInsensitiveCompare(preset.hex) == .orderedSame }
                    return false
                }()
                swatches.addArrangedSubview(makeColorDot(hex: preset.hex, selected: isSel, tooltip: preset.name) { [weak self] in
                    self?.chooseSolid(preset.hex)
                })
            }
            rightStack.addArrangedSubview(swatches)
            let hint = NSTextField(wrappingLabelWithString: L10n.t("collage.insp.bgHint", "纸纹、渐变和底图库在左侧栏。"))
            hint.font = .systemFont(ofSize: 10.5)
            hint.textColor = .tertiaryLabelColor
            hint.preferredMaxLayoutWidth = innerW
            rightStack.addArrangedSubview(hint)
        }
        addPageFilmSection(width: innerW)
        inspectorSection("canvas.guides", L10n.t("collage.guides.section", "标尺与辅助线"), width: innerW) {
            let rulerCheck = NSButton(checkboxWithTitle: L10n.t("collage.guides.toggleLabel", "显示标尺与参考线 (⌘R)"), target: nil, action: nil)
            rulerCheck.state = canvasView.showRulers ? .on : .off
            rulerCheck.font = .systemFont(ofSize: 12)
            rulerCheck.onClick { [weak self] btn in
                self?.canvasView.showRulers = (btn.state == .on)
            }
            rightStack.addArrangedSubview(rulerCheck)

            let snapCheck = NSButton(checkboxWithTitle: L10n.t("collage.guides.snapToggle", "拖动磁吸对齐"), target: nil, action: nil)
            snapCheck.state = canvasView.snapEnabled ? .on : .off
            snapCheck.font = .systemFont(ofSize: 12)
            snapCheck.onClick { [weak self] btn in
                self?.canvasView.snapEnabled = (btn.state == .on)
            }
            rightStack.addArrangedSubview(snapCheck)

            let shareGuidesCheck = NSButton(checkboxWithTitle: L10n.t("collage.guides.shareAllPages", "所有页面共用参考线"), target: nil, action: nil)
            shareGuidesCheck.state = pages.sharesGuidesAcrossPages ? .on : .off
            shareGuidesCheck.font = .systemFont(ofSize: 12)
            shareGuidesCheck.onClick { [weak self] btn in
                self?.pages.setSharesGuidesAcrossPages(btn.state == .on)
            }
            rightStack.addArrangedSubview(shareGuidesCheck)

            if !state.customGuides.isEmpty {
                let clearBtn = makeMiniActionButton(
                    L10n.f("collage.guides.clearCount", "清除全部参考线 (%d)", state.customGuides.count),
                    active: false
                ) { [weak self] in
                    self?.canvasView.ctxClearAllGuides(nil)
                }
                clearBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                rightStack.addArrangedSubview(clearBtn)
            }
        }
        inspectorSection("canvas.tips", L10n.t("collage.sec.freeformTips", "自由画布高效技巧"), open: false, width: innerW) {
            let tip = NSTextField(wrappingLabelWithString: L10n.t(
                "collage.freeform.noSelHintV3",
                "• 空白处拖动：框选多张照片（⇧/⌘/⌃ 点选追加，⌘A 全选）\n• 局部排版：框选几张照片后，右侧一键套用 2×2 / 3×3 或自定义网格，保留底图和其他照片不动\n• 组合编辑：⌘G 组合、⇧⌘G 取消组合；双击组合进入组合编辑，Esc 退出\n• 框内构图：双击照片进入构图态（滚轮缩放，拖图防脱框）\n• 画布浏览：按住空格拖动平移，双指捏合缩放，⌘0 适合窗口"
            ))
            tip.font = .systemFont(ofSize: 11.5)
            tip.textColor = .secondaryLabelColor
            tip.preferredMaxLayoutWidth = innerW
            rightStack.addArrangedSubview(tip)
        }
    }

    private func buildStrokeControls(
        preset: CollageStrokePreset,
        colorHex: String,
        width: CGFloat,
        onPreset: @escaping (CollageStrokePreset) -> Void,
        onColor: @escaping (String) -> Void
    ) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.spacing = 7
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        let seg = NSSegmentedControl(labels: CollageStrokePreset.allCases.map(\.label),
                                     trackingMode: .selectOne, target: nil, action: nil)
        seg.controlSize = .small
        seg.selectedSegmentBezelColor = .controlAccentColor
        if let idx = CollageStrokePreset.allCases.firstIndex(of: preset) {
            seg.selectedSegment = idx
        }
        seg.onSegment { s in
            let i = s.selectedSegment
            if i >= 0, i < CollageStrokePreset.allCases.count {
                onPreset(CollageStrokePreset.allCases[i])
            }
        }
        seg.translatesAutoresizingMaskIntoConstraints = false
        seg.widthAnchor.constraint(equalToConstant: width).isActive = true
        wrap.addArrangedSubview(seg)

        let colorsRow = NSStackView()
        colorsRow.orientation = .horizontal
        colorsRow.spacing = 8
        for c in CollageStrokeColor.allCases {
            let isSel = colorHex.caseInsensitiveCompare(c.rawValue) == .orderedSame
            colorsRow.addArrangedSubview(makeColorDot(hex: c.rawValue, selected: isSel, tooltip: c.rawValue) {
                onColor(c.rawValue)
            })
        }
        wrap.addArrangedSubview(colorsRow)
        return wrap
    }

    private func buildSelectedPhotoCropControls(item: CollageItem, index: Int, isFreeform: Bool, width: CGFloat) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.spacing = 8
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        if !isFreeform {
            let actRow = NSStackView()
            actRow.orientation = .horizontal
            actRow.distribution = .fillEqually
            actRow.spacing = 5
            actRow.widthAnchor.constraint(equalToConstant: width).isActive = true
            actRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.btn.replace", "更换照片…"), active: false) { [weak self] in
                self?.promptReplacePhoto(at: index)
            })
            actRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.btn.del", "清空此格"), active: false) { [weak self] in
                self?.canvasView.deleteSelectedItems()
            })
            wrap.addArrangedSubview(actRow)
        }

        let fitSeg = NSSegmentedControl(labels: [
            L10n.t("collage.fit.fill", "填满相框"),
            L10n.t("collage.fit.contain", "完整显示"),
        ], trackingMode: .selectOne, target: nil, action: nil)
        fitSeg.controlSize = .small
        fitSeg.selectedSegmentBezelColor = .controlAccentColor
        fitSeg.selectedSegment = item.fitMode.rawValue
        fitSeg.widthAnchor.constraint(equalToConstant: width).isActive = true
        fitSeg.onSegment { [weak self] s in
            guard let self else { return }
            let mode = CollageFitMode(rawValue: s.selectedSegment) ?? .fill
            self.mutateSelectedItem(at: index, commit: true) {
                $0.fitMode = mode
                $0.contentScale = 1.0
                $0.contentOffset = .zero
            }
        }
        if state.mode != .strip { wrap.addArrangedSubview(fitSeg) }

        wrap.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.zoom", "框内缩放"), value: item.contentScale * 100, range: 100...500, unit: "%", width: width) { [weak self] v, done in
            self?.mutateSelectedItem(at: index, commit: done) {
                $0.contentScale = CollageCropMath.clampScale(v / 100.0)
            }
        })

        // 框外缩放：围绕相框中心等比放大 / 缩小整个相框（宽度占画布宽度的百分比）
        let framePct = max(10, min(150, Double(item.frame.width * 100)))
        wrap.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.frameScale", "框外缩放"), value: framePct, range: 10...150, unit: "%", width: width) { [weak self] v, done in
            self?.mutateSelectedItem(at: index, commit: done) { it in
                let targetW = max(0.05, min(1.5, CGFloat(v / 100.0)))
                guard it.frame.width > 0.001 else { return }
                let ratio = targetW / it.frame.width
                let newW = targetW
                let newH = max(0.05, min(2.0, it.frame.height * ratio))
                it.frame = CGRect(x: it.frame.midX - newW / 2, y: it.frame.midY - newH / 2, width: newW, height: newH)
            }
        })

        let btnRow = NSStackView()
        btnRow.orientation = .horizontal
        btnRow.distribution = .fillEqually
        btnRow.spacing = 5
        btnRow.widthAnchor.constraint(equalToConstant: width).isActive = true
        let editTitle = canvasView.isEditingContent
            ? L10n.t("collage.ctx.exitContent", "完成构图")
            : L10n.t("collage.ctx.editContent", "拖动构图")
        btnRow.addArrangedSubview(makeMiniActionButton(editTitle, active: canvasView.isEditingContent) { [weak self] in
            self?.canvasView.isEditingContent.toggle()
        })
        btnRow.addArrangedSubview(makeMiniActionButton(L10n.t("collage.ctx.resetCrop", "重置构图"), active: false) { [weak self] in
            self?.mutateSelectedItem(at: index, commit: true) {
                $0.contentScale = 1.0
                $0.contentOffset = .zero
            }
        })
        wrap.addArrangedSubview(btnRow)
        return wrap
    }

    // MARK: - 各类属性变更逻辑

    @objc private func customColsChanged(_ sender: NSStepper) {
        applyCustomGrid(cols: sender.integerValue, rows: state.customRows, alsoRatio: nil)
    }

    @objc private func customRowsChanged(_ sender: NSStepper) {
        applyCustomGrid(cols: state.customCols, rows: sender.integerValue, alsoRatio: nil)
    }

    func applyCustomGrid(cols: Int, rows: Int, alsoRatio: CollageCanvasPreset?) {
        var next = state
        next.useCustomGrid = true
        next.customCols = max(1, min(6, cols))
        next.customRows = max(1, min(6, rows))
        if let r = alsoRatio {
            next.canvasPreset = r
            reflowAllParameterizedGroups(in: &next)
        }
        refillTemplateItems(&next)
        selectedIndex = nil
        commitState(next, actionName: L10n.t("collage.sec.customGrid", "自定义网格"))
    }

    func selectTemplateByID(_ id: String) {
        if let spec = CollageTemplates.allBuiltIn.first(where: { $0.id == id }) {
            selectTemplate(spec)
        }
    }

    private func selectTemplate(_ spec: CollageTemplateSpec) {
        if spec.isPro && !CollageProGate.isUnlocked {
            CollageProGate.require(in: window) { [weak self] in self?.selectTemplate(spec) }
            return
        }
        var next = state
        next.useCustomGrid = false
        next.templateID = spec.id
        refillTemplateItems(&next)
        selectedIndex = nil
        commitState(next, actionName: spec.name)
    }

    private func refillTemplateItems(_ next: inout CollageDocumentState) {
        // 切换模板前先把当前格子的构图（缩放/偏移/填充）回写到文档槽位账本，缩格隐藏后再扩回时 100% 恢复构图！
        next.syncTemplateCropsToPhotoSlots()

        let spec = next.activeTemplateSpec
        let existing = next.templateItems.compactMap { $0 }
        let slotMap = Dictionary(next.photoSlots.map { ($0.slotID, $0) }, uniquingKeysWith: { first, _ in first })
        var usedSlots = Set<UUID>()
        var pool: [CollageItem] = []

        // 1. 优先保留当前模板中仍在文档账本内的槽位（维持格位顺序与构图）
        for item in existing {
            guard let slot = slotMap[item.sourceSlotID] else { continue }
            var synced = item
            if synced.url != slot.url {
                synced.url = slot.url
                synced.imageAspect = slot.imageAspect
                synced.contentScale = slot.contentScale
                synced.contentOffset = slot.contentOffset
                synced.fitMode = slot.fitMode
            }
            pool.append(synced)
            usedSlots.insert(synced.sourceSlotID)
        }

        // 2. 扩大模板容量时，仅从文档权威账本 photoSlots 恢复此前因格数较少而隐藏的槽位（复用原 sourceSlotID 与原构图）；
        //    绝不擅自把照片盒中已移出画布或未选中的候选图拉回文档！空余格位保持留空，由用户按需拖入或点「全部放入画布」。
        for slot in next.photoSlots where !usedSlots.contains(slot.slotID) {
            var it = makeItem(url: slot.url, frame: CGRect(x: 0, y: 0, width: 1, height: 1), sourceSlotID: slot.slotID, knownAspect: slot.imageAspect)
            it.opacity = slot.opacity
            it.monochrome = slot.monochrome
            it.contentScale = slot.contentScale
            it.contentOffset = slot.contentOffset
            it.fitMode = slot.fitMode
            pool.append(it)
            usedSlots.insert(slot.slotID)
        }

        var newCells: [CollageItem?] = Array(repeating: nil, count: spec.count)
        for i in 0..<min(spec.count, pool.count) {
            var it = pool[i]
            it.frame = spec.cells[i]
            it.groupID = nil
            newCells[i] = it
        }
        next.templateItems = newCells
    }

    /// 显式清空当前画布或长图队列（标记 userClearedCanvas，切换模式往返不再擅自拉回照片盒或改底色）
    func clearCurrentCanvas() {
        var next = state
        switch state.mode {
        case .freeform:
            next.freeformItems.removeAll { !$0.isLocked }
            next.pruneEmptyGroups()
            let keep = Set(next.freeformItems.map(\.sourceSlotID))
            next.removePhotoSlots(Set(next.photoSlots.map(\.slotID)).subtracting(keep))
            selectedIDs = []
            selectedIndex = nil
            editingGroupID = nil
            commitState(next, actionName: L10n.t("collage.auto.clearCanvas", "清空画布"), photosMutated: true)
        case .strip:
            next.stripItems = []
            next.clearAllPhotoSlots()
            selectedIndex = nil
            commitState(next, actionName: L10n.t("collage.strip.clear", "清空拼接队列"), photosMutated: true)
        case .template:
            next.templateItems = Array(repeating: nil, count: next.activeTemplateSpec.count)
            next.clearAllPhotoSlots()
            selectedIndex = nil
            commitState(next, actionName: L10n.t("collage.auto.clearCanvas", "清空画布"), photosMutated: true)
        }
    }

    /// 自动排版（修复 Bug 2 & Bug 6：完整排版全部照片，且保留已调的缩放/偏移/旋转！）
    func runAutoLayout(landscape: Bool) {
        var next = state
        if next.freeformItems.isEmpty {
            guard !photoBoxURLs.isEmpty else {
                showToast(L10n.t("collage.toast.needPhotos", "请先向照片盒导入照片"))
                return
            }
            next.freeformItems = photoBoxURLs.map { u in
                let it = makeItem(url: u, frame: CGRect(x: 0.1, y: 0.1, width: 0.3, height: 0.3))
                next.upsertPhotoSlot(slotID: it.sourceSlotID, url: it.url, imageAspect: it.imageAspect)
                return it
            }
        }
        if landscape && (next.canvasPreset == .r3x4 || next.canvasPreset == .r4x5 || next.canvasPreset == .r2x3) {
            next.canvasPreset = .r3x2
        } else if !landscape && (next.canvasPreset == .r3x2 || next.canvasPreset == .r16x9) {
            next.canvasPreset = .r3x4
        }
        let px = CollageRenderer.canvasPixelSize(for: next)
        let photoIndices = next.freeformItems.indices.filter { next.freeformItems[$0].isPhotoItem && !next.freeformItems[$0].isLocked }
        guard !photoIndices.isEmpty else { return }
        let visualIndices = CollageTemplates.visualReadingOrder(photoIndices, items: next.freeformItems, canvasSize: px)
        let arranged = CollageTemplates.autoLayoutFreeform(
            items: visualIndices.map { next.freeformItems[$0] },
            canvasAspect: px.width / max(1, px.height),
            landscapeBias: landscape,
            preserveCrops: true
        )
        for (i, item) in zip(photoIndices, arranged) { next.freeformItems[i] = item }
        // 自动重排全画布时清空旧的组合坐标元信息以免漂移
        let fixedGroups = Set(next.freeformItems.filter(\.isLocked).compactMap(\.groupID))
        for i in next.freeformGroups.indices where !fixedGroups.contains(next.freeformGroups[i].id) {
            next.freeformGroups[i].layoutMeta = nil
        }
        selectedIDs = []
        selectedIndex = nil
        editingGroupID = nil
        commitState(next, actionName: L10n.t("collage.layoutFix.pageLayout", "整页重排"))
    }

    @objc private func bgTabChanged(_ sender: NSSegmentedControl) {
        activeBgTab = BgTab(rawValue: sender.selectedSegment) ?? .paper
        rebuildLeftSidebar()
    }

    @objc private func customBgColorChanged(_ sender: NSColorWell) {
        guard sender.window === window else { return }
        chooseSolid(CollageColorHex.hex(of: sender.color))
    }

    private func applyFrameAspect(_ asp: CollageFrameAspect, at idx: Int) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        var next = state
        var item = next.freeformItems[idx]
        item.aspectLock = asp
        if let ratio = asp.ratio(imageAspect: item.imageAspect) {
            let px = CollageRenderer.canvasPixelSize(for: next)
            let canvasAR = px.width / max(1, px.height)
            let normAR = ratio / max(0.1, canvasAR)
            let cx = item.frame.midX, cy = item.frame.midY
            var w = item.frame.width
            var h = w / normAR
            if h > 0.88 { h = 0.88; w = h * normAR }
            if w > 0.90 { w = 0.90; h = w / normAR }
            item.frame = CGRect(x: max(0.02, min(0.98 - w, cx - w * 0.5)),
                                y: max(0.02, min(0.98 - h, cy - h * 0.5)),
                                width: w, height: h)
        }
        next.freeformItems[idx] = item
        if item.frame != state.freeformItems[idx].frame, let group = item.groupID,
           let index = next.freeformGroups.firstIndex(where: { $0.id == group }) {
            next.freeformGroups[index].layoutMeta = nil
        }
        commitState(next, actionName: L10n.t("collage.sec.frameAspect", "相框比例"))
    }

    private func alignFreeform(at idx: Int, horizontal: Bool) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        var next = state
        if horizontal {
            next.freeformItems[idx].frame.origin.x = (1.0 - next.freeformItems[idx].frame.width) * 0.5
        } else {
            next.freeformItems[idx].frame.origin.y = (1.0 - next.freeformItems[idx].frame.height) * 0.5
        }
        commitState(next, actionName: horizontal ? L10n.t("collage.align.centerH", "水平居中") : L10n.t("collage.align.centerV", "垂直居中"))
    }

    private func moveLayer(at idx: Int, delta: Int) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        let target = max(0, min(state.freeformItems.count - 1, idx + delta))
        guard target != idx else { return }
        var next = state
        let moved = next.freeformItems.remove(at: idx)
        next.freeformItems.insert(moved, at: target)
        selectedIDs = [moved.id]
        selectedIndex = target
        commitState(next, actionName: L10n.t("collage.sec.alignLayer", "调整图层"))
    }

    func duplicateFreeform(at idx: Int) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        var next = state
        var copy = next.freeformItems[idx]
        copy.id = UUID()
        // 复制的相框必须拥有独立 sourceSlotID 并入账 photoSlots，确保换图/跨模式切换不与原图串槽！
        copy.sourceSlotID = UUID()
        copy.groupID = editingGroupID
        copy.frame.origin.x = min(0.86, copy.frame.origin.x + 0.04)
        copy.frame.origin.y = min(0.86, copy.frame.origin.y + 0.04)
        next.freeformItems.append(copy)
        if copy.isPhotoItem {
            next.upsertPhotoSlot(
                slotID: copy.sourceSlotID,
                url: copy.url,
                imageAspect: copy.imageAspect,
                contentScale: copy.contentScale,
                contentOffset: copy.contentOffset, opacity: copy.opacity, monochrome: copy.monochrome
            )
        }
        if let egid = editingGroupID, let gi = next.freeformGroups.firstIndex(where: { $0.id == egid }) {
            next.freeformGroups[gi].layoutMeta = nil
        }
        selectedIDs = [copy.id]
        selectedIndex = next.freeformItems.count - 1
        commitState(next, actionName: L10n.t("collage.ctx.duplicate", "复制相框"), photosMutated: true)
    }

    private func moveStripItem(at idx: Int, delta: Int) {
        guard state.mode == .strip, idx < state.stripItems.count else { return }
        let target = max(0, min(state.stripItems.count - 1, idx + delta))
        guard target != idx else { return }
        var next = state
        let moved = next.stripItems.remove(at: idx)
        next.stripItems.insert(moved, at: target)
        selectedIndex = target
        commitState(next, actionName: L10n.t("collage.undo.reorder", "调整拼接顺序"), photosMutated: true)
    }

    private func updateTemplateParam(_ keyPath: WritableKeyPath<CollageDocumentState, CGFloat>, value: CGFloat, commit: Bool) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        next[keyPath: keyPath] = value
        let margin = keyPath == \.templateMarginH || keyPath == \.templateMarginV
        let gap = keyPath == \.templateSpacingH || keyPath == \.templateSpacingV
        if let link = next.templateLink, (margin && link != .gaps) || (gap && link != .margins) {
            link.apply(value, to: &next)
        }
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: L10n.t("collage.sec.layoutParams", "排版参数"))
        } else {
            state = next
            canvasView.state = next
            refreshTopBar()
        }
    }

    private func updateStripParam(_ keyPath: WritableKeyPath<CollageDocumentState, CGFloat>, value: CGFloat, commit: Bool) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        next[keyPath: keyPath] = value
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: L10n.t("collage.sec.stripParams", "长图参数"))
        } else {
            state = next
            canvasView.state = next
            refreshTopBar()
        }
    }

    private func updateFreeformItem(at idx: Int, commit: Bool, mutate: (inout CollageItem) -> Void) {
        guard idx < state.freeformItems.count else { return }
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        mutate(&next.freeformItems[idx])
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: L10n.t("collage.sec.selectedFrame", "调整相框"))
        } else {
            state = next
            canvasView.state = next
        }
    }

    private func mutateSelectedItem(at idx: Int, commit: Bool, mutate: (inout CollageItem) -> Void) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        if state.mode == .template, idx < next.templateItems.count, var it = next.templateItems[idx] {
            mutate(&it)
            next.templateItems[idx] = it
        } else if state.mode == .freeform, idx < next.freeformItems.count {
            mutate(&next.freeformItems[idx])
        } else if state.mode == .strip, next.stripItems.indices.contains(idx) {
            mutate(&next.stripItems[idx])
        } else {
            return
        }
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: L10n.t("collage.sec.innerCrop", "调整构图"))
        } else {
            state = next
            canvasView.state = next
        }
    }

    // MARK: - 照片盒、成品盒与外部导入（彻底消除重复放入与导入割裂）

    @discardableResult
    private func appendToPhotoBox(_ urls: [URL], trustedSource: Bool = false) -> Int {
        let oldCount = photoBoxURLs.count
        for url in urls {
            let path = url.path
            guard !photoBoxPaths.contains(path),
                  trustedSource || (!Video.isVideo(url) && FileManager.default.fileExists(atPath: path)) else { continue }
            photoBoxPaths.insert(path)
            photoBoxURLs.append(url)
        }
        let added = photoBoxURLs.count - oldCount
        if added > 0 { refreshTray(); checkpoint() }
        return added
    }

    private func setPhotoBoxBackground(_ url: URL) {
        let apply: () -> Void = { [weak self] in
            self?.applyBackground(.image(url))
        }
        if CollageProGate.isUnlocked { apply() }
        else { CollageProGate.require(in: window, apply) }
    }

    private static func canvasPhotoURLs(in doc: CollageDocumentState) -> [URL] {
        switch doc.mode {
        case .template: return doc.templateItems.compactMap { $0 }.filter { !$0.isPlaceholder }.map(\.url)
        case .freeform: return doc.freeformItems.filter { $0.isPhotoItem }.map(\.url)
        case .strip:    return doc.stripItems.filter { !$0.isPlaceholder }.map(\.url)
        }
    }

    func currentCanvasPhotoURLs() -> [URL] {
        Self.canvasPhotoURLs(in: state)
    }

    /// 统计整个多页项目（当前页 + 其他页面 + 模板页）已放进画布的所有照片 URL，切页后照片盒依然准确标出「已使用」。
    private func allProjectUsedPhotoURLs() -> Set<URL> {
        var used = Set(currentCanvasPhotoURLs())
        for page in pages.project.pages where page.id != pages.project.currentID {
            used.formUnion(Self.canvasPhotoURLs(in: page.state))
        }
        for master in pages.project.masters where master.id != pages.project.currentID {
            used.formUnion(Self.canvasPhotoURLs(in: master.state))
        }
        return used
    }

    private var activePhotoPicker: CollagePhotoPickerSheet?

    func presentBigThumbPhotoPicker(initialFolder: URL? = nil) {
        guard let w = window else { return }
        let startDir = initialFolder ?? trayDock.photoURLs.first?.deletingLastPathComponent()
        let picker = CollagePhotoPickerSheet(
            initialFolder: startDir,
            existingInBox: Set(trayDock.photoURLs),
            onConfirm: { [weak self] urls in
                guard let self, !urls.isEmpty else { return }
                self.activePhotoPicker = nil
                let count = self.appendToPhotoBox(urls)
                self.showToast(L10n.f("collage.toast.addedBox", "已加入照片盒（+%d 张）", count))
            },
            onSystemOpenPanel: { [weak self] in
                self?.activePhotoPicker = nil
                self?.openSystemPhotoImportPanel()
            }
        )
        activePhotoPicker = picker
        if let sheet = picker.window {
            w.beginSheet(sheet) { [weak self] _ in
                self?.activePhotoPicker = nil
            }
        }
    }

    private func importPhotosIntoBox() {
        presentBigThumbPhotoPicker()
    }

    private func openSystemPhotoImportPanel() {
        let p = NSOpenPanel()
        p.title = L10n.t("collage.tray.import", "导入照片到照片盒")
        p.message = L10n.t("collage.tray.importHint", "可多选照片或直接选整个文件夹；按 ⌘3 切分栏右侧看大图，按空格预览原图")
        p.allowsMultipleSelection = true
        p.canChooseFiles = true
        p.canChooseDirectories = true
        p.allowedContentTypes = [.image]
        if let w = window {
            p.beginSheetModal(for: w) { [weak self] resp in
                guard resp == .OK, !p.urls.isEmpty else { return }
                guard let self else { return }
                var collected: [URL] = []
                let fm = FileManager.default
                for url in p.urls {
                    var isDir: ObjCBool = false
                    if fm.fileExists(atPath: url.path, isDirectory: &isDir), isDir.boolValue {
                        if let items = try? fm.contentsOfDirectory(at: url, includingPropertiesForKeys: nil, options: [.skipsHiddenFiles]) {
                            let imgs = items
                                .filter { ImageLoader.isSupportedExtension($0.lastPathComponent) }
                                .sorted { $0.lastPathComponent.localizedStandardCompare($1.lastPathComponent) == .orderedAscending }
                            collected.append(contentsOf: imgs)
                        }
                    } else if ImageLoader.isSupportedExtension(url.lastPathComponent) {
                        collected.append(url)
                    }
                }
                guard !collected.isEmpty else { return }
                let count = self.appendToPhotoBox(collected)
                self.showToast(L10n.f("collage.toast.addedBox", "已加入照片盒（+%d 张）", count))
            }
        }
    }

    private func importBackgroundFolder() {
        let p = NSOpenPanel()
        p.title = L10n.t("collage.bg.addFolder", "选择本地底图文件夹")
        p.allowsMultipleSelection = false
        p.canChooseFiles = false
        p.canChooseDirectories = true
        if let w = window {
            p.beginSheetModal(for: w) { [weak self] resp in
                guard resp == .OK, let dir = p.url else { return }
                CollageBackgroundLibrary.shared.addFolder(dir)
                self?.showToast(L10n.f("collage.toast.bgFolderAdded", "已挂载底图目录（共 %d 张）", CollageBackgroundLibrary.shared.imageURLs.count))
            }
        }
    }

    private func importBackgroundImages() {
        let p = NSOpenPanel()
        p.title = L10n.t("collage.bg.addFile", "选择底图图片")
        p.allowsMultipleSelection = true
        p.canChooseFiles = true
        p.canChooseDirectories = false
        p.allowedContentTypes = [.image]
        if let w = window {
            p.beginSheetModal(for: w) { [weak self] resp in
                guard resp == .OK, !p.urls.isEmpty else { return }
                let library = CollageBackgroundLibrary.shared
                library.addImages(p.urls)
                if let first = p.urls.first(where: CollageBackgroundLibrary.isBackgroundImage), let self {
                    if let index = library.imageURLs.firstIndex(where: { $0.path == first.path }) {
                        self.backgroundPage = index / Self.backgroundsPerPage
                    }
                    self.applyBackground(.image(first))
                }
            }
        }
    }

    /// 修复 Bug 3 & 满模板保护：「全部放入画布」自动跳过已在画布上的照片，且满模板时明确提示绝不覆盖已有照片！
    func addAllPhotoBoxToCanvas() {
        guard !photoBoxURLs.isEmpty else {
            showToast(L10n.t("collage.toast.needPhotos", "照片盒为空，请先导入或拖入照片"))
            return
        }
        if state.mode == .template {
            let specCount = state.activeTemplateSpec.count
            let filledCount = state.templateItems.prefix(specCount).compactMap { $0 }.count
            let emptyCount = max(0, specCount - filledCount)
            guard emptyCount > 0 else {
                showToast(L10n.f("collage.toast.templateFull", "当前模板格位已满（%d/%d），请切换更多格位模板或拖到单格替换", filledCount, specCount))
                return
            }
            let existing = Set(currentCanvasPhotoURLs().map(\.path))
            let missing = trayDock.orderedForDisplay(photoBoxURLs).filter { !existing.contains($0.path) }
            guard !missing.isEmpty else {
                showToast(L10n.t("collage.toast.allOnCanvas", "照片盒中的照片已全部在画布上"))
                return
            }
            placePhotosOnCanvas(missing, replaceIndex: nil, insertIndex: nil)
            if missing.count <= emptyCount {
                showToast(L10n.f("collage.toast.addedToCanvas", "已将 %d 张新照片放入画布", missing.count))
            }
            return
        }
        let existing = Set(currentCanvasPhotoURLs().map(\.path))
        let missing = trayDock.orderedForDisplay(photoBoxURLs).filter { !existing.contains($0.path) }
        guard !missing.isEmpty else {
            showToast(L10n.t("collage.toast.allOnCanvas", "照片盒中的照片已全部在画布上"))
            return
        }
        placePhotosOnCanvas(missing, replaceIndex: nil, insertIndex: nil)
        showToast(L10n.f("collage.toast.addedToCanvas", "已将 %d 张新照片放入画布", missing.count))
    }

    private func clearActiveTrayTab() {
        if trayDock.activeTab == .photoBox {
            clearPhotoBox()
        } else {
            removeFromOutputBox(CollageOutputStore.shared.entries.map(\.id), clearing: true)
        }
    }

    private func revealFirstOutputInFinder() {
        if let first = CollageOutputStore.shared.entries.first {
            NSWorkspace.shared.activateFileViewerSelecting([first.url])
        }
    }

    private func handleTrayDoubleClick(url: URL, outputEntryID: UUID?) {
        if let oid = outputEntryID {
            let run = { [weak self] in
                guard let self else { return }
                if self.state.mode == .freeform,
                   let entry = CollageOutputStore.shared.entry(forID: oid),
                   let groupPayload = entry.availableGroup {
                    self.unpackReusableGroup(groupPayload, at: nil)
                } else {
                    self.placePhotosOnCanvas([url], replaceIndex: nil, insertIndex: nil)
                }
            }
            if !CollageProGate.isUnlocked {
                CollageProGate.require(in: window, run)
            } else {
                run()
            }
            return
        }
        placePhotosOnCanvas([url], replaceIndex: nil, insertIndex: nil)
    }

    private func promptReplacePhoto(at index: Int) {
        let p = NSOpenPanel()
        p.title = L10n.t("collage.btn.replace", "更换照片")
        p.allowsMultipleSelection = false
        p.canChooseFiles = true
        p.canChooseDirectories = false
        p.allowedContentTypes = [.image]
        if let w = window {
            p.beginSheetModal(for: w) { [weak self] resp in
                guard resp == .OK, let u = p.url else { return }
                self?.appendToPhotoBox([u])
                self?.placePhotosOnCanvas([u], replaceIndex: index, insertIndex: nil)
            }
        }
    }

    /// 统一放置/替换照片（支持全部 3 个模式；替换时完整保留相框尺寸、位置、样式与所属组合！）
    func placePhotosOnCanvas(_ urls: [URL], replaceIndex: Int?, insertIndex: Int?, dropNormCenter: CGPoint? = nil) {
        guard !urls.isEmpty else { return }
        var next = state
        // 多图始终追加。模板剩余空格不足时保持原样，不丢掉后面的照片或覆盖已有内容。
        var target = urls.count == 1 ? replaceIndex : nil
        if state.mode == .freeform, let i = target, state.freeformItems.indices.contains(i),
           !state.freeformItems[i].canAcceptDroppedPhoto { target = nil }

        switch state.mode {
        case .template:
            let spec = next.activeTemplateSpec
            let filled = next.templateItems.prefix(spec.count).compactMap { $0 }.count
            if urls.count > 1 && urls.count > spec.count - filled {
                showToast(L10n.f("collage.trayFix.capacity", "需要 %d 个空格，当前只有 %d 个，请换用更大的模板", urls.count, spec.count - filled))
                return
            }
            while next.templateItems.count < spec.count { next.templateItems.append(nil) }
            if let rep = target, rep >= 0, rep < spec.count, let u = urls.first {
                var item = next.templateItems[rep] ?? makeItem(url: u, frame: spec.cells[rep])
                item.url = u
                item.imageAspect = CollageRenderer.imageAspect(for: u)
                item.contentScale = 1.0
                item.contentOffset = .zero
                next.templateItems[rep] = item
                next.upsertPhotoSlot(slotID: item.sourceSlotID, url: u, imageAspect: item.imageAspect)
                selectedIndex = rep
            } else {
                var placedAny = false
                for u in urls {
                    if let emptyIdx = next.templateItems.prefix(spec.count).firstIndex(where: { $0 == nil }) {
                        let item = makeItem(url: u, frame: spec.cells[emptyIdx])
                        next.templateItems[emptyIdx] = item
                        next.upsertPhotoSlot(slotID: item.sourceSlotID, url: item.url, imageAspect: item.imageAspect)
                        selectedIndex = emptyIdx
                        placedAny = true
                    } else {
                        break
                    }
                }
                if !placedAny {
                    let filled = next.templateItems.prefix(spec.count).compactMap { $0 }.count
                    showToast(L10n.f("collage.toast.templateFull", "当前模板格位已满（%d/%d），请切换更多格位模板或拖到单格替换", filled, spec.count))
                    return
                }
            }

        case .freeform:
            if let rep = target, rep >= 0, rep < next.freeformItems.count, let u = urls.first {
                // 保留相框位置、尺寸、描边、圆角、投影与所属 groupID，仅替换照片内容并重置构图！
                let ar = CollageRenderer.imageAspect(for: u)
                next.freeformItems[rep].textLayer = nil
                next.freeformItems[rep].url = u
                next.freeformItems[rep].imageAspect = ar
                next.freeformItems[rep].contentScale = 1.0
                next.freeformItems[rep].contentOffset = .zero
                next.upsertPhotoSlot(slotID: next.freeformItems[rep].sourceSlotID, url: u, imageAspect: ar)
                // 组外直接拖放替换组内某张照片后，保持整组选中，避免后续拖动只把单张拖出网格！
                let unitIDs = next.unitSelection(forItemAt: rep, editing: editingGroupID)
                if unitIDs.count > 1 {
                    selectedIDs = unitIDs
                    selectedIndex = nil
                } else {
                    selectedIDs = [next.freeformItems[rep].id]
                    selectedIndex = rep
                }
            } else {
                let px = CollageRenderer.canvasPixelSize(for: next)
                let canvasAR = px.width / max(1, px.height)
                var addedIDs = Set<UUID>()
                for (i, u) in urls.enumerated() {
                    let ar = CollageRenderer.imageAspect(for: u)
                    let normAR = ar / max(0.2, canvasAR)
                    var w: CGFloat = urls.count > 4 ? 0.30 : 0.42
                    var h = w / normAR
                    if h > 0.48 { h = 0.48; w = h * normAR }
                    let jitter = CGFloat((next.freeformItems.count + i) % 5) * 0.032
                    let cx = (dropNormCenter?.x ?? (0.36 + jitter)) + CGFloat(i) * 0.025
                    let cy = (dropNormCenter?.y ?? (0.34 + jitter)) + CGFloat(i) * 0.025
                    let outside = dropNormCenter.map { !(0...1).contains($0.x) || !(0...1).contains($0.y) } ?? false
                    let x = outside ? cx - w * 0.5 : max(0.04, min(0.96 - w, cx - w * 0.5))
                    let y = outside ? cy - h * 0.5 : max(0.04, min(0.96 - h, cy - h * 0.5))
                    var item = makeItem(url: u, frame: CGRect(x: x, y: y, width: w, height: h))
                    item.aspectLock = .original
                    next.freeformItems.append(item)
                    next.upsertPhotoSlot(slotID: item.sourceSlotID, url: u, imageAspect: ar)
                    addedIDs.insert(item.id)
                }
                selectedIDs = addedIDs
                if addedIDs.count == 1, let only = addedIDs.first {
                    selectedIndex = next.freeformItems.firstIndex { $0.id == only }
                } else {
                    selectedIndex = nil
                }
            }

        case .strip:
            if let rep = target, rep >= 0, rep < next.stripItems.count, let u = urls.first {
                // 保留原有 sourceSlotID，确保切回自由拼或模板时精准替换对应槽位！
                let keepSlot = next.stripItems[rep].sourceSlotID
                var newItem = makeItem(url: u, frame: CGRect(x: 0, y: 0, width: 1, height: 1), sourceSlotID: keepSlot)
                newItem.stripScale = next.stripItems[rep].stripScale
                newItem.opacity = next.stripItems[rep].opacity
                newItem.monochrome = next.stripItems[rep].monochrome
                next.stripItems[rep] = newItem
                next.upsertPhotoSlot(slotID: keepSlot, url: u, imageAspect: newItem.imageAspect)
                selectedIndex = rep
            } else {
                var ins = max(0, min(next.stripItems.count, insertIndex ?? next.stripItems.count))
                for u in urls {
                    let newItem = makeItem(url: u, frame: CGRect(x: 0, y: 0, width: 1, height: 1))
                    next.stripItems.insert(newItem, at: ins)
                    next.insertPhotoSlot(CollagePhotoSlot(slotID: newItem.sourceSlotID, url: u, imageAspect: newItem.imageAspect), at: ins)
                    selectedIndex = ins
                    ins += 1
                }
            }
        }

        commitState(next, actionName: target != nil
                    ? L10n.t("collage.btn.replace", "更换照片")
                    : L10n.t("collage.undo.add", "添加照片"), photosMutated: true)
    }

    // MARK: - 导出 / 复制 / 存入成品盒（站内闭环 + 缺失源图强校验，绝不静默产出灰块！）

    func showMissingSourceToast(_ missing: [URL]) {
        let firstName = missing.first?.lastPathComponent ?? ""
        showToast(L10n.f("collage.toast.missingSource", "导出已取消：%d 张素材原文件缺失（%@）", missing.count, firstName))
    }

    @objc func copyCollageImage() { copyCurrentImage(to: imagePasteboard) }

    // 编辑菜单的「拷贝」也走同一条路径。文字输入框和保存对话框仍由系统处理。
    @objc func copy(_ sender: Any?) {
        guard !(window?.firstResponder is NSTextView), window?.attachedSheet == nil else { return }
        if pages.hasPageFocus { pages.copySelectedPages(); return }
        copyCollageImage()
    }

    @objc func paste(_ sender: Any?) {
        guard !(window?.firstResponder is NSTextView), window?.attachedSheet == nil else { return }
        if pages.hasPageFocus && pages.hasCopiedPages {
            _ = pages.pasteCopiedPages()
            return
        }
        pasteImages(from: imagePasteboard)
    }

    @objc func copyTransparentCanvas() { copyImage(.transparentCanvas, to: imagePasteboard) }
    @objc private func copyWithBackground() { copyImage(.canvas, to: imagePasteboard) }

    private func copyCurrentImage(to board: NSPasteboard) {
        copyImage(outputScope, to: board, editable: true)
    }

    func canvasDidRequestCopySelection(asJPEG: Bool) {
        let selection = selectedFreeformItems()
        guard !selection.isEmpty else { return }
        copyImage(.selection(selection, white: asJPEG), to: imagePasteboard)
    }

    private func copyImage(_ scope: CollageRenderer.OutputScope, to board: NSPasteboard, editable: Bool = false) {
        copyQueue.cancelAllOperations()
        copyRequest += 1
        let request = copyRequest
        pendingCopy = nil
        pendingPaste = nil
        if copyProgressVisible { toastPill.isHidden = true; copyProgressVisible = false }
        copyBtn.isEnabled = true
        let snapshot = state
        let missing = CollageRenderer.missingSourceURLs(in: snapshot, scope: scope)
        guard missing.isEmpty else { showMissingSourceToast(missing); return }
        let asJPEG: Bool
        if case .selection(_, let white) = scope { asJPEG = white } else { asJPEG = false }
        let initialChange = board.changeCount
        let selected: [CollageItem]
        if case .selection(let items, _) = scope { selected = items } else { selected = [] }
        let layers = editable ? CollageSelection(selected, in: snapshot) : nil
        pendingCopy = (board.name, initialChange)
        let copyPlan = CollageCopyScale.plan(state: snapshot, scope: scope)
        copyBtn.isEnabled = false
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.20) { [weak self] in
            guard let self, self.copyRequest == request, self.copyInProgress else { return }
            self.showToast(selected.isEmpty ? L10n.t("collage.flow.copyingPage", "正在复制画布…")
                                            : L10n.t("collage.flow.copyingSel", "正在复制选区…"), progress: true)
        }
        copyQueue.addOperation { [weak self] in
            let image = CollageRenderer.renderFinalCGImage(state: snapshot, highResScale: copyPlan?.scale ?? 1,
                                                           scope: scope, targetSize: copyPlan?.targetSize)
                .flatMap { CollageRenderer.ClipboardImage($0, jpeg: asJPEG) }
            DispatchQueue.main.async {
                guard let self, self.copyRequest == request else { return }
                self.copyBtn.isEnabled = true
                let paste = self.pendingPaste
                self.pendingCopy = nil
                self.pendingPaste = nil
                // 不覆盖渲染期间用户从其他软件新复制的内容。
                guard board.changeCount == initialChange else {
                    if self.copyProgressVisible { self.toastPill.isHidden = true; self.copyProgressVisible = false }
                    return
                }
                if let image, image.write(to: board) {
                    self.localCopy = layers.map {
                        CollageLocalCopy(selection: $0, board: board, change: board.changeCount, sourcePageID: self.pages.currentID)
                    }
                    let scaleText = CollageCopyScale.label(copyPlan?.scale ?? 1)
                    var message: String
                    if case .selection = scope {
                        message = L10n.f("collage.flow.copiedScale", "已复制选区 (%d) · %@ · %@ · %d × %d px",
                                         selected.count, asJPEG ? "JPG" : "PNG", scaleText, image.width, image.height)
                    } else {
                        message = L10n.f("collage.flow.copiedPageScale", "已复制画布 · %@ · %@ · %d × %d px",
                                         asJPEG ? "JPG" : "PNG", scaleText, image.width, image.height)
                    }
                    if copyPlan?.capped == true {
                        message += " · " + L10n.t("collage.flow.copyCapped", "已缩小至安全上限")
                    }
                    self.lastCopyMessage = message
                    self.showToast(message)
                    if let paste { self.pasteImages(from: board, directory: paste) }
                } else {
                    let missing = CollageRenderer.missingSourceURLs(in: snapshot, scope: scope)
                    if missing.isEmpty { self.showToast(L10n.t("collage.flow.copyError", "复制失败，请按 ⌘C 重试或导出 PNG")) }
                    else { self.showMissingSourceToast(missing) }
                }
            }
        }
    }

    private func showRenderError(_ snapshot: CollageDocumentState, scope: CollageRenderer.OutputScope) {
        let missing = CollageRenderer.missingSourceURLs(in: snapshot, scope: scope)
        if !missing.isEmpty { showMissingSourceToast(missing) }
        else { showToast(L10n.t("collage.toast.exportFailed", "导出失败，请检查源图与写入权限")) }
    }

    @objc func saveToOutputBox() {
        if case .selection = outputScope {
            if CollageProGate.isUnlocked { saveSelectionToOutputBox() }
            else { CollageProGate.require(in: window) { [weak self] in self?.saveSelectionToOutputBox() } }
        } else { savePageToBox() }
    }

    @objc private func savePageToBox() {
        let action = { [weak self] in
            guard let self, self.toOutputBoxBtn.isEnabled else { return }
            let snapshot = self.state
            let missing = CollageRenderer.missingSourceURLs(in: snapshot)
            if !missing.isEmpty {
                self.showMissingSourceToast(missing)
                return
            }
            self.toOutputBoxBtn.isEnabled = false
            DispatchQueue.global(qos: .userInitiated).async {
                let cg = CollageRenderer.renderFinalCGImage(state: snapshot, highResScale: 1.0)
                DispatchQueue.main.async {
                    self.toOutputBoxBtn.isEnabled = true
                    if let cg, let entry = CollageOutputStore.shared.save(cgImage: cg) {
                        self.trayDock.switchTab(.outputBox)
                        self.showToast(L10n.f("collage.toast.savedBox", "已存入成品盒「%@」，可拖入长图或底图继续拼", entry.name))
                    } else {
                        let missNow = CollageRenderer.missingSourceURLs(in: snapshot)
                        if !missNow.isEmpty {
                            self.showMissingSourceToast(missNow)
                        } else {
                            self.showToast(L10n.t("collage.toast.exportFailed", "导出失败，请检查源图与写入权限"))
                        }
                    }
                }
            }
        }
        if !CollageProGate.isUnlocked {
            CollageProGate.require(in: window, action)
        } else {
            action()
        }
    }

    @objc func exportCollage() {
        let selected = selectedFreeformItems()
        presentExportPanel(selection: selected.isEmpty ? nil : selected)
    }

    @objc func canvasDidRequestExportSelection() {
        let selected = selectedFreeformItems()
        guard !selected.isEmpty else { return }
        presentExportPanel(selection: selected)
    }

    private func presentExportPanel(selection: [CollageItem]?) {
        guard let win = window, win.attachedSheet == nil, activeExportPanel == nil, exportBtn.isEnabled else { return }
        let snapshot = state
        // 底图可能已经移走。先检查必需项，用户选择含底图的格式后再检查底图。
        let required = selection.map { CollageRenderer.OutputScope.selection($0) } ?? .transparentCanvas
        let missing = CollageRenderer.missingSourceURLs(in: snapshot, scope: required)
        guard missing.isEmpty else { showMissingSourceToast(missing); return }
        let urls = selection?.filter { $0.isPhotoItem }.map(\.url) ?? photoBoxURLs
        let source = CollageDestinations.source(urls) ?? CollageDestinations.source(currentCanvasPhotoURLs())
        let options = CollageExportPanel(selection: selection, source: source, last: CollageDestinations.last, controller: self)
        activeExportPanel = options
        options.panel.beginSheetModal(for: win) { [weak self, weak options] response in
            defer { self?.activeExportPanel = nil }
            guard response == .OK, let options, let dst = options.panel.url else { return }
            self?.writeExport(to: dst, snapshot: snapshot, options: options)
        }
    }

    /// 保存面板确认后的写入操作。只有成功完成写盘才更新上次位置。
    func writeExport(to dst: URL, snapshot: CollageDocumentState, options: CollageExportPanel) {
        if options.exportsMultiplePages { writeMultiPageExport(to: dst, options: options); return }
        let fmt = options.format
        let scope = options.scope
        guard options.validSize else { return }
        let resScale = options.scale, target = options.targetSize
        let copyScale = options.pendingCopyScale
        let effInfo = options.output
        let alsoAddBox = options.addToBox.state == .on && CollageProGate.isUnlocked
        let missing = CollageRenderer.missingSourceURLs(in: snapshot, scope: scope)
        guard missing.isEmpty else { showMissingSourceToast(missing); return }
        let payload: CollageReusableGroupPayload?
        if alsoAddBox, case .selection(let items, _) = scope {
            payload = CollageSelection(items, in: snapshot)?.reusableGroup()
        } else { payload = nil }
        exportBtn.isEnabled = false
        DispatchQueue.global(qos: .userInitiated).async {
            let cg = CollageRenderer.renderFinalCGImage(state: snapshot, highResScale: resScale,
                                                       scope: scope, targetSize: target)
            var ok = false
            if let cg {
                ok = CollageRenderer.write(cgImage: cg, to: dst, format: fmt)
            }
            DispatchQueue.main.async {
                self.exportBtn.isEnabled = true
                if ok, let cg {
                    if let copyScale { CollageCopyScale.current = copyScale }
                    CollageDestinations.remember(dst)
                    if alsoAddBox {
                        guard CollageOutputStore.shared.save(cgImage: cg, preferredName: dst.deletingPathExtension().lastPathComponent, reusableGroup: payload) != nil else {
                            self.showToast(L10n.f("collage.toast.exported", "已导出 %@（%d×%d）", dst.lastPathComponent, cg.width, cg.height) + " · " +
                                L10n.t("collage.outputs.writeError", "无法更新成品盒，请检查磁盘空间与权限"))
                            return
                        }
                        self.trayDock.switchTab(.outputBox)
                    }
                    if effInfo.wasCapped {
                        self.showToast(L10n.f("collage.toast.exportedCapped", "已导出 %@（%d×%d，超长已等比适配）", dst.lastPathComponent, cg.width, cg.height))
                    } else {
                        self.showToast(L10n.f("collage.toast.exported", "已导出 %@（%d×%d）", dst.lastPathComponent, cg.width, cg.height))
                    }
                } else {
                    self.showRenderError(snapshot, scope: scope)
                }
            }
        }
    }


    // MARK: - 剪贴板、颜色和导出位置
    @discardableResult
    func pasteImages(from board: NSPasteboard, directory: URL = CollagePaste.directory) -> Bool {
        // 快速 ⌘C → ⌘V 不能粘出上一次的图片。
        if let pendingCopy, pendingCopy.name == board.name, pendingCopy.change == board.changeCount {
            pendingPaste = directory
            return true
        }
        var fallback = false
        if state.mode == .freeform, let copy = localCopy, copy.matches(board) {
            if CollageRenderer.missingSourceURLs(for: copy.selection.items).isEmpty {
                var next = state
                let curPage = pages.currentID
                let prevOnPage = copy.pastesByPage[curPage] ?? 0
                let inPlace = (curPage != copy.sourcePageID && prevOnPage == 0)
                let pasteIdx = (curPage == copy.sourcePageID) ? copy.pastes : max(0, prevOnPage - 1)
                selectedIDs = copy.selection.paste(into: &next, index: pasteIdx, inPlace: inPlace)
                localCopy?.pastes += 1
                localCopy?.pastesByPage[curPage] = prevOnPage + 1
                editingGroupID = nil
                commitState(next, actionName: L10n.t("menu.paste", "粘贴"), photosMutated: true)
                return true
            }
            fallback = true
        }
        do {
            let urls = try CollagePaste.images(from: board, directory: directory)
            guard !urls.isEmpty else {
                showToast(L10n.t("collage.edit.noImage", "请复制照片文件，或在网页上右键选“复制图片”再粘贴。"))
                return false
            }
            trayDock.switchTab(.photoBox)
            canvasDidDropFiles(urls, outputEntryID: nil, at: nil, insertIndex: nil, canvasNormalizedPoint: nil)
            if fallback { showToast(L10n.t("collage.flow.fallback", "原片不可用，已粘贴为一张图片")) }
            return true
        } catch {
            showToast(error.localizedDescription)
            return false
        }
    }

    private func applyBackground(_ background: CollageBackground, choseColor: Bool = false) {
        guard background != state.background || (choseColor && state.choseSolidColor != true) else { return }
        var next = state
        if choseColor { next.choseSolidColor = true }
        if case .solid(let hex) = state.background { next.underlyingSolidHex = hex }
        if case .solid = background { next.underlyingSolidHex = nil }
        next.background = background
        if case .image = background {
            next.retainedBackgroundAspect = nil
            if next.canvasPreset == .followBackground { reflowAllParameterizedGroups(in: &next) }
        } else if case .image(let url) = state.background, state.canvasPreset == .followBackground {
            // 移除或改用纸纹时只保留原比例，不再依赖本地文件，也不重排已有图层。
            next.retainedBackgroundAspect = CollageRenderer.imageAspect(for: url)
        }
        commitState(next, actionName: L10n.t("collage.undo.bg", "更改画布底图"))
    }

    private func removeBackground() {
        guard state.background.canRemove else { return }
        applyBackground(.solid(state.underlyingSolidHex ?? "#FFFFFF"))
    }

    private func toggleBackground(_ background: CollageBackground) {
        if background == state.background { removeBackground() }
        else { applyBackground(background) }
    }

    func chooseSolid(_ value: String) {
        guard let hex = CollagePalette.normalized(value) else {
            showToast(L10n.t("collage.edit.badHex", "请输入有效色值，例如 #AABBCC"))
            return
        }
        CollagePalette.remember(hex)
        applyBackground(.solid(hex), choseColor: true)
        CollageColorPanelBridge.shared.syncPanelColorIfActive(bgColorSessionID, color: CollageColorHex.color(hex))
    }

    func makeDestinationPicker(_ panel: NSSavePanel, source: URL?, last: URL?) -> NSPopUpButton {
        let jump = CollageFolderButton(frame: .zero, pullsDown: true)
        jump.panel = panel
        jump.addItem(withTitle: L10n.t("collage.edit.location", "快速定位文件夹"))
        jump.controlSize = .small
        jump.widthAnchor.constraint(lessThanOrEqualToConstant: 402).isActive = true
        if let source {
            jump.addFolder(L10n.t("collage.edit.source", "源文件夹") + " · " + source.lastPathComponent, url: source)
        }
        if let last, last.path != source?.path {
            jump.addFolder(L10n.t("collage.edit.last", "上次导出") + " · " + last.lastPathComponent, url: last)
        }
        if let source {
            // 项目/选图 RAW → 项目/精修 与 项目/选图 RAW/成片 均可直达。只读一层，不在主线程遍历。
            DispatchQueue.global(qos: .utility).async { [weak jump] in
                let siblings = CollageDestinations.siblings(of: source).filter { $0.path != last?.path }
                let children = CollageDestinations.children(source).filter { $0.path != last?.path }
                DispatchQueue.main.async { [weak jump] in
                    guard let jump else { return }
                    jump.addSection(L10n.t("collage.edit.siblings", "同级文件夹"), parent: source.deletingLastPathComponent(), folders: siblings)
                    jump.addSection(L10n.t("collage.edit.children", "子文件夹"), parent: source, folders: children)
                }
            }
        }
        return jump
    }

    // MARK: - 可编辑文字与单张/多张效果
    private(set) weak var inlineText: CollageTextEditor?
    let textSession = CollageTextEditSession()

    func beginNewCaption() {
        guard state.mode == .freeform else { return }
        selectFreeformItems(ids: [])
        clearStack(rightStack)
        addCaptionInspector(nil, width: 242)
        focusCaption()
    }

    private func focusCaption() {
        guard let editor = inlineText else { return }
        window?.layoutIfNeeded()
        editor.scrollToVisible(editor.bounds)
        window?.makeFirstResponder(editor.input)
        editor.input.selectAll(nil)
    }

    func canvasEditText(_ itemID: UUID) {
        guard state.mode == .freeform,
              let item = state.freeformItems.first(where: { $0.id == itemID }),
              item.textLayer != nil, !item.isLocked else { return }
        if inlineText?.itemID != itemID {
            selectFreeformItems(ids: [itemID], editingGroup: item.groupID)
        }
        openCanvasTextEditor(itemID)
    }

    private func addCaptionInspector(_ item: CollageItem?, width: CGFloat) {
        let editor = CollageTextEditor(item?.textLayer, width: width)
        editor.itemID = item?.id
        inlineText = editor
        if textSession.baseline == nil { textSession.baseline = (item?.id, undoCount); textSession.lastKey = nil }
        editor.onChange = { [weak self, weak editor] value in
            guard let self, let editor, editor === self.inlineText, editor.window != nil || editor.overlayView != nil else { return }
            self.applyTextLayer(value, replacing: editor.itemID, live: editor)
        }
        editor.onPreview = { [weak self, weak editor] value in
            guard let self, let editor, editor === self.inlineText else { return }
            self.previewTextLayer(value, replacing: editor.itemID)
        }
        editor.onBreakCoalescing = { [weak self] in self?.textSession.lastKey = nil }
        editor.onUndoRequest = { [weak self] in self?.performUndo() }
        editor.onRedoRequest = { [weak self] in self?.performRedo() }
        editor.onFinish = { [weak self, weak editor] accepted in
            guard let self, let editor, editor === self.inlineText else { return }
            self.window?.makeFirstResponder(self.canvasView)
            if accepted {
                self.closeCanvasTextEditor(refocusCanvas: false)
                self.textSession.baseline = nil
                self.selectFreeformItems(ids: [])
            } else {
                self.cancelTextEditing(deselect: true)
            }
        }
        rebindTextOverlay(to: editor, itemID: item?.id)
        rightStack.addArrangedSubview(sectionHeader(item == nil ? L10n.t("collage.edit.textAdd", "添加文字…")
                                                               : L10n.t("collage.edit.textEdit", "编辑文字…")))
        rightStack.addArrangedSubview(editor)
    }

    private var textPreviewBaseState: CollageDocumentState?

    /// 字体/字形/字号菜单悬停实时预览：不修改撤销栈与草稿，直接刷新画布（含菜单追踪模式立即重绘）。
    func previewTextLayer(_ text: CollageTextLayer?, replacing id: UUID?) {
        guard state.mode == .freeform else { return }
        guard let text else {
            if textPreviewBaseState != nil {
                textPreviewBaseState = nil
                canvasView.state = state
                canvasView.displayIfNeeded()
                CATransaction.flush()
                layoutTextOverlay()
            }
            return
        }
        guard !text.text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty, let id else { return }
        if textPreviewBaseState == nil { textPreviewBaseState = state }
        guard var next = textPreviewBaseState,
              let index = next.freeformItems.firstIndex(where: { $0.id == id && $0.textLayer != nil && !$0.isLocked }) else { return }
        let natural = text.naturalSize
        let canvas = CollageRenderer.canvasPixelSize(for: next)
        var item = next.freeformItems[index]
        let oldFrame = item.frame
        let center = CGPoint(x: item.frame.midX, y: item.frame.midY)
        let old = item.textLayer?.naturalSize ?? natural
        let scale = item.frame.width * canvas.width / max(1, old.width)
        let width = natural.width == old.width ? item.frame.width : scale * natural.width / canvas.width
        let height = scale * natural.height / canvas.height
        var centerX = center.x
        var centerY = center.y
        if text.vertical {
            if natural.width != old.width { centerX = oldFrame.maxX - width / 2 }
            if natural.height != old.height {
                switch text.alignment {
                case 0: centerY = oldFrame.minY + height / 2
                case 2: centerY = oldFrame.maxY - height / 2
                default: break
                }
            }
        } else if natural.width != old.width {
            switch text.alignment {
            case 0: centerX = oldFrame.minX + width / 2
            case 2: centerX = oldFrame.maxX - width / 2
            default: break
            }
        }
        let fit = min(1, 0.95 / max(0.001, height))
        item.frame = CGRect(x: centerX - width * fit / 2, y: centerY - height * fit / 2,
                            width: width * fit, height: height * fit)
        item.textLayer = text
        item.imageAspect = natural.width / natural.height
        next.freeformItems[index] = item
        canvasView.state = next
        canvasView.displayIfNeeded()
        CATransaction.flush()
        layoutTextOverlay()
    }

    func applyTextLayer(_ text: CollageTextLayer, replacing id: UUID? = nil, live: CollageTextEditor? = nil) {
        textPreviewBaseState = nil
        guard state.mode == .freeform, !text.text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else { return }
        var next = state
        let natural = text.naturalSize
        let canvas = CollageRenderer.canvasPixelSize(for: state)
        let index: Int
        if let id {
            guard let i = next.freeformItems.firstIndex(where: { $0.id == id && $0.textLayer != nil && !$0.isLocked }) else { return }
            index = i
        } else {
            let url = URL(string: "flipic-text://local/" + UUID().uuidString)!
            next.freeformItems.append(CollageItem(url: url, frame: CGRect(x: 0.12, y: 0.45, width: 0.76, height: 0.10)))
            index = next.freeformItems.count - 1
            editingGroupID = nil
        }
        var item = next.freeformItems[index]
        let oldFrame = item.frame
        let center = CGPoint(x: item.frame.midX, y: item.frame.midY)
        var width: CGFloat, height: CGFloat
        var centerX = center.x
        var centerY = center.y
        if id == nil {
            width = min(0.84, natural.width / canvas.width)
            height = width * canvas.width / canvas.height * natural.height / natural.width
        } else {
            // 保持文字在画布上的显示比例：自动宽度的框随文字变宽，固定宽度的框宽度不变。
            let old = item.textLayer?.naturalSize ?? natural
            let scale = item.frame.width * canvas.width / max(1, old.width)
            width = natural.width == old.width ? item.frame.width : scale * natural.width / canvas.width
            height = scale * natural.height / canvas.height
            if text.vertical {
                // 竖排：列向左增减，右边缘不动；列高变化按顶/中/底对齐锚定。
                if natural.width != old.width { centerX = oldFrame.maxX - width / 2 }
                if natural.height != old.height {
                    switch text.alignment {
                    case 0: centerY = oldFrame.minY + height / 2
                    case 2: centerY = oldFrame.maxY - height / 2
                    default: break
                    }
                }
            } else if natural.width != old.width {
                switch text.alignment {
                case 0: centerX = oldFrame.minX + width / 2
                case 2: centerX = oldFrame.maxX - width / 2
                default: break
                }
            }
        }
        let fit = min(1, 0.95 / max(0.001, height))
        item.frame = CGRect(x: centerX - width * fit / 2, y: centerY - height * fit / 2,
                            width: width * fit, height: height * fit)
        item.textLayer = text
        item.imageAspect = natural.width / natural.height
        item.aspectLock = .original
        next.freeformItems[index] = item
        selectedIDs = [item.id]
        selectedIndex = index
        if let live {
            // 连续的输入、拖数值合并成一步撤销；换一种操作就是新的一步，保持输入焦点及光标。
            guard state != next else { return }
            let key = live.undoKey
            if !textSession.shouldCoalesce(key: key, undoCount: undoStack.count) {
                undoStack.append(state)
                if undoStack.count > 60 { undoStack.removeFirst() }
                redoStack.removeAll()
            }
            textSession.note(key: key, undoCount: undoStack.count)
            live.changed = true
            if id == nil, textSession.baseline?.itemID == nil { textSession.baseline = (item.id, textSession.baseline?.undoCount ?? undoStack.count - 1) }
            live.itemID = item.id
            state = next
            canvasView.state = state
            canvasView.selectedIDs = selectedIDs
            canvasView.selectedIndex = index
            refreshTopBar()
            trayDock.updateSelectionCount(canvasSelectionCount)
            checkpoint()
        } else {
            commitState(next, actionName: L10n.t("collage.edit.textEdit", "编辑文字…"))
        }
        layoutTextOverlay()
    }

    private func addPhotoEffects(items: [CollageItem], width: CGFloat) {
        guard let first = items.first else { return }
        let ids = Set(items.map(\.id))
        let title = L10n.t("collage.edit.opacity", "不透明度")
        rightStack.addArrangedSubview(makeSliderRow(title: title, value: (first.opacity ?? 1) * 100,
                                                    range: 0...100, unit: "%", width: width) { [weak self] value, done in
            self?.setItemEffects(ids: ids, opacity: value / 100, commit: done)
        })
        let photos = items.filter { $0.isPhotoItem }
        if !photos.isEmpty {
            let brightTitle = L10n.t("collage.edit.brightness", "亮度")
            rightStack.addArrangedSubview(makeSliderRow(title: brightTitle, value: (photos.first?.brightness ?? 0) * 100,
                                                        range: -100...100, unit: "%", width: width) { [weak self] value, done in
                self?.setItemEffects(ids: ids, brightness: value / 100, commit: done)
            })
            let check = NSButton(checkboxWithTitle: L10n.t("collage.edit.mono", "黑白"), target: nil, action: nil)
            check.controlSize = .small
            check.allowsMixedState = photos.contains { $0.monochrome == true } && photos.contains { $0.monochrome != true }
            check.state = photos.allSatisfy { $0.monochrome == true } ? .on
                : (photos.contains { $0.monochrome == true } ? .mixed : .off)
            check.onClick { [weak self] button in
                self?.setItemEffects(ids: ids, monochrome: button.state != .off)
            }
            rightStack.addArrangedSubview(check)
            addItemFilmControls(photos: photos, ids: ids, width: width)
        }
    }

    func setItemEffects(ids: Set<UUID>, opacity: CGFloat? = nil, brightness: CGFloat? = nil, monochrome: Bool? = nil, commit: Bool = true) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        func apply(_ item: inout CollageItem) {
            if let opacity { item.opacity = min(1, max(0, opacity)) }
            if let brightness, item.isPhotoItem {
                let c = min(1, max(-1, brightness))
                item.brightness = abs(c) < 0.005 ? nil : c
            }
            if let monochrome, item.isPhotoItem { item.monochrome = monochrome }
        }
        let slots = Set(activeOrderedItems(for: state.mode, in: state).filter { ids.contains($0.id) }.map(\.sourceSlotID))
        for i in next.photoSlots.indices where slots.contains(next.photoSlots[i].slotID) {
            if let opacity { next.photoSlots[i].opacity = min(1, max(0, opacity)) }
            if let brightness {
                let c = min(1, max(-1, brightness))
                next.photoSlots[i].brightness = abs(c) < 0.005 ? nil : c
            }
            if let monochrome { next.photoSlots[i].monochrome = monochrome }
        }
        for i in next.freeformItems.indices where slots.contains(next.freeformItems[i].sourceSlotID) { apply(&next.freeformItems[i]) }
        for i in next.stripItems.indices where slots.contains(next.stripItems[i].sourceSlotID) { apply(&next.stripItems[i]) }
        for i in next.templateItems.indices {
            if var item = next.templateItems[i], slots.contains(item.sourceSlotID) {
                apply(&item)
                next.templateItems[i] = item
            }
        }
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            let actionName: String
            if monochrome != nil { actionName = L10n.t("collage.edit.mono", "黑白") }
            else if brightness != nil { actionName = L10n.t("collage.edit.brightness", "亮度") }
            else { actionName = L10n.t("collage.edit.opacity", "不透明度") }
            commitTransition(from: before, to: next, actionName: actionName)
        } else {
            state = next
            canvasView.state = next
            canvasView.needsDisplay = true
        }
    }

    /// 旋转与翻转：角度滑块（-180...180，0 / ±90 / ±180 吸附，数值框接受任意角度并折算）、左右转 90°、水平与垂直翻转。
    private func addRotateFlipControls(width: CGFloat, showAngle: Bool) {
        if showAngle, state.mode == .freeform, let sel = selectedIndex, sel < state.freeformItems.count {
            let id = state.freeformItems[sel].id
            rightStack.addArrangedSubview(makeSliderRow(title: L10n.t("collage.param.rotate", "旋转"),
                value: state.freeformItems[sel].rotationDegrees, range: -180...180, unit: "°", width: width,
                wrapsDegrees: true) { [weak self] v, done in
                self?.setRotation(ofItem: id, degrees: v, commit: done)
            })
        }
        rightStack.addArrangedSubview(makeButtonRow([
            makeMiniActionButton(CollageCanvasView.rotateTitle(turns: -1), active: false) { [weak self] in self?.canvasView.rotateSelection(quarterTurns: -1) },
            makeMiniActionButton(CollageCanvasView.rotateTitle(turns: 1), active: false) { [weak self] in self?.canvasView.rotateSelection(quarterTurns: 1) },
        ], spacing: 4, width: width))
        rightStack.addArrangedSubview(makeButtonRow([
            makeMiniActionButton(CollageCanvasView.flipTitle(.horizontal), active: false) { [weak self] in self?.canvasView.flipSelection(.horizontal) },
            makeMiniActionButton(CollageCanvasView.flipTitle(.vertical), active: false) { [weak self] in self?.canvasView.flipSelection(.vertical) },
        ], spacing: 4, width: width))
    }

    /// 滑块与数值框设角度。拖动中只预览，松手才进撤销栈；起点状态固定，反复拖动不会累积误差。
    func setRotation(ofItem id: UUID, degrees: CGFloat, commit: Bool) {
        guard state.freeformItems.contains(where: { $0.id == id }) else { return }
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        let base = sliderDragStartState ?? state
        let next = base.settingRotation(id: id, to: degrees)
        if commit {
            sliderDragStartState = nil
            commitTransition(from: base, to: next, actionName: L10n.t("collage.undo.rotate", "旋转"))
        } else {
            state = next
            canvasView.state = next
        }
    }

    private func buildTextTools(item: CollageItem, index: Int, width: CGFloat) {
        addCaptionInspector(item, width: width)
        let dup = makeMiniActionButton(L10n.t("collage.btn.dup", "复制"), active: false) { [weak self] in self?.duplicateFreeform(at: index) }
        let del = makeMiniActionButton(L10n.t("collage.btn.del", "删除"), active: false) { [weak self] in self?.canvasView.deleteSelectedItems() }
        rightStack.addArrangedSubview(NSStackView(views: [dup, del]))
        addPhotoEffects(items: [item], width: width)
        addRotateFlipControls(width: width, showAngle: true)
        let up = makeMiniActionButton(L10n.t("collage.layer.up", "上移一层"), active: false) { [weak self] in self?.moveLayer(at: index, delta: 1) }
        let down = makeMiniActionButton(L10n.t("collage.layer.down", "下移一层"), active: false) { [weak self] in self?.moveLayer(at: index, delta: -1) }
        rightStack.addArrangedSubview(NSStackView(views: [up, down]))
    }

    // MARK: - CollageCanvasViewDelegate

    func canvasDidChangeSelection(selectedIDs: Set<UUID>, singleIndex: Int?, editingGroupID: UUID?) {
        textPreviewBaseState = nil
        textSession.baseline = nil
        self.selectedIDs = selectedIDs
        self.selectedIndex = singleIndex
        self.editingGroupID = editingGroupID
        trayDock.updateSelectionCount(canvasSelectionCount)
        refreshTopBar()
        rebuildRightInspector()
    }

    func canvasDidCommitState(from before: CollageDocumentState, to after: CollageDocumentState, actionName: String) {
        let countChanged = (before.freeformItems.count != after.freeformItems.count
                            || before.templateItems.compactMap({ $0 }).count != after.templateItems.compactMap({ $0 }).count
                            || before.stripItems.count != after.stripItems.count)
        let urlsChanged: Bool = {
            switch after.mode {
            case .template: return before.templateItems.map { $0?.url } != after.templateItems.map { $0?.url }
            case .freeform: return before.freeformItems.map(\.url) != after.freeformItems.map(\.url)
            case .strip:    return before.stripItems.map(\.url) != after.stripItems.map(\.url)
            }
        }()
        commitTransition(from: before, to: after, actionName: actionName, photosMutated: countChanged || urlsChanged)
    }

    func canvasDidPreviewState(_ transientState: CollageDocumentState) {
        state = transientState
        refreshTopBar()
        refreshPositionFields()
    }

    func canvasDidDropFiles(_ urls: [URL], outputEntryID: UUID?, at targetIndex: Int?, insertIndex: Int?, canvasNormalizedPoint: CGPoint?) {
        // 1. 若拖入的是成品盒里的「可复用组合」，且当前处于自由拼且未落在单张替换目标上 → 直接无损解包为可编辑组合！
        if let oid = outputEntryID,
           let entry = CollageOutputStore.shared.entry(forID: oid),
           let groupPayload = entry.availableGroup,
           state.mode == .freeform,
           targetIndex == nil {
            unpackReusableGroup(groupPayload, at: canvasNormalizedPoint)
            return
        }

        // 2. 外部照片拖进画布的同时自动加入照片盒（跳过成品盒条目避免污染照片盒）
        let outputPaths = Set(CollageOutputStore.shared.entries.map { $0.url.path })
        let nonOutputs = urls.filter { !outputPaths.contains($0.path) }
        if !nonOutputs.isEmpty {
            appendToPhotoBox(nonOutputs)
        }
        placePhotosOnCanvas(urls, replaceIndex: targetIndex, insertIndex: insertIndex, dropNormCenter: canvasNormalizedPoint)
    }

    func canvasDidRequestReplacePhoto(at index: Int) {
        promptReplacePhoto(at: index)
    }

    func canvasDidRequestAddPhoto(forCell index: Int) {
        promptReplacePhoto(at: index)
    }

    func canvasDidToggleContentEditMode(_ editing: Bool) {
        if state.mode == .strip { refreshTopBar() }
        rebuildRightInspector()
    }

    func canvasDidRequestGroup() {
        groupSelectedItems()
    }

    func canvasDidRequestUngroup() {
        ungroupSelectedItems()
    }

    func canvasDidRequestSaveSelectionToOutputBox() {
        saveSelectionToOutputBox()
    }

    func canvasDidChangeZoom(_ zoom: CGFloat) {
        zoomReadoutBtn.title = "\(Int((zoom * 100).rounded()))%"
        fitToolbarContents()
        layoutTextOverlay()
    }

    func canvasDidRequestToast(_ message: String) {
        showToast(message)
    }

    @objc private func bgLibraryDidChange() {
        if state.mode == .freeform && activeBgTab == .local {
            rebuildLeftSidebar()
        }
    }

    @objc private func outputStoreDidChange() {
        refreshTray()
    }

    // MARK: - 轻量 UI 工厂控件

    func showToast(_ text: String, progress: Bool = false) {
        toastTimer?.invalidate()
        undoToast.hide()
        copyProgressVisible = progress
        toastLabel.stringValue = text
        toastPill.isHidden = false
        guard !progress else { return }
        toastTimer = Timer.scheduledTimer(withTimeInterval: 2.6, repeats: false) { [weak self] _ in
            self?.toastPill.isHidden = true
        }
    }

    private func makeCard(width: CGFloat) -> NSView {
        let v = NSView()
        v.wantsLayer = true
        v.layer?.cornerRadius = 8
        v.layer?.backgroundColor = NSColor(white: 0.16, alpha: 1).cgColor
        v.layer?.borderWidth = 1
        v.layer?.borderColor = NSColor(white: 1, alpha: 0.08).cgColor
        v.translatesAutoresizingMaskIntoConstraints = false
        v.widthAnchor.constraint(equalToConstant: width).isActive = true
        return v
    }

    private func makeSpacerDivider(width: CGFloat) -> NSView {
        let v = NSView()
        v.wantsLayer = true
        v.layer?.backgroundColor = NSColor(white: 1, alpha: 0.08).cgColor
        v.translatesAutoresizingMaskIntoConstraints = false
        v.widthAnchor.constraint(equalToConstant: width).isActive = true
        v.heightAnchor.constraint(equalToConstant: 1).isActive = true
        return v
    }

    func makeMiniActionButton(_ title: String, active: Bool, onTap: @escaping () -> Void) -> NSButton {
        let b = NSButton(title: title, target: nil, action: nil)
        b.bezelStyle = .rounded
        b.controlSize = .small
        b.lineBreakMode = .byTruncatingTail
        b.toolTip = title
        b.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        b.font = .systemFont(ofSize: 11.5, weight: active ? .semibold : .regular)
        if active {
            b.bezelColor = .controlAccentColor
            b.contentTintColor = .white
        }
        b.onClick { _ in onTap() }
        return b
    }

    private func makeTransparentDot(selected: Bool, tooltip: String, onTap: @escaping () -> Void) -> NSButton {
        let img = NSImage(size: NSSize(width: 22, height: 22), flipped: false) { rect in
            guard let ctx = NSGraphicsContext.current?.cgContext else { return false }
            let inner = rect.insetBy(dx: 1.5, dy: 1.5)
            ctx.saveGState()
            ctx.addPath(CGPath(ellipseIn: inner, transform: nil))
            ctx.clip()
            // 棋盘格表示透明
            let cell: CGFloat = 4.5
            for row in 0..<6 {
                for col in 0..<6 {
                    let isLight = (row + col) % 2 == 0
                    ctx.setFillColor(NSColor(white: isLight ? 0.92 : 0.68, alpha: 1).cgColor)
                    ctx.fill(CGRect(x: inner.minX + CGFloat(col) * cell,
                                    y: inner.minY + CGFloat(row) * cell,
                                    width: cell, height: cell))
                }
            }
            // 红色斜杠表示无填充/透明
            ctx.setStrokeColor(NSColor.systemRed.cgColor)
            ctx.setLineWidth(1.8)
            ctx.move(to: CGPoint(x: inner.minX + 3, y: inner.minY + 3))
            ctx.addLine(to: CGPoint(x: inner.maxX - 3, y: inner.maxY - 3))
            ctx.strokePath()
            ctx.restoreGState()
            return true
        }
        let b = NSButton(image: img, target: nil, action: nil)
        b.isBordered = false
        b.wantsLayer = true
        b.layer?.cornerRadius = 11
        b.layer?.borderWidth = selected ? 2.5 : 1.0
        b.layer?.borderColor = (selected ? NSColor.controlAccentColor : NSColor(white: 1, alpha: 0.35)).cgColor
        b.toolTip = tooltip
        b.translatesAutoresizingMaskIntoConstraints = false
        b.widthAnchor.constraint(equalToConstant: 22).isActive = true
        b.heightAnchor.constraint(equalToConstant: 22).isActive = true
        b.onClick { _ in onTap() }
        return b
    }

    func makeColorDot(hex: String, selected: Bool, tooltip: String, onTap: @escaping () -> Void) -> NSButton {
        let b = NSButton(title: "", target: nil, action: nil)
        b.isBordered = false
        b.wantsLayer = true
        b.layer?.cornerRadius = 11
        b.layer?.backgroundColor = CollageColorHex.color(hex).cgColor
        b.layer?.borderWidth = selected ? 2.5 : 1.0
        b.layer?.borderColor = (selected ? NSColor.controlAccentColor : NSColor(white: 1, alpha: 0.30)).cgColor
        b.toolTip = tooltip
        b.translatesAutoresizingMaskIntoConstraints = false
        b.widthAnchor.constraint(equalToConstant: 22).isActive = true
        b.heightAnchor.constraint(equalToConstant: 22).isActive = true
        b.onClick { _ in onTap() }
        return b
    }

    func makeSliderRow(
        title: String,
        value: CGFloat,
        range: ClosedRange<CGFloat>,
        unit: String,
        width: CGFloat,
        wrapsDegrees: Bool = false,
        onChange: @escaping (CGFloat, Bool) -> Void
    ) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.spacing = 3
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        let top = NSStackView()
        top.orientation = .horizontal
        top.distribution = .equalSpacing
        top.widthAnchor.constraint(equalToConstant: width).isActive = true

        var sliderRef: NSSlider?
        let vLbl = CollageNumericField(title: title, value: value, range: range, unit: unit) { v, done in
            sliderRef?.doubleValue = Double(v)
            onChange(v, done)
        }
        if wrapsDegrees { vLbl.valueNormalizer = CollageRotation.normalized }
        let tLbl = CollageScrubLabel(title: title, field: vLbl)
        tLbl.font = .systemFont(ofSize: 11.5)
        tLbl.textColor = .labelColor
        tLbl.lineBreakMode = .byTruncatingTail
        tLbl.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        tLbl.toolTip = title
        top.addArrangedSubview(tLbl)
        top.addArrangedSubview(vLbl)

        let slider = NSSlider(value: Double(value), minValue: Double(range.lowerBound), maxValue: Double(range.upperBound), target: nil, action: nil)
        slider.controlSize = .small
        slider.isContinuous = true
        slider.translatesAutoresizingMaskIntoConstraints = false
        slider.widthAnchor.constraint(equalToConstant: width).isActive = true
        slider.setAccessibilityLabel(title)
        sliderRef = slider
        slider.onSlide { sl in
            var v = CGFloat(sl.doubleValue)
            if wrapsDegrees {
                v = CollageRotation.detent(v)
                sl.doubleValue = Double(v)
            }
            vLbl.displayValue(v)
            let ended = ![NSEvent.EventType.leftMouseDown, .leftMouseDragged].contains(NSApp.currentEvent?.type ?? .leftMouseUp)
            onChange(v, ended)
        }

        wrap.addArrangedSubview(top)
        wrap.addArrangedSubview(slider)
        return wrap
    }

    private func makePaperCard(style: CollagePaperStyle, active: Bool, width: CGFloat) -> NSView {
        let tex = style.usesLayeredTexture ? nil :
            CollageBackgrounds.legacyPaperTexture(style: style, size: CGSize(width: 220, height: 110))
        let card = CollageBackdropCardView(
            title: style.title,
            active: active,
            size: NSSize(width: width, height: 52),
            fill: tex.map { .image($0) } ?? .solid(CollageColorHex.color(style.baseHex))
        ) { [weak self] in
            self?.toggleBackground(.paper(style))
        }
        if style.usesLayeredTexture {
            CollagePaperSurface.prepare(style) { [weak card] surface in
                if let surface { card?.updatePaper(surface) }
            }
        }
        return card
    }

    private func makeGradientCard(_ g: CollageBackgrounds.GradientPreset, active: Bool, width: CGFloat) -> NSView {
        return CollageBackdropCardView(
            title: g.name,
            active: active,
            size: NSSize(width: width, height: 48),
            fill: .gradient(CollageColorHex.color(g.startHex), CollageColorHex.color(g.endHex))
        ) { [weak self] in
            self?.toggleBackground(.gradient(g.startHex, g.endHex, g.angleDeg))
        }
    }

    @objc private func removeLibraryImage(_ sender: NSMenuItem) {
        if let url = sender.representedObject as? URL { CollageBackgroundLibrary.shared.removeImage(url) }
    }

    @objc private func unmountBackgroundFolder(_ sender: NSMenuItem) {
        if let url = sender.representedObject as? URL { CollageBackgroundLibrary.shared.removeFolder(url) }
    }

    @objc private func confirmClearLibrary() {
        guard let window else { return }
        let alert = NSAlert()
        alert.messageText = L10n.t("collage.library.clear", "清空底图库…")
        alert.informativeText = L10n.t("collage.library.note", "仅从底图库移除，不删除原文件，也不改变当前画布。")
        alert.addButton(withTitle: L10n.t("alert.cancel", "取消"))
        alert.addButton(withTitle: L10n.t("collage.library.clear", "清空底图库…"))
        alert.beginSheetModal(for: window) { response in
            if response == .alertSecondButtonReturn { CollageBackgroundLibrary.shared.removeAllCustom() }
        }
    }

    private func makeLocalBgCard(url: URL, active: Bool, size: CGFloat) -> NSView {
        let card = CollageBackdropCardView(
            title: nil,
            active: active,
            size: NSSize(width: size, height: size * 1.25),
            fill: .solid(NSColor(white: 0.18, alpha: 1))
        ) { [weak self] in
            self?.toggleBackground(.image(url))
        }
        let title = L10n.t("collage.library.remove", "从底图库移除")
        let menu = NSMenu()
        let remove = NSMenuItem(title: title, action: #selector(removeLibraryImage(_:)), keyEquivalent: "")
        remove.target = self
        remove.representedObject = url
        menu.addItem(remove)
        card.menu = menu
        let button = NSButton(title: "−", target: nil, action: nil)
        if let icon = NSImage(systemSymbolName: "minus.circle.fill", accessibilityDescription: title) {
            button.image = icon
            button.imagePosition = .imageOnly
        }
        button.setAccessibilityLabel(title)
        button.isBordered = false
        button.identifier = .init("collage.library.remove")
        button.toolTip = title + " · " + L10n.t("collage.library.note", "仅从底图库移除，不删除原文件，也不改变当前画布。")
        button.contentTintColor = .white
        button.wantsLayer = true
        button.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.62).cgColor
        button.layer?.cornerRadius = 9
        button.translatesAutoresizingMaskIntoConstraints = false
        button.onClick { _ in CollageBackgroundLibrary.shared.removeImage(url) }
        card.addSubview(button)
        NSLayoutConstraint.activate([
            button.topAnchor.constraint(equalTo: card.topAnchor, constant: 3),
            button.leadingAnchor.constraint(equalTo: card.leadingAnchor, constant: 3),
            button.widthAnchor.constraint(equalToConstant: 18), button.heightAnchor.constraint(equalToConstant: 18)
        ])
        card.setAccessibilityLabel(url.lastPathComponent)
        if !active { card.toolTip = url.lastPathComponent }
        if let image = CollageRenderer.cachedThumbnail(for: url) {
            card.updateImage(image)
        } else {
            DispatchQueue.global(qos: .userInitiated).async { [weak card] in
                guard let image = CollageRenderer.loadCGImage(url: url, maxPixel: 200, useCache: true) else { return }
                DispatchQueue.main.async { card?.updateImage(image) }
            }
        }
        return card
    }
}

// MARK: - 纸纹 / 渐变 / 本地底图缩略图卡片（直接 CoreGraphics 绘制，不依赖 NSButton 底层覆盖）

private final class CollageBackdropCardView: NSView {
    enum Fill {
        case solid(NSColor)
        case gradient(NSColor, NSColor)
        case image(CGImage)
        case paper(CollagePaperSurface)
    }

    private var fill: Fill
    private let title: String?
    private let active: Bool
    private let onTap: () -> Void

    init(title: String?, active: Bool, size: NSSize, fill: Fill, onTap: @escaping () -> Void) {
        self.title = title
        self.active = active
        self.fill = fill
        self.onTap = onTap
        super.init(frame: NSRect(origin: .zero, size: size))
        toolTip = active ? L10n.t("collage.bg.remove", "移除底图") : title
        setAccessibilityElement(true)
        setAccessibilityRole(.button)
        setAccessibilityLabel(title)
        setAccessibilityHelp(toolTip)
        wantsLayer = true
        layer?.cornerRadius = 7
        layer?.masksToBounds = true
        layer?.borderWidth = active ? 2.2 : 1.0
        layer?.borderColor = (active ? NSColor.controlAccentColor : NSColor(white: 1, alpha: 0.16)).cgColor
        translatesAutoresizingMaskIntoConstraints = false
        widthAnchor.constraint(equalToConstant: size.width).isActive = true
        heightAnchor.constraint(equalToConstant: size.height).isActive = true
    }

    required init?(coder: NSCoder) { fatalError() }

    func updateImage(_ cg: CGImage) {
        fill = .image(cg)
        needsDisplay = true
    }

    func updatePaper(_ surface: CollagePaperSurface) {
        fill = .paper(surface)
        needsDisplay = true
    }

    override func accessibilityPerformPress() -> Bool {
        onTap()
        return true
    }

    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }

    override func draw(_ dirtyRect: NSRect) {
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        switch fill {
        case .solid(let c):
            ctx.setFillColor(c.cgColor)
            ctx.fill(bounds)
        case .paper(let surface):
            surface.draw(in: ctx, rect: bounds, swatch: true)
        case .gradient(let c1, let c2):
            let cs = CGColorSpace(name: CGColorSpace.sRGB)!
            if let g = CGGradient(colorsSpace: cs, colors: [c1.cgColor, c2.cgColor] as CFArray, locations: [0, 1]) {
                ctx.drawLinearGradient(g, start: CGPoint(x: 0, y: bounds.maxY), end: CGPoint(x: bounds.maxX, y: 0), options: [])
            }
        case .image(let cg):
            let pl = CollageCropMath.placement(
                imageSize: CGSize(width: cg.width, height: cg.height),
                in: bounds, fitMode: .fill, contentScale: 1.0, contentOffset: .zero
            )
            ctx.interpolationQuality = .high
            ctx.draw(cg, in: pl.drawRect)
        }

        if active {
            let center = CGPoint(x: bounds.maxX - 12, y: bounds.maxY - 12)
            ctx.saveGState()
            ctx.setFillColor(NSColor.controlAccentColor.cgColor)
            ctx.fillEllipse(in: CGRect(x: center.x - 7, y: center.y - 7, width: 14, height: 14))
            ctx.setStrokeColor(NSColor.white.cgColor)
            ctx.setLineCap(.round)
            ctx.setLineJoin(.round)
            ctx.setLineWidth(1.6)
            ctx.move(to: CGPoint(x: center.x - 3, y: center.y))
            ctx.addLine(to: CGPoint(x: center.x - 1, y: center.y - 2))
            ctx.addLine(to: CGPoint(x: center.x + 3, y: center.y + 2.5))
            ctx.strokePath()
            ctx.restoreGState()
        }

        if let title {
            let strip = CGRect(x: 0, y: 0, width: bounds.width, height: 18)
            ctx.setFillColor(NSColor(white: 0, alpha: 0.56).cgColor)
            ctx.fill(strip)
            let para = NSMutableParagraphStyle()
            para.alignment = .center
            para.lineBreakMode = .byTruncatingTail
            let attrs: [NSAttributedString.Key: Any] = [
                .font: NSFont.systemFont(ofSize: 10.5, weight: .semibold),
                .foregroundColor: NSColor.white,
                .paragraphStyle: para,
            ]
            (title as NSString).draw(in: CGRect(x: 3, y: 2, width: bounds.width - 6, height: 14), withAttributes: attrs)
        }
    }

    override func mouseUp(with event: NSEvent) {
        let pt = convert(event.locationInWindow, from: nil)
        if bounds.contains(pt) { onTap() }
    }
}

// MARK: - 矢量缩略图模板卡片

private final class CollageTemplateCardView: NSView {
    private let spec: CollageTemplateSpec
    private let active: Bool
    private let showProBadge: Bool
    private let onTap: () -> Void

    init(spec: CollageTemplateSpec, active: Bool, showProBadge: Bool, width: CGFloat, onTap: @escaping () -> Void) {
        self.spec = spec
        self.active = active
        self.showProBadge = showProBadge
        self.onTap = onTap
        super.init(frame: NSRect(x: 0, y: 0, width: width, height: 64))
        wantsLayer = true
        layer?.cornerRadius = 7
        layer?.backgroundColor = (active ? NSColor.controlAccentColor.withAlphaComponent(0.22) : NSColor(white: 0.16, alpha: 1)).cgColor
        layer?.borderWidth = active ? 1.8 : 1.0
        layer?.borderColor = (active ? NSColor.controlAccentColor : NSColor(white: 1, alpha: 0.08)).cgColor
        translatesAutoresizingMaskIntoConstraints = false
        widthAnchor.constraint(equalToConstant: width).isActive = true
        heightAnchor.constraint(equalToConstant: 64).isActive = true
        toolTip = spec.name
    }

    required init?(coder: NSCoder) { fatalError() }

    override func draw(_ dirtyRect: NSRect) {
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        let iconW: CGFloat = 34
        let iconH: CGFloat = 34
        let ix = (bounds.width - iconW) * 0.5
        let iy = bounds.height - iconH - 8
        let box = CGRect(x: ix, y: iy, width: iconW, height: iconH)
        let fillCol = (active ? NSColor.controlAccentColor : NSColor(white: 0.72, alpha: 0.78)).cgColor

        let rects = CollageTemplates.resolvedCellRects(for: spec, in: CGRect(origin: .zero, size: box.size),
                                                       marginH: 0, marginV: 0, spacingH: 1.8, spacingV: 1.8)
        for r in rects {
            let cgR = CGRect(x: box.minX + r.minX, y: box.maxY - r.maxY, width: max(2, r.width), height: max(2, r.height))
            let p = CGPath(roundedRect: cgR, cornerWidth: 2, cornerHeight: 2, transform: nil)
            ctx.setFillColor(fillCol)
            ctx.addPath(p)
            ctx.fillPath()
        }

        let para = NSMutableParagraphStyle()
        para.alignment = .center
        para.lineBreakMode = .byTruncatingTail
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.systemFont(ofSize: 10.5, weight: active ? .semibold : .regular),
            .foregroundColor: active ? NSColor.white : NSColor.secondaryLabelColor,
            .paragraphStyle: para,
        ]
        (spec.name as NSString).draw(in: CGRect(x: 4, y: 4, width: bounds.width - 8, height: 14), withAttributes: attrs)

        if showProBadge {
            let badge: NSString = "PRO"
            let bAttrs: [NSAttributedString.Key: Any] = [
                .font: NSFont.systemFont(ofSize: 8.5, weight: .bold),
                .foregroundColor: NSColor.systemOrange,
            ]
            badge.draw(at: NSPoint(x: bounds.width - 25, y: bounds.height - 13), withAttributes: bAttrs)
        }
    }

    override func mouseUp(with event: NSEvent) {
        let pt = convert(event.locationInWindow, from: nil)
        if bounds.contains(pt) { onTap() }
    }
}

private final class FlippedClipContentView: NSView {
    override var isFlipped: Bool { true }
}

// MARK: - 轻量 Closure 辅助（无循环引用）

private var closureActionKey: UInt8 = 0

private final class ClosureSleeve: NSObject {
    let block: (AnyObject) -> Void
    init(_ block: @escaping (AnyObject) -> Void) { self.block = block }
    @objc func invoke(_ sender: AnyObject) { block(sender) }
}

private extension NSControl {
    func bindClosure(_ block: @escaping (AnyObject) -> Void) {
        let sleeve = ClosureSleeve(block)
        objc_setAssociatedObject(self, &closureActionKey, sleeve, .OBJC_ASSOCIATION_RETAIN_NONATOMIC)
        target = sleeve
        action = #selector(ClosureSleeve.invoke(_:))
    }
}

extension NSButton {
    func onClick(_ block: @escaping (NSButton) -> Void) {
        bindClosure { if let b = $0 as? NSButton { block(b) } }
    }
}

private extension NSSlider {
    func onSlide(_ block: @escaping (NSSlider) -> Void) {
        bindClosure { if let s = $0 as? NSSlider { block(s) } }
    }
}

private extension NSSegmentedControl {
    func onSegment(_ block: @escaping (NSSegmentedControl) -> Void) {
        bindClosure { if let s = $0 as? NSSegmentedControl { block(s) } }
    }
}

private extension NSColorWell {
    func onColor(_ block: @escaping (NSColorWell) -> Void) {
        bindClosure { if let w = $0 as? NSColorWell { block(w) } }
    }
}

/// 拼图工作台专用窗口：在主菜单抢占前优先分发 ⌘A / ⌘0 / ⌘+ / ⌘- / ⌘G / ⇧⌘G / ⌘Z 快捷键
private final class CollageWindow: NSWindow {
    weak var collageController: CollageWindowController?

    override func sendEvent(_ event: NSEvent) {
        // 无 ⌘ 的按键也可能直接进入首响应者。文字编辑和弹窗仍交给系统。
        if CollageWindowController.isControlPaste(event) || CollageWindowController.isControlCopy(event),
           collageController?.handleWindowKeyEquivalent(event) == true { return }
        super.sendEvent(event)
    }

    override func performKeyEquivalent(with event: NSEvent) -> Bool {
        if let ctrl = collageController, ctrl.handleWindowKeyEquivalent(event) {
            return true
        }
        return super.performKeyEquivalent(with: event)
    }
}

private final class CollageFolderButton: NSPopUpButton {
    weak var panel: NSSavePanel?

    func addSection(_ label: String, parent: URL, folders: [URL]) {
        guard !folders.isEmpty else { return }
        menu?.addItem(.separator())
        let heading = NSMenuItem(title: label + " · " + parent.lastPathComponent, action: nil, keyEquivalent: "")
        heading.isEnabled = false
        heading.toolTip = parent.path
        menu?.addItem(heading)
        for folder in folders {
            addFolder("↳ " + folder.lastPathComponent, url: folder)
        }
    }

    func addFolder(_ label: String, url: URL) {
        let row = NSMenuItem(title: label, action: #selector(jump(_:)), keyEquivalent: "")
        row.target = self
        row.representedObject = url
        row.toolTip = url.path
        menu?.addItem(row)
    }

    @objc private func jump(_ sender: NSMenuItem) {
        guard let folder = sender.representedObject as? URL else { return }
        panel?.directoryURL = folder
    }
}


// MARK: - 照片盒、成品盒的删除：可撤销

extension CollageWindowController {
    /// 照片盒整体换成这个顺序（撤销、重做、删除共用）。只改引用列表，不碰任何照片文件。
    func setPhotoBox(_ urls: [URL]) {
        photoBoxURLs = urls
        photoBoxPaths = Set(urls.map(\.path))
        checkpoint()
        refreshTray()
    }

    func refreshTrayAfterOutputChange() { refreshTray() }

    /// 照片盒、成品盒的步骤不走 refreshAllUI，工具栏的撤销、重做按钮要单独刷新。
    var isUndoButtonEnabled: Bool { undoBtn.isEnabled }
    func refreshUndoButtons() {
        undoBtn.isEnabled = pages.canUndo
        redoBtn.isEnabled = pages.canRedo
    }

    func showUndoToast(_ text: String, undo: @escaping () -> Void) {
        toastTimer?.invalidate()
        toastPill.isHidden = true
        copyProgressVisible = false
        undoToast.show(text, action: undo)
    }

    private func showTrayUndoToast(_ text: String, step: CollageTrayStep) {
        showUndoToast(text) { [weak self] in self?.pages.undoTray(stepID: step.id) }
    }

    /// 从照片盒移除一张或多张。进撤销时间线，提示条上也有「撤销」。
    func removeFromPhotoBox(_ urls: [URL]) {
        let gone = Set(urls.map(\.path))
        let after = photoBoxURLs.filter { !gone.contains($0.path) }
        let removed = photoBoxURLs.count - after.count
        guard removed > 0 else { return }
        let name = removed == 1 ? L10n.t("collage.undo.removePhoto", "移除照片")
                                : L10n.t("collage.undo.removePhotos", "移除所选照片")
        let step = CollageTrayStep(name: name, kind: .photoBox(before: photoBoxURLs, after: after))
        setPhotoBox(after)
        pages.recordTray(step)
        showTrayUndoToast(L10n.f("collage.toast.removedPhotos", "已从照片盒移除 %d 张", removed), step: step)
    }

    func clearPhotoBox() {
        guard !photoBoxURLs.isEmpty else { return }
        trayDock.cancelSourceImport()
        let count = photoBoxURLs.count
        let step = CollageTrayStep(name: L10n.t("collage.undo.clearPhotoBox", "清空照片盒"),
                                   kind: .photoBox(before: photoBoxURLs, after: []))
        setPhotoBox([])
        pages.recordTray(step)
        showTrayUndoToast(L10n.f("collage.toast.clearedPhotoBox", "已清空照片盒（%d 张）", count), step: step)
    }

    /// 从成品盒移除。文件进成品盒的 `.Trash`，30 天内可以撤销回来。
    func removeFromOutputBox(_ ids: [UUID], clearing: Bool = false) {
        guard !ids.isEmpty else { return }
        guard let moved = CollageOutputStore.shared.moveToTrash(ids: Set(ids), keepingInUsePaths: allProtectedFilePaths()) else {
            showToast(L10n.t("collage.outputs.writeError", "无法更新成品盒，请检查磁盘空间与权限"))
            return
        }
        refreshTray()
        guard !moved.isEmpty else { return }
        let name = clearing ? L10n.t("collage.undo.clearOutputBox", "清空成品盒")
                            : (moved.count == 1 ? L10n.t("collage.undo.removeOutput", "移除成品")
                                                : L10n.t("collage.undo.removeOutputs", "移除所选成品"))
        let step = CollageTrayStep(name: name, kind: .outputs(ids: Set(moved)))
        pages.recordTray(step)
        let text = clearing ? L10n.f("collage.toast.clearedOutputBox", "已清空成品盒（%d 个），30 天内可撤销", moved.count)
                            : L10n.f("collage.toast.removedOutputs", "已从成品盒移除 %d 个，30 天内可撤销", moved.count)
        showTrayUndoToast(text, step: step)
    }

    @objc func undo(_ sender: Any?) { performUndo() }
    @objc func redo(_ sender: Any?) { performRedo() }
}


// MARK: - 用模板新建可以撤销：整个文档换进换出

extension CollageWindowController {
    func captureDocument() -> CollageDocumentSnapshot {
        CollageDocumentSnapshot(timeline: pages.captureTimeline(), photoBox: photoBoxURLs, draft: draftInfo,
                                selectedIDs: selectedIDs, selectedIndex: selectedIndex)
    }

    func fitAfterDocumentSwap() { canvasView.fitCanvasToWindow() }

    /// 当前文档换成 target。trashCurrent 为 true 时，当前文档的草稿进最近删除，否则留在最近在拼。
    private func swapDocument(to target: CollageDocumentSnapshot, trashCurrent: Bool) {
        closeCanvasTextEditor(refocusCanvas: false)
        pendingPaste = nil
        _ = flushDraft()
        let leaving = draftInfo
        endDraft()
        if trashCurrent, let leaving { try? CollageDraftStore.shared?.trash(leaving.id) }
        if let info = target.draft {
            try? CollageDraftStore.shared?.restore(info.id)
            beginDraft(info)
        }
        pages.restoreTimeline(target.timeline)
        setPhotoBox(target.photoBox)
        selectedIDs = target.selectedIDs
        selectedIndex = target.selectedIndex
        refreshAllUI()
        checkpoint()
        CollageDraftBrowser.refreshIfVisible()
    }

    func undoDocumentSwap(_ swap: CollageDocumentSwap) -> Bool {
        swap.after = captureDocument()
        swapDocument(to: swap.before, trashCurrent: true)
        return true
    }

    func redoDocumentSwap(_ swap: CollageDocumentSwap) -> Bool {
        guard let after = swap.after else { return false }
        swapDocument(to: after, trashCurrent: false)
        return true
    }

    /// 用模板新建之后的提示：带「撤销」，回到新建之前的文档。
    func showDocumentUndoToast(_ text: String) {
        guard let id = lastDocumentStepID else { showToast(text); return }
        showUndoToast(text) { [weak self] in self?.pages.undoTray(stepID: id) }
    }
}

// MARK: - 1.2.0 矢量形状工具、异形相框裁剪与海报字组预设

extension CollageWindowController {
    private func isDarkCanvasBackground() -> Bool {
        switch state.background {
        case .solid(let hex):
            let c = CollageColorHex.color(hex).usingColorSpace(.sRGB) ?? .white
            let lum = 0.2126 * c.redComponent + 0.7152 * c.greenComponent + 0.0722 * c.blueComponent
            return lum < 0.45
        case .gradient(let top, let bottom, _):
            let c1 = CollageColorHex.color(top).usingColorSpace(.sRGB) ?? .white
            let c2 = CollageColorHex.color(bottom).usingColorSpace(.sRGB) ?? .white
            let l1 = 0.2126 * c1.redComponent + 0.7152 * c1.greenComponent + 0.0722 * c1.blueComponent
            let l2 = 0.2126 * c2.redComponent + 0.7152 * c2.greenComponent + 0.0722 * c2.blueComponent
            return (l1 + l2) * 0.5 < 0.45
        case .paper(let style):
            return style == .darkroom
        case .image:
            return true
        }
    }

    func addShapeToCanvas(kind: CollageShapeKind, hollow: Bool) {
        guard state.mode == .freeform else { return }
        closeCanvasTextEditor(refocusCanvas: false)
        let px = CollageRenderer.canvasPixelSize(for: state)
        let canvasAR = px.width / max(1, px.height)
        let offset = CGFloat(state.freeformItems.count % 5) * 0.025
        let center = CGPoint(x: 0.48 + offset, y: 0.48 + offset)
        var item = CollageItem.makeShapeItem(kind: kind, hollow: hollow, canvasAspect: canvasAR, center: center)
        if isDarkCanvasBackground() {
            if item.shapeLayer?.fillHex != nil { item.shapeLayer?.fillHex = "#F2EFEA" }
            item.shapeLayer?.strokeHex = "#F2EFEA"
        }
        var next = state
        next.freeformItems.append(item)
        editingGroupID = nil
        selectedIDs = [item.id]
        selectedIndex = next.freeformItems.count - 1
        commitState(next, actionName: L10n.f("collage.undo.addShape", "添加%@", kind.label))
    }

    func addPosterPreset(_ preset: CollagePosterPreset) {
        guard state.mode == .freeform else { return }
        closeCanvasTextEditor(refocusCanvas: false)
        let px = CollageRenderer.canvasPixelSize(for: state)
        let selectedPhotoURL = state.freeformItems.first(where: { selectedIDs.contains($0.id) && $0.isPhotoItem })?.url
        let sampleURL = selectedPhotoURL
            ?? state.freeformItems.first(where: \.isPhotoItem)?.url
            ?? photoBoxURLs.first
        let built = preset.buildItems(canvasPx: px, samplePhotoURL: sampleURL, isDarkBackground: isDarkCanvasBackground())
        guard !built.items.isEmpty else { return }
        var next = state
        if let group = built.group { next.freeformGroups.append(group) }
        next.freeformItems.append(contentsOf: built.items)
        editingGroupID = nil
        selectedIDs = Set(built.items.map(\.id))
        selectedIndex = built.items.count == 1 ? next.freeformItems.count - 1 : nil
        commitState(next, actionName: L10n.f("collage.undo.addPreset", "添加%@", preset.label))
    }

    func applyShapeMask(_ kind: CollageShapeKind, at idx: Int) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        var next = state
        var item = next.freeformItems[idx]
        if kind == .rectangle && !item.isShapeOnly {
            item.shapeLayer = nil
        } else if var existing = item.shapeLayer {
            existing.kind = kind
            if kind == .line && existing.strokeWidth < 1 { existing.strokeWidth = 4 }
            item.shapeLayer = existing
        } else {
            item.shapeLayer = CollageShapeLayer.defaultLayer(for: kind, hollow: false)
        }
        next.freeformItems[idx] = item
        commitState(next, actionName: L10n.t("collage.shape.maskSection", "相框形状"))
    }

    func revertPhotoToShape(at idx: Int) {
        guard state.mode == .freeform, idx < state.freeformItems.count else { return }
        var next = state
        let oldSlotID = next.freeformItems[idx].sourceSlotID
        let kind = next.freeformItems[idx].shapeLayer?.kind ?? .rectangle
        next.freeformItems[idx].url = URL(string: "\(CollageItem.shapeScheme)://local/\(UUID().uuidString)")!
        next.freeformItems[idx].contentScale = 1.0
        next.freeformItems[idx].contentOffset = .zero
        if next.freeformItems[idx].shapeLayer == nil {
            next.freeformItems[idx].shapeLayer = CollageShapeLayer.defaultLayer(for: kind, hollow: false)
        } else if next.freeformItems[idx].shapeLayer?.fillHex == nil && (next.freeformItems[idx].shapeLayer?.strokeWidth ?? 0) < 0.5 {
            next.freeformItems[idx].shapeLayer?.fillHex = "#1F1F1F"
        }
        next.photoSlots.removeAll { $0.slotID == oldSlotID }
        commitState(next, actionName: L10n.t("collage.shape.clearPhoto", "还原为空白形状"), photosMutated: true)
    }

    func buildShapeInspector(item: CollageItem, index sel: Int, width innerW: CGFloat) {
        let shape = item.shapeLayer ?? CollageShapeLayer.defaultLayer(for: .rectangle)
        let isLine = shape.kind == .line

        rightStack.addArrangedSubview(sectionHeader(L10n.t("collage.sec.selectedShape", "选中形状")))
        var topActions: [NSView] = []
        if shape.kind.canHoldPhoto {
            topActions.append(makeMiniActionButton(L10n.t("collage.shape.fillPhoto", "填入照片…"), active: false) { [weak self] in
                self?.promptReplacePhoto(at: sel)
            })
        }
        topActions.append(makeMiniActionButton(L10n.t("collage.btn.dup", "复制"), active: false) { [weak self] in
            self?.duplicateFreeform(at: sel)
        })
        rightStack.addArrangedSubview(makeButtonRow(topActions, width: innerW))

        if shape.kind.canHoldPhoto {
            let hint = NSTextField(wrappingLabelWithString: L10n.t("collage.shape.dropHint", "提示：把照片盒里的照片直接拖到此形状上，即可自动裁剪成该形状相框。"))
            hint.font = .systemFont(ofSize: 10.5)
            hint.textColor = .secondaryLabelColor
            hint.preferredMaxLayoutWidth = innerW
            rightStack.addArrangedSubview(hint)
        }

        inspectorSection("shape.kind", L10n.t("collage.shape.kindSection", "形状类型"), width: innerW) {
            let kinds = CollageShapeKind.allCases
            for r in stride(from: 0, to: kinds.count, by: 4) {
                var buttons: [NSView] = []
                for c in 0..<4 where r + c < kinds.count {
                    let k = kinds[r + c]
                    let b = makeMiniActionButton(k.label, active: shape.kind == k) { [weak self] in
                        self?.applyShapeMask(k, at: sel)
                    }
                    b.image = k.templateIcon(size: 11)
                    b.imagePosition = .imageLeading
                    b.font = .systemFont(ofSize: 10.5, weight: .medium)
                    buttons.append(b)
                }
                rightStack.addArrangedSubview(makeButtonRow(buttons, spacing: 4, width: innerW))
            }
        }

        inspectorSection("shape.look", L10n.t("collage.insp.appearance", "外观"), width: innerW) {
            // 整体不透明度（同时作用于填充与边框，0–100%）
            rightStack.addArrangedSubview(makeSliderRow(
                title: L10n.t("collage.shape.overallOpacity", "整体不透明度"),
                value: (item.opacity ?? 1) * 100,
                range: 0...100,
                unit: "%",
                width: innerW
            ) { [weak self] v, done in
                self?.updateFreeformItem(at: sel, commit: done) { $0.opacity = max(0, min(1, v / 100)) }
            })

            let quickPalette = ["#1F1F1F", "#FFFFFF", "#F4EFE6", "#D9B99B", "#8E9AAF", "#C84B31"]

            if !isLine {
                // 让 macOS 系统取色器支持调节透明度（否则拖动系统颜色面板里的不透明度滑块不会生效）
                NSColorPanel.shared.showsAlpha = true
                let effectiveFillOpacity: CGFloat = shape.fillHex == nil ? 0 : shape.fillOpacity
                var fillOpacitySliderRef: NSSlider?
                var fillOpacityFieldRef: CollageNumericField?

                // 填充颜色：使用持久取色桥接 + 原生吸管，拖动色轮实时同步形状填充与透明度
                let fillLbl = NSTextField(labelWithString: L10n.t("collage.shape.fillEnable", "填充颜色"))
                fillLbl.font = .systemFont(ofSize: 11.5)
                fillLbl.textColor = .secondaryLabelColor
                let initFillColor = shape.fillHex.map { CollageColorHex.color($0).withAlphaComponent(effectiveFillOpacity) } ?? .clear
                let fillSwatch = CollageColorSwatchButton(color: initFillColor, width: 32, height: 20)
                fillSwatch.onClick { [weak self, weak fillSwatch] _ in
                    guard let self else { return }
                    let cur: NSColor = {
                        if sel < self.state.freeformItems.count, let sl = self.state.freeformItems[sel].shapeLayer, let h = sl.fillHex {
                            return CollageColorHex.color(h).withAlphaComponent(sl.fillOpacity)
                        }
                        return initFillColor
                    }()
                    CollageColorPanelBridge.shared.open(initialColor: cur, showsAlpha: true) { [weak self, weak fillSwatch] color, isCommit in
                        guard let self else { return }
                        let srgb = color.usingColorSpace(.sRGB) ?? color
                        let alpha = max(0, min(1, srgb.alphaComponent))
                        let hex = CollageColorHex.hex(of: srgb)
                        fillSwatch?.swatchColor = srgb
                        fillOpacitySliderRef?.doubleValue = Double(alpha * 100)
                        fillOpacityFieldRef?.displayValue(alpha * 100)
                        if isCommit {
                            self.updateFreeformItem(at: sel, commit: true) {
                                $0.shapeLayer?.fillHex = alpha <= 0.005 ? nil : hex
                                $0.shapeLayer?.fillOpacity = alpha
                                if alpha <= 0.005, ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                            }
                        } else {
                            self.applyLiveShapeColor(at: sel) {
                                $0.shapeLayer?.fillHex = alpha <= 0.005 ? nil : hex
                                $0.shapeLayer?.fillOpacity = alpha
                                if alpha <= 0.005, ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                            }
                        }
                    }
                }
                let fillDropper = NSButton(
                    image: NSImage(systemSymbolName: "eyedropper.halffull", accessibilityDescription: L10n.t("collage.color.eyedropper", "吸管取色"))
                        ?? NSImage(systemSymbolName: "eyedropper", accessibilityDescription: nil)!,
                    target: nil, action: nil
                )
                fillDropper.bezelStyle = .rounded
                fillDropper.controlSize = .small
                fillDropper.refusesFirstResponder = true
                fillDropper.toolTip = L10n.t("collage.color.eyedropperTip", "从照片或屏幕任意位置吸取颜色")
                fillDropper.onClick { [weak self] _ in
                    CollageColorPanelBridge.sampleColor { color in
                        guard let self, let color else { return }
                        let hex = CollageColorHex.hex(of: color)
                        self.updateFreeformItem(at: sel, commit: true) {
                            $0.shapeLayer?.fillHex = hex
                            if ($0.shapeLayer?.fillOpacity ?? 0) <= 0.01 { $0.shapeLayer?.fillOpacity = 1.0 }
                        }
                    }
                }
                let fillHeader = NSStackView(views: [fillLbl, fillSwatch, fillDropper])
                fillHeader.alignment = .centerY
                fillHeader.spacing = 6
                rightStack.addArrangedSubview(fillHeader)

                let fillSwatches = NSStackView()
                fillSwatches.orientation = .horizontal
                fillSwatches.spacing = 6
                fillSwatches.addArrangedSubview(makeTransparentDot(
                    selected: shape.isFillVisiblyTransparent,
                    tooltip: L10n.t("collage.shape.transparent", "透明（仅留边框）")
                ) { [weak self] in
                    self?.updateFreeformItem(at: sel, commit: true) {
                        $0.shapeLayer?.fillHex = nil
                        $0.shapeLayer?.fillOpacity = 0
                        if ($0.shapeLayer?.strokeWidth ?? 0) < 1 {
                            $0.shapeLayer?.strokeWidth = 4
                        }
                    }
                })
                for hex in quickPalette {
                    let isSel = !shape.isFillVisiblyTransparent && shape.fillHex?.caseInsensitiveCompare(hex) == .orderedSame
                    fillSwatches.addArrangedSubview(makeColorDot(hex: hex, selected: isSel, tooltip: hex) { [weak self] in
                        self?.updateFreeformItem(at: sel, commit: true) {
                            $0.shapeLayer?.fillHex = hex
                            if ($0.shapeLayer?.fillOpacity ?? 0) <= 0.01 {
                                $0.shapeLayer?.fillOpacity = 1.0
                            }
                        }
                    })
                }
                rightStack.addArrangedSubview(fillSwatches)

                // 填充独立不透明度（0% 透明仅留边框，中间值半透明填充且边框保持清晰）
                let fillOpRow = makeSliderRow(
                    title: L10n.t("collage.shape.fillOpacity", "填充不透明度"),
                    value: effectiveFillOpacity * 100,
                    range: 0...100,
                    unit: "%",
                    width: innerW
                ) { [weak self] v, done in
                    let alpha = max(0, min(1, v / 100))
                    let currentFillHex = (self != nil && sel < self!.state.freeformItems.count)
                        ? self!.state.freeformItems[sel].shapeLayer?.fillHex : nil
                    let baseHex = currentFillHex ?? shape.fillHex ?? "#1F1F1F"
                    fillSwatch.swatchColor = CollageColorHex.color(baseHex).withAlphaComponent(alpha)
                    self?.updateFreeformItem(at: sel, commit: done) {
                        if alpha <= 0.005 {
                            $0.shapeLayer?.fillOpacity = 0
                            if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 {
                                $0.shapeLayer?.strokeWidth = 4
                            }
                        } else {
                            if $0.shapeLayer?.fillHex == nil { $0.shapeLayer?.fillHex = baseHex }
                            $0.shapeLayer?.fillOpacity = alpha
                        }
                    }
                }
                if let stack = fillOpRow as? NSStackView {
                    fillOpacitySliderRef = stack.arrangedSubviews.compactMap { $0 as? NSSlider }.first
                    if let topRow = stack.arrangedSubviews.first as? NSStackView {
                        fillOpacityFieldRef = topRow.arrangedSubviews.compactMap { $0 as? CollageNumericField }.first
                    }
                }
                rightStack.addArrangedSubview(fillOpRow)
            }

            // 描边 / 线条粗细、颜色、虚线
            let strokeTitle = isLine ? L10n.t("collage.shape.lineWidth", "线条粗细")
                                     : L10n.t("collage.shape.strokeWidth", "描边粗细")
            let minStroke: Double = isLine ? 1 : 0
            rightStack.addArrangedSubview(makeSliderRow(
                title: strokeTitle,
                value: Double(max(CGFloat(minStroke), shape.strokeWidth)),
                range: minStroke...48,
                unit: "px",
                width: innerW
            ) { [weak self] v, done in
                self?.updateFreeformItem(at: sel, commit: done) { $0.shapeLayer?.strokeWidth = v.rounded() }
            })

            let strokeLbl = NSTextField(labelWithString: isLine ? L10n.t("collage.shape.lineColor", "线条颜色")
                                                                : L10n.t("collage.shape.strokeColor", "描边颜色"))
            strokeLbl.font = .systemFont(ofSize: 11.5)
            strokeLbl.textColor = .secondaryLabelColor
            let initStrokeColor = CollageColorHex.color(shape.strokeHex)
            let strokeSwatch = CollageColorSwatchButton(color: initStrokeColor, width: 32, height: 20)
            strokeSwatch.onClick { [weak self, weak strokeSwatch] _ in
                guard let self else { return }
                let cur: NSColor = {
                    if sel < self.state.freeformItems.count, let sl = self.state.freeformItems[sel].shapeLayer {
                        return CollageColorHex.color(sl.strokeHex)
                    }
                    return initStrokeColor
                }()
                CollageColorPanelBridge.shared.open(initialColor: cur, showsAlpha: false) { [weak self, weak strokeSwatch] color, isCommit in
                    guard let self else { return }
                    let hex = CollageColorHex.hex(of: color)
                    strokeSwatch?.swatchColor = color
                    if isCommit {
                        self.updateFreeformItem(at: sel, commit: true) {
                            $0.shapeLayer?.strokeHex = hex
                            if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                        }
                    } else {
                        self.applyLiveShapeColor(at: sel) {
                            $0.shapeLayer?.strokeHex = hex
                            if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                        }
                    }
                }
            }
            let strokeDropper = NSButton(
                image: NSImage(systemSymbolName: "eyedropper.halffull", accessibilityDescription: L10n.t("collage.color.eyedropper", "吸管取色"))
                    ?? NSImage(systemSymbolName: "eyedropper", accessibilityDescription: nil)!,
                target: nil, action: nil
            )
            strokeDropper.bezelStyle = .rounded
            strokeDropper.controlSize = .small
            strokeDropper.refusesFirstResponder = true
            strokeDropper.toolTip = L10n.t("collage.color.eyedropperTip", "从照片或屏幕任意位置吸取颜色")
            strokeDropper.onClick { [weak self] _ in
                CollageColorPanelBridge.sampleColor { color in
                    guard let self, let color else { return }
                    let hex = CollageColorHex.hex(of: color)
                    self.updateFreeformItem(at: sel, commit: true) {
                        $0.shapeLayer?.strokeHex = hex
                        if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                    }
                }
            }
            let dashedCheck = NSButton(checkboxWithTitle: L10n.t("collage.shape.dashed", "虚线"), target: nil, action: nil)
            dashedCheck.controlSize = .small
            dashedCheck.font = .systemFont(ofSize: 11.5)
            dashedCheck.state = shape.dashed ? .on : .off
            dashedCheck.onClick { [weak self] btn in
                self?.updateFreeformItem(at: sel, commit: true) {
                    $0.shapeLayer?.dashed = btn.state == .on
                    if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                }
            }
            let strokeRow = NSStackView(views: [strokeLbl, strokeSwatch, strokeDropper, dashedCheck])
            strokeRow.alignment = .centerY
            strokeRow.spacing = 6
            rightStack.addArrangedSubview(strokeRow)

            let strokeSwatches = NSStackView()
            strokeSwatches.orientation = .horizontal
            strokeSwatches.spacing = 6
            for hex in quickPalette {
                let isSel = shape.strokeHex.caseInsensitiveCompare(hex) == .orderedSame
                strokeSwatches.addArrangedSubview(makeColorDot(hex: hex, selected: isSel, tooltip: hex) { [weak self] in
                    self?.updateFreeformItem(at: sel, commit: true) {
                        $0.shapeLayer?.strokeHex = hex
                        if ($0.shapeLayer?.strokeWidth ?? 0) < 0.5 { $0.shapeLayer?.strokeWidth = 4 }
                    }
                })
            }
            rightStack.addArrangedSubview(strokeSwatches)

            if shape.kind == .rectangle {
                rightStack.addArrangedSubview(makeSliderRow(
                    title: L10n.t("collage.param.radius", "圆角"),
                    value: item.cornerRadius,
                    range: 0...120,
                    unit: "px",
                    width: innerW
                ) { [weak self] v, done in
                    self?.updateFreeformItem(at: sel, commit: done) { $0.cornerRadius = v }
                })
            }

            let shadowCheck = NSButton(checkboxWithTitle: L10n.t("collage.param.shadow", "柔和展陈投影"), target: nil, action: nil)
            shadowCheck.state = item.shadowEnabled ? .on : .off
            shadowCheck.font = .systemFont(ofSize: 12)
            shadowCheck.onClick { [weak self] btn in
                guard let self, sel < self.state.freeformItems.count else { return }
                var next = self.state
                next.freeformItems[sel].shadowEnabled = (btn.state == .on)
                self.commitState(next, actionName: L10n.t("collage.param.shadow", "柔和展陈投影"))
            }
            rightStack.addArrangedSubview(shadowCheck)
        }

        inspectorSection("shape.position", L10n.t("collage.insp.position", "位置与大小"), open: false, width: innerW) {
            addPositionFields(width: innerW)
            addRotateFlipControls(width: innerW, showAngle: true)
        }

        inspectorSection("shape.layer", L10n.t("collage.sec.alignLayer", "对齐与层级"), open: false, width: innerW) {
            rightStack.addArrangedSubview(makeButtonRow([
                makeMiniActionButton(L10n.t("collage.align.centerH", "水平居中"), active: false) { [weak self] in
                    self?.alignFreeform(at: sel, horizontal: true)
                },
                makeMiniActionButton(L10n.t("collage.align.centerV", "垂直居中"), active: false) { [weak self] in
                    self?.alignFreeform(at: sel, horizontal: false)
                },
            ], width: innerW))
            rightStack.addArrangedSubview(makeButtonRow([
                makeMiniActionButton(L10n.t("collage.layer.up", "上移一层"), active: false) { [weak self] in
                    self?.moveLayer(at: sel, delta: 1)
                },
                makeMiniActionButton(L10n.t("collage.layer.down", "下移一层"), active: false) { [weak self] in
                    self?.moveLayer(at: sel, delta: -1)
                },
            ], width: innerW))
        }

        rightStack.addArrangedSubview(makeSpacerDivider(width: innerW))
        rightStack.addArrangedSubview(makeDangerButton(L10n.t("collage.btn.del", "删除"), width: innerW) { [weak self] in
            self?.canvasView.deleteSelectedItems()
        })
    }

    /// 拖动取色器时实时刷新画布但不重建右侧检查器，停手 0.45s 后记入一步撤销。
    private static var shapeColorCommitWork: DispatchWorkItem?
    private func applyLiveShapeColor(at idx: Int, mutate: (inout CollageItem) -> Void) {
        guard idx < state.freeformItems.count else { return }
        if sliderDragStartState == nil { sliderDragStartState = state }
        var next = state
        mutate(&next.freeformItems[idx])
        state = next
        canvasView.state = next
        Self.shapeColorCommitWork?.cancel()
        let work = DispatchWorkItem { [weak self] in
            guard let self, let before = self.sliderDragStartState else { return }
            self.sliderDragStartState = nil
            guard before != self.state else { return }
            self.undoStack.append(before)
            if self.undoStack.count > 60 { self.undoStack.removeFirst() }
            self.redoStack.removeAll()
            self.refreshTopBar()
            self.checkpoint()
        }
        Self.shapeColorCommitWork = work
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.45, execute: work)
    }
}
