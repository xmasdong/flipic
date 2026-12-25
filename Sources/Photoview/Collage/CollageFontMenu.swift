import AppKit

/// 文字面板的字体菜单：最近使用的字体族（持久化），以及按字体自身样式显示的菜单标题。
enum CollageFontLibrary {
    static let recentKey = "collage.recentFontFamilies"
    static let recentLimit = 8

    /// 已安装的字体族，按本地化标准排序。进程内缓存。
    static let installedFamilies: [String] = {
        NSFontManager.shared.availableFontFamilies.sorted { $0.localizedStandardCompare($1) == .orderedAscending }
    }()
    private static let installedSet = Set(installedFamilies)

    /// 最近使用，新的在前；已卸载的字体不返回（但仍保留在存储里，重新安装后会回来）。
    static var recent: [String] {
        stored.filter { installedSet.contains($0) }
    }

    static var stored: [String] {
        UserDefaults.standard.stringArray(forKey: recentKey) ?? []
    }

    /// 记录一次应用：传入 PostScript 名，系统字体和未知字体忽略。
    static func noteUsed(postScriptName: String) {
        guard let family = NSFont(name: postScriptName, size: 12)?.familyName else { return }
        noteUsed(family: family)
    }

    static func noteUsed(family: String) {
        guard installedSet.contains(family) else { return }
        var list = stored.filter { $0 != family }
        list.insert(family, at: 0)
        UserDefaults.standard.set(Array(list.prefix(recentLimit)), forKey: recentKey)
    }

    static func resetRecent() { UserDefaults.standard.removeObject(forKey: recentKey) }

    private static let lock = NSLock()
    private static var fontCache: [String: CTFont?] = [:]
    private static var prewarming = false

    static var isPrewarming: Bool { lock.lock(); defer { lock.unlock() }; return prewarming }
    static func dropTitleCache() { lock.lock(); fontCache = [:]; lock.unlock() }

    /// 后台预热：CTFont 可在线程间使用，打开面板时字体基本已经准备好。
    static func prewarm() {
        lock.lock()
        let busy = prewarming || fontCache.count >= installedFamilies.count
        if !busy { prewarming = true }
        lock.unlock()
        guard !busy else { return }
        let families = installedFamilies
        DispatchQueue.global(qos: .userInitiated).async {
            for family in families { _ = menuFont(family) }
            lock.lock(); prewarming = false; lock.unlock()
        }
    }

    private static let menuSize = NSFont.menuFont(ofSize: 0).pointSize

    /// 族名自己的字体；符号字体等画不出自己名字的返回 nil。线程安全。
    private static func menuFont(_ family: String) -> CTFont? {
        lock.lock()
        if let hit = fontCache[family] { lock.unlock(); return hit }
        lock.unlock()
        let desc = CTFontDescriptorCreateWithAttributes([kCTFontFamilyNameAttribute: family] as CFDictionary)
        let font = CTFontCreateWithFontDescriptor(desc, menuSize, nil)
        let usable: CTFont? = canRender(family, with: font) ? font : nil
        lock.lock(); fontCache[family] = usable; lock.unlock()
        return usable
    }

    /// 用字体自己的样式写出族名；读不出字形的退回系统字体。
    static func styledTitle(_ family: String) -> NSAttributedString {
        let font = menuFont(family).map { $0 as NSFont } ?? NSFont.menuFont(ofSize: 0)
        return NSAttributedString(string: family, attributes: [.font: font])
    }

    /// 字体能画出自己的名字（符号字体、图标字体通常不行）。
    private static func canRender(_ family: String, with font: CTFont) -> Bool {
        let chars = Array(family.utf16.prefix(8))
        guard !chars.isEmpty else { return false }
        var glyphs = [CGGlyph](repeating: 0, count: chars.count)
        guard CTFontGetGlyphsForCharacters(font, chars, &glyphs, chars.count) else { return false }
        return true
    }
}

/// 字体下拉菜单的内容和惰性样式。菜单条目 tag：1 = 系统字体，2 = 最近使用里的字体，0 = 全部字体里的字体。
final class CollageFontMenuController: NSObject, NSMenuDelegate {
    static let systemTag = 1
    static let recentTag = 2
    static let headerTag = 3
    private weak var popup: NSPopUpButton?
    private var styled = false
    private var shownRecent: [String] = []
    private var menuOpen = false
    private var committedThisOpen = false

    /// 展开/悬停/关闭回调：用于在菜单打开浏览字体时实时预览画布上的文字。
    var onMenuWillOpen: (() -> Void)?
    var onHoverFamily: ((_ family: String?, _ isSystem: Bool) -> Void)?
    var onMenuDidClose: ((_ committed: Bool) -> Void)?

