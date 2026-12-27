import AppKit

private final class PageClosureButton: NSButton {
    var handler: (() -> Void)?
    convenience init(title: String) {
        self.init(frame: .zero)
        self.title = title
        target = self
        action = #selector(fire)
    }
    @objc private func fire() { handler?() }
}

/// 多页项目的管理者。窗口控制器仍然只面对「当前这一页」的 state，其他页和模板页存在这里。
/// 切页时把当前页的撤销历史存起来、换入目标页的 state 与历史，其余代码（画布、检查器、托盘、复制）无需知道有多页。
final class CollagePageManager {
    unowned let c: CollageWindowController
    private(set) var project: CollageProject
    private(set) var histories: [UUID: CollagePageHistory] = [:]
    /// 页面条里选中的页面（可多选）。当前页总在其中；模板页不参与。
    private(set) var selection: Set<UUID>
    /// Shift 连选的起点锚点（普通点击或 Cmd/Ctrl 切换时更新，Shift 扩展时保持不变）。
    private var selectionAnchorID: UUID?
    /// 页面剪贴板（在页面条按 ⌘C/Ctrl+C 拷贝，⌘V/Ctrl+V 直接生成新页面）。
    private var copiedPages: [CollagePage] = []
    private var copiedMaster: CollagePage?
    private var copiedPasteboardChangeCount: Int = -1
    private var undoTokens: [CollageUndoToken] = []
    private var redoTokens: [CollageUndoToken] = []
    private var recording = true
    var applySheet: CollageApplyMasterSheet?
    private var masterLayers: [UUID: CollageMasterLayer] = [:]
    /// 从模板页返回时回到的页面。
    private var returnPageID: UUID?

    // 缩略图：离屏渲染，只保留 360px 以内的小图。
    private(set) var thumbs: [UUID: NSImage] = [:]
    private var thumbKeys: [UUID: ThumbKey] = [:]
    private var thumbsInFlight = Set<UUID>()
    private var thumbTimer: Timer?
    private var thumbGeneration = 0
    private let thumbQueue: OperationQueue = {
        let q = OperationQueue()
        q.maxConcurrentOperationCount = 1
        q.qualityOfService = .utility
        return q
    }()
    private struct ThumbKey: Equatable {
        var state: CollageDocumentState
        var master: UUID?
    }

    weak var strip: CollagePageStripView?
    weak var overview: CollageOverviewView?
    weak var banner: CollageMasterBanner?

    init(controller: CollageWindowController) {
        c = controller
        project = CollageProject(state: controller.state)
        selection = [project.currentID]
    }

    // MARK: - 与窗口控制器同步

    var currentID: UUID { project.currentID }
    var pageCount: Int { project.pages.count }
    var hasMultiplePages: Bool { project.pages.count > 1 || !project.masters.isEmpty }
    var editingMaster: Bool { project.currentIsMaster }
    var currentPageIndex: Int? { project.pageIndex(project.currentID) }
    /// 当前焦点是否在左侧页面条或「全部页面」总览里。
    var hasPageFocus: Bool {
        guard let fr = c.window?.firstResponder else { return false }
        return fr === strip?.listView || fr === overview?.gridView
    }
    /// 是否存在尚未被外部复制覆盖的已拷贝页面。
    var hasCopiedPages: Bool {
        (!copiedPages.isEmpty || copiedMaster != nil) && NSPasteboard.general.changeCount == copiedPasteboardChangeCount
    }

    /// 窗口控制器每次给 state 赋值后调用：把改动同步进项目里的当前条目。
    func currentStateChanged() {
        var s = c.state
        s.masterLayer = nil
        let id = project.currentID
        if let i = project.pageIndex(id) {
            if project.pages[i].state != s { project.pages[i].state = s; scheduleThumbs() }
        } else if let i = project.masterIndex(id) {
            if project.masters[i].state != s {
                project.masters[i].state = s
                masterLayers[id] = nil
                scheduleThumbs()
            }
        }
    }

    /// 当前页应显示的模板页渲染副本。
    func layerForCurrent() -> CollageMasterLayer? {
        guard let i = project.pageIndex(project.currentID), let master = project.pages[i].masterID else { return nil }
        return layer(for: master)
    }

    private func layer(for masterID: UUID) -> CollageMasterLayer? {
        guard let i = project.masterIndex(masterID) else { return nil }
        if let cached = masterLayers[masterID] { return cached }
        let layer = CollageMasterLayer(project.masters[i].state)
        masterLayers[masterID] = layer
        return layer
    }

    /// 补上渲染期副本，用于缩略图和导出。
    func renderable(_ page: CollagePage) -> CollageDocumentState {
        var s = page.id == project.currentID ? c.state : page.state
        s.masterLayer = project.masterIndex(page.id) == nil ? page.masterID.flatMap(layer(for:)) : nil
        return s
    }

    /// 窗口控制器撤销栈变动时调用：每多一步页面内的编辑，时间线上就记一笔。
    func undoStackChanged(old: Int, new: Int) {
        guard recording, new > old else { return }
        undoTokens.append(.edit(project.currentID))
        if undoTokens.count > 400 { undoTokens.removeFirst(undoTokens.count - 400) }
        redoTokens.removeAll()
    }

    private func saveHistory() {
        histories[project.currentID] = CollagePageHistory(undo: c.undoStack, redo: c.redoStack)
    }

    private func loadHistory(_ id: UUID) {
        let h = histories[id] ?? CollagePageHistory()
        c.undoStack = h.undo
        c.redoStack = h.redo
    }

    private func quietly(_ body: () -> Void) {
        let was = recording
        recording = false
        body()
        recording = was
    }

    /// 打开新文档（新图片、清空）时回到单页项目。
    func reset() {
        project = CollageProject(state: c.state)
        histories.removeAll()
        selection = [project.currentID]
        selectionAnchorID = project.currentID
        copiedPages.removeAll()
        copiedMaster = nil
        copiedPasteboardChangeCount = -1
        undoTokens.removeAll()
        redoTokens.removeAll()
        masterLayers.removeAll()
        discardThumbnails()
        returnPageID = nil
        reloadUI()
    }

