import AppKit

/// 菜单项携带闭包，免得为每个动作写一个 @objc 方法。
private final class PageMenuItem: NSMenuItem {
    private let handler: () -> Void
    init(_ title: String, checked: Bool = false, enabled: Bool = true, _ handler: @escaping () -> Void) {
        self.handler = handler
        super.init(title: title, action: #selector(run), keyEquivalent: "")
        target = self
        state = checked ? .on : .off
        isEnabled = enabled
    }
    required init(coder: NSCoder) { fatalError() }
    @objc private func run() { handler() }
}

private func pageThumbnail(_ image: NSImage?, in box: CGRect, ctx: CGContext, emptyFill: NSColor) {
    ctx.saveGState()
    defer { ctx.restoreGState() }
    guard let image, image.size.width > 0, image.size.height > 0 else {
        emptyFill.setFill()
        NSBezierPath(roundedRect: box.insetBy(dx: 6, dy: 8), xRadius: 2, yRadius: 2).fill()
        return
    }
    let factor = min(box.width / image.size.width, box.height / image.size.height)
    let w = (image.size.width * factor).rounded(), h = (image.size.height * factor).rounded()
    let rect = CGRect(x: box.midX - w / 2, y: box.midY - h / 2, width: w, height: h).integral
    // 缩略图的外框：深底上一圈细线，页面本身是白纸时也能分出边缘。
    NSColor(white: 1, alpha: 0.16).setStroke()
    let outline = NSBezierPath(rect: rect.insetBy(dx: -0.5, dy: -0.5))
    outline.lineWidth = 1
    ctx.setFillColor(CGColor(gray: 0.94, alpha: 1))
    ctx.fill(rect)
    image.draw(in: rect, from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: [.interpolation: NSImageInterpolation.high.rawValue])
    outline.stroke()
}

// MARK: - 页面条

/// 画布左侧的一列：模板页在上，页面在下。点选切页，⌘/⇧ 多选，拖动换顺序，双击改名，右键菜单。
final class CollagePageStripView: NSView {
    unowned let manager: CollagePageManager
    private let list: CollagePageListView
    func menuForTest(pages ids: Set<UUID>) -> NSMenu { list.pageMenu(ids) }
    func menuForTest(master id: UUID) -> NSMenu { list.masterMenu(id) }
    private let scroll = NSScrollView()
    private let titleLabel = NSTextField(labelWithString: "")
    private let collapseButton = NSButton()
    private let overviewButton = NSButton()
    private let addButton = NSButton()
    private let duplicateButton = NSButton()
    private let deleteButton = NSButton()
    private let collapsedLabel = NSTextField(labelWithString: "")
    private var widthConstraint: NSLayoutConstraint!
    private var expandedViews: [NSView] = []
    private(set) var collapsed = false

    static let expandedWidth: CGFloat = 124
    static let collapsedWidth: CGFloat = 30

    init(manager: CollagePageManager) {
        self.manager = manager
        list = CollagePageListView(manager: manager)
        super.init(frame: .zero)
        wantsLayer = true
        layer?.backgroundColor = NSColor(white: 0.118, alpha: 1).cgColor
        translatesAutoresizingMaskIntoConstraints = false
        setAccessibilityIdentifier("collage.pageStrip")
        build()
    }

    required init?(coder: NSCoder) { fatalError() }

    private func iconButton(_ button: NSButton, symbol: String, tip: String, action: Selector) {
        button.image = NSImage(systemSymbolName: symbol, accessibilityDescription: tip)
        button.imagePosition = .imageOnly
        button.isBordered = false
        button.bezelStyle = .regularSquare
        button.contentTintColor = NSColor(white: 0.82, alpha: 1)
        button.toolTip = tip
        button.setAccessibilityLabel(tip)
        button.target = self
        button.action = action
        button.translatesAutoresizingMaskIntoConstraints = false
    }

