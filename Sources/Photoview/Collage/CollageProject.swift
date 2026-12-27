import AppKit

/// 当前页所链接模板页的渲染期副本。只存在于内存：写草稿前会被清掉，撤销也不会带回旧版本。
/// 用版本号判等：模板页内容一变就换新版本，画布和渲染缓存据此失效。
struct CollageMasterLayer: Equatable, Codable {
    private final class Box {
        let state: CollageDocumentState
        init(_ state: CollageDocumentState) { self.state = state }
    }
    private let box: Box
    let version: UUID
    var state: CollageDocumentState { box.state }

    init(_ state: CollageDocumentState) {
        var copy = state
        copy.masterLayer = nil
        box = Box(copy)
        version = UUID()
    }

    static func == (lhs: CollageMasterLayer, rhs: CollageMasterLayer) -> Bool { lhs.version == rhs.version }

    init(from decoder: Decoder) throws { self.init(CollageDocumentState()) }
    func encode(to encoder: Encoder) throws {}
}

/// 项目里的一页，或一张模板页。每页就是一份完整的 CollageDocumentState，编辑只落在当前这一份上。
struct CollagePage: Equatable, Codable, Identifiable {
    var id = UUID()
    /// 空字符串表示用自动名称（页面 N、A-模板）。
    var name = ""
    var state: CollageDocumentState
    /// 只对页面有意义：链接的模板页。
    var masterID: UUID?

    init(id: UUID = UUID(), name: String = "", state: CollageDocumentState, masterID: UUID? = nil) {
        self.id = id
        self.name = name
        var s = state
        s.masterLayer = nil
        self.state = s
        self.masterID = masterID
    }
}

/// 一个拼图项目：有序页面 + 若干模板页。旧草稿（只有单张画布）打开就是只有一页的项目。
struct CollageProject: Equatable, Codable {
    var pages: [CollagePage]
    var masters: [CollagePage]
    /// 正在编辑的那一页或模板页。它的 state 与窗口控制器里的 state 始终一致。
    var currentID: UUID
    /// 项目级共享参考线（多页画册默认全项目共用，nil 表示当前无共享参考线）。
    var sharedGuides: [CollageGuide]?
    /// 是否所有页面共用参考线（nil 兼容旧草稿，默认 true）。
    var shareGuidesAcrossPages: Bool?
    var sharesGuides: Bool { shareGuidesAcrossPages ?? true }

    init(state: CollageDocumentState) {
        let page = CollagePage(state: state)
        pages = [page]
        masters = []
        currentID = page.id
        sharedGuides = state.guides
        shareGuidesAcrossPages = true
    }

    func pageIndex(_ id: UUID) -> Int? { pages.firstIndex { $0.id == id } }
    func masterIndex(_ id: UUID) -> Int? { masters.firstIndex { $0.id == id } }
    func entry(_ id: UUID) -> CollagePage? {
        pageIndex(id).map { pages[$0] } ?? masterIndex(id).map { masters[$0] }
    }
    var currentIsMaster: Bool { masterIndex(currentID) != nil }

    var allStates: [CollageDocumentState] { (pages + masters).map(\.state) }

    // MARK: 名称

    static func letter(_ index: Int) -> String {
        let alphabet = Array("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        var n = index
        var out = ""
        repeat {
            out = String(alphabet[n % 26]) + out
            n = n / 26 - 1
        } while n >= 0
        return out
    }

    func pageTitle(at index: Int) -> String {
        let name = pages[index].name
        return name.isEmpty ? L10n.f("collage.pages.pageN", "页面 %d", index + 1) : name
    }

    func masterTitle(at index: Int) -> String {
        let name = masters[index].name
        return name.isEmpty ? L10n.f("collage.pages.masterN", "%@-模板", Self.letter(index)) : name
    }

    func title(of id: UUID) -> String {
        if let i = pageIndex(id) { return pageTitle(at: i) }
        if let i = masterIndex(id) { return masterTitle(at: i) }
        return ""
    }

    /// 页面小标上的模板页字母。
    func masterBadge(of page: CollagePage) -> String? {
        page.masterID.flatMap(masterIndex).map(Self.letter)
    }

    /// 写入草稿的版本：渲染期副本一律去掉。
    func persistable() -> CollageProject {
        var copy = self
        for i in copy.pages.indices { copy.pages[i].state.masterLayer = nil }
        for i in copy.masters.indices { copy.masters[i].state.masterLayer = nil }
        return copy
    }

    /// 修复读进来的项目：当前页必须存在，页面至少一页，失效的模板页链接清掉。
    func repaired(fallback state: CollageDocumentState) -> CollageProject {
        var copy = self
        if copy.pages.isEmpty { copy.pages = [CollagePage(state: state)] }
        let masterIDs = Set(copy.masters.map(\.id))
        for i in copy.pages.indices {
            if let m = copy.pages[i].masterID, !masterIDs.contains(m) { copy.pages[i].masterID = nil }
        }
        if copy.entry(copy.currentID) == nil { copy.currentID = copy.pages[0].id }
        if copy.sharesGuides {
            if copy.sharedGuides == nil {
                copy.sharedGuides = copy.entry(copy.currentID)?.state.guides
                    ?? copy.pages.first(where: { !($0.state.guides?.isEmpty ?? true) })?.state.guides
            }
            if let shared = copy.sharedGuides {
                for i in copy.pages.indices { copy.pages[i].state.guides = shared }
                for i in copy.masters.indices { copy.masters[i].state.guides = shared }
            }
        }
        return copy
    }
}

/// 每页（含模板页）自己的撤销历史。
struct CollagePageHistory {
    var undo: [CollageDocumentState] = []
    var redo: [CollageDocumentState] = []
}

/// 页面级操作的撤销快照：整个项目结构加各页历史。线性时间线保证撤销到这一步时，之后的操作都已撤销。
struct CollageProjectSnapshot {
    var project: CollageProject
    var histories: [UUID: CollagePageHistory]
    var selection: Set<UUID>
    var name: String
}

enum CollageUndoToken {
    case edit(UUID)
    case structure(CollageProjectSnapshot)
    /// 照片盒、成品盒的删除。不属于某一页，页面切换不影响它。
    case tray(CollageTrayStep)
}