    /// 从草稿装入。没有项目记录的旧草稿就是一页。
    func load(_ saved: CollageProject?, fallback: CollageDocumentState) {
        reset()
        guard let saved else { return }
        project = saved.repaired(fallback: fallback)
        selection = project.pageIndex(project.currentID) != nil ? [project.currentID] : [project.pages[0].id]
        quietly {
            if let entry = project.entry(project.currentID) { c.state = entry.state }
        }
        scheduleThumbs()
        reloadUI()
    }

    /// 写入草稿的项目。只有一页且没有模板页时返回 nil，文件保持旧格式。
    func persistableProject() -> CollageProject? {
        guard hasMultiplePages else { return nil }
        return project.persistable()
    }

    func allReferencedPaths() -> Set<String> {
        var paths = Set<String>()
        for s in project.allStates { paths.formUnion(s.allReferencedFilePaths()) }
        for (id, h) in histories where id != project.currentID {
            for s in h.undo + h.redo { paths.formUnion(s.allReferencedFilePaths()) }
        }
        paths.formUnion(trayReferencedPaths())
        return paths
    }

    // MARK: - 切换

    func select(_ id: UUID, extend: Bool = false, toggle: Bool = false) {
        guard project.entry(id) != nil else { return }
        let isPage = project.pageIndex(id) != nil
        if isPage {
            if toggle {
                selectionAnchorID = id
                if selection.contains(id), selection.count > 1 {
                    selection.remove(id)
                    if id == project.currentID, let other = project.pages.map(\.id).first(where: { selection.contains($0) }) {
                        switchTo(other, keepSelection: true)
                        return
                    }
                    reloadUI(); return
                }
                selection.insert(id)
            } else if extend,
                      let anchor = (selectionAnchorID.flatMap(project.pageIndex) ?? project.pageIndex(project.currentID)),
                      let target = project.pageIndex(id) {
                if selectionAnchorID == nil { selectionAnchorID = project.pages[anchor].id }
                let range = min(anchor, target)...max(anchor, target)
                selection = Set(project.pages[range].map(\.id))
            } else {
                selectionAnchorID = id
                selection = [id]
            }
        }
        switchTo(id, keepSelection: isPage)
    }

    func selectAllPages() {
        guard !project.pages.isEmpty else { return }
        selection = Set(project.pages.map(\.id))
        if editingMaster {
            let target = returnPageID.flatMap { project.pageIndex($0) != nil ? $0 : nil } ?? project.pages[0].id
            switchTo(target, keepSelection: true)
            return
        }
        reloadUI()
    }

    func switchTo(_ id: UUID, keepSelection: Bool = false) {
        guard project.entry(id) != nil else { return }
        if id == project.currentID { reloadUI(); return }
        let prevPageResponder: NSResponder? = hasPageFocus ? c.window?.firstResponder : nil
        let prevMode = c.state.mode
        let prevSize = CollageRenderer.canvasPixelSize(for: c.state)
        if project.pageIndex(project.currentID) != nil { returnPageID = project.currentID }
        saveHistory()
        project.currentID = id
        if project.pageIndex(id) != nil {
            if !keepSelection { selection = [id] } else { selection.insert(id) }
        }
        quietly {
            loadHistory(id)
            c.clearEditingForPageSwitch()
            if var next = project.entry(id)?.state {
                if project.sharesGuides { next.guides = project.sharedGuides }
                c.state = next
            }
        }
        c.refreshAllUI()
        let nextSize = CollageRenderer.canvasPixelSize(for: c.state)
        let canvasChanged = prevMode != c.state.mode
            || abs(prevSize.width - nextSize.width) > 1
            || abs(prevSize.height - nextSize.height) > 1
        if canvasChanged {
            c.canvasView.fitCanvasToWindow()
        }
        if let prevPageResponder { c.window?.makeFirstResponder(prevPageResponder) }
        c.checkpoint()
    }

    var sharesGuidesAcrossPages: Bool { project.sharesGuides }

    /// 将当前页的画布比例与自定义像素尺寸一键同步到项目里所有非长图页面（完整支持撤销）。
    @discardableResult
    func applyCurrentCanvasSizeToAllPages() -> Int {
        guard c.state.mode != .strip else { return 0 }
        let preset = c.state.canvasPreset
        let cw = c.state.customCanvasWidth
        let ch = c.state.customCanvasHeight
        let aspect = c.state.retainedBackgroundAspect
        let targets = Set(project.pages.compactMap { page -> UUID? in
            let s = page.id == project.currentID ? c.state : page.state
            guard s.mode != .strip else { return nil }
            let same = s.canvasPreset == preset && s.customCanvasWidth == cw && s.customCanvasHeight == ch && s.retainedBackgroundAspect == aspect
            return same ? nil : page.id
        })
        guard !targets.isEmpty else { return 0 }
        perform(L10n.t("collage.canvas.undoApplyAll", "统一全部页面尺寸")) {
            mutatePages(targets) { s in
                s.canvasPreset = preset
                s.customCanvasWidth = cw
                s.customCanvasHeight = ch
                s.retainedBackgroundAspect = aspect
                c.reflowAllParameterizedGroups(in: &s)
            }
            restampCurrent()
        }
        c.showToast(L10n.f("collage.canvas.appliedAll", "已将当前画布尺寸应用到全部 %d 页", project.pages.count))
        return targets.count
    }