    private func build() {
        iconButton(collapseButton, symbol: "sidebar.left", tip: L10n.t("collage.pages.collapse", "收起页面条"), action: #selector(toggleCollapsed))
        iconButton(overviewButton, symbol: "square.grid.2x2", tip: L10n.t("collage.pages.overview", "全部页面"), action: #selector(toggleOverview))
        iconButton(addButton, symbol: "plus", tip: L10n.t("collage.pages.add", "新建页面"), action: #selector(addPage))
        iconButton(duplicateButton, symbol: "plus.square.on.square", tip: L10n.t("collage.pages.duplicate", "复制页面"), action: #selector(duplicatePages))
        iconButton(deleteButton, symbol: "trash", tip: L10n.t("collage.pages.delete", "删除页面"), action: #selector(deletePages))
        overviewButton.setAccessibilityIdentifier("collage.pages.overviewButton")
        addButton.setAccessibilityIdentifier("collage.pages.addButton")

        titleLabel.stringValue = L10n.t("collage.pages.title", "页面")
        titleLabel.font = .systemFont(ofSize: 11, weight: .semibold)
        titleLabel.textColor = NSColor(white: 0.74, alpha: 1)
        titleLabel.translatesAutoresizingMaskIntoConstraints = false

        collapsedLabel.font = .monospacedDigitSystemFont(ofSize: 10, weight: .medium)
        collapsedLabel.textColor = NSColor(white: 0.68, alpha: 1)
        collapsedLabel.alignment = .center
        collapsedLabel.translatesAutoresizingMaskIntoConstraints = false

        let actions = NSStackView(views: [addButton, duplicateButton, deleteButton])
        actions.orientation = .horizontal
        actions.distribution = .fillEqually
        actions.translatesAutoresizingMaskIntoConstraints = false

        scroll.documentView = list
        scroll.hasVerticalScroller = true
        scroll.autohidesScrollers = true
        scroll.drawsBackground = false
        scroll.translatesAutoresizingMaskIntoConstraints = false

        let sep = NSView()
        sep.wantsLayer = true
        sep.layer?.backgroundColor = NSColor(white: 1, alpha: 0.07).cgColor
        sep.translatesAutoresizingMaskIntoConstraints = false

        for v in [collapseButton, overviewButton, titleLabel, actions, scroll, collapsedLabel, sep] { addSubview(v) }
        expandedViews = [titleLabel, actions, scroll, sep]
        widthConstraint = widthAnchor.constraint(equalToConstant: Self.expandedWidth)
        NSLayoutConstraint.activate([
            widthConstraint,
            collapseButton.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 4),
            collapseButton.topAnchor.constraint(equalTo: topAnchor, constant: 8),
            collapseButton.widthAnchor.constraint(equalToConstant: 22),
            collapseButton.heightAnchor.constraint(equalToConstant: 20),
            overviewButton.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -4),
            overviewButton.centerYAnchor.constraint(equalTo: collapseButton.centerYAnchor),
            overviewButton.widthAnchor.constraint(equalToConstant: 22),
            overviewButton.heightAnchor.constraint(equalToConstant: 20),
            titleLabel.centerXAnchor.constraint(equalTo: centerXAnchor),
            titleLabel.centerYAnchor.constraint(equalTo: collapseButton.centerYAnchor),
            actions.topAnchor.constraint(equalTo: collapseButton.bottomAnchor, constant: 6),
            actions.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 6),
            actions.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -6),
            actions.heightAnchor.constraint(equalToConstant: 22),
            sep.topAnchor.constraint(equalTo: actions.bottomAnchor, constant: 6),
            sep.leadingAnchor.constraint(equalTo: leadingAnchor),
            sep.trailingAnchor.constraint(equalTo: trailingAnchor),
            sep.heightAnchor.constraint(equalToConstant: 1),
            scroll.topAnchor.constraint(equalTo: sep.bottomAnchor),
            scroll.leadingAnchor.constraint(equalTo: leadingAnchor),
            scroll.trailingAnchor.constraint(equalTo: trailingAnchor),
            scroll.bottomAnchor.constraint(equalTo: bottomAnchor),
            collapsedLabel.centerXAnchor.constraint(equalTo: centerXAnchor),
            collapsedLabel.topAnchor.constraint(equalTo: collapseButton.bottomAnchor, constant: 10),
            collapsedLabel.widthAnchor.constraint(equalToConstant: Self.collapsedWidth),
        ])
        applyCollapsed()
        reload()
    }

    override func layout() {
        super.layout()
        // 列表宽度跟随可见区域，否则缩略图会被推到右边裁掉。
        let w = scroll.contentSize.width
        if w > 1, abs(list.frame.width - w) > 0.5 { list.setFrameSize(NSSize(width: w, height: list.frame.height)) }
    }

    @objc func toggleCollapsed() {
        collapsed.toggle()
        applyCollapsed()
        window?.contentView?.layoutSubtreeIfNeeded()
    }

    func setCollapsed(_ value: Bool) {
        guard collapsed != value else { return }
        toggleCollapsed()
    }

    private func applyCollapsed() {
        widthConstraint.constant = collapsed ? Self.collapsedWidth : Self.expandedWidth
        for v in expandedViews { v.isHidden = collapsed }
        collapsedLabel.isHidden = !collapsed
        overviewButton.isHidden = collapsed
        collapseButton.toolTip = collapsed ? L10n.t("collage.pages.expand", "展开页面条") : L10n.t("collage.pages.collapse", "收起页面条")
        collapseButton.setAccessibilityLabel(collapseButton.toolTip)
    }

    @objc private func toggleOverview() { manager.toggleOverview() }
    @objc private func addPage() { manager.addPage() }
    @objc private func duplicatePages() {
        if manager.editingMaster { manager.duplicateMaster(manager.currentID) }
        else { manager.duplicatePages(manager.selection) }
    }
    @objc private func deletePages() {
        if manager.editingMaster { manager.deleteMaster(manager.currentID) }
        else { manager.deletePages(manager.selection) }
    }

    func reload() {
        let pages = manager.project.pages.count
        let selCount = manager.selectedPageCount
        deleteButton.isEnabled = manager.editingMaster || pages > selCount
        duplicateButton.toolTip = manager.editingMaster ? L10n.t("collage.pages.duplicateMaster", "复制模板页") : L10n.t("collage.pages.duplicate", "复制页面")
        deleteButton.toolTip = manager.editingMaster ? L10n.t("collage.pages.deleteMaster", "删除模板页") : L10n.t("collage.pages.delete", "删除页面")
        if !manager.editingMaster && selCount > 1 {
            titleLabel.stringValue = L10n.f("collage.pages.selectedCount", "已选 %d/%d", selCount, pages)
            titleLabel.textColor = .controlAccentColor
        } else {
            titleLabel.stringValue = L10n.f("collage.pages.titleCount", "页面 · %d", pages)
            titleLabel.textColor = NSColor(white: 0.74, alpha: 1)
        }
        let index = (manager.currentPageIndex ?? 0) + 1
        collapsedLabel.stringValue = manager.editingMaster ? "M" : "\(index)\n/\(pages)"
        collapsedLabel.maximumNumberOfLines = 2
        list.reloadData()
    }

    func thumbnailChanged() { list.needsDisplay = true }

    var listView: CollagePageListView { list }
}

// MARK: - 列表

final class CollagePageListView: NSView, NSTextFieldDelegate {
    unowned let manager: CollagePageManager
    private enum Row: Equatable { case header(masters: Bool), master(Int), page(Int), hint }
    private var rows: [Row] = []
    private let headerHeight: CGFloat = 26
    private let cellHeight: CGFloat = 112
    private let hintHeight: CGFloat = 30
    private var pressed: (id: UUID, point: NSPoint, master: Bool)?
    private var dragging = false
    private var dropIndex: Int?
    private var editor: NSTextField?
    private var editingID: UUID?

