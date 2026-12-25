import AppKit

/// 自由拼拖动、缩放时的吸附计算。全部用归一化画布坐标（左上原点），不碰视图状态，方便单独验证。
enum CollageSnapEngine {
    struct Gap {
        let start: CGFloat
        let end: CGFloat
        let cross: CGFloat
        var length: CGFloat { end - start }
    }

    /// 画布自己的吸附线：中心线、页边距，以及用户从标尺拉出的自定义参考线。
    /// 画布四边另有专门的优先吸附，不放在这里。
    static func canvasLines(axisX: Bool, state: CollageDocumentState, includeCustomGuides: Bool = true) -> [CGFloat] {
        let px = CollageRenderer.canvasPixelSize(for: state)
        let margin = axisX ? state.templateMarginH : state.templateMarginV
        let size = axisX ? px.width : px.height
        var lines: [CGFloat] = [0.5]
        let m = margin / max(1, size)
        if m > 0.0005 && m < 0.35 { lines += [m, 1 - m] }
        if includeCustomGuides {
            let wanted: CollageGuide.Axis = axisX ? .vertical : .horizontal
            for g in state.customGuides where g.axis == wanted && g.position > 0.001 && g.position < 0.999 {
                lines.append(g.position)
            }
        }
        return lines
    }

    /// 在同一行（或同一列）里，两个相邻框之间已有的空隙。
    static func existingGaps(among rects: [CGRect], axisX: Bool) -> [Gap] {
        guard rects.count >= 2, rects.count <= 80 else { return [] }
        var out: [Gap] = []
        for a in rects {
            for b in rects where b != a {
                let aMax = axisX ? a.maxX : a.maxY, bMin = axisX ? b.minX : b.minY
                guard bMin - aMax > 0.002 else { continue }
                let lo = axisX ? max(a.minY, b.minY) : max(a.minX, b.minX)
                let hi = axisX ? min(a.maxY, b.maxY) : min(a.maxX, b.maxX)
                guard hi - lo > 0.01 else { continue }
                let blocked = rects.contains { c in
                    guard c != a, c != b else { return false }
                    let cMin = axisX ? c.minX : c.minY, cMax = axisX ? c.maxX : c.maxY
                    let cLo = axisX ? c.minY : c.minX, cHi = axisX ? c.maxY : c.maxX
                    return cMin >= aMax - 0.0005 && cMax <= bMin + 0.0005 && min(cHi, hi) - max(cLo, lo) > 0
                }
                if !blocked { out.append(Gap(start: aMax, end: bMin, cross: (lo + hi) / 2)) }
            }
        }
        return out
    }

    /// 离 frame 最近的左（上）、右（下）邻居，要求在交叉方向上有交叠。
    static func neighbours(of f: CGRect, in others: [CGRect], axisX: Bool, slack: CGFloat) -> (before: CGRect?, after: CGRect?) {
        let overlapping = others.filter {
            (axisX ? min($0.maxY, f.maxY) - max($0.minY, f.minY) : min($0.maxX, f.maxX) - max($0.minX, f.minX)) > 0.01
        }
        let before = overlapping.filter { (axisX ? $0.maxX : $0.maxY) <= (axisX ? f.minX : f.minY) + slack }
            .max { (axisX ? $0.maxX : $0.maxY) < (axisX ? $1.maxX : $1.maxY) }
        let after = overlapping.filter { (axisX ? $0.minX : $0.minY) >= (axisX ? f.maxX : f.maxY) - slack }
            .min { (axisX ? $0.minX : $0.minY) < (axisX ? $1.minX : $1.minY) }
        return (before, after)
    }