    /// 将当前页的「画面滤镜」一键同步到多页项目里的所有页面（支持撤销）。
    @discardableResult
    func applyCurrentPageFilmToAllPages() -> Int {
        let film = c.state.pageFilm
        let targets = Set(project.pages.compactMap { page -> UUID? in
            let s = page.id == project.currentID ? c.state : page.state
            return s.pageFilm == film ? nil : page.id
        })
        guard !targets.isEmpty else { return 0 }
        perform(L10n.t("collage.film.undoApplyAll", "统一全部页面滤镜")) {
            mutatePages(targets) { s in
                s.pageFilm = film
            }
            restampCurrent()
        }
        c.showToast(L10n.f("collage.film.appliedAll", "已将当前滤镜应用到全部 %d 页", project.pages.count))
        return targets.count
    }

    /// 切换「所有页面共用参考线」：打开时把当前页参考线同步到全项目所有页面；关闭时后续拉线仅作用于当前页。
    func setSharesGuidesAcrossPages(_ on: Bool) {
        guard project.sharesGuides != on else { return }
        project.shareGuidesAcrossPages = on
        if on {
            let guides = c.state.guides
            project.sharedGuides = guides
            propagateSharedGuides(guides)
        }
        c.checkpoint()
        c.refreshAllUI()
    }

    /// 参考线变化时（拖拉/移动/删除/清空/撤销重做），在「共用参考线」开启下即时同步到项目所有页面。
    func syncGuidesIfNeeded(from before: CollageDocumentState, to after: CollageDocumentState) {
        guard project.sharesGuides, before.guides != after.guides else { return }
        project.sharedGuides = after.guides
        propagateSharedGuides(after.guides)
    }

    private func propagateSharedGuides(_ guides: [CollageGuide]?) {
        func patch(_ states: [CollageDocumentState]) -> [CollageDocumentState] {
            states.map { var s = $0; s.guides = guides; return s }
        }
        for i in project.pages.indices where project.pages[i].id != project.currentID {
            let id = project.pages[i].id
            project.pages[i].state.guides = guides
            if var h = histories[id] {
                h.undo = patch(h.undo)
                h.redo = patch(h.redo)
                histories[id] = h
            }
        }
        for i in project.masters.indices where project.masters[i].id != project.currentID {
            let id = project.masters[i].id
            project.masters[i].state.guides = guides
            if var h = histories[id] {
                h.undo = patch(h.undo)
                h.redo = patch(h.redo)
                histories[id] = h
            }
        }
    }

    /// ⌘↑ / ⌘↓ 或页面条内 ↑/↓：上一页、下一页（extend=true 时配合 Shift 连选）。
    func step(_ delta: Int, extend: Bool = false) {
        guard let cur = currentPageIndex ?? returnPageID.flatMap(project.pageIndex) else { return }
        let next = cur + delta
        guard project.pages.indices.contains(next) else { return }
        select(project.pages[next].id, extend: extend)
    }

    func leaveMaster() {
        guard editingMaster else { return }
        let target = returnPageID.flatMap { project.pageIndex($0) != nil ? $0 : nil } ?? project.pages[0].id
        select(target)
    }

    // MARK: - 页面级操作（都可撤销）

    private func snapshot(_ name: String) -> CollageProjectSnapshot {
        saveHistory()
        return CollageProjectSnapshot(project: project, histories: histories, selection: selection, name: name)
    }

    /// 整个文档的时间线：项目、各页历史、撤销与重做记录。用模板新建时存下旧文档，撤销后原样放回。
    struct Timeline {
        var snap: CollageProjectSnapshot
        var undo: [CollageUndoToken]
        var redo: [CollageUndoToken]
        var state: CollageDocumentState

        var referencedPaths: Set<String> {
            var paths = state.allReferencedFilePaths()
            for s in snap.project.allStates { paths.formUnion(s.allReferencedFilePaths()) }
            for h in snap.histories.values { for s in h.undo + h.redo { paths.formUnion(s.allReferencedFilePaths()) } }
            for token in undo + redo {
                switch token {
                case .tray(let step): paths.formUnion(step.referencedPaths)
                case .structure(let s2): for s in s2.project.allStates { paths.formUnion(s.allReferencedFilePaths()) }
                case .edit: break
                }
            }
            return paths
        }
    }

    func captureTimeline() -> Timeline {
        Timeline(snap: snapshot(""), undo: undoTokens, redo: redoTokens, state: c.state)
    }

    func restoreTimeline(_ t: Timeline) {
        undoTokens = t.undo
        redoTokens = t.redo
        restore(t.snap)
        c.fitAfterDocumentSwap()
    }

    private func perform(_ name: String, _ change: () -> Void) {
        let snap = snapshot(name)
        change()
        undoTokens.append(.structure(snap))
        if undoTokens.count > 400 { undoTokens.removeFirst(undoTokens.count - 400) }
        redoTokens.removeAll()
        masterLayers.removeAll()
        c.refreshAllUI()
        c.checkpoint()
        scheduleThumbs()
    }

    private func restore(_ snap: CollageProjectSnapshot) {
        let prevPageResponder: NSResponder? = hasPageFocus ? c.window?.firstResponder : nil
        let previous = project.currentID
        project = snap.project
        histories = snap.histories
        selection = snap.selection
        masterLayers.removeAll()
        quietly {
            loadHistory(project.currentID)
            c.clearEditingForPageSwitch()
            if let entry = project.entry(project.currentID) { c.state = entry.state }
        }
        c.refreshAllUI()
        if previous != project.currentID { c.canvasView.fitCanvasToWindow() }
        if let prevPageResponder { c.window?.makeFirstResponder(prevPageResponder) }
        c.checkpoint()
        scheduleThumbs()
    }

    /// 新页面沿用当前页的比例、尺寸、版式和底色，内容是空的。
    private func blankState(like base: CollageDocumentState) -> CollageDocumentState {
        var s = base
        s.masterLayer = nil
        s.templateItems = Array(repeating: nil, count: s.activeTemplateSpec.count)
        s.freeformItems = []
        s.freeformGroups = []
        s.stripItems = []
        s.photoSlots = []
        s.userClearedCanvas = true
        if case .image = s.background { s.background = .solid(s.underlyingSolidHex ?? "#FFFFFF") }
        return s
    }