    override var isFlipped: Bool { true }
    override var acceptsFirstResponder: Bool { true }

    init(manager: CollagePageManager) {
        self.manager = manager
        super.init(frame: NSRect(x: 0, y: 0, width: CollagePageStripView.expandedWidth, height: 200))
        autoresizingMask = [.width]
        setAccessibilityIdentifier("collage.pageList")
        reloadData()
    }

    required init?(coder: NSCoder) { fatalError() }

    func reloadData() {
        var next: [Row] = [.header(masters: true)]
        if manager.project.masters.isEmpty { next.append(.hint) }
        else { next += manager.project.masters.indices.map { Row.master($0) } }
        next.append(.header(masters: false))
        next += manager.project.pages.indices.map { Row.page($0) }
        rows = next
        let h = rows.reduce(CGFloat(8)) { $0 + height(of: $1) }
        if abs(frame.height - h) > 0.5 { setFrameSize(NSSize(width: frame.width, height: max(h, 40))) }
        needsDisplay = true
        scrollCurrentIntoView()
    }

    private func height(of row: Row) -> CGFloat {
        switch row {
        case .header: return headerHeight
        case .hint: return hintHeight
        default: return cellHeight
        }
    }

    private func rect(forRow index: Int) -> NSRect {
        var y: CGFloat = 4
        for i in 0..<index { y += height(of: rows[i]) }
        return NSRect(x: 0, y: y, width: bounds.width, height: height(of: rows[index]))
    }

    /// 自测用：某一页或模板页所在行的中心点（视图坐标）。
    func center(of id: UUID) -> NSPoint? {
        for (i, row) in rows.enumerated() {
            switch row {
            case .page(let n) where manager.project.pages[n].id == id,
                 .master(let n) where manager.project.masters[n].id == id:
                let r = rect(forRow: i)
                return NSPoint(x: r.midX, y: r.minY + 44)
            default: continue
            }
        }
        return nil
    }

    private func scrollCurrentIntoView() {
        guard let c = center(of: manager.currentID) else { return }
        scrollToVisible(NSRect(x: 0, y: c.y - 56, width: bounds.width, height: 112))
    }

    private func entryID(_ row: Row) -> UUID? {
        switch row {
        case .master(let i): return manager.project.masters[i].id
        case .page(let i): return manager.project.pages[i].id
        default: return nil
        }
    }

    private func rowIndex(at point: NSPoint) -> Int? {
        var y: CGFloat = 4
        for (i, row) in rows.enumerated() {
            let h = height(of: row)
            if point.y >= y && point.y < y + h { return i }
            y += h
        }
        return nil
    }

    private func plusRect(_ r: NSRect) -> NSRect { NSRect(x: r.maxX - 28, y: r.minY + 3, width: 22, height: 20) }

    // MARK: 绘制

    override func draw(_ dirtyRect: NSRect) {
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        let project = manager.project
        for (i, row) in rows.enumerated() {
            let r = rect(forRow: i)
            guard r.intersects(dirtyRect) else { continue }
            switch row {
            case .header(let masters):
                let title = masters ? L10n.t("collage.pages.masters", "模板页") : L10n.t("collage.pages.pagesSection", "页面")
                draw(text: title, in: NSRect(x: 10, y: r.minY + 7, width: r.width - 40, height: 14),
                     font: .systemFont(ofSize: 10.5, weight: .semibold), color: NSColor(white: 0.62, alpha: 1), align: .left)
                if masters {
                    let plus = plusRect(r)
                    NSColor(white: 0.82, alpha: 1).setFill()
                    if let image = NSImage(systemSymbolName: "plus", accessibilityDescription: L10n.t("collage.pages.addMaster", "新建模板页")) {
                        image.withSymbolConfiguration(.init(pointSize: 11, weight: .medium))?
                            .tinted(NSColor(white: 0.82, alpha: 1)).draw(in: plus.insetBy(dx: 4, dy: 3))
                    }
                }
            case .hint:
                draw(text: L10n.t("collage.pages.noMaster", "没有模板页"), in: NSRect(x: 10, y: r.minY + 6, width: r.width - 20, height: 16),
                     font: .systemFont(ofSize: 11), color: NSColor(white: 0.46, alpha: 1), align: .left)
            case .master(let n):
                drawCell(r, page: project.masters[n], title: project.masterTitle(at: n), master: true, ctx: ctx)
            case .page(let n):
                drawCell(r, page: project.pages[n], title: project.pageTitle(at: n), master: false, ctx: ctx)
            }
        }
        if dragging, let drop = dropIndex {
            let y = dropLineY(for: drop)
            NSColor.controlAccentColor.setFill()
            NSRect(x: 8, y: y - 1, width: bounds.width - 16, height: 2).fill()
        }
    }

