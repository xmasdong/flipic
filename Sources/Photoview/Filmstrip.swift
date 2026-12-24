import AppKit

extension NSScrollView {
    /// 悬停在底部/侧边缩略图栏上滚动：一律只自由滚动缩略图条，不切换大图，点到某张时再切。
    /// 返回 false 时由调用方交给 NSScrollView 原生处理。
    func scrollThumbnailStrip(with event: NSEvent, pitch: CGFloat, vertical: Bool = false) -> Bool {
        let dx = event.scrollingDeltaX
        let dy = event.scrollingDeltaY
        let precise = event.hasPreciseScrollingDeltas
        if vertical {
            // 有原生竖向滚动条时，上下滚轮和双指上下滑直接走原生垂直滚动 + 惯性
            if hasVerticalScroller, (!precise || abs(dy) >= abs(dx)) { return false }
            let maxY = (documentView?.bounds.height ?? 0) - contentView.bounds.height
            guard maxY > 0.5 else { return true }
            let delta = abs(dy) >= abs(dx) ? dy : dx
            let rawStep: CGFloat
            if precise {
                rawStep = contentView.isFlipped ? -delta : delta
            } else {
                guard delta != 0 else { return true }
                rawStep = (contentView.isFlipped ? -delta : delta) * max(pitch * 0.9, 64)
            }
            guard abs(rawStep) > 0.01 else { return true }
            let ny = min(max(contentView.bounds.origin.y + rawStep, 0), maxY)
            if abs(ny - contentView.bounds.origin.y) > 0.01 {
                contentView.scroll(to: NSPoint(x: contentView.bounds.origin.x, y: ny))
                reflectScrolledClipView(contentView)
            }
            return true
        }
        // 触控板 / 妙控鼠标左右滑：原生 1:1 横向滚动 + 惯性 + 橡皮筋
        if precise && abs(dx) >= abs(dy) {
            return false
        }
        let maxX = (documentView?.bounds.width ?? 0) - contentView.bounds.width
        guard maxX > 0.5 else { return true }
        let step: CGFloat
        if precise {
            // 触控板 / 妙控鼠标双指上下滑（含惯性帧）：1:1 转为横向滚动
            step = -dy
        } else {
            // 普通鼠标上下滚轮或横向拇指滚轮：按每格缩略图宽度缩放，配合系统滚轮加速，轻滚看近处、快甩直接到底
            let delta = abs(dx) > abs(dy) ? dx : dy
            guard delta != 0 else { return true }
            step = -delta * max(pitch * 0.9, 64)
        }
        guard abs(step) > 0.01 else { return true }
        let nx = min(max(contentView.bounds.origin.x + step, 0), maxX)
        if abs(nx - contentView.bounds.origin.x) > 0.01 {
            contentView.scroll(to: NSPoint(x: nx, y: contentView.bounds.origin.y))
            reflectScrolledClipView(contentView)
        }
        return true
    }
}

/// 缩略图栏停靠位置：底部（默认）/ 左侧 / 右侧
enum FilmstripPosition: Int, CaseIterable {
    case bottom = 0
    case left = 1
    case right = 2

    private static let key = "filmstripPosition"

    static var current: FilmstripPosition {
        get { FilmstripPosition(rawValue: UserDefaults.standard.integer(forKey: key)) ?? .bottom }
        set { UserDefaults.standard.set(newValue.rawValue, forKey: key) }
    }

    var isVertical: Bool { self != .bottom }
}

/// 缩略图胶片条（支持底部横向、左侧/右侧竖向）
final class FilmstripView: NSScrollView {
    let collectionView = FilmstripCollectionView()
    /// 常驻的细滚动条：系统的浮动滚动条不动就藏起来，看不出这一张在文件夹里大概的位置
    private let scrollBar = FilmstripScrollBar()
    /// 鼠标前进 / 后退侧键在缩略图栏上翻页：-1 上一张，+1 下一张
    var onWheelNavigate: ((Int) -> Void)?
    /// 高速甩滚缩略图栏时暂缓未命中缓存的缩略图解码，慢下来或停住后触发，只解当前可见的格子（控内存、免排队）
    var onScrollSettled: (() -> Void)?
    var onVisibleRangeChanged: (() -> Void)?
    private(set) var isFastScrolling = false
    private var lastScrollOffset: CGFloat = 0
    private var lastScrollTime: CFTimeInterval = 0
    private var scrollSettleWork: DispatchWorkItem?
    private var programmaticScroll = false
    private var lastLayoutSize: CGFloat = 0
    private(set) var position: FilmstripPosition = FilmstripPosition.current

