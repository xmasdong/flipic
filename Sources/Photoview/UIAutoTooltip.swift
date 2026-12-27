import AppKit
import ObjectiveC

/// 单行标签垂直居中 Cell：修复 macOS AppKit 中固定高度的 NSTextField 文字偏顶贴边问题。
final class VerticallyCenteredTextFieldCell: NSTextFieldCell {
    var horizontalInset: CGFloat = 0

    override func drawingRect(forBounds rect: NSRect) -> NSRect {
        let insetRect = rect.insetBy(dx: horizontalInset, dy: 0)
        let titleRect = super.drawingRect(forBounds: insetRect)
        let textH = attributedStringValue.size().height
        let dy = floor((insetRect.height - textH) / 2.0)
        return NSRect(x: titleRect.origin.x, y: insetRect.origin.y + max(0, dy),
                      width: titleRect.width, height: min(insetRect.height, ceil(textH) + 1))
    }

    override var cellSize: NSSize {
        var s = super.cellSize
        s.width += horizontalInset * 2
        return s
    }
}

/// 全局「省略号自动补全悬停提示」监控器：
/// 鼠标移到任何按钮（NSButton）、分段控件（NSSegmentedControl）或单行静态标签（NSTextField）上时，
/// 若文字被截断成省略号且控件本身没有更丰富的自定义 toolTip，自动将完整文案设为 toolTip，
/// 确保 14 种语言、窄窗口或小按钮下悬停都能看到完整功能名称。
final class TruncationTooltipMonitor {
    private static var installed = false
    private static var autoTipKey: UInt8 = 0
    private static weak var lastView: NSView?
    private static var lastSegment: Int = -1

    static func install() {
        guard !installed else { return }
        installed = true
        NSEvent.addLocalMonitorForEvents(matching: [.mouseMoved, .mouseEntered]) { event in
            handleHover(event)
            return event
        }
    }

    private static func isAutoTip(_ view: NSView) -> Bool {
        (objc_getAssociatedObject(view, &autoTipKey) as? Bool) == true
    }

    private static func setAutoTip(_ view: NSView, _ value: String?) {
        view.toolTip = value
        objc_setAssociatedObject(view, &autoTipKey, value != nil, .OBJC_ASSOCIATION_RETAIN_NONATOMIC)
    }

    private static func handleHover(_ event: NSEvent) {
        guard let win = event.window ?? NSApp.keyWindow,
              let content = win.contentView else { return }
        let pt = content.convert(event.locationInWindow, from: nil)
        guard let hit = content.hitTest(pt) else { return }

        // 向上找到最近的 NSButton / NSSegmentedControl / NSTextField
        var cur: NSView? = hit
        while let v = cur {
            if let btn = v as? NSButton {
                updateButtonTooltipIfNeeded(btn)
                return
            }
            if let seg = v as? NSSegmentedControl {
                updateSegmentedTooltipIfNeeded(seg, windowPoint: event.locationInWindow)
                return
            }
            if let tf = v as? NSTextField, !tf.isEditable {
                updateTextFieldTooltipIfNeeded(tf)
                return
            }
            cur = v.superview
        }
    }

    static func updateButtonTooltipIfNeeded(_ btn: NSButton) {
        guard btn !== lastView || isAutoTip(btn) else { return }
        lastView = btn
        let title = btn.title.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !title.isEmpty else { return }
        // 若业务已手动设置过更详细的自定义 toolTip，绝不覆盖
        if let existing = btn.toolTip, !existing.isEmpty, !isAutoTip(btn) { return }
        guard let cell = btn.cell else { return }
        let needed = cell.cellSize(forBounds: NSRect(x: 0, y: 0, width: 10_000, height: max(20, btn.bounds.height)))
        if needed.width > btn.bounds.width + 0.5 {
            setAutoTip(btn, title)
        } else if isAutoTip(btn) {
            setAutoTip(btn, nil)
        }
    }

    static func updateTextFieldTooltipIfNeeded(_ tf: NSTextField) {
        guard tf !== lastView || isAutoTip(tf) else { return }
        lastView = tf
        let text = tf.stringValue.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !text.isEmpty else { return }
        if let existing = tf.toolTip, !existing.isEmpty, !isAutoTip(tf) { return }
        // 仅针对单行截断型标签（避免多行段落误触发）
        guard tf.maximumNumberOfLines == 1 || tf.lineBreakMode == .byTruncatingTail || tf.lineBreakMode == .byTruncatingMiddle else { return }
        guard let cell = tf.cell else { return }
        let needed = cell.cellSize(forBounds: NSRect(x: 0, y: 0, width: 10_000, height: max(18, tf.bounds.height)))
        if needed.width > tf.bounds.width + 0.5 {
            setAutoTip(tf, text)
        } else if isAutoTip(tf) {
            setAutoTip(tf, nil)
        }
    }

    private static func updateSegmentedTooltipIfNeeded(_ seg: NSSegmentedControl, windowPoint: NSPoint) {
        let local = seg.convert(windowPoint, from: nil)
        let count = seg.segmentCount
        guard count > 0, seg.bounds.width > 1 else { return }
        let segW = seg.bounds.width / CGFloat(count)
        let idx = max(0, min(count - 1, Int(local.x / max(1, segW))))
        guard seg !== lastView || idx != lastSegment else { return }
        lastView = seg
        lastSegment = idx
        guard let label = seg.label(forSegment: idx)?.trimmingCharacters(in: .whitespacesAndNewlines), !label.isEmpty else { return }
        if let existing = seg.toolTip(forSegment: idx), !existing.isEmpty { return }
        let font = seg.font ?? NSFont.systemFont(ofSize: NSFont.systemFontSize(for: seg.controlSize))
        let textW = (label as NSString).size(withAttributes: [.font: font]).width
        let actualW = seg.width(forSegment: idx) > 0 ? seg.width(forSegment: idx) : segW
        if textW + 10 > actualW {
            seg.setToolTip(label, forSegment: idx)
        }
    }
}
