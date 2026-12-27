import Foundation
import ImageIO

struct ImageItem {
    let url: URL
    var pixelSize: CGSize?
    var modified: Date?
    var created: Date?
    var fileSize: Int = 0
    /// EXIF 拍摄时间；nil 表示尚未读取，读过但没有则回落为修改时间
    var captureDate: Date?
    /// 挑片标记（访达标签「Flipic」）
    var marked = false
    /// 星级；nil 表示还没读过
    var rating: Int?
    /// 访达颜色标签（红橙黄绿蓝紫灰），和挑片标记、星级各管各的
    var tagColors = TagColorSet()
    /// 放进这个文件夹的时间（访达的「添加日期」）；拷卡、下载、拖进来的时间，和拍摄、修改时间都不一样
    var added: Date?
}

/// 「只看」筛选：已标记、星级范围、颜色标签、日期范围等
enum PhotoFilter: Equatable {
    case marked
    case minRating(Int)
    /// 精确星级（= n，1...5）
    case exactRating(Int)
    /// N 星及以下且包含星级（1...n，不含未评分 0★）
    case maxRated(Int)
    /// 仅未评分（0★）
    case unrated
    /// 带某种访达颜色标签
    case colorTag(TagColor)
    /// 某种文件时间（修改 / 创建 / 添加）落在 [from, to) 里；to 是结束那天的后一天零点。只看列目录时已有的时间，不读文件
    case dateRange(SortKey, Date, Date)
    #if FLIPIC_PRO
    /// Pro：按内容查找的结果，列表按分数从高到低排
    case content(ContentMatch)
    /// Pro：按客户文件名清单匹配的结果（按无扩展名主路径匹配，同名 RAW+JPG 自动成对）
    case nameList(Set<String>, Int)
    #endif

    func matches(_ item: ImageItem) -> Bool {
        let r = item.rating ?? 0
        switch self {
        case .marked: return item.marked
        case .minRating(let n): return r >= n
        case .exactRating(let n): return r == n
        case .maxRated(let n): return r >= 1 && r <= n
        case .unrated: return r == 0
        case .colorTag(let c): return item.tagColors.contains(c)
        case .dateRange(let k, let from, let to):
            guard let d = DateRangeFilter.date(of: item, basis: k) else { return false }
            return d >= from && d < to
        #if FLIPIC_PRO
        case .content(let m): return m.scores[item.url] != nil
        case .nameList(let keys, _): return keys.contains(item.url.deletingPathExtension().path)
        #endif
        }
    }
}

enum SortKey: Int, CaseIterable {
    // 原始值存在偏好设置里，新加的只能往后排；菜单里的顺序看 menuOrder
    case name, captureDate, modified, created, size, added, rating

    /// 菜单和设置里的顺序：「星级」紧跟拍摄时间，「添加时间」跟在「创建时间」后面
    static let menuOrder: [SortKey] = [.name, .captureDate, .rating, .modified, .created, .added, .size]

    /// 各排序方式的自然方向（与 Finder 一致）：名称 A→Z，时间/星级/大小高的在前
    var largestFirst: Bool { self != .name }

    var title: String {
        switch self {
        case .name: return L10n.t("sort.name", "文件名")
        case .captureDate: return L10n.t("sort.captureDate", "拍摄时间")
        case .modified: return L10n.t("sort.modified", "修改时间")
        case .created: return L10n.t("sort.created", "创建时间")
        case .size: return L10n.t("sort.size", "文件大小")
        case .added: return L10n.t("sort.added", "添加时间")
        case .rating: return L10n.t("sort.rating", "星级")
        }
    }
}

/// 排序方式 + 方向（已把「自然方向」和「倒序」合成一个）；纯值，后台线程也能拿来排
struct SortSpec: Equatable {
    var key: SortKey
    var descending: Bool

    private func byName(_ a: ImageItem, _ b: ImageItem) -> Bool {
        a.url.lastPathComponent.localizedStandardCompare(b.url.lastPathComponent) == .orderedAscending
    }
    private func ordered<T: Comparable>(_ x: T, _ y: T, _ a: ImageItem, _ b: ImageItem) -> Bool {
        x == y ? byName(a, b) : x < y
    }
    private func less(_ a: ImageItem, _ b: ImageItem) -> Bool {
        switch key {
        case .name: return byName(a, b)
        case .captureDate:
            return ordered(a.captureDate ?? a.modified ?? .distantPast,
                           b.captureDate ?? b.modified ?? .distantPast, a, b)
        case .modified: return ordered(a.modified ?? .distantPast, b.modified ?? .distantPast, a, b)
        case .created: return ordered(a.created ?? .distantPast, b.created ?? .distantPast, a, b)
        case .size: return ordered(a.fileSize, b.fileSize, a, b)
        case .added: return ordered(a.added ?? a.created ?? .distantPast, b.added ?? b.created ?? .distantPast, a, b)
        case .rating: return ordered(a.rating ?? 0, b.rating ?? 0, a, b)
        }
    }
    /// a 排在 b 前面
    func before(_ a: ImageItem, _ b: ImageItem) -> Bool { descending ? less(b, a) : less(a, b) }
}

/// 打开文件夹的准备结果：在主线程定好文件夹、目标文件和排序，之后的列目录与排序可以放到后台
struct FolderOpenPlan {
    let folderURL: URL
    let target: URL?
    let sort: SortSpec
}

