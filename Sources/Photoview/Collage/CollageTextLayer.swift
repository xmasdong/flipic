import AppKit
import CoreText

/// 以输出像素排字，保留原始文字和段落属性。画面缩放与成品盒复用不栅格化文字。
///
/// 一个文本框 = 一份原始文字 + 一套基础样式 + 可选的分段样式（runs）。
/// 段落级设置（对齐、段间距、首行缩进）属于整个文本框。
/// 画布、导出、复制、透明 PNG 都走同一个 `attributedString()`，所以画面逐像素一致。
struct CollageTextLayer: Equatable, Codable {
    var text: String
    var fontName: String = NSFont.systemFont(ofSize: 72, weight: .semibold).fontName
    var fontSize: CGFloat = 72
    var colorHex: String = "#222222"
    var paragraphSpacing: CGFloat = 16
    var firstLineIndent: CGFloat = 0
    var alignment: Int = 1
    var lineWidth: CGFloat = 1600
    /// 字间距（输出像素）。负值收紧。
    var tracking: CGFloat = 0
    /// true：不换行，框随文字变宽；false：按 lineWidth 换行。旧草稿缺省为 false。
    var autoWidth: Bool = false
    /// 分段样式。nil 表示整段文字都是基础样式。所有 length 之和等于 text 的 UTF-16 长度，否则忽略。
    var runs: [Run]? = nil
    /// 竖排：从上到下排列，列从右到左。竖排时 autoWidth 表示列高自动，columnHeight 是固定列高。
    var vertical: Bool = false
    /// 竖排固定列高（输出像素）。
    var columnHeight: CGFloat = 1600
    /// 弧形弯曲度 -100...100（百分比）。0 = 直排；正值向上拱，负值向下弯；100 = 绕满一圈。竖排时无效。
    var arc: CGFloat = 0
    /// 行距倍率（0 表示默认 1.0×；设置后范围 0.8...2.5）。
    var lineHeightMultiple: CGFloat = 0
    /// 全部大写显示（不改动原始文字，关闭可还原大小写）。
    var uppercase: Bool = false
    /// 下划线。
    var underline: Bool = false
    /// 字形柔光投影（让浅色文字在亮部照片上依然清晰）。
    var textShadow: Bool = false
    /// 字形描边粗细（0 = 无描边，范围 0...12）。
    var textStrokeWidth: CGFloat = 0
    /// 字形描边颜色（#RRGGBB）。
    var textStrokeHex: String = "#000000"
    /// 文字底框 / 色块背景颜色（nil 表示无底框）。
    var backdropHex: String? = nil
    /// 文字底框不透明度（0.05...1.0）。
    var backdropOpacity: CGFloat = 0.72
    /// 文字底框内边距（输出像素）。
    var backdropPadding: CGFloat = 28
    /// 文字底框圆角（输出像素）。
    var backdropCornerRadius: CGFloat = 16

    /// 相对基础样式的覆盖。nil = 沿用基础样式。
    struct Run: Equatable, Codable {
        var length: Int
        var fontName: String?
        var fontSize: CGFloat?
        var colorHex: String?
        var tracking: CGFloat?
        var isPlain: Bool { fontName == nil && fontSize == nil && colorHex == nil && tracking == nil }
        func sameStyle(_ o: Run) -> Bool {
            fontName == o.fontName && fontSize == o.fontSize && colorHex == o.colorHex && tracking == o.tracking
        }
    }

    /// 一段字符最终生效的样式。
    struct Style: Equatable {
        var fontName: String
        var fontSize: CGFloat
        var colorHex: String
        var tracking: CGFloat
    }

    enum Attr {
        case fontName(String), fontSize(CGFloat), colorHex(String), tracking(CGFloat)
    }

    enum CodingKeys: String, CodingKey {
        case text, fontName, fontSize, colorHex, paragraphSpacing, firstLineIndent, alignment, lineWidth
        case tracking, autoWidth, runs, vertical, columnHeight, arc
        case lineHeightMultiple, uppercase, underline, textShadow, textStrokeWidth, textStrokeHex
        case backdropHex, backdropOpacity, backdropPadding, backdropCornerRadius
    }

    // MARK: 样式查询与修改

    var utf16Count: Int { text.utf16.count }

    var baseStyle: Style { Style(fontName: fontName, fontSize: fontSize, colorHex: colorHex, tracking: tracking) }

