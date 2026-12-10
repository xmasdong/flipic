import AppKit

/// 「日期范围」筛选的纯内存部分：只看列目录时已经读到的时间，不碰磁盘
enum DateRangeFilter {
    /// 可以选的时间；拍摄时间要读 EXIF，这里不提供
    static let bases: [SortKey] = [.modified, .created, .added]

    static func date(of item: ImageItem, basis: SortKey) -> Date? {
        switch basis {
        case .modified: return item.modified
        case .created: return item.created
        case .added: return item.added
        default: return nil
        }
    }

    static func title(_ basis: SortKey) -> String {
        switch basis {
        case .created: return L10n.t("dr.basis.created", "创建时间")
        case .added: return L10n.t("dr.basis.added", "添加时间")
        default: return L10n.t("dr.basis.modified", "修改时间")
        }
    }

    /// 这个文件夹里有哪些时间可选：添加时间只在有的文件系统上才有
    static func availableBases(_ items: [ImageItem]) -> [SortKey] {
        bases.filter { b in b != .added || items.contains { $0.added != nil } }
    }

    /// 最早和最晚的日期（一趟扫完，不排序）；一张都没有返回 nil
    static func span(_ items: [ImageItem], basis: SortKey) -> (Date, Date)? {
        var lo: Date?, hi: Date?
        for it in items {
            guard let d = date(of: it, basis: basis) else { continue }
            if lo == nil || d < lo! { lo = d }
            if hi == nil || d > hi! { hi = d }
        }
        guard let lo, let hi else { return nil }
        return (lo, hi)
    }

    /// 选的是「从某天」到「某天」（含）；换成 [起始日零点, 结束日后一天零点)
    static func bounds(fromDay: Date, toDay: Date, calendar: Calendar = .current) -> (Date, Date) {
        let a = calendar.startOfDay(for: fromDay)
        let endDay = calendar.startOfDay(for: toDay)
        let b = calendar.date(byAdding: .day, value: 1, to: endDay) ?? endDay.addingTimeInterval(86400)
        return (a, b)
    }

    static func count(_ items: [ImageItem], hidden: Set<URL>, basis: SortKey, from: Date, to: Date) -> Int {
        var n = 0
        for it in items {
            guard let d = date(of: it, basis: basis), d >= from, d < to else { continue }
            if !hidden.isEmpty && hidden.contains(it.url) { continue }
            n += 1
        }
        return n
    }

    static func dayString(_ d: Date) -> String {
        let f = DateFormatter()
        f.dateStyle = .medium
        f.timeStyle = .none
        return f.string(from: d)
    }

    /// 结束日（含）的显示：to 是后一天零点，往回退一天
    static func endDayString(_ to: Date) -> String {
        dayString(Calendar.current.date(byAdding: .day, value: -1, to: to) ?? to)
    }
}

/// 日期范围面板：挂在看图窗口上的 sheet
final class DateRangeSheet: NSObject {
    private let panel: NSPanel
    private let basisPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    private let fromPicker = NSDatePicker()
    private let toPicker = NSDatePicker()
    private let countLabel = NSTextField(labelWithString: "")
    private let applyButton: NSButton
    private let clearButton: NSButton
    private let items: [ImageItem]
    private let hidden: Set<URL>
    private let bases: [SortKey]
    private var matches = 0
    private var finish: ((PhotoFilter?, Bool) -> Void)?   // (新筛选, 是否清除)

    var debugPanel: NSPanel { panel }