/// 一次完整列目录的结果（已排好序），纯值
struct FolderListing {
    let folderURL: URL
    let target: URL?
    let sort: SortSpec
    var items: [ImageItem]
    var xmpStems: Set<String>
    /// 访达标签还没读（文件夹太大时留到后台读），marked / 颜色标签暂时都是空的
    var tagsPending: Bool
}

/// 和磁盘对一遍的结果，纯值；后台线程算，主线程套用
struct FolderDiskScan {
    var xmpStems: Set<String>?
    var added: [ImageItem]
    var missing: Set<URL>
}

/// 文件夹里的图片列表与当前位置
final class FolderModel {
    private(set) var items: [ImageItem] = []
    private(set) var index: Int = 0
    /// 筛选或有藏起来的文件时存着完整列表，items 只是其中显示的；nil 表示显示全部
    private var unfiltered: [ImageItem]?
    private(set) var filter: PhotoFilter?
    /// 不单独显示的文件（JPG 和 RAW 合并显示时藏起来的那一张），仍在整个文件夹的列表里
    private(set) var hidden: Set<URL> = [] {
        didSet { hiddenIndex = nil }
    }
    /// 按不含扩展名小写路径索引的隐藏搭档，供 O(1) 查询文件名拼接与 RAW+JPG 角标
    private var hiddenIndex: [String: [URL]]?
    /// 打开的文件夹；照片全被删光了也还记着，别处再放进来能接着显示
    private(set) var folderURL: URL?
    /// 当前目录里已存在的 .xmp 旁车文件无扩展名小写集合（列目录时顺带收集，0 额外磁盘探测）
    private(set) var xmpStems: Set<String> = []

    /// 列表里现在只有打开的那一张，整个文件夹还在后台列；这时序号、总数、筛选都不作数
    private(set) var isPartial = false
    /// 访达标签还没读完（文件夹太大，留到后台读）：marked / 颜色标签暂时是空的
    private(set) var tagsPending = false
    /// 标签读完之前用户自己改过的文件，读回来的旧值不覆盖它们
    private var tagTouched = Set<URL>()
    /// 列表结构（谁排第几、有哪些）变一次加一；后台算出来的结果只在它没变时才套用
    private(set) var revision = 0

    func hasSidecar(for url: URL) -> Bool { xmpStems.contains(Rating.sidecarStem(for: url)) }
    func noteSidecarPresent(for url: URL) { xmpStems.insert(Rating.sidecarStem(for: url)) }

    /// 排序方式与方向，跨启动记住；sortReversed 是在该方式自然方向上反过来。
    /// 跟随访达时用 finderSort，不动记住的那个；指定一种排序方式就不再跟随访达
    var sortKey: SortKey {
        get { activeFinder?.key ?? SortKey(rawValue: UserDefaults.standard.integer(forKey: "sortKey")) ?? .name }
        set {
            UserDefaults.standard.set(newValue.rawValue, forKey: "sortKey")
            Self.followsFinder = false
            finderSort = nil
        }
    }
    /// 跟随访达时点「倒序」只对这个文件夹有效，下次打开文件夹又按访达的
    var sortReversed: Bool {
        get { activeFinder?.reversed ?? UserDefaults.standard.bool(forKey: "sortReversed") }
        set {
            if activeFinder != nil { finderSort?.reversed = newValue }
            else { UserDefaults.standard.set(newValue, forKey: "sortReversed") }
        }
    }

    /// 跟随访达的排序：从没选过排序方式的默认跟随，选过的照旧
    static var followsFinder: Bool {
        get {
            let d = UserDefaults.standard
            return d.object(forKey: "sortFollowsFinder") as? Bool ?? (d.object(forKey: "sortKey") == nil)
        }
        set { UserDefaults.standard.set(newValue, forKey: "sortFollowsFinder") }
    }
    /// 跟随访达时，当前文件夹在访达里的排序
    private(set) var finderSort: FinderSort.Order?
    /// 别的窗口里改成了指定排序时，这个窗口也不再按访达的
    private var activeFinder: FinderSort.Order? { finderSort.flatMap { Self.followsFinder ? $0 : nil } }

    /// 打开文件夹、改了设置时重新读一次访达的排序
    func refreshFinderSort() {
        finderSort = Self.followsFinder ? folderURL.map(FinderSort.resolve) : nil
    }

    var count: Int { items.count }
    var current: ImageItem? { items.isEmpty ? nil : items[index] }

    var markedOnly: Bool { filter == .marked }
    /// 整个文件夹的列表，不受筛选影响
    var allItems: [ImageItem] { unfiltered ?? items }
    /// 整个文件夹的张数，不受筛选影响；合并显示的一对算一张
    var totalCount: Int { (unfiltered?.count ?? items.count) - hidden.count }
    var markedCount: Int {
        var n = 0
        for item in unfiltered ?? items where item.marked && (hidden.isEmpty || !hidden.contains(item.url)) { n += 1 }
        return n
    }
    /// 整个文件夹里符合当前筛选条件的张数
    var matchingCount: Int { filter.map { f in allItems.filter { !hidden.contains($0.url) && f.matches($0) }.count } ?? items.count }
    /// 还没读过星级的文件
    var urlsMissingRating: [URL] { allItems.filter { $0.rating == nil }.map(\.url) }

    /// 改列表里某个文件的信息，两份列表一起改
    private func update(_ url: URL, _ change: (inout ImageItem) -> Void) {
        // 要改的几乎总是当前这张或它旁边的：先在当前位置附近找，找不到才整表扫（十几万张时每翻一张都整表比一遍 URL 太慢）
        if let i = Self.nearIndex(of: url, in: items, around: index) {
            change(&items[i])
        } else {
            for i in items.indices where items[i].url == url { change(&items[i]) }
        }
        if var all = unfiltered {
            for i in all.indices where all[i].url == url { change(&all[i]) }
            unfiltered = all
        }
    }

