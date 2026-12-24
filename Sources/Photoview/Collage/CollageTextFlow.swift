import AppKit
import CoreText

/// 文字框的两种非直排形态：竖排（列从右到左，列内从上到下）和弧形（单个圆弧上逐字摆放）。
/// 都从 `attributedString()` 取字，所以字体、字号、颜色、字间距、分段样式与横排完全一致；
/// 画布、导出、复制走同一个 `draw(in:rect:)`。
///
/// 弧形的多行取舍：每一行各自绕同一个圆心排成同心弧，第一行半径最大（上拱）或最小（下弯），
/// 行距 = 行高 + 段间距。不是只取第一行。
extension CollageTextLayer {
    static let verticalFormsKey = NSAttributedString.Key(kCTVerticalFormsAttributeName as String)
    static let arcLimit: CGFloat = 100

    /// 弧形生效：横排且弯曲度不为 0。
    var isArc: Bool { !vertical && abs(arc) > 0.001 }

    /// 去掉弧形的直排形态。画布原位编辑时用它排版。
    var straightForm: CollageTextLayer {
        var copy = self
        copy.arc = 0
        return copy
    }

    // MARK: 竖排

    /// 竖排自排版：汉字、假名、全角标点直立，字母数字等按单词整体顺时针转 90 度；
    /// 列从右到左，列内从上到下。不用 CoreText 的竖排框，因为系统字体等没有竖排字形的字体
    /// 会让拉丁字母直立堆叠，而摄影师要的是标准竖排（拉丁字横躺）。
    struct VerticalPiece {
        var line: CTLine
        var upright: Bool
        var color: CGColor
        /// 直立字：字形竖排原点（格子顶边中点）；横躺字：基线起点。框内坐标，Y 向上。
        var point: CGPoint
        var ascent: CGFloat
        var descent: CGFloat
        /// 表意文字按墨迹居中；标点保持字体自己的方格位置。
        var inkCentered: Bool = false
    }

    private static func isUpright(_ scalar: UInt32) -> Bool {
        switch scalar {
        case 0x1100...0x11FF, 0x2010...0x2027, 0x2460...0x24FF, 0x25A0...0x26FF, 0x2E80...0x2FDF, 0x3000...0x30FF,
             0x3130...0x318F, 0x31C0...0x31FF, 0x3200...0x4DBF, 0x4E00...0x9FFF, 0xA960...0xA97F, 0xAC00...0xD7FF,
             0xF900...0xFAFF, 0xFE10...0xFE1F, 0xFE30...0xFE4F, 0xFF00...0xFFEF, 0x1F000...0x1FAFF, 0x20000...0x3FFFF:
            return true
        default: return false
        }
    }

    private static let noStart = Set("。，、．：；！？）］｝〕〉》」』】〙〗〟’”゛゜ゝゞ々ーァィゥェォッャュョヮヵヶぁぃぅぇぉっゃゅょゎ…‥・")
    private static let noEnd = Set("（［｛〔〈《「『【〘〖〝‘“")

    private struct VToken {
        var range: NSRange
        var upright: Bool
        var length: CGFloat       // 沿列方向占用
        var trailing: CGFloat     // 末尾空白（折行时不计）
        var size: CGFloat
        var line: CTLine
        var ascent: CGFloat
        var descent: CGFloat
        var noStart: Bool
        var noEnd: Bool
        var isSpace: Bool
    }