    /// 缩略图大小（点），设置里可选；格子是正方形，缩略图栏厚度 = 格子 + 两侧各 6
    static let thumbSizes: [CGFloat] = [48, 64, 96, 128]
    static var thumbSize: CGFloat {
        get {
            let v = CGFloat(UserDefaults.standard.double(forKey: "thumbSize"))
            return thumbSizes.contains(v) ? v : 64
        }
        set { UserDefaults.standard.set(Double(newValue), forKey: "thumbSize") }
    }
    /// 设置里选了「关」：看图窗口默认不显示缩略图栏（按 T 仍可临时打开）
    static var isOff: Bool {
        get { UserDefaults.standard.bool(forKey: "filmstripOff") }
        set { UserDefaults.standard.set(newValue, forKey: "filmstripOff") }
    }
    static var stripHeight: CGFloat { thumbSize + 12 }
    static var stripWidth: CGFloat { thumbSize + 12 }
    /// 解码缩略图用的像素尺寸：Retina 两倍，最少 128
    static var thumbPixel: CGFloat { max(128, thumbSize * 2) }

    func applyPosition(_ newPosition: FilmstripPosition) {
        position = newPosition
        guard let layout = collectionView.collectionViewLayout as? FilmstripFlowLayout else { return }
        let v = newPosition.isVertical
        layout.isVertical = v
        layout.scrollDirection = v ? .vertical : .horizontal
        layout.sectionInset = v
            ? NSEdgeInsets(top: 10, left: 6, bottom: 10, right: 6)
            : NSEdgeInsets(top: 6, left: 10, bottom: 6, right: 10)
        layout.itemSize = NSSize(width: Self.thumbSize, height: Self.thumbSize)
        scrollBar.isVertical = v
        lastLayoutSize = 0
        if v {
            let initW = max(bounds.width, Self.stripWidth)
            setFrameSize(NSSize(width: initW, height: max(bounds.height, Self.stripHeight)))
            collectionView.setFrameSize(NSSize(width: initW, height: collectionView.frame.height))
        }
        layout.invalidateLayout()
        needsLayout = true
        tile()
    }

    func applyThumbSize() {
        (collectionView.collectionViewLayout as? NSCollectionViewFlowLayout)?.itemSize =
            NSSize(width: Self.thumbSize, height: Self.thumbSize)
        lastLayoutSize = 0
        collectionView.collectionViewLayout?.invalidateLayout()
    }

    init() {
        super.init(frame: NSRect(x: 0, y: 0, width: Self.stripWidth, height: Self.stripHeight))

        let layout = FilmstripFlowLayout()
        let v = position.isVertical
        layout.isVertical = v
        layout.scrollDirection = v ? .vertical : .horizontal
        layout.itemSize = NSSize(width: Self.thumbSize, height: Self.thumbSize)
        layout.minimumLineSpacing = 8
        layout.sectionInset = v
            ? NSEdgeInsets(top: 10, left: 6, bottom: 10, right: 6)
            : NSEdgeInsets(top: 6, left: 10, bottom: 6, right: 10)

        collectionView.collectionViewLayout = layout
        collectionView.isSelectable = true
        // ⇧ / ⌘ 点击多选；点击和拖动都由 FilmstripCollectionView 自己处理
        collectionView.allowsMultipleSelection = true
        collectionView.backgroundColors = [.clear]

        drawsBackground = false
        borderType = .noBorder
        hasHorizontalScroller = false
        hasVerticalScroller = false
        documentView = collectionView

        scrollBar.scrollView = self
        scrollBar.isVertical = v
        addSubview(scrollBar)
        contentView.postsBoundsChangedNotifications = true
        collectionView.postsFrameChangedNotifications = true
        for (name, obj) in [(NSView.boundsDidChangeNotification, contentView as NSView),
                            (NSView.frameDidChangeNotification, collectionView as NSView)] {
            NotificationCenter.default.addObserver(forName: name, object: obj, queue: .main) { [weak self] _ in
                self?.scrollBar.needsDisplay = true
                if name == NSView.boundsDidChangeNotification { self?.noteScrollBoundsChanged() }
                self?.onVisibleRangeChanged?()
            }
        }
    }

    override func viewDidHide() {
        super.viewDidHide()
        onVisibleRangeChanged?()
    }

    override func viewDidUnhide() {
        super.viewDidUnhide()
        onVisibleRangeChanged?()
    }

