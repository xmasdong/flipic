import AppKit

/// 单击即可输入的数值框，和滑杆共用取值范围与提交动作。
/// - 单击输入；输入时合法数值立即生效；Esc 放弃；回车 / Tab / 失焦提交，Tab 跳到下一个数值框。
/// - 输入中 ↑/↓ 加减 1（Shift 加减 10）；在数字或标题上左右拖动可连续调节（Shift 10 倍，Option 0.1 倍）。
/// - 接受 "24"、"24px"、"24 px"、"23.6"（按小数位取整）；超出范围时夹到边界并短暂显示允许范围。
/// - 一次输入、一次方向键序列、一次拖动只产生一个撤销步骤：onChange 先收到若干次 done = false，最后一次 done = true。
final class CollageNumericField: NSTextField, NSTextFieldDelegate {
    private let limits: ClosedRange<CGFloat>
    private let unit: String
    private let step: CGFloat
    private let decimals: Int
    private(set) var number: CGFloat
    var onChange: (CGFloat, Bool) -> Void
    private var typing = false
    private var dirty = false
    private var baseline: CGFloat
    private var pressOrigin: CGFloat?
    private var scrubStart: CGFloat = 0
    private var scrubbing = false
    private var hovering = false
    private var flashTimer: Timer?
    private var flashing = false
    private var tracking: NSTrackingArea?
    private var tabForward: Bool?
    /// 设了之后，输入与拖动不再夹到 range，而是交给它折算（角度用）。
    var valueNormalizer: ((CGFloat) -> CGFloat)?

    /// 尚未落地的 Tab 焦点目标（提交可能重建右栏，重建后再恢复焦点）。
    private static var pendingFocus: (id: String, ordinal: Int)?