    /// 与文字等长的样式分段。runs 不合法时退回单段基础样式。
    var resolvedRuns: [(length: Int, style: Style)] {
        let n = utf16Count
        guard let runs, !runs.isEmpty, runs.reduce(0, { $0 + $1.length }) == n else {
            return n == 0 ? [] : [(n, baseStyle)]
        }
        return runs.map { run in
            (run.length, Style(fontName: run.fontName ?? fontName, fontSize: run.fontSize ?? fontSize,
                               colorHex: run.colorHex ?? colorHex, tracking: run.tracking ?? tracking))
        }
    }

    var hasRichRuns: Bool {
        guard let runs else { return false }
        return runs.contains { !$0.isPlain } && runs.reduce(0, { $0 + $1.length }) == utf16Count
    }

    func style(at index: Int) -> Style {
        var cursor = 0
        for (length, style) in resolvedRuns {
            if index < cursor + length { return style }
            cursor += length
        }
        return baseStyle
    }

    var maxFontSize: CGFloat { resolvedRuns.map(\.style.fontSize).max() ?? fontSize }

    /// 样式作用到一段范围；range 为 nil 或覆盖全文时改基础样式并清掉分段里同一属性的覆盖。
    mutating func apply(_ attr: Attr, to range: NSRange?) {
        let n = utf16Count
        func set(_ run: inout Run, _ attr: Attr, base: Style) {
            switch attr {
            case .fontName(let v): run.fontName = v == base.fontName ? nil : v
            case .fontSize(let v): run.fontSize = v == base.fontSize ? nil : v
            case .colorHex(let v): run.colorHex = v.uppercased() == base.colorHex.uppercased() ? nil : v.uppercased()
            case .tracking(let v): run.tracking = v == base.tracking ? nil : v
            }
        }
        if let range, range.length > 0, !(range.location <= 0 && range.length >= n), n > 0 {
            let lo = max(0, min(n, range.location)), hi = max(lo, min(n, range.location + range.length))
            guard hi > lo else { return }
            var list = runs.flatMap { r in r.reduce(0, { $0 + $1.length }) == n ? r : nil } ?? [Run(length: n)]
            // 在 lo、hi 处切开
            func split(at offset: Int) {
                var cursor = 0
                for i in list.indices {
                    if offset > cursor && offset < cursor + list[i].length {
                        var tail = list[i]
                        tail.length = cursor + list[i].length - offset
                        list[i].length = offset - cursor
                        list.insert(tail, at: i + 1)
                        return
                    }
                    cursor += list[i].length
                }
            }
            split(at: lo); split(at: hi)
            var cursor = 0
            for i in list.indices {
                if cursor >= lo && cursor + list[i].length <= hi { set(&list[i], attr, base: baseStyle) }
                cursor += list[i].length
            }
            runs = Self.merged(list)
            return
        }
        switch attr {
        case .fontName(let v): fontName = v
        case .fontSize(let v): fontSize = v
        case .colorHex(let v): colorHex = v.uppercased()
        case .tracking(let v): tracking = v
        }
        // 覆盖全文：清掉分段里同一属性的覆盖
        if var list = runs {
            for i in list.indices {
                switch attr {
                case .fontName: list[i].fontName = nil
                case .fontSize: list[i].fontSize = nil
                case .colorHex: list[i].colorHex = nil
                case .tracking: list[i].tracking = nil
                }
            }
            runs = Self.merged(list)
        }
    }

    /// 合并相邻同样式分段。全部是基础样式时回到 nil，保持旧格式。
    static func merged(_ list: [Run]) -> [Run]? {
        var out: [Run] = []
        for run in list where run.length > 0 {
            if var last = out.last, last.sameStyle(run) {
                last.length += run.length
                out[out.count - 1] = last
            } else { out.append(run) }
        }
        return out.allSatisfy(\.isPlain) ? nil : out
    }

    /// 文字改了之后，把旧分段按新字符串长度尽量保留。仅用于程序化改 text（编辑器内改字走 NSTextView 的属性）。
    mutating func setText(_ new: String) {
        let old = utf16Count
        text = new
        let n = utf16Count
        guard var list = runs, old != n else { return }
        if n > old, var last = list.popLast() { last.length += n - old; list.append(last) }
        else {
            var drop = old - n
            while drop > 0, var last = list.popLast() {
                if last.length > drop { last.length -= drop; drop = 0; list.append(last) } else { drop -= last.length }
            }
        }
        runs = Self.merged(list)
    }