    func addPage() {
        let baseEntry = project.entry(project.currentID)
        let base = c.state
        var blank = blankState(like: base)
        if project.sharesGuides { blank.guides = project.sharedGuides ?? base.guides }
        var page = CollagePage(state: blank)
        if let entry = baseEntry, project.pageIndex(entry.id) != nil { page.masterID = entry.masterID }
        perform(L10n.t("collage.pages.undoAdd", "新建页面")) {
            let at = (currentPageIndex ?? project.pages.count - 1) + 1
            project.pages.insert(page, at: min(at, project.pages.count))
            selection = [page.id]
            switchCore(to: page.id)
        }
    }

    func duplicatePages(_ ids: Set<UUID>) {
        let sources = project.pages.filter { ids.contains($0.id) }
        guard !sources.isEmpty else { return }
        perform(L10n.t("collage.pages.undoDup", "复制页面")) {
            saveHistory()
            var firstCopy: UUID?
            var copies = Set<UUID>()
            for source in sources {
                var copy = source
                copy.id = UUID()
                if source.id == project.currentID { copy.state = c.state; copy.state.masterLayer = nil }
                if !copy.name.isEmpty { copy.name = L10n.f("draft.copyName", "%@ 副本", copy.name) }
                if let at = project.pageIndex(source.id) { project.pages.insert(copy, at: at + 1) }
                firstCopy = firstCopy ?? copy.id
                copies.insert(copy.id)
            }
            selection = copies
            if let firstCopy {
                selectionAnchorID = firstCopy
                switchCore(to: firstCopy)
            }
        }
    }

    /// 拷贝当前选中的页面（支持单页与多选），随后按 ⌘V / Ctrl+V 直接生成新页面。
    func copySelectedPages() {
        currentStateChanged()
        if editingMaster, let master = project.entry(project.currentID) {
            var copy = master
            copy.state = c.state
            copy.state.masterLayer = nil
            copiedMaster = copy
            copiedPages = []
            copiedPasteboardChangeCount = NSPasteboard.general.changeCount
            c.showToast(L10n.t("collage.pages.copiedOne", "已复制页面，按 ⌘V 粘贴生成新页"))
            return
        }
        let targets = project.pages.filter { selection.contains($0.id) }
        guard !targets.isEmpty else { return }
        copiedMaster = nil
        copiedPages = targets.map { src in
            var copy = src
            if src.id == project.currentID { copy.state = c.state; copy.state.masterLayer = nil }
            return copy
        }
        copiedPasteboardChangeCount = NSPasteboard.general.changeCount
        if copiedPages.count == 1 {
            c.showToast(L10n.t("collage.pages.copiedOne", "已复制页面，按 ⌘V 粘贴生成新页"))
        } else {
            c.showToast(L10n.f("collage.pages.copiedMany", "已复制 %d 个页面，按 ⌘V 粘贴", copiedPages.count))
        }
    }

    /// 粘贴刚才拷贝的页面，插在当前选中页之后，一次粘贴记为一步撤销。
    @discardableResult
    func pasteCopiedPages() -> Bool {
        guard hasCopiedPages else { return false }
        if let master = copiedMaster, editingMaster {
            var copy = master
            copy.id = UUID()
            if !copy.name.isEmpty { copy.name = L10n.f("draft.copyName", "%@ 副本", copy.name) }
            perform(L10n.t("collage.pages.undoPaste", "粘贴页面")) {
                saveHistory()
                let at = (project.masterIndex(project.currentID) ?? (project.masters.count - 1)) + 1
                project.masters.insert(copy, at: min(at, project.masters.count))
                switchCore(to: copy.id)
            }
            return true
        }
        guard !copiedPages.isEmpty else { return false }
        let sources = copiedPages
        perform(L10n.t("collage.pages.undoPaste", "粘贴页面")) {
            saveHistory()
            let lastSelectedIdx = project.pages.indices.last { selection.contains(project.pages[$0].id) }
            var insertAt = (lastSelectedIdx ?? currentPageIndex ?? (project.pages.count - 1)) + 1
            var firstPasted: UUID?
            var pastedIDs = Set<UUID>()
            for src in sources {
                var copy = src
                copy.id = UUID()
                if !copy.name.isEmpty { copy.name = L10n.f("draft.copyName", "%@ 副本", copy.name) }
                project.pages.insert(copy, at: min(insertAt, project.pages.count))
                insertAt += 1
                firstPasted = firstPasted ?? copy.id
                pastedIDs.insert(copy.id)
            }
            selection = pastedIDs
            if let firstPasted {
                selectionAnchorID = firstPasted
                switchCore(to: firstPasted)
            }
        }
        return true
    }

    /// 在页面条里按 Delete 键删除选中的页面或当前模板页。
    func deleteSelectedFromKeyboard() {
        if editingMaster {
            deleteMaster(currentID)
            return
        }
        guard selection.count < pageCount else {
            NSSound.beep()
            c.showToast(L10n.t("collage.pages.keepOne", "至少保留 1 个页面"))
            return
        }
        deletePages(selection)
    }

    func deletePages(_ ids: Set<UUID>) {
        let doomed = project.pages.filter { ids.contains($0.id) }
        guard !doomed.isEmpty, doomed.count < project.pages.count else { return }
        perform(L10n.t("collage.pages.undoDelete", "删除页面")) {
            let firstIndex = project.pageIndex(doomed[0].id) ?? 0
            let wasCurrent = ids.contains(project.currentID)
            project.pages.removeAll { ids.contains($0.id) }
            for id in ids { histories[id] = nil; thumbs[id] = nil; thumbKeys[id] = nil }
            selection.subtract(ids)
            if wasCurrent {
                let target = project.pages[min(firstIndex, project.pages.count - 1)].id
                selection = [target]
                histories[project.currentID] = nil
                switchCore(to: target, saving: false)
            } else if selection.isEmpty {
                selection = [project.currentID]
            }
        }
    }

