import AppKit

/// 文本视图（右栏输入框、画布原位编辑）和文字模型之间的互转。
/// 视图里每个字符都带着真实的字体名、字号、颜色、字间距（自定义属性），
/// 显示用的字号可以按画布缩放或右栏小字号另算，来回不丢信息。
enum CollageRichText {
    static let fontKey = NSAttributedString.Key("flipic.text.font")
    static let sizeKey = NSAttributedString.Key("flipic.text.size")
    static let colorKey = NSAttributedString.Key("flipic.text.color")
    static let trackingKey = NSAttributedString.Key("flipic.text.tracking")

    /// - Parameters:
    ///   - scale: 排字单位到视图点数的比例
    ///   - sizeRange: 显示字号的上下限（右栏用，真实字号仍写在自定义属性里）
    ///   - clipLines: 自动宽度时不换行
    static func display(_ layer: CollageTextLayer, scale: CGFloat, sizeRange: ClosedRange<CGFloat>? = nil,
                        clipLines: Bool = false, vertical: Bool = false) -> NSAttributedString {
        let paragraph = NSMutableParagraphStyle()
        paragraph.alignment = layer.alignment == 1 ? .center : (layer.alignment == 2 ? .right : .left)
        paragraph.paragraphSpacing = layer.paragraphSpacing * scale
        paragraph.firstLineHeadIndent = layer.firstLineIndent * scale
        if layer.lineHeightMultiple > 0.01 { paragraph.lineHeightMultiple = layer.lineHeightMultiple }
        if clipLines { paragraph.lineBreakMode = .byClipping }
        let whole = layer.text as NSString
        let result = NSMutableAttributedString()
        var cursor = 0
        for (length, style) in layer.resolvedRuns where length > 0 && cursor + length <= whole.length {
            var shown = style.fontSize * scale
            if let sizeRange { shown = min(sizeRange.upperBound, max(sizeRange.lowerBound, shown)) }
            let font = NSFont(name: style.fontName, size: shown) ?? NSFont.systemFont(ofSize: shown, weight: .semibold)
            var attrs: [NSAttributedString.Key: Any] = [
                .font: font, .foregroundColor: CollageColorHex.color(style.colorHex), .paragraphStyle: paragraph,
                .kern: style.tracking * (sizeRange == nil ? scale : shown / max(1, style.fontSize)),
                fontKey: style.fontName, sizeKey: NSNumber(value: Double(style.fontSize)),
                colorKey: style.colorHex.uppercased(), trackingKey: NSNumber(value: Double(style.tracking))
            ]
            if layer.underline { attrs[.underlineStyle] = NSUnderlineStyle.single.rawValue }
            if vertical { attrs[.verticalGlyphForm] = 1 }
            result.append(NSAttributedString(string: whole.substring(with: NSRange(location: cursor, length: length)),
                                             attributes: attrs))
            cursor += length
        }
        return result
    }

    /// 从视图的 storage 还原模型：文字 + 分段。基础样式、段落设置沿用 base。
    static func layer(from storage: NSAttributedString, base: CollageTextLayer) -> CollageTextLayer {
        var out = base
        out.text = storage.string
        var list: [CollageTextLayer.Run] = []
        storage.enumerateAttributes(in: NSRange(location: 0, length: storage.length), options: []) { attrs, range, _ in
            var run = CollageTextLayer.Run(length: range.length)
            if let name = attrs[fontKey] as? String, name != base.fontName { run.fontName = name }
            if let size = (attrs[sizeKey] as? NSNumber).map({ CGFloat($0.doubleValue) }), size != base.fontSize { run.fontSize = size }
            if let hex = attrs[colorKey] as? String, hex.uppercased() != base.colorHex.uppercased() { run.colorHex = hex.uppercased() }
            if let tr = (attrs[trackingKey] as? NSNumber).map({ CGFloat($0.doubleValue) }), tr != base.tracking { run.tracking = tr }
            list.append(run)
        }
        out.runs = CollageTextLayer.merged(list)
        return out
    }

    /// 右栏输入框的底色：文字偏深配浅底，偏浅配深底，保证任何颜色都看得清。
    static func panelBackground(for layer: CollageTextLayer) -> NSColor {
        let weights = layer.resolvedRuns
        guard !weights.isEmpty else { return NSColor(white: 0.16, alpha: 1) }
        var total = 0.0, light = 0.0
        for (length, style) in weights {
            let c = CollageColorHex.color(style.colorHex).usingColorSpace(.sRGB) ?? NSColor.black
            let y = 0.3 * c.redComponent + 0.59 * c.greenComponent + 0.11 * c.blueComponent
            total += Double(length); light += Double(length) * Double(y)
        }
        return light / max(1, total) < 0.5 ? NSColor(white: 0.93, alpha: 1) : NSColor(white: 0.16, alpha: 1)
    }
}