    /// 在 around 附近的 64 张里找这个 URL，找不到返回 nil
    private static func nearIndex(of url: URL, in list: [ImageItem], around: Int) -> Int? {
        guard !list.isEmpty else { return nil }
        let c = min(max(around, 0), list.count - 1)
        for d in 0...64 {
            if c + d < list.count, list[c + d].url == url { return c + d }
            if d > 0, c - d >= 0, list[c - d].url == url { return c - d }
        }
        return nil
    }

    /// 自己写了这些文件（保存裁剪、写星级）：只把它们记的修改时间和大小更新到磁盘上现在的，不扫整个文件夹
    func noteOwnWrites(_ urls: [URL]) {
        for u in urls {
            guard let s = FolderWatcher.stamp(of: u) else { continue }
            let name = u.lastPathComponent, target = u.cleanFileURL.path
            func match(_ item: ImageItem) -> Bool { item.url.lastPathComponent == name && item.url.cleanFileURL.path == target }
            for i in items.indices where match(items[i]) { items[i].modified = s.modified; items[i].fileSize = s.size }
            if var all = unfiltered {
                for i in all.indices where match(all[i]) { all[i].modified = s.modified; all[i].fileSize = s.size }
                unfiltered = all
            }
        }
    }

    /// 被别的软件改过的照片（修改时间或大小和记下的不一样）：更新记录，返回这些文件。
    /// Flipic 自己写星级、旋转造成的变化只更新记录，不算在内
    func takeModifiedOutside(isWriting: (URL) -> Bool = { _ in false }) -> [URL] {
        applyStamps(Self.scanStamps(allItems), isWriting: isWriting)
    }

    /// 逐个读修改时间和大小，返回和记录不一样的；只读传进来的快照，后台线程可以调
    static func scanStamps(_ items: [ImageItem]) -> [(url: URL, stamp: FolderWatcher.Stamp)] {
        var out: [(url: URL, stamp: FolderWatcher.Stamp)] = []
        for item in items {
            guard let s = FolderWatcher.stamp(of: item.url),
                  s.modified != item.modified || s.size != item.fileSize else { continue }
            out.append((item.url, s))
        }
        return out
    }

    /// 套用 scanStamps 的结果；返回其中不是自己写造成的
    func applyStamps(_ changes: [(url: URL, stamp: FolderWatcher.Stamp)], isWriting: (URL) -> Bool = { _ in false }) -> [URL] {
        // 连续改星时，文件事件可能先于 replaceItem 的完成回调到达。此时照片像素和新的星级都要保留。
        func isExternal(_ url: URL, _ stamp: FolderWatcher.Stamp) -> Bool {
            !isWriting(url) && !FolderWatcher.isOwnWrite(url, stamp)
        }
        var changed: [URL] = []
        if changes.count <= 32 {
            for (u, s) in changes {
                let external = isExternal(u, s)
                update(u) {
                    $0.modified = s.modified
                    $0.fileSize = s.size
                    if external { $0.rating = nil }
                }
                if external { changed.append(u) }
            }
            return changed
        }
        // 一下子改了很多：整个列表只扫一遍
        var map: [URL: FolderWatcher.Stamp] = [:]
        for (u, s) in changes { map[u] = s; if isExternal(u, s) { changed.append(u) } }
        let external = Set(changed)
        func apply(_ arr: inout [ImageItem]) {
            for i in arr.indices {
                guard let s = map[arr[i].url] else { continue }
                arr[i].modified = s.modified
                arr[i].fileSize = s.size
                if external.contains(arr[i].url) { arr[i].rating = nil }
            }
        }
        apply(&items)
        if var all = unfiltered { apply(&all); unfiltered = all }
        return changed
    }

    func setMarked(_ on: Bool, url: URL) {
        if tagsPending { tagTouched.insert(url) }
        update(url) { $0.marked = on }
    }
    func setRating(_ rating: Int?, url: URL) { update(url) { $0.rating = rating } }
    func setTagColors(_ colors: TagColorSet, url: URL) {
        if tagsPending { tagTouched.insert(url) }
        update(url) { $0.tagColors = colors }
    }
    /// 这些文件现在各有哪几种颜色标签（一次扫整个列表）
    func tagColors(for urls: [URL]) -> [URL: TagColorSet] {
        let want = Set(urls)
        var map: [URL: TagColorSet] = [:]
        for item in allItems where want.contains(item.url) { map[item.url] = item.tagColors }
        return map
    }

    /// 合并显示时如果只移走可见的那张，留下的同名搭档需要重新显示。
    func removeTransferred(_ urls: Set<URL>) {
        guard !hidden.isEmpty else { remove(urls: urls); return }
        let stems = Set(urls.subtracting(hidden).map { $0.deletingPathExtension().path.lowercased() })
        remove(urls: urls)
        guard !stems.isEmpty, !hidden.isEmpty else { return }
        let remaining = hidden.filter { !stems.contains($0.deletingPathExtension().path.lowercased()) }
        if remaining.count != hidden.count { setHidden(remaining) }
    }