    /// 让被拖的框与邻居的间距，等于别处已有的某个间距。返回需要平移的量。
    static func equalGapOffset(frame f: CGRect, others: [CGRect], axisX: Bool, threshold: CGFloat) -> CGFloat? {
        let gaps = existingGaps(among: others, axisX: axisX)
        guard !gaps.isEmpty else { return nil }
        let n = neighbours(of: f, in: others, axisX: axisX, slack: threshold)
        let size = axisX ? f.width : f.height
        let lo = axisX ? f.minX : f.minY
        var best: CGFloat?
        func consider(_ d: CGFloat) {
            if abs(d) <= threshold, best == nil || abs(d) < abs(best!) { best = d }
        }
        for g in gaps {
            if let b = n.before { consider((axisX ? b.maxX : b.maxY) + g.length - lo) }
            if let a = n.after { consider((axisX ? a.minX : a.minY) - g.length - size - lo) }
        }
        return best
    }

    /// 吸附完成后，为被拖框与邻居的间距生成标注；与别处相同的间距一起标成粉红色。
    static func spacingGuides(frame f: CGRect, others: [CGRect], exportPx: CGSize) -> [CollageSpacingGuide] {
        var guides: [CollageSpacingGuide] = []
        for axisX in [true, false] {
            let px = axisX ? exportPx.width : exportPx.height
            let eps = 0.75 / max(1, px)
            let n = neighbours(of: f, in: others, axisX: axisX, slack: 0.0002)
            let gaps = existingGaps(among: others, axisX: axisX)
            let lo = axisX ? f.minX : f.minY, hi = axisX ? f.maxX : f.maxY
            let mine: [(Gap, CGRect)] = [n.before, n.after].compactMap { $0 }.compactMap { o in
                let isBefore = (axisX ? o.maxX : o.maxY) <= lo + 0.0002
                let s = isBefore ? (axisX ? o.maxX : o.maxY) : hi
                let e = isBefore ? lo : (axisX ? o.minX : o.minY)
                guard e - s > 0.002 else { return nil }
                let cLo = axisX ? max(o.minY, f.minY) : max(o.minX, f.minX)
                let cHi = axisX ? min(o.maxY, f.maxY) : min(o.maxX, f.maxX)
                return (Gap(start: s, end: e, cross: (cLo + cHi) / 2), o)
            }
            let sideEqual = mine.count == 2 && abs(mine[0].0.length - mine[1].0.length) <= eps
            var shownOthers: [Gap] = []
            for (g, _) in mine {
                let matches = gaps.filter { abs($0.length - g.length) <= eps }
                let equal = sideEqual || !matches.isEmpty
                guides.append(CollageSpacingGuide(isHorizontal: axisX, start: g.start, end: g.end, cross: g.cross,
                                                  exportPixels: Int((g.length * px).rounded()), isEqualMatch: equal))
                guard !matches.isEmpty else { continue }
                for m in matches where !shownOthers.contains(where: { abs($0.start - m.start) < 1e-6 && abs($0.end - m.end) < 1e-6 && abs($0.cross - m.cross) < 1e-6 }) {
                    shownOthers.append(m)
                    guides.append(CollageSpacingGuide(isHorizontal: axisX, start: m.start, end: m.end, cross: m.cross,
                                                      exportPixels: Int((m.length * px).rounded()), isEqualMatch: true))
                }
            }
        }
        return guides
    }

    // MARK: 缩放吸附

    struct ResizeResult {
        var rect: CGRect
        var linesX: [CGFloat] = []
        var linesY: [CGFloat] = []
        var guides: [CollageSpacingGuide] = []
    }

    private struct Candidate {
        let growth: CGFloat
        let line: CGFloat?
        let sizeRefs: [CGRect]
    }