    // MARK: 排字

    /// 唯一的富文本入口：画布、导出、复制、PNG 都从这里取字。
    func attributedString(alignmentOverride: Int? = nil) -> NSAttributedString {
        let paragraph = NSMutableParagraphStyle()
        let align = alignmentOverride ?? alignment
        paragraph.alignment = align == 1 ? .center : (align == 2 ? .right : .left)
        paragraph.paragraphSpacing = paragraphSpacing
        paragraph.firstLineHeadIndent = firstLineIndent
        if lineHeightMultiple > 0.01 {
            paragraph.lineHeightMultiple = lineHeightMultiple
        }
        let whole = text as NSString
        let result = NSMutableAttributedString()
        var cursor = 0
        func append(_ length: Int, _ style: Style) {
            guard length > 0, cursor + length <= whole.length else { return }
            let font = NSFont(name: style.fontName, size: style.fontSize)
                ?? NSFont.systemFont(ofSize: style.fontSize, weight: .semibold)
            var attrs: [NSAttributedString.Key: Any] = [
                .font: font, .foregroundColor: CollageColorHex.color(style.colorHex), .paragraphStyle: paragraph
            ]
            if style.tracking != 0 { attrs[.kern] = style.tracking }
            if underline { attrs[.underlineStyle] = NSUnderlineStyle.single.rawValue }
            if textStrokeWidth > 0.05 {
                attrs[.strokeWidth] = -textStrokeWidth
                attrs[.strokeColor] = CollageColorHex.color(textStrokeHex)
            }
            let raw = whole.substring(with: NSRange(location: cursor, length: length))
            let rendered = uppercase ? raw.uppercased() : raw
            result.append(NSAttributedString(string: rendered, attributes: attrs))
            cursor += length
        }
        for (length, style) in resolvedRuns { append(length, style) }
        if cursor < whole.length { append(whole.length - cursor, baseStyle) }
        return result
    }

    var effectiveBackdropPadX: CGFloat { backdropHex != nil ? max(0, backdropPadding) : 0 }
    var effectiveBackdropPadY: CGFloat { backdropHex != nil ? max(0, backdropPadding * 0.62) : 0 }

    private func typesetter(alignmentOverride: Int? = nil) -> CTFramesetter {
        CTFramesetterCreateWithAttributedString(attributedString(alignmentOverride: alignmentOverride))
    }

    private func size(_ setter: CTFramesetter) -> CGSize {
        let top = maxFontSize
        if autoWidth {
            // 不换行：先按左对齐量出最长一行，再给一点余量防止四舍五入把末字挤到下一行。
            let probe = typesetter(alignmentOverride: 0)
            let fit = CTFramesetterSuggestFrameSizeWithConstraints(probe, CFRange(), nil,
                CGSize(width: 100_000, height: CGFloat.greatestFiniteMagnitude), nil)
            let width = max(ceil(fit.width) + ceil(top * 0.08) + 2, ceil(top * 0.5))
            let height = CTFramesetterSuggestFrameSizeWithConstraints(setter, CFRange(), nil,
                CGSize(width: width, height: CGFloat.greatestFiniteMagnitude), nil).height
            return CGSize(width: width, height: max(ceil(height + top * 0.25), ceil(top * 1.45)))
        }
        let fit = CTFramesetterSuggestFrameSizeWithConstraints(setter, CFRange(), nil,
            CGSize(width: lineWidth, height: CGFloat.greatestFiniteMagnitude), nil)
        return CGSize(width: lineWidth, height: max(ceil(fit.height + top * 0.25), ceil(top * 1.45)))
    }

    var naturalSize: CGSize {
        let core: CGSize
        if isArc { core = arcLayout().size }
        else if vertical { core = verticalLayout().size }
        else { core = size(typesetter()) }
        return CGSize(width: core.width + effectiveBackdropPadX * 2,
                      height: core.height + effectiveBackdropPadY * 2)
    }