    /// 当前照片也移走时，停在它后面第一张留下的照片。多选可能同时移走焦点之前的照片。
    func remove(urls: Set<URL>) {
        let removedBefore = items.prefix(index).reduce(into: 0) { count, item in
            if urls.contains(item.url) { count += 1 }
        }
        revision += 1
        items.removeAll { urls.contains($0.url) }
        unfiltered?.removeAll { urls.contains($0.url) }
        hidden.subtract(urls)
        index = min(index - removedBefore, max(items.count - 1, 0))
    }

    @discardableResult
    func setMarkedOnly(_ on: Bool) -> Bool { setFilter(on ? .marked : nil) }

    /// 换筛选条件（nil 显示全部）。当前这张不符合就跳到它后面第一张符合的；一张都不符合返回 false、列表不变。
    /// 筛选中取消标记或改了星级的照片先留在列表里，下次切换时才拿掉，免得看着看着画面突然换了
    @discardableResult
    func setFilter(_ f: PhotoFilter?) -> Bool {
        // 整个文件夹还没列完时筛不出结果
        guard !isPartial else { return false }
        let all = allItems
        if let f, !all.contains(where: { isVisible($0, f) }) { return false }
        let cur = current?.url
        filter = f
        rebuild(all, keeping: cur)
        return true
    }

    /// 换一组藏起来的文件；keeping 指定的文件要是被藏了，就停在它后面第一张显示的
    func setHidden(_ h: Set<URL>, keeping: URL? = nil) {
        let all = allItems
        let cur = keeping ?? current?.url
        hidden = h
        rebuild(all, keeping: cur)
    }

    /// 当前显示的 shown 换成藏起来的 other（同一对 JPG / RAW 互换），位置不变
    func swapVisible(_ shown: URL, for other: URL) {
        guard hidden.contains(other), let item = allItems.first(where: { $0.url == other }),
              let i = items.firstIndex(where: { $0.url == shown }) else { return }
        hidden.remove(other)
        hidden.insert(shown)
        items[i] = item
    }

    /// O(1) 查询这张照片合并隐藏的同名搭档（如 JPG 对应的 CR3 / NEF）
    func hiddenPartners(of url: URL) -> [URL] {
        guard !hidden.isEmpty else { return [] }
        if hiddenIndex == nil {
            var idx: [String: [URL]] = [:]
            idx.reserveCapacity(hidden.count)
            for u in hidden {
                idx[u.deletingPathExtension().path.lowercased(), default: []].append(u)
            }
            for k in idx.keys where (idx[k]?.count ?? 0) > 1 {
                idx[k]?.sort { $0.path < $1.path }
            }
            hiddenIndex = idx
        }
        return hiddenIndex?[url.deletingPathExtension().path.lowercased()] ?? []
    }

    /// 列表里这些文件，加上它们藏起来的同名搭档（导出、移动时一起带走）
    func withHiddenPartners(_ urls: [URL]) -> [URL] {
        Self.withHiddenPartners(urls, hidden: hidden)
    }

    static func withHiddenPartners(_ urls: [URL], hidden: Set<URL>) -> [URL] {
        guard !hidden.isEmpty else { return urls }
        let keys = Set(urls.map { $0.deletingPathExtension().path.lowercased() })
        return urls + hidden.filter { keys.contains($0.deletingPathExtension().path.lowercased()) }.sorted { $0.path < $1.path }
    }

    private func isVisible(_ item: ImageItem, _ f: PhotoFilter?) -> Bool {
        !hidden.contains(item.url) && (f?.matches(item) ?? true)
    }

    private func rebuild(_ all: [ImageItem], keeping cur: URL?) {
        revision += 1
        if filter == nil && hidden.isEmpty {
            items = all
            unfiltered = nil
        } else {
            unfiltered = all
            items = all.filter { isVisible($0, filter) }
            #if FLIPIC_PRO
            if case .content(let m) = filter { items = m.ranked(items) }
            #endif
        }
        guard let cur, let start = all.firstIndex(where: { $0.url == cur }) else {
            index = 0
            return
        }
        let order = Array(all[start...]) + Array(all[..<start])
        let target = order.first { isVisible($0, filter) }?.url
        index = target.flatMap { u in items.firstIndex { $0.url == u } } ?? 0
    }

    /// 按拍摄时间排序但还有文件没读 EXIF
    var needsCaptureDates: Bool {
        sortKey == .captureDate && items.contains { $0.captureDate == nil }
    }

    private static let resourceKeys: [URLResourceKey] = [.contentModificationDateKey, .creationDateKey, .fileSizeKey, .tagNamesKey, .addedToDirectoryDateKey]
    /// exFAT / FAT / NTFS / 网络盘没有原生扩展属性与 addedDate，只取原生目录项里的修改时间/创建时间/大小，避免触发 AppleDouble (._*) 寻道
    private static let fastResourceKeys: [URLResourceKey] = [.contentModificationDateKey, .creationDateKey, .fileSizeKey]

    private static func enumerationKeys(for folderURL: URL) -> (keys: [URLResourceKey], skipTags: Bool) {
        if Volumes.skipsFinderTags(for: folderURL) { return (fastResourceKeys, true) }
        return (resourceKeys, false)
    }

    /// 传文件夹则列出其中全部图片；传文件则打开其所在文件夹并定位到该文件
    @discardableResult
    func open(url: URL) -> Bool {
        let plan = prepareOpen(url: url)
        adopt(Self.list(plan))
        return !items.isEmpty
    }

