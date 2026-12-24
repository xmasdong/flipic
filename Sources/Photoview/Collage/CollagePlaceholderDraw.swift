import AppKit

extension CollageRenderer {
    /// 空相框在编辑画布和缩略图里的样子：淡灰底、虚线框、编号，大一点的框再加一行轻提示。
    /// 随相框一起旋转；编号文字不镜像。cgFrame 是 CoreGraphics 坐标（左下原点）。
    static func drawPlaceholder(_ item: CollageItem, cgFrame: CGRect, pxScale: CGFloat, cornerRadius: CGFloat,
                                in ctx: CGContext, hint: Bool) {
        guard cgFrame.width > 2, cgFrame.height > 2 else { return }
        let cornerR = max(0, min(min(cgFrame.width, cgFrame.height) * 0.48, cornerRadius * pxScale))
        let shapeKind = item.shapeLayer?.kind ?? .rectangle
        let path = shapeKind.cgPath(in: cgFrame, cornerRadius: cornerR)
        ctx.saveGState()
        if abs(item.rotationDegrees) > 0.05 {
            ctx.translateBy(x: cgFrame.midX, y: cgFrame.midY)
            ctx.rotate(by: -item.rotationDegrees * .pi / 180.0)
            ctx.translateBy(x: -cgFrame.midX, y: -cgFrame.midY)
        }
        ctx.setFillColor(NSColor(white: 0.5, alpha: 0.16).cgColor)
        ctx.addPath(path)
        ctx.fillPath()
        let line = max(1, min(2, min(cgFrame.width, cgFrame.height) / 80))
        ctx.setStrokeColor(NSColor(white: 0.5, alpha: 0.5).cgColor)
        ctx.setLineDash(phase: 0, lengths: [5 * line, 4 * line])
        ctx.setLineWidth(line)
        ctx.addPath(path)
        ctx.strokePath()
        ctx.setLineDash(phase: 0, lengths: [])

        let side = min(cgFrame.width, cgFrame.height)
        let numberSize = max(10, min(44, side * 0.26))
        let number = "\(item.placeholderNumber ?? 0)"
        let numberAttrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.monospacedDigitSystemFont(ofSize: numberSize, weight: .semibold),
            .foregroundColor: NSColor(white: 0.5, alpha: 0.95),
        ]
        let numberSizePx = (number as NSString).size(withAttributes: numberAttrs)
        let showHint = hint && side > 90
        let hintText = L10n.t("tpl.dropHint", "拖入照片")
        let hintAttrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.systemFont(ofSize: max(10, min(13, side * 0.08)), weight: .regular),
            .foregroundColor: NSColor(white: 0.5, alpha: 0.85),
        ]
        let hintSizePx = (hintText as NSString).size(withAttributes: hintAttrs)
        let gap: CGFloat = showHint ? 4 : 0
        let total = numberSizePx.height + (showHint ? gap + hintSizePx.height : 0)
        let top = cgFrame.midY + total / 2

        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)
        (number as NSString).draw(at: NSPoint(x: cgFrame.midX - numberSizePx.width / 2, y: top - numberSizePx.height),
                                  withAttributes: numberAttrs)
        if showHint {
            (hintText as NSString).draw(at: NSPoint(x: cgFrame.midX - hintSizePx.width / 2,
                                                    y: top - numberSizePx.height - gap - hintSizePx.height),
                                        withAttributes: hintAttrs)
        }
        NSGraphicsContext.restoreGraphicsState()
        ctx.restoreGState()
    }
}
