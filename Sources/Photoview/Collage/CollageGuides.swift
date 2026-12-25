import AppKit
import CoreGraphics

/// 画布顶部 / 左侧标尺与可拖拽参考线（仅自由拼模式显示，绝不进入导出成品，预览模式自动隐藏）。
extension CollageCanvasView {
    static let rulerThickness: CGFloat = 18

    var rulersVisible: Bool {
        showRulers && state.mode == .freeform && !isPreviewingFinal && !hideChromeForSnapshot
    }

    var topRulerRect: CGRect {
        let t = Self.rulerThickness
        return CGRect(x: t, y: bounds.maxY - t, width: max(0, bounds.width - t), height: t)
    }

    var leftRulerRect: CGRect {
        let t = Self.rulerThickness
        return CGRect(x: 0, y: 0, width: t, height: max(0, bounds.height - t))
    }

    var rulerCornerRect: CGRect {
        let t = Self.rulerThickness
        return CGRect(x: 0, y: bounds.maxY - t, width: t, height: t)
    }

    /// 命中的参考线（视图坐标点，容差 ±5pt）。优先返回正在悬停或距离最近的一条。
    func hitTestGuide(at viewPt: NSPoint) -> CollageGuide? {
        guard rulersVisible, !state.customGuides.isEmpty else { return nil }
        guard !topRulerRect.contains(viewPt), !leftRulerRect.contains(viewPt), !rulerCornerRect.contains(viewPt) else { return nil }
        let cr = canvasRectInView
        guard cr.width > 1, cr.height > 1 else { return nil }
        var best: (guide: CollageGuide, dist: CGFloat)?
        for g in state.customGuides {
            let d: CGFloat
            switch g.axis {
            case .vertical:
                d = abs(viewPt.x - (cr.minX + g.position * cr.width))
            case .horizontal:
                d = abs(viewPt.y - (cr.maxY - g.position * cr.height))
            }
            if d <= 5.0, best == nil || d < best!.dist { best = (g, d) }
        }
        return best?.guide
    }

    /// 根据鼠标视图坐标计算参考线归一化位置与是否处于「拖回删除区」。
    func guidePosition(for axis: CollageGuide.Axis, viewPt: NSPoint, shiftHeld: Bool, optionHeld: Bool) -> (norm: CGFloat, willDelete: Bool) {
        let cr = canvasRectInView
        let exportPx = CollageRenderer.canvasPixelSize(for: state)
        let t = Self.rulerThickness
        let rawNorm: CGFloat
        let onRuler: Bool
        switch axis {
        case .horizontal:
            rawNorm = (cr.maxY - viewPt.y) / max(1, cr.height)
            onRuler = viewPt.y >= bounds.maxY - t
        case .vertical:
            rawNorm = (viewPt.x - cr.minX) / max(1, cr.width)
            onRuler = viewPt.x <= t
        }
        let willDelete = onRuler || rawNorm < -0.015 || rawNorm > 1.015
        var norm = max(0, min(1, rawNorm))
        if !willDelete && !optionHeld {
            let viewLen = axis == .vertical ? cr.width : cr.height
            let pxLen = axis == .vertical ? exportPx.width : exportPx.height
            if shiftHeld {
                let px = ((norm * pxLen) / 50).rounded() * 50
                norm = max(0, min(1, px / max(1, pxLen)))
            } else if abs((norm - 0.5) * viewLen) <= 5 {
                norm = 0.5
            }
        }
        return (norm, willDelete)
    }

    /// 绘制自定义参考线（画在画布上方、标尺下方）。
    func drawCustomGuides(in ctx: CGContext, canvasRect cr: CGRect) {
        guard rulersVisible else { return }
        let t = Self.rulerThickness
        let clipRect = CGRect(x: t, y: 0, width: max(0, bounds.width - t), height: max(0, bounds.height - t))
        let exportPx = CollageRenderer.canvasPixelSize(for: state)
        let activeDrag = activeGuideDragInfo()

        ctx.saveGState()
        ctx.clip(to: clipRect)

        for g in state.customGuides {
            if let drag = activeDrag, drag.id == g.id { continue }
            let isHover = hoveredGuideID == g.id
            strokeGuideLine(in: ctx, axis: g.axis, position: g.position, canvasRect: cr,
                            color: isHover ? NSColor(srgbRed: 0.22, green: 0.74, blue: 0.97, alpha: 1)
                                           : NSColor(srgbRed: 0.13, green: 0.83, blue: 0.93, alpha: 0.82),
                            lineWidth: isHover ? 1.6 : 1.0, dashed: false)
        }

        if let drag = activeDrag {
            let color = drag.willDelete
                ? NSColor.systemRed.withAlphaComponent(0.92)
                : NSColor(srgbRed: 0.22, green: 0.74, blue: 0.97, alpha: 1)
            strokeGuideLine(in: ctx, axis: drag.axis, position: drag.position, canvasRect: cr,
                            color: color, lineWidth: 1.5, dashed: drag.willDelete)
            let pxVal = Int((drag.position * (drag.axis == .vertical ? exportPx.width : exportPx.height)).rounded())
            let label = drag.willDelete
                ? L10n.t("collage.guides.releaseDelete", "松开删除参考线")
                : (drag.axis == .vertical ? "X \(pxVal) px" : "Y \(pxVal) px")
            drawGuidePill(in: ctx, text: label, near: drag.cursorPt, color: color)
        }

        ctx.restoreGState()
    }