    func verticalLayout() -> (size: CGSize, pieces: [VerticalPiece]) {
        let attributed = attributedString()
        let ns = attributed.string as NSString
        let top = maxFontSize
        let limit: CGFloat = autoWidth ? .greatestFiniteMagnitude : max(columnHeight, ceil(top * 0.8))
        func sizeAt(_ i: Int) -> CGFloat { (attributed.attribute(.font, at: i, effectiveRange: nil) as? NSFont)?.pointSize ?? fontSize }
        func kernAt(_ i: Int) -> CGFloat { (attributed.attribute(.kern, at: i, effectiveRange: nil) as? NSNumber).map { CGFloat($0.doubleValue) } ?? 0 }
        func colorAt(_ i: Int) -> CGColor {
            ((attributed.attribute(.foregroundColor, at: i, effectiveRange: nil) as? NSColor) ?? .black).cgColor
        }
        func sideways(_ range: NSRange) -> VToken {
            let line = CTLineCreateWithAttributedString(attributed.attributedSubstring(from: range))
            var a: CGFloat = 0, d: CGFloat = 0, l: CGFloat = 0
            let w = CGFloat(CTLineGetTypographicBounds(line, &a, &d, &l))
            let text = ns.substring(with: range)
            return VToken(range: range, upright: false, length: w, trailing: CGFloat(CTLineGetTrailingWhitespaceWidth(line)),
                          size: sizeAt(range.location), line: line, ascent: a, descent: d, noStart: false, noEnd: false,
                          isSpace: text.allSatisfy { $0 == " " || $0 == "\t" })
        }
        func upright(_ range: NSRange) -> VToken {
            let sub = NSMutableAttributedString(attributedString: attributed.attributedSubstring(from: range))
            sub.addAttribute(Self.verticalFormsKey, value: true, range: NSRange(location: 0, length: sub.length))
            let size = sizeAt(range.location)
            let first = ns.substring(with: range).first
            return VToken(range: range, upright: true, length: size + kernAt(range.location), trailing: kernAt(range.location),
                          size: size, line: CTLineCreateWithAttributedString(sub), ascent: 0, descent: 0,
                          noStart: first.map(Self.noStart.contains) ?? false, noEnd: first.map(Self.noEnd.contains) ?? false, isSpace: false)
        }

        // 1. 段落 -> 词元
        var paragraphs: [[VToken]] = []
        var cursor = 0
        var bounds: [NSRange] = []
        for i in 0..<ns.length where ns.character(at: i) == 10 {
            bounds.append(NSRange(location: cursor, length: i - cursor)); cursor = i + 1
        }
        bounds.append(NSRange(location: cursor, length: ns.length - cursor))
        for para in bounds {
            var tokens: [VToken] = []
            var i = para.location
            let end = para.location + para.length
            while i < end {
                let r = ns.rangeOfComposedCharacterSequence(at: i)
                let scalar = ns.substring(with: r).unicodeScalars.first?.value ?? 0
                if Self.isUpright(scalar) { tokens.append(upright(r)); i = r.location + r.length; continue }
                // 一段连续的横躺字：按单词切开，单词本身比列还长就逐字切
                var j = r.location + r.length
                while j < end {
                    let n = ns.rangeOfComposedCharacterSequence(at: j)
                    if Self.isUpright(ns.substring(with: n).unicodeScalars.first?.value ?? 0) { break }
                    j = n.location + n.length
                }
                var wordStart = i
                var k = i
                while k < j {
                    let n = ns.rangeOfComposedCharacterSequence(at: k)
                    k = n.location + n.length
                    let isSpace = ns.substring(with: n) == " "
                    let nextIsSpace = k < j && ns.substring(with: ns.rangeOfComposedCharacterSequence(at: k)) == " "
                    if k == j || (isSpace && !nextIsSpace) {
                        let word = sideways(NSRange(location: wordStart, length: k - wordStart))
                        if word.length - word.trailing > limit {
                            var c = wordStart
                            while c < k {
                                let m = ns.rangeOfComposedCharacterSequence(at: c)
                                tokens.append(sideways(m)); c = m.location + m.length
                            }
                        } else { tokens.append(word) }
                        wordStart = k
                    }
                }
                i = j
            }
            paragraphs.append(tokens)
        }

        // 2. 分列
        struct Column { var items: [(token: VToken, offset: CGFloat)] = []; var length: CGFloat = 0; var gapAfter: CGFloat = 0 }
        var columns: [Column] = []
        for (index, tokens) in paragraphs.enumerated() {
            var column = Column()
            var offset = firstLineIndent
            func close() { columns.append(column); column = Column(); offset = 0 }
            for (t, token) in tokens.enumerated() {
                let visible = token.length - token.trailing
                if column.items.isEmpty && offset == 0 && token.isSpace && !columns.isEmpty && t > 0 { continue }
                var wrap = !column.items.isEmpty && !token.noStart && offset + visible > limit + 0.01
                if !wrap, token.noEnd, !column.items.isEmpty, t + 1 < tokens.count,
                   offset + token.length + (tokens[t + 1].length - tokens[t + 1].trailing) > limit + 0.01 { wrap = true }
                if wrap { close() }
                column.items.append((token, offset))
                offset += token.length
                column.length = offset - token.trailing
            }
            if index < paragraphs.count - 1 { column.gapAfter = paragraphSpacing }
            columns.append(column)
        }

        // 3. 框大小与摆放
        let pad = ceil(top * 0.25)
        func pitch(_ c: Column) -> CGFloat { (c.items.map(\.token.size).max() ?? fontSize) * 1.4 }
        let across = columns.reduce(0) { $0 + pitch($1) + $1.gapAfter }
        let longest = columns.map(\.length).max() ?? 0
        let height = autoWidth ? max(ceil(longest) + ceil(top * 0.08) + 2, ceil(top * 0.5)) : limit
        let width = max(ceil(across) + pad, ceil(top * 1.45))
        var pieces: [VerticalPiece] = []
        var right = width - (width - across) / 2
        for column in columns {
            let p = pitch(column)
            let cx = right - p / 2
            right -= p + column.gapAfter
            let extra = max(0, height - column.length)
            let startY = height - (alignment == 1 ? extra / 2 : (alignment == 2 ? extra : 0))
            for (token, offset) in column.items {
                let y = startY - offset
                let color = colorAt(token.range.location)
                if token.upright {
                    let scalar = ns.substring(with: token.range).unicodeScalars.first?.value ?? 0
                    let ideograph = (0x3040...0x30FF).contains(scalar) || (0x3400...0x9FFF).contains(scalar)
                        || (0xAC00...0xD7FF).contains(scalar) || (0xF900...0xFAFF).contains(scalar) || scalar >= 0x20000
                    pieces.append(VerticalPiece(line: token.line, upright: true, color: color, point: CGPoint(x: cx, y: y),
                                                ascent: 0, descent: 0, inkCentered: ideograph))
                } else {
                    pieces.append(VerticalPiece(line: token.line, upright: false, color: color,
                                                point: CGPoint(x: cx - (token.ascent - token.descent) / 2, y: y),
                                                ascent: token.ascent, descent: token.descent))
                }
            }
        }
        return (CGSize(width: width, height: height), pieces)
    }