    func movePages(_ ids: Set<UUID>, toIndex index: Int) {
        let moving = project.pages.filter { ids.contains($0.id) }
        guard !moving.isEmpty else { return }
        var remaining = project.pages.filter { !ids.contains($0.id) }
        let removedBefore = project.pages.prefix(max(0, index)).filter { ids.contains($0.id) }.count
        let at = max(0, min(remaining.count, index - removedBefore))
        remaining.insert(contentsOf: moving, at: at)
        guard remaining.map(\.id) != project.pages.map(\.id) else { return }
        perform(L10n.t("collage.pages.undoMove", "调整页面顺序")) { project.pages = remaining }
    }

    func moveMaster(_ id: UUID, toIndex index: Int) {
        guard let from = project.masterIndex(id) else { return }
        var list = project.masters
        let item = list.remove(at: from)
        list.insert(item, at: max(0, min(list.count, index > from ? index - 1 : index)))
        guard list.map(\.id) != project.masters.map(\.id) else { return }
        perform(L10n.t("collage.pages.undoMove", "调整页面顺序")) { project.masters = list }
    }

    func rename(_ id: UUID, to name: String) {
        let clean = name.trimmingCharacters(in: .whitespacesAndNewlines)
        guard let entry = project.entry(id) else { return }
        let auto = project.title(of: id)
        guard clean != (entry.name.isEmpty ? auto : entry.name) else { return }
        perform(L10n.t("collage.pages.undoRename", "重命名页面")) {
            let stored = (clean == auto) ? "" : clean
            if let i = project.pageIndex(id) { project.pages[i].name = stored }
            else if let i = project.masterIndex(id) { project.masters[i].name = stored }
        }
    }

    // MARK: - 模板页

    func newMaster(from pageID: UUID? = nil) {
        var master: CollagePage
        if let pageID, let source = project.entry(pageID) {
            master = CollagePage(state: pageID == project.currentID ? c.state : source.state)
            master.state.userClearedCanvas = true
        } else {
            var s = blankState(like: c.state)
            s.mode = CollageProGate.isUnlocked ? .freeform : .template
            s.background = .solid("#FFFFFF")
            s.choseSolidColor = nil
            master = CollagePage(state: s)
        }
        perform(L10n.t("collage.pages.undoNewMaster", "新建模板页")) {
            project.masters.append(master)
            returnPageID = project.pageIndex(project.currentID) != nil ? project.currentID : returnPageID
            switchCore(to: master.id)
        }
    }

    func deleteMaster(_ id: UUID) {
        guard project.masterIndex(id) != nil else { return }
        perform(L10n.t("collage.pages.undoDeleteMaster", "删除模板页")) {
            let wasCurrent = project.currentID == id
            clearOverrides(on: Set(project.pages.filter { $0.masterID == id }.map(\.id)))
            for i in project.pages.indices where project.pages[i].masterID == id { project.pages[i].masterID = nil }
            project.masters.removeAll { $0.id == id }
            histories[id] = nil; thumbs[id] = nil; thumbKeys[id] = nil
            if wasCurrent {
                let target = returnPageID.flatMap { project.pageIndex($0) != nil ? $0 : nil } ?? project.pages[0].id
                selection = [target]
                switchCore(to: target, saving: false)
            } else { restampCurrent() }
        }
    }

    func duplicateMaster(_ id: UUID) {
        guard let i = project.masterIndex(id) else { return }
        saveHistory()
        var copy = project.masters[i]
        if id == project.currentID { copy.state = c.state; copy.state.masterLayer = nil }
        copy.id = UUID()
        copy.name = copy.name.isEmpty ? "" : L10n.f("draft.copyName", "%@ 副本", copy.name)
        perform(L10n.t("collage.pages.undoDupMaster", "复制模板页")) { project.masters.insert(copy, at: i + 1) }
    }

    /// 应用模板页：右键快捷项和「应用模板页…」面板共用。返回实际被改动的页数（0 表示什么都没变，也不记撤销）。
    @discardableResult
    func applyMaster(_ masterID: UUID?, to pageIDs: Set<UUID>, options: CollageApplyOptions = CollageApplyOptions()) -> Int {
        guard masterID == nil || project.masterIndex(masterID!) != nil else { return 0 }
        let masterState = masterID.flatMap { project.entry($0)?.state }
        // 不替换现有：已有模板页的页面整页跳过。
        let eligible = project.pages.filter { pageIDs.contains($0.id) && (options.replaceExisting || $0.masterID == nil) }
        let relink = Set(eligible.filter { $0.masterID != masterID }.map(\.id))
        var resize = Set<UUID>()
        if options.adjustSize, let ms = masterState, ms.mode != .strip {
            for page in eligible {
                let s = page.id == project.currentID ? c.state : page.state
                if s.mode != .strip,
                   s.canvasPreset != ms.canvasPreset || s.retainedBackgroundAspect != ms.retainedBackgroundAspect
                   || s.customCanvasWidth != ms.customCanvasWidth || s.customCanvasHeight != ms.customCanvasHeight {
                    resize.insert(page.id)
                }
            }
        }
        let changed = relink.union(resize)
        guard !changed.isEmpty else { return 0 }
        perform(masterID == nil ? L10n.t("collage.pages.undoUnapply", "取消模板页") : L10n.t("collage.pages.undoApply", "应用模板页")) {
            if !relink.isEmpty {
                // 换模板页或取消模板页：清除 = 解除锁定的图层一并删掉；迁移 = 留成页面自己的普通图层。
                switch options.content {
                case .clear: clearOverrides(on: relink)
                case .migrate: mutatePages(relink) { Self.detachOverrides(in: &$0) }
                }
                for i in project.pages.indices where relink.contains(project.pages[i].id) { project.pages[i].masterID = masterID }
            }
            if let ms = masterState, !resize.isEmpty {
                let preset = ms.canvasPreset, aspect = ms.retainedBackgroundAspect
                let cw = ms.customCanvasWidth, ch = ms.customCanvasHeight
                mutatePages(resize) { s in
                    s.canvasPreset = preset
                    s.customCanvasWidth = cw
                    s.customCanvasHeight = ch
                    s.retainedBackgroundAspect = aspect
                    c.reflowAllParameterizedGroups(in: &s)
                }
            }
            restampCurrent()
        }
        if let masterID, let n = project.masterIndex(masterID) {
            c.showToast(L10n.f("collage.applyMaster.toast", "已将 %@ 应用到 %d 页", project.masterTitle(at: n), changed.count))
        } else {
            c.showToast(L10n.f("collage.applyMaster.toastNone", "已取消 %d 页的模板页", changed.count))
        }
        return changed.count
    }