    /// 记录滚动速度：高速甩滚（> 3200 pt/s，约每秒划过 40+ 张）时跳过中间一闪而过的未缓存缩略图，
    /// 停下来或减速 70ms 后再统一解当前屏幕里能看到的格子
    private func noteScrollBoundsChanged() {
        let now = CFAbsoluteTimeGetCurrent()
        let cur = position.isVertical ? contentView.bounds.origin.y : contentView.bounds.origin.x
        if programmaticScroll {
            lastScrollOffset = cur
            lastScrollTime = now
            return
        }
        let dt = now - lastScrollTime
        if lastScrollTime > 0, dt > 0, dt < 0.25 {
            let speed = abs(cur - lastScrollOffset) / CGFloat(max(dt, 0.004))
            if speed > 3200 { isFastScrolling = true }
        }
        lastScrollOffset = cur
        lastScrollTime = now
        if isFastScrolling {
            scrollSettleWork?.cancel()
            let work = DispatchWorkItem { [weak self] in
                guard let self else { return }
                self.scrollSettleWork = nil
                self.isFastScrolling = false
                self.onScrollSettled?()
            }
            scrollSettleWork = work
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.07, execute: work)
        }
    }

    var debugScrollX: CGFloat { contentView.bounds.origin.x }
    var debugMaxScrollX: CGFloat {
        max(0, (documentView?.bounds.width ?? 0) - contentView.bounds.width)
    }

    /// 滚动条放在缩略图边缘留的那 6 点里，不压在缩略图上
    override func tile() {
        super.tile()
        if position.isVertical {
            let w = contentView.bounds.width
            if w > 0, w != lastLayoutSize {
                lastLayoutSize = w
                collectionView.setFrameSize(NSSize(width: w, height: collectionView.frame.height))
                collectionView.collectionViewLayout?.invalidateLayout()
            }
            let barX: CGFloat = position == .left ? max(bounds.width - 8, 0) : 0
            scrollBar.frame = NSRect(x: barX, y: 10, width: 8, height: max(bounds.height - 20, 0))
        } else {
            // 从小图切到大图或按 T 展开时，流式布局可能还记着上一档的可用高度。
            let h = contentView.bounds.height
            if h > 0, h != lastLayoutSize {
                lastLayoutSize = h
                collectionView.setFrameSize(NSSize(width: collectionView.frame.width, height: h))
                collectionView.collectionViewLayout?.invalidateLayout()
            }
            scrollBar.frame = NSRect(x: 10, y: isFlipped ? bounds.height - 6 : 0, width: max(bounds.width - 20, 0), height: 6)
        }
        if subviews.last !== scrollBar { addSubview(scrollBar) }
        scrollBar.needsDisplay = true
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }

    func scrollTo(index: Int) {
        // 空文件夹时没有任何格子，滚到 (0,0) 会抛异常崩溃
        guard index >= 0, index < collectionView.numberOfItems(inSection: 0) else { return }
        scrollSettleWork?.cancel()
        scrollSettleWork = nil
        isFastScrolling = false
        programmaticScroll = true
        defer {
            programmaticScroll = false
            lastScrollOffset = position.isVertical ? contentView.bounds.origin.y : contentView.bounds.origin.x
            lastScrollTime = CFAbsoluteTimeGetCurrent()
        }
        collectionView.scrollToItems(at: Set([IndexPath(item: index, section: 0)]),
                                     scrollPosition: position.isVertical ? .centeredVertically : .centeredHorizontally)
    }

    override func scrollWheel(with event: NSEvent) {
        let layout = collectionView.collectionViewLayout as? NSCollectionViewFlowLayout
        let itemSide = position.isVertical ? (layout?.itemSize.height ?? Self.thumbSize) : (layout?.itemSize.width ?? Self.thumbSize)
        let pitch = itemSide + (layout?.minimumLineSpacing ?? 8)
        if !scrollThumbnailStrip(with: event, pitch: pitch, vertical: position.isVertical) { super.scrollWheel(with: event) }
    }

    override func otherMouseDown(with event: NSEvent) {
        switch event.buttonNumber {
        case 3: onWheelNavigate?(-1)
        case 4: onWheelNavigate?(1)
        default: super.otherMouseDown(with: event)
        }
    }
}

/// 缩略图栏的点击由看图界面决定选哪几张（⇧ 选一段、⌘ 加减一张），不走系统的选择逻辑；
/// 按住选中的照片拖出去，就是把这几个文件拖到访达、修图软件或聊天窗口
final class FilmstripCollectionView: NSCollectionView {
    /// 点了第几张、按着哪些修饰键
    var onClick: ((Int, NSEvent.ModifierFlags) -> Void)?
    /// 拖出去的文件：按下的那张在多选里就拖整组，否则只拖它
    var dragURLs: ((Int) -> [URL])?
    /// 点在空白处：多选收回到只选当前这一张
    var onBlankClick: (() -> Void)?