    func drawVerticalContent(in ctx: CGContext) {
        let layout = verticalLayout()
        let oldMatrix = ctx.textMatrix
        ctx.textMatrix = .identity
        for piece in layout.pieces {
            ctx.saveGState()
            ctx.textMatrix = .identity   // CTLineDraw 会推进文字位置，每块都要复位
            if piece.upright {
                ctx.setFillColor(piece.color)
                for run in CTLineGetGlyphRuns(piece.line) as! [CTRun] {
                    let count = CTRunGetGlyphCount(run)
                    guard count > 0 else { continue }
                    let font = (CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName as String] as! CTFont
                    var glyphs = [CGGlyph](repeating: 0, count: count)
                    CTRunGetGlyphs(run, CFRange(), &glyphs)
                    // 字形居中在 em 方格里：横向按字宽居中，纵向按上下行高居中。
                    var advances = [CGSize](repeating: .zero, count: count)
                    CTFontGetAdvancesForGlyphs(font, .horizontal, glyphs, &advances, count)
                    let em = CTFontGetSize(font)
                    let dropY = em / 2 + (CTFontGetAscent(font) - CTFontGetDescent(font)) / 2
                    var origins = advances.map { CGPoint(x: piece.point.x - $0.width / 2, y: piece.point.y - dropY) }
                    if piece.inkCentered {
                        var boxes = [CGRect](repeating: .zero, count: count)
                        CTFontGetBoundingRectsForGlyphs(font, .horizontal, glyphs, &boxes, count)
                        for i in 0..<count where !boxes[i].isEmpty {
                            origins[i] = CGPoint(x: piece.point.x - boxes[i].midX, y: piece.point.y - em / 2 - boxes[i].midY)
                        }
                    }
                    CTFontDrawGlyphs(font, glyphs, &origins, count, ctx)
                }
            } else {
                ctx.translateBy(x: piece.point.x, y: piece.point.y)
                ctx.rotate(by: -.pi / 2)
                ctx.textPosition = .zero
                CTLineDraw(piece.line, ctx)
            }
            ctx.restoreGState()
        }
        ctx.textMatrix = oldMatrix
    }

    func drawVertical(in ctx: CGContext, rect: CGRect) {
        let layout = verticalLayout()
        let natural = layout.size
        let scale = min(rect.width / natural.width, rect.height / natural.height)
        guard scale > 0 else { return }
        ctx.saveGState()
        ctx.translateBy(x: rect.midX - natural.width * scale / 2, y: rect.midY - natural.height * scale / 2)
        ctx.scaleBy(x: scale, y: scale)
        drawVerticalContent(in: ctx)
        ctx.restoreGState()
    }