    /// 迁移：页面上解除锁定的图层变成普通图层，不再跟踪原模板页。
    static func detachOverrides(in s: inout CollageDocumentState) {
        for i in s.freeformItems.indices where s.freeformItems[i].masterSourceID != nil { s.freeformItems[i].masterSourceID = nil }
        s.hiddenMasterItems = nil
    }

    func applyMasterToAll(_ masterID: UUID?) { applyMaster(masterID, to: Set(project.pages.map(\.id))) }

    /// 跨页的批量编辑（按顺序填入等）：整个项目一步撤销。edit 里直接改项目，当前页的内容已经同步在项目里。
    func performBulk(_ name: String, _ edit: (inout CollageProject) -> Void) {
        perform(name) {
            edit(&project)
            quietly { if let entry = project.entry(project.currentID) { c.state = entry.state } }
        }
    }

    func masterID(of pageID: UUID) -> UUID? { project.pageIndex(pageID).flatMap { project.pages[$0].masterID } }

    func linkedPageCount(of masterID: UUID) -> Int { project.pages.filter { $0.masterID == masterID }.count }

    /// 重新给当前页盖上模板页副本（链接变化后）。
    private func restampCurrent() {
        guard project.pageIndex(project.currentID) != nil else { return }
        let want = layerForCurrent()
        quietly { if c.state.masterLayer != want { c.state.masterLayer = want } }
    }

    /// 不记撤销、不刷新界面的底层切换，供 perform 块内使用。
    private func switchCore(to id: UUID, saving: Bool = true) {
        let prevPageResponder: NSResponder? = hasPageFocus ? c.window?.firstResponder : nil
        if saving, project.currentID != id { saveHistory() }
        project.currentID = id
        quietly {
            loadHistory(id)
            c.clearEditingForPageSwitch()
            if let entry = project.entry(id) { c.state = entry.state }
        }
        c.canvasView.fitCanvasToWindow()
        if let prevPageResponder { c.window?.makeFirstResponder(prevPageResponder) }
    }

    // MARK: - 撤销与重做（页内编辑与页面级操作共用一条时间线）

    /// 照片盒、成品盒的删除记入同一条撤销时间线。
    func recordTray(_ step: CollageTrayStep) {
        undoTokens.append(.tray(step))
        if undoTokens.count > 400 { undoTokens.removeFirst(undoTokens.count - 400) }
        redoTokens.removeAll()
        c.refreshUndoButtons()
    }

    /// 下一步撤销（重做）的名字，给「编辑」菜单显示。页内编辑没有名字，返回 nil。
    var nextUndoName: String? {
        switch undoTokens.last {
        case .tray(let step)?: return step.name
        case .structure(let snap)?: return snap.name
        default: return nil
        }
    }
    var nextRedoName: String? {
        switch redoTokens.last {
        case .tray(let step)?: return step.name
        case .structure(let snap)?: return snap.name
        default: return nil
        }
    }

    /// 提示条上的「撤销」：只有这一步还在时间线最顶才执行，别的操作已经叠上来就什么也不做。
    @discardableResult
    func undoTray(stepID: UUID) -> Bool {
        guard case .tray(let step)? = undoTokens.last, step.id == stepID else { return false }
        return undo()
    }

    func trayReferencedPaths() -> Set<String> {
        var paths = Set<String>()
        for token in undoTokens + redoTokens {
            if case .tray(let step) = token { paths.formUnion(step.referencedPaths) }
        }
        return paths
    }

    var canUndo: Bool { !undoTokens.isEmpty || !c.undoStack.isEmpty }
    var canRedo: Bool { !redoTokens.isEmpty || !c.redoStack.isEmpty }

    @discardableResult
    func undo() -> Bool {
        while let token = undoTokens.popLast() {
            switch token {
            case .edit(let id):
                guard project.entry(id) != nil else { continue }
                if id != project.currentID { switchTo(id, keepSelection: false) }
                guard !c.undoStack.isEmpty else { continue }
                redoTokens.append(.edit(id))
                quietly { c.stepUndo() }
                return true
            case .structure(let snap):
                redoTokens.append(.structure(snapshot(snap.name)))
                restore(snap)
                c.showToast(L10n.f("collage.pages.undone", "已撤销：%@", snap.name))
                return true
            case .tray(let step):
                guard step.undo(in: c) else { continue }
                redoTokens.append(.tray(step))
                c.refreshUndoButtons()
                c.showToast(L10n.f("collage.pages.undone", "已撤销：%@", step.name))
                return true
            }
        }
        return false
    }