    func markCommitted() { committedThisOpen = true }

    func attach(to popup: NSPopUpButton) {
        self.popup = popup
        popup.menu?.delegate = self
        CollageFontLibrary.prewarm()
    }

    /// 重建菜单并保持当前选中的字体族；family 为 nil 表示系统字体。
    func rebuild(selecting family: String?) {
        guard let popup else { return }
        styled = false
        popup.removeAllItems()
        let recent = CollageFontLibrary.recent
        shownRecent = recent
        if !recent.isEmpty {
            let header = NSMenuItem(title: L10n.t("collage.edit.recentFonts", "最近使用"), action: nil, keyEquivalent: "")
            header.isEnabled = false
            header.tag = Self.headerTag
            popup.menu?.addItem(header)
            for name in recent {
                let item = NSMenuItem(title: name, action: nil, keyEquivalent: "")
                item.tag = Self.recentTag
                popup.menu?.addItem(item)
            }
            popup.menu?.addItem(.separator())
        }
        let system = NSMenuItem(title: L10n.t("collage.edit.systemFont", "系统字体"), action: nil, keyEquivalent: "")
        system.tag = Self.systemTag
        popup.menu?.addItem(system)
        for name in CollageFontLibrary.installedFamilies {
            popup.menu?.addItem(NSMenuItem(title: name, action: nil, keyEquivalent: ""))
        }
        select(family: family)
    }

    func rebuildIfRecentChanged() {
        guard shownRecent != CollageFontLibrary.recent else { return }
        let family = isSystemSelected ? nil : popup?.titleOfSelectedItem
        rebuild(selecting: family)
    }

    /// 选中某个字体族（优先全部字体里的那一项，避免和「最近使用」重复高亮）；找不到则选系统字体。
    @discardableResult
    func select(family: String?) -> Bool {
        guard let popup else { return false }
        if let family, let item = popup.itemArray.first(where: { $0.tag == 0 && $0.title == family }) {
            popup.select(item)
            applyStyle(to: item)
            return true
        }
        if let item = popup.itemArray.first(where: { $0.tag == Self.systemTag }) { popup.select(item) }
        return family == nil
    }

    var isSystemSelected: Bool { popup?.selectedItem?.tag == Self.systemTag }

    private func applyStyle(to item: NSMenuItem) {
        guard item.tag != Self.systemTag, item.isEnabled, item.attributedTitle == nil else { return }
        item.attributedTitle = CollageFontLibrary.styledTitle(item.title)
    }

    /// 第一次展开时给所有条目套上字体自己的样式（有缓存，之后几乎没有开销）。
    func menuNeedsUpdate(_ menu: NSMenu) {
        guard !styled else { return }
        styled = true
        for item in menu.items { applyStyle(to: item) }
    }

    func menuWillOpen(_ menu: NSMenu) {
        menuOpen = true
        committedThisOpen = false
        onMenuWillOpen?()
    }

    func menu(_ menu: NSMenu, willHighlight item: NSMenuItem?) {
        guard menuOpen, let item, item.isEnabled, !item.isSeparatorItem, item.tag != Self.headerTag else { return }
        if item.tag == Self.systemTag {
            onHoverFamily?(nil, true)
        } else {
            onHoverFamily?(item.title, false)
        }
    }

    func menuDidClose(_ menu: NSMenu) {
        menuOpen = false
        // NSPopUpButton 的 action 在 menuDidClose 之后触发，延后一个主队列循环以区分「选中」与「取消」
        DispatchQueue.main.async { [weak self] in
            guard let self else { return }
            let committed = self.committedThisOpen
            self.committedThisOpen = false
            self.onMenuDidClose?(committed)
        }
    }
}

/// 通用菜单悬停预览代理：用于字形、字号快捷菜单、行距快捷菜单等。
final class CollageHoverMenuDelegate: NSObject, NSMenuDelegate {
    private var isOpen = false
    private var committed = false
    var onWillOpen: (() -> Void)?
    var onHighlight: ((NSMenuItem) -> Void)?
    var onDidClose: ((Bool) -> Void)?

    func markCommitted() { committed = true }

    func menuWillOpen(_ menu: NSMenu) {
        isOpen = true
        committed = false
        onWillOpen?()
    }

    func menu(_ menu: NSMenu, willHighlight item: NSMenuItem?) {
        guard isOpen, let item, item.isEnabled, !item.isSeparatorItem else { return }
        onHighlight?(item)
    }

    func menuDidClose(_ menu: NSMenu) {
        isOpen = false
        DispatchQueue.main.async { [weak self] in
            guard let self else { return }
            let ok = self.committed
            self.committed = false
            self.onDidClose?(ok)
        }
    }
}