    // MARK: 弧形

    struct ArcGlyph {
        var font: CTFont
        var glyph: CGGlyph
        var color: CGColor
        /// 字形原点（基线起点）到框内坐标的变换，已含居中与旋转。
        var transform: CGAffineTransform
        /// 字形中心在框内的位置（自测用）。
        var center: CGPoint
        var angle: CGFloat
    }

    /// 弧形排版：每个字形的变换 + 整体包围盒大小（框内坐标，Y 向上，原点在左下）。
    func arcLayout() -> (glyphs: [ArcGlyph], size: CGSize) {
        let attributed = attributedString(alignmentOverride: 0)
        let whole = attributed.string as NSString
        let top = maxFontSize
        let curve = max(-Self.arcLimit, min(Self.arcLimit, arc))
        let sigma: CGFloat = curve >= 0 ? 1 : -1
        let sweep = max(0.0001, abs(curve) / 100 * 2 * .pi)

        // 按段落拆成行
        var ranges: [NSRange] = []
        var start = 0
        for i in 0..<whole.length where whole.character(at: i) == 10 {
            ranges.append(NSRange(location: start, length: i - start)); start = i + 1
        }
        ranges.append(NSRange(location: start, length: whole.length - start))
        let baseFont = CTFontCreateWithName((NSFont(name: fontName, size: fontSize)?.fontName ?? fontName) as CFString, fontSize, nil)

        struct Line { var ct: CTLine?; var range: NSRange; var width: CGFloat; var ascent: CGFloat; var descent: CGFloat; var leading: CGFloat }
        var lines: [Line] = []
        for r in ranges {
            if r.length == 0 {
                lines.append(Line(ct: nil, range: r, width: 0, ascent: CTFontGetAscent(baseFont),
                                  descent: CTFontGetDescent(baseFont), leading: CTFontGetLeading(baseFont)))
                continue
            }
            let ct = CTLineCreateWithAttributedString(attributed.attributedSubstring(from: r))
            var a: CGFloat = 0, d: CGFloat = 0, l: CGFloat = 0
            let w = CTLineGetTypographicBounds(ct, &a, &d, &l) - CTLineGetTrailingWhitespaceWidth(ct)
            lines.append(Line(ct: ct, range: r, width: max(0, CGFloat(w)), ascent: a, descent: d, leading: l))
        }
        let widest = max(1, lines.map(\.width).max() ?? 1)
        let r0 = widest / sweep
        let minRadius = max(1, top * 0.15)

        var glyphs: [ArcGlyph] = []
        var minX = CGFloat.greatestFiniteMagnitude, minY = CGFloat.greatestFiniteMagnitude
        var maxX = -CGFloat.greatestFiniteMagnitude, maxY = -CGFloat.greatestFiniteMagnitude
        var drop: CGFloat = 0   // 本行基线比第一行基线低多少
        for (index, line) in lines.enumerated() {
            if index > 0 {
                let prev = lines[index - 1]
                drop += prev.descent + prev.leading + line.ascent + paragraphSpacing
            }
            guard let ct = line.ct else { continue }
            let radius = sigma > 0 ? max(minRadius, r0 - drop) : r0 + drop
            let shift: CGFloat
            switch alignment {
            case 0: shift = (line.width - widest) / (2 * r0)
            case 2: shift = (widest - line.width) / (2 * r0)
            default: shift = 0
            }
            for run in CTLineGetGlyphRuns(ct) as! [CTRun] {
                let count = CTRunGetGlyphCount(run)
                guard count > 0 else { continue }
                let runAttrs = CTRunGetAttributes(run) as NSDictionary
                let font = (runAttrs[kCTFontAttributeName as String] as! CTFont?) ?? baseFont
                var gs = [CGGlyph](repeating: 0, count: count)
                var ps = [CGPoint](repeating: .zero, count: count)
                var ad = [CGSize](repeating: .zero, count: count)
                var si = [CFIndex](repeating: 0, count: count)
                CTRunGetGlyphs(run, CFRange(), &gs)
                CTRunGetPositions(run, CFRange(), &ps)
                CTRunGetAdvances(run, CFRange(), &ad)
                CTRunGetStringIndices(run, CFRange(), &si)
                for i in 0..<count {
                    let adv = ad[i].width
                    let s = ps[i].x + adv / 2 - line.width / 2
                    let alpha = s / radius + shift
                    let center = CGPoint(x: radius * sin(alpha), y: -sigma * r0 + sigma * radius * cos(alpha))
                    let rotation = -sigma * alpha
                    var t = CGAffineTransform(translationX: center.x, y: center.y).rotated(by: rotation)
                    t = t.translatedBy(x: -adv / 2, y: ps[i].y)
                    let index16 = line.range.location + si[i]
                    let color = (index16 < attributed.length
                                 ? attributed.attribute(.foregroundColor, at: index16, effectiveRange: nil) as? NSColor : nil)
                    glyphs.append(ArcGlyph(font: font, glyph: gs[i],
                                           color: (color ?? .black).cgColor, transform: t, center: center, angle: rotation))
                    // 字形盒四角
                    let box = CGRect(x: 0, y: -line.descent, width: adv, height: line.ascent + line.descent)
                    for corner in [CGPoint(x: box.minX, y: box.minY), CGPoint(x: box.maxX, y: box.minY),
                                   CGPoint(x: box.minX, y: box.maxY), CGPoint(x: box.maxX, y: box.maxY)] {
                        let p = corner.applying(t)
                        minX = min(minX, p.x); maxX = max(maxX, p.x); minY = min(minY, p.y); maxY = max(maxY, p.y)
                    }
                }
            }
        }
        guard !glyphs.isEmpty else { return ([], CGSize(width: ceil(top * 1.45), height: ceil(top * 1.45))) }
        let margin = ceil(top * 0.05) + 1
        let dx = margin - minX, dy = margin - minY
        for i in glyphs.indices {
            glyphs[i].transform = glyphs[i].transform.concatenating(CGAffineTransform(translationX: dx, y: dy))
            glyphs[i].center = CGPoint(x: glyphs[i].center.x + dx, y: glyphs[i].center.y + dy)
        }
        return (glyphs, CGSize(width: ceil(maxX - minX + 2 * margin), height: ceil(maxY - minY + 2 * margin)))
    }