    /// 被拖动的边吸到画布边、中心、页边距、其他框的边和中心；
    /// 或让宽（高）与某个邻居相同。等比拖角时只取离得最近的一轴，另一轴跟随。
    static func resizeSnap(rect: CGRect, start: CGRect, left: Bool, top: Bool, changeX: Bool, changeY: Bool,
                           proportional: Bool, viewSize: CGSize, threshold: CGFloat, others: [CGRect],
                           state: CollageDocumentState, includeCustomGuides: Bool = true) -> ResizeResult {
        let exportPx = CollageRenderer.canvasPixelSize(for: state)
        func best(axisX: Bool) -> (cand: Candidate, dist: CGFloat)? {
            guard axisX ? changeX : changeY else { return nil }
            let isLow = axisX ? left : top
            let edge = axisX ? (isLow ? rect.minX : rect.maxX) : (isLow ? rect.minY : rect.maxY)
            let size = axisX ? rect.width : rect.height
            let scale = axisX ? viewSize.width : viewSize.height
            var targets: [CGFloat] = [0, 1] + canvasLines(axisX: axisX, state: state, includeCustomGuides: includeCustomGuides)
            for o in others { targets += axisX ? [o.minX, o.midX, o.maxX] : [o.minY, o.midY, o.maxY] }
            var found: (Candidate, CGFloat)?
            func offer(_ c: Candidate) {
                let d = abs(c.growth) * scale
                guard d <= threshold, size + c.growth > 0.0001 else { return }
                if found == nil || d < found!.1 { found = (c, d) }
            }
            for t in targets { offer(Candidate(growth: isLow ? edge - t : t - edge, line: t, sizeRefs: [])) }
            for o in others {
                let w = axisX ? o.width : o.height
                offer(Candidate(growth: w - size, line: nil, sizeRefs: [o]))
            }
            guard let f = found else { return nil }
            if f.0.line == nil {
                // 同尺寸的邻居都标出来，最多三个，优先离得近的。
                let w = size + f.0.growth
                let refs = others.filter { abs((axisX ? $0.width : $0.height) - w) < 0.0004 }
                    .sorted { hypot($0.midX - rect.midX, $0.midY - rect.midY) < hypot($1.midX - rect.midX, $1.midY - rect.midY) }
                return (Candidate(growth: f.0.growth, line: nil, sizeRefs: Array(refs.prefix(3))), f.1)
            }
            return f
        }
        let bx = best(axisX: true), by = best(axisX: false)
        let useX = bx != nil && (!proportional || by == nil || bx!.dist <= by!.dist)
        let useY = by != nil && (!proportional || bx == nil || by!.dist < bx!.dist)
        guard useX || useY else { return ResizeResult(rect: rect) }
        var w = rect.width + (useX ? bx!.cand.growth : 0)
        var h = rect.height + (useY ? by!.cand.growth : 0)
        if proportional {
            if useX { h = w * rect.height / rect.width } else { w = h * rect.width / rect.height }
        }
        guard w >= min(start.width, 0.06), h >= min(start.height, 0.06) else { return ResizeResult(rect: rect) }
        let x = !changeX ? rect.midX - w / 2 : (left ? rect.maxX - w : rect.minX)
        let y = !changeY ? rect.midY - h / 2 : (top ? rect.maxY - h : rect.minY)
        let out = CGRect(x: x, y: y, width: w, height: h)
        var result = ResizeResult(rect: out)
        func sizeGuides(axisX: Bool, refs: [CGRect]) {
            let label = axisX ? L10n.t("collage.guide.sameWidth", "等宽") : L10n.t("collage.guide.sameHeight", "等高")
            let px = axisX ? exportPx.width : exportPx.height
            let mine = axisX ? out.width : out.height
            result.guides.append(CollageSpacingGuide(isHorizontal: axisX, start: axisX ? out.minX : out.minY,
                                                     end: axisX ? out.maxX : out.maxY, cross: axisX ? out.minY : out.minX,
                                                     exportPixels: Int((mine * px).rounded()), isEqualMatch: true, label: label))
            for r in refs {
                result.guides.append(CollageSpacingGuide(isHorizontal: axisX, start: axisX ? r.minX : r.minY,
                                                         end: axisX ? r.maxX : r.maxY, cross: axisX ? r.minY : r.minX,
                                                         exportPixels: Int((mine * px).rounded()), isEqualMatch: true, label: label))
            }
        }
        if useX {
            if let l = bx!.cand.line { result.linesX = [l] } else { sizeGuides(axisX: true, refs: bx!.cand.sizeRefs) }
        }
        if useY {
            if let l = by!.cand.line { result.linesY = [l] } else { sizeGuides(axisX: false, refs: by!.cand.sizeRefs) }
        }
        return result
    }
}