    func draw(in ctx: CGContext, rect: CGRect) {
        let padX = effectiveBackdropPadX
        let padY = effectiveBackdropPadY
        let setter: CTFramesetter? = (!isArc && !vertical) ? typesetter() : nil
        let coreSize: CGSize = {
            if isArc { return arcLayout().size }
            if vertical { return verticalLayout().size }
            return size(setter!)
        }()
        let natural = CGSize(width: coreSize.width + padX * 2, height: coreSize.height + padY * 2)
        let scale = min(rect.width / max(1, natural.width), rect.height / max(1, natural.height))
        guard scale > 0 else { return }

        ctx.saveGState()
        ctx.translateBy(x: rect.midX - natural.width * scale / 2, y: rect.midY - natural.height * scale / 2)
        ctx.scaleBy(x: scale, y: scale)

        if let bgHex = backdropHex {
            let bgRect = CGRect(origin: .zero, size: natural)
            let cr = max(0, min(min(natural.width, natural.height) * 0.5, backdropCornerRadius))
            let bgPath = CGPath(roundedRect: bgRect, cornerWidth: cr, cornerHeight: cr, transform: nil)
            let bgColor = CollageColorHex.color(bgHex).withAlphaComponent(max(0.05, min(1, backdropOpacity)))
            ctx.saveGState()
            ctx.addPath(bgPath)
            ctx.setFillColor(bgColor.cgColor)
            ctx.fillPath()
            ctx.restoreGState()
        }

        ctx.saveGState()
        ctx.translateBy(x: padX, y: padY)
        if textShadow {
            let cs = CGColorSpace(name: CGColorSpace.sRGB)!
            let blur = max(4, maxFontSize * 0.16)
            let offsetY = -max(2, maxFontSize * 0.06)
            ctx.setShadow(offset: CGSize(width: 0, height: offsetY),
                          blur: blur,
                          color: CGColor(colorSpace: cs, components: [0, 0, 0, 0.45])!)
        }
        if isArc {
            drawArcContent(in: ctx)
        } else if vertical {
            drawVerticalContent(in: ctx)
        } else if let setter {
            let oldMatrix = ctx.textMatrix
            ctx.textMatrix = .identity
            let path = CGPath(rect: CGRect(origin: .zero, size: coreSize), transform: nil)
            CTFrameDraw(CTFramesetterCreateFrame(setter, CFRange(), path, nil), ctx)
            ctx.textMatrix = oldMatrix
        }
        ctx.restoreGState()
        ctx.restoreGState()
    }

    /// 每个字符串里用到的颜色（基础色 + 分段色），用于记入最近用色。
    var usedColorHexes: [String] {
        var seen: [String] = []
        for (_, s) in resolvedRuns where !seen.contains(s.colorHex.uppercased()) { seen.append(s.colorHex.uppercased()) }
        return seen
    }
}