    private func drawCell(_ r: NSRect, page: CollagePage, title: String, master: Bool, ctx: CGContext) {
        let current = page.id == manager.currentID
        let selected = !master && manager.selection.contains(page.id)
        if selected || current {
            let bg = NSBezierPath(roundedRect: r.insetBy(dx: 5, dy: 2), xRadius: 6, yRadius: 6)
            (current ? NSColor.controlAccentColor.withAlphaComponent(0.28)
                     : NSColor.controlAccentColor.withAlphaComponent(0.16)).setFill()
            bg.fill()
            (current ? NSColor.controlAccentColor.withAlphaComponent(0.95)
                     : NSColor.controlAccentColor.withAlphaComponent(0.62)).setStroke()
            bg.lineWidth = current ? 1.75 : 1.15
            bg.stroke()
        }
        let box = NSRect(x: r.minX + 14, y: r.minY + 8, width: r.width - 28, height: 76)
        pageThumbnail(manager.thumbs[page.id], in: box, ctx: ctx, emptyFill: NSColor(white: 1, alpha: 0.08))
        if let letter = project(masterBadge: page) {
            let badge = NSRect(x: box.maxX - 15, y: box.minY - 2, width: 17, height: 15)
            NSColor(srgbRed: 0.04, green: 0.45, blue: 0.92, alpha: 1).setFill()
            NSBezierPath(roundedRect: badge, xRadius: 4, yRadius: 4).fill()
            draw(text: letter, in: badge.offsetBy(dx: 0, dy: 1), font: .systemFont(ofSize: 10, weight: .bold), color: .white, align: .center)
        }
        let label = NSRect(x: r.minX + 8, y: r.minY + 88, width: r.width - 16, height: 16)
        draw(text: title, in: label, font: .systemFont(ofSize: 11, weight: current ? .semibold : (selected ? .medium : .regular)),
             color: (current || selected) ? .white : NSColor(white: 0.78, alpha: 1), align: .center)
    }

    private func project(masterBadge page: CollagePage) -> String? {
        manager.project.masterBadge(of: page)
    }

    private func draw(text: String, in rect: NSRect, font: NSFont, color: NSColor, align: NSTextAlignment) {
        let style = NSMutableParagraphStyle()
        style.alignment = align
        style.lineBreakMode = .byTruncatingTail
        (text as NSString).draw(in: rect, withAttributes: [.font: font, .foregroundColor: color, .paragraphStyle: style])
    }

    private func dropLineY(for index: Int) -> CGFloat {
        let pageRows = rows.enumerated().filter { if case .page = $0.element { return true }; return false }
        guard let first = pageRows.first else { return 4 }
        if index <= 0 { return rect(forRow: first.offset).minY }
        if index >= pageRows.count { return rect(forRow: pageRows[pageRows.count - 1].offset).maxY }
        return rect(forRow: pageRows[index].offset).minY
    }

    // MARK: 鼠标

    override func mouseDown(with event: NSEvent) {
        commitEditing()
        let p = convert(event.locationInWindow, from: nil)
        guard let i = rowIndex(at: p) else { return }
        let row = rows[i]
        if case .header(let masters) = row {
            if masters, plusRect(rect(forRow: i)).insetBy(dx: -4, dy: -4).contains(p) { manager.newMaster() }
            return
        }
        guard let id = entryID(row) else { return }
        let isMaster: Bool
        if case .master = row { isMaster = true } else { isMaster = false }
        let mods = event.modifierFlags.intersection(.deviceIndependentFlagsMask)
        if event.clickCount >= 2 {
            beginRename(id, row: i)
            return
        }
        pressed = (id, p, isMaster)
        if mods.contains(.command) || mods.contains(.control) { manager.select(id, toggle: true) }
        else if mods.contains(.shift) { manager.select(id, extend: true) }
        else if !(manager.selection.contains(id) && manager.selection.count > 1 && !isMaster) { manager.select(id) }
        else { manager.switchTo(id, keepSelection: true) }
        // 放在 select/switchTo 之后，避免 fitCanvasToWindow 把焦点抢回画布
        window?.makeFirstResponder(self)
    }

    override func keyDown(with event: NSEvent) {
        let mods = event.modifierFlags.intersection([.command, .shift, .option, .control])
        if event.keyCode == 51 || event.keyCode == 117 {
            manager.deleteSelectedFromKeyboard()
            return
        }
        if event.keyCode == 126 || event.keyCode == 125 {
            let delta = event.keyCode == 126 ? -1 : 1
            if mods.isEmpty || mods == .shift {
                manager.step(delta, extend: mods == .shift)
                return
            }
        }
        if event.keyCode == 53 {
            if manager.selection.count > 1 { manager.select(manager.currentID) }
            else { window?.makeFirstResponder(manager.c.canvasView) }
            return
        }
        if event.keyCode == 36 {
            window?.makeFirstResponder(manager.c.canvasView)
            return
        }
        super.keyDown(with: event)
    }

    override func mouseDragged(with event: NSEvent) {
        guard let pressed, !pressed.master else { return }
        let p = convert(event.locationInWindow, from: nil)
        if !dragging, hypot(p.x - pressed.point.x, p.y - pressed.point.y) < 5 { return }
        dragging = true
        let pageRows = rows.enumerated().compactMap { entry -> (Int, CGRect)? in
            if case .page(let n) = entry.element { return (n, rect(forRow: entry.offset)) }
            return nil
        }
        var target = pageRows.count
        for (n, r) in pageRows where p.y < r.midY { target = n; break }
        dropIndex = target
        autoscroll(with: event)
        needsDisplay = true
    }