/// 右栏文本框和画布原位编辑共用的文本视图：只收纯文字，撤销交给拼图文档。
final class CollageRichTextView: NSTextView {
    var onCommit: (() -> Void)?
    var onCancel: (() -> Void)?
    var onUndo: (() -> Void)?
    var onRedo: (() -> Void)?

    override init(frame: NSRect, textContainer: NSTextContainer?) {
        super.init(frame: frame, textContainer: textContainer)
        configure()
    }

    convenience init() {
        let container = NSTextContainer(size: NSSize(width: 100, height: 1_000_000))
        let layout = NSLayoutManager()
        layout.addTextContainer(container)
        let storage = NSTextStorage()
        storage.addLayoutManager(layout)
        self.init(frame: NSRect(x: 0, y: 0, width: 100, height: 100), textContainer: container)
        retainedStorage = storage   // 排版管理器只弱引用文字存储
    }

    private var retainedStorage: NSTextStorage?

    required init?(coder: NSCoder) { fatalError() }

    private func configure() {
        isRichText = true
        importsGraphics = false
        usesFontPanel = false
        allowsUndo = false
        isAutomaticQuoteSubstitutionEnabled = false
        isAutomaticDashSubstitutionEnabled = false
        isAutomaticTextReplacementEnabled = false
        isAutomaticSpellingCorrectionEnabled = false
        isContinuousSpellCheckingEnabled = false
    }

    override func paste(_ sender: Any?) { pasteAsPlainText(sender) }
    override func pasteAsRichText(_ sender: Any?) { pasteAsPlainText(sender) }

    override func cancelOperation(_ sender: Any?) {
        if let onCancel { onCancel() } else { super.cancelOperation(sender) }
    }

    override func performKeyEquivalent(with event: NSEvent) -> Bool {
        guard window?.firstResponder === self, event.type == .keyDown else { return super.performKeyEquivalent(with: event) }
        let flags = event.modifierFlags.intersection(.deviceIndependentFlagsMask)
        if flags.contains(.command) && (event.keyCode == 36 || event.keyCode == 76), let onCommit {
            onCommit(); return true
        }
        if flags.contains(.command), event.charactersIgnoringModifiers?.lowercased() == "z" {
            if flags.contains(.shift) { if let onRedo { onRedo(); return true } }
            else if let onUndo { onUndo(); return true }
        }
        return super.performKeyEquivalent(with: event)
    }
}

/// 一次文字编辑会话在窗口里的状态：画布原位编辑框、取消基线、撤销合并。
final class CollageTextEditSession {
    var overlay: CollageRichTextView?
    var overlayItemID: UUID?
    var bound = false
    /// 开始编辑时的撤销栈高度。取消 = 回到这里。
    var baseline: (itemID: UUID?, undoCount: Int)?
    var lastKey: String?
    var lastTime = Date.distantPast
    var lastUndoCount = -1
    var lastScale: CGFloat = 0

    /// 连续的输入、拖拽数值合并成一步撤销，其余每次操作一步。
    func shouldCoalesce(key: String, undoCount: Int) -> Bool {
        key.hasPrefix("~") && key == lastKey && lastUndoCount == undoCount && Date().timeIntervalSince(lastTime) < 1.5
    }

    func note(key: String, undoCount: Int) {
        lastKey = key; lastTime = Date(); lastUndoCount = undoCount
    }
}

extension CollageWindowController {
    /// 画布里的文字框在视图中的位置。
    func textOverlayRect(for item: CollageItem) -> NSRect {
        let cr = canvasView.canvasRectInView
        return NSRect(x: cr.minX + item.frame.minX * cr.width, y: cr.maxY - item.frame.maxY * cr.height,
                      width: item.frame.width * cr.width, height: item.frame.height * cr.height)
    }