    @discardableResult
    func redo() -> Bool {
        while let token = redoTokens.popLast() {
            switch token {
            case .edit(let id):
                guard project.entry(id) != nil else { continue }
                if id != project.currentID { switchTo(id, keepSelection: false) }
                guard !c.redoStack.isEmpty else { continue }
                undoTokens.append(.edit(id))
                quietly { c.stepRedo() }
                return true
            case .structure(let snap):
                undoTokens.append(.structure(snapshot(snap.name)))
                restore(snap)
                c.showToast(L10n.f("collage.pages.redone", "已重做：%@", snap.name))
                return true
            case .tray(let step):
                guard step.redo(in: c) else { continue }
                undoTokens.append(.tray(step))
                c.refreshUndoButtons()
                c.showToast(L10n.f("collage.pages.redone", "已重做：%@", step.name))
                return true
            }
        }
        return false
    }

    // MARK: - 导出范围

    enum Scope { case current, selected, all }

    struct ExportPage {
        let id: UUID
        let number: Int
        let title: String
        let state: CollageDocumentState
    }

    func exportPages(_ scope: Scope) -> [ExportPage] {
        func make(_ i: Int) -> ExportPage {
            ExportPage(id: project.pages[i].id, number: i + 1, title: project.pageTitle(at: i),
                       state: renderable(project.pages[i]))
        }
        switch scope {
        case .current:
            if let i = currentPageIndex { return [make(i)] }
            return []
        case .selected:
            return project.pages.indices.filter { selection.contains(project.pages[$0].id) }.map(make)
        case .all:
            return project.pages.indices.map(make)
        }
    }

    var selectedPageCount: Int { project.pages.filter { selection.contains($0.id) }.count }

    /// 导出文件名的主干：草稿名，没有草稿时用日期。
    var projectName: String {
        let raw = c.draftInfo?.name ?? ""
        let bad = CharacterSet(charactersIn: "/:\\").union(.controlCharacters)
        let clean = raw.components(separatedBy: bad).joined(separator: "-").trimmingCharacters(in: .whitespacesAndNewlines)
        return clean.isEmpty ? "Flipic-Collage" : clean
    }

    func fileName(number: Int, ext: String) -> String {
        let width = max(2, String(pageCount).count)
        return projectName + "-" + String(format: "%0\(width)d", number) + "." + ext
    }

    // MARK: - 缩略图

    func discardThumbnails() {
        thumbTimer?.invalidate()
        thumbGeneration &+= 1
        thumbQueue.cancelAllOperations()
        thumbsInFlight.removeAll()
        thumbs.removeAll()
        thumbKeys.removeAll()
    }

    func scheduleThumbs() {
        thumbTimer?.invalidate()
        thumbTimer = Timer.scheduledTimer(withTimeInterval: 0.35, repeats: false) { [weak self] _ in self?.refreshThumbs() }
    }

    /// 立即补齐缺失或过期的缩略图（打开总览时调用）。
    func refreshThumbs() {
        thumbTimer?.invalidate()
        let generation = thumbGeneration
        for page in project.pages + project.masters {
            let state = renderable(page)
            var plain = state
            plain.masterLayer = nil
            let key = ThumbKey(state: plain, master: state.masterLayer?.version)
            if thumbKeys[page.id] == key || thumbsInFlight.contains(page.id) { continue }
            thumbsInFlight.insert(page.id)
            let id = page.id
            thumbQueue.addOperation { [weak self] in
                let image = autoreleasepool { () -> NSImage? in
                    CollageDiag.thumbRender()
                    guard let cg = CollageRenderer.renderFinalCGImage(state: state, allowMissingFallback: true, thumbnail: true, showPlaceholders: true) else { return nil }
                    let scale = min(1, 240 / CGFloat(max(cg.width, cg.height)))
                    return NSImage(cgImage: cg, size: NSSize(width: CGFloat(cg.width) * scale, height: CGFloat(cg.height) * scale))
                }
                if image == nil { NSLog("PAGES thumbnail render nil for %@", id.uuidString) }
                DispatchQueue.main.async {
                    guard let self, self.thumbGeneration == generation else { return }
                    self.thumbsInFlight.remove(id)
                    if self.project.entry(id) != nil {
                        if let image { self.thumbs[id] = image }
                        self.thumbKeys[id] = key
                        self.strip?.thumbnailChanged()
                        self.overview?.thumbnailChanged()
                        // 渲染期间又改过：再来一轮。
                        if self.project.entry(id) != nil { self.scheduleThumbs() }
                    }
                }
            }
        }
    }

    var debugThumbState: String { "inFlight=\(thumbsInFlight.count) keys=\(thumbKeys.count) thumbs=\(thumbs.count) queueOps=\(thumbQueue.operationCount) timer=\(thumbTimer?.isValid == true)" }

    /// 等待缩略图补齐（自测和截图用）。
    var thumbnailsSettled: Bool {
        thumbsInFlight.isEmpty && (project.pages + project.masters).allSatisfy { thumbs[$0.id] != nil }
    }

    // MARK: - 解除锁定模板页图层（页面级覆盖）
    // 模板页图层在页面上默认不可选。解除锁定会在本页生成一份可编辑的副本（记下来源图层 ID），
    // 模板页里的原图层在本页隐藏。之后模板页再改，未解除锁定的图层照常更新，解除锁定的图层保持本页版本。
    // 只支持自由拼的页面和自由拼的模板页；模板页与页面比例不同时，副本按铺满换算位置和大小。

    /// 模板页图层的归一化位置换算到页面上。
    static func pageFrame(_ frame: CGRect, master: CGSize, page: CGSize) -> CGRect {
        guard master.width > 0, master.height > 0, page.width > 0, page.height > 0 else { return frame }
        let f = max(page.width / master.width, page.height / master.height)
        let ox = (page.width - master.width * f) / 2, oy = (page.height - master.height * f) / 2
        return CGRect(x: (frame.minX * master.width * f + ox) / page.width, y: (frame.minY * master.height * f + oy) / page.height,
                      width: frame.width * master.width * f / page.width, height: frame.height * master.height * f / page.height)
    }