    /// current：已经开着的日期筛选；preferred：默认的时间依据（当前排序）
    init(items: [ImageItem], hidden: Set<URL>, current: PhotoFilter?, preferred: SortKey, finish: @escaping (PhotoFilter?, Bool) -> Void) {
        self.items = items
        self.hidden = hidden
        self.bases = DateRangeFilter.availableBases(items)
        self.finish = finish
        panel = NSPanel(contentRect: NSRect(x: 0, y: 0, width: 380, height: 270), styleMask: [.titled], backing: .buffered, defer: false)
        applyButton = NSButton(title: L10n.t("dr.apply", "应用"), target: nil, action: nil)
        clearButton = NSButton(title: L10n.t("dr.clear", "清除筛选"), target: nil, action: nil)
        super.init()
        var active: (SortKey, Date, Date)?
        if case .dateRange(let k, let a, let b)? = current { active = (k, a, b) }
        panel.title = L10n.t("dr.title", "日期范围")
        build()
        let start = active?.0 ?? (bases.contains(preferred) ? preferred : .modified)
        if let i = bases.firstIndex(of: start) { basisPopup.selectItem(at: i) }
        if let active {
            let day = Calendar.current.date(byAdding: .day, value: -1, to: active.2) ?? active.2
            fromPicker.dateValue = active.1
            toPicker.dateValue = day
            clearButton.isEnabled = true
        } else {
            resetToSpan()
            clearButton.isEnabled = false
        }
        refresh()
    }

    private var basis: SortKey { bases[max(0, basisPopup.indexOfSelectedItem)] }

    /// 范围换成这个文件夹里这种时间的最早到最晚
    private func resetToSpan() {
        let now = Date()
        let (lo, hi) = DateRangeFilter.span(items, basis: basis) ?? (now, now)
        fromPicker.dateValue = lo
        toPicker.dateValue = hi
    }