    /// 双击文字：在画布上原位编辑。
    func openCanvasTextEditor(_ itemID: UUID) {
        guard let editor = inlineText, editor.itemID == itemID,
              let item = state.freeformItems.first(where: { $0.id == itemID }), item.textLayer != nil else { return }
        let session = textSession
        let view: CollageRichTextView
        if let existing = session.overlay, session.overlayItemID == itemID {
            view = existing
        } else {
            closeCanvasTextEditor(refocusCanvas: false)
            view = CollageRichTextView()
            view.drawsBackground = false
            view.isVerticallyResizable = false
            view.isHorizontallyResizable = false
            view.textContainerInset = .zero
            view.textContainer?.lineFragmentPadding = 0
            view.textContainer?.widthTracksTextView = false
            view.textContainer?.heightTracksTextView = false
            view.textContainer?.containerSize = NSSize(width: 100, height: 1_000_000)
            view.insertionPointColor = .controlAccentColor
            view.wantsLayer = true
            view.layer?.borderWidth = 1
            view.layer?.borderColor = NSColor.controlAccentColor.withAlphaComponent(0.8).cgColor
            view.setAccessibilityLabel(L10n.t("collage.edit.textEdit", "编辑文字…"))
            view.onCommit = { [weak self] in self?.closeCanvasTextEditor() }
            view.onCancel = { [weak self] in self?.cancelTextEditing(deselect: false) }
            view.onUndo = { [weak self] in self?.performUndo() }
            view.onRedo = { [weak self] in self?.performRedo() }
            canvasView.addSubview(view)
            session.overlay = view
            session.baseline = (itemID, undoCount)   // 每次打开原位编辑都是一次新的取消基线
            session.overlayItemID = itemID
            canvasView.viewportObserver = { [weak self] in
                DispatchQueue.main.async { self?.layoutTextOverlay() }
            }
        }
        view.delegate = editor
        editor.overlayView = view
        session.bound = true
        session.lastScale = 0
        session.lastKey = nil
        canvasView.hiddenTextItemID = itemID
        canvasView.needsDisplay = true
        layoutTextOverlay()
        window?.makeFirstResponder(view)
        view.selectAll(nil)
    }

    /// 文字或缩放变了：重新摆放、重新按当前缩放排版。
    func layoutTextOverlay() {
        let session = textSession
        guard let view = session.overlay, let id = session.overlayItemID,
              let item = state.freeformItems.first(where: { $0.id == id }), let layer = item.textLayer,
              let editor = inlineText, editor.itemID == id else { return }
        var rect = textOverlayRect(for: item)
        let natural = layer.naturalSize
        let scale = rect.width / max(1, natural.width)
        if layer.isArc {
            // 弧形：编辑框按直排形态排版，以弧形框的中心为中心，缩放比例与画布一致。
            let straight = layer.straightForm.naturalSize
            let size = NSSize(width: straight.width * scale, height: straight.height * scale)
            rect = NSRect(x: rect.midX - size.width / 2, y: rect.midY - size.height / 2, width: size.width, height: size.height)
        }
        let wantVertical: NSLayoutManager.TextLayoutOrientation = layer.vertical ? .vertical : .horizontal
        if view.layoutOrientation != wantVertical { view.setLayoutOrientation(wantVertical) }
        view.minSize = rect.size
        view.maxSize = rect.size
        if view.frame != rect { view.frame = rect }
        view.textContainer?.containerSize = layer.vertical ? NSSize(width: 1_000_000, height: rect.height)
                                                           : NSSize(width: rect.width, height: 1_000_000)
        if abs(scale - session.lastScale) > 0.0005 {
            session.lastScale = scale
            editor.overlayScale = scale
            editor.refreshViews()
        } else if editor.overlayScale != scale {
            editor.overlayScale = scale
        }
    }

    func closeCanvasTextEditor(refocusCanvas: Bool = true) {
        let session = textSession
        guard let view = session.overlay else { return }
        inlineText?.overlayView = nil
        view.delegate = nil
        view.removeFromSuperview()
        session.overlay = nil
        session.overlayItemID = nil
        session.bound = false
        session.lastKey = nil
        canvasView.hiddenTextItemID = nil
        canvasView.viewportObserver = nil
        canvasView.needsDisplay = true
        if refocusCanvas { window?.makeFirstResponder(canvasView) }
    }

    /// 回到开始编辑时的状态。
    func cancelTextEditing(deselect: Bool) {
        closeCanvasTextEditor()
        if let base = textSession.baseline {
            var guardCount = 0
            while undoCount > base.undoCount, guardCount < 200 { performUndo(); guardCount += 1 }
        }
        textSession.baseline = nil
        if deselect { selectFreeformItems(ids: []) }
    }

    /// 右栏重建后把原位编辑框接到新的编辑器上；没有对应文字了就收起。
    func rebindTextOverlay(to editor: CollageTextEditor?, itemID: UUID?) {
        let session = textSession
        guard session.overlay != nil else { return }
        if let editor, let itemID, session.overlayItemID == itemID {
            session.overlay?.delegate = editor
            editor.overlayView = session.overlay
            session.bound = true
            session.lastScale = 0
            layoutTextOverlay()
        }
    }

    func unbindTextOverlayForRebuild() {
        guard textSession.overlay != nil else { return }
        textSession.bound = false
        DispatchQueue.main.async { [weak self] in
            guard let self, !self.textSession.bound else { return }
            self.closeCanvasTextEditor()
        }
    }
}