    private func strokeGuideLine(in ctx: CGContext, axis: CollageGuide.Axis, position: CGFloat,
                                 canvasRect cr: CGRect, color: NSColor, lineWidth: CGFloat, dashed: Bool) {
        let t = Self.rulerThickness
        ctx.saveGState()
        ctx.setStrokeColor(color.cgColor)
        ctx.setLineWidth(lineWidth)
        if dashed { ctx.setLineDash(phase: 0, lengths: [5, 4]) }
        switch axis {
        case .vertical:
            let x = (cr.minX + position * cr.width).rounded() + 0.5
            ctx.move(to: CGPoint(x: x, y: 0))
            ctx.addLine(to: CGPoint(x: x, y: bounds.maxY - t))
        case .horizontal:
            let y = (cr.maxY - position * cr.height).rounded() + 0.5
            ctx.move(to: CGPoint(x: t, y: y))
            ctx.addLine(to: CGPoint(x: bounds.maxX, y: y))
        }
        ctx.strokePath()
        ctx.restoreGState()
    }

    private func drawGuidePill(in ctx: CGContext, text: String, near pt: NSPoint, color: NSColor) {
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.monospacedDigitSystemFont(ofSize: 10.5, weight: .semibold),
            .foregroundColor: NSColor.white,
        ]
        let sz = (text as NSString).size(withAttributes: attrs)
        let w = ceil(sz.width) + 12
        let h: CGFloat = 20
        let t = Self.rulerThickness
        let x = max(t + 6, min(bounds.maxX - w - 6, pt.x + 12))
        let y = max(8, min(bounds.maxY - t - h - 6, pt.y - h - 10))
        let pill = CGRect(x: x, y: y, width: w, height: h)
        ctx.saveGState()
        ctx.setFillColor(color.cgColor)
        ctx.addPath(CGPath(roundedRect: pill, cornerWidth: 5, cornerHeight: 5, transform: nil))
        ctx.fillPath()
        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)
        (text as NSString).draw(at: NSPoint(x: pill.minX + 6, y: pill.minY + (h - sz.height) * 0.5), withAttributes: attrs)
        NSGraphicsContext.restoreGraphicsState()
        ctx.restoreGState()
    }

    /// 绘制顶部和左侧像素标尺（拖动拉出参考线）。
    func drawRulers(in ctx: CGContext, canvasRect cr: CGRect) {
        guard rulersVisible else { return }
        let t = Self.rulerThickness
        let exportPx = CollageRenderer.canvasPixelSize(for: state)
        guard cr.width > 1, cr.height > 1, exportPx.width > 1, exportPx.height > 1 else { return }

        let bg = NSColor(white: 0.145, alpha: 0.96).cgColor
        let border = NSColor(white: 1, alpha: 0.12).cgColor
        let tickColor = NSColor(white: 1, alpha: 0.34).cgColor
        let minorTickColor = NSColor(white: 1, alpha: 0.16).cgColor
        let labelAttrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.monospacedDigitSystemFont(ofSize: 8.5, weight: .regular),
            .foregroundColor: NSColor(white: 0.70, alpha: 1),
        ]

        ctx.saveGState()
        // 背景条
        ctx.setFillColor(bg)
        ctx.fill(topRulerRect)
        ctx.fill(leftRulerRect)
        ctx.fill(rulerCornerRect)

        // 分割细线
        ctx.setStrokeColor(border)
        ctx.setLineWidth(1)
        ctx.move(to: CGPoint(x: 0, y: bounds.maxY - t + 0.5))
        ctx.addLine(to: CGPoint(x: bounds.maxX, y: bounds.maxY - t + 0.5))
        ctx.move(to: CGPoint(x: t - 0.5, y: 0))
        ctx.addLine(to: CGPoint(x: t - 0.5, y: bounds.maxY))
        ctx.strokePath()

        func majorStep(pxPerPt: CGFloat) -> CGFloat {
            let candidates: [CGFloat] = [50, 100, 200, 400, 500, 1000, 2000]
            let target = 56 * pxPerPt
            return candidates.first { $0 >= target } ?? 2000
        }

        // 顶部标尺刻度（水平 X，单位：导出 px）
        ctx.saveGState()
        ctx.clip(to: topRulerRect)
        let pxPerPtX = exportPx.width / cr.width
        let stepX = majorStep(pxPerPt: pxPerPtX)
        let minorX = stepX / 5
        let minPxX = floor(((topRulerRect.minX - cr.minX) * pxPerPtX) / minorX) * minorX
        let maxPxX = ceil(((topRulerRect.maxX - cr.minX) * pxPerPtX) / minorX) * minorX
        var vx = minPxX
        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)
        while vx <= maxPxX {
            let x = (cr.minX + vx / pxPerPtX).rounded() + 0.5
            let isMajor = abs(vx.truncatingRemainder(dividingBy: stepX)) < 0.01
            ctx.setStrokeColor(isMajor ? tickColor : minorTickColor)
            ctx.setLineWidth(1)
            let h: CGFloat = isMajor ? 7 : 3.5
            ctx.move(to: CGPoint(x: x, y: bounds.maxY - t))
            ctx.addLine(to: CGPoint(x: x, y: bounds.maxY - t + h))
            ctx.strokePath()
            if isMajor && vx >= 0 && vx <= exportPx.width + 0.5 {
                ("\(Int(vx.rounded()))" as NSString).draw(at: NSPoint(x: x + 2, y: bounds.maxY - 12), withAttributes: labelAttrs)
            }
            vx += minorX
        }
        NSGraphicsContext.restoreGraphicsState()
        ctx.restoreGState()

        // 左侧标尺刻度（垂直 Y，从画布顶边向下）
        ctx.saveGState()
        ctx.clip(to: leftRulerRect)
        let pxPerPtY = exportPx.height / cr.height
        let stepY = majorStep(pxPerPt: pxPerPtY)
        let minorY = stepY / 5
        let minPxY = floor(((cr.maxY - leftRulerRect.maxY) * pxPerPtY) / minorY) * minorY
        let maxPxY = ceil(((cr.maxY - leftRulerRect.minY) * pxPerPtY) / minorY) * minorY
        var vy = minPxY
        while vy <= maxPxY {
            let y = (cr.maxY - vy / pxPerPtY).rounded() + 0.5
            let isMajor = abs(vy.truncatingRemainder(dividingBy: stepY)) < 0.01
            ctx.setStrokeColor(isMajor ? tickColor : minorTickColor)
            ctx.setLineWidth(1)
            let w: CGFloat = isMajor ? 5.5 : 3.0
            ctx.move(to: CGPoint(x: t, y: y))
            ctx.addLine(to: CGPoint(x: t - w, y: y))
            ctx.strokePath()
            if isMajor && vy >= 0 && vy <= exportPx.height + 0.5 {
                ctx.saveGState()
                ctx.translateBy(x: 2.5, y: y - 2)
                ctx.rotate(by: -.pi / 2)
                NSGraphicsContext.saveGraphicsState()
                NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)
                ("\(Int(vy.rounded()))" as NSString).draw(at: .zero, withAttributes: labelAttrs)
                NSGraphicsContext.restoreGraphicsState()
                ctx.restoreGState()
            }
            vy += minorY
        }
        ctx.restoreGState()

        // 左上角标尺交汇角块（显示 px 标记）
        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)
        ("px" as NSString).draw(at: NSPoint(x: 3.5, y: bounds.maxY - 14), withAttributes: [
            .font: NSFont.systemFont(ofSize: 8.5, weight: .medium),
            .foregroundColor: NSColor(white: 0.58, alpha: 1),
        ])
        NSGraphicsContext.restoreGraphicsState()

        ctx.restoreGState()
    }

    @objc func ctxDeleteGuide(_ sender: NSMenuItem) {
        guard let id = sender.representedObject as? UUID else { return }
        let before = state
        var list = state.customGuides
        list.removeAll { $0.id == id }
        state.guides = list.isEmpty ? nil : list
        hoveredGuideID = nil
        delegate?.canvasDidCommitState(from: before, to: state, actionName: L10n.t("collage.guides.delete", "删除参考线"))
        needsDisplay = true
    }

    @objc func ctxClearAllGuides(_ sender: Any?) {
        guard !state.customGuides.isEmpty else { return }
        let before = state
        state.guides = nil
        hoveredGuideID = nil
        delegate?.canvasDidCommitState(from: before, to: state, actionName: L10n.t("collage.guides.clearAll", "清除全部参考线"))
        needsDisplay = true
    }

    @objc func ctxToggleRulers(_ sender: Any?) {
        showRulers.toggle()
    }

    @objc func ctxToggleSnap(_ sender: Any?) {
        snapEnabled.toggle()
    }
}