    override func mouseUp(with event: NSEvent) {
        defer { pressed = nil; dragging = false; dropIndex = nil; needsDisplay = true }
        guard dragging, let pressed, let dropIndex else {
            // 多选后在其中一页上单击松开：收成单选。
            if let pressed, !pressed.master, !dragging, manager.selection.count > 1,
               event.modifierFlags.intersection([.command, .control, .shift]).isEmpty {
                manager.select(pressed.id)
            }
            return
        }
        let ids = manager.selection.contains(pressed.id) ? manager.selection : [pressed.id]
        manager.movePages(ids, toIndex: dropIndex)
    }

    // MARK: 改名

    private func beginRename(_ id: UUID, row index: Int) {
        let r = rect(forRow: index)
        let field = NSTextField(string: manager.project.title(of: id))
        field.font = .systemFont(ofSize: 11)
        field.alignment = .center
        field.isBezeled = true
        field.bezelStyle = .roundedBezel
        field.focusRingType = .none
        field.frame = NSRect(x: r.minX + 6, y: r.minY + 85, width: r.width - 12, height: 20)
        field.delegate = self
        field.setAccessibilityIdentifier("collage.pageRename")
        addSubview(field)
        editor = field
        editingID = id
        window?.makeFirstResponder(field)
        field.selectText(nil)
    }

    private func commitEditing() {
        guard let field = editor, let id = editingID else { return }
        editor = nil
        editingID = nil
        let text = field.stringValue
        field.removeFromSuperview()
        window?.makeFirstResponder(nil)
        manager.rename(id, to: text)
    }

    func control(_ control: NSControl, textView: NSTextView, doCommandBy selector: Selector) -> Bool {
        if selector == #selector(NSResponder.insertNewline(_:)) { commitEditing(); return true }
        if selector == #selector(NSResponder.cancelOperation(_:)) {
            editor?.removeFromSuperview(); editor = nil; editingID = nil
            window?.makeFirstResponder(nil)
            return true
        }
        return false
    }

    func controlTextDidEndEditing(_ obj: Notification) { commitEditing() }

    // MARK: 右键菜单

    override func menu(for event: NSEvent) -> NSMenu? {
        // 允许 Ctrl+左键 用于多选页面，右键 / 双指点按正常弹菜单
        if event.type == .leftMouseDown && event.modifierFlags.contains(.control) { return nil }
        let p = convert(event.locationInWindow, from: nil)
        guard let i = rowIndex(at: p), let id = entryID(rows[i]) else { return nil }
        if case .master = rows[i] { return masterMenu(id) }
        if !manager.selection.contains(id) { manager.select(id) }
        return pageMenu(manager.selection)
    }

    func pageMenu(_ ids: Set<UUID>) -> NSMenu {
        let m = manager
        let menu = NSMenu()
        let masters = m.project.masters
        let applied = Set(m.project.pages.filter { ids.contains($0.id) }.map(\.masterID))
        let apply = NSMenu()
        for (n, master) in masters.enumerated() {
            apply.addItem(PageMenuItem(m.project.masterTitle(at: n), checked: applied == [master.id]) { m.applyMaster(master.id, to: ids) })
        }
        apply.addItem(PageMenuItem(L10n.t("collage.pages.noneMaster", "无"), checked: applied == [nil]) { m.applyMaster(nil, to: ids) })
        let applyItem = NSMenuItem(title: L10n.t("collage.pages.applyMaster", "应用模板页"), action: nil, keyEquivalent: "")
        applyItem.submenu = apply
        applyItem.isEnabled = !masters.isEmpty
        menu.addItem(applyItem)

        let all = NSMenu()
        for (n, master) in masters.enumerated() {
            all.addItem(PageMenuItem(m.project.masterTitle(at: n)) { m.applyMasterToAll(master.id) })
        }
        all.addItem(PageMenuItem(L10n.t("collage.pages.noneMaster", "无")) { m.applyMasterToAll(nil) })
        let allItem = NSMenuItem(title: L10n.t("collage.pages.applyAll", "应用到所有页面"), action: nil, keyEquivalent: "")
        allItem.submenu = all
        allItem.isEnabled = !masters.isEmpty
        menu.addItem(allItem)
        menu.addItem(PageMenuItem(L10n.t("collage.applyMaster.menu", "应用模板页…"), enabled: !masters.isEmpty) {
            m.presentApplyMasterSheet(pageIDs: ids)
        })
        menu.addItem(.separator())
        menu.addItem(PageMenuItem(L10n.t("collage.pages.add", "新建页面")) { m.addPage() })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.copy", "拷贝页面")) { m.copySelectedPages() })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.paste", "粘贴页面"), enabled: m.hasCopiedPages) { _ = m.pasteCopiedPages() })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.duplicate", "复制页面")) { m.duplicatePages(ids) })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.saveAsMaster", "存为模板页"), enabled: ids.count == 1) {
            if let id = ids.first { m.newMaster(from: id) }
        })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.rename", "重命名"), enabled: ids.count == 1) { [weak self] in
            guard let self, let id = ids.first, let c = self.center(of: id), let row = self.rowIndex(at: c) else { return }
            self.beginRename(id, row: row)
        })
        let overridden = m.project.pages.contains { ids.contains($0.id) && m.overrideCount(of: $0) > 0 }
        menu.addItem(PageMenuItem(L10n.t("collage.pages.restoreAll", "恢复全部模板页内容"), enabled: overridden) { m.restoreAllOverrides(on: ids) })
        menu.addItem(.separator())
        menu.addItem(PageMenuItem(L10n.t("collage.pages.exportSelected", "导出所选页面…"), enabled: true) { m.c.exportCollage() })
        menu.addItem(.separator())
        menu.addItem(PageMenuItem(L10n.t("collage.pages.delete", "删除页面"), enabled: ids.count < m.pageCount) { m.deletePages(ids) })
        return menu
    }

    func masterMenu(_ id: UUID) -> NSMenu {
        let m = manager
        let menu = NSMenu()
        menu.addItem(PageMenuItem(L10n.t("collage.pages.editMaster", "编辑模板页")) { m.switchTo(id) })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.applySelected", "应用到所选页面"),
                                  enabled: !m.selection.isEmpty) { m.applyMaster(id, to: m.selection) })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.applyAll", "应用到所有页面")) { m.applyMasterToAll(id) })
        menu.addItem(PageMenuItem(L10n.t("collage.applyMaster.menu", "应用模板页…")) {
            m.presentApplyMasterSheet(masterID: id, pageIDs: m.selection)
        })
        menu.addItem(.separator())
        menu.addItem(PageMenuItem(L10n.t("collage.pages.rename", "重命名")) { [weak self] in
            guard let self, let c = self.center(of: id), let row = self.rowIndex(at: c) else { return }
            self.beginRename(id, row: row)
        })
        menu.addItem(PageMenuItem(L10n.t("collage.pages.duplicateMaster", "复制模板页")) { m.duplicateMaster(id) })
        menu.addItem(.separator())
        menu.addItem(PageMenuItem(L10n.t("collage.pages.deleteMaster", "删除模板页")) { m.deleteMaster(id) })
        return menu
    }
}