// 旧草稿没有 tracking / autoWidth / runs：缺省值保持原来的换行排版。
extension CollageTextLayer {
    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: CodingKeys.self)
        let defaults = CollageTextLayer(text: "")
        text = try c.decode(String.self, forKey: .text)
        fontName = try c.decodeIfPresent(String.self, forKey: .fontName) ?? defaults.fontName
        fontSize = try c.decodeIfPresent(CGFloat.self, forKey: .fontSize) ?? defaults.fontSize
        colorHex = try c.decodeIfPresent(String.self, forKey: .colorHex) ?? defaults.colorHex
        paragraphSpacing = try c.decodeIfPresent(CGFloat.self, forKey: .paragraphSpacing) ?? defaults.paragraphSpacing
        firstLineIndent = try c.decodeIfPresent(CGFloat.self, forKey: .firstLineIndent) ?? defaults.firstLineIndent
        alignment = try c.decodeIfPresent(Int.self, forKey: .alignment) ?? defaults.alignment
        lineWidth = try c.decodeIfPresent(CGFloat.self, forKey: .lineWidth) ?? defaults.lineWidth
        tracking = try c.decodeIfPresent(CGFloat.self, forKey: .tracking) ?? 0
        autoWidth = try c.decodeIfPresent(Bool.self, forKey: .autoWidth) ?? false
        runs = try c.decodeIfPresent([Run].self, forKey: .runs)
        vertical = try c.decodeIfPresent(Bool.self, forKey: .vertical) ?? false
        columnHeight = try c.decodeIfPresent(CGFloat.self, forKey: .columnHeight) ?? defaults.columnHeight
        arc = try c.decodeIfPresent(CGFloat.self, forKey: .arc) ?? 0
        lineHeightMultiple = try c.decodeIfPresent(CGFloat.self, forKey: .lineHeightMultiple) ?? 0
        uppercase = try c.decodeIfPresent(Bool.self, forKey: .uppercase) ?? false
        underline = try c.decodeIfPresent(Bool.self, forKey: .underline) ?? false
        textShadow = try c.decodeIfPresent(Bool.self, forKey: .textShadow) ?? false
        textStrokeWidth = try c.decodeIfPresent(CGFloat.self, forKey: .textStrokeWidth) ?? 0
        textStrokeHex = try c.decodeIfPresent(String.self, forKey: .textStrokeHex) ?? defaults.textStrokeHex
        backdropHex = try c.decodeIfPresent(String.self, forKey: .backdropHex)
        backdropOpacity = try c.decodeIfPresent(CGFloat.self, forKey: .backdropOpacity) ?? defaults.backdropOpacity
        backdropPadding = try c.decodeIfPresent(CGFloat.self, forKey: .backdropPadding) ?? defaults.backdropPadding
        backdropCornerRadius = try c.decodeIfPresent(CGFloat.self, forKey: .backdropCornerRadius) ?? defaults.backdropCornerRadius
    }

    func encode(to encoder: Encoder) throws {
        var c = encoder.container(keyedBy: CodingKeys.self)
        try c.encode(text, forKey: .text)
        try c.encode(fontName, forKey: .fontName)
        try c.encode(fontSize, forKey: .fontSize)
        try c.encode(colorHex, forKey: .colorHex)
        try c.encode(paragraphSpacing, forKey: .paragraphSpacing)
        try c.encode(firstLineIndent, forKey: .firstLineIndent)
        try c.encode(alignment, forKey: .alignment)
        try c.encode(lineWidth, forKey: .lineWidth)
        if tracking != 0 { try c.encode(tracking, forKey: .tracking) }
        if autoWidth { try c.encode(autoWidth, forKey: .autoWidth) }
        try c.encodeIfPresent(runs, forKey: .runs)
        if vertical { try c.encode(vertical, forKey: .vertical); try c.encode(columnHeight, forKey: .columnHeight) }
        if arc != 0 { try c.encode(arc, forKey: .arc) }
        if lineHeightMultiple > 0.01 { try c.encode(lineHeightMultiple, forKey: .lineHeightMultiple) }
        if uppercase { try c.encode(uppercase, forKey: .uppercase) }
        if underline { try c.encode(underline, forKey: .underline) }
        if textShadow { try c.encode(textShadow, forKey: .textShadow) }
        if textStrokeWidth > 0.05 {
            try c.encode(textStrokeWidth, forKey: .textStrokeWidth)
            try c.encode(textStrokeHex, forKey: .textStrokeHex)
        }
        if let backdropHex {
            try c.encode(backdropHex, forKey: .backdropHex)
            try c.encode(backdropOpacity, forKey: .backdropOpacity)
            try c.encode(backdropPadding, forKey: .backdropPadding)
            try c.encode(backdropCornerRadius, forKey: .backdropCornerRadius)
        }
    }
}

/// 拖文字框左右边柄：变成固定宽度并重新换行，文字大小不变。
enum CollageTextReflow {
    /// - Parameters:
    ///   - fromLeft: 拖的是左边柄
    ///   - dx: 归一化横向位移
    static func widthDrag(layer: CollageTextLayer, startFrame: CGRect, fromLeft: Bool, dx: CGFloat,
                          canvasPx: CGSize) -> (layer: CollageTextLayer, frame: CGRect, aspect: CGFloat)? {
        let natural = layer.naturalSize
        guard natural.width > 0, natural.height > 0, startFrame.width > 0 else { return nil }
        let scale = startFrame.width * canvasPx.width / natural.width       // 画布像素 / 排字单位
        let minWidth = max(0.03, layer.maxFontSize * scale * 0.8 / canvasPx.width)
        let width = max(minWidth, fromLeft ? startFrame.width - dx : startFrame.width + dx)
        var next = layer
        next.autoWidth = false
        next.lineWidth = max(layer.maxFontSize * 0.8, width * canvasPx.width / scale - layer.effectiveBackdropPadX * 2)
        let nat = next.naturalSize
        let height = scale * nat.height / canvasPx.height
        let x = fromLeft ? startFrame.maxX - width : startFrame.minX
        return (next, CGRect(x: x, y: startFrame.minY, width: width, height: height), nat.width / nat.height)
    }
}