    init(title: String, value: CGFloat, range: ClosedRange<CGFloat>, unit: String,
         step: CGFloat = 1, decimals: Int = 0, width: CGFloat = 62,
         onChange: @escaping (CGFloat, Bool) -> Void) {
        self.limits = range
        self.unit = unit
        self.step = step
        self.decimals = decimals
        self.number = value
        self.baseline = value
        self.onChange = onChange
        super.init(frame: .zero)
        cell = CollageNumericCell(textCell: "")
        delegate = self
        isBezeled = false
        drawsBackground = false
        isEditable = true
        isSelectable = true
        focusRingType = .none
        alignment = .right
        usesSingleLineMode = true
        font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium)
        textColor = .controlAccentColor
        wantsLayer = true
        layer?.cornerRadius = 4
        layer?.borderWidth = 1
        translatesAutoresizingMaskIntoConstraints = false
        widthAnchor.constraint(equalToConstant: width).isActive = true
        heightAnchor.constraint(equalToConstant: 20).isActive = true
        setAccessibilityLabel(title)
        identifier = NSUserInterfaceItemIdentifier("collage.numeric." + title)
        toolTip = title + "  " + Self.format(range.lowerBound, decimals) + "–" + Self.format(range.upperBound, decimals) + " " + unit
            + "\n" + L10n.t("collage.precise.input", "点击输入，↑↓ 微调（Shift 加速），左右拖动连续调节")
        updateAppearance()
        displayValue(value)
    }

    convenience init(title: String, value: CGFloat, range: ClosedRange<CGFloat>, unit: String, commit: @escaping (CGFloat) -> Void) {
        self.init(title: title, value: value, range: range, unit: unit) { v, done in
            if done { commit(v) }
        }
    }

    required init?(coder: NSCoder) { fatalError() }

    // MARK: 显示

    static func format(_ v: CGFloat, _ decimals: Int) -> String {
        if decimals <= 0 { return String(Int(v.rounded())) }
        var s = String(format: "%.\(decimals)f", Double(v))
        while s.contains("."), s.hasSuffix("0") { s.removeLast() }
        if s.hasSuffix(".") { s.removeLast() }
        return s
    }

    private func rounded(_ v: CGFloat) -> CGFloat {
        let m = pow(10, CGFloat(max(0, decimals)))
        return (v * m).rounded() / m
    }

    func displayValue(_ value: CGFloat) {
        number = value
        guard !typing, !flashing else { return }
        textColor = .controlAccentColor
        stringValue = Self.format(value, decimals) + " " + unit
        setAccessibilityValue(stringValue)
    }

    private func updateAppearance() {
        let active = typing || scrubbing
        layer?.backgroundColor = NSColor(white: 1, alpha: active ? 0.10 : (hovering ? 0.09 : 0.05)).cgColor
        layer?.borderColor = (active ? NSColor.controlAccentColor.withAlphaComponent(0.85)
                              : NSColor(white: 1, alpha: hovering ? 0.28 : 0.12)).cgColor
    }

    override func updateTrackingAreas() {
        super.updateTrackingAreas()
        if let tracking { removeTrackingArea(tracking) }
        let t = NSTrackingArea(rect: bounds, options: [.mouseEnteredAndExited, .activeInKeyWindow, .inVisibleRect], owner: self, userInfo: nil)
        addTrackingArea(t)
        tracking = t
    }

    override func mouseEntered(with event: NSEvent) { hovering = true; updateAppearance() }
    override func mouseExited(with event: NSEvent) { hovering = false; updateAppearance() }

    override func resetCursorRects() {
        if currentEditor() == nil { addCursorRect(bounds, cursor: .resizeLeftRight) }
    }

    private func flashRange() {
        flashTimer?.invalidate()
        flashing = true
        textColor = .systemOrange
        let text = Self.format(limits.lowerBound, decimals) + "–" + Self.format(limits.upperBound, decimals) + " " + unit
        if let editor = currentEditor() { editor.string = text } else { stringValue = text }
        flashTimer = Timer.scheduledTimer(withTimeInterval: 1.3, repeats: false) { [weak self] _ in
            guard let self else { return }
            self.flashing = false
            if self.typing, let editor = self.currentEditor() {
                self.textColor = .controlAccentColor
                editor.string = Self.format(self.number, self.decimals)
                editor.selectAll(nil)
            } else {
                self.displayValue(self.number)
            }
        }
    }

    // MARK: 解析

    /// 接受 "24"、"24px"、"24 px"、"23.6"、"-3°"、"50%"、全角数字与逗号小数点。
    static func parse(_ raw: String) -> CGFloat? {
        var text = raw.applyingTransform(.fullwidthToHalfwidth, reverse: false) ?? raw
        text = text.trimmingCharacters(in: .whitespacesAndNewlines)
            .replacingOccurrences(of: "\u{2212}", with: "-")
            .replacingOccurrences(of: ",", with: ".")
        let pattern = "^([+-]?(?:\\d+\\.?\\d*|\\.\\d+))\\s*(?:px|pt|像素|%|°|度|×|x)?$"
        guard let re = try? NSRegularExpression(pattern: pattern, options: [.caseInsensitive]),
              let m = re.firstMatch(in: text, range: NSRange(text.startIndex..., in: text)),
              let r = Range(m.range(at: 1), in: text), let d = Double(text[r]), d.isFinite else { return nil }
        return CGFloat(d)
    }

    /// 取整到小数位并夹到范围；返回是否发生了夹取。
    private func normalized(_ v: CGFloat) -> (value: CGFloat, clamped: Bool) {
        let r = rounded(v)
        // 角度这类可以绕圈的值：不夹取，折算到范围内（270 -> -90）。
        if let valueNormalizer { return (valueNormalizer(r), false) }
        let c = min(limits.upperBound, max(limits.lowerBound, r))
        return (c, c != r)
    }

    // MARK: 鼠标：单击输入，水平拖动调节

    func pressBegan(_ event: NSEvent) {
        guard isEnabled else { return }
        if event.clickCount >= 2 { beginTyping(); return }
        pressOrigin = event.locationInWindow.x
        scrubStart = number
        scrubbing = false
    }

    func pressDragged(_ event: NSEvent) {
        guard let origin = pressOrigin else { return }
        let dx = event.locationInWindow.x - origin
        if !scrubbing {
            guard abs(dx) >= 3 else { return }
            scrubbing = true
            baseline = scrubStart
            dirty = false
            NSCursor.resizeLeftRight.push()
            updateAppearance()
        }
        var mult: CGFloat = 1
        if event.modifierFlags.contains(.shift) { mult = 10 } else if event.modifierFlags.contains(.option) { mult = 0.1 }
        let (v, _) = normalized(scrubStart + dx * step * mult)
        guard v != number else { return }
        applyLive(v)
        displayValue(v)
    }

    func pressEnded(_ event: NSEvent) {
        defer { withExtendedLifetime(self) {} }  // 提交会重建右栏，保证本方法跑完前自己不被释放
        defer { pressOrigin = nil }
        if scrubbing {
            scrubbing = false
            NSCursor.pop()
            updateAppearance()
            if dirty { dirty = false; onChange(number, true) }
        } else if pressOrigin != nil {
            beginTyping()
        }
    }

    override func mouseDown(with event: NSEvent) { pressBegan(event) }
    override func mouseDragged(with event: NSEvent) { pressDragged(event) }
    override func mouseUp(with event: NSEvent) { pressEnded(event) }

    private func applyLive(_ v: CGFloat) {
        number = v
        dirty = true
        onChange(v, false)
    }

    func beginTyping() {
        baseline = number
        dirty = false
        flashTimer?.invalidate()
        flashing = false
        typing = true
        textColor = .labelColor
        stringValue = Self.format(number, decimals)
        window?.invalidateCursorRects(for: self)
        selectText(nil)
        updateAppearance()
    }

    // MARK: 键盘

    func nudge(_ direction: CGFloat, fast: Bool) {
        let current = (currentEditor() as? NSTextView).flatMap { Self.parse($0.string) } ?? number
        let (v, clamped) = normalized(current + direction * step * (fast ? 10 : 1))
        if clamped || v == current && (v == limits.lowerBound || v == limits.upperBound) { flashRange() }
        guard v != number || !dirty else { return }
        if !typing { baseline = number }
        if let editor = currentEditor() as? NSTextView, !flashing {
            editor.string = Self.format(v, decimals)
            editor.selectAll(nil)
        }
        if v != number { applyLive(v) }
    }

    override func accessibilityPerformIncrement() -> Bool { commitNudge(1); return true }
    override func accessibilityPerformDecrement() -> Bool { commitNudge(-1); return true }

    private func commitNudge(_ direction: CGFloat) {
        defer { withExtendedLifetime(self) {} }  // 提交会重建右栏，保证本方法跑完前自己不被释放
        baseline = number
        let (v, _) = normalized(number + direction * step)
        guard v != number else { return }
        number = v
        displayValue(v)
        onChange(v, false)
        onChange(v, true)
    }

    func control(_ control: NSControl, textView: NSTextView, doCommandBy selector: Selector) -> Bool {
        switch selector {
        case #selector(NSResponder.cancelOperation(_:)):
            cancelTyping()
            return true
        case #selector(NSResponder.insertTab(_:)), #selector(NSResponder.insertBacktab(_:)):
            // 自己接管 Tab：先提交，再把焦点交给下一个数值框，避免系统在提交重建右栏时抢先激活。
            tabForward = selector == #selector(NSResponder.insertTab(_:))
            window?.makeFirstResponder(nil)
            return true
        case #selector(NSResponder.moveUp(_:)):
            nudge(1, fast: false); return true
        case #selector(NSResponder.moveDown(_:)):
            nudge(-1, fast: false); return true
        case #selector(NSResponder.moveUpAndModifySelection(_:)):
            nudge(1, fast: true); return true
        case #selector(NSResponder.moveDownAndModifySelection(_:)):
            nudge(-1, fast: true); return true
        default:
            return false
        }
    }

    private func cancelTyping() {
        defer { withExtendedLifetime(self) {} }  // 提交会重建右栏，保证本方法跑完前自己不被释放
        let wasDirty = dirty
        typing = false
        dirty = false
        flashTimer?.invalidate()
        flashing = false
        abortEditing()
        displayValue(baseline)
        updateAppearance()
        window?.makeFirstResponder(nil)
        if wasDirty {
            number = baseline
            onChange(baseline, false)
            onChange(baseline, true)
        }
    }

    func controlTextDidChange(_ obj: Notification) {
        guard typing, !flashing, let editor = currentEditor() as? NSTextView,
              let parsed = Self.parse(editor.string) else { return }
        let (v, clamped) = normalized(parsed)
        if clamped { return }
        if v != number { applyLive(v) }
    }

    override func textDidBeginEditing(_ notification: Notification) {
        super.textDidBeginEditing(notification)
        if !typing {
            typing = true
            baseline = number
            dirty = false
            updateAppearance()
        }
    }

    override func textDidEndEditing(_ notification: Notification) {
        defer { withExtendedLifetime(self) {} }  // 提交会重建右栏，保证本方法跑完前自己不被释放
        let wasTyping = typing
        let text = ((notification.object as? NSText)?.string ?? stringValue)
        let movement = notification.userInfo?["NSTextMovement"] as? Int
        let window = self.window
        flashTimer?.invalidate()
        flashing = false
        typing = false
        super.textDidEndEditing(notification)
        window?.invalidateCursorRects(for: self)
        updateAppearance()
        guard wasTyping else { return }
        if movement == NSTextMovement.cancel.rawValue {
            let wasDirty = dirty
            dirty = false
            if wasDirty { number = baseline; onChange(baseline, false); onChange(baseline, true) }
            displayValue(baseline)
            return
        }
        var target = number
        var wasClamped = false
        if !dirty, let parsed = Self.parse(text), rounded(parsed) == rounded(baseline) {
            displayValue(baseline)
            return
        }
        if let parsed = Self.parse(text) {
            let (v, clamped) = normalized(parsed)
            target = v
            wasClamped = clamped
        }
        let needsCommit = dirty || target != number
        dirty = false
        // 先读取 Tab 要去的下一个框，再提交；提交可能重建右栏。
        var focusTarget: (String, Int)?
        if let forward = tabForward, let window {
            focusTarget = Self.neighbor(of: self, in: window, forward: forward)
        }
        tabForward = nil
        displayValue(target)
        if movement == NSTextMovement.return.rawValue { window?.makeFirstResponder(nil) }
        let id = identifier?.rawValue ?? ""
        let finish = { [self, weak window] in
            if needsCommit {
                onChange(target, false)
                onChange(target, true)
            }
            guard let window else { return }
            if wasClamped, let root = window.contentView {
                Self.fields(in: root).first { $0.identifier?.rawValue == id }?.flashRange()
            }
            if let focusTarget {
                Self.pendingFocus = focusTarget
                Self.restoreFocus(in: window)
            }
        }
        if focusTarget != nil {
            // Tab：提交会重建右栏，等 AppKit 结束本次回调再提交并把焦点交给新右栏里的下一个框。
            DispatchQueue.main.async(execute: finish)
        } else {
            finish()
        }
    }

    // MARK: Tab 顺序

    static func fields(in root: NSView) -> [CollageNumericField] {
        var out: [CollageNumericField] = []
        func walk(_ v: NSView) {
            if v.isHidden { return }
            if let f = v as? CollageNumericField { out.append(f) }
            v.subviews.forEach(walk)
        }
        walk(root)
        return out
    }

    private static func neighbor(of field: CollageNumericField, in window: NSWindow, forward: Bool) -> (String, Int)? {
        guard let root = window.contentView else { return nil }
        let all = fields(in: root)
        guard let i = all.firstIndex(where: { $0 === field }), all.count > 1 else { return nil }
        let n = all[(i + (forward ? 1 : all.count - 1)) % all.count]
        let id = n.identifier?.rawValue ?? ""
        let ordinal = all.filter { $0.identifier?.rawValue == id }.firstIndex(where: { $0 === n }) ?? 0
        return (id, ordinal)
    }

    /// 提交后右栏可能已经重建：按标识与同名序号找回目标框并进入输入。
    static func restoreFocus(in window: NSWindow, attempt: Int = 0) {
        guard let want = pendingFocus, let root = window.contentView else { return }
        pendingFocus = nil
        let same = fields(in: root).filter { $0.identifier?.rawValue == want.id }
        guard !same.isEmpty else {
            guard attempt < 8 else { return }
            pendingFocus = want
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.1) { [weak window] in
                guard let window else { return }
                restoreFocus(in: window, attempt: attempt + 1)
            }
            return
        }
        window.layoutIfNeeded()
        same[min(want.ordinal, same.count - 1)].beginTyping()
    }
}