private extension NSImage {
    func tinted(_ color: NSColor) -> NSImage {
        let image = copy() as! NSImage
        image.lockFocus()
        color.set()
        NSRect(origin: .zero, size: size).fill(using: .sourceAtop)
        image.unlockFocus()
        image.isTemplate = false
        return image
    }
}

// MARK: - 全部页面总览

final class CollageOverviewView: NSView {
    unowned let manager: CollagePageManager
    private let titleLabel = NSTextField(labelWithString: "")
    private let doneButton = NSButton()
    private let scroll = NSScrollView()
    private let grid: CollageOverviewGrid

    init(manager: CollagePageManager) {
        self.manager = manager
        grid = CollageOverviewGrid(manager: manager)
        super.init(frame: .zero)
        wantsLayer = true
        layer?.backgroundColor = NSColor(white: 0.095, alpha: 1).cgColor
        translatesAutoresizingMaskIntoConstraints = false
        isHidden = true
        setAccessibilityIdentifier("collage.overview")

        titleLabel.font = .systemFont(ofSize: 13, weight: .semibold)
        titleLabel.textColor = NSColor(white: 0.86, alpha: 1)
        titleLabel.translatesAutoresizingMaskIntoConstraints = false
        doneButton.title = L10n.t("collage.pages.backToCanvas", "回到画布")
        doneButton.bezelStyle = .rounded
        doneButton.controlSize = .small
        doneButton.target = self
        doneButton.action = #selector(close)
        doneButton.translatesAutoresizingMaskIntoConstraints = false
        scroll.documentView = grid
        scroll.hasVerticalScroller = true
        scroll.autohidesScrollers = true
        scroll.drawsBackground = false
        scroll.translatesAutoresizingMaskIntoConstraints = false
        for v in [titleLabel, doneButton, scroll] { addSubview(v) }
        NSLayoutConstraint.activate([
            titleLabel.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 18),
            titleLabel.topAnchor.constraint(equalTo: topAnchor, constant: 14),
            doneButton.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -16),
            doneButton.centerYAnchor.constraint(equalTo: titleLabel.centerYAnchor),
            scroll.topAnchor.constraint(equalTo: topAnchor, constant: 42),
            scroll.leadingAnchor.constraint(equalTo: leadingAnchor),
            scroll.trailingAnchor.constraint(equalTo: trailingAnchor),
            scroll.bottomAnchor.constraint(equalTo: bottomAnchor),
        ])
        grid.onOpen = { [weak self] id in
            self?.manager.select(id)
            self?.close()
        }
    }

    required init?(coder: NSCoder) { fatalError() }

    var isOpen: Bool { !isHidden }

    func toggle() { isOpen ? close() : open() }

    func open() {
        isHidden = false
        manager.refreshThumbs()
        reload()
        window?.makeFirstResponder(grid)
    }

    @objc func close() {
        guard isOpen else { return }
        isHidden = true
        window?.makeFirstResponder(manager.c.canvasView)
    }

    func reload() {
        guard isOpen else { return }
        titleLabel.stringValue = L10n.f("collage.pages.overviewTitle", "全部页面 · %d 页", manager.pageCount)
        grid.reloadData(width: scroll.contentSize.width)
    }

    override func layout() {
        super.layout()
        if isOpen { grid.reloadData(width: scroll.contentSize.width) }
    }

    func thumbnailChanged() { if isOpen { grid.needsDisplay = true } }

    var gridView: CollageOverviewGrid { grid }
}

final class CollageOverviewGrid: NSView {
    unowned let manager: CollagePageManager
    var onOpen: ((UUID) -> Void)?
    private struct Tile { let id: UUID; let title: String; let rect: NSRect; let master: Bool }
    private var tiles: [Tile] = []
    private var headers: [(String, NSPoint)] = []
    private let tileW: CGFloat = 176, thumbH: CGFloat = 150, labelH: CGFloat = 22, gap: CGFloat = 18

    override var isFlipped: Bool { true }
    override var acceptsFirstResponder: Bool { true }