    /// 右键点在第几张：看图界面按访达的规则定选区（点在多选里就保持，点在外面就只选它）再给菜单；空白处和没有菜单时返回 nil
    var onContextMenu: ((Int) -> NSMenu?)?
    /// 编辑 › 全选（⌘A）：交给上层统一全选当前列表，避免只改了 collectionView 选区却没同步状态
    var onSelectAll: (() -> Void)?

    override func selectAll(_ sender: Any?) {
        if let onSelectAll { onSelectAll(); return }
        super.selectAll(sender)
    }

    override func menu(for event: NSEvent) -> NSMenu? {
        // 右键不开始拖动、不翻页：只在这里定选区、给菜单
        downEvent = nil
        deferredClick = false
        guard let ip = indexPathForItem(at: convert(event.locationInWindow, from: nil)) else { return nil }
        return onContextMenu?(ip.item)
    }

    private var downEvent: NSEvent?
    private var downIndex: Int?
    /// 按在已经多选的照片上：松手时没拖动才改成只选这一张，拖动就带走整组
    private var deferredClick = false
    private let dragSource = FileDragSource()

    override func mouseDown(with event: NSEvent) {
        downEvent = nil
        // 空白处不框选，只把多选收回来
        guard let ip = indexPathForItem(at: convert(event.locationInWindow, from: nil)) else { onBlankClick?(); return }
        let mods = event.modifierFlags.intersection([.shift, .command, .control])
        downEvent = event
        downIndex = ip.item
        deferredClick = mods.isEmpty && selectionIndexPaths.count > 1 && selectionIndexPaths.contains(ip)
        if !deferredClick { onClick?(ip.item, mods) }
    }

    override func mouseDragged(with event: NSEvent) {
        guard let down = downEvent, let i = downIndex else { return }
        let a = down.locationInWindow, b = event.locationInWindow
        guard hypot(b.x - a.x, b.y - a.y) > 4, let urls = dragURLs?(i), !urls.isEmpty else { return }
        downEvent = nil
        deferredClick = false
        let origin = item(at: IndexPath(item: i, section: 0))?.view.frame ?? NSRect(origin: convert(a, from: nil), size: .zero)
        let items: [NSDraggingItem] = urls.enumerated().map { n, url in
            let d = NSDraggingItem(pasteboardWriter: url as NSURL)
            // 叠成一摞：按下的那张在最上面，其余稍微错开
            let frame = origin.offsetBy(dx: CGFloat(min(n, 3)) * 4, dy: CGFloat(min(n, 3)) * -4)
            let thumb = (item(at: IndexPath(item: i, section: 0)) as? FilmstripItem)?.thumbnailImage
            d.setDraggingFrame(frame, contents: n == 0 ? thumb : nil)
            return d
        }
        beginDraggingSession(with: items, event: down, source: dragSource)
    }

    override func mouseUp(with event: NSEvent) {
        if deferredClick, let i = downIndex { onClick?(i, []) }
        deferredClick = false
        downEvent = nil
    }
}

private final class FileDragSource: NSObject, NSDraggingSource {
    func draggingSession(_ session: NSDraggingSession, sourceOperationMaskFor context: NSDraggingContext) -> NSDragOperation {
        context == .outsideApplication ? .copy : []
    }
}

/// 只在已评星的格子里创建。小图也画足五颗星，不用字体的行高和左右留白挤压图像。
private final class FilmstripStars: NSView {
    var count = 0 { didSet { needsDisplay = true; invalidateIntrinsicContentSize() } }
    var pitch: CGFloat = 9
    override func hitTest(_ point: NSPoint) -> NSView? { nil }
    override var intrinsicContentSize: NSSize {
        NSSize(width: CGFloat(count) * pitch + 4, height: pitch + 3)
    }

    override func draw(_ dirtyRect: NSRect) {
        NSColor.black.withAlphaComponent(0.72).setFill()
        NSBezierPath(roundedRect: bounds, xRadius: 3, yRadius: 3).fill()
        ViewerViewController.starColor.setFill()
        let path = NSBezierPath()
        for i in 0..<count {
            let x = 2 + (CGFloat(i) + 0.5) * pitch
            for point in 0..<10 {
                let angle = CGFloat(point) * .pi / 5
                let radius = pitch * (point.isMultiple(of: 2) ? 0.5 : 0.24)
                let p = NSPoint(x: x + sin(angle) * radius, y: bounds.midY - pitch * 0.04 + cos(angle) * radius)
                if point == 0 { path.move(to: p) } else { path.line(to: p) }
            }
            path.close()
        }
        path.fill()
    }
}