    /// 打开的第一步（主线程）：定好文件夹、目标文件、排序方式。之后 list 可以放到后台跑
    func prepareOpen(url: URL) -> FolderOpenPlan {
        var isDir: ObjCBool = false
        FileManager.default.fileExists(atPath: url.path, isDirectory: &isDir)
        // 文件夹与目标文件统一用规整后的路径，否则 /private/tmp 与 /tmp 会被当成两个文件
        let std = url.cleanFileURL
        let folderURL = isDir.boolValue ? std : std.deletingLastPathComponent()
        let target: URL? = isDir.boolValue ? nil : std
        // 同一个文件夹重新列（批量改名后）时，跟随访达下手动点的倒序留着
        let previous = self.folderURL == folderURL ? finderSort : nil
        self.folderURL = folderURL
        refreshFinderSort()
        if let previous, finderSort?.key == previous.key { finderSort = previous }
        return FolderOpenPlan(folderURL: folderURL, target: target, sort: sortSpec)
    }

    /// 测试用：给列目录加一段人为的延迟，模拟慢盘
    nonisolated(unsafe) static var debugListDelay: TimeInterval = 0
    /// 文件夹不超过这个数就在列目录的同一趟里把访达标签读完；更大的留给后台
    nonisolated(unsafe) static var inlineTagLimit = 6000
    /// 列目录每读到这么多项报一次进度
    nonisolated(unsafe) static var listProgressStep = 1000

    private static let resourceKeysNoTags: [URLResourceKey] = [.contentModificationDateKey, .creationDateKey, .fileSizeKey, .addedToDirectoryDateKey]

    /// 列目录、建条目、排序，不碰任何实例状态，后台线程可以调。
    /// deferTags：批量列目录时不要访达标签（每个文件多一次 getxattr，十几万张要好几秒），
    /// 不超过 inlineTagLimit 张的文件夹马上补读，更大的 tagsPending 留给后台
    /// progress：每读到一批目录项报一次已读到的个数（后台线程上调），给「正在读取」提示用
    static func list(_ plan: FolderOpenPlan, deferTags: Bool = false, progress: ((Int) -> Void)? = nil) -> FolderListing {
        if debugListDelay > 0 { Thread.sleep(forTimeInterval: debugListDelay) }
        let folderURL = plan.folderURL, target = plan.target
        let skipTags = Volumes.skipsFinderTags(for: folderURL)
        let keys = skipTags ? fastResourceKeys : (deferTags ? resourceKeysNoTags : resourceKeys)
        let keySet = Set(keys)
        // 列目录时一并取回时间、大小，并顺带收集现有 .xmp 旁车名（零额外磁盘探测）
        let allEntries: [URL]
        if let progress {
            // 一项一项往外拿，才报得出进度；contentsOfDirectory 要等整个目录读完才返回
            var acc: [URL] = []
            let h = Volumes.hiddenSkipOptions(for: folderURL)
            if let e = FileManager.default.enumerator(at: folderURL, includingPropertiesForKeys: keys,
                                                      options: h.options.union(.skipsSubdirectoryDescendants)) {
                for case let u as URL in e {
                    if h.filterDotNames, u.lastPathComponent.hasPrefix(".") { continue }
                    acc.append(u)
                    if acc.count % listProgressStep == 0 { progress(acc.count) }
                }
            }
            allEntries = acc
        } else {
            allEntries = (try? Volumes.visibleContents(of: folderURL, keys: keys)) ?? []
        }
        var stems = Set<String>()
        var urls: [URL] = []
        var values: [URLResourceValues?] = []
        urls.reserveCapacity(allEntries.count)
        values.reserveCapacity(allEntries.count)
        var hasMov = false
        for raw in allEntries {
            let name = raw.lastPathComponent
            let lower = name.lowercased()
            if lower.hasSuffix(".xmp") {
                stems.insert(Rating.sidecarStem(for: raw))
            } else if isListable(name) {
                if lower.hasSuffix(".mov") { hasMov = true }
                urls.append(folderURL.appendingPathComponent(name, isDirectory: false))
                values.append(try? raw.resourceValues(forKeys: keySet))
            }
        }
        if let target, !urls.contains(target) { urls.append(target); values.append(nil) }
        if hasMov {
            let kept = Video.dropLiveCompanions(urls)
            if kept.count != urls.count {
                let keep = Set(kept)
                var u2: [URL] = [], v2: [URLResourceValues?] = []
                for (i, u) in urls.enumerated() where keep.contains(u) { u2.append(u); v2.append(values[i]) }
                urls = u2; values = v2
            }
        }

        // 存储卡上的标记记在这台电脑里（CardMarks），列目录时一并并进来；原生支持标签的卷照常读访达标签
        let card = CardMarks.markedNames(inFolder: folderURL)
        let tagsNow = deferTags && !skipTags && urls.count <= inlineTagLimit
        var items: [ImageItem] = []
        items.reserveCapacity(urls.count)
        for (i, u) in urls.enumerated() {
            var item = makeItem(u, prefetched: values[i], keySet: keySet, skipTags: skipTags, card: card)
            if tagsNow, let names = (try? u.resourceValues(forKeys: [.tagNamesKey]))?.tagNames {
                applyTagNames(names, to: &item)
            }
            items.append(item)
        }
        items.sort(by: plan.sort.before)
        return FolderListing(folderURL: folderURL, target: target, sort: plan.sort, items: items, xmpStems: stems,
                             tagsPending: deferTags && !skipTags && !tagsNow)
    }

    private static func applyTagNames(_ names: [String]?, to item: inout ImageItem) {
        item.marked = item.marked || Marks.isMarked(tagNames: names)
        item.tagColors = FinderTags.colors(fromTagNames: names)
    }