    init(manager: CollagePageManager) {
        self.manager = manager
        super.init(frame: .zero)
        setAccessibilityIdentifier("collage.overviewGrid")
    }

    required init?(coder: NSCoder) { fatalError() }

    func reloadData(width: CGFloat) {
        let width = max(width, tileW + 2 * gap)
        let perRow = max(1, Int((width - gap) / (tileW + gap)))
        var y: CGFloat = 8
        tiles = []
        headers = []
        func section(_ title: String, _ entries: [(UUID, String)], master: Bool) {
            guard !entries.isEmpty else { return }
            headers.append((title, NSPoint(x: gap, y: y)))
            y += 26
            for (n, e) in entries.enumerated() {
                let col = n % perRow, row = n / perRow
                let r = NSRect(x: gap + CGFloat(col) * (tileW + gap), y: y + CGFloat(row) * (thumbH + labelH + gap),
                               width: tileW, height: thumbH + labelH)
                tiles.append(Tile(id: e.0, title: e.1, rect: r, master: master))
            }
            y += CGFloat((entries.count + perRow - 1) / perRow) * (thumbH + labelH + gap) + 4
        }
        let p = manager.project
        section(L10n.t("collage.pages.masters", "模板页"), p.masters.indices.map { (p.masters[$0].id, p.masterTitle(at: $0)) }, master: true)
        section(L10n.t("collage.pages.pagesSection", "页面"), p.pages.indices.map { (p.pages[$0].id, p.pageTitle(at: $0)) }, master: false)
        setFrameSize(NSSize(width: width, height: max(y + gap, 100)))
        needsDisplay = true
    }

    /// 自测用：某页缩略图在网格里的中心。
    func center(of id: UUID) -> NSPoint? {
        tiles.first { $0.id == id }.map { NSPoint(x: $0.rect.midX, y: $0.rect.minY + thumbH / 2) }
    }

    var tileCount: Int { tiles.count }

    override func draw(_ dirtyRect: NSRect) {
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        let style = NSMutableParagraphStyle()
        style.lineBreakMode = .byTruncatingTail
        for (title, point) in headers {
            (title as NSString).draw(at: NSPoint(x: point.x, y: point.y + 4), withAttributes: [
                .font: NSFont.systemFont(ofSize: 11, weight: .semibold), .foregroundColor: NSColor(white: 0.58, alpha: 1)])
        }
        for tile in tiles where tile.rect.intersects(dirtyRect) {
            let current = tile.id == manager.currentID
            let selected = !tile.master && manager.selection.contains(tile.id)
            let frame = tile.rect.insetBy(dx: -6, dy: -5)
            if current || selected {
                let bg = NSBezierPath(roundedRect: frame, xRadius: 8, yRadius: 8)
                (current ? NSColor.controlAccentColor.withAlphaComponent(0.26)
                         : NSColor.controlAccentColor.withAlphaComponent(0.15)).setFill()
                bg.fill()
                (current ? NSColor.controlAccentColor
                         : NSColor.controlAccentColor.withAlphaComponent(0.62)).setStroke()
                bg.lineWidth = current ? 1.75 : 1.15
                bg.stroke()
            }
            let box = NSRect(x: tile.rect.minX, y: tile.rect.minY, width: tile.rect.width, height: thumbH)
            pageThumbnail(manager.thumbs[tile.id], in: box, ctx: ctx, emptyFill: NSColor(white: 1, alpha: 0.07))
            if let page = manager.project.entry(tile.id), let letter = manager.project.masterBadge(of: page) {
                let badge = NSRect(x: box.maxX - 20, y: box.minY, width: 20, height: 17)
                NSColor(srgbRed: 0.04, green: 0.45, blue: 0.92, alpha: 1).setFill()
                NSBezierPath(roundedRect: badge, xRadius: 4, yRadius: 4).fill()
                (letter as NSString).draw(in: badge.offsetBy(dx: 0, dy: 1.5), withAttributes: [
                    .font: NSFont.systemFont(ofSize: 11, weight: .bold), .foregroundColor: NSColor.white,
                    .paragraphStyle: { let s = NSMutableParagraphStyle(); s.alignment = .center; return s }()])
            }
            style.alignment = .center
            (tile.title as NSString).draw(in: NSRect(x: tile.rect.minX, y: tile.rect.minY + thumbH + 4, width: tile.rect.width, height: 16), withAttributes: [
                .font: NSFont.systemFont(ofSize: 12, weight: current ? .semibold : .regular),
                .foregroundColor: current ? NSColor.white : NSColor(white: 0.8, alpha: 1), .paragraphStyle: style])
        }
    }

    override func mouseDown(with event: NSEvent) {
        let p = convert(event.locationInWindow, from: nil)
        guard let tile = tiles.first(where: { $0.rect.insetBy(dx: -6, dy: -5).contains(p) }) else { return }
        let mods = event.modifierFlags.intersection(.deviceIndependentFlagsMask)
        if event.clickCount >= 2 { onOpen?(tile.id); return }
        if mods.contains(.command) || mods.contains(.control) { manager.select(tile.id, toggle: true) }
        else if mods.contains(.shift) { manager.select(tile.id, extend: true) }
        else { manager.select(tile.id) }
        window?.makeFirstResponder(self)
    }

    override func keyDown(with event: NSEvent) {
        if event.keyCode == 51 || event.keyCode == 117 {
            manager.deleteSelectedFromKeyboard()
            return
        }
        if event.keyCode == 53 { (superview?.superview?.superview as? CollageOverviewView)?.close() }
        else if event.keyCode == 36, !tiles.isEmpty { onOpen?(manager.currentID) }
        else { super.keyDown(with: event) }
    }