final class FilmstripItem: NSCollectionViewItem {
    private let holder = NSView()
    /// 选中框里面再描一圈细的深色边：白底照片上靠外圈的强调色，深色照片上靠这圈深色和外圈分开
    private let innerRing = NSView()
    /// SDK 未提供 NSCollectionViewItem.indexPath，手动记录
    var itemIndex: Int = -1
    var itemURL: URL?
    private var stars: FilmstripStars?
    private var formatBottom: NSLayoutConstraint?
    private var durationBottom: NSLayoutConstraint?

    override func loadView() {
        let v = NSView(frame: NSRect(x: 0, y: 0, width: 64, height: 64))
        v.wantsLayer = true
        v.layer?.cornerRadius = 6
        v.layer?.masksToBounds = true
        v.layer?.backgroundColor = NSColor(calibratedWhite: 0.16, alpha: 1).cgColor

        holder.frame = v.bounds
        holder.autoresizingMask = [.width, .height]
        holder.wantsLayer = true
        holder.layer?.contentsGravity = CALayerContentsGravity.resizeAspectFill
        holder.layer?.contentsScale = 2
        v.addSubview(holder)

        innerRing.frame = v.bounds.insetBy(dx: 3, dy: 3)
        innerRing.autoresizingMask = [.width, .height]
        innerRing.wantsLayer = true
        innerRing.layer?.cornerRadius = 3.5
        innerRing.layer?.borderColor = NSColor(calibratedWhite: 0, alpha: 0.55).cgColor
        innerRing.isHidden = true
        v.addSubview(innerRing)

        view = v
    }

    func setThumbnail(_ image: CGImage?) {
        holder.layer?.contents = image
        holder.layer?.backgroundColor = ZoomableImageView.thumbBackground(for: image)
    }

    /// 测试用：这一格的缩略图到了没有
    var debugHasThumb: Bool { holder.layer?.contents != nil }

    /// 测试用：这一格是否垫着棋盘格
    var debugChecker: Bool { holder.layer?.backgroundColor != nil }