    func drawArcContent(in ctx: CGContext) {
        let layout = arcLayout()
        let oldMatrix = ctx.textMatrix
        ctx.textMatrix = .identity
        for g in layout.glyphs {
            ctx.saveGState()
            ctx.concatenate(g.transform)
            ctx.setFillColor(g.color)
            var glyph = g.glyph
            var origin = CGPoint.zero
            CTFontDrawGlyphs(g.font, &glyph, &origin, 1, ctx)
            ctx.restoreGState()
        }
        ctx.textMatrix = oldMatrix
    }

    func drawArc(in ctx: CGContext, rect: CGRect) {
        let layout = arcLayout()
        let natural = layout.size
        let scale = min(rect.width / natural.width, rect.height / natural.height)
        guard scale > 0 else { return }
        ctx.saveGState()
        ctx.translateBy(x: rect.midX - natural.width * scale / 2, y: rect.midY - natural.height * scale / 2)
        ctx.scaleBy(x: scale, y: scale)
        drawArcContent(in: ctx)
        ctx.restoreGState()
    }
}

extension CollageTextReflow {
    /// 竖排：拖文字框上下边柄变成固定列高并重新分列，文字大小不变。列向左增减，右边缘不动。
    /// - Parameters:
    ///   - fromTop: 拖的是上边柄
    ///   - dy: 归一化纵向位移（向下为正）
    static func heightDrag(layer: CollageTextLayer, startFrame: CGRect, fromTop: Bool, dy: CGFloat,
                           canvasPx: CGSize) -> (layer: CollageTextLayer, frame: CGRect, aspect: CGFloat)? {
        let natural = layer.naturalSize
        guard natural.width > 0, natural.height > 0, startFrame.height > 0 else { return nil }
        let scale = startFrame.height * canvasPx.height / natural.height
        let minHeight = max(0.03, layer.maxFontSize * scale * 0.8 / canvasPx.height)
        let height = max(minHeight, fromTop ? startFrame.height - dy : startFrame.height + dy)
        var next = layer
        next.autoWidth = false
        next.columnHeight = max(layer.maxFontSize * 0.8, height * canvasPx.height / scale - layer.effectiveBackdropPadY * 2)
        let nat = next.naturalSize
        let width = scale * nat.width / canvasPx.width
        let y = fromTop ? startFrame.maxY - height : startFrame.minY
        return (next, CGRect(x: startFrame.maxX - width, y: y, width: width, height: height), nat.width / nat.height)
    }
}