    /// 装上完整列表（新打开一个文件夹）。目标文件成为当前项
    func adopt(_ l: FolderListing) {
        revision += 1
        xmpStems = l.xmpStems
        items = l.items
        unfiltered = nil
        filter = nil
        hidden = []
        isPartial = false
        tagsPending = l.tagsPending
        tagTouched = []
        index = l.target.flatMap { t in items.firstIndex { $0.url == t } } ?? 0
    }

    /// 打开文件夹时列表还在后台列：先清空，文件夹地址留着
    func clearItemsKeepingFolder() {
        revision += 1
        items = []
        unfiltered = nil
        filter = nil
        hidden = []
        index = 0
        isPartial = true
        tagsPending = false
        tagTouched = []
        xmpStems = []
    }

    /// 整个文件夹还在后台列时，先只放打开的这一张，让它马上上屏
    func openSingle(_ plan: FolderOpenPlan) {
        guard let t = plan.target else { return }
        revision += 1
        let skipTags = Volumes.skipsFinderTags(for: plan.folderURL)
        items = [Self.makeItem(t, skipTags: skipTags, card: CardMarks.markedNames(inFolder: plan.folderURL))]
        unfiltered = nil
        filter = nil
        hidden = []
        index = 0
        isPartial = true
        tagsPending = false
        tagTouched = []
        var stems = Set<String>()
        for ext in ["xmp", "XMP"] {
            let side = t.deletingPathExtension().appendingPathExtension(ext)
            if FileManager.default.fileExists(atPath: side.path) { stems.insert(Rating.sidecarStem(for: side)) }
        }
        xmpStems = stems
    }

    /// 后台列完了：换成完整列表，当前这张还是当前这张，等待期间它被改过的信息带过去
    func adoptFull(_ l: FolderListing) {
        let cur = current
        var all = l.items
        var idx: Int?
        if let c = cur {
            idx = all.firstIndex { $0.url == c.url }
            if let i = idx {
                all[i].pixelSize = c.pixelSize
                all[i].captureDate = c.captureDate ?? all[i].captureDate
                all[i].rating = c.rating ?? all[i].rating
                if tagTouched.contains(c.url) { all[i].marked = c.marked; all[i].tagColors = c.tagColors }
            }
        } else if let t = l.target, !FileManager.default.fileExists(atPath: t.path) {
            // 等待期间这一张被删掉了：列表里不留它
            all.removeAll { $0.url == t }
        }
        revision += 1
        xmpStems.formUnion(l.xmpStems)
        items = all
        unfiltered = nil
        filter = nil
        hidden = []
        index = idx ?? 0
        isPartial = false
        tagsPending = l.tagsPending
        if !l.tagsPending { tagTouched = [] }
    }

    /// 后台读访达标签：只返回带标签的文件（绝大多数没有）。下标对的是传进来的这份列表
    static func readTags(of urls: [URL], isCancelled: @escaping () -> Bool) -> [(index: Int, url: URL, names: [String])] {
        let lock = NSLock()
        var found: [(index: Int, url: URL, names: [String])] = []
        let chunk = 2000
        let chunks = (urls.count + chunk - 1) / chunk
        DispatchQueue.concurrentPerform(iterations: chunks) { c in
            guard !isCancelled() else { return }
            var local: [(index: Int, url: URL, names: [String])] = []
            for i in (c * chunk)..<min((c + 1) * chunk, urls.count) {
                if let names = (try? urls[i].resourceValues(forKeys: [.tagNamesKey]))?.tagNames, !names.isEmpty {
                    local.append((i, urls[i], names))
                }
            }
            lock.lock(); found.append(contentsOf: local); lock.unlock()
        }
        return found
    }

    /// 套用后台读回的标签。传进来的下标对的是读的时候那份列表；列表没动就直接按下标，动过就按路径找
    func applyTags(_ found: [(index: Int, url: URL, names: [String])], revisionAtRead: Int) {
        let aligned = revision == revisionAtRead
        var byURL: [URL: Int]?
        func apply(_ arr: inout [ImageItem], aligned: Bool) {
            for f in found where !tagTouched.contains(f.url) {
                var i: Int?
                if aligned, arr.indices.contains(f.index), arr[f.index].url == f.url { i = f.index }
                else {
                    if byURL == nil { byURL = Dictionary(arr.enumerated().map { ($1.url, $0) }, uniquingKeysWith: { a, _ in a }) }
                    i = byURL?[f.url]
                }
                if let i { Self.applyTagNames(f.names, to: &arr[i]) }
            }
        }
        apply(&items, aligned: aligned)
        if var all = unfiltered {
            byURL = nil
            apply(&all, aligned: false)
            unfiltered = all
        }
        tagsPending = false
        tagTouched = []
        // 筛选开着（比如已标记）时，读回来的标签可能改变谁该显示
        if filter != nil || !hidden.isEmpty { rebuild(allItems, keeping: current?.url) }
    }

    /// 回到开始页：清空列表
    /// 列表里显示的文件：图片，加上系统能播的视频（设置里可以关）
    static func isListable(_ name: String) -> Bool {
        ImageLoader.isSupportedExtension(name) || (Video.enabled && Video.isVideoName(name))
    }