    func setRating(_ rating: Int) {
        let count = min(max(rating, 0), 5)
        guard count != (stars?.count ?? 0) else { return }
        if stars == nil {
            let badge = FilmstripStars()
            badge.setAccessibilityElement(true)
            badge.setAccessibilityRole(.staticText)
            badge.translatesAutoresizingMaskIntoConstraints = false
            view.addSubview(badge)
            NSLayoutConstraint.activate([
                badge.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 4),
                badge.bottomAnchor.constraint(equalTo: view.bottomAnchor, constant: -4),
            ])
            stars = badge
        }
        let size = FilmstripView.thumbSize
        stars?.pitch = size <= 48 ? 7 : (size <= 64 ? 10 : (size <= 96 ? 11 : 13))
        stars?.count = count
        stars?.setAccessibilityLabel(Rating.stars(count))
        stars?.isHidden = count == 0
        positionBottomBadges()
    }

    /// 星级固定在左下，格式角标往上让一行。视频时长只在放不下时才换行。
    private func positionBottomBadges() {
        guard hasDuration || hasRawBadge else { return }
        let width = FilmstripView.thumbSize - 8
        let star = stars.flatMap { $0.isHidden ? nil : $0.intrinsicContentSize } ?? .zero
        let time = hasDuration && !durationLabel.isHidden ? durationLabel.intrinsicContentSize : .zero
        let format = hasRawBadge && !rawBadge.isHidden ? rawBadge.intrinsicContentSize : .zero
        let gap: CGFloat = width <= 40 ? 1 : 2
        let aboveStars = star.width > 0 ? star.height + gap : 0
        let timeY = star.width + time.width + gap > width ? aboveStars : 0
        var formatY = aboveStars
        if time.width > 0 && format.width + time.width + gap > width {
            formatY = max(formatY, timeY + time.height + gap)
        }
        durationBottom?.constant = -4 - timeY
        formatBottom?.constant = -4 - formatY
    }

    #if DEBUG
    var debugRating: Int { stars?.count ?? 0 }
    var debugBadgeFrames: [String: NSRect] {
        var frames: [String: NSRect] = [:]
        if let stars, !stars.isHidden { frames["stars"] = stars.frame }
        if hasDuration && !durationLabel.isHidden { frames["duration"] = durationLabel.frame }
        if hasRawBadge && !rawBadge.isHidden { frames["format"] = rawBadge.frame }
        if hasTagDots && !tagDots.isHidden { frames["tags"] = tagDots.frame }
        if hasMarkIcon && !markIcon.isHidden { frames["mark"] = markIcon.frame }
        return frames
    }
    #endif

    /// 拖动时跟着鼠标走的小图
    var thumbnailImage: NSImage? {
        guard let c = holder.layer?.contents, CFGetTypeID(c as CFTypeRef) == CGImage.typeID else { return nil }
        return NSImage(cgImage: c as! CGImage, size: view.bounds.size)
    }

    /// 右上角的绿色勾：这张标记过
    private lazy var markIcon: NSImageView = {
        let iv = NSImageView()
        iv.contentTintColor = ViewerViewController.markColor
        iv.wantsLayer = true
        iv.layer?.shadowOpacity = 0.6
        iv.layer?.shadowRadius = 2
        iv.layer?.shadowOffset = .zero
        iv.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(iv)
        NSLayoutConstraint.activate([
            iv.topAnchor.constraint(equalTo: view.topAnchor, constant: 6),
            iv.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -4),
        ])
        return iv
    }()

    /// 没标记过的格子不创建勾的视图
    private var hasMarkIcon = false

    /// 左上角的颜色标签圆点（右上角是标记勾、右下角是视频时长，三处互不重叠）；没有颜色标签的格子不创建
    private lazy var tagDots: TagDotsView = {
        let d = TagDotsView()
        d.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(d)
        NSLayoutConstraint.activate([
            d.topAnchor.constraint(equalTo: view.topAnchor, constant: 4),
            d.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 4),
        ])
        return d
    }()
    private var hasTagDots = false

    func setTagColors(_ set: TagColorSet) {
        guard !set.isEmpty || hasTagDots else { return }
        hasTagDots = true
        // 缩略图小的时候点也小，七个点叠在一起也放得进 48 点宽的格子
        let size = FilmstripView.thumbSize
        tagDots.diameter = size <= 48 ? 6 : (size <= 64 ? 7 : 9)
        tagDots.step = size <= 48 ? 3 : tagDots.diameter * 0.62
        tagDots.colors = set.colors
        tagDots.isHidden = set.isEmpty
    }

    /// 视频格子右下角的时长；照片的格子不创建
    private lazy var durationLabel: NSTextField = {
        let l = NSTextField(labelWithString: "")
        l.font = .monospacedDigitSystemFont(ofSize: 9, weight: .semibold)
        l.textColor = .white
        l.wantsLayer = true
        l.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.55).cgColor
        l.layer?.cornerRadius = 3
        l.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(l)
        durationBottom = l.bottomAnchor.constraint(equalTo: view.bottomAnchor)
        durationBottom?.isActive = true
        l.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -6).isActive = true
        return l
    }()
    private var hasDuration = false

    func setDuration(_ seconds: Double?) {
        guard seconds != nil || hasDuration else { return }
        hasDuration = true
        durationLabel.isHidden = seconds == nil
        if let seconds {
            let small = FilmstripView.thumbSize <= 48
            let text = Video.timeText(seconds)
            durationLabel.stringValue = small && text.count > 7 ? text : " " + text + " "
            durationLabel.font = .monospacedDigitSystemFont(ofSize: small ? 7 : 9, weight: .semibold)
        }
        positionBottomBadges()
    }

    /// RAW / RAW+JPG 左下角微角标；普通照片不创建，零额外内存开销
    private lazy var rawBadge: RawCornerBadge = {
        let b = RawCornerBadge(fontSize: 8.5)
        b.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(b)
        formatBottom = b.bottomAnchor.constraint(equalTo: view.bottomAnchor)
        formatBottom?.isActive = true
        b.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 4).isActive = true
        return b
    }()
    private var hasRawBadge = false

    func setRawKind(_ kind: RawFormatKind) {
        guard kind.isVisible || hasRawBadge else { return }
        hasRawBadge = true
        rawBadge.kind = kind
        positionBottomBadges()
    }

    /// 统一配置缩略图左下角格式角标：格式彩色角标关闭时仅 RAW/R+J（且开启缩略图 RAW 标记时）创建视图，零额外内存开销
    func setFormat(url: URL, hiddenPartners: [URL]) {
        let needsBadge = FormatBadgeStyle.enabled
            || (RawFormatKind.showThumbBadge && !Video.isVideo(url) && RawFormatKind.classify(url: url, hiddenPartners: hiddenPartners).isVisible)
        guard needsBadge || hasRawBadge else { return }
        hasRawBadge = true
        // 48 点格子的格式行还要留出右上角勾选标记的位置。
        rawBadge.configure(url: url, hiddenPartners: hiddenPartners, colorFontSize: FilmstripView.thumbSize <= 48 ? 7 : nil)
        positionBottomBadges()
    }

    func setMarked(_ on: Bool) {
        guard on || hasMarkIcon else { return }
        hasMarkIcon = true
        if on {
            markIcon.image = NSImage(systemSymbolName: "checkmark.circle.fill", accessibilityDescription: nil)?
                .withSymbolConfiguration(.init(pointSize: FilmstripView.thumbSize <= 48 ? 9 : 13, weight: .bold))
        }
        markIcon.isHidden = !on
    }

    override func prepareForReuse() {
        super.prepareForReuse()
        itemIndex = -1
        itemURL = nil
        setRating(0)
        holder.layer?.contents = nil
        holder.layer?.backgroundColor = nil
        if hasMarkIcon { markIcon.isHidden = true }
        if hasTagDots { tagDots.isHidden = true }
        if hasDuration { durationLabel.isHidden = true }
        if hasRawBadge { rawBadge.configure(url: nil, hiddenPartners: []) }
    }

    override var isSelected: Bool {
        didSet {
            // 只用白框的话，白底照片（产品、证件照）上几乎看不见选中的是哪张
            view.layer?.borderWidth = isSelected ? 3 : 0
            view.layer?.borderColor = NSColor.controlAccentColor.cgColor
            innerRing.layer?.borderWidth = 1
            innerRing.isHidden = !isSelected
            view.alphaValue = isSelected ? 1 : 0.62
        }
    }
}