    private func build() {
        let label = { (key: String, zh: String) -> NSTextField in NSTextField(labelWithString: L10n.t(key, zh)) }
        for b in bases { basisPopup.addItem(withTitle: DateRangeFilter.title(b)) }
        basisPopup.target = self; basisPopup.action = #selector(basisChanged(_:))
        for p in [fromPicker, toPicker] {
            p.datePickerStyle = .textFieldAndStepper
            p.datePickerElements = .yearMonthDay
            p.target = self; p.action = #selector(pickerChanged(_:))
        }
        var presets: [NSButton] = []
        for (i, t) in [L10n.t("dr.today", "今天"), L10n.t("dr.last7", "最近 7 天"), L10n.t("dr.last30", "最近 30 天"), L10n.t("dr.thisYear", "今年")].enumerated() {
            let b = NSButton(title: t, target: self, action: #selector(presetTapped(_:)))
            b.bezelStyle = .rounded; b.controlSize = .small; b.tag = i
            presets.append(b)
        }
        let cancel = NSButton(title: L10n.t("dr.cancel", "取消"), target: self, action: #selector(cancelTapped(_:)))
        cancel.keyEquivalent = "\u{1b}"
        applyButton.target = self; applyButton.action = #selector(applyTapped(_:))
        applyButton.keyEquivalent = "\r"
        clearButton.target = self; clearButton.action = #selector(clearTapped(_:))

        func row(_ title: String, _ control: NSView) -> NSStackView {
            let l = NSTextField(labelWithString: title)
            l.alignment = .right
            l.widthAnchor.constraint(equalToConstant: 64).isActive = true
            let r = NSStackView(views: [l, control])
            r.spacing = 8
            return r
        }
        let presetRow = NSStackView(views: presets)
        presetRow.spacing = 6
        let buttons = NSStackView(views: [clearButton, NSView(), cancel, applyButton])
        buttons.spacing = 8
        countLabel.font = .systemFont(ofSize: 13, weight: .medium)
        let stack = NSStackView(views: [
            row(L10n.t("dr.basis", "时间依据"), basisPopup),
            row(L10n.t("dr.from", "从"), fromPicker),
            row(L10n.t("dr.to", "到"), toPicker),
            presetRow, countLabel, buttons,
        ])
        stack.orientation = .vertical
        stack.alignment = .leading
        stack.spacing = 12
        stack.edgeInsets = NSEdgeInsets(top: 20, left: 20, bottom: 16, right: 20)
        stack.setCustomSpacing(18, after: presetRow)
        stack.setCustomSpacing(18, after: countLabel)
        let content = NSView(frame: NSRect(x: 0, y: 0, width: 380, height: 270))
        stack.translatesAutoresizingMaskIntoConstraints = false
        content.addSubview(stack)
        NSLayoutConstraint.activate([
            stack.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            stack.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            stack.topAnchor.constraint(equalTo: content.topAnchor),
            stack.bottomAnchor.constraint(equalTo: content.bottomAnchor),
            buttons.trailingAnchor.constraint(equalTo: stack.trailingAnchor, constant: -20),
            buttons.leadingAnchor.constraint(equalTo: stack.leadingAnchor, constant: 20),
            content.widthAnchor.constraint(equalToConstant: 380),
        ])
        panel.contentView = content
        content.layoutSubtreeIfNeeded()
        panel.setContentSize(NSSize(width: 380, height: ceil(stack.fittingSize.height)))
    }

    /// 当前控件对应的 [from, to)
    var range: (Date, Date) { DateRangeFilter.bounds(fromDay: fromPicker.dateValue, toDay: toPicker.dateValue) }

    private func refresh() {
        let (a, b) = range
        matches = DateRangeFilter.count(items, hidden: hidden, basis: basis, from: a, to: b)
        countLabel.stringValue = L10n.f("dr.count", "符合条件的有 %d 张", matches)
        applyButton.isEnabled = matches > 0
    }

    @objc private func basisChanged(_ s: Any?) { resetToSpan(); refresh() }
    @objc private func pickerChanged(_ s: Any?) { refresh() }

    @objc private func presetTapped(_ s: NSButton) {
        let cal = Calendar.current
        let today = cal.startOfDay(for: Date())
        switch s.tag {
        case 0: fromPicker.dateValue = today
        case 1: fromPicker.dateValue = cal.date(byAdding: .day, value: -6, to: today) ?? today
        case 2: fromPicker.dateValue = cal.date(byAdding: .day, value: -29, to: today) ?? today
        default: fromPicker.dateValue = cal.date(from: DateComponents(year: cal.component(.year, from: today), month: 1, day: 1)) ?? today
        }
        toPicker.dateValue = today
        refresh()
    }

    @objc private func cancelTapped(_ s: Any?) { end(nil, false) }
    @objc private func clearTapped(_ s: Any?) { end(nil, true) }
    @objc private func applyTapped(_ s: Any?) {
        guard matches > 0 else { return }
        let (a, b) = range
        end(.dateRange(basis, a, b), false)
    }

    private func end(_ f: PhotoFilter?, _ clear: Bool) {
        if let parent = panel.sheetParent { parent.endSheet(panel) } else { panel.orderOut(nil) }
        let cb = finish
        finish = nil
        cb?(f, clear)
    }

    func present(on window: NSWindow) {
        window.beginSheet(panel, completionHandler: nil)
    }

    // 自测用
    func debugSet(basis b: SortKey, from: Date, to: Date) {
        if let i = bases.firstIndex(of: b) { basisPopup.selectItem(at: i) }
        fromPicker.dateValue = from; toPicker.dateValue = to
        refresh()
    }
    var debugCountText: String { countLabel.stringValue }
    var debugApplyEnabled: Bool { applyButton.isEnabled }
}

extension ViewerViewController {
    /// 「日期范围…」菜单：打开面板
    @objc func showDateRange(_ sender: Any?) {
        guard cleanup == nil, folder.totalCount > 0, let window = view.window, window.attachedSheet == nil else { return }
        exitCompare()
        let sheet = DateRangeSheet(items: folder.allItems, hidden: folder.hidden, current: folder.filter, preferred: folder.sortKey) { [weak self] f, clear in
            guard let self else { return }
            self.dateRangeSheet = nil
            if clear {
                if self.folder.filter != nil, self.folder.setFilter(nil) { self.filterDidChange() }
            } else if let f {
                self.applyDateRange(f)
            }
        }
        dateRangeSheet = sheet
        sheet.present(on: window)
    }

    func applyDateRange(_ f: PhotoFilter) {
        guard folder.setFilter(f) else {
            flash(L10n.t("msg.noDateMatch", "这段时间里没有照片"), seconds: 2.5)
            return
        }
        filterDidChange()
    }
}
