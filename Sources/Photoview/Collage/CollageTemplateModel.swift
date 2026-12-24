import AppKit

/// 我的模板：空相框（占位）、由拼图项目生成模板、由模板生成新项目。
/// 空相框就是一个 url 指向占位地址的 CollageItem。换上照片只是换掉 url，所以原有的拖入替换、
/// 构图重置、相框属性保留都自动适用，也不用动草稿格式：旧版本读到它只会当成找不到的照片。
extension CollageItem {
    static let placeholderPath = "/.flipic-empty-frame"
    static var placeholderURL: URL { URL(fileURLWithPath: placeholderPath) }
    var isPlaceholder: Bool { textLayer == nil && url.path == Self.placeholderPath }
}

extension CollageDocumentState {
    /// 当前模式里的全部图层（模板格、自由拼图层或长图条目）。
    var activeItems: [CollageItem] {
        switch mode {
        case .template: return templateItems.compactMap { $0 }
        case .freeform: return freeformItems
        case .strip:    return stripItems
        }
    }

    /// 当前模式里还没放照片的空相框数量。
    var emptyFrameCount: Int { activeItems.filter(\.isPlaceholder).count }
}

extension CollageProject {
    /// 整个项目（所有页面）里的空相框数量。模板页不算。
    var emptyFrameCount: Int { pages.reduce(0) { $0 + $1.state.emptyFrameCount } }
}

/// 模板文件和模板库里引用素材（模板页图片、底图）的虚拟地址。读出来时换成真实文件。
enum CollageTemplateAsset {
    static let prefix = "/.flipic-asset/"
    static func url(named name: String) -> URL { URL(fileURLWithPath: prefix + name) }
    static func name(of url: URL) -> String? {
        url.path.hasPrefix(prefix) ? String(url.path.dropFirst(prefix.count)) : nil
    }
}

struct CollageTemplateBuild {
    /// 存进模板库、写进模板文件的项目：素材地址是虚拟的。
    var project: CollageProject
    /// 虚拟素材名对应的原文件。
    var assets: [String: URL]
    /// 同一个项目，素材地址是真实的，用来画缩略图。
    var preview: CollageProject
    var frameCount: Int
}

enum CollageTemplateMaker {
    // MARK: 空相框

    /// 保留相框的一切版式属性，只去掉照片本身和它的构图。
    static func placeholder(from item: CollageItem) -> CollageItem {
        var p = item
        p.url = CollageItem.placeholderURL
        p.sourceSlotID = UUID()
        p.contentScale = 1
        p.contentOffset = .zero
        p.masterSourceID = nil
        p.placeholderNumber = nil
        return p
    }

    /// 阅读顺序：先按行（自上而下），行内自左而右。行用相框中心线判断，高矮不一的相框也能归到同一行。
    static func readingOrder(_ frames: [CGRect]) -> [Int] {
        let byY = frames.indices.sorted {
            let a = frames[$0].midY, b = frames[$1].midY
            return a != b ? a < b : frames[$0].midX < frames[$1].midX
        }
        var rows: [[Int]] = []
        var anchor: [CGFloat] = []   // 每行的基准中线
        var minHeight: [CGFloat] = []
        for i in byY {
            let f = frames[i]
            if let last = rows.indices.last, abs(f.midY - anchor[last]) <= 0.55 * min(f.height, minHeight[last]) {
                rows[last].append(i)
                minHeight[last] = min(minHeight[last], f.height)
            } else {
                rows.append([i]); anchor.append(f.midY); minHeight.append(f.height)
            }
        }
        return rows.flatMap { $0.sorted { frames[$0].midX < frames[$1].midX } }
    }

    // MARK: 一页

    /// 把一页变成版式：照片相框换成空相框，文字、模板页图层、底色底图原样保留。返回按阅读顺序排列的空相框位置。
    private static func convert(_ state: inout CollageDocumentState) -> [Int] {
        state.masterLayer = nil
        let spec = state.activeTemplateSpec
        var kept = Set<UUID>()
        var order: [Int] = []
        let blankCells = Array<CollageItem?>(repeating: nil, count: spec.count)
        switch state.mode {
        case .template:
            var items = state.templateItems
            while items.count < spec.count { items.append(nil) }
            items = Array(items.prefix(spec.count))
            state.templateItems = items.enumerated().map { i, item in
                var base = item ?? CollageItem(url: CollageItem.placeholderURL, frame: spec.cells[i])
                if item == nil { base.imageAspect = max(0.2, spec.cells[i].width / max(0.001, spec.cells[i].height)) }
                return placeholder(from: base)
            }
            order = readingOrder(state.templateItems.map { $0?.frame ?? .zero })
            state.freeformItems = []
            state.freeformGroups = []
            state.stripItems = []
        case .freeform:
            state.freeformItems = state.freeformItems.map { item in
                if item.textLayer != nil || item.isShapeOnly || item.masterSourceID != nil {
                    if item.isPhotoItem { kept.insert(item.sourceSlotID) }
                    return item
                }
                return placeholder(from: item)
            }
            let frames = state.freeformItems.map(\.frame)
            order = readingOrder(frames).filter { state.freeformItems[$0].isPlaceholder }
            state.templateItems = blankCells
            state.stripItems = []
        case .strip:
            state.stripItems = state.stripItems.map(placeholder(from:))
            order = Array(state.stripItems.indices)
            state.templateItems = blankCells
            state.freeformItems = []
            state.freeformGroups = []
        }
        state.photoSlots = state.photoSlots.filter { kept.contains($0.slotID) }
        state.userClearedCanvas = false
        return order
    }