/// 缩略图栏滚动条：支持横向（底部）和竖向（左右侧），一直显示，拖动滑块或点在空处都能滚；一屏放得下时不画
final class FilmstripScrollBar: NSView {
    weak var scrollView: NSScrollView?
    var isVertical = false { didSet { needsDisplay = true } }
    private var dragStart: (mouse: CGFloat, offset: CGFloat)?
    private var hovering = false
    override var isFlipped: Bool { true }

    private struct Metrics {
        let knob: NSRect
        let maxOffset: CGFloat
        let travel: CGFloat
    }

    private var metrics: Metrics? {
        guard let sv = scrollView, let doc = sv.documentView else { return nil }
        if isVertical {
            guard bounds.height > 0 else { return nil }
            let visible = sv.contentView.bounds.height
            let total = doc.frame.height
            guard total > visible + 1 else { return nil }
            let h = max(bounds.height * visible / total, 28)
            let maxOffset = total - visible
            let travel = bounds.height - h
            let cur = min(max(sv.contentView.bounds.minY / maxOffset, 0), 1)
            let y = sv.contentView.isFlipped ? travel * cur : travel * (1 - cur)
            return Metrics(knob: NSRect(x: (bounds.width - 4) / 2, y: y, width: 4, height: h),
                           maxOffset: maxOffset, travel: travel)
        }
        guard bounds.width > 0 else { return nil }
        let visible = sv.contentView.bounds.width
        let total = doc.frame.width
        guard total > visible + 1 else { return nil }
        let w = max(bounds.width * visible / total, 28)
        let maxOffset = total - visible
        let travel = bounds.width - w
        let x = travel * min(max(sv.contentView.bounds.minX / maxOffset, 0), 1)
        return Metrics(knob: NSRect(x: x, y: (bounds.height - 4) / 2, width: w, height: 4),
                       maxOffset: maxOffset, travel: travel)
    }

    override func draw(_ dirtyRect: NSRect) {
        guard let m = metrics else { return }
        let active = hovering || dragStart != nil
        NSColor.labelColor.withAlphaComponent(active ? 0.6 : 0.4).setFill()
        NSBezierPath(roundedRect: m.knob, xRadius: 2, yRadius: 2).fill()
    }

    private func scroll(to offset: CGFloat) {
        guard let sv = scrollView, let m = metrics else { return }
        let clamped = min(max(offset, 0), m.maxOffset)
        if isVertical {
            sv.contentView.scroll(to: NSPoint(x: sv.contentView.bounds.minX, y: clamped))
        } else {
            sv.contentView.scroll(to: NSPoint(x: clamped, y: sv.contentView.bounds.minY))
        }
        sv.reflectScrolledClipView(sv.contentView)
    }