    override func menu(for event: NSEvent) -> NSMenu? {
        if event.type == .leftMouseDown && event.modifierFlags.contains(.control) { return nil }
        let p = convert(event.locationInWindow, from: nil)
        guard let tile = tiles.first(where: { $0.rect.contains(p) }) else { return nil }
        if tile.master { return manager.strip?.listView.masterMenu(tile.id) }
        if !manager.selection.contains(tile.id) { manager.select(tile.id) }
        return manager.strip?.listView.pageMenu(manager.selection)
    }
}

// MARK: - 正在编辑模板页的提示条

final class CollageMasterBanner: NSView {
    unowned let manager: CollagePageManager
    private let label = NSTextField(labelWithString: "")
    private let button = NSButton()

    init(manager: CollagePageManager) {
        self.manager = manager
        super.init(frame: .zero)
        wantsLayer = true
        layer?.cornerRadius = 8
        layer?.backgroundColor = NSColor(srgbRed: 0.05, green: 0.30, blue: 0.62, alpha: 0.96).cgColor
        translatesAutoresizingMaskIntoConstraints = false
        isHidden = true
        setAccessibilityIdentifier("collage.masterBanner")
        label.font = .systemFont(ofSize: 12, weight: .medium)
        label.textColor = .white
        label.lineBreakMode = .byTruncatingTail
        label.translatesAutoresizingMaskIntoConstraints = false
        button.title = L10n.t("collage.pages.doneMaster", "完成")
        button.bezelStyle = .rounded
        button.controlSize = .small
        button.target = self
        button.action = #selector(done)
        button.translatesAutoresizingMaskIntoConstraints = false
        addSubview(label)
        addSubview(button)
        NSLayoutConstraint.activate([
            label.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 12),
            label.centerYAnchor.constraint(equalTo: centerYAnchor),
            button.leadingAnchor.constraint(equalTo: label.trailingAnchor, constant: 12),
            button.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -8),
            button.centerYAnchor.constraint(equalTo: centerYAnchor),
            heightAnchor.constraint(equalToConstant: 30),
        ])
    }

    required init?(coder: NSCoder) { fatalError() }

    @objc private func done() { manager.leaveMaster() }

    func reload() {
        isHidden = !manager.editingMaster
        guard manager.editingMaster else { return }
        let id = manager.currentID
        label.stringValue = L10n.f("collage.pages.editingMaster", "正在编辑模板页「%@」，应用于 %d 页",
                                   manager.project.title(of: id), manager.linkedPageCount(of: id))
    }
}

// MARK: - 安装

extension CollagePageManager {
    /// 在窗口内容里装上页面条、总览和模板页提示条。页面条夹在左侧栏与画布之间。
    func install(in content: NSView, canvas: NSView, leftSeparator: NSView) -> NSView {
        let strip = CollagePageStripView(manager: self)
        let overview = CollageOverviewView(manager: self)
        let banner = CollageMasterBanner(manager: self)
        content.addSubview(strip)
        content.addSubview(overview, positioned: .above, relativeTo: canvas)
        content.addSubview(banner, positioned: .above, relativeTo: overview)
        let sep = NSView()
        sep.wantsLayer = true
        sep.layer?.backgroundColor = NSColor(white: 1, alpha: 0.08).cgColor
        sep.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(sep)
        NSLayoutConstraint.activate([
            strip.topAnchor.constraint(equalTo: canvas.topAnchor),
            strip.bottomAnchor.constraint(equalTo: canvas.bottomAnchor),
            strip.leadingAnchor.constraint(equalTo: leftSeparator.trailingAnchor),
            sep.topAnchor.constraint(equalTo: canvas.topAnchor),
            sep.bottomAnchor.constraint(equalTo: canvas.bottomAnchor),
            sep.leadingAnchor.constraint(equalTo: strip.trailingAnchor),
            sep.widthAnchor.constraint(equalToConstant: 1),
            overview.topAnchor.constraint(equalTo: canvas.topAnchor),
            overview.bottomAnchor.constraint(equalTo: canvas.bottomAnchor),
            overview.leadingAnchor.constraint(equalTo: canvas.leadingAnchor),
            overview.trailingAnchor.constraint(equalTo: canvas.trailingAnchor),
            banner.topAnchor.constraint(equalTo: canvas.topAnchor, constant: 10),
            banner.centerXAnchor.constraint(equalTo: canvas.centerXAnchor),
            banner.leadingAnchor.constraint(greaterThanOrEqualTo: canvas.leadingAnchor, constant: 12),
            banner.trailingAnchor.constraint(lessThanOrEqualTo: canvas.trailingAnchor, constant: -12),
        ])
        let canvasView = c.canvasView
        canvasView.masterOverrideHandler = { [weak self] point in
            guard let self, let item = self.visibleMasterItem(atNormalized: point) else { return false }
            self.overrideMasterItem(item.id)
            return true
        }
        canvasView.masterMenuProvider = { [weak self] point in
            guard let self, let item = self.visibleMasterItem(atNormalized: point) else { return nil }
            let menu = NSMenu()
            menu.addItem(PageMenuItem(L10n.t("collage.pages.override", "在此页解除锁定")) { self.overrideMasterItem(item.id) })
            return menu
        }
        canvasView.onRestoreMasterItem = { [weak self] id in self?.restoreMasterItem(localID: id) }
        self.strip = strip
        self.overview = overview
        self.banner = banner
        reloadUI()
        return sep
    }
}