/// 数值框左侧的标题：在标题上左右拖动同样可以调节数值，单击则进入输入。
final class CollageScrubLabel: NSTextField {
    weak var field: CollageNumericField?

    convenience init(title: String, field: CollageNumericField) {
        self.init(labelWithString: title)
        self.field = field
    }

    override func resetCursorRects() { addCursorRect(bounds, cursor: .resizeLeftRight) }
    override func mouseDown(with event: NSEvent) { field?.pressBegan(event) }
    override func mouseDragged(with event: NSEvent) { field?.pressDragged(event) }
    override func mouseUp(with event: NSEvent) { field?.pressEnded(event) }
}

/// 在圆角底框内留出左右边距，并让编辑状态的文字与显示状态对齐。
private final class CollageNumericCell: NSTextFieldCell {
    private func inset(_ rect: NSRect) -> NSRect {
        guard rect.width > 14, rect.height > 4 else { return rect }
        var r = rect.insetBy(dx: 6, dy: 0)
        let h = ceil((font?.boundingRectForFont.height ?? 14) + 1)
        r.origin.y += max(0, (r.height - h) / 2)
        r.size.height = min(r.height, h)
        return r
    }
    override func drawingRect(forBounds rect: NSRect) -> NSRect { inset(rect) }
    override func select(withFrame rect: NSRect, in controlView: NSView, editor textObj: NSText, delegate: Any?, start selStart: Int, length selLength: Int) {
        super.select(withFrame: inset(rect), in: controlView, editor: textObj, delegate: delegate, start: selStart, length: selLength)
    }
    override func edit(withFrame rect: NSRect, in controlView: NSView, editor textObj: NSText, delegate: Any?, event: NSEvent?) {
        super.edit(withFrame: inset(rect), in: controlView, editor: textObj, delegate: delegate, event: event)
    }
}

enum CollageSpacingLink: String, Codable, CaseIterable {
    case margins, gaps, all

    var label: String {
        switch self {
        case .margins: return L10n.t("collage.precise.margins", "外边距")
        case .gaps: return L10n.t("collage.precise.gaps", "内间距")
        case .all: return L10n.t("collage.precise.all", "全部")
        }
    }

    func apply(_ value: CGFloat, to doc: inout CollageDocumentState) {
        let limited = max(0, min(self == .margins ? 240 : 160, value))
        if self != .gaps {
            doc.templateMarginH = limited
            doc.templateMarginV = limited
        }
        if self != .margins {
            doc.templateSpacingH = limited
            doc.templateSpacingV = limited
        }
    }
}