    /// 页面上某点（归一化）下最上面的、未隐藏的模板页图层。
    func visibleMasterItem(atNormalized p: CGPoint) -> CollageItem? {
        guard let layer = c.state.masterLayer, c.state.mode == .freeform, layer.state.mode == .freeform else { return nil }
        let master = CollageRenderer.visibleMaster(layer, page: c.state)
        let m = CollageRenderer.canvasPixelSize(for: master), page = CollageRenderer.canvasPixelSize(for: c.state)
        for item in master.freeformItems.reversed() where Self.pageFrame(item.frame, master: m, page: page).contains(p) { return item }
        return nil
    }

    func overrideMasterItem(_ id: UUID) {
        guard let layer = c.state.masterLayer, layer.state.mode == .freeform,
              let item = layer.state.freeformItems.first(where: { $0.id == id }) else { return }
        guard c.state.mode == .freeform else {
            c.showToast(L10n.t("collage.pages.needFreeform", "解除锁定需要此页使用自由拼模式"))
            return
        }
        guard !(c.state.hiddenMasterItems ?? []).contains(id) else { return }
        var next = c.state
        var local = item
        local.id = UUID()
        local.sourceSlotID = UUID()
        local.groupID = nil
        local.locked = nil
        local.masterSourceID = item.id
        local.frame = Self.pageFrame(item.frame, master: CollageRenderer.canvasPixelSize(for: layer.state),
                                     page: CollageRenderer.canvasPixelSize(for: next))
        if local.textLayer == nil { next.upsertPhotoSlot(slotID: local.sourceSlotID, url: local.url, imageAspect: local.imageAspect) }
        next.freeformItems.insert(local, at: 0)
        next.hiddenMasterItems = (next.hiddenMasterItems ?? []) + [item.id]
        c.commitState(next, actionName: L10n.t("collage.pages.override", "在此页解除锁定"))
        c.selectFreeformItems(ids: [local.id])
    }

    func restoreMasterItem(localID: UUID) {
        guard let item = c.state.freeformItems.first(where: { $0.id == localID }), let source = item.masterSourceID else { return }
        var next = c.state
        next.freeformItems.removeAll { $0.id == localID }
        next.photoSlots.removeAll { $0.slotID == item.sourceSlotID }
        var hidden = next.hiddenMasterItems ?? []
        hidden.removeAll { $0 == source }
        next.hiddenMasterItems = hidden.isEmpty ? nil : hidden
        c.commitState(next, actionName: L10n.t("collage.pages.restoreItem", "恢复为模板页内容"))
    }

    /// 页面上解除锁定的图层数。
    func overrideCount(of page: CollagePage) -> Int {
        let s = page.id == project.currentID ? c.state : page.state
        return s.freeformItems.filter { $0.masterSourceID != nil }.count
    }

    func restoreAllOverrides(on ids: Set<UUID>) {
        guard project.pages.contains(where: { ids.contains($0.id) && overrideCount(of: $0) > 0 }) else { return }
        perform(L10n.t("collage.pages.restoreAll", "恢复全部模板页内容")) { clearOverrides(on: ids) }
    }

    static func clearOverrides(in s: inout CollageDocumentState) {
        let removed = s.freeformItems.filter { $0.masterSourceID != nil }
        s.freeformItems.removeAll { $0.masterSourceID != nil }
        s.photoSlots.removeAll { slot in removed.contains { $0.sourceSlotID == slot.slotID } }
        s.hiddenMasterItems = nil
    }

    /// 清掉这些页面上的解除锁定图层。页内撤销栈里更早的状态也要一起清：否则换了模板页之后
    /// 再撤销这一页更早的编辑，会把旧模板页的覆盖图层带回来（它们指向已经不存在的模板页图层）。
    /// 撤销「换模板页」本身走项目快照，快照里的历史是清理前的，所以不受影响。
    private func clearOverrides(on ids: Set<UUID>) { mutatePages(ids) { Self.clearOverrides(in: &$0) } }

    /// 对这些页面（当前页和其他页）的状态连同页内撤销栈里的历史状态统一做同一个改动。
    private func mutatePages(_ ids: Set<UUID>, _ edit: (inout CollageDocumentState) -> Void) {
        func cleaned(_ states: [CollageDocumentState]) -> [CollageDocumentState] {
            states.map { var s = $0; edit(&s); return s }
        }
        for i in project.pages.indices where ids.contains(project.pages[i].id) {
            let id = project.pages[i].id
            if id == project.currentID {
                var s = c.state
                edit(&s)
                quietly {
                    if s != c.state { c.state = s }
                    c.undoStack = cleaned(c.undoStack)
                    c.redoStack = cleaned(c.redoStack)
                }
            } else {
                edit(&project.pages[i].state)
                if var h = histories[id] {
                    h.undo = cleaned(h.undo)
                    h.redo = cleaned(h.redo)
                    histories[id] = h
                }
            }
        }
    }

    /// 检查器里：选中的是从模板页解除锁定的图层时，提示并给出恢复入口。
    func decorateInspector(_ stack: NSStackView) {
        guard !project.currentIsMaster, c.selectedIDs.count == 1, let id = c.selectedIDs.first,
              c.state.freeformItems.contains(where: { $0.id == id && $0.masterSourceID != nil }) else { return }
        let label = NSTextField(labelWithString: L10n.t("collage.pages.overridden", "已从模板页解除锁定"))
        label.font = .systemFont(ofSize: 11)
        label.textColor = .secondaryLabelColor
        let button = PageClosureButton(title: L10n.t("collage.pages.restoreItem", "恢复为模板页内容"))
        button.handler = { [weak self] in self?.restoreMasterItem(localID: id) }
        button.bezelStyle = .rounded
        button.controlSize = .small
        button.setAccessibilityIdentifier("collage.pages.restoreItemButton")
        stack.addArrangedSubview(label)
        stack.addArrangedSubview(button)
    }

    // MARK: - 界面

    func reloadUI() {
        strip?.reload()
        overview?.reload()
        banner?.reload()
    }

    func toggleOverview() { overview?.toggle() }
}
