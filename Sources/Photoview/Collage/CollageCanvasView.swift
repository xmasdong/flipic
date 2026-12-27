import AppKit
import CoreGraphics
import Foundation

/// 底部照片盒 / 成品盒拖放使用的自定义粘贴板类型
enum CollageDragType {
    static let trayURLs      = NSPasteboard.PasteboardType("com.flipic.collage.trayURLs")
    static let internalURL   = NSPasteboard.PasteboardType("app.flipic.collage.item-url")
    static let outputEntryID = NSPasteboard.PasteboardType("app.flipic.collage.output-id")
}

/// 间距辅助线描述（归一化画布坐标 + 真实导出像素值）
struct CollageSpacingGuide {
    let isHorizontal: Bool
    /// 水平线：x1..x2 在 fixedPos(y) 处；垂直线：y1..y2 在 fixedPos(x) 处（均为归一化画布坐标，左上原点）
    let start: CGFloat
    let end: CGFloat
    let cross: CGFloat
    let exportPixels: Int
    let isEqualMatch: Bool
    /// 非空时胶囊里显示这段文字（如「等宽」），否则显示像素数。
    var label: String? = nil
}

/// 拼图画布代理
protocol CollageCanvasViewDelegate: AnyObject {
    func canvasDidChangeSelection(selectedIDs: Set<UUID>, singleIndex: Int?, editingGroupID: UUID?)
    /// 修复 Bug 4：同时传递拖拽前的 before 与拖拽后的 after，确保每次独立操作精准记录 1 步撤销！
    func canvasDidCommitState(from before: CollageDocumentState, to after: CollageDocumentState, actionName: String)
    func canvasDidPreviewState(_ transientState: CollageDocumentState)
    func canvasDidDropFiles(_ urls: [URL], outputEntryID: UUID?, at targetIndex: Int?, insertIndex: Int?, canvasNormalizedPoint: CGPoint?)
    func canvasDidRequestReplacePhoto(at index: Int)
    func canvasEditText(_ itemID: UUID)
    func canvasDidRequestAddPhoto(forCell index: Int)
    func canvasDidToggleContentEditMode(_ editing: Bool)
    func canvasDidRequestGroup()
    func canvasDidRequestUngroup()
    func canvasDidRequestSaveSelectionToOutputBox()
    func canvasDidRequestCopySelection(asJPEG: Bool)
    func canvasDidRequestExportSelection()
    func canvasDidChangeZoom(_ zoom: CGFloat)
    func canvasDidRequestToast(_ message: String)
}

/// 原生 60fps 交互画布（Figma + InDesign 融合交互）：
/// - 空白处拖拽默认框选多张照片；⇧/⌘/⌃ 追加/取消多选；⌘A 全选；整体移动、等比缩放、批量删除
/// - ⌘G 组合 / ⇧⌘G 取消组合；单击选整组、双击进入组合内部编辑、Esc 逐层退出
/// - InDesign「框是框、图是图」：中心圆环/双击/⌥ 拖框内图 + 滚轮缩放 + 数学防脱框 + 贴合时提示先放大
/// - 磁吸参考线 + 实时像素间距标注 + 两边等距自动吸附
/// - 空格+拖动平移画布、触控板双指捏合缩放画布、⌘0 一键恢复适合窗口
final class CollageCanvasView: NSView {
    weak var delegate: CollageCanvasViewDelegate?

    var state: CollageDocumentState = CollageDocumentState() {
        didSet {
            CollageDiag.stateSet()
            if state.mode == .strip || oldValue.mode == .strip {
                stripExportSize = nil
                if state.mode != oldValue.mode || state.stripDirection != oldValue.stripDirection {
                    // 适合宽度时长图可能有极大的倍率，不能带入其他编辑模式。
                    canvasZoom = 1
                    canvasPan = .zero
                }
                needsLayout = true
            }
            needsDisplay = true
        }
    }

    /// 自由拼模式下的多选集合（以 UUID 为键，重排/组合/删除不漂移）
    var selectedIDs: Set<UUID> = [] {
        didSet {
            if selectedIDs != oldValue {
                if selectedIDs.count != 1 { isEditingContent = false }
                needsDisplay = true
            }
        }
    }

    /// 模板/长图模式下的单选索引（自由拼单选时同步映射）
    var selectedIndex: Int? = nil {
        didSet {
            if selectedIndex != oldValue {
                isEditingContent = false
                needsDisplay = true
            }
        }
    }

    /// 双击组合后进入的内部编辑组合 ID（nil 表示处于画布顶层）
    var editingGroupID: UUID? = nil {
        didSet {
            if editingGroupID != oldValue {
                needsDisplay = true
            }
        }
    }

    /// 双击照片进入的「框内构图态」
    var isEditingContent: Bool = false {
        didSet {
            if isEditingContent != oldValue {
                tightFitWarningUntil = .distantPast
                delegate?.canvasDidToggleContentEditMode(isEditingContent)
                needsDisplay = true
            }
        }
    }

    /// 1.0 = 适合窗口。长图另允许放大到短边适合视口。
    private(set) var canvasZoom: CGFloat = 1.0
    private(set) var canvasPan: CGPoint = .zero
    private var stripExportSize: CGSize?
    private let horizontalScroller = NSScroller(frame: NSRect(x: 0, y: 0, width: 100, height: 12))
    private let verticalScroller = NSScroller(frame: NSRect(x: 0, y: 0, width: 12, height: 100))

    /// 导出自测/截图时隐藏选中边框与控制柄
    var hideChromeForSnapshot: Bool = false {
        didSet { needsLayout = true; needsDisplay = true }
    }

    /// 预览成品：按导出的样子画，纸外裁掉，不画选中框、参考线、徽标、提示和空位占位。每次打开窗口都是关。
    var isPreviewingFinal: Bool = false {
        didSet {
            guard isPreviewingFinal != oldValue else { return }
            needsLayout = true; needsDisplay = true
            window?.invalidateCursorRects(for: self)
            previewChanged?(isPreviewingFinal)
        }
    }
    var previewChanged: ((Bool) -> Void)?
    private var chromeHidden: Bool { hideChromeForSnapshot || isPreviewingFinal }
    private var pasteboardObserver: NSObjectProtocol?
    private func observePasteboardIfNeeded() {
        guard pasteboardObserver == nil else { return }
        pasteboardObserver = NotificationCenter.default.addObserver(forName: CollagePasteboard.didChange, object: nil, queue: .main) { [weak self] _ in
            self?.needsDisplay = true
        }
    }

    @objc func setPasteboardColor(_ sender: NSMenuItem) {
        if let option = CollagePasteboard(rawValue: sender.tag) { CollagePasteboard.current = option }
    }