    private static func setNumber(_ state: inout CollageDocumentState, index: Int, number: Int) {
        switch state.mode {
        case .template: state.templateItems[index]?.placeholderNumber = number
        case .freeform: state.freeformItems[index].placeholderNumber = number
        case .strip:    state.stripItems[index].placeholderNumber = number
        }
    }

    // MARK: 整个项目

    static func make(from project: CollageProject) -> CollageTemplateBuild {
        var local = project.persistable()
        var number = 0
        for i in local.pages.indices {
            let order = convert(&local.pages[i].state)
            for index in order {
                number += 1
                setNumber(&local.pages[i].state, index: index, number: number)
            }
        }
        for i in local.masters.indices { local.masters[i].state.masterLayer = nil }
        local.currentID = local.pages[0].id

        // 素材（模板页图片、底图、页面上解除锁定的模板页图层）复制进模板，地址换成虚拟的。
        var names: [String: String] = [:]   // 原路径 -> 虚拟名
        var assets: [String: URL] = [:]
        func virtual(_ url: URL) -> URL {
            guard url.isFileURL, url.path != CollageItem.placeholderPath else { return url }
            if let name = names[url.path] { return CollageTemplateAsset.url(named: name) }
            let ext = url.pathExtension.lowercased()
            let name = String(format: "a%03d", names.count + 1) + (ext.isEmpty ? "" : "." + ext)
            names[url.path] = name
            assets[name] = url
            return CollageTemplateAsset.url(named: name)
        }
        var shipped = local
        for i in shipped.pages.indices { mapAssets(in: &shipped.pages[i].state, virtual) }
        for i in shipped.masters.indices { mapAssets(in: &shipped.masters[i].state, virtual) }
        return CollageTemplateBuild(project: shipped, assets: assets, preview: local, frameCount: number)
    }

    /// 背景底图、保留下来的图层和照片槽位的地址一并替换。空相框和文字不动。
    static func mapAssets(in state: inout CollageDocumentState, _ transform: (URL) -> URL) {
        if case .image(let url) = state.background { state.background = .image(transform(url)) }
        func fix(_ item: inout CollageItem) {
            guard item.isPhotoItem else { return }
            item.url = transform(item.url)
        }
        for i in state.templateItems.indices where state.templateItems[i] != nil { fix(&state.templateItems[i]!) }
        for i in state.freeformItems.indices { fix(&state.freeformItems[i]) }
        for i in state.stripItems.indices { fix(&state.stripItems[i]) }
        for i in state.photoSlots.indices { state.photoSlots[i].url = transform(state.photoSlots[i].url) }
    }

    /// 项目里引用的全部文件路径（不含文字图层和空相框）。
    static func referencedFiles(in project: CollageProject) -> Set<String> {
        var paths = Set<String>()
        for s in project.allStates {
            if case .image(let url) = s.background { paths.insert(url.path) }
            let items = s.templateItems.compactMap { $0 } + s.freeformItems + s.stripItems
            for item in items where item.isPhotoItem && item.url.isFileURL { paths.insert(item.url.path) }
            for slot in s.photoSlots { paths.insert(slot.url.path) }
        }
        return paths
    }

    /// 由模板生成可以直接编辑的新项目：素材换成真实文件，页面和模板页换新编号。
    static func instantiate(_ template: CollageProject, resolve: (String) -> URL?) -> CollageProject {
        var project = template
        func real(_ url: URL) -> URL {
            guard let name = CollageTemplateAsset.name(of: url) else { return url }
            return resolve(name) ?? url
        }
        for i in project.pages.indices { mapAssets(in: &project.pages[i].state, real) }
        for i in project.masters.indices { mapAssets(in: &project.masters[i].state, real) }
        var renamed: [UUID: UUID] = [:]
        for i in project.masters.indices {
            let new = UUID(); renamed[project.masters[i].id] = new; project.masters[i].id = new
        }
        for i in project.pages.indices {
            project.pages[i].id = UUID()
            project.pages[i].masterID = project.pages[i].masterID.flatMap { renamed[$0] }
        }
        project.currentID = project.pages[0].id
        return project
    }

    /// 用来画缩略图的第一页（带模板页）。
    static func firstPageState(of project: CollageProject) -> CollageDocumentState {
        guard let first = project.pages.first else { return CollageDocumentState() }
        var page = first.state
        page.masterLayer = first.masterID.flatMap { id in project.masters.first { $0.id == id } }.map { CollageMasterLayer($0.state) }
        return page
    }

    static func thumbnailPNG(of project: CollageProject) -> Data? {
        let state = firstPageState(of: project)
        guard let image = CollageRenderer.renderFinalCGImage(state: state, allowMissingFallback: true, thumbnail: true, showPlaceholders: true) else { return nil }
        let bytes = NSMutableData()
        guard let dest = CGImageDestinationCreateWithData(bytes, "public.png" as CFString, 1, nil) else { return nil }
        CGImageDestinationAddImage(dest, image, nil)
        return CGImageDestinationFinalize(dest) ? bytes as Data : nil
    }
}