    override func mouseDown(with event: NSEvent) {
        guard let sv = scrollView, var m = metrics else { return }
        let p = convert(event.locationInWindow, from: nil)
        if isVertical {
            if !m.knob.insetBy(dx: -3, dy: 0).contains(p), m.travel > 0 {
                let ratio = sv.contentView.isFlipped
                    ? (p.y - m.knob.height / 2) / m.travel
                    : 1 - (p.y - m.knob.height / 2) / m.travel
                scroll(to: ratio * m.maxOffset)
                guard let n = metrics else { return }
                m = n
            }
            dragStart = (p.y, sv.contentView.bounds.minY)
        } else {
            if !m.knob.insetBy(dx: 0, dy: -3).contains(p), m.travel > 0 {
                scroll(to: (p.x - m.knob.width / 2) / m.travel * m.maxOffset)
                guard let n = metrics else { return }
                m = n
            }
            dragStart = (p.x, sv.contentView.bounds.minX)
        }
        needsDisplay = true
    }

    override func mouseDragged(with event: NSEvent) {
        guard let sv = scrollView, let start = dragStart, let m = metrics, m.travel > 0 else { return }
        let p = convert(event.locationInWindow, from: nil)
        if isVertical {
            let dy = sv.contentView.isFlipped ? (p.y - start.mouse) : -(p.y - start.mouse)
            scroll(to: start.offset + dy / m.travel * m.maxOffset)
        } else {
            scroll(to: start.offset + (p.x - start.mouse) / m.travel * m.maxOffset)
        }
    }

    override func mouseUp(with event: NSEvent) {
        dragStart = nil
        needsDisplay = true
    }

    override func updateTrackingAreas() {
        super.updateTrackingAreas()
        trackingAreas.forEach(removeTrackingArea)
        addTrackingArea(NSTrackingArea(rect: bounds, options: [.mouseEnteredAndExited, .activeInKeyWindow, .inVisibleRect],
                                       owner: self, userInfo: nil))
    }

    override func mouseEntered(with event: NSEvent) { hovering = true; needsDisplay = true }
    override func mouseExited(with event: NSEvent) { hovering = false; needsDisplay = true }
}

/// 颜色标签的圆点：几种颜色几个点，像访达那样互相叠一点。每个点外面压一圈半透明的深边，白底、黑底的照片上都分得清
final class TagDotsView: NSView {
    var colors: [TagColor] = [] { didSet { needsDisplay = true; invalidateIntrinsicContentSize() } }
    var diameter: CGFloat = 7 { didSet { needsDisplay = true; invalidateIntrinsicContentSize() } }
    /// 相邻两个点圆心的距离；比直径小就是叠着
    var step: CGFloat = 5 { didSet { needsDisplay = true; invalidateIntrinsicContentSize() } }
    private let ring: CGFloat = 1

    override var isFlipped: Bool { true }
    // 圆点只负责显示，鼠标仍交给下面的照片处理选中、拖动和缩放。
    override func hitTest(_ point: NSPoint) -> NSView? { nil }
    override var intrinsicContentSize: NSSize {
        guard !colors.isEmpty else { return .zero }
        return NSSize(width: diameter + step * CGFloat(colors.count - 1) + ring * 2, height: diameter + ring * 2)
    }

    override func draw(_ dirtyRect: NSRect) {
        for (i, c) in colors.enumerated().reversed() {
            let r = NSRect(x: ring + step * CGFloat(i), y: ring, width: diameter, height: diameter)
            NSColor.black.withAlphaComponent(0.6).setFill()
            NSBezierPath(ovalIn: r.insetBy(dx: -ring, dy: -ring)).fill()
            c.color.setFill()
            NSBezierPath(ovalIn: r).fill()
        }
    }
}


/// 缩略图栏收起时高度（或宽度）是 0，流式布局会因「格子尺寸必须小于集合视图尺寸」报警告。
/// 收起时把布局尺寸压到放得下的值（收起时不可见，展开后恢复原尺寸），可见效果不变
final class FilmstripFlowLayout: NSCollectionViewFlowLayout {
    var isVertical = false

    override var itemSize: NSSize {
        get {
            let real = super.itemSize
            guard let cv = collectionView else { return real }
            if isVertical {
                let room = cv.bounds.width - sectionInset.left - sectionInset.right
                return room < real.width ? NSSize(width: max(1, room - 0.5), height: real.height) : real
            }
            let room = cv.bounds.height - sectionInset.top - sectionInset.bottom
            return room < real.height ? NSSize(width: real.width, height: max(1, room - 0.5)) : real
        }
        set { super.itemSize = newValue }
    }
}