    /// 只给「画布外背景」菜单项打勾。其他菜单项沿用 AppKit 默认（有 action 即可用）。
    @objc func validateMenuItem(_ item: NSMenuItem) -> Bool {
        if item.action == #selector(setPasteboardColor(_:)) {
            item.state = item.tag == CollagePasteboard.current.rawValue ? .on : .off
        }
        return true
    }

    /// 原位编辑文字时，画布不画这一层（由编辑框代为显示）。
    var hiddenTextItemID: UUID?
    /// 视口（缩放、平移）变化后由绘制触发，原位编辑框据此跟随。
    var viewportObserver: (() -> Void)?

    // MARK: - 交互状态

    private enum Handle: CaseIterable {
        case topLeft, top, topRight, right, bottomRight, bottom, bottomLeft, left
    }

    private enum DragOperation {
        case none
        case panCanvas(startViewPt: NSPoint, startPan: CGPoint)
        case zoomCanvas(startViewPt: NSPoint, startZoom: CGFloat, centerInView: NSPoint)
        case marquee(startViewPt: NSPoint, currentViewPt: NSPoint, baseSelection: Set<UUID>)
        case moveSelection(itemIDs: Set<UUID>, wholeGroupIDs: Set<UUID>, startCanvasPt: CGPoint, startFrames: [UUID: CGRect], startGroupBounds: [UUID: CGRect], startUnion: CGRect)
        case resizeSingle(itemID: UUID, handle: Handle, startCanvasPt: CGPoint, startFrame: CGRect, lockedRatio: CGFloat?)
        case resizeMulti(itemIDs: Set<UUID>, wholeGroupIDs: Set<UUID>, handle: Handle, startCanvasPt: CGPoint, startUnion: CGRect, startFrames: [UUID: CGRect], startGroupBounds: [UUID: CGRect])
        case panContent(index: Int, startCanvasPt: CGPoint, startOffset: CGPoint, frameRect: CGRect, imageSize: CGSize)
        case swapTemplateCell(fromIndex: Int, currentCanvasPt: CGPoint)
        case reorderStrip(fromIndex: Int, currentCanvasPt: CGPoint)
        /// 拖旋转手柄。center 是选区外框中心（视图坐标），startRotation 仅单选时有值。
        case rotateSelection(itemIDs: Set<UUID>, center: CGPoint, startAngle: CGFloat, startRotation: CGFloat?)
        /// 从标尺拉出或拖动已有的自定义参考线。
        case dragGuide(id: UUID, axis: CollageGuide.Axis, position: CGFloat, isNew: Bool, willDelete: Bool, cursorPt: NSPoint)
    }

    static let showRulersDefaultsKey = "flipic.collage.showRulers"
    static let snapEnabledDefaultsKey = "flipic.collage.snapEnabled"

    /// 是否显示顶部/左侧像素标尺与参考线（默认关闭，按需在顶栏 / 画布面板 / ⌘R 开启并持久记忆）。
    var showRulers: Bool = UserDefaults.standard.bool(forKey: CollageCanvasView.showRulersDefaultsKey) {
        didSet {
            if !showRulers { hoveredGuideID = nil }
            UserDefaults.standard.set(showRulers, forKey: Self.showRulersDefaultsKey)
            rulersChanged?(showRulers)
            needsDisplay = true
        }
    }
    var rulersChanged: ((Bool) -> Void)?

    /// 拖动/缩放时是否启用磁吸对齐与参考线吸附（默认开启，可随时关闭并持久记忆）。
    var snapEnabled: Bool = (UserDefaults.standard.object(forKey: CollageCanvasView.snapEnabledDefaultsKey) as? Bool) ?? true {
        didSet {
            UserDefaults.standard.set(snapEnabled, forKey: Self.snapEnabledDefaultsKey)
            if !snapEnabled {
                snapLinesX = []
                snapLinesY = []
                spacingGuides = []
                needsDisplay = true
            }
            snapChanged?(snapEnabled)
        }
    }
    var snapChanged: ((Bool) -> Void)?
    var hoveredGuideID: UUID?

    func activeGuideDragInfo() -> (id: UUID, axis: CollageGuide.Axis, position: CGFloat, willDelete: Bool, cursorPt: NSPoint)? {
        if case .dragGuide(let id, let axis, let pos, _, let del, let pt) = dragOp {
            return (id, axis, pos, del, pt)
        }
        return nil
    }

    /// ⇧ 拖动时自由移动的方向。
    enum MoveAxis { case horizontal, vertical }

    /// ⇧ 点击已选中的图：松开鼠标且没有拖动时才取消选择，这样已选中的图可以直接 ⇧ 拖动。
    private var pendingShiftDeselect: Set<UUID>?
    /// ⌥ + 点击/拖动复制状态：记录当前拖动是否由 Option 复制发起，以及是否真的发生了拖动位移
    private var optionDuplicatedDuringDrag = false
    private var optionDuplicateMoved = false

    private var dragOp: DragOperation = .none
    private var rotateReadout: String?
    private var stateBeforeDrag: CollageDocumentState?
    private(set) var isSpaceHeld = false
    private var hoveredIndex: Int? = nil
    private var hoverSwapTarget: Int? = nil
    private var hoverStripInsert: Int? = nil

    // 磁吸对齐参考线 & 间距标注线
    private var snapLinesX: [CGFloat] = []
    private var snapLinesY: [CGFloat] = []
    private var spacingGuides: [CollageSpacingGuide] = []
    /// 自测读取：当前拖动中显示的参考线和间距标注（松开鼠标后为空）。
    var activeGuides: (linesX: [CGFloat], linesY: [CGFloat], spacing: [CollageSpacingGuide]) { (snapLinesX, snapLinesY, spacingGuides) }

    // 外部/托盘拖放悬停反馈
    private var dropHighlightIndex: Int? = nil
    private var dropHighlightCanvas: Bool = false
    private var dropInsertIndex: Int? = nil

    // 框内照片贴合无法平移时的即时提示
    private var tightFitWarningUntil: Date = .distantPast

    private var trackingArea: NSTrackingArea?

    override var acceptsFirstResponder: Bool { true }

    /// 空格抓手只在按住空格且画布有焦点时有效。焦点被拿走（切到右栏、照片盒、别的窗口）后收不到 keyUp，
    /// 不收回的话下一次点击会变成平移画布。
    override func resignFirstResponder() -> Bool {
        endSpacePan()
        return super.resignFirstResponder()
    }

    func endSpacePan() {
        guard isSpaceHeld else { return }
        isSpaceHeld = false
        NSCursor.arrow.set()
    }

    override init(frame frameRect: NSRect) {
        super.init(frame: frameRect)
        wantsLayer = true
        layer?.masksToBounds = true
        registerForDraggedTypes([CollageDragType.outputEntryID, CollageDragType.trayURLs, CollageDragType.internalURL, .fileURL])
        for scroller in [horizontalScroller, verticalScroller] {
            scroller.controlSize = .small
            scroller.scrollerStyle = .legacy
            scroller.isEnabled = true
            scroller.isHidden = true
            scroller.target = self
            scroller.action = #selector(stripScrollerMoved(_:))
            addSubview(scroller)
        }
    }

    required init?(coder: NSCoder) { fatalError() }

    override func updateTrackingAreas() {
        super.updateTrackingAreas()
        if let ta = trackingArea { removeTrackingArea(ta) }
        let ta = NSTrackingArea(rect: bounds, options: [.mouseMoved, .mouseEnteredAndExited, .activeInKeyWindow, .inVisibleRect], owner: self, userInfo: nil)
        addTrackingArea(ta)
        trackingArea = ta
    }

    // MARK: - 画布视口缩放与平移 API（P1 #5）

    func setCanvasZoom(_ zoom: CGFloat, anchorInView: NSPoint? = nil) {
        let maximum = state.mode == .strip ? max(4, stripCrossAxisZoom) : 4
        let clamped = max(0.35, min(maximum, zoom))
        guard abs(clamped - canvasZoom) > 0.001 else { return }
        if let anchor = anchorInView {
            let oldRect = canvasRectInView
            let relX = (anchor.x - oldRect.midX) / max(1, oldRect.width)
            let relY = (anchor.y - oldRect.midY) / max(1, oldRect.height)
            canvasZoom = clamped
            let newRect = canvasRectInView
            canvasPan.x += anchor.x - (newRect.midX + relX * newRect.width)
            canvasPan.y += anchor.y - (newRect.midY + relY * newRect.height)
        } else {
            canvasZoom = clamped
            if clamped <= 1.01 { canvasPan = .zero }
        }
        constrainStripPan()
        needsLayout = true
        delegate?.canvasDidChangeZoom(canvasZoom)
        needsDisplay = true
    }

    func fitCanvasToWindow() {
        canvasZoom = 1.0
        canvasPan = .zero
        needsLayout = true
        delegate?.canvasDidChangeZoom(1.0)
        needsDisplay = true
    }

    override func magnify(with event: NSEvent) {
        let pt = convert(event.locationInWindow, from: nil)
        setCanvasZoom(canvasZoom * (1.0 + event.magnification), anchorInView: pt)
    }

    // MARK: - 长图浏览。只移动视口，不修改照片、顺序或撤销栈。

    private var stripCrossAxisZoom: CGFloat {
        let fit = fitCanvasSize
        return state.stripDirection == .vertical
            ? max(1, (bounds.width - 60) / max(1, fit.width))
            : max(1, (bounds.height - 60) / max(1, fit.height))
    }

    func fitStripCrossAxis() {
        guard state.mode == .strip else { return }
        setCanvasZoom(stripCrossAxisZoom)
        let limit = stripPanLimit
        canvasPan = CGPoint(x: limit.x, y: -limit.y)
        needsLayout = true
        needsDisplay = true
    }

    private var stripPanLimit: CGPoint {
        let size = canvasRectInView.size
        // 在首尾都保留和「适合窗口」一样的边距。
        return CGPoint(x: max(0, (size.width - bounds.width + 60) / 2),
                       y: max(0, (size.height - bounds.height + 60) / 2))
    }

    private func constrainStripPan() {
        guard state.mode == .strip else { return }
        let limit = stripPanLimit
        canvasPan.x = max(-limit.x, min(limit.x, canvasPan.x))
        canvasPan.y = max(-limit.y, min(limit.y, canvasPan.y))
    }

    override func layout() {
        super.layout()
        guard state.mode == .strip, !chromeHidden, bounds.width > 60, bounds.height > 60 else {
            horizontalScroller.isHidden = true
            verticalScroller.isHidden = true
            return
        }
        constrainStripPan()
        let limit = stripPanLimit
        let thickness = NSScroller.scrollerWidth(for: .small, scrollerStyle: .legacy)
        horizontalScroller.isHidden = limit.x < 1
        verticalScroller.isHidden = limit.y < 1
        if !horizontalScroller.isHidden {
            horizontalScroller.frame = CGRect(x: 0, y: 22, width: bounds.width - thickness, height: thickness)
            horizontalScroller.knobProportion = bounds.width / (bounds.width + 2 * limit.x)
            horizontalScroller.doubleValue = (limit.x - canvasPan.x) / (2 * limit.x)
        }
        if !verticalScroller.isHidden {
            verticalScroller.frame = CGRect(x: bounds.width - thickness, y: 22 + thickness,
                                            width: thickness, height: bounds.height - 22 - thickness)
            verticalScroller.knobProportion = bounds.height / (bounds.height + 2 * limit.y)
            verticalScroller.doubleValue = (limit.y + canvasPan.y) / (2 * limit.y)
        }
    }

    @objc private func stripScrollerMoved(_ sender: NSScroller) {
        let horizontal = sender === horizontalScroller
        let range = horizontal ? stripPanLimit.x : stripPanLimit.y
        let sign: CGFloat = horizontal ? -1 : 1
        let current = horizontal ? canvasPan.x : canvasPan.y
        let page = (horizontal ? bounds.width : bounds.height) * 0.85
        let proposed: CGFloat
        switch sender.hitPart {
        case .decrementPage: proposed = current - sign * page
        case .incrementPage: proposed = current + sign * page
        default: proposed = sign * (2 * sender.doubleValue - 1) * range
        }
        if horizontal { canvasPan.x = proposed } else { canvasPan.y = proposed }
        constrainStripPan()
        needsLayout = true
        needsDisplay = true
    }

    // MARK: - 画布几何换算（1:1 真实导出像素缩放）

    /// 1.0 倍（适合窗口）时的基础画布矩形
    private var fitCanvasSize: CGSize {
        let px: CGSize
        if state.mode == .strip {
            // 长边触顶后导出会取整。直接使用成品尺寸，避免预览单独压缩长边。
            let effective = stripExportSize ?? CollageRenderer.effectiveExportSize(for: state).size
            stripExportSize = effective
            px = effective
        } else {
            px = CollageRenderer.canvasPixelSize(for: state)
        }
        let aspect = px.width / max(1, px.height)
        let pad: CGFloat = 30
        let availW = max(120, bounds.width - pad * 2)
        let availH = max(120, bounds.height - pad * 2)
        var w = availW
        var h = w / aspect
        if h > availH {
            h = availH
            w = h * aspect
        }
        return CGSize(width: w, height: h)
    }

    /// 当前画布在视图中的展示矩形（含 canvasZoom & canvasPan，左下原点视图坐标）
    var canvasRectInView: CGRect {
        let base = fitCanvasSize
        let w = base.width * canvasZoom
        let h = base.height * canvasZoom
        let x = ((bounds.width - w) * 0.5 + canvasPan.x).rounded()
        let y = ((bounds.height - h) * 0.5 + canvasPan.y).rounded()
        return CGRect(x: x, y: y, width: w, height: h)
    }

    /// 预览像素缩放比 = 视图画布宽 / 1× 导出画布宽（保证 14px 预览与导出 1:1 完全一致！）
    private var previewPxScale: CGFloat {
        let px = CollageRenderer.canvasPixelSize(for: state)
        let cr = canvasRectInView
        let sx = cr.width / max(1, px.width)
        return state.mode == .strip ? min(sx, cr.height / max(1, px.height)) : sx
    }

    private func viewToCanvasTopLeft(_ pt: NSPoint) -> CGPoint {
        let cr = canvasRectInView
        return CGPoint(x: pt.x - cr.minX, y: cr.maxY - pt.y)
    }

    private func canvasTopLeftToView(_ rect: CGRect) -> CGRect {
        let cr = canvasRectInView
        return CGRect(x: cr.minX + rect.minX,
                      y: cr.maxY - rect.maxY,
                      width: rect.width,
                      height: rect.height)
    }

    private func currentItemRectsInCanvas() -> [CGRect] {
        let cr = canvasRectInView
        let pScale = previewPxScale
        switch state.mode {
        case .template:
            return CollageTemplates.resolvedCellRects(
                for: state.activeTemplateSpec,
                in: CGRect(origin: .zero, size: cr.size),
                marginH: state.templateMarginH * pScale,
                marginV: state.templateMarginV * pScale,
                spacingH: state.templateSpacingH * pScale,
                spacingV: state.templateSpacingV * pScale
            )
        case .freeform:
            return state.freeformItems.map { item in
                CGRect(x: item.frame.minX * cr.width,
                       y: item.frame.minY * cr.height,
                       width: item.frame.width * cr.width,
                       height: item.frame.height * cr.height)
            }
        case .strip:
            let layout = CollageRenderer.stripLayout(for: state)
            let sx = cr.width / max(1, layout.canvasSize.width)
            let sy = cr.height / max(1, layout.canvasSize.height)
            return layout.itemRects.map { r in
                CGRect(x: r.minX * sx, y: r.minY * sy, width: r.width * sx, height: r.height * sy)
            }
        }
    }

    /// 自由拼各项旋转后的轴对齐外框（视图画布像素）。其他模式与 currentItemRectsInCanvas 相同。
    private func visualItemRectsInCanvas() -> [CGRect] {
        let rects = currentItemRectsInCanvas()
        guard state.mode == .freeform else { return rects }
        return zip(state.freeformItems, rects).map { item, r in
            guard abs(item.rotationDegrees) > 0.05 else { return r }
            let a = item.rotationDegrees * .pi / 180
            let c = abs(cos(a)), s = abs(sin(a))
            let w = r.width * c + r.height * s, h = r.width * s + r.height * c
            return CGRect(x: r.midX - w / 2, y: r.midY - h / 2, width: w, height: h)
        }
    }

    /// 点是否落在第 i 项真实（旋转后）的相框里。
    private func itemContains(_ i: Int, rect r: CGRect, point pt: CGPoint, allowHollowInterior: Bool = false) -> Bool {
        guard state.mode == .freeform, i < state.freeformItems.count else { return r.contains(pt) }
        let item = state.freeformItems[i]
        let local = CollageItem.unrotated(pt, aroundCenterOf: r, degrees: item.rotationDegrees)
        if let shape = item.shapeLayer, item.isShapeOnly {
            let canvasW = max(1, canvasRectInView.width)
            let exportW = max(1, CollageRenderer.canvasPixelSize(for: state).width)
            let pxScale = canvasW / exportW
            let strokePx = shape.strokeWidth * pxScale
            if shape.kind == .line {
                let tol = max(10, strokePx * 0.5 + 8)
                return local.x >= r.minX - 6 && local.x <= r.maxX + 6 && abs(local.y - r.midY) <= tol
            }
            if shape.isFillVisiblyTransparent && !allowHollowInterior {
                // 空心框（无填充或填充透明度为 0）只在边框附近命中，内部空白穿透到下层照片（避免大外框挡住里面的照片）
                let bandW = max(18, strokePx + 12)
                guard r.insetBy(dx: -bandW, dy: -bandW).contains(local) else { return false }
                let cornerR = max(0, min(min(r.width, r.height) * 0.48, item.cornerRadius * pxScale))
                let path = shape.kind.cgPath(in: r, cornerRadius: cornerR)
                let band = path.copy(strokingWithWidth: bandW, lineCap: .round, lineJoin: .round, miterLimit: 4)
                let cgPt = CGPoint(x: local.x, y: r.minY + r.maxY - local.y)
                return band.contains(cgPt)
            }
        }
        return r.contains(local)
    }

    /// 旋转手柄在选框上方；上方没有空间时放到下方。vr、返回值都是视图坐标。
    private func rotationHandleCenter(forViewRect vr: CGRect) -> CGPoint {
        let above = vr.maxY + 26
        return CGPoint(x: vr.midX, y: above > bounds.maxY - 10 ? vr.minY - 26 : above)
    }

    /// 自由拼模式下选区能旋转时，旋转手柄的视图坐标。
    /// 选区外框（视图坐标），自测读取。
    var selectedUnionViewRect: CGRect? { selectedUnionCanvasRect().map { canvasTopLeftToView($0) } }

    func currentRotationHandleCenter() -> CGPoint? {
        guard state.mode == .freeform, !isEditingContent, !chromeHidden, canRotateFlip,
              let u = selectedUnionCanvasRect() else { return nil }
        return rotationHandleCenter(forViewRect: canvasTopLeftToView(u))
    }

    private func clockwiseAngle(of pt: CGPoint, around c: CGPoint) -> CGFloat {
        atan2(pt.x - c.x, pt.y - c.y) * 180 / .pi
    }

    /// 自由拼模式下选中项的索引列表（按当前 z 序）
    private var freeformSelectedIndices: [Int] {
        guard state.mode == .freeform else { return [] }
        return state.freeformItems.indices.filter { selectedIDs.contains(state.freeformItems[$0].id) }
    }

    /// 自由拼选中项的归一化联合外包围盒
    private func selectedUnionNormRect() -> CGRect? {
        let idxs = freeformSelectedIndices
        guard !idxs.isEmpty else { return nil }
        let px = CollageRenderer.canvasPixelSize(for: state)
        var u = state.freeformItems[idxs[0]].visualFrame(canvasPx: px)
        for i in idxs.dropFirst() { u = u.union(state.freeformItems[i].visualFrame(canvasPx: px)) }
        return u
    }

    /// 纸外素材仍保留原坐标与组结构。找回只改变视口，不会改动导出构图。
    var offPaperCount: Int {
        guard state.mode == .freeform else { return 0 }
        return state.freeformItems.reduce(0) { $0 + (isOnPaper($1) ? 0 : 1) }
    }

    private func isOnPaper(_ item: CollageItem) -> Bool {
        CGRect(x: 0, y: 0, width: 1, height: 1).insetBy(dx: -0.0001, dy: -0.0001).contains(item.frame)
    }

    func revealOffPaperItems() {
        guard offPaperCount > 0 else { return }
        let area = state.freeformItems.reduce(CGRect(x: 0, y: 0, width: 1, height: 1)) { $0.union($1.frame) }
        let base = fitCanvasSize
        canvasZoom = min(1, max(1, bounds.width - 60) / (area.width * base.width),
                         max(1, bounds.height - 60) / (area.height * base.height))
        canvasPan = CGPoint(x: (0.5 - area.midX) * base.width * canvasZoom,
                            y: (area.midY - 0.5) * base.height * canvasZoom)
        isEditingContent = false
        selectedIDs = []
        editingGroupID = nil
        notifySelection()
        window?.makeFirstResponder(self)
        delegate?.canvasDidChangeZoom(canvasZoom)
        needsDisplay = true
    }

    private func selectedUnionCanvasRect() -> CGRect? {
        guard let u = selectedUnionNormRect() else { return nil }
        let cr = canvasRectInView
        return CGRect(x: u.minX * cr.width, y: u.minY * cr.height,
                      width: u.width * cr.width, height: u.height * cr.height)
    }

    /// 返回当前选区刚好等于某个组合全部成员时的组合 ID（嵌套时取最外层匹配的那个；不含正在编辑的组合本身）
    private func singleSelectedGroupID() -> UUID? {
        guard state.mode == .freeform else { return nil }
        guard let g = state.groupMatching(selection: selectedIDs), g.id != editingGroupID else { return nil }
        return g.id
    }

    /// 编辑态要退到哪一层才能碰到这张照片：保留编辑链里仍然包含它的最深一层。
    private func editingLevel(toReach item: CollageItem) -> UUID? {
        guard let egid = editingGroupID else { return nil }
        let chain = state.groupChain(of: item)
        let editChain = state.groupChain(ofGroup: egid)
        return editChain.last { chain.contains($0) }
    }

    /// 返回「组内全部成员均已被选中」的完整组合 ID（无论当前处于组外还是组内全选 ⌘A！）；
    /// 组内仅部分选中成员时不在返回集合内，绝不把整组纳入整体重排。
    private func fullySelectedGroupIDs(for itemIDs: Set<UUID>) -> Set<UUID> {
        var candidates = Set<UUID>()
        for it in state.freeformItems where itemIDs.contains(it.id) {
            if let gid = it.groupID {
                candidates.insert(gid)
            }
        }
        var whole = Set<UUID>()
        for gid in candidates {
            let members = state.freeformItems.filter { $0.groupID == gid }
            if !members.isEmpty && members.allSatisfy({ itemIDs.contains($0.id) }) {
                whole.insert(gid)
            }
        }
        return whole
    }

    private func hitTestItemIndex(atCanvasPt pt: CGPoint, includeLocked: Bool = false, allowHollowInterior: Bool = false) -> Int? {
        let rects = currentItemRectsInCanvas()
        if state.mode == .freeform {
            // 若在组合编辑态内，优先命中该组合内部成员
            if let egid = editingGroupID {
                let tree = state.groupSubtree(egid)
                for i in stride(from: rects.count - 1, through: 0, by: -1) {
                    if state.freeformItems[i].groupID.map(tree.contains) == true && (includeLocked || !state.freeformItems[i].isLocked) && itemContains(i, rect: rects[i], point: pt, allowHollowInterior: allowHollowInterior) {
                        return i
                    }
                }
            }
            for i in stride(from: rects.count - 1, through: 0, by: -1) {
                if (includeLocked || !state.freeformItems[i].isLocked) && itemContains(i, rect: rects[i], point: pt, allowHollowInterior: allowHollowInterior) { return i }
            }
            return nil
        }
        for (i, r) in rects.enumerated() where r.contains(pt) { return i }
        return nil
    }

    /// 点到某张照片时选中的整体：当前这一层的子组合（整个）或照片自己。
    private func expandedSelectionIDs(forIndex idx: Int) -> Set<UUID> {
        guard state.mode == .freeform else { return [] }
        return state.unitSelection(forItemAt: idx, editing: editingGroupID)
    }

    private func notifySelection() {
        let singleIdx: Int?
        if state.mode == .freeform {
            let idxs = freeformSelectedIndices
            singleIdx = idxs.count == 1 ? idxs[0] : nil
            selectedIndex = singleIdx
        } else {
            singleIdx = selectedIndex
        }
        delegate?.canvasDidChangeSelection(selectedIDs: selectedIDs, singleIndex: singleIdx, editingGroupID: editingGroupID)
    }

    private func isInsideContentGrabber(canvasPt pt: CGPoint, frameRect r: CGRect) -> Bool {
        guard r.width >= 52, r.height >= 52 else { return false }
        return hypot(pt.x - r.midX, pt.y - r.midY) <= 18
    }

    private func handlePoints(forCanvasRect r: CGRect) -> [(Handle, CGPoint)] {
        [
            (.topLeft,     CGPoint(x: r.minX, y: r.minY)),
            (.top,         CGPoint(x: r.midX, y: r.minY)),
            (.topRight,    CGPoint(x: r.maxX, y: r.minY)),
            (.right,       CGPoint(x: r.maxX, y: r.midY)),
            (.bottomRight, CGPoint(x: r.maxX, y: r.maxY)),
            (.bottom,      CGPoint(x: r.midX, y: r.maxY)),
            (.bottomLeft,  CGPoint(x: r.minX, y: r.maxY)),
            (.left,        CGPoint(x: r.minX, y: r.midY)),
        ]
    }

    private func hitTestHandle(atCanvasPt pt: CGPoint, frameRect r: CGRect) -> Handle? {
        for (h, hp) in handlePoints(forCanvasRect: r) {
            if hypot(pt.x - hp.x, pt.y - hp.y) <= 9.5 { return h }
        }
        return nil
    }

    // MARK: - 模板页（多页项目里页面下方的公共图层）

    /// ⌥⌘ 点按模板页图层、右键菜单、恢复，由页面管理器接管。
    var masterOverrideHandler: ((CGPoint) -> Bool)?
    var masterMenuProvider: ((CGPoint) -> NSMenu?)?
    var onRestoreMasterItem: ((UUID) -> Void)?

    @objc private func ctxRestoreMasterItem(_ sender: NSMenuItem) {
        if let id = sender.representedObject as? UUID { onRestoreMasterItem?(id) }
    }

    /// 视图点换算成 [0,1] 的画布坐标（左上原点）。
    func normalizedCanvasPoint(_ viewPt: NSPoint) -> CGPoint {
        let r = canvasRectInView
        return CGPoint(x: (viewPt.x - r.minX) / max(1, r.width), y: (r.maxY - viewPt.y) / max(1, r.height))
    }

    private struct MasterCache {
        var version: String
        var withBackground: Bool
        var edge: Int
        var aspect: CGFloat
        var image: CGImage
    }
    private var masterCache: MasterCache?
    var previewsSuspended = false
    private var masterGeneration = 0
    func discardMasterPreview() {
        masterGeneration &+= 1
        masterCache = nil
        masterRequest = nil
        Self.masterQueue.cancelAllOperations()
    }
    private var masterRequest: (version: String, withBackground: Bool, edge: Int, aspect: CGFloat)?
    private static let masterQueue: OperationQueue = {
        let q = OperationQueue()
        q.maxConcurrentOperationCount = 1
        q.qualityOfService = .userInitiated
        return q
    }()

    /// 模板页在后台按档位渲染一次并缓存，拖动和缩放时只贴图。尚未渲染完时先不画，完成后自动重绘。
    /// 模板页版本加上此页隐藏（已解除锁定）的模板页图层，任何一项变化都要重新渲染。
    private func masterKey(_ layer: CollageMasterLayer) -> String {
        layer.version.uuidString + "|" + (state.hiddenMasterItems ?? []).map(\.uuidString).joined(separator: ",")
    }

    private func drawMasterLayer(_ layer: CollageMasterLayer, in ctx: CGContext, rect: CGRect) {
        let key = masterKey(layer)
        let withBackground = CollageRenderer.masterShowsBackground(for: state, transparent: false)
        let scale = window?.backingScaleFactor ?? 2
        let needed = max(rect.width, rect.height) * scale
        let edge = [640, 1280, 2000, 3000].first { CGFloat($0) >= needed } ?? 3000
        let aspect = rect.width / max(1, rect.height)
        if let cache = masterCache, cache.version == key, cache.withBackground == withBackground,
           abs(cache.aspect - aspect) < 0.001, cache.edge >= edge {
            CollageRenderer.drawMasterCover(cache.image, in: ctx, rect: rect)
            return
        }
        // 档位不够或版本过期：旧图在同比例时先顶着用，同时请求新的。
        if let cache = masterCache, cache.version == key, cache.withBackground == withBackground,
           abs(cache.aspect - aspect) < 0.001 {
            CollageRenderer.drawMasterCover(cache.image, in: ctx, rect: rect)
        }
        if let pending = masterRequest, pending.version == key, pending.withBackground == withBackground,
           pending.edge >= edge, abs(pending.aspect - aspect) < 0.001 { return }
        masterRequest = (key, withBackground, edge, aspect)
        let size = aspect >= 1 ? CGSize(width: CGFloat(edge), height: CGFloat(edge) / aspect)
                               : CGSize(width: CGFloat(edge) * aspect, height: CGFloat(edge))
        let master = CollageRenderer.visibleMaster(layer, page: state), version = key
        let generation = masterGeneration
        Self.masterQueue.addOperation { [weak self] in
            let image = autoreleasepool {
                CollageRenderer.masterCoverImage(master, pageSize: size, withBackground: withBackground, allowMissingFallback: true)
            }
            DispatchQueue.main.async {
                guard let self, generation == self.masterGeneration else { return }
                if let image { self.masterCache = MasterCache(version: version, withBackground: withBackground, edge: edge, aspect: aspect, image: image) }
                if self.masterRequest?.version == version { self.masterRequest = nil }
                self.needsDisplay = true
            }
        }
    }

    /// 模板页的图层是否已经画上（自测等待用）。
    var masterLayerReady: Bool {
        guard let layer = state.masterLayer else { return true }
        return masterCache?.version == masterKey(layer) && masterRequest == nil
    }

    // MARK: - 绘制

    override func draw(_ dirtyRect: NSRect) {
        guard !previewsSuspended else { return }
        CollageDiag.draw()
        CollageRenderer.beginCanvasDraw()
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        viewportObserver?()
        // 中央视口是图像、阴影和编辑控件共同的硬边界。纸张范围可以比它更大。
        ctx.saveGState()
        defer { ctx.restoreGState() }
        ctx.clip(to: bounds)
        let cs = CGColorSpace(name: CGColorSpace.sRGB)!

        observePasteboardIfNeeded()
        let pasteboard = CollagePasteboard.current
        let chromeHidden = self.chromeHidden
        // 画布外背景（默认暗房色，可在右键菜单或显示菜单里换）
        ctx.setFillColor(pasteboard.cgColor)
        ctx.fill(bounds)

        let cr = canvasRectInView
        let pScale = previewPxScale

        // 画布柔和立体投影
        ctx.saveGState()
        ctx.setShadow(offset: CGSize(width: 0, height: -8), blur: 28,
                      color: CGColor(colorSpace: cs, components: [0, 0, 0, pasteboard.isLight ? 0.28 : 0.55])!)
        ctx.setFillColor(CGColor(colorSpace: cs, components: [0.15, 0.15, 0.16, 1.0])!)
        ctx.fill(cr)
        ctx.restoreGState()

        // 仅自由拼编辑时显示纸外素材，成品、导出和无控件快照仍按纸边裁切。
        let showPasteboard = state.mode == .freeform && !chromeHidden
        ctx.saveGState()
        if !showPasteboard { ctx.clip(to: cr) }
        ctx.translateBy(x: cr.minX, y: cr.minY)

        let localBounds = CGRect(origin: .zero, size: cr.size)
        CollageRenderer.drawBackground(state.background, in: ctx, rect: localBounds, forExport: false)
        if let layer = state.masterLayer { drawMasterLayer(layer, in: ctx, rect: localBounds) }

        let itemRects = currentItemRectsInCanvas()
        let visualRects = visualItemRectsInCanvas()
        switch state.mode {
        case .template:
            for (idx, cellRect) in itemRects.enumerated() {
                if idx < state.templateItems.count, let item = state.templateItems[idx] {
                    CollageRenderer.drawItem(
                        item, inFrame: cellRect, canvasHeight: cr.height,
                        pxScale: pScale, in: ctx, forExport: false,
                        overrideStroke: state.templateStroke,
                        overrideStrokeHex: state.templateStrokeColorHex,
                        overrideCornerRadius: state.templateCornerRadius,
                        pageFilm: state.pageFilm,
                        showPlaceholder: !chromeHidden
                    )
                } else if !chromeHidden {
                    drawEmptyCellPlaceholder(in: ctx, topLeftRect: cellRect, canvasHeight: cr.height,
                                             index: idx, cornerRadius: state.templateCornerRadius * pScale)
                }
            }

        case .freeform:
            for (idx, item) in state.freeformItems.enumerated() {
                guard idx < itemRects.count, item.id != hiddenTextItemID else { continue }
                CollageRenderer.drawItem(
                    item, inFrame: itemRects[idx], canvasHeight: cr.height,
                    pxScale: pScale, in: ctx, forExport: false, pageFilm: state.pageFilm, showPlaceholder: !chromeHidden
                )
            }
            if state.freeformItems.isEmpty && !chromeHidden {
                drawEmptyCanvasHint(in: ctx, rect: localBounds,
                                    text: L10n.t("collage.hint.freeformEmpty", "从下方照片盒或访达拖入照片，或点左侧「一键自动排版」"))
            }

        case .strip:
            let visibleRect = CGRect(x: -cr.minX, y: cr.maxY - bounds.height,
                                     width: bounds.width, height: bounds.height)
            for (idx, item) in state.stripItems.enumerated() {
                guard idx < itemRects.count, visibleRect.intersects(itemRects[idx]) else { continue }
                CollageRenderer.drawItem(
                    item, inFrame: itemRects[idx], canvasHeight: cr.height,
                    pxScale: pScale, in: ctx, forExport: false,
                    overrideStroke: state.stripStroke,
                    overrideStrokeHex: state.stripStrokeColorHex,
                    overrideCornerRadius: state.stripCornerRadius,
                    pageFilm: state.pageFilm,
                    showPlaceholder: !chromeHidden
                )
            }
            if state.stripItems.isEmpty && !chromeHidden {
                drawEmptyCanvasHint(in: ctx, rect: localBounds,
                                    text: L10n.t("collage.hint.stripEmpty", "从下方照片盒、成品盒或访达直接拖入照片拼接长图"))
            }
        }
        ctx.restoreGState()

        if showPasteboard {
            // 只在纸外叠一层暗幕。跨过纸边的素材仍然只解码和绘制一次。
            ctx.addRect(bounds)
            ctx.addRect(cr)
            let pc = pasteboard.rgb
            ctx.setFillColor(CGColor(colorSpace: cs, components: [pc.0, pc.1, pc.2, pasteboard.isLight ? 0.5 : 0.55])!)
            ctx.fillPath(using: .evenOdd)
        }

        // 画布细边线
        ctx.setStrokeColor(CGColor(colorSpace: cs, components: pasteboard.isLight ? [0, 0, 0, 0.3] : [1, 1, 1, 0.14])!)
        ctx.setLineWidth(1.0)
        ctx.stroke(cr.insetBy(dx: 0.5, dy: 0.5))

        guard !chromeHidden else { return }

        // 框内构图态时，对画布上目标相框之外的区域加轻柔暗幕，彻底区分当前编辑状态（P1 #6）
        if isEditingContent, let sel = selectedIndex, sel < itemRects.count {
            let activeVR = canvasTopLeftToView(itemRects[sel])
            ctx.saveGState()
            let maskPath = CGMutablePath()
            maskPath.addRect(cr)
            maskPath.addRect(activeVR)
            ctx.addPath(maskPath)
            ctx.setFillColor(NSColor.black.withAlphaComponent(0.38).cgColor)
            ctx.fillPath(using: .evenOdd)
            ctx.restoreGState()
        }

        // 组合内部编辑态外框（青色虚线 + 顶部提示胶囊）
        if state.mode == .freeform, let egid = editingGroupID {
            let members = state.itemIndices(inGroup: egid)
            if !members.isEmpty {
                var u = visualRects[members[0]]
                for m in members.dropFirst() where m < visualRects.count { u = u.union(visualRects[m]) }
                let gvr = canvasTopLeftToView(u).insetBy(dx: -4, dy: -4)
                ctx.saveGState()
                ctx.setStrokeColor(NSColor.systemTeal.withAlphaComponent(0.95).cgColor)
                ctx.setLineWidth(1.6)
                ctx.setLineDash(phase: 0, lengths: [6, 4])
                ctx.stroke(gvr)
                ctx.restoreGState()
                drawTopPill(in: ctx, anchorRect: gvr,
                            text: L10n.t("collage.groupEditHintNested", "组合编辑中 · 单击选中下一层 / 拖入替换 / 双击再进一层或调构图 · Esc 返回上一层"),
                            color: NSColor.systemTeal)
            }
        }

        if state.mode == .freeform {
            for i in state.freeformItems.indices where state.freeformItems[i].isLocked {
                let vr = canvasTopLeftToView(visualRects[i])
                let badge = CGRect(x: vr.minX+4, y: vr.maxY-22, width: 18, height: 18)
                ctx.setFillColor(NSColor.black.withAlphaComponent(0.65).cgColor)
                ctx.fillEllipse(in: badge)
                ctx.saveGState()
                ctx.setStrokeColor(NSColor.white.cgColor)
                ctx.setLineWidth(1.4)
                ctx.strokeEllipse(in: CGRect(x: badge.midX-2.6, y: badge.midY-1.2, width: 5.2, height: 6.8))
                ctx.setFillColor(NSColor.white.cgColor)
                let body = CGRect(x: badge.midX-4.5, y: badge.midY-5, width: 9, height: 6.6)
                ctx.addPath(CGPath(roundedRect: body, cornerWidth: 1.5, cornerHeight: 1.5, transform: nil))
                ctx.fillPath()
                ctx.restoreGState()
            }
        }

        // 绘制磁吸对齐参考线 + 间距数值标注线
        drawSnapGuides(in: ctx, canvasRect: cr)
        overlayHandlePoints.removeAll(keepingCapacity: true)

        // 绘制选中覆盖层（单选 / 多选整体框 / 组合框 / InDesign 甜甜圈）
        if state.mode == .freeform {
            let selIndices = freeformSelectedIndices
            if selIndices.count == 1, let sel = selIndices.first, sel < itemRects.count {
                let vr = canvasTopLeftToView(visualRects[sel])
                let canCrop = state.freeformItems[sel].isPhotoItem && isOnPaper(state.freeformItems[sel])
                strokeRotatedOutline(in: ctx, index: sel, itemRects: itemRects, color: NSColor.controlAccentColor.withAlphaComponent(0.55))
                drawSelectionOverlay(in: ctx, viewRect: vr, hasPhoto: canCrop, isGroup: false, badge: nil)
            } else if selIndices.count > 1, let unionCanvas = selectedUnionCanvasRect() {
                // 组内/多选成员淡蓝细轮廓
                ctx.saveGState()
                ctx.setStrokeColor(NSColor.controlAccentColor.withAlphaComponent(0.45).cgColor)
                ctx.setLineWidth(1.0)
                for i in selIndices where i < itemRects.count {
                    if abs(state.freeformItems[i].rotationDegrees) > 0.05 {
                        strokeRotatedOutline(in: ctx, index: i, itemRects: itemRects, color: nil)
                    } else {
                        ctx.stroke(canvasTopLeftToView(itemRects[i]))
                    }
                }
                ctx.restoreGState()

                let isSingleGroup = singleSelectedGroupID() != nil
                let badge: String? = isSingleGroup
                    ? L10n.f("collage.badge.groupCount", "组合 · %d 张（双击进入组合编辑）", selIndices.count)
                    : L10n.f("collage.badge.multi", "已选 %d 张", selIndices.count)
                let uvr = canvasTopLeftToView(unionCanvas)
                drawSelectionOverlay(in: ctx, viewRect: uvr, hasPhoto: false, isGroup: isSingleGroup, badge: badge)
            } else if let hov = hoveredIndex, hov < itemRects.count {
                drawHoverOutline(in: ctx, index: hov, itemRects: visualRects)
            }
        } else if let sel = selectedIndex, sel >= 0, sel < itemRects.count {
            let hasPhoto: Bool = (state.mode == .template)
                ? (sel < state.templateItems.count && state.templateItems[sel] != nil)
                : (sel < state.stripItems.count)
            let vr = canvasTopLeftToView(itemRects[sel])
            drawSelectionOverlay(in: ctx, viewRect: vr, hasPhoto: hasPhoto, isGroup: false, badge: nil)
        } else if let hov = hoveredIndex, hov >= 0, hov < itemRects.count {
            drawHoverOutline(in: ctx, index: hov, itemRects: itemRects)
        }

        // 间距胶囊画在选中控制柄之后，并主动避开柄，不被缩放手柄盖住
        drawSpacingGuides(in: ctx, canvasRect: cr)

        // 用户自定义参考线与顶部/左侧像素标尺
        drawCustomGuides(in: ctx, canvasRect: cr)
        drawRulers(in: ctx, canvasRect: cr)

        // 框选矩形（Marquee）
        if case .marquee(let sPt, let cPt, _) = dragOp {
            let mr = CGRect(x: min(sPt.x, cPt.x), y: min(sPt.y, cPt.y),
                            width: abs(cPt.x - sPt.x), height: abs(cPt.y - sPt.y))
            ctx.saveGState()
            ctx.setFillColor(NSColor.controlAccentColor.withAlphaComponent(0.14).cgColor)
            ctx.fill(mr)
            ctx.setStrokeColor(NSColor.controlAccentColor.withAlphaComponent(0.9).cgColor)
            ctx.setLineWidth(1.2)
            ctx.stroke(mr)
            ctx.restoreGState()
        }

        if case .rotateSelection = dragOp, let text = rotateReadout, let u = selectedUnionCanvasRect() {
            drawTopPill(in: ctx, anchorRect: canvasTopLeftToView(u).insetBy(dx: 0, dy: -30), text: text, color: NSColor.controlAccentColor)
        }

        // 模板互换目标高亮
        if let swapIdx = hoverSwapTarget, swapIdx < itemRects.count {
            let vr = canvasTopLeftToView(itemRects[swapIdx])
            drawDropBadgeOverlay(in: ctx, viewRect: vr,
                                 label: L10n.t("collage.drop.swap", "松开互换位置"),
                                 color: NSColor.systemTeal)
        }

        // 外部/托盘拖放替换高亮
        if let dropIdx = dropHighlightIndex, dropIdx < itemRects.count {
            let vr = canvasTopLeftToView(itemRects[dropIdx])
            let isShapeDrop = state.mode == .freeform && dropIdx < state.freeformItems.count && state.freeformItems[dropIdx].isShapeOnly
            drawDropBadgeOverlay(in: ctx, viewRect: vr,
                                 label: isShapeDrop
                                    ? L10n.t("collage.drop.fillShape", "松开填入形状")
                                    : L10n.t("collage.drop.replace", "松开替换照片"),
                                 color: NSColor.controlAccentColor)
        } else if let insIdx = dropInsertIndex ?? hoverStripInsert, state.mode == .strip {
            drawStripInsertLine(in: ctx, insertIndex: insIdx, itemRects: itemRects, canvasRect: cr)
        } else if dropHighlightCanvas {
            drawDropBadgeOverlay(in: ctx, viewRect: cr.insetBy(dx: 6, dy: 6),
                                 label: L10n.t("collage.drop.add", "松开添加到画布"),
                                 color: NSColor.controlAccentColor)
        }
        // 系统在空闲时可能淡出滚动条，始终保留一条与原生滑块同位置的浏览进度。
        if state.mode == .strip {
            for bar in [horizontalScroller, verticalScroller] where !bar.isHidden {
                let knob = bar.convert(bar.rect(for: .knob), to: self)
                let vertical = bar === verticalScroller
                let inset = max(0, ((vertical ? knob.width : knob.height) - 5) / 2)
                let indicator = knob.insetBy(dx: vertical ? inset : 0, dy: vertical ? 0 : inset)
                guard indicator.width > 0 && indicator.height > 0 else { continue }
                ctx.setFillColor(NSColor(white: 0.8, alpha: 0.7).cgColor)
                ctx.addPath(CGPath(roundedRect: indicator, cornerWidth: 2.5, cornerHeight: 2.5, transform: nil))
                ctx.fillPath()
            }
        }
    }

    /// 旋转后相框真实轮廓（细线）。color 为 nil 时沿用当前描边色。
    private func strokeRotatedOutline(in ctx: CGContext, index i: Int, itemRects: [CGRect], color: NSColor?) {
        guard i < state.freeformItems.count, i < itemRects.count else { return }
        let deg = state.freeformItems[i].rotationDegrees
        guard abs(deg) > 0.05 else { return }
        let vr = canvasTopLeftToView(itemRects[i])
        ctx.saveGState()
        if let color { ctx.setStrokeColor(color.cgColor); ctx.setLineWidth(1.0) }
        ctx.translateBy(x: vr.midX, y: vr.midY)
        ctx.rotate(by: -deg * .pi / 180)
        ctx.stroke(CGRect(x: -vr.width / 2, y: -vr.height / 2, width: vr.width, height: vr.height))
        ctx.restoreGState()
    }

    private func drawRotationHandle(in ctx: CGContext, viewRect vr: CGRect, color: NSColor) {
        let c = rotationHandleCenter(forViewRect: vr)
        let edgeY = c.y > vr.maxY ? vr.maxY : vr.minY
        ctx.saveGState()
        ctx.setStrokeColor(color.cgColor)
        ctx.setLineWidth(1.2)
        ctx.move(to: CGPoint(x: vr.midX, y: edgeY))
        ctx.addLine(to: CGPoint(x: c.x, y: c.y + (c.y > vr.maxY ? -6 : 6)))
        ctx.strokePath()
        let hr = CGRect(x: c.x - 6, y: c.y - 6, width: 12, height: 12)
        ctx.setShadow(offset: .zero, blur: 2.5, color: NSColor.black.withAlphaComponent(0.6).cgColor)
        ctx.setFillColor(NSColor.white.cgColor)
        ctx.fillEllipse(in: hr)
        ctx.setShadow(offset: .zero, blur: 0, color: nil)
        ctx.setStrokeColor(color.cgColor)
        ctx.setLineWidth(1.5)
        ctx.strokeEllipse(in: hr)
        ctx.addArc(center: c, radius: 2.6, startAngle: .pi * 0.15, endAngle: .pi * 1.6, clockwise: false)
        ctx.strokePath()
        ctx.restoreGState()
        overlayHandlePoints.append(c)
    }

    private func drawHoverOutline(in ctx: CGContext, index hov: Int, itemRects: [CGRect]) {
        guard hov < itemRects.count else { return }
        ctx.saveGState()
        if state.mode == .freeform, let gid = state.unitGroupID(of: state.freeformItems[hov], editing: editingGroupID) {
            let members = state.itemIndices(inGroup: gid).filter { $0 < itemRects.count }
            guard !members.isEmpty else { ctx.restoreGState(); return }
            var u = itemRects[members[0]]
            for m in members.dropFirst() where m < itemRects.count { u = u.union(itemRects[m]) }
            ctx.setStrokeColor(NSColor.systemTeal.withAlphaComponent(0.65).cgColor)
            ctx.setLineWidth(1.5)
            ctx.stroke(canvasTopLeftToView(u))
        } else {
            ctx.setStrokeColor(NSColor.controlAccentColor.withAlphaComponent(0.55).cgColor)
            ctx.setLineWidth(1.5)
            ctx.stroke(canvasTopLeftToView(itemRects[hov]))
        }
        ctx.restoreGState()
    }

    private func drawEmptyCellPlaceholder(in ctx: CGContext, topLeftRect r: CGRect, canvasHeight: CGFloat, index: Int, cornerRadius: CGFloat) {
        let cgR = CGRect(x: r.minX, y: canvasHeight - r.maxY, width: r.width, height: r.height)
        let cr = max(0, min(min(cgR.width, cgR.height) * 0.45, cornerRadius))
        let path = CGPath(roundedRect: cgR, cornerWidth: cr, cornerHeight: cr, transform: nil)
        ctx.saveGState()
        ctx.setFillColor(NSColor(white: 0.5, alpha: 0.14).cgColor)
        ctx.addPath(path); ctx.fillPath()
        ctx.setStrokeColor(NSColor(white: 0.5, alpha: 0.35).cgColor)
        ctx.setLineDash(phase: 0, lengths: [5, 4])
        ctx.setLineWidth(1.2)
        ctx.addPath(path); ctx.strokePath()
        ctx.restoreGState()

        let title = "+ \(index + 1)"
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.monospacedDigitSystemFont(ofSize: 13, weight: .medium),
            .foregroundColor: NSColor(white: 0.52, alpha: 0.9),
        ]
        let sz = (title as NSString).size(withAttributes: attrs)
        (title as NSString).draw(at: NSPoint(x: cgR.midX - sz.width * 0.5, y: cgR.midY - sz.height * 0.5), withAttributes: attrs)
    }

    private func drawEmptyCanvasHint(in ctx: CGContext, rect: CGRect, text: String) {
        let para = NSMutableParagraphStyle()
        para.alignment = .center
        let isDarkBg: Bool = {
            let hex: String
            switch state.background {
            case .solid(let color): hex = color
            case .paper(let style): hex = style.baseHex
            default: return false
            }
            let c = CollageColorHex.color(hex)
            return (c.redComponent * 0.3 + c.greenComponent * 0.59 + c.blueComponent * 0.11) < 0.45
        }()
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.systemFont(ofSize: 13, weight: .medium),
            .foregroundColor: isDarkBg ? NSColor(white: 0.78, alpha: 0.85) : NSColor(white: 0.36, alpha: 0.85),
            .paragraphStyle: para,
        ]
        let box = CGRect(x: rect.minX + 24, y: rect.midY - 24, width: rect.width - 48, height: 48)
        (text as NSString).draw(in: box, withAttributes: attrs)
    }

    private func drawSelectionOverlay(in ctx: CGContext, viewRect vr: CGRect, hasPhoto: Bool, isGroup: Bool, badge: String?) {
        ctx.saveGState()
        let borderColor: NSColor = isEditingContent
            ? NSColor.systemOrange
            : (isGroup ? NSColor.systemTeal : NSColor.controlAccentColor)
        ctx.setStrokeColor(borderColor.cgColor)
        ctx.setLineWidth(isEditingContent ? 2.2 : 1.75)
        if isEditingContent {
            ctx.setLineDash(phase: 0, lengths: [6, 4])
        }
        ctx.stroke(vr)
        ctx.restoreGState()

        // 自由拼模式下画 8 个精准控制柄（单选 / 组合 / 多选整体缩放统一支持！）
        if state.mode == .freeform && !isEditingContent {
            let topLeftRect = CGRect(x: vr.minX - canvasRectInView.minX,
                                     y: canvasRectInView.maxY - vr.maxY,
                                     width: vr.width, height: vr.height)
            // 单选文字框：左右边柄画成竖条，拖动它改成固定宽度并换行；自动宽度为白色，固定宽度为实心。
            let textBox = selectedIDs.count == 1 ? state.freeformItems.first(where: { selectedIDs.contains($0.id) })?.textLayer : nil
            for (handle, hp) in handlePoints(forCanvasRect: topLeftRect) {
                let vp = CGPoint(x: canvasRectInView.minX + hp.x, y: canvasRectInView.maxY - hp.y)
                overlayHandlePoints.append(vp)
                if let textBox, !textBox.isArc, textBox.vertical ? (handle == .top || handle == .bottom) : (handle == .left || handle == .right) {
                    let bar = CGPath(roundedRect: textBox.vertical ? CGRect(x: vp.x - 10, y: vp.y - 3.5, width: 20, height: 7)
                                                                   : CGRect(x: vp.x - 3.5, y: vp.y - 10, width: 7, height: 20),
                                     cornerWidth: 3.5, cornerHeight: 3.5, transform: nil)
                    ctx.setFillColor((textBox.autoWidth ? NSColor.white : borderColor).cgColor)
                    ctx.addPath(bar); ctx.fillPath()
                    ctx.setStrokeColor(borderColor.cgColor)
                    ctx.setLineWidth(1.5)
                    ctx.addPath(bar); ctx.strokePath()
                    continue
                }
                let hr = CGRect(x: vp.x - 4.5, y: vp.y - 4.5, width: 9, height: 9)
                ctx.saveGState()
                ctx.setShadow(offset: .zero, blur: 2.5, color: NSColor.black.withAlphaComponent(0.6).cgColor)
                ctx.setFillColor(NSColor.white.cgColor)
                ctx.fillEllipse(in: hr)
                ctx.restoreGState()
                ctx.setStrokeColor(borderColor.cgColor)
                ctx.setLineWidth(1.5)
                ctx.strokeEllipse(in: hr)
            }
        }

        if state.mode == .freeform && !isEditingContent && canRotateFlip {
            drawRotationHandle(in: ctx, viewRect: vr, color: borderColor)
        }

        // InDesign 中心「甜甜圈」内容抓手
        if hasPhoto && (state.mode == .freeform || state.mode == .template) && vr.width >= 52 && vr.height >= 52 {
            let r: CGFloat = 15
            let ring = CGRect(x: vr.midX - r, y: vr.midY - r, width: r * 2, height: r * 2)
            ctx.saveGState()
            let fillCol = isEditingContent
                ? NSColor.systemOrange.withAlphaComponent(0.36)
                : NSColor.black.withAlphaComponent(0.34)
            ctx.setFillColor(fillCol.cgColor)
            ctx.fillEllipse(in: ring)
            ctx.setStrokeColor((isEditingContent ? NSColor.systemOrange : NSColor.white).withAlphaComponent(0.94).cgColor)
            ctx.setLineWidth(1.8)
            ctx.strokeEllipse(in: ring.insetBy(dx: 1, dy: 1))

            let arm: CGFloat = 5.5
            ctx.setLineWidth(1.4)
            ctx.move(to: CGPoint(x: vr.midX - arm, y: vr.midY))
            ctx.addLine(to: CGPoint(x: vr.midX + arm, y: vr.midY))
            ctx.move(to: CGPoint(x: vr.midX, y: vr.midY - arm))
            ctx.addLine(to: CGPoint(x: vr.midX, y: vr.midY + arm))
            ctx.strokePath()
            ctx.restoreGState()
        }

        // 顶部状态胶囊（组合 / 多选 / 框内构图态 / 贴合提示）
        if isEditingContent {
            let tightWarn = Date() < tightFitWarningUntil
            let text = tightWarn
                ? L10n.t("collage.crop.zoomFirst", "照片已贴合相框，请先滚轮放大照片再调整位置")
                : L10n.t("collage.contentModeHint", "框内构图 · 拖动平移 / 滚轮缩放 · Esc 退出")
            drawTopPill(in: ctx, anchorRect: vr, text: text,
                        color: tightWarn ? NSColor.systemRed : NSColor.systemOrange)
        } else if let b = badge {
            drawTopPill(in: ctx, anchorRect: vr, text: b, color: borderColor)
        }
    }

    private func drawTopPill(in ctx: CGContext, anchorRect vr: CGRect, text: String, color: NSColor) {
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.systemFont(ofSize: 11, weight: .semibold),
            .foregroundColor: NSColor.white,
        ]
        let sz = (text as NSString).size(withAttributes: attrs)
        let pw = sz.width + 18, ph: CGFloat = 22
        let pr = CGRect(x: max(8, min(bounds.width - pw - 8, vr.midX - pw * 0.5)),
                        y: min(bounds.height - ph - 6, vr.maxY + 8),
                        width: pw, height: ph)
        let path = CGPath(roundedRect: pr, cornerWidth: 11, cornerHeight: 11, transform: nil)
        ctx.saveGState()
        ctx.setFillColor(color.withAlphaComponent(0.94).cgColor)
        ctx.addPath(path); ctx.fillPath()
        ctx.restoreGState()
        (text as NSString).draw(at: NSPoint(x: pr.minX + 9, y: pr.minY + (ph - sz.height) * 0.5), withAttributes: attrs)
    }

    private func drawSnapGuides(in ctx: CGContext, canvasRect cr: CGRect) {
        guard !snapLinesX.isEmpty || !snapLinesY.isEmpty else { return }
        ctx.saveGState()
        ctx.setStrokeColor(NSColor.systemTeal.withAlphaComponent(0.92).cgColor)
        ctx.setLineWidth(1.1)
        ctx.setLineDash(phase: 0, lengths: [4, 3])
        if CollagePasteboard.current.isLight { ctx.setShadow(offset: .zero, blur: 1.5, color: NSColor.black.withAlphaComponent(0.55).cgColor) }
        for nx in snapLinesX {
            let x = cr.minX + nx * cr.width
            ctx.move(to: CGPoint(x: x, y: cr.minY))
            ctx.addLine(to: CGPoint(x: x, y: cr.maxY))
        }
        for ny in snapLinesY {
            let y = cr.maxY - ny * cr.height
            ctx.move(to: CGPoint(x: cr.minX, y: y))
            ctx.addLine(to: CGPoint(x: cr.maxX, y: y))
        }
        ctx.strokePath()
        ctx.restoreGState()
    }

    /// 绘制 Figma 风格间距标注线与真实像素胶囊（等距吸附时亮粉红双线提示）
    /// 本帧选中覆盖层画出的缩放手柄中心（视图坐标），间距胶囊据此避让。
    private var overlayHandlePoints: [CGPoint] = []

    private func drawSpacingGuides(in ctx: CGContext, canvasRect cr: CGRect) {
        guard !spacingGuides.isEmpty else { return }
        let lineColor = NSColor(srgbRed: 1.0, green: 0.27, blue: 0.52, alpha: 0.96)
        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.monospacedDigitSystemFont(ofSize: 10, weight: .bold),
            .foregroundColor: NSColor.white,
        ]

        for g in spacingGuides {
            ctx.saveGState()
            ctx.setStrokeColor(lineColor.cgColor)
            ctx.setLineWidth(g.isEqualMatch ? 1.5 : 1.1)
            let p1: CGPoint
            let p2: CGPoint
            if g.isHorizontal {
                let y = cr.maxY - g.cross * cr.height
                p1 = CGPoint(x: cr.minX + g.start * cr.width, y: y)
                p2 = CGPoint(x: cr.minX + g.end * cr.width, y: y)
                ctx.move(to: p1); ctx.addLine(to: p2)
                // 两端短标尺
                ctx.move(to: CGPoint(x: p1.x, y: y - 4)); ctx.addLine(to: CGPoint(x: p1.x, y: y + 4))
                ctx.move(to: CGPoint(x: p2.x, y: y - 4)); ctx.addLine(to: CGPoint(x: p2.x, y: y + 4))
            } else {
                let x = cr.minX + g.cross * cr.width
                p1 = CGPoint(x: x, y: cr.maxY - g.start * cr.height)
                p2 = CGPoint(x: x, y: cr.maxY - g.end * cr.height)
                ctx.move(to: p1); ctx.addLine(to: p2)
                ctx.move(to: CGPoint(x: x - 4, y: p1.y)); ctx.addLine(to: CGPoint(x: x + 4, y: p1.y))
                ctx.move(to: CGPoint(x: x - 4, y: p2.y)); ctx.addLine(to: CGPoint(x: x + 4, y: p2.y))
            }
            ctx.strokePath()
            ctx.restoreGState()

            let label = g.label ?? "\(g.exportPixels) px"
            let sz = (label as NSString).size(withAttributes: attrs)
            let pw = sz.width + 10, ph: CGFloat = 16
            let mx = (p1.x + p2.x) * 0.5
            let my = (p1.y + p2.y) * 0.5
            var pr = CGRect(x: mx - pw * 0.5, y: my - ph * 0.5, width: pw, height: ph)
            // 胶囊与任一缩放手柄（半径 9.5 命中区 + 余量）相碰时，先垂直于标注线、再沿线方向挪开。
            func hitsHandle(_ r: CGRect) -> Bool {
                let zone = r.insetBy(dx: -12, dy: -12)
                return overlayHandlePoints.contains { zone.contains($0) }
            }
            if hitsHandle(pr) {
                var offsets: [CGPoint] = []
                if g.isHorizontal {
                    // 水平标注线：先上下挪，再沿线左右挪
                    for d in [ph + 6, -(ph + 6), 2 * ph + 10, -(2 * ph + 10)] { offsets.append(CGPoint(x: 0, y: d)) }
                    for d in [pw * 0.5 + 16, -(pw * 0.5 + 16)] { offsets.append(CGPoint(x: d, y: 0)) }
                } else {
                    // 垂直标注线：先左右挪，再沿线上下挪
                    for d in [pw * 0.5 + 12, -(pw * 0.5 + 12)] { offsets.append(CGPoint(x: d, y: 0)) }
                    for d in [ph + 10, -(ph + 10)] { offsets.append(CGPoint(x: 0, y: d)) }
                }
                for o in offsets {
                    let cand = pr.offsetBy(dx: o.x, dy: o.y)
                    if !hitsHandle(cand) && cand.minX >= 2 && cand.maxX <= bounds.width - 2 { pr = cand; break }
                }
            }
            let path = CGPath(roundedRect: pr, cornerWidth: 8, cornerHeight: 8, transform: nil)
            ctx.saveGState()
            ctx.setFillColor(lineColor.cgColor)
            ctx.addPath(path); ctx.fillPath()
            ctx.restoreGState()
            (label as NSString).draw(at: NSPoint(x: pr.minX + 5, y: pr.minY + (ph - sz.height) * 0.5), withAttributes: attrs)
        }
    }

    private func drawDropBadgeOverlay(in ctx: CGContext, viewRect vr: CGRect, label: String, color: NSColor) {
        ctx.saveGState()
        ctx.setFillColor(color.withAlphaComponent(0.18).cgColor)
        ctx.fill(vr)
        ctx.setStrokeColor(color.cgColor)
        ctx.setLineWidth(2.5)
        ctx.stroke(vr)
        ctx.restoreGState()

        let attrs: [NSAttributedString.Key: Any] = [
            .font: NSFont.systemFont(ofSize: 12, weight: .semibold),
            .foregroundColor: NSColor.white,
        ]
        let sz = (label as NSString).size(withAttributes: attrs)
        let pw = sz.width + 20, ph: CGFloat = 26
        let pr = CGRect(x: vr.midX - pw * 0.5, y: vr.midY - ph * 0.5, width: pw, height: ph)
        let path = CGPath(roundedRect: pr, cornerWidth: 13, cornerHeight: 13, transform: nil)
        ctx.saveGState()
        ctx.setFillColor(color.withAlphaComponent(0.94).cgColor)
        ctx.addPath(path); ctx.fillPath()
        ctx.restoreGState()
        (label as NSString).draw(at: NSPoint(x: pr.minX + 10, y: pr.minY + (ph - sz.height) * 0.5), withAttributes: attrs)
    }

    private func drawStripInsertLine(in ctx: CGContext, insertIndex: Int, itemRects: [CGRect], canvasRect cr: CGRect) {
        ctx.saveGState()
        ctx.setStrokeColor(NSColor.controlAccentColor.cgColor)
        ctx.setLineWidth(3.0)
        if state.stripDirection == .vertical {
            let yTop: CGFloat
            if itemRects.isEmpty { yTop = cr.height * 0.5 }
            else if insertIndex <= 0 { yTop = max(4, itemRects[0].minY - 2) }
            else if insertIndex >= itemRects.count { yTop = min(cr.height - 4, itemRects.last!.maxY + 2) }
            else { yTop = (itemRects[insertIndex - 1].maxY + itemRects[insertIndex].minY) * 0.5 }
            let vy = cr.maxY - yTop
            ctx.move(to: CGPoint(x: cr.minX + 8, y: vy))
            ctx.addLine(to: CGPoint(x: cr.maxX - 8, y: vy))
        } else {
            let xLeft: CGFloat
            if itemRects.isEmpty { xLeft = cr.width * 0.5 }
            else if insertIndex <= 0 { xLeft = max(4, itemRects[0].minX - 2) }
            else if insertIndex >= itemRects.count { xLeft = min(cr.width - 4, itemRects.last!.maxX + 2) }
            else { xLeft = (itemRects[insertIndex - 1].maxX + itemRects[insertIndex].minX) * 0.5 }
            let vx = cr.minX + xLeft
            ctx.move(to: CGPoint(x: vx, y: cr.minY + 8))
            ctx.addLine(to: CGPoint(x: vx, y: cr.maxY - 8))
        }
        ctx.strokePath()
        ctx.restoreGState()
    }

    // MARK: - 鼠标交互（框选 / 多选 / 组合 / InDesign 框图分离 / 空格拖画布）

    override func mouseMoved(with event: NSEvent) {
        if isSpaceHeld {
            NSCursor.openHand.set()
            return
        }
        let pt = convert(event.locationInWindow, from: nil)
        if rulersVisible {
            if topRulerRect.contains(pt) {
                if hoveredGuideID != nil { hoveredGuideID = nil; needsDisplay = true }
                NSCursor.resizeUpDown.set()
                return
            }
            if leftRulerRect.contains(pt) {
                if hoveredGuideID != nil { hoveredGuideID = nil; needsDisplay = true }
                NSCursor.resizeLeftRight.set()
                return
            }
            if rulerCornerRect.contains(pt) {
                if hoveredGuideID != nil { hoveredGuideID = nil; needsDisplay = true }
                NSCursor.pointingHand.set()
                return
            }
            let hitGuide = hitTestGuide(at: pt)
            if hitGuide?.id != hoveredGuideID {
                hoveredGuideID = hitGuide?.id
                needsDisplay = true
            }
            if let hitGuide {
                let cpt = viewToCanvasTopLeft(pt)
                let onHandle = (state.mode == .freeform && !isEditingContent && selectedUnionCanvasRect().flatMap { hitTestHandle(atCanvasPt: cpt, frameRect: $0) } != nil)
                if !onHandle {
                    (hitGuide.axis == .horizontal ? NSCursor.resizeUpDown : NSCursor.resizeLeftRight).set()
                    return
                }
            }
        }
        let cpt = viewToCanvasTopLeft(pt)
        let newHover = hitTestItemIndex(atCanvasPt: cpt)
        if newHover != hoveredIndex {
            hoveredIndex = newHover
            needsDisplay = true
        }
        updateCursor(atCanvasPt: cpt)
    }

    override func mouseExited(with event: NSEvent) {
        if hoveredIndex != nil || hoveredGuideID != nil {
            hoveredIndex = nil
            hoveredGuideID = nil
            needsDisplay = true
        }
        if !isSpaceHeld { NSCursor.arrow.set() }
    }

    private func updateCursor(atCanvasPt cpt: CGPoint) {
        if isSpaceHeld { NSCursor.openHand.set(); return }
        if let rc = currentRotationHandleCenter(),
           hypot(canvasRectInView.minX + cpt.x - rc.x, canvasRectInView.maxY - cpt.y - rc.y) <= 10 {
            NSCursor.crosshair.set()
            return
        }
        if state.mode == .freeform && !isEditingContent, let unionR = selectedUnionCanvasRect(),
           let h = hitTestHandle(atCanvasPt: cpt, frameRect: unionR) {
            switch h {
            case .left, .right: NSCursor.resizeLeftRight.set()
            case .top, .bottom: NSCursor.resizeUpDown.set()
            default: NSCursor.crosshair.set()
            }
            return
        }
        let rects = currentItemRectsInCanvas()
        if let sel = selectedIndex, sel < rects.count {
            let r = rects[sel]
            let canCrop = state.mode == .template || (state.mode == .strip && isEditingContent) || (state.mode == .freeform && state.freeformItems[sel].isPhotoItem &&
                (isEditingContent || isOnPaper(state.freeformItems[sel])))
            if canCrop, isEditingContent || isInsideContentGrabber(canvasPt: cpt, frameRect: r) {
                NSCursor.openHand.set()
                return
            }
        }
        NSCursor.arrow.set()
    }

    // 切回窗口的第一次 Ctrl 点选也要立即生效。
    override func acceptsFirstMouse(for event: NSEvent?) -> Bool {
        if let event, event.type == .leftMouseDown, event.modifierFlags.contains(.control) { return true }
        return super.acceptsFirstMouse(for: event)
    }

    override func mouseDown(with event: NSEvent) {
        window?.makeFirstResponder(self)
        if isPreviewingFinal { isPreviewingFinal = false; return }
        let pt = convert(event.locationInWindow, from: nil)
        let cpt = viewToCanvasTopLeft(pt)

        // ⌥⌘ 点按模板页的图层：在此页解除锁定。只在点的位置没有页面自己的图层时生效。
        if event.modifierFlags.intersection([.command, .option, .shift, .control]) == [.command, .option],
           state.masterLayer != nil, state.mode == .freeform, let handler = masterOverrideHandler,
           hitTestItemIndex(atCanvasPt: cpt, includeLocked: true) == nil, handler(normalizedCanvasPoint(pt)) {
            return
        }

        snapLinesX = []
        snapLinesY = []
        spacingGuides = []
        hoverSwapTarget = nil
        hoverStripInsert = nil

        // 0. 按住空格拖动 = 平移整个画布（P1 #5）
        if isSpaceHeld {
            dragOp = .panCanvas(startViewPt: pt, startPan: canvasPan)
            NSCursor.closedHand.set()
            return
        }

        // 0.1 从顶部或左侧标尺拖出新参考线
        if rulersVisible {
            if topRulerRect.contains(pt) {
                stateBeforeDrag = state
                let g = guidePosition(for: .horizontal, viewPt: pt,
                                      shiftHeld: event.modifierFlags.contains(.shift),
                                      optionHeld: event.modifierFlags.contains(.option))
                dragOp = .dragGuide(id: UUID(), axis: .horizontal, position: g.norm, isNew: true, willDelete: g.willDelete, cursorPt: pt)
                NSCursor.resizeUpDown.set()
                needsDisplay = true
                return
            }
            if leftRulerRect.contains(pt) {
                stateBeforeDrag = state
                let g = guidePosition(for: .vertical, viewPt: pt,
                                      shiftHeld: event.modifierFlags.contains(.shift),
                                      optionHeld: event.modifierFlags.contains(.option))
                dragOp = .dragGuide(id: UUID(), axis: .vertical, position: g.norm, isNew: true, willDelete: g.willDelete, cursorPt: pt)
                NSCursor.resizeLeftRight.set()
                needsDisplay = true
                return
            }
            if rulerCornerRect.contains(pt) {
                if !state.customGuides.isEmpty { ctxClearAllGuides(nil) }
                return
            }
        }

        // 0.2 按住 Option (Alt) + 左键在空白画布拖动 = 以画布中心点连续放大 / 缩小
        if event.modifierFlags.contains(.option), hitTestItemIndex(atCanvasPt: cpt, includeLocked: true) == nil {
            let cr = canvasRectInView
            let center = NSPoint(x: cr.midX, y: cr.midY)
            dragOp = .zoomCanvas(startViewPt: pt, startZoom: canvasZoom, centerInView: center)
            NSCursor.resizeLeftRight.set()
            return
        }

        let rects = currentItemRectsInCanvas()
        let toggleSelection = !event.modifierFlags.intersection([.shift, .command, .control]).isEmpty
        let optDown = event.modifierFlags.contains(.option)

        // 0.5 旋转手柄（选框上方的小圆）：单选转自己，多选与组合绕整体中心转。
        if let rc = currentRotationHandleCenter(), hypot(pt.x - rc.x, pt.y - rc.y) <= 10,
           let u = selectedUnionCanvasRect() {
            stateBeforeDrag = state
            let vr = canvasTopLeftToView(u)
            let idxs = freeformSelectedIndices
            let startRot: CGFloat? = idxs.count == 1 ? state.freeformItems[idxs[0]].rotationDegrees : nil
            dragOp = .rotateSelection(itemIDs: selectedIDs, center: CGPoint(x: vr.midX, y: vr.midY),
                                      startAngle: clockwiseAngle(of: pt, around: CGPoint(x: vr.midX, y: vr.midY)),
                                      startRotation: startRot)
            rotateReadout = nil
            NSCursor.crosshair.set()
            return
        }

        // 1. 自由拼模式下先命中选中框（单选 / 组合 / 多选整体框）的 8 方向缩放手柄（全部以 UUID 定位，绝不因 z 序变化写错相框！）
        if state.mode == .freeform, !isEditingContent, let unionR = selectedUnionCanvasRect(),
           let handle = hitTestHandle(atCanvasPt: cpt, frameRect: unionR) {
            stateBeforeDrag = state
            let selItems = state.freeformItems.filter { selectedIDs.contains($0.id) }
            if selItems.count == 1, let item = selItems.first {
                let locked = item.aspectLock.ratio(imageAspect: item.imageAspect)
                dragOp = .resizeSingle(itemID: item.id, handle: handle, startCanvasPt: cpt, startFrame: item.frame, lockedRatio: locked)
            } else if selItems.count > 1, let startUnion = selectedUnionNormRect() {
                let ids = Set(selItems.map(\.id))
                var startFrames: [UUID: CGRect] = [:]
                for it in selItems { startFrames[it.id] = it.frame }
                let wholeGids = fullySelectedGroupIDs(for: ids)
                var startGBounds: [UUID: CGRect] = [:]
                for g in state.freeformGroups where wholeGids.contains(g.id) {
                    if let b = g.layoutMeta?.bounds { startGBounds[g.id] = b }
                }
                dragOp = .resizeMulti(itemIDs: ids, wholeGroupIDs: wholeGids, handle: handle,
                                      startCanvasPt: cpt, startUnion: startUnion,
                                      startFrames: startFrames, startGroupBounds: startGBounds)
            }
            return
        }

        // 1.2 命中已有自定义参考线 → 直接拖动调整位置或拖回标尺删除
        if rulersVisible, let guide = hitTestGuide(at: pt) {
            stateBeforeDrag = state
            hoveredGuideID = guide.id
            dragOp = .dragGuide(id: guide.id, axis: guide.axis, position: guide.position, isNew: false, willDelete: false, cursorPt: pt)
            (guide.axis == .horizontal ? NSCursor.resizeUpDown : NSCursor.resizeLeftRight).set()
            needsDisplay = true
            return
        }

        let hit = hitTestItemIndex(atCanvasPt: cpt)

        // 2. 点在空白区域：自由拼模式下默认启动「框选（Marquee）」；其他模式取消选中
        guard let hit else {
            if state.mode == .freeform {
                isEditingContent = false
                if editingGroupID != nil { editingGroupID = nil }
                let baseSel = toggleSelection ? selectedIDs : Set<UUID>()
                if !toggleSelection {
                    selectedIDs = []
                    notifySelection()
                }
                dragOp = .marquee(startViewPt: pt, currentViewPt: pt, baseSelection: baseSel)
            } else {
                selectedIndex = nil
                isEditingContent = false
                notifySelection()
                dragOp = .none
            }
            return
        }

        // 3. 自由拼下若在组合编辑态内但点击了组合外部的另一张图，自动退出组合编辑态
        if state.mode == .freeform, editingGroupID != nil, !state.groupChain(of: state.freeformItems[hit]).contains(editingGroupID!) {
            editingGroupID = editingLevel(toReach: state.freeformItems[hit])
        }

        // 4. 双击逻辑（Figma / InDesign 逐层穿透）：
        //    - 组合外双击组合 → 进入组合内部编辑（选中点击的那张成员照片）
        //    - 单图或组合内部双击成员 → 进入/退出「框内构图态」
        //    - 空模板格双击 → 弹出选图面板
        if event.clickCount == 2 && !(state.mode == .freeform && toggleSelection) {
            if state.mode == .template {
                selectedIndex = hit
                notifySelection()
                if hit >= state.templateItems.count || state.templateItems[hit] == nil {
                    delegate?.canvasDidRequestAddPhoto(forCell: hit)
                } else {
                    isEditingContent.toggle()
                }
            } else if state.mode == .strip {
                selectedIndex = hit
                isEditingContent.toggle()
                notifySelection()
            } else if state.mode == .freeform {
                let item = state.freeformItems[hit]
                if let gid = state.unitGroupID(of: item, editing: editingGroupID) {
                    // 逐层进入：落在当前层的子组合上就再进一层，选中新一层里被点中的整体。
                    editingGroupID = gid
                    selectedIDs = state.unitSelection(forItemAt: hit, editing: gid)
                    isEditingContent = false
                    notifySelection()
                } else {
                    selectedIDs = [item.id]
                    notifySelection()
                    if item.textLayer != nil {
                        isEditingContent = false
                        delegate?.canvasEditText(item.id)
                    } else if item.isShapeOnly {
                        isEditingContent = false
                    } else {
                        isEditingContent.toggle()
                    }
                }
            }
            dragOp = .none
            return
        }

        // 5. 单击选中逻辑（含 ⇧/⌘/⌃ 追加/取消多选）
        stateBeforeDrag = state
        switch state.mode {
        case .template:
            if selectedIndex != hit {
                selectedIndex = hit
                isEditingContent = false
                notifySelection()
            }
            guard hit < state.templateItems.count, let item = state.templateItems[hit] else {
                dragOp = .none; return
            }
            if event.modifierFlags.contains(.command) {
                dragOp = .swapTemplateCell(fromIndex: hit, currentCanvasPt: cpt)
            } else {
                let r = rects[hit]
                let imgSize = CGSize(width: max(1, item.displayImageAspect * 1000), height: 1000)
                checkTightFitHintIfNeeded(imageSize: imgSize, in: r, item: item)
                dragOp = .panContent(index: hit, startCanvasPt: cpt, startOffset: item.contentOffset, frameRect: r, imageSize: imgSize)
                NSCursor.closedHand.set()
            }

        case .freeform:
            let item = state.freeformItems[hit]
            let groupOrItemIDs = expandedSelectionIDs(forIndex: hit)

            // 只按 ⇧：追加/取消选择，同时允许接着拖动（按住 ⇧ 拖动锁定横向或纵向）。
            // 取消选择推迟到松开鼠标，且没有拖动时才生效，这样已选中的图可以直接 ⇧ 拖。
            let shiftOnly = event.modifierFlags.intersection([.shift, .command, .control]) == .shift
            pendingShiftDeselect = nil
            if toggleSelection {
                // ⇧ / ⌘ / ⌃ 追加或取消选择
                isEditingContent = false
                if groupOrItemIDs.isSubset(of: selectedIDs) {
                    if shiftOnly {
                        pendingShiftDeselect = groupOrItemIDs
                    } else {
                        selectedIDs.subtract(groupOrItemIDs)
                        notifySelection()
                    }
                } else {
                    selectedIDs.formUnion(groupOrItemIDs)
                    notifySelection()
                }
                if !shiftOnly {
                    dragOp = .none
                    return
                }
            }

            // 如果点击的不是已选集合中的一项，则替换为选中该项/整组
            if !toggleSelection, !selectedIDs.contains(item.id) {
                selectedIDs = groupOrItemIDs
                isEditingContent = false
                notifySelection()
            }

            let selIndices = freeformSelectedIndices
            let r = rects[hit]

            // ⌥ + 点击 / 拖动自由画布上的元素（照片 / 文字 / 形状 / 组合）：立即原地复制一份并随鼠标拖出；
            // 若仅 ⌥ + 单击未拖动，则在松开鼠标时自动微移 (+2.5%, +2.5%) 让副本清晰可见。
            if optDown && !toggleSelection && !isEditingContent && !item.isLocked {
                let (duplicatedState, newIDs, newWholeGids) = cloneSelectedItemsForOptionDuplicate(in: state, selectedIDs: selectedIDs)
                if !newIDs.isEmpty {
                    state = duplicatedState
                    selectedIDs = newIDs
                    optionDuplicatedDuringDrag = true
                    optionDuplicateMoved = false
                    notifySelection()
                    delegate?.canvasDidPreviewState(duplicatedState)
                    if let startUnion = selectedUnionNormRect() {
                        let selItems = state.freeformItems.filter { newIDs.contains($0.id) }
                        var startFrames: [UUID: CGRect] = [:]
                        for it in selItems { startFrames[it.id] = it.frame }
                        var startGBounds: [UUID: CGRect] = [:]
                        for g in state.freeformGroups where newWholeGids.contains(g.id) {
                            if let b = g.layoutMeta?.bounds { startGBounds[g.id] = b }
                        }
                        dragOp = .moveSelection(itemIDs: newIDs, wholeGroupIDs: newWholeGids, startCanvasPt: cpt,
                                                startFrames: startFrames, startGroupBounds: startGBounds, startUnion: startUnion)
                        NSCursor.dragCopy.set()
                        return
                    }
                }
            }

            // 单选且处于框内构图态 / 点击中心甜甜圈 → 平移框内照片！
            // 拖纸外照片时中心也能抓住，双击仍可调整框内构图。
            if !toggleSelection, item.isPhotoItem, selIndices.count == 1, let only = selIndices.first,
               (isEditingContent || (isOnPaper(item) && isInsideContentGrabber(canvasPt: cpt, frameRect: r))) {
                let targetItem = state.freeformItems[only]
                let imgSize = CGSize(width: max(1, targetItem.imageAspect * 1000), height: 1000)
                checkTightFitHintIfNeeded(imageSize: imgSize, in: r, item: targetItem)
                dragOp = .panContent(index: only, startCanvasPt: cpt, startOffset: targetItem.contentOffset,
                                     frameRect: r, imageSize: imgSize)
                NSCursor.closedHand.set()
            } else if let startUnion = selectedUnionNormRect() {
                // 整体移动单个相框 / 整个组合 / 多个选中相框（全部按 UUID 索引，免疫 z 序变化）
                let selItems = state.freeformItems.filter { selectedIDs.contains($0.id) }
                let ids = Set(selItems.map(\.id))
                var startFrames: [UUID: CGRect] = [:]
                for it in selItems { startFrames[it.id] = it.frame }
                let wholeGids = fullySelectedGroupIDs(for: ids)
                var startGBounds: [UUID: CGRect] = [:]
                for g in state.freeformGroups where wholeGids.contains(g.id) {
                    if let b = g.layoutMeta?.bounds { startGBounds[g.id] = b }
                }
                dragOp = .moveSelection(itemIDs: ids, wholeGroupIDs: wholeGids, startCanvasPt: cpt,
                                        startFrames: startFrames, startGroupBounds: startGBounds, startUnion: startUnion)
                NSCursor.closedHand.set()
            }

        case .strip:
            selectedIndex = hit
            notifySelection()
            if isEditingContent || optDown {
                let item = state.stripItems[hit]
                let size = CGSize(width: max(1, item.displayImageAspect * 1000), height: 1000)
                checkTightFitHintIfNeeded(imageSize: size, in: rects[hit], item: item)
                dragOp = .panContent(index: hit, startCanvasPt: cpt, startOffset: item.contentOffset, frameRect: rects[hit], imageSize: size)
            } else {
                dragOp = .reorderStrip(fromIndex: hit, currentCanvasPt: cpt)
            }
            NSCursor.closedHand.set()
        }
    }

    /// 在组合内部编辑时只动了一部分成员：这些成员所在的网格组合不再是规整网格，解除固定网格。
    private func clearPartialGridMeta(in doc: inout CollageDocumentState, movedIDs: Set<UUID>, wholeGroupIDs: Set<UUID>) {
        guard editingGroupID != nil else { return }
        let leafGroups = Set(doc.freeformItems.filter { movedIDs.contains($0.id) }.compactMap(\.groupID))
        for gid in leafGroups.subtracting(wholeGroupIDs) {
            if let gi = doc.freeformGroups.firstIndex(where: { $0.id == gid }) { doc.freeformGroups[gi].layoutMeta = nil }
        }
    }

    private func checkTightFitHintIfNeeded(imageSize: CGSize, in frameRect: CGRect, item: CollageItem) {
        let pl = CollageCropMath.placement(imageSize: imageSize, in: frameRect, fitMode: item.fitMode,
                                           contentScale: item.contentScale, contentOffset: item.contentOffset)
        if !pl.canPan {
            tightFitWarningUntil = Date().addingTimeInterval(2.4)
            delegate?.canvasDidRequestToast(L10n.t("collage.crop.zoomFirst", "照片已贴合相框，请先放大照片再调整位置"))
            needsDisplay = true
        }
    }

    override func mouseDragged(with event: NSEvent) {
        let pt = convert(event.locationInWindow, from: nil)
        let cpt = viewToCanvasTopLeft(pt)
        let cr = canvasRectInView

        switch dragOp {
        case .none:
            return

        case .panCanvas(let startPt, let startPan):
            canvasPan = CGPoint(x: startPan.x + (pt.x - startPt.x),
                                y: startPan.y + (pt.y - startPt.y))
            constrainStripPan()
            needsLayout = true
            needsDisplay = true

        case .dragGuide(let id, let axis, _, let isNew, _, _):
            let g = guidePosition(for: axis, viewPt: pt,
                                  shiftHeld: event.modifierFlags.contains(.shift),
                                  optionHeld: event.modifierFlags.contains(.option))
            dragOp = .dragGuide(id: id, axis: axis, position: g.norm, isNew: isNew, willDelete: g.willDelete, cursorPt: pt)
            needsDisplay = true

        case .zoomCanvas(let startPt, let startZoom, let center):
            let delta = (pt.x - startPt.x) - (pt.y - startPt.y)
            let target = startZoom * exp(delta / 180.0)
            setCanvasZoom(target, anchorInView: center)

        case .marquee(let startPt, _, let baseSel):
            dragOp = .marquee(startViewPt: startPt, currentViewPt: pt, baseSelection: baseSel)
            let mr = CGRect(x: min(startPt.x, pt.x), y: min(startPt.y, pt.y),
                            width: abs(pt.x - startPt.x), height: abs(pt.y - startPt.y))
            let rects = visualItemRectsInCanvas()
            var hitIDs = baseSel
            for (i, r) in rects.enumerated() where i < state.freeformItems.count {
                if canvasTopLeftToView(r).intersects(mr) {
                    hitIDs.formUnion(expandedSelectionIDs(forIndex: i))
                }
            }
            if hitIDs != selectedIDs {
                selectedIDs = hitIDs
                notifySelection()
            }
            needsDisplay = true

        case .moveSelection(let itemIDs, let wholeGids, let startPt, let startFrames, let startGBounds, let startUnion):
            var dxNorm = (cpt.x - startPt.x) / max(1, cr.width)
            var dyNorm = (cpt.y - startPt.y) / max(1, cr.height)
            if optionDuplicatedDuringDrag && hypot(dxNorm * cr.width, dyNorm * cr.height) > 3 {
                optionDuplicateMoved = true
            }
            // ⇧ 点选取消选择时，轻微抖动不算拖动。
            if pendingShiftDeselect != nil {
                guard hypot(dxNorm * cr.width, dyNorm * cr.height) > 3 else { return }
                pendingShiftDeselect = nil
            }
            // ⇧ 拖动：锁定横向或纵向，取位移较大的那个轴，随鼠标实时切换。
            let axisLock: MoveAxis? = event.modifierFlags.contains(.shift)
                ? (abs(dxNorm * cr.width) >= abs(dyNorm * cr.height) ? .horizontal : .vertical) : nil
            if axisLock == .horizontal { dyNorm = 0 } else if axisLock == .vertical { dxNorm = 0 }

            var movedUnion = CGRect(x: startUnion.minX + dxNorm, y: startUnion.minY + dyNorm,
                                    width: startUnion.width, height: startUnion.height)
            // 允许暂放在纸外，只要视口中还能抓住一角。
            let gripX = min(24 / cr.width, movedUnion.width / 2)
            let gripY = min(24 / cr.height, movedUnion.height / 2)
            let clampedX = max(-cr.minX / cr.width - movedUnion.width + gripX,
                               min((bounds.width - cr.minX) / cr.width - gripX, movedUnion.origin.x))
            let clampedY = max((cr.maxY - bounds.height) / cr.height - movedUnion.height + gripY,
                               min(cr.maxY / cr.height - gripY, movedUnion.origin.y))
            // 锁定的那根轴不参与纸外钳制，保证严格走直线。
            if axisLock != .vertical { dxNorm += (clampedX - movedUnion.origin.x) }
            if axisLock != .horizontal { dyNorm += (clampedY - movedUnion.origin.y) }
            movedUnion.origin = CGPoint(x: axisLock == .vertical ? startUnion.minX : clampedX,
                                        y: axisLock == .horizontal ? startUnion.minY : clampedY)

            if !event.modifierFlags.contains(.command) {
                let snapped = applyMagneticAndEqualSpacingSnap(
                    unionRect: movedUnion,
                    excludingIDs: itemIDs,
                    canvasSize: cr.size,
                    freeAxis: axisLock
                )
                dxNorm += (snapped.origin.x - movedUnion.origin.x)
                dyNorm += (snapped.origin.y - movedUnion.origin.y)
            } else {
                snapLinesX = []
                snapLinesY = []
                spacingGuides = []
            }

            var next = state
            for i in next.freeformItems.indices {
                let id = next.freeformItems[i].id
                guard itemIDs.contains(id), let sf = startFrames[id] else { continue }
                next.freeformItems[i].frame = CGRect(x: sf.minX + dxNorm, y: sf.minY + dyNorm,
                                                     width: sf.width, height: sf.height)
            }
            for gid in wholeGids {
                if let gIdx = next.freeformGroups.firstIndex(where: { $0.id == gid }), let sb = startGBounds[gid] {
                    next.freeformGroups[gIdx].layoutMeta?.bounds = CGRect(x: sb.minX + dxNorm, y: sb.minY + dyNorm,
                                                                          width: sb.width, height: sb.height)
                }
            }
            // 仅当在组合内部移动「部分」成员时才解除固定网格锁定；若已全选组内全部成员（wholeGids 包含 egid），视为整体移动并保留固定间距！
            clearPartialGridMeta(in: &next, movedIDs: itemIDs, wholeGroupIDs: wholeGids)
            state = next
            delegate?.canvasDidPreviewState(next)

        case .resizeSingle(let itemID, let handle, let startPt, let startFrame, let lockedRatio):
            guard let idx = state.freeformItems.firstIndex(where: { $0.id == itemID }) else { return }
            let dxNorm = (cpt.x - startPt.x) / max(1, cr.width)
            let dyNorm = (cpt.y - startPt.y) / max(1, cr.height)
            let canvasAR = cr.width / max(1, cr.height)
            var next = stateBeforeDrag ?? state
            // 旋转过的相框：手柄在旋转后的外框上，按外框等比缩放，相框自身同比例变化、中心跟随外框中心。
            if abs(next.freeformItems[idx].rotationDegrees) > 0.05 {
                var probe = next.freeformItems[idx]
                probe.frame = startFrame
                let sv = next.visualFrame(of: probe)
                let centered = event.modifierFlags.contains(.option)
                let nv = resizeToPaper(start: sv, handle: handle, event: event,
                                       rect: computeResizedFrame(start: sv, handle: handle, dx: dxNorm, dy: dyNorm,
                                                                 lockedRatio: sv.width * canvasAR / max(0.001, sv.height),
                                                                 canvasAspect: canvasAR, centered: centered),
                                       proportional: true, excluding: [itemID])
                let k = nv.width / max(0.0001, sv.width)
                let w = startFrame.width * k, h = startFrame.height * k
                next.freeformItems[idx].frame = CGRect(x: nv.midX - w / 2, y: nv.midY - h / 2, width: w, height: h)
                clearPartialGridMeta(in: &next, movedIDs: [itemID], wholeGroupIDs: [])
                state = next
                delegate?.canvasDidPreviewState(next)
                return
            }
            // 文字框的左右边柄改的是换行宽度，文字大小不变。
            // 竖排的上下边柄改的是列高；弧形没有换行，边柄按普通缩放处理。
            if let layer = next.freeformItems[idx].textLayer, !layer.isArc,
               layer.vertical ? (handle == .top || handle == .bottom) : (handle == .left || handle == .right),
               !event.modifierFlags.contains(.option),
               let reflow = layer.vertical
                ? CollageTextReflow.heightDrag(layer: layer, startFrame: startFrame, fromTop: handle == .top,
                                               dy: dyNorm, canvasPx: CollageRenderer.canvasPixelSize(for: next))
                : CollageTextReflow.widthDrag(layer: layer, startFrame: startFrame, fromLeft: handle == .left,
                                              dx: dxNorm, canvasPx: CollageRenderer.canvasPixelSize(for: next)) {
                next.freeformItems[idx].textLayer = reflow.layer
                next.freeformItems[idx].frame = reflow.frame
                next.freeformItems[idx].imageAspect = reflow.aspect
                state = next
                delegate?.canvasDidPreviewState(next)
                return
            }
            let stretch = next.freeformItems[idx].textLayer == nil && !event.modifierFlags.intersection([.shift, .control]).isEmpty
            let centered = event.modifierFlags.contains(.option)
            let lock = centered ? startFrame.width * canvasAR / max(0.001, startFrame.height) : lockedRatio
            let nf = resizeToPaper(start: startFrame, handle: handle, event: event, rect: computeResizedFrame(start: startFrame, handle: handle, dx: dxNorm, dy: dyNorm,
                                         lockedRatio: stretch ? nil : lock, canvasAspect: canvasAR, centered: centered), proportional: !stretch && lock != nil,
                                excluding: [itemID])
            next.freeformItems[idx].frame = nf
            if stretch && nf != startFrame { next.freeformItems[idx].aspectLock = .free }
            clearPartialGridMeta(in: &next, movedIDs: [itemID], wholeGroupIDs: [])
            state = next
            delegate?.canvasDidPreviewState(next)

        case .resizeMulti(let itemIDs, let wholeGids, let handle, let startPt, let startUnion, let startFrames, let startGBounds):
            let dxNorm = (cpt.x - startPt.x) / max(1, cr.width)
            let dyNorm = (cpt.y - startPt.y) / max(1, cr.height)
            let canvasAR = cr.width / max(1, cr.height)
            // 多选/组合默认等比，按住 ⇧ 或 Ctrl 自由拉伸，⌥ 以选区中心为锚点。
            let unionAR = (startUnion.width * canvasAR) / max(0.001, startUnion.height)
            let stretch = !event.modifierFlags.intersection([.shift, .control]).isEmpty
            let lock: CGFloat? = stretch ? nil : unionAR
            let newUnion = resizeToPaper(start: startUnion, handle: handle, event: event, rect: computeResizedFrame(start: startUnion, handle: handle, dx: dxNorm, dy: dyNorm,
                                               lockedRatio: lock, canvasAspect: canvasAR,
                                               centered: event.modifierFlags.contains(.option)), proportional: !stretch,
                                      excluding: itemIDs)
            let sx = newUnion.width / max(0.001, startUnion.width)
            let sy = newUnion.height / max(0.001, startUnion.height)

            // Shift can be pressed and released during one gesture. Always
            // start from the original lock and the geometry at mouse-down.
            var next = stateBeforeDrag ?? state
            let exportPx = CollageRenderer.canvasPixelSize(for: next)
            var reflowedGroups = Set<UUID>()
            // 仅对「完整选中且未处于内部编辑态」的参数化组合按原真实像素间距重排（bringToFront=false 绝不改 z 序！）
            for gid in wholeGids {
                if let gIdx = next.freeformGroups.firstIndex(where: { $0.id == gid }),
                   var sb = startGBounds[gid],
                   let meta = next.freeformGroups[gIdx].layoutMeta {
                    let memberIDs = next.freeformItems.filter { $0.groupID == gid }.map(\.id)
                    if stretch, meta.cellAspect != nil, meta.kind.spec.count == memberIDs.count {
                        // Release from the visible grid, not its letterboxed
                        // layout area. Otherwise the untouched axis jumps.
                        sb = memberIDs.compactMap { startFrames[$0] }.reduce(CGRect.null) { $0.union($1) }
                    }
                    let rx = (sb.minX - startUnion.minX) * sx + newUnion.minX
                    let ry = (sb.minY - startUnion.minY) * sy + newUnion.minY
                    let newBounds = CGRect(x: rx, y: ry, width: sb.width * sx, height: sb.height * sy)
                    let res = CollageTemplates.applyLocalTemplate(
                        kind: meta.kind,
                        to: memberIDs,
                        in: next,
                        canvasSize: exportPx,
                        spacingH: meta.spacingH,
                        spacingV: meta.spacingV,
                        explicitBounds: newBounds,
                        existingGroupID: gid,
                        bringToFront: false,
                        cellAspect: stretch ? .free : nil
                    )
                    next = res.newState
                    reflowedGroups.insert(gid)
                }
            }
            // 其余选中项严格按 UUID 查找写回（组内部分选中时只缩放被选中的成员，未选成员与未选组合 100% 纹丝不动！）
            for i in next.freeformItems.indices {
                let id = next.freeformItems[i].id
                guard itemIDs.contains(id), let sf = startFrames[id] else { continue }
                if let g = next.freeformItems[i].groupID, reflowedGroups.contains(g) { continue }
                let rx = (sf.minX - startUnion.minX) * sx + newUnion.minX
                let ry = (sf.minY - startUnion.minY) * sy + newUnion.minY
                next.freeformItems[i].frame = CGRect(x: rx, y: ry, width: sf.width * sx, height: sf.height * sy)
                if stretch && abs(sx - sy) > 0.000001 && next.freeformItems[i].textLayer == nil {
                    next.freeformItems[i].aspectLock = .free
                }
            }
            // 仅当在组合内部只选中「部分」成员并缩放时才清除固定网格锁定；组内全选整组缩放已按原真实像素间距重排并完整保留 layoutMeta！
            clearPartialGridMeta(in: &next, movedIDs: itemIDs, wholeGroupIDs: wholeGids)
            state = next
            delegate?.canvasDidPreviewState(next)

        case .rotateSelection(let ids, let center, let startAngle, let startRotation):
            var d = CollageRotation.normalized(clockwiseAngle(of: pt, around: center) - startAngle)
            let shift = event.modifierFlags.contains(.shift)
            if let r0 = startRotation {
                var target = CollageRotation.normalized(r0 + d)
                target = shift ? CollageRotation.snap15(target) : CollageRotation.detent(target, tolerance: 2)
                d = target - r0
                rotateReadout = String(format: "%.0f°", Double(target))
            } else {
                if shift { d = CollageRotation.snap15(d) }
                rotateReadout = String(format: "%+.0f°", Double(d))
            }
            let next = (stateBeforeDrag ?? state).rotatingFreeform(ids: ids, by: d)
            state = next
            delegate?.canvasDidPreviewState(next)
            needsDisplay = true

        case .panContent(let idx, let startPt, let startOffset, let frameRect, let imgSize):
            if state.mode == .template && !isEditingContent && !frameRect.insetBy(dx: -18, dy: -18).contains(cpt),
               let other = hitTestItemIndex(atCanvasPt: cpt), other != idx {
                if let orig = stateBeforeDrag { state = orig }
                dragOp = .swapTemplateCell(fromIndex: idx, currentCanvasPt: cpt)
                hoverSwapTarget = other
                needsDisplay = true
                return
            }

            var delta = CGPoint(x: cpt.x - startPt.x, y: cpt.y - startPt.y)
            if state.mode == .freeform, idx < state.freeformItems.count, abs(state.freeformItems[idx].rotationDegrees) > 0.05 {
                // 旋转后的相框里，鼠标位移要换算回相框自己的方向。
                let a = state.freeformItems[idx].rotationDegrees * .pi / 180
                delta = CGPoint(x: delta.x * cos(a) + delta.y * sin(a), y: -delta.x * sin(a) + delta.y * cos(a))
            }
            var next = state
            if state.mode == .template, idx < next.templateItems.count, var item = next.templateItems[idx] {
                item.contentOffset = CollageCropMath.pannedOffset(
                    current: startOffset, delta: delta, imageSize: imgSize,
                    in: frameRect, fitMode: item.fitMode, contentScale: item.contentScale
                )
                next.templateItems[idx] = item
            } else if state.mode == .strip, next.stripItems.indices.contains(idx) {
                let item = next.stripItems[idx]
                next.stripItems[idx].contentOffset = CollageCropMath.pannedOffset(
                    current: startOffset, delta: delta, imageSize: imgSize, in: frameRect, fitMode: item.fitMode, contentScale: item.contentScale)
            } else if state.mode == .freeform, idx < next.freeformItems.count {
                let item = next.freeformItems[idx]
                next.freeformItems[idx].contentOffset = CollageCropMath.pannedOffset(
                    current: startOffset, delta: delta, imageSize: imgSize,
                    in: frameRect, fitMode: item.fitMode, contentScale: item.contentScale
                )
            }
            state = next
            delegate?.canvasDidPreviewState(next)

        case .swapTemplateCell(let fromIdx, _):
            dragOp = .swapTemplateCell(fromIndex: fromIdx, currentCanvasPt: cpt)
            if let hit = hitTestItemIndex(atCanvasPt: cpt), hit != fromIdx {
                hoverSwapTarget = hit
            } else {
                hoverSwapTarget = nil
            }
            needsDisplay = true

        case .reorderStrip(let fromIdx, _):
            dragOp = .reorderStrip(fromIndex: fromIdx, currentCanvasPt: cpt)
            hoverStripInsert = stripInsertIndex(forCanvasPt: cpt)
            needsDisplay = true
        }
    }

    override func mouseUp(with event: NSEvent) {
        NSCursor.arrow.set()
        let before = stateBeforeDrag
        defer {
            pendingShiftDeselect = nil
            optionDuplicatedDuringDrag = false
            optionDuplicateMoved = false
            dragOp = .none
            stateBeforeDrag = nil
            snapLinesX = []
            snapLinesY = []
            spacingGuides = []
            hoverSwapTarget = nil
            hoverStripInsert = nil
            needsDisplay = true
        }

        switch dragOp {
        case .none, .panCanvas, .zoomCanvas, .marquee:
            return
        case .dragGuide(let id, let axis, let pos, let isNew, let willDelete, _):
            guard let b = before else { return }
            var list = state.customGuides
            if willDelete {
                if !isNew {
                    list.removeAll { $0.id == id }
                    state.guides = list.isEmpty ? nil : list
                    delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.guides.delete", "删除参考线"))
                }
            } else {
                if let idx = list.firstIndex(where: { $0.id == id }) {
                    list[idx].position = pos
                } else {
                    list.append(CollageGuide(id: id, axis: axis, position: pos))
                }
                state.guides = list
                if b != state {
                    delegate?.canvasDidCommitState(from: b, to: state,
                                                   actionName: isNew ? L10n.t("collage.guides.add", "添加参考线")
                                                                     : L10n.t("collage.guides.move", "移动参考线"))
                }
            }
        case .moveSelection(let itemIDs, let wholeGids, _, _, _, _):
            if let ids = pendingShiftDeselect {
                selectedIDs.subtract(ids)
                notifySelection()
            }
            pendingShiftDeselect = nil
            if optionDuplicatedDuringDrag {
                // 纯 ⌥ + 单击（未拖出明显距离）：自动向右下方微移 2.5%，让用户一眼看到复制出来的副本
                if !optionDuplicateMoved {
                    var next = state
                    let nudgeX: CGFloat = 0.025
                    let nudgeY: CGFloat = 0.025
                    for i in next.freeformItems.indices where itemIDs.contains(next.freeformItems[i].id) {
                        var f = next.freeformItems[i].frame
                        f.origin.x = min(0.98 - min(0.2, f.width), f.origin.x + nudgeX)
                        f.origin.y = min(0.98 - min(0.2, f.height), f.origin.y + nudgeY)
                        next.freeformItems[i].frame = f
                    }
                    for gid in wholeGids {
                        if let gIdx = next.freeformGroups.firstIndex(where: { $0.id == gid }),
                           var b = next.freeformGroups[gIdx].layoutMeta?.bounds {
                            b.origin.x += nudgeX
                            b.origin.y += nudgeY
                            next.freeformGroups[gIdx].layoutMeta?.bounds = b
                        }
                    }
                    state = next
                }
                if let b = before, b != state {
                    delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.undo.optionDup", "复制图层"))
                }
            } else if let b = before, b != state {
                delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.undo.move", "移动相框"))
            }
        case .rotateSelection:
            rotateReadout = nil
            if let b = before, b != state {
                delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.undo.rotate", "旋转"))
            }
        case .resizeSingle, .resizeMulti:
            if let b = before, b != state {
                delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.undo.resize", "调整相框大小"))
            }
        case .panContent:
            if let b = before, b != state {
                delegate?.canvasDidCommitState(from: b, to: state, actionName: L10n.t("collage.undo.pan", "调整框内构图"))
            }
        case .swapTemplateCell(let fromIdx, _):
            if let toIdx = hoverSwapTarget, toIdx != fromIdx, let b = before {
                var next = b
                let need = max(fromIdx, toIdx) + 1
                while next.templateItems.count < need { next.templateItems.append(nil) }
                next.templateItems.swapAt(fromIdx, toIdx)
                selectedIndex = toIdx
                state = next
                notifySelection()
                delegate?.canvasDidCommitState(from: b, to: next, actionName: L10n.t("collage.undo.swap", "互换照片位置"))
            }
        case .reorderStrip(let fromIdx, _):
            if let ins = hoverStripInsert, let b = before, fromIdx < b.stripItems.count {
                var dest = ins
                if dest > fromIdx { dest -= 1 }
                dest = max(0, min(b.stripItems.count - 1, dest))
                if dest != fromIdx {
                    var next = b
                    let moved = next.stripItems.remove(at: fromIdx)
                    next.stripItems.insert(moved, at: dest)
                    selectedIndex = dest
                    state = next
                    notifySelection()
                    delegate?.canvasDidCommitState(from: b, to: next, actionName: L10n.t("collage.undo.reorder", "调整拼接顺序"))
                }
            }
        }
    }

    /// ⌥ + 点击/拖动复制当前选中的未锁定元素（支持单图、文字、形状、多选及完整嵌套组合）。
    private func cloneSelectedItemsForOptionDuplicate(
        in doc: CollageDocumentState,
        selectedIDs ids: Set<UUID>
    ) -> (state: CollageDocumentState, newItemIDs: Set<UUID>, newWholeGroupIDs: Set<UUID>) {
        let picked = doc.freeformItems.filter { ids.contains($0.id) && !$0.isLocked }
        guard !picked.isEmpty else { return (doc, [], []) }

        var next = doc
        let wholeGids = fullySelectedGroupIDs(for: Set(picked.map(\.id)))
        var groupMap: [UUID: UUID] = [:]
        for gid in wholeGids { groupMap[gid] = UUID() }

        var newWholeGids: Set<UUID> = []
        for g in doc.freeformGroups where wholeGids.contains(g.id) {
            guard let newGID = groupMap[g.id] else { continue }
            var copy = g
            copy.id = newGID
            copy.parentID = g.parentID.flatMap { groupMap[$0] }
            next.freeformGroups.append(copy)
            newWholeGids.insert(newGID)
        }

        var newItemIDs: Set<UUID> = []
        for item in picked {
            var copy = item
            copy.id = UUID()
            copy.sourceSlotID = UUID()
            copy.groupID = item.groupID.flatMap { groupMap[$0] }
            if copy.isPhotoItem {
                next.upsertPhotoSlot(
                    slotID: copy.sourceSlotID,
                    url: copy.url,
                    imageAspect: copy.imageAspect,
                    contentScale: copy.contentScale,
                    contentOffset: copy.contentOffset,
                    fitMode: copy.fitMode,
                    opacity: copy.opacity,
                    brightness: copy.brightness,
                    monochrome: copy.monochrome,
                    film: copy.film
                )
            }
            next.freeformItems.append(copy)
            newItemIDs.insert(copy.id)
        }
        return (next, newItemIDs, newWholeGids)
    }

    // MARK: - ⌘+滚轮缩放画布。普通滚轮浏览长图，其他模式调整框内缩放。

    override func scrollWheel(with event: NSEvent) {
        let dy = event.scrollingDeltaY
        let dx = event.scrollingDeltaX
        let pt = convert(event.locationInWindow, from: nil)

        if event.modifierFlags.contains(.command) {
            guard abs(dy) > 0.05 else { return }
            let factor = 1.0 + (event.hasPreciseScrollingDeltas ? dy * 0.008 : dy * 0.05)
            setCanvasZoom(canvasZoom * factor, anchorInView: pt)
            return
        }

        if state.mode == .strip && !(isEditingContent && selectedIndex != nil) {
            let step: CGFloat = event.hasPreciseScrollingDeltas ? 1 : 32
            let useHorizontal = event.modifierFlags.contains(.shift)
                || (state.stripDirection == .horizontal && (!event.hasPreciseScrollingDeltas || stripPanLimit.y < 1))
            // 部分鼠标在 ⇧+滚轮时系统已将 dy 映射到 dx。
            if useHorizontal && abs(dx) < 0.05 {
                canvasPan.x += dy * step
            } else {
                canvasPan.x += dx * step
                canvasPan.y -= dy * step
            }
            constrainStripPan()
            needsLayout = true
            needsDisplay = true
            return
        }
        guard abs(dy) > 0.05 else { return }
        let cpt = viewToCanvasTopLeft(pt)
        let targetIdx: Int?
        if state.mode == .freeform {
            let sels = freeformSelectedIndices
            targetIdx = sels.count == 1 ? sels[0] : hitTestItemIndex(atCanvasPt: cpt)
        } else {
            targetIdx = selectedIndex ?? hitTestItemIndex(atCanvasPt: cpt)
        }
        guard let idx = targetIdx else {
            super.scrollWheel(with: event)
            return
        }
        let factor = 1.0 + (event.hasPreciseScrollingDeltas ? dy * 0.008 : dy * 0.04)

        let before = state
        var next = state
        if state.mode == .template, idx < next.templateItems.count, var item = next.templateItems[idx] {
            item.contentScale = CollageCropMath.clampScale(item.contentScale * factor)
            next.templateItems[idx] = item
        } else if state.mode == .strip, next.stripItems.indices.contains(idx) {
            next.stripItems[idx].contentScale = CollageCropMath.clampScale(next.stripItems[idx].contentScale * factor)
        } else if state.mode == .freeform, idx < next.freeformItems.count, next.freeformItems[idx].isPhotoItem {
            next.freeformItems[idx].contentScale = CollageCropMath.clampScale(next.freeformItems[idx].contentScale * factor)
        } else {
            super.scrollWheel(with: event)
            return
        }
        guard next != before else { return }
        state = next
        delegate?.canvasDidCommitState(from: before, to: next, actionName: L10n.t("collage.undo.zoom", "缩放框内照片"))
    }

    // MARK: - 键盘快捷键（空格平移、⌘A 全选、⌘G/⇧⌘G 组合、⌘0 适合窗口、Delete 删除、Esc 逐层退出）

    override func keyDown(with event: NSEvent) {
        let mods = event.modifierFlags.intersection([.command, .shift, .option, .control])
        let chars = event.charactersIgnoringModifiers?.lowercased() ?? ""

        // 反斜杠切换预览成品；预览中 Esc 或反斜杠退出，其余编辑键一律不响应。
        if mods.isEmpty && (event.keyCode == 42 || chars == "\\") {
            isPreviewingFinal.toggle()
            return
        }
        if isPreviewingFinal && !mods.contains(.command) {
            if event.keyCode == 53 { isPreviewingFinal = false }
            return
        }

        // Spacebar：开启画布平移手型
        if event.keyCode == 49 && mods.isEmpty {
            if !isSpaceHeld {
                isSpaceHeld = true
                NSCursor.openHand.set()
            }
            return
        }

        // ⌘A：全选画布照片（或组合内全部照片）
        if mods == .command && chars == "a" && state.mode == .freeform {
            selectAllFreeformItems()
            return
        }

        // ⌘G：组合
        if mods == .command && chars == "g" && state.mode == .freeform {
            delegate?.canvasDidRequestGroup()
            return
        }

        // ⇧⌘G：取消组合
        if mods == [.command, .shift] && chars == "g" && state.mode == .freeform {
            delegate?.canvasDidRequestUngroup()
            return
        }

        // ⌘0：快速恢复适合窗口大小
        if mods == .command && chars == "0" {
            fitCanvasToWindow()
            return
        }

        // ⌘+ / ⌘-：缩放画布
        if mods == .command && (chars == "=" || chars == "+") {
            setCanvasZoom(canvasZoom * 1.2)
            return
        }
        if mods == .command && chars == "-" {
            setCanvasZoom(canvasZoom / 1.2)
            return
        }

        // Esc：逐层退出（框内构图态 → 组合编辑态 → 取消选中）
        if event.keyCode == 53 {
            if isEditingContent {
                isEditingContent = false
            } else if let egid = editingGroupID {
                // 上一层：选中刚编辑的组合，编辑态回到它的外层组合。
                editingGroupID = state.groupParent(of: egid)
                selectedIDs = Set(state.itemIndices(inGroup: egid).map { state.freeformItems[$0] }.filter { !$0.isLocked }.map(\.id))
                notifySelection()
            } else if !selectedIDs.isEmpty || selectedIndex != nil {
                selectedIDs = []
                selectedIndex = nil
                notifySelection()
            }
            return
        }

        // Return / Enter：退出框内构图态
        if event.keyCode == 36 || event.keyCode == 76 {
            if isEditingContent { isEditingContent = false; return }
        }

        // Delete / Forward Delete：批量删除
        if event.keyCode == 51 || event.keyCode == 117 {
            deleteSelectedItems()
            return
        }

        // 方向键微调
        // 步长是输出像素，与缩放无关：方向键 1 px，⇧ + 方向键 10 px。
        let step: CGFloat = event.modifierFlags.contains(.shift) ? 10.0 : 1.0
        var delta: CGPoint? = nil
        switch event.keyCode {
        case 123: delta = CGPoint(x: -step, y: 0)
        case 124: delta = CGPoint(x: step, y: 0)
        case 125: delta = CGPoint(x: 0, y: step)
        case 126: delta = CGPoint(x: 0, y: -step)
        default: break
        }
        if let d = delta {
            nudgeSelected(deltaPx: d)
            return
        }
        super.keyDown(with: event)
    }

    override func keyUp(with event: NSEvent) {
        if event.keyCode == 49 {
            isSpaceHeld = false
            NSCursor.arrow.set()
            return
        }
        super.keyUp(with: event)
    }

    override func selectAll(_ sender: Any?) {
        if state.mode == .freeform {
            selectAllFreeformItems()
        }
    }

    override func performKeyEquivalent(with event: NSEvent) -> Bool {
        let mods = event.modifierFlags.intersection([.command, .shift, .option, .control])
        let chars = event.charactersIgnoringModifiers?.lowercased() ?? ""
        if mods == .command && chars == "a" && state.mode == .freeform {
            selectAllFreeformItems()
            return true
        }
        if mods == .command && chars == "0" {
            fitCanvasToWindow()
            return true
        }
        if mods == .command && (chars == "=" || chars == "+") {
            setCanvasZoom(canvasZoom * 1.2)
            return true
        }
        if mods == .command && chars == "-" {
            setCanvasZoom(canvasZoom / 1.2)
            return true
        }
        if mods == .command && chars == "g" && state.mode == .freeform {
            delegate?.canvasDidRequestGroup()
            return true
        }
        if mods == [.command, .shift] && chars == "g" && state.mode == .freeform {
            delegate?.canvasDidRequestUngroup()
            return true
        }
        return super.performKeyEquivalent(with: event)
    }

    func selectAllFreeformItems() {
        guard state.mode == .freeform else { return }
        if let egid = editingGroupID {
            selectedIDs = Set(state.itemIndices(inGroup: egid).map { state.freeformItems[$0] }.filter { !$0.isLocked }.map(\.id))
        } else {
            selectedIDs = Set(state.freeformItems.filter { !$0.isLocked }.map(\.id))
        }
        isEditingContent = false
        notifySelection()
    }

    func deleteSelectedItems() {
        let before = state
        var next = state
        switch state.mode {
        case .template:
            guard let sel = selectedIndex, sel < next.templateItems.count, let removed = next.templateItems[sel] else { return }
            next.templateItems[sel] = nil
            next.removePhotoSlots([removed.sourceSlotID])
        case .freeform:
            guard !selectedIDs.isEmpty else { return }
            let removedItems = next.freeformItems.filter { selectedIDs.contains($0.id) }
            let removedSlots = Set(removedItems.map(\.sourceSlotID))
            let affectedGroupIDs = Set(removedItems.compactMap(\.groupID))
            next.freeformItems.removeAll { selectedIDs.contains($0.id) }
            next.removePhotoSlots(removedSlots)
            for gid in affectedGroupIDs {
                if let gi = next.freeformGroups.firstIndex(where: { $0.id == gid }) {
                    next.freeformGroups[gi].layoutMeta = nil
                }
            }
            next.pruneEmptyGroups()
            if let egid = editingGroupID, !next.freeformGroups.contains(where: { $0.id == egid }) {
                editingGroupID = nil
            }
            selectedIDs = []
            selectedIndex = nil
        case .strip:
            guard let sel = selectedIndex, sel < next.stripItems.count else { return }
            let removed = next.stripItems.remove(at: sel)
            next.removePhotoSlots([removed.sourceSlotID])
            selectedIndex = next.stripItems.isEmpty ? nil : min(sel, next.stripItems.count - 1)
        }
        isEditingContent = false
        state = next
        notifySelection()
        delegate?.canvasDidCommitState(from: before, to: next, actionName: L10n.t("collage.undo.delete", "删除照片"))
    }

    /// deltaPx 是输出像素（1× 导出画布）。预览缩放不同，位移的屏幕点数不同，结果相同。
    func nudgeSelected(deltaPx: CGPoint) {
        let before = state
        let cr = canvasRectInView
        let exportPx = CollageRenderer.canvasPixelSize(for: state)
        let deltaPt = CGPoint(x: deltaPx.x * cr.width / max(1, exportPx.width),
                              y: deltaPx.y * cr.height / max(1, exportPx.height))
        let rects = currentItemRectsInCanvas()
        var next = state

        if state.mode == .template, let sel = selectedIndex, sel < next.templateItems.count, var item = next.templateItems[sel], sel < rects.count {
            let imgSize = CGSize(width: max(1, item.displayImageAspect * 1000), height: 1000)
            item.contentOffset = CollageCropMath.pannedOffset(
                current: item.contentOffset, delta: deltaPt, imageSize: imgSize,
                in: rects[sel], fitMode: item.fitMode, contentScale: item.contentScale
            )
            next.templateItems[sel] = item
        } else if state.mode == .freeform {
            let selIndices = freeformSelectedIndices
            guard !selIndices.isEmpty else { return }
            if isEditingContent, selIndices.count == 1, let only = selIndices.first, only < rects.count {
                let item = next.freeformItems[only]
                let imgSize = CGSize(width: max(1, item.imageAspect * 1000), height: 1000)
                next.freeformItems[only].contentOffset = CollageCropMath.pannedOffset(
                    current: item.contentOffset, delta: deltaPt, imageSize: imgSize,
                    in: rects[only], fitMode: item.fitMode, contentScale: item.contentScale
                )
            } else {
                let dx = deltaPt.x / max(1, cr.width)
                let dy = deltaPt.y / max(1, cr.height)
                let wholeGids = fullySelectedGroupIDs(for: selectedIDs)
                for i in selIndices {
                    next.freeformItems[i].frame.origin.x += dx
                    next.freeformItems[i].frame.origin.y += dy
                }
                for gid in wholeGids {
                    if let gi = next.freeformGroups.firstIndex(where: { $0.id == gid }) {
                        next.freeformGroups[gi].layoutMeta?.bounds.origin.x += dx
                        next.freeformGroups[gi].layoutMeta?.bounds.origin.y += dy
                    }
                }
                if let egid = editingGroupID, !wholeGids.contains(egid),
                   let gi = next.freeformGroups.firstIndex(where: { $0.id == egid }) {
                    next.freeformGroups[gi].layoutMeta = nil
                }
            }
        } else {
            return
        }
        guard next != before else { return }
        state = next
        delegate?.canvasDidCommitState(from: before, to: next, actionName: L10n.t("collage.undo.nudge", "微调位置"))
    }

    // MARK: - 右键菜单

    override func menu(for event: NSEvent) -> NSMenu? {
        if state.mode == .freeform && event.type == .leftMouseDown && event.modifierFlags.contains(.control) { return nil }
        if isPreviewingFinal { return nil }
        let pt = convert(event.locationInWindow, from: nil)
        // 右键标尺或参考线：快速删除/清除参考线或开关标尺
        if rulersVisible {
            if let g = hitTestGuide(at: pt) {
                let gm = NSMenu()
                let del = NSMenuItem(title: L10n.t("collage.guides.delete", "删除参考线"), action: #selector(ctxDeleteGuide(_:)), keyEquivalent: "")
                del.target = self; del.representedObject = g.id; gm.addItem(del)
                let clear = NSMenuItem(title: L10n.t("collage.guides.clearAll", "清除全部参考线"), action: #selector(ctxClearAllGuides(_:)), keyEquivalent: "")
                clear.target = self; gm.addItem(clear)
                return gm
            }
            if topRulerRect.contains(pt) || leftRulerRect.contains(pt) || rulerCornerRect.contains(pt) {
                let rm = NSMenu()
                let clear = NSMenuItem(title: L10n.t("collage.guides.clearAll", "清除全部参考线"), action: #selector(ctxClearAllGuides(_:)), keyEquivalent: "")
                clear.target = self; clear.isEnabled = !state.customGuides.isEmpty; rm.addItem(clear)
                let hide = NSMenuItem(title: L10n.t("collage.guides.hideRulers", "隐藏标尺 (⌘R)"), action: #selector(ctxToggleRulers(_:)), keyEquivalent: "")
                hide.target = self; rm.addItem(hide)
                return rm
            }
        }
        let cpt = viewToCanvasTopLeft(pt)
        if state.masterLayer != nil, state.mode == .freeform, let provider = masterMenuProvider,
           hitTestItemIndex(atCanvasPt: cpt, includeLocked: true) == nil, let menu = provider(normalizedCanvasPoint(pt)) {
            return menu
        }
        let m = NSMenu()
        func add(_ title: String, _ action: Selector, id: UUID? = nil) {
            let item = NSMenuItem(title: title, action: action, keyEquivalent: "")
            item.target = self
            item.representedObject = id
            m.addItem(item)
        }
        let locked = state.mode == .freeform && state.freeformItems.contains(where: { $0.isLocked })
        func addUnlockAll() {
            guard locked else { return }
            add(L10n.t("collage.layers.unlockAll", "全部解锁"), #selector(unlockAll))
            m.items.last?.keyEquivalent = "l"
            m.items.last?.keyEquivalentModifierMask = [.command, .option]
        }
        var targetIndex = hitTestItemIndex(atCanvasPt: cpt, includeLocked: true)
        // 组合里也有缝隙和空格。在选框内右键时，优先操作组合，避免错选垫在下面的照片。
        if singleSelectedGroupID() != nil, selectedUnionCanvasRect()?.contains(cpt) == true,
           let first = freeformSelectedIndices.first, (targetIndex ?? -1) < first {
            targetIndex = first
        }
        guard let hit = targetIndex else {
            addUnlockAll()
            if !canvasRectInView.contains(pt) {
                if !m.items.isEmpty { m.addItem(.separator()) }
                m.addItem(CollagePasteboard.makeMenuItem(target: self, action: #selector(setPasteboardColor(_:))))
                if state.mode == .freeform {
                    m.addItem(.separator())
                    let toggleTitle = showRulers
                        ? L10n.t("collage.guides.hideRulers", "隐藏标尺 (⌘R)")
                        : L10n.t("collage.guides.showRulers", "显示标尺 (⌘R)")
                    add(toggleTitle, #selector(ctxToggleRulers(_:)))
                    let snapItem = NSMenuItem(title: L10n.t("collage.guides.snapToggle", "拖动磁吸对齐"),
                                              action: #selector(ctxToggleSnap(_:)), keyEquivalent: "")
                    snapItem.target = self
                    snapItem.state = snapEnabled ? .on : .off
                    m.addItem(snapItem)
                    if !state.customGuides.isEmpty {
                        add(L10n.t("collage.guides.clearAll", "清除全部参考线"), #selector(ctxClearAllGuides(_:)))
                    }
                }
                return m
            }
            return locked ? m : nil
        }
        if state.mode == .freeform {
            let target = state.freeformItems[hit]
            if target.isLocked {
                add(L10n.t("collage.layers.unlock", "解锁"), #selector(unlockItem(_:)), id: target.id)
                addUnlockAll()
                return m
            }
            if editingGroupID != nil, !state.groupChain(of: target).contains(editingGroupID!) {
                editingGroupID = editingLevel(toReach: target)
            }
            if !selectedIDs.contains(target.id) { isEditingContent = false }

            let item = state.freeformItems[hit]
            if !selectedIDs.contains(item.id) {
                selectedIDs = expandedSelectionIDs(forIndex: hit)
                notifySelection()
            }
        } else {
            selectedIndex = hit
            notifySelection()
        }

        if state.mode == .freeform {
            let sels = freeformSelectedIndices
            add(L10n.t("collage.png.copy", "复制选区为透明 PNG"), #selector(ctxCopyPNG))
            m.items.last?.keyEquivalent = "c"
            m.items.last?.keyEquivalentModifierMask = .command
            add(L10n.t("collage.png.copyJPG", "复制选区为白底 JPG"), #selector(ctxCopyJPEG))
            add(L10n.t("collage.png.export", "导出选区为透明 PNG…"), #selector(ctxExportPNG))
            m.addItem(.separator())
            if let source = state.freeformItems[hit].masterSourceID, sels.count == 1 {
                _ = source
                add(L10n.t("collage.pages.restoreItem", "恢复为模板页内容"), #selector(ctxRestoreMasterItem(_:)), id: state.freeformItems[hit].id)
            }
            if sels.count == 2 && sels.allSatisfy({ !state.freeformItems[$0].isLocked }) {
                add(L10n.t("collage.ctx.swapTwo", "互换两图位置"), #selector(ctxSwapTwoItems))
            }
            add(L10n.t("collage.layers.front", "置于顶层"), #selector(bringToFront))
            add(L10n.t("collage.layers.back", "置于底层"), #selector(sendToBack))
            if sels.count == 1, state.freeformItems[hit].groupID == nil, state.freeformItems[hit].textLayer == nil {
                add(L10n.t("collage.layers.fill", "铺满画布并置底"), #selector(fillAndSendToBack))
            }
            add(L10n.t("collage.layers.lock", "锁定"), #selector(lockSelection))
            m.items.last?.keyEquivalent = "l"
            m.items.last?.keyEquivalentModifierMask = .command
            addUnlockAll()
            m.addItem(.separator())
            if let rf = rotateFlipSubmenuItem() { m.addItem(rf) }
            if sels.count == 1, state.freeformItems[hit].textLayer != nil {
                let edit = NSMenuItem(title: L10n.t("collage.edit.textEdit", "编辑文字…"), action: #selector(ctxEditText), keyEquivalent: "")
                edit.target = self; m.addItem(edit)
                let delete = NSMenuItem(title: L10n.t("collage.btn.del", "删除"), action: #selector(ctxDelete), keyEquivalent: "")
                delete.target = self; m.addItem(delete)
                return m
            }
            if sels.count == 1, state.freeformItems[hit].isShapeOnly {
                if state.freeformItems[hit].canAcceptDroppedPhoto {
                    let fill = NSMenuItem(title: L10n.t("collage.shape.fillPhoto", "填入照片…"), action: #selector(ctxReplace), keyEquivalent: "")
                    fill.target = self; m.addItem(fill)
                }
                let delete = NSMenuItem(title: L10n.t("collage.btn.del", "删除"), action: #selector(ctxDelete), keyEquivalent: "")
                delete.target = self; m.addItem(delete)
                return m
            }
            if sels.count > 1 {
                if singleSelectedGroupID() != nil {
                    let enter = NSMenuItem(title: L10n.t("collage.ctx.enterGroup", "进入组合编辑"), action: #selector(ctxEnterGroup), keyEquivalent: "")
                    enter.target = self; m.addItem(enter)
                    let ungrp = NSMenuItem(title: L10n.t("collage.ctx.ungroup", "取消组合"), action: #selector(ctxUngroup), keyEquivalent: "G")
                    ungrp.keyEquivalentModifierMask = [.command, .shift]
                    ungrp.target = self; m.addItem(ungrp)
                } else {
                    let grp = NSMenuItem(title: L10n.t("collage.ctx.group", "组合"), action: #selector(ctxGroup), keyEquivalent: "g")
                    grp.keyEquivalentModifierMask = [.command]
                    grp.target = self; m.addItem(grp)
                }
                if let arrange = arrangeSubmenuItem() { m.addItem(arrange) }
                let saveSel = NSMenuItem(title: L10n.t("collage.ctx.saveSelToBox", "将选中存入成品盒"), action: #selector(ctxSaveSelToBox), keyEquivalent: "")
                saveSel.target = self; m.addItem(saveSel)
                m.addItem(.separator())
                let del = NSMenuItem(title: L10n.f("collage.ctx.deleteN", "删除选中的 %d 张照片", sels.count), action: #selector(ctxDelete), keyEquivalent: "")
                del.target = self; m.addItem(del)
                return m
            }
        }

        let hasPhoto: Bool = {
            switch state.mode {
            case .template: return hit < state.templateItems.count && state.templateItems[hit] != nil
            case .freeform: return hit < state.freeformItems.count && state.freeformItems[hit].isPhotoItem
            case .strip:    return hit < state.stripItems.count
            }
        }()

        if hasPhoto {
            let rep = NSMenuItem(title: L10n.t("collage.ctx.replace", "更换照片…"), action: #selector(ctxReplace), keyEquivalent: "")
            rep.target = self; m.addItem(rep)
            let pan = NSMenuItem(
                title: isEditingContent
                    ? L10n.t("collage.ctx.exitContent", "退出框内构图")
                    : L10n.t("collage.ctx.editContent", "调整框内构图"),
                action: #selector(ctxToggleContent), keyEquivalent: ""
            )
            pan.target = self; m.addItem(pan)
            let rst = NSMenuItem(title: L10n.t("collage.ctx.resetCrop", "重置框内构图"), action: #selector(ctxResetCrop), keyEquivalent: "")
            rst.target = self; m.addItem(rst)
            if state.mode != .freeform, let rf = rotateFlipSubmenuItem() { m.addItem(rf) }
            m.addItem(.separator())
            let del = NSMenuItem(title: L10n.t("collage.ctx.delete", "删除照片"), action: #selector(ctxDelete), keyEquivalent: "")
            del.target = self; m.addItem(del)
        } else {
            let add = NSMenuItem(title: L10n.t("collage.ctx.addPhoto", "放入照片…"), action: #selector(ctxAddForCell), keyEquivalent: "")
            add.target = self; m.addItem(add)
        }
        return m
    }

    // 锁定按整组生效，避免选区变动或网格重排把已锁定的成员带走。
    @objc func lockSelection() { changeLocks(selectedIDs, locked: true) }
    @objc func unlockAll() { changeLocks(Set(state.freeformItems.filter(\.isLocked).map(\.id)), locked: false) }
    @objc private func unlockItem(_ sender: NSMenuItem) {
        if let id = sender.representedObject as? UUID { changeLocks([id], locked: false) }
    }

    private func changeLocks(_ ids: Set<UUID>, locked: Bool) {
        guard state.mode == .freeform, !ids.isEmpty else { return }
        let before = state
        let groups = Set(before.freeformItems.filter { ids.contains($0.id) }.compactMap(\.groupID))
        var next = before
        for i in next.freeformItems.indices {
            let it = next.freeformItems[i]
            if ids.contains(it.id) || it.groupID.map(groups.contains) == true {
                next.freeformItems[i].locked = locked ? true : nil
            }
        }
        guard next != before else { return }
        if locked {
            isEditingContent = false
            editingGroupID = nil
            selectedIDs = []
            selectedIndex = nil
            notifySelection()
        }
        state = next
        delegate?.canvasDidCommitState(from: before, to: next, actionName: locked
            ? L10n.t("collage.layers.lock", "锁定") : L10n.t("collage.layers.unlock", "解锁"))
    }

    @objc func bringToFront() { orderLayers(front: true) }
    @objc func sendToBack() { orderLayers(front: false) }
    @objc func fillAndSendToBack() { orderLayers(front: false, fill: true) }

    private func orderLayers(front: Bool, fill: Bool = false) {
        guard state.mode == .freeform, !selectedIDs.isEmpty else { return }
        let before = state
        var next = before
        var moved = before.freeformItems.filter { selectedIDs.contains($0.id) && !$0.isLocked }
        guard !moved.isEmpty else { return }
        if fill {
            guard moved.count == 1, moved[0].groupID == nil, moved[0].textLayer == nil else { return }
            moved[0].frame = CGRect(x: 0, y: 0, width: 1, height: 1)
            moved[0].aspectLock = .free
            moved[0].fitMode = .fill
            moved[0].rotationDegrees = 0
            moved[0].cornerRadius = 0
            moved[0].strokePreset = .none
        }
        let ids = Set(moved.map(\.id))
        next.freeformItems.removeAll { ids.contains($0.id) }
        next.freeformItems.insert(contentsOf: moved, at: front ? next.freeformItems.count : 0)
        guard next != before else { return }
        state = next
        delegate?.canvasDidCommitState(from: before, to: next, actionName: L10n.t("collage.sec.alignLayer", "调整图层"))
    }

    @objc private func ctxEditText() {
        if let index = freeformSelectedIndices.first { delegate?.canvasEditText(state.freeformItems[index].id) }
    }
    @objc private func ctxReplace() { if let s = selectedIndex { delegate?.canvasDidRequestReplacePhoto(at: s) } }
    @objc private func ctxAddForCell() { if let s = selectedIndex { delegate?.canvasDidRequestAddPhoto(forCell: s) } }
    @objc private func ctxToggleContent() { isEditingContent.toggle() }
    @objc private func ctxDelete() { deleteSelectedItems() }
    @objc private func ctxGroup() { delegate?.canvasDidRequestGroup() }
    @objc private func ctxUngroup() { delegate?.canvasDidRequestUngroup() }
    @objc private func ctxSaveSelToBox() { delegate?.canvasDidRequestSaveSelectionToOutputBox() }
    @objc private func ctxSwapTwoItems() {
        CollageWindowController.shared.swapSelectedTwoFreeformItems()
    }

    @objc private func ctxCopyPNG() { delegate?.canvasDidRequestCopySelection(asJPEG: false) }
    @objc private func ctxCopyJPEG() { delegate?.canvasDidRequestCopySelection(asJPEG: true) }
    @objc private func ctxExportPNG() { delegate?.canvasDidRequestExportSelection() }
    @objc private func ctxEnterGroup() {
        if let gid = singleSelectedGroupID(), let first = state.itemIndices(inGroup: gid).first {
            editingGroupID = gid
            selectedIDs = state.unitSelection(forItemAt: first, editing: gid)
            notifySelection()
        }
    }

    @objc private func ctxResetCrop() {
        let before = state
        var next = state
        if state.mode == .template, let sel = selectedIndex, sel < next.templateItems.count, var it = next.templateItems[sel] {
            it.contentScale = 1.0; it.contentOffset = .zero; next.templateItems[sel] = it
        } else if state.mode == .strip, let sel = selectedIndex, next.stripItems.indices.contains(sel) {
            next.stripItems[sel].contentScale = 1; next.stripItems[sel].contentOffset = .zero
        } else if state.mode == .freeform, let sel = selectedIndex, sel < next.freeformItems.count {
            next.freeformItems[sel].contentScale = 1.0; next.freeformItems[sel].contentOffset = .zero
        } else { return }
        state = next
        delegate?.canvasDidCommitState(from: before, to: next, actionName: L10n.t("collage.ctx.resetCrop", "重置框内构图"))
    }

    // MARK: - 磁吸参考线 + 实时像素间距 + 两边等距自动吸附（P0 #4）

    private func applyMagneticAndEqualSpacingSnap(
        unionRect frame: CGRect,
        excludingIDs: Set<UUID>,
        canvasSize: CGSize,
        freeAxis: MoveAxis? = nil
    ) -> CGRect {
        guard snapEnabled else {
            snapLinesX = []
            snapLinesY = []
            spacingGuides = []
            return frame
        }
        let exportSize = CollageRenderer.canvasPixelSize(for: state)
        let thresholds = (x: 7.5 / max(1, canvasSize.width), y: 7.5 / max(1, canvasSize.height))
        var out = frame
        var linesX: [CGFloat] = []
        var linesY: [CGFloat] = []
        let others = state.freeformItems.compactMap { it -> CGRect? in
            excludingIDs.contains(it.id) ? nil : it.visualFrame(canvasPx: exportSize)
        }

        /// 一个轴上的吸附，优先级：画布边 > 两侧等距居中 > 与别处相同的间距 / 边与中心对齐（取最近的）。
        func snapAxis(axisX: Bool) -> (shift: CGFloat, lines: [CGFloat]) {
            let thresh = axisX ? thresholds.x : thresholds.y
            let lo = axisX ? out.minX : out.minY
            let hi = axisX ? out.maxX : out.maxY
            let size = hi - lo
            let toLow = -lo, toHigh = 1 - hi
            let edge = abs(toLow) <= abs(toHigh) ? toLow : toHigh
            if abs(edge) <= thresh { return (edge, [abs(toLow) <= abs(toHigh) ? 0 : 1]) }

            let n = CollageSnapEngine.neighbours(of: out, in: others, axisX: axisX, slack: thresh)
            if let b = n.before, let a = n.after {
                let b1 = axisX ? b.maxX : b.maxY, a0 = axisX ? a.minX : a.minY
                if a0 - b1 > size {
                    let target = (b1 + a0 - size) * 0.5
                    if abs(target - lo) <= thresh * 1.4 { return (target - lo, []) }
                }
            }

            var regular: (d: CGFloat, line: CGFloat)?
            var targets = CollageSnapEngine.canvasLines(axisX: axisX, state: state, includeCustomGuides: rulersVisible)
            for o in others { targets += axisX ? [o.minX, o.midX, o.maxX] : [o.minY, o.midY, o.maxY] }
            for t in targets {
                for e in [lo, (lo + hi) / 2, hi] {
                    let d = t - e
                    if abs(d) <= thresh, regular == nil || abs(d) < abs(regular!.d) { regular = (d, t) }
                }
            }
            let gap = CollageSnapEngine.equalGapOffset(frame: out, others: others, axisX: axisX, threshold: thresh)
            if let g = gap, regular == nil || abs(g) <= abs(regular!.d) { return (g, []) }
            if let r = regular { return (r.d, [r.line]) }
            return (0, [])
        }

        // ⇧ 锁轴时，被锁定的那根轴保持不动，不吸附；自由轴照常吸附。
        let sx = freeAxis == .vertical ? (shift: CGFloat(0), lines: [CGFloat]()) : snapAxis(axisX: true)
        out.origin.x += sx.shift
        linesX = sx.lines
        let sy = freeAxis == .horizontal ? (shift: CGFloat(0), lines: [CGFloat]()) : snapAxis(axisX: false)
        out.origin.y += sy.shift
        linesY = sy.lines

        snapLinesX = linesX
        snapLinesY = linesY
        spacingGuides = CollageSnapEngine.spacingGuides(frame: out, others: others, exportPx: exportSize)
        return out
    }

    /// 对实际拖动的边做屏幕点吸附：画布边、中心、页边距、其他框的边与中心，以及与邻居同宽、同高。
    /// ⌘ 关闭吸附；⌥ 以中心缩放时不吸附。等比拖角时只取最近的一轴，以对角为锚点。
    private func resizeToPaper(start: CGRect, handle: Handle, event: NSEvent, rect: CGRect, proportional: Bool,
                               excluding: Set<UUID>) -> CGRect {
        snapLinesX = []
        snapLinesY = []
        spacingGuides = []
        guard snapEnabled, event.modifierFlags.intersection([.option, .command]).isEmpty else { return rect }
        let others = state.mode == .freeform
            ? state.freeformItems.compactMap { excluding.contains($0.id) ? nil : state.visualFrame(of: $0) } : []
        let result = CollageSnapEngine.resizeSnap(
            rect: rect, start: start,
            left: [.left, .topLeft, .bottomLeft].contains(handle),
            top: [.top, .topLeft, .topRight].contains(handle),
            changeX: handle != .top && handle != .bottom,
            changeY: handle != .left && handle != .right,
            proportional: proportional, viewSize: canvasRectInView.size, threshold: 7.5,
            others: others, state: state, includeCustomGuides: rulersVisible)
        snapLinesX = result.linesX
        snapLinesY = result.linesY
        spacingGuides = result.guides
        return result.rect
    }

    private func computeResizedFrame(
        start: CGRect,
        handle: Handle,
        dx: CGFloat,
        dy: CGFloat,
        lockedRatio: CGFloat?,
        canvasAspect: CGFloat,
        centered: Bool
    ) -> CGRect {
        let minSide: CGFloat = 0.06
        var minX = start.minX, maxX = start.maxX
        var minY = start.minY, maxY = start.maxY

        switch handle {
        case .topLeft:     minX += dx; minY += dy
        case .top:         minY += dy
        case .topRight:    maxX += dx; minY += dy
        case .right:       maxX += dx
        case .bottomRight: maxX += dx; maxY += dy
        case .bottom:      maxY += dy
        case .bottomLeft:  minX += dx; maxY += dy
        case .left:        minX += dx
        }

        // ⌥ 拖手柄时以按下瞬间的外框中心为锚点。边柄只跟随对应轴，
        // 角柄按对角线投影，横向或纵向拖动都能放大。框内构图保持不变。
        if centered, start.width > 0, start.height > 0 {
            let dw = 2 * (maxX - minX - start.width)
            let dh = 2 * (maxY - minY - start.height)
            var w = max(min(start.width, minSide), start.width + dw)
            var h = max(min(start.height, minSide), start.height + dh)
            if lockedRatio != nil {
                let delta: CGFloat
                switch handle {
                case .left, .right: delta = dw / start.width
                case .top, .bottom: delta = dh / start.height
                default:
                    let x = start.width * canvasAspect, y = start.height
                    delta = (dw * canvasAspect * x + dh * y) / (x * x + y * y)
                }
                let scale = max(1 + delta, min(1, minSide / min(start.width, start.height)))
                w = start.width * scale
                h = start.height * scale
            }
            return CGRect(x: start.midX - w / 2, y: start.midY - h / 2, width: w, height: h)
        }

        if maxX - minX < minSide {
            if handle == .left || handle == .topLeft || handle == .bottomLeft { minX = maxX - minSide }
            else { maxX = minX + minSide }
        }
        if maxY - minY < minSide {
            if handle == .top || handle == .topLeft || handle == .topRight { minY = maxY - minSide }
            else { maxY = minY + minSide }
        }

        var rect = CGRect(x: minX, y: minY, width: maxX - minX, height: maxY - minY)

        if let ar = lockedRatio {
            let normAR = ar / max(0.1, canvasAspect)
            let useHeightDriver = (handle == .top || handle == .bottom)
            var w = rect.width
            var h = rect.height
            if useHeightDriver {
                w = max(minSide, h * normAR)
            } else {
                h = max(minSide, w / normAR)
            }
            let nx: CGFloat
            switch handle {
            case .topLeft, .left, .bottomLeft: nx = start.maxX - w
            case .top, .bottom:                nx = start.midX - w * 0.5
            default:                           nx = start.minX
            }
            let ny: CGFloat
            switch handle {
            case .topLeft, .top, .topRight:    ny = start.maxY - h
            case .left, .right:                ny = start.midY - h * 0.5
            default:                           ny = start.minY
            }
            rect = CGRect(x: nx, y: ny, width: w, height: h)
        }
        return rect
    }

    // MARK: - 全模式统一拖放（支持外部文件 / 照片盒 / 成品盒可复用组合！）

    private typealias DropPayload = (urls: [URL], outputEntryID: UUID?)
    private var dragPayloadCache: (sequence: Int, changeCount: Int, payload: DropPayload)?

    private func extractDragPayload(from info: NSDraggingInfo) -> DropPayload {
        let pb = info.draggingPasteboard
        // 同一次拖动有大量移动事件，在内容不变时只解析一次路径与文件状态。
        if let cached = dragPayloadCache, cached.sequence == info.draggingSequenceNumber,
           cached.changeCount == pb.changeCount { return cached.payload }
        let payload = readDropPayload(pb)
        dragPayloadCache = (info.draggingSequenceNumber, pb.changeCount, payload)
        return payload
    }

    private func readDropPayload(_ pb: NSPasteboard) -> DropPayload {
        let outID = pb.string(forType: CollageDragType.outputEntryID).flatMap { UUID(uuidString: $0) }
        if let paths = pb.propertyList(forType: CollageDragType.trayURLs) as? [String] {
            // 显式指定 isDirectory，避免跨盘悬停时 URL 初始化隐式查询文件系统。
            return (paths.compactMap { $0.hasPrefix("/") ? URL(fileURLWithPath: $0, isDirectory: false) : nil }, outID)
        }
        var urls: [URL] = []
        if let str = pb.string(forType: CollageDragType.internalURL) {
            for line in str.components(separatedBy: "\n") where !line.isEmpty {
                let u = URL(fileURLWithPath: line)
                if FileManager.default.fileExists(atPath: u.path) { urls.append(u) }
            }
        }
        if urls.isEmpty, let objs = pb.readObjects(forClasses: [NSURL.self],
                                                   options: [.urlReadingFileURLsOnly: true]) as? [URL] {
            for u in objs where !Video.isVideo(u) && FileManager.default.fileExists(atPath: u.path) {
                var isDir: ObjCBool = false
                if FileManager.default.fileExists(atPath: u.path, isDirectory: &isDir), !isDir.boolValue {
                    urls.append(u)
                }
            }
        }
        return (urls, outID)
    }

    private func stripInsertIndex(forCanvasPt cpt: CGPoint) -> Int {
        let rects = currentItemRectsInCanvas()
        guard !rects.isEmpty else { return 0 }
        if state.stripDirection == .vertical {
            for (i, r) in rects.enumerated() { if cpt.y < r.midY { return i } }
            return rects.count
        } else {
            for (i, r) in rects.enumerated() { if cpt.x < r.midX { return i } }
            return rects.count
        }
    }

    override func draggingEntered(_ sender: NSDraggingInfo) -> NSDragOperation {
        draggingUpdated(sender)
    }

    override func draggingUpdated(_ sender: NSDraggingInfo) -> NSDragOperation {
        let payload = extractDragPayload(from: sender)
        guard !payload.urls.isEmpty || payload.outputEntryID != nil else { return [] }
        let pt = convert(sender.draggingLocation, from: nil)
        let cpt = viewToCanvasTopLeft(pt)
        let isReusableGroup: Bool = {
            if let oid = payload.outputEntryID,
               let entry = CollageOutputStore.shared.entry(forID: oid),
               entry.reusableGroup != nil { return true }
            return false
        }()

        dropHighlightIndex = nil
        dropHighlightCanvas = false
        dropInsertIndex = nil

        if state.mode == .strip {
            let rects = currentItemRectsInCanvas()
            if payload.urls.count == 1, let hit = hitTestItemIndex(atCanvasPt: cpt), hit < rects.count {
                let core = rects[hit].insetBy(dx: rects[hit].width * 0.16, dy: rects[hit].height * 0.22)
                if core.contains(cpt) { dropHighlightIndex = hit }
                else { dropInsertIndex = stripInsertIndex(forCanvasPt: cpt) }
            } else {
                dropInsertIndex = stripInsertIndex(forCanvasPt: cpt)
            }
        } else if !isReusableGroup && payload.urls.count == 1,
                  let hit = hitTestItemIndex(atCanvasPt: cpt) ?? hitTestItemIndex(atCanvasPt: cpt, allowHollowInterior: true),
                  state.mode != .freeform || state.freeformItems[hit].canAcceptDroppedPhoto {
            dropHighlightIndex = hit
        } else {
            dropHighlightCanvas = true
        }
        needsDisplay = true
        return .copy
    }

    override func draggingExited(_ sender: NSDraggingInfo?) {
        dragPayloadCache = nil
        dropHighlightIndex = nil
        dropHighlightCanvas = false
        dropInsertIndex = nil
        needsDisplay = true
    }

    override func performDragOperation(_ sender: NSDraggingInfo) -> Bool {
        let payload = extractDragPayload(from: sender)
        dragPayloadCache = nil
        let pt = convert(sender.draggingLocation, from: nil)
        let cpt = viewToCanvasTopLeft(pt)
        let cr = canvasRectInView
        let normPt = CGPoint(x: cpt.x / max(1, cr.width), y: cpt.y / max(1, cr.height))
        let targetIdx = dropHighlightIndex
        let insertIdx = dropInsertIndex
        dropHighlightIndex = nil
        dropHighlightCanvas = false
        dropInsertIndex = nil
        needsDisplay = true
        guard !payload.urls.isEmpty || payload.outputEntryID != nil else { return false }
        window?.makeFirstResponder(self)
        delegate?.canvasDidDropFiles(payload.urls, outputEntryID: payload.outputEntryID,
                                     at: targetIdx, insertIndex: insertIdx, canvasNormalizedPoint: normPt)
        return true
    }
}