    private static func makeItem(_ u: URL, prefetched: URLResourceValues? = nil, keySet: Set<URLResourceKey>? = nil,
                                 skipTags: Bool = false, card: Set<String>? = nil) -> ImageItem {
        let v = prefetched ?? (try? u.resourceValues(forKeys: keySet ?? Set(resourceKeys)))
        let tags = skipTags ? nil : v?.tagNames
        return ImageItem(url: u, pixelSize: nil, modified: v?.contentModificationDate,
                         created: v?.creationDate, fileSize: v?.fileSize ?? 0,
                         marked: Marks.isMarked(tagNames: tags) || (card?.contains(CardMarks.normalized(u.lastPathComponent)) ?? false),
                         tagColors: FinderTags.colors(fromTagNames: tags), added: v?.addedToDirectoryDate)
    }

    /// 和磁盘对一遍：别处新放进来的照片按当前排序插进列表，当前这张不动。
    /// 不见了的文件（删掉、改名、移走）返回在 missing 里；removing 为 true 时才从列表拿掉。
    /// 有的软件存盘是先删再写，看到不见了先别急着拿，过一会儿再对一次
    func syncWithDisk(removing: Bool) -> (added: [URL], missing: Set<URL>) {
        guard let folderURL, let scan = Self.scanDisk(folderURL: folderURL, known: allItems) else { return ([], []) }
        return applyScan(scan, removing: removing, incremental: false)
    }

    /// 读目录对一遍，不碰实例状态，后台线程可以调。列不出目录（桌面、文稿还没获准访问，App Store 版只拿到这一个文件的权限）时返回 nil：
    /// 以前这里当成空目录，正在看的照片被认成「不见了」，0.8 秒后被拿掉，退回开始页。
    /// lean：文件夹很大时只读文件名对一遍，只给新来的文件取时间大小（已有文件的改动由 scanStamps 管）
    static func scanDisk(folderURL: URL, known: [ImageItem], lean: Bool = false) -> FolderDiskScan? {
        let skipTags = Volumes.skipsFinderTags(for: folderURL)
        if lean {
            guard let names = try? FileManager.default.contentsOfDirectory(atPath: folderURL.path) else { return nil }
            var stems = Set<String>()
            var listed: [String] = []
            var hasMov = false
            for name in names where !name.hasPrefix(".") {
                let lower = name.lowercased()
                if lower.hasSuffix(".xmp") { stems.insert(Rating.sidecarStem(for: URL(fileURLWithPath: name, isDirectory: false))) }
                else if isListable(name) { listed.append(name); if lower.hasSuffix(".mov") { hasMov = true } }
            }
            var onDisk = Set(listed)
            if hasMov {
                let kept = Video.dropLiveCompanions(listed.map { folderURL.appendingPathComponent($0, isDirectory: false) })
                onDisk = Set(kept.map(\.lastPathComponent))
            }
            var knownNames = Set<String>()
            knownNames.reserveCapacity(known.count)
            var missing = Set<URL>()
            for item in known {
                let n = item.url.lastPathComponent
                knownNames.insert(n)
                if !onDisk.contains(n), !FileManager.default.fileExists(atPath: item.url.path) { missing.insert(item.url) }
            }
            let addedURLs = onDisk.subtracting(knownNames).map { folderURL.appendingPathComponent($0, isDirectory: false) }
                .sorted { $0.path < $1.path }
            let card = CardMarks.markedNames(inFolder: folderURL)
            let added = addedURLs.map { makeItem($0, keySet: Set(skipTags ? fastResourceKeys : resourceKeys), skipTags: skipTags, card: card) }
            return FolderDiskScan(xmpStems: stems, added: added, missing: missing)
        }
        let (keys, _) = enumerationKeys(for: folderURL)
        let keySet = Set(keys)
        guard let listed = try? Volumes.visibleContents(of: folderURL, keys: keys) else { return nil }
        var stems = Set<String>()
        var prefetched: [URL: URLResourceValues] = [:]
        var mapped: [URL] = []
        for raw in listed {
            let name = raw.lastPathComponent
            if name.lowercased().hasSuffix(".xmp") {
                stems.insert(Rating.sidecarStem(for: raw))
            } else if isListable(name) {
                let canonical = folderURL.appendingPathComponent(name, isDirectory: false)
                mapped.append(canonical)
                if let v = try? raw.resourceValues(forKeys: keySet) { prefetched[canonical] = v }
            }
        }
        let onDisk = Set(Video.dropLiveCompanions(mapped))
        let knownURLs = Set(known.map(\.url))
        // 目录里没列出来、但按路径还在的（比如只拿到单个文件的权限）不算不见了
        let missing = knownURLs.subtracting(onDisk).filter { !FileManager.default.fileExists(atPath: $0.path) }
        let addedURLs = onDisk.subtracting(knownURLs).sorted { $0.path < $1.path }
        let card = addedURLs.isEmpty ? nil : CardMarks.markedNames(inFolder: folderURL)
        let added = addedURLs.map { makeItem($0, prefetched: prefetched[$0], keySet: keySet, skipTags: skipTags, card: card) }
        return FolderDiskScan(xmpStems: stems, added: added, missing: missing)
    }

    /// 套用 scanDisk 的结果。incremental：新来的不整表重排，调用方用 mergeAdded 分批插进去（文件夹很大时）
    func applyScan(_ scan: FolderDiskScan, removing: Bool, incremental: Bool) -> (added: [URL], missing: Set<URL>) {
        if let s = scan.xmpStems { xmpStems = s }
        if removing, !scan.missing.isEmpty { remove(urls: scan.missing) }
        if !incremental, !scan.added.isEmpty {
            let cur = current?.url
            rebuild(allItems + scan.added, keeping: cur)
            resort(keeping: cur ?? current?.url)
        }
        return (scan.added.map(\.url), scan.missing)
    }

    /// 新来的文件按当前排序插进已排好的列表，当前这张不动。
    /// 不整表重排：每张只做一次二分查找，再一趟拼出新数组
    func mergeAdded(_ added: [ImageItem]) {
        guard !added.isEmpty else { return }
        let cur = current?.url
        let spec = sortSpec
        let base = allItems
        let sortedNew = added.sorted(by: spec.before)
        var merged: [ImageItem] = []
        merged.reserveCapacity(base.count + sortedNew.count)
        var j = 0
        for n in sortedNew {
            var lo = j, hi = base.count
            while lo < hi {
                let mid = (lo + hi) / 2
                if spec.before(base[mid], n) { lo = mid + 1 } else { hi = mid }
            }
            merged.append(contentsOf: base[j..<lo])
            merged.append(n)
            j = lo
        }
        merged.append(contentsOf: base[j...])
        rebuild(merged, keeping: cur)
    }

    /// 后台排好的顺序（下标对的是传进去那份 allItems）；revision 没变时用 applyOrder 套上
    static func sortedOrder(of items: [ImageItem], by spec: SortSpec) -> [Int] {
        Array(items.indices).sorted { spec.before(items[$0], items[$1]) }
    }

    func applyOrder(_ order: [Int], revisionAtSort: Int, keeping cur: URL?) -> Bool {
        let all = allItems
        guard revision == revisionAtSort, order.count == all.count else { return false }
        rebuild(order.map { all[$0] }, keeping: cur)
        return true
    }

    func clear() {
        revision += 1
        isPartial = false
        tagsPending = false
        tagTouched = []
        folderURL = nil
        items = []
        unfiltered = nil
        filter = nil
        hidden = []
        index = 0
    }

    /// 当前排序（方式 + 方向）
    var sortSpec: SortSpec { SortSpec(key: sortKey, descending: sortKey.largestFirst != sortReversed) }

    /// 按当前排序方式重排，keeping 指定的文件保持为当前项
    func resort(keeping url: URL?) {
        revision += 1
        let spec = sortSpec
        items.sort(by: spec.before)
        unfiltered?.sort(by: spec.before)
        #if FLIPIC_PRO
        if case .content(let m) = filter { items = m.ranked(items) }
        #endif
        index = url.flatMap { u in items.firstIndex { $0.url == u } } ?? 0
    }

    /// 后台读拍摄时间用：返回尚未读取的文件
    func urlsMissingCaptureDate() -> [URL] {
        (unfiltered ?? items).filter { $0.captureDate == nil }.map(\.url)
    }

    func setCaptureDates(_ dates: [URL: Date]) {
        for i in items.indices {
            if let d = dates[items[i].url] { items[i].captureDate = d }
        }
        if var all = unfiltered {
            for i in all.indices {
                if let d = dates[all[i].url] { all[i].captureDate = d }
            }
            unfiltered = all
        }
    }

    /// 只读文件头的 EXIF 拍摄时间，没有则用修改时间
    static func readCaptureDate(url: URL, fallback: Date?) -> Date {
        if let src = CGImageSourceCreateWithURL(url as CFURL, [kCGImageSourceShouldCache: false] as CFDictionary),
           let props = CGImageSourceCopyPropertiesAtIndex(src, 0, nil) as? [String: Any] {
            let exif = props[kCGImagePropertyExifDictionary as String] as? [String: Any]
            let tiff = props[kCGImagePropertyTIFFDictionary as String] as? [String: Any]
            let raw = (exif?[kCGImagePropertyExifDateTimeOriginal as String] as? String)
                ?? (exif?[kCGImagePropertyExifDateTimeDigitized as String] as? String)
                ?? (tiff?[kCGImagePropertyTIFFDateTime as String] as? String)
            if let raw, let d = exifDateFormatter.date(from: raw) { return d }
        }
        return fallback ?? .distantPast
    }

    private static let exifDateFormatter: DateFormatter = {
        let f = DateFormatter()
        f.dateFormat = "yyyy:MM:dd HH:mm:ss"
        f.locale = Locale(identifier: "en_US_POSIX")
        return f
    }()

    func go(_ delta: Int) {
        guard !items.isEmpty else { return }
        index = (index + delta + items.count) % items.count
    }

    func jump(to i: Int) {
        guard items.indices.contains(i) else { return }
        index = i
    }

    func url(atOffset offset: Int) -> URL? {
        guard !items.isEmpty else { return nil }
        let i = (index + offset + items.count) % items.count
        return items[i].url
    }

    func setCurrentPixelSize(_ size: CGSize) {
        guard items.indices.contains(index) else { return }
        items[index].pixelSize = size
    }

    /// 当前文件已重命名后更新列表中的路径（不重扫目录）
    func renameCurrent(to newName: String) {
        guard items.indices.contains(index) else { return }
        let old = items[index].url
        update(old) { item in
            item = ImageItem(url: item.url.deletingLastPathComponent().appendingPathComponent(newName),
                             pixelSize: item.pixelSize, modified: item.modified, created: item.created,
                             fileSize: item.fileSize, captureDate: item.captureDate, marked: item.marked, rating: item.rating,
                             tagColors: item.tagColors, added: item.added)
        }
    }

    /// 当前项已移入废纸篓后从列表移除，返回是否还有剩余
    @discardableResult
    func removeCurrent() -> Bool {
        guard items.indices.contains(index) else { return false }
        let url = items[index].url
        revision += 1
        items.remove(at: index)
        unfiltered?.removeAll { $0.url == url }
        index = min(index, max(items.count - 1, 0))
        return !items.isEmpty
    }
}
