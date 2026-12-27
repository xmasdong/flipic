import AppKit
import CoreGraphics
import Foundation
import ImageIO
import CoreImage

/// 拼图统一高清渲染引擎（界面 1× 真实像素与导出 1:1 完全一致；预览 60fps 缩略缓存 + 导出原图全高清解码）
enum CollageRenderer {
    enum ExportFormat: Int, CaseIterable {
        case jpeg = 0
        case png = 1
        case heic = 2

        var title: String {
            switch self {
            case .jpeg: return "JPEG"
            case .png:  return "PNG"
            case .heic: return "HEIC"
            }
        }

        var fileExtension: String {
            switch self {
            case .jpeg: return "jpg"
            case .png:  return "png"
            case .heic: return "heic"
            }
        }

        var uti: CFString {
            switch self {
            case .jpeg: return "public.jpeg" as CFString
            case .png:  return "public.png" as CFString
            case .heic: return "public.heic" as CFString
            }
        }
    }

    /// 选区在发起操作时按图层顺序拍下快照，绝不通过截取整张成品来复制。
    enum OutputScope {
        case canvas
        case transparentCanvas
        case selection([CollageItem], white: Bool = false)
    }

    // MARK: - 图像缓存

    private final class ImageBox { let cg: CGImage; init(_ cg: CGImage) { self.cg = cg } }
    /// 文件路径只在本次打开期间有效。后台解码只写回发起时的缓存，
    /// 避免旧请求在关窗、重开同名原片后把旧图写进新会话。
    private final class PreviewSession {
        let images = NSCache<NSString, ImageBox>()
        let aspects = NSCache<NSString, NSNumber>()
        init(limit: Int = 192 * 1024 * 1024) {
            images.countLimit = 2048
            images.totalCostLimit = limit
            if QuietTest.on { images.delegate = CollageDiag.evictionObserver }
            aspects.countLimit = 2048
        }
    }
    private static let sessionLock = NSLock()
    private static var session = PreviewSession()
    private static var currentSession: PreviewSession { sessionLock.withLock { session } }
    private static var previewCache: NSCache<NSString, ImageBox> { currentSession.images }

    // MARK: 画布正在显示的图：不受共享缓存淘汰影响
    // previewCache 是缩略图、托盘、页面缩略图、草稿预览共用的按成本淘汰的缓存（近似最久未用先淘汰）。
    // 画布闲着不重绘就不碰这些条目，别处一多解码它们就被挤掉，下一次重绘格子要么退回低清、要么一片灰，
    // 重新解码又把别的格子挤掉，形成闪烁。这里单独强引用画布最近画过的图，只按「最近一次画布重绘用过没有」淘汰。
    private struct Pinned { let image: CGImage; let cost: Int; var generation: Int }
    private static var pinned: [String: Pinned] = [:]
    private static var pinnedCost = 0
    private static var drawGeneration = 0
    /// 画布固定图的预算：物理内存的 1/16，夹在 160~384MB。本次重绘用到的图始终保留，超出只清更早的。
    nonisolated(unsafe) static var pinnedBudget: Int = {
        let mem = Int(min(ProcessInfo.processInfo.physicalMemory, UInt64(Int.max)))
        return min(max(mem / 16, 160 << 20), 384 << 20)
    }()

    /// 画布每次重绘开头调用（主线程）。
    static func beginCanvasDraw() { drawGeneration &+= 1 }

    /// 自测对照用：关掉固定，等于修复前的行为。
    nonisolated(unsafe) static var debugPinDisabled = false

    private static func pin(_ name: String, _ image: CGImage) {
        if debugPinDisabled { return }
        let cost = image.height * image.bytesPerRow
        if let old = pinned[name] { pinnedCost -= old.cost }
        pinned[name] = Pinned(image: image, cost: cost, generation: drawGeneration)
        pinnedCost += cost
        guard pinnedCost > pinnedBudget else { return }
        let victims = pinned.filter { $0.value.generation < drawGeneration }.sorted { $0.value.generation < $1.value.generation }
        for (key, value) in victims where pinnedCost > pinnedBudget {
            pinned.removeValue(forKey: key)
            pinnedCost -= value.cost
        }
    }

    /// 内存吃紧或关闭画布时释放。
    static func releasePinned() { pinned.removeAll(); pinnedCost = 0 }

    static var debugPinnedCount: Int { pinned.count }
    static func debugSetPreviewCostLimit(_ bytes: Int) { previewCache.totalCostLimit = bytes }
    static func debugEvictPreviewCache() { previewCache.removeAllObjects() }

    private static let previewQueue: OperationQueue = {
        let queue = OperationQueue()
        queue.maxConcurrentOperationCount = 3
        queue.qualityOfService = .userInitiated
        return queue
    }()
    // 只在主线程取用，后台只写 NSCache。缩略图与画布共用缓存。
    private static var pending = Set<String>()
    private static var failed = Set<String>()
    private static var pendingRefresh = false
    static var hasPendingPreviews: Bool { !pending.isEmpty || pendingRefresh }
    private static let colorContext = CIContext(options: [.cacheIntermediates: false])

    private static func gray(_ image: CGImage) -> CGImage? {
        let source = CIImage(cgImage: image)
        let gray = source.applyingFilter("CIColorControls", parameters: [kCIInputSaturationKey: 0])
        return colorContext.createCGImage(gray, from: source.extent, format: .RGBA8,
                                         colorSpace: CGColorSpace(name: CGColorSpace.sRGB))
    }

    static func effectiveFilm(for item: CollageItem, pageFilm: CollageFilmSpec?) -> CollageFilmSpec? {
        if let f = item.film {
            return f.isExplicitNone ? nil : f
        }
        if let pf = pageFilm, !pf.isExplicitNone {
            return pf
        }
        return nil
    }

    private static func effectSuffix(for item: CollageItem, pageFilm: CollageFilmSpec?) -> String {
        var s = ""
        if let f = effectiveFilm(for: item, pageFilm: pageFilm), f.strength > 0.005 {
            s += "#film:\(f.cacheKey)"
        }
        if let b = item.brightness, abs(b) > 0.005 {
            s += "#br:\(Int((min(1, max(-1, b)) * 100).rounded()))"
        }
        if item.monochrome == true { s += "#gray" }
        return s
    }

    private static func adjustBrightness(_ image: CGImage, amount: CGFloat) -> CGImage? {
        let clamped = min(1.0, max(-1.0, amount))
        let source = CIImage(cgImage: image)
        // 用曝光曲线（±1.5 EV）调节亮度，比纯加减偏移更自然、暗部不发灰
        let adjusted = source.applyingFilter("CIExposureAdjust", parameters: [kCIInputEVKey: clamped * 1.5])
        let space = image.colorSpace.flatMap { $0.model == .rgb ? $0 : nil } ?? CGColorSpace(name: CGColorSpace.sRGB)!
        return colorContext.createCGImage(adjusted, from: source.extent, format: .RGBA8, colorSpace: space)
    }

    private static func applyItemEffects(_ image: CGImage, item: CollageItem, pageFilm: CollageFilmSpec?) -> CGImage? {
        var out: CGImage = image
        #if FLIPIC_PRO
        if let f = effectiveFilm(for: item, pageFilm: pageFilm), f.strength > 0.005, FilmLook.named(f.lookID) != nil {
            let settings = FilmSettings(lookID: f.lookID, strength: f.strength, mist: f.mist, vignette: f.vignette)
            if let filmed = FilmRenderer.render(out, settings: settings, maxLongEdge: nil, seed: FilmSeed.seed(for: item.url)) {
                out = filmed
            }
        }
        #endif
        if let b = item.brightness, abs(b) > 0.005, let lit = adjustBrightness(out, amount: b) {
            out = lit
        }
        if item.monochrome == true {
            return gray(out)
        }
        return out
    }

    static func cachedThumbnail(for url: URL) -> CGImage? {
        previewCache.object(forKey: "\(url.path)#200" as NSString)?.cg
    }

    /// 照片盒大缩略图：先找该档位，再退回 200 档。
    static func cachedThumbnail(for url: URL, maxPixel: Int) -> CGImage? {
        previewCache.object(forKey: "\(url.path)#\(maxPixel)" as NSString)?.cg ?? cachedThumbnail(for: url)
    }

    /// 取 loadCGImage(maxPixel:) 已缓存的指定档位大图。
    static func cachedPreview(url: URL, minPixel: Int) -> CGImage? {
        previewCache.object(forKey: "\(url.path)#\(minPixel)" as NSString)?.cg
    }

    /// 画布要的档位还没好或被淘汰时，退而求其次用任何已有的档位（大的优先），宁可略糊也不要一片灰。
    static func cachedPreview(for item: CollageItem, pageFilm: CollageFilmSpec? = nil) -> CGImage? {
        let suffix = effectSuffix(for: item, pageFilm: pageFilm)
        for size in [1200, 2000, 640, 512, 400, 384, 200] {
            let key = "\(item.url.path)#\(size)" + suffix
            if Thread.isMainThread, let held = pinned[key] { return held.image }
            if let box = previewCache.object(forKey: key as NSString) { return box.cg }
        }
        return nil
    }

    private static func preview(_ item: CollageItem, maxPixel: Int, pageFilm: CollageFilmSpec?) -> CGImage? {
        let base = "\(item.url.path)#\(maxPixel)"
        let suffix = effectSuffix(for: item, pageFilm: pageFilm)
        let name = base + suffix
        let hasEffect = !suffix.isEmpty
        let onMain = Thread.isMainThread
        if onMain, !debugPinDisabled, var held = pinned[name] {
            held.generation = drawGeneration
            pinned[name] = held
            CollageDiag.sharp(name)
            return held.image
        }
        let store = currentSession
        if let cached = store.images.object(forKey: name as NSString) {
            CollageDiag.sharp(name)
            if onMain { pin(name, cached.cg) }
            return cached.cg
        }
        CollageDiag.miss(name)
        guard onMain else {
            guard let cg = loadCGImage(url: item.url, maxPixel: maxPixel, useCache: true) else { return nil }
            return hasEffect ? applyItemEffects(cg, item: item, pageFilm: pageFilm) : cg
        }
        if !failed.contains(name), pending.insert(name).inserted {
            previewQueue.addOperation {
                let image = autoreleasepool { () -> CGImage? in
                    guard let src = loadCGImage(url: item.url, maxPixel: maxPixel, store: store) else { return nil }
                    guard hasEffect else { return src }
                    guard let cg = applyItemEffects(src, item: item, pageFilm: pageFilm) else { return nil }
                    store.images.setObject(ImageBox(cg), forKey: name as NSString, cost: cg.bytesPerRow * cg.height)
                    return cg
                }
                let success = image != nil
                DispatchQueue.main.async {
                    guard store === currentSession else { return }
                    pending.remove(name)
                    if let image { pin(name, image) }
                    if !success { failed.insert(name) }
                    guard !pendingRefresh else { return }
                    pendingRefresh = true
                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.016) {
                        guard store === currentSession else { return }
                        pendingRefresh = false
                        CollageWindowController.shared.canvasView.needsDisplay = true
                    }
                }
            }
        }
        // 效果生成期间尽量复用同效果缓存；若首次切换滤镜暂无缓存则短暂用原图兜底以免画布变灰。
        return cachedPreview(for: item, pageFilm: pageFilm)
            ?? (item.monochrome == true ? nil : cachedPreview(for: item, pageFilm: nil))
    }

    /// 仅主线程切换会话。清掉共享预览、画布固定图、尺寸和失败记录。
    static func clearPreviewCache() {
        previewQueue.cancelAllOperations()
        let old = currentSession
        let fresh = PreviewSession(limit: old.images.totalCostLimit)
        sessionLock.withLock { session = fresh }
        old.images.removeAllObjects()
        pending.removeAll()
        failed.removeAll()
        pendingRefresh = false
        releasePinned()
    }

    /// 读取照片自然宽高比（含 EXIF 方向），不解码整图像素
    static func imageAspect(for url: URL) -> CGFloat {
        let aspectCache = currentSession.aspects
        let key = url.path as NSString
        if let hit = aspectCache.object(forKey: key) {
            return CGFloat(hit.doubleValue)
        }
        let aspect = readImageAspect(for: url)
        if let aspect { aspectCache.setObject(NSNumber(value: Double(aspect)), forKey: key) }
        return aspect ?? 1.5
    }

    /// 打开新照片时重新读文件头，避免沿用看图窗口中同名旧文件的横竖比。
    static func readImageAspect(for url: URL) -> CGFloat? {
        if let src = CGImageSourceCreateWithURL(url as CFURL, [kCGImageSourceShouldCache: false] as CFDictionary),
           let props = CGImageSourceCopyPropertiesAtIndex(src, 0, nil) as? [CFString: Any],
           let pw = props[kCGImagePropertyPixelWidth] as? CGFloat,
           let ph = props[kCGImagePropertyPixelHeight] as? CGFloat,
           pw > 0, ph > 0 {
            let ori = (props[kCGImagePropertyOrientation] as? Int) ?? 1
            return (ori >= 5 && ori <= 8) ? (ph / pw) : (pw / ph)
        }
        if let info = ImageLoader.shared.info(for: url), info.pixelSize.width > 0, info.pixelSize.height > 0 {
            return info.pixelSize.width / info.pixelSize.height
        }
        return nil
    }

    /// 解码图片（预览用 maxPixel <= 1200 并缓存，导出用高像素直接解码保留色彩）
    static func loadCGImage(url: URL, maxPixel: Int, useCache: Bool) -> CGImage? {
        loadCGImage(url: url, maxPixel: maxPixel, store: useCache ? currentSession : nil)
    }

    private static func loadCGImage(url: URL, maxPixel: Int, store: PreviewSession?) -> CGImage? {
        let useCache = store != nil
        let key = "\(url.path)#\(maxPixel)" as NSString
        if let hit = store?.images.object(forKey: key) {
            return hit.cg
        }
        // RAW 的预览优先用相机内嵌图。导出沿用原解码链。
        var result = useCache && CleanupUnit.isRaw(url)
            ? EmbeddedPreview.image(url, maxPixel: CGFloat(maxPixel)) : nil
        if result == nil, let src = CGImageSourceCreateWithURL(url as CFURL, nil) {
            let opts: [CFString: Any] = [
                kCGImageSourceCreateThumbnailFromImageAlways: true,
                kCGImageSourceCreateThumbnailWithTransform: true,
                kCGImageSourceThumbnailMaxPixelSize: maxPixel,
                kCGImageSourceShouldCacheImmediately: true,
            ]
            result = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary)
        }
        if result == nil {
            result = EmbeddedPreview.image(url, maxPixel: CGFloat(maxPixel))
        }
        CollageDiag.decode(key as String)
        if result == nil, let ns = NSImage(contentsOf: url) {
            var r = NSRect(origin: .zero, size: ns.size)
            result = ns.cgImage(forProposedRect: &r, context: nil, hints: nil)
        }
        // 兜底路径解出的是原尺寸。预览档位必须按 maxPixel 缩小再入缓存，
        // 否则一张 4000x6000 的图占 96MB，两三张就把整个共享缓存（192MB）占满、互相挤掉。
        if useCache, let big = result, max(big.width, big.height) > maxPixel * 3 / 2 {
            let scale = CGFloat(maxPixel) / CGFloat(max(big.width, big.height))
            let w = max(1, Int((CGFloat(big.width) * scale).rounded())), h = max(1, Int((CGFloat(big.height) * scale).rounded()))
            if let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                                   space: big.colorSpace ?? CGColorSpace(name: CGColorSpace.sRGB)!,
                                   bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) {
                ctx.interpolationQuality = .high
                ctx.draw(big, in: CGRect(x: 0, y: 0, width: w, height: h))
                result = ctx.makeImage() ?? big
            }
        }
        if let cg = result, let store {
            store.images.setObject(ImageBox(cg), forKey: key, cost: cg.height * cg.bytesPerRow)
            if cg.width > 0, cg.height > 0, store.aspects.object(forKey: url.path as NSString) == nil {
                store.aspects.setObject(NSNumber(value: Double(CGFloat(cg.width) / CGFloat(cg.height))),
                                        forKey: url.path as NSString)
            }
        }
        return result
    }

    // MARK: - 画布尺寸与长图布局计算（1× 真实导出像素）

    struct StripLayout {
        let canvasSize: CGSize
        let itemRects: [CGRect] // 左上原点像素坐标
    }

    /// 导出安全上限（横纵对称 24000px 单边上限 + 1.2 亿总像素上限，超长时整幅等比缩放绝不裁切任何一张照片！）
    static let maxExportEdge: CGFloat = 24_000
    static let maxExportPixels: CGFloat = 120_000_000

    static func effectiveExportSize(
        for state: CollageDocumentState,
        highResScale: CGFloat = 1.0
    ) -> (size: CGSize, scaleFactor: CGFloat, wasCapped: Bool) {
        let raw = canvasPixelSize(for: state, highResScale: highResScale)
        return cappedSize(raw, minEdge: 64)
    }

    private static func cappedSize(_ raw: CGSize, minEdge: CGFloat) -> (size: CGSize, scaleFactor: CGFloat, wasCapped: Bool) {
        let rw = max(minEdge, raw.width)
        let rh = max(minEdge, raw.height)
        var factor: CGFloat = 1.0
        if rw > maxExportEdge { factor = min(factor, maxExportEdge / rw) }
        if rh > maxExportEdge { factor = min(factor, maxExportEdge / rh) }
        let area = (rw * factor) * (rh * factor)
        if area > maxExportPixels {
            factor = min(factor, sqrt(maxExportPixels / max(1, rw * rh)))
        }
        var w = max(minEdge, (rw * factor).rounded())
        var h = max(minEdge, (rh * factor).rounded())
        // 两条边各自四舍五入可能超出总像素限制。
        if w * h > maxExportPixels {
            if w >= h { w = floor(maxExportPixels / h) } else { h = floor(maxExportPixels / w) }
        }
        return (CGSize(width: w, height: h), factor, factor < 1)
    }

    static func canvasPixelSize(for state: CollageDocumentState, highResScale: CGFloat = 1.0) -> CGSize {
        if state.mode == .strip {
            return stripLayout(for: state, highResScale: highResScale).canvasSize
        }
        if state.canvasPreset == .custom {
            return CollageCanvasPreset.custom.pixelSize(customSize: state.effectiveCustomCanvasSize, highResScale: highResScale)
        }
        var bgAR = state.retainedBackgroundAspect
        if state.canvasPreset == .followBackground, case .image(let url) = state.background {
            bgAR = imageAspect(for: url)
        }
        return state.canvasPreset.pixelSize(backgroundAspect: bgAR, highResScale: highResScale)
    }

    /// 长图拼接布局：边距、缝隙均为真实 1× 导出像素（再乘 highResScale）
    static func stripLayout(for state: CollageDocumentState, highResScale: CGFloat = 1.0) -> StripLayout {
        let base = max(900, min(6000, CGFloat(state.stripBasePixels) * highResScale))
        let mh = max(0, state.stripMarginH * highResScale)
        let mv = max(0, state.stripMarginV * highResScale)
        let gap = max(0, state.stripSpacing * highResScale)

        guard !state.stripItems.isEmpty else {
            let emptySize = state.stripDirection == .vertical
                ? CGSize(width: base, height: (base * 1.45).rounded())
                : CGSize(width: (base * 1.45).rounded(), height: base)
            return StripLayout(canvasSize: emptySize, itemRects: [])
        }

        var rects: [CGRect] = []
        if state.stripDirection == .vertical {
            let contentW = max(100, base - mh * 2)
            var y = mv
            for (idx, item) in state.stripItems.enumerated() {
                let ar = max(0.2, min(5.0, item.imageAspect > 0.05 ? item.imageAspect : imageAspect(for: item.url)))
                let w = contentW * item.stripSize
                let h = (w / ar).rounded()
                rects.append(CGRect(x: (base-w)/2, y: y, width: w, height: h))
                y += h + (idx + 1 < state.stripItems.count ? gap : 0)
            }
            let totalH = max(200, (y + mv).rounded())
            return StripLayout(canvasSize: CGSize(width: base.rounded(), height: totalH), itemRects: rects)
        } else {
            let contentH = max(100, base - mv * 2)
            var x = mh
            for (idx, item) in state.stripItems.enumerated() {
                let ar = max(0.2, min(5.0, item.imageAspect > 0.05 ? item.imageAspect : imageAspect(for: item.url)))
                let h = contentH * item.stripSize
                let w = (h * ar).rounded()
                rects.append(CGRect(x: x, y: (base-h)/2, width: w, height: h))
                x += w + (idx + 1 < state.stripItems.count ? gap : 0)
            }
            let totalW = max(200, (x + mh).rounded())
            return StripLayout(canvasSize: CGSize(width: totalW, height: base.rounded()), itemRects: rects)
        }
    }

    // MARK: - 源图完整性检查（导出前校验，绝不静默导出深灰块！）

    static func missingSourceURLs(in state: CollageDocumentState, scope: OutputScope = .canvas) -> [URL] {
        let background: CollageBackground?
        switch scope {
        case .canvas: background = state.background
        case .transparentCanvas: background = nil
        case .selection(let items, _): return missingSourceURLs(for: items)
        }
        let items: [CollageItem]
        switch state.mode {
        case .template: items = state.templateItems.compactMap { $0 }
        case .freeform: items = state.freeformItems
        case .strip:    items = state.stripItems
        }
        var result = missingSourceURLs(for: items, background: background)
        for url in missingMasterURLs(for: state, scope: scope) where !result.contains(url) { result.append(url) }
        return result
    }

    static func missingSourceURLs(for items: [CollageItem], background: CollageBackground? = nil) -> [URL] {
        let fm = FileManager.default
        var seen = Set<String>()
        var missing: [URL] = []
        if case .image(let bgURL)? = background, !fm.fileExists(atPath: bgURL.path) {
            if seen.insert(bgURL.path).inserted { missing.append(bgURL) }
        }
        for it in items where it.isPhotoItem && !fm.fileExists(atPath: it.url.path) {
            if seen.insert(it.url.path).inserted { missing.append(it.url) }
        }
        return missing
    }

    // MARK: - 绘制基底

    static func drawBackground(
        _ background: CollageBackground,
        in ctx: CGContext,
        rect: CGRect,
        forExport: Bool,
        didFailDecode: UnsafeMutablePointer<Bool>? = nil
    ) {
        let cs = CGColorSpace(name: CGColorSpace.sRGB)!
        ctx.saveGState()
        ctx.clip(to: rect)
        switch background {
        case .solid(let hex):
            let c = CollageColorHex.color(hex)
            ctx.setFillColor(c.cgColor)
            ctx.fill(rect)

        case .gradient(let startHex, let endHex, let angleDeg):
            let c1 = CollageColorHex.color(startHex).cgColor
            let c2 = CollageColorHex.color(endHex).cgColor
            if let grad = CGGradient(colorsSpace: cs, colors: [c1, c2] as CFArray, locations: [0, 1]) {
                let rad = angleDeg * .pi / 180.0
                let cx = rect.midX, cy = rect.midY
                let radius = hypot(rect.width, rect.height) * 0.5
                let start = CGPoint(x: cx - cos(rad) * radius, y: cy - sin(rad) * radius)
                let end = CGPoint(x: cx + cos(rad) * radius, y: cy + sin(rad) * radius)
                ctx.drawLinearGradient(grad, start: start, end: end, options: [.drawsBeforeStartLocation, .drawsAfterEndLocation])
            }

        case .paper(let style):
            if style.usesLayeredTexture {
                let surface = forExport || !Thread.isMainThread
                    ? CollagePaperSurface.load(style) : CollagePaperSurface.forPreview(style)
                if let surface {
                    surface.draw(in: ctx, rect: rect)
                } else {
                    ctx.setFillColor(CollageColorHex.color(style.baseHex).cgColor)
                    ctx.fill(rect)
                    if forExport { didFailDecode?.pointee = true }
                }
            } else if let tex = CollageBackgrounds.legacyPaperTexture(
                style: style, size: forExport ? rect.size : CGSize(width: min(960, rect.width * 2), height: min(960, rect.height * 2))
            ) {
                ctx.interpolationQuality = .high
                ctx.draw(tex, in: rect)
            } else {
                ctx.setFillColor(CollageColorHex.color(style.baseHex).cgColor)
                ctx.fill(rect)
            }

        case .image(let url):
            let maxPx = forExport ? Int(max(rect.width, rect.height).rounded()) : 1200
            if let bg = loadCGImage(url: url, maxPixel: max(1000, maxPx), useCache: !forExport) {
                let imgSize = CGSize(width: bg.width, height: bg.height)
                let placement = CollageCropMath.placement(imageSize: imgSize, in: rect,
                                                          fitMode: .fill, contentScale: 1.0, contentOffset: .zero)
                ctx.interpolationQuality = .high
                ctx.draw(bg, in: placement.drawRect)
            } else {
                if forExport { didFailDecode?.pointee = true }
                ctx.setFillColor(CollageColorHex.color("#F3EDE0").cgColor)
                ctx.fill(rect)
            }
        }
        ctx.restoreGState()
    }

    // MARK: - 绘制单个照片相框（pxScale = 当前绘制画布宽 / 1×导出画布宽，保证界面与导出 1:1 精确一致！）

    static func drawItem(
        _ item: CollageItem,
        inFrame topLeftFrame: CGRect,
        canvasHeight: CGFloat,
        pxScale: CGFloat,
        in ctx: CGContext,
        forExport: Bool,
        overrideStroke: CollageStrokePreset? = nil,
        overrideStrokeHex: String? = nil,
        overrideCornerRadius: CGFloat? = nil,
        pageFilm: CollageFilmSpec? = nil,
        thumbnail: Bool = false,
        showPlaceholder: Bool = false,
        didFailDecode: UnsafeMutablePointer<Bool>? = nil
    ) {
        let cgFrame = CGRect(
            x: topLeftFrame.minX,
            y: canvasHeight - topLeftFrame.maxY,
            width: topLeftFrame.width,
            height: topLeftFrame.height
        )
        // 空相框：导出、复制、预览里什么都不画；只有编辑画布和缩略图里画出编号。
        if item.isPlaceholder {
            if showPlaceholder {
                drawPlaceholder(item, cgFrame: cgFrame, pxScale: pxScale,
                                cornerRadius: overrideCornerRadius ?? item.cornerRadius, in: ctx, hint: !thumbnail)
            }
            return
        }
        let cornerR = max(0, min(min(cgFrame.width, cgFrame.height) * 0.48,
                                 (overrideCornerRadius ?? item.cornerRadius) * pxScale))
        let shapeKind = item.shapeLayer?.kind ?? .rectangle
        let strokePreset = overrideStroke ?? item.strokePreset
        let hasCustomShapeStroke = item.shapeLayer != nil && (item.shapeLayer?.strokeWidth ?? 0) > 0.05
        let strokeHex: String = {
            if let overrideStrokeHex { return overrideStrokeHex }
            if hasCustomShapeStroke, let s = item.shapeLayer { return s.strokeHex }
            return item.strokeColorHex
        }()
        let strokeW: CGFloat = {
            if let overrideStroke { return overrideStroke.exportPixels * pxScale }
            if hasCustomShapeStroke, let s = item.shapeLayer { return s.strokeWidth * pxScale }
            return strokePreset.exportPixels * pxScale
        }()
        let isDashed = item.shapeLayer?.dashed == true

        let viewEdge = max(cgFrame.width, cgFrame.height) * item.contentScale
        let neededMaxPx = forExport
            ? max(1600, min(6000, Int((viewEdge * 1.25).rounded())))
            : (viewEdge <= 95 ? 200 : (viewEdge < 190 ? 384 : 1200))
        let cgImg: CGImage? = {
            if item.textLayer != nil || item.isShapeOnly { return nil }
            if !forExport { return preview(item, maxPixel: neededMaxPx, pageFilm: pageFilm) }
            let pixels = thumbnail ? min(512, max(96, Int(viewEdge * 1.5))) : neededMaxPx
            guard let cg = loadCGImage(url: item.url, maxPixel: pixels, useCache: thumbnail) else { return nil }
            return applyItemEffects(cg, item: item, pageFilm: pageFilm)
        }()

        ctx.saveGState()
        let opacity = max(0, min(1, item.opacity ?? 1))
        let needsGroup = item.shadowEnabled || (opacity < 1 && strokeW > 0.1)
        if opacity < 1 { ctx.setAlpha(opacity) }
        if abs(item.rotationDegrees) > 0.05 {
            ctx.translateBy(x: cgFrame.midX, y: cgFrame.midY)
            ctx.rotate(by: -item.rotationDegrees * .pi / 180.0)
            ctx.translateBy(x: -cgFrame.midX, y: -cgFrame.midY)
        }

        // 按图层实际内容投影。先铺一块深色相框会填死透明素材、文字和「完整显示」的留空。
        if item.shadowEnabled {
            let cs = CGColorSpace(name: CGColorSpace.sRGB)!
            ctx.setShadow(offset: CGSize(width: 0, height: -10.0 * pxScale),
                          blur: 32.0 * pxScale,
                          color: CGColor(colorSpace: cs, components: [0, 0, 0, 0.24])!)
        }
        if needsGroup {
            let pad = item.shadowEnabled ? 80 * pxScale : max(2, strokeW)
            ctx.beginTransparencyLayer(in: cgFrame.insetBy(dx: -pad, dy: -pad), auxiliaryInfo: nil)
        }

        // 直线矢量形状：直接沿水平中线绘制，支持粗细、颜色、虚线与旋转
        if shapeKind == .line {
            let lineW = max(1, (item.shapeLayer?.strokeWidth ?? 4) * pxScale)
            let lineHex = item.shapeLayer?.strokeHex ?? item.strokeColorHex
            let linePath = shapeKind.cgPath(in: cgFrame, cornerRadius: 0)
            ctx.saveGState()
            ctx.addPath(linePath)
            ctx.setStrokeColor(CollageColorHex.color(lineHex).cgColor)
            ctx.setLineWidth(lineW)
            ctx.setLineCap(.round)
            if isDashed { ctx.setLineDash(phase: 0, lengths: [lineW * 3.0, lineW * 2.0]) }
            ctx.strokePath()
            ctx.restoreGState()
            if needsGroup { ctx.endTransparencyLayer() }
            ctx.restoreGState()
            return
        }

        let framePath = shapeKind.cgPath(in: cgFrame, cornerRadius: cornerR)

        ctx.saveGState()
        ctx.addPath(framePath)
        ctx.clip()

        if let layer = item.textLayer {
            if item.isFlippedH || item.isFlippedV {
                ctx.saveGState()
                ctx.translateBy(x: cgFrame.midX, y: cgFrame.midY)
                ctx.scaleBy(x: item.isFlippedH ? -1 : 1, y: item.isFlippedV ? -1 : 1)
                ctx.translateBy(x: -cgFrame.midX, y: -cgFrame.midY)
                layer.draw(in: ctx, rect: cgFrame)
                ctx.restoreGState()
            } else {
                layer.draw(in: ctx, rect: cgFrame)
            }
        } else if item.isShapeOnly {
            if let shape = item.shapeLayer, let fillHex = shape.fillHex, shape.fillOpacity > 0.005 {
                let fillAlpha = max(0, min(1, shape.fillOpacity))
                ctx.setFillColor(CollageColorHex.color(fillHex).withAlphaComponent(fillAlpha).cgColor)
                ctx.fill(cgFrame)
            }
        } else if let img = cgImg {
            let turns = item.turnsNormalized
            let imgSize = turns % 2 == 1 ? CGSize(width: img.height, height: img.width)
                : CGSize(width: img.width, height: img.height)
            let cgOffset = CGPoint(x: item.contentOffset.x, y: -item.contentOffset.y)
            let placement = CollageCropMath.placement(
                imageSize: imgSize,
                in: cgFrame,
                fitMode: item.fitMode,
                contentScale: item.contentScale,
                contentOffset: cgOffset
            )
            ctx.interpolationQuality = .high
            if turns == 0 && !item.isFlippedH && !item.isFlippedV {
                ctx.draw(img, in: placement.drawRect)
            } else {
                // 翻转与 90° 旋转都绕照片自身的中心，平移构图仍按屏幕方向走。
                let dr = placement.drawRect
                ctx.saveGState()
                ctx.translateBy(x: dr.midX, y: dr.midY)
                ctx.scaleBy(x: item.isFlippedH ? -1 : 1, y: item.isFlippedV ? -1 : 1)
                if turns != 0 { ctx.rotate(by: -CGFloat(turns) * .pi / 2) }
                let w = turns % 2 == 1 ? dr.height : dr.width
                let h = turns % 2 == 1 ? dr.width : dr.height
                ctx.draw(img, in: CGRect(x: -w / 2, y: -h / 2, width: w, height: h))
                ctx.restoreGState()
            }
        } else {
            if forExport { didFailDecode?.pointee = true }
            ctx.setFillColor(NSColor(white: 0.18, alpha: 1).cgColor)
            ctx.fill(cgFrame)
        }
        ctx.restoreGState()

        if strokeW > 0.1 {
            ctx.saveGState()
            let inset = strokeW * 0.5
            let sr = cgFrame.insetBy(dx: inset, dy: inset)
            let cr = max(0, cornerR - inset)
            let strokePath = shapeKind.cgPath(in: sr, cornerRadius: cr)
            ctx.addPath(strokePath)
            ctx.setStrokeColor(CollageColorHex.color(strokeHex).cgColor)
            ctx.setLineWidth(strokeW)
            ctx.setLineJoin(.round)
            if isDashed { ctx.setLineDash(phase: 0, lengths: [strokeW * 3.0, strokeW * 2.0]) }
            ctx.strokePath()
            ctx.restoreGState()
        }

        if needsGroup { ctx.endTransparencyLayer() }
        ctx.restoreGState()
    }

    // MARK: - 离屏完整成品渲染（1× 严格真实像素）

    static func renderFinalCGImage(
        state: CollageDocumentState,
        highResScale: CGFloat = 1.0,
        allowMissingFallback: Bool = false,
        thumbnail: Bool = false,
        scope: OutputScope = .canvas,
        targetSize: CGSize? = nil,
        showPlaceholders: Bool = false
    ) -> CGImage? {
        if !allowMissingFallback && !missingSourceURLs(in: state, scope: scope).isEmpty {
            return nil
        }
        let eff = outputSize(for: state, scope: scope, highResScale: highResScale, targetSize: targetSize)
        guard eff.size.width > 0, eff.size.height > 0 else { return nil }
        let shrink = thumbnail ? min(1, 360 / max(eff.size.width, eff.size.height)) : 1
        let w = max(1, Int((eff.size.width * shrink).rounded()))
        let h = max(1, Int((eff.size.height * shrink).rounded()))
        let transparent: Bool
        switch scope {
        case .canvas: transparent = false
        case .transparentCanvas: transparent = true
        case .selection(let items, let white):
            return renderSelectionCGImage(items: items, in: state, highResScale: highResScale,
                white: white, allowMissingFallback: allowMissingFallback, thumbnail: thumbnail,
                size: CGSize(width: w, height: h), factor: eff.scaleFactor * shrink)
        }
        guard let cs = CGColorSpace(name: CGColorSpace.sRGB),
              let ctx = CGContext(
                data: nil, width: w, height: h,
                bitsPerComponent: 8, bytesPerRow: w * 4, space: cs,
                bitmapInfo: (transparent ? CGImageAlphaInfo.premultipliedLast : .noneSkipLast).rawValue
              ) else { return nil }

        ctx.interpolationQuality = .high
        ctx.setAllowsAntialiasing(true)
        ctx.setShouldAntialias(true)

        let fullRect = CGRect(x: 0, y: 0, width: CGFloat(w), height: CGFloat(h))
        let pxScale = highResScale * eff.scaleFactor * shrink
        var hadDecodeFailure = false

        if transparent {
            ctx.clear(fullRect)
        } else {
            drawBackground(state.background, in: ctx, rect: fullRect, forExport: true, didFailDecode: &hadDecodeFailure)
        }
        if let layer = state.masterLayer {
            drawMasterLayer(layer, page: state, in: ctx, rect: fullRect, transparent: transparent,
                            allowMissingFallback: allowMissingFallback, didFailDecode: &hadDecodeFailure)
        }

        switch state.mode {
        case .template:
            let spec = state.activeTemplateSpec
            let rects = CollageTemplates.resolvedCellRects(
                for: spec,
                in: fullRect,
                marginH: state.templateMarginH * pxScale,
                marginV: state.templateMarginV * pxScale,
                spacingH: state.templateSpacingH * pxScale,
                spacingV: state.templateSpacingV * pxScale
            )
            for (idx, cellRect) in rects.enumerated() {
                guard idx < state.templateItems.count, let item = state.templateItems[idx] else { continue }
                drawItem(
                    item,
                    inFrame: cellRect,
                    canvasHeight: fullRect.height,
                    pxScale: pxScale,
                    in: ctx,
                    forExport: true,
                    overrideStroke: state.templateStroke,
                    overrideStrokeHex: state.templateStrokeColorHex,
                    overrideCornerRadius: state.templateCornerRadius,
                    pageFilm: state.pageFilm,
                    thumbnail: thumbnail, showPlaceholder: showPlaceholders, didFailDecode: &hadDecodeFailure
                )
            }

        case .freeform:
            for item in state.freeformItems {
                let pxRect = CGRect(
                    x: item.frame.minX * fullRect.width,
                    y: item.frame.minY * fullRect.height,
                    width: item.frame.width * fullRect.width,
                    height: item.frame.height * fullRect.height
                )
                drawItem(
                    item,
                    inFrame: pxRect,
                    canvasHeight: fullRect.height,
                    pxScale: pxScale,
                    in: ctx,
                    forExport: true,
                    pageFilm: state.pageFilm,
                    thumbnail: thumbnail, showPlaceholder: showPlaceholders, didFailDecode: &hadDecodeFailure
                )
            }

        case .strip:
            let layout = stripLayout(for: state, highResScale: highResScale)
            let sx = fullRect.width / max(1, layout.canvasSize.width)
            let sy = fullRect.height / max(1, layout.canvasSize.height)
            let stripPxScale = highResScale * min(sx, sy)
            for (idx, rawRect) in layout.itemRects.enumerated() {
                guard idx < state.stripItems.count else { continue }
                let scaledRect = CGRect(
                    x: rawRect.minX * sx,
                    y: rawRect.minY * sy,
                    width: rawRect.width * sx,
                    height: rawRect.height * sy
                )
                drawItem(
                    state.stripItems[idx],
                    inFrame: scaledRect,
                    canvasHeight: fullRect.height,
                    pxScale: stripPxScale,
                    in: ctx,
                    forExport: true,
                    overrideStroke: state.stripStroke,
                    overrideStrokeHex: state.stripStrokeColorHex,
                    overrideCornerRadius: state.stripCornerRadius,
                    pageFilm: state.pageFilm,
                    thumbnail: thumbnail, showPlaceholder: showPlaceholders, didFailDecode: &hadDecodeFailure
                )
            }
        }

        if !allowMissingFallback && hadDecodeFailure {
            return nil
        }
        return ctx.makeImage()
    }

    /// 面板预览和最终成品共用旋转、阴影、画布外内容的边界。
    private static func selectionBounds(_ items: [CollageItem], in state: CollageDocumentState,
                                        highResScale: CGFloat) -> CGRect {
        let fullSize = canvasPixelSize(for: state, highResScale: highResScale)
        let toPixels = CGAffineTransform(scaleX: fullSize.width, y: fullSize.height)
        var bounds = CGRect.null
        for item in items {
            let frame = item.frame.applying(toPixels)
            var visual = frame
            if abs(item.rotationDegrees) > 0.05 {
                let radians = item.rotationDegrees * .pi / 180
                let c = abs(cos(radians)), s = abs(sin(radians))
                let w = frame.width * c + frame.height * s
                let h = frame.width * s + frame.height * c
                visual = CGRect(x: frame.midX - w / 2, y: frame.midY - h / 2, width: w, height: h)
            }
            if item.shadowEnabled {
                let pad = 80 * highResScale
                visual = visual.insetBy(dx: -pad, dy: -pad)
            }
            bounds = bounds.union(visual)
        }
        return bounds
    }

    /// 自定义尺寸由宽或高等比推算，按实际输出像素重绘，避免放大已经合成的位图。
    static func outputSize(for state: CollageDocumentState, scope: OutputScope,
                           highResScale: CGFloat = 1, targetSize: CGSize? = nil)
        -> (size: CGSize, scaleFactor: CGFloat, wasCapped: Bool) {
        let raw: CGSize
        let minEdge: CGFloat
        if case .selection(let items, _) = scope {
            raw = selectionBounds(items, in: state, highResScale: highResScale).size
            minEdge = 1
        } else {
            raw = canvasPixelSize(for: state, highResScale: highResScale)
            minEdge = 64
        }
        guard raw.width.isFinite, raw.height.isFinite, raw.width > 0, raw.height > 0 else {
            return (.zero, 0, false)
        }
        guard let targetSize else { return cappedSize(raw, minEdge: minEdge) }
        guard targetSize.width.isFinite, targetSize.height.isFinite, targetSize.width >= 1, targetSize.height >= 1 else {
            return (.zero, 0, false)
        }
        let out = cappedSize(targetSize, minEdge: 1)
        let scale = raw.width >= raw.height ? out.size.width / raw.width : out.size.height / raw.height
        return (out.size, scale, out.wasCapped)
    }

    private static func renderSelectionCGImage(
        items: [CollageItem], in state: CollageDocumentState, highResScale: CGFloat, white: Bool,
        allowMissingFallback: Bool, thumbnail: Bool, size: CGSize, factor: CGFloat
    ) -> CGImage? {
        guard state.mode == .freeform, !items.isEmpty else { return nil }
        let fullSize = canvasPixelSize(for: state, highResScale: highResScale)
        let toPixels = CGAffineTransform(scaleX: fullSize.width, y: fullSize.height)
        let bounds = selectionBounds(items, in: state, highResScale: highResScale)
        let w = Int(size.width), h = Int(size.height)
        guard let cs = CGColorSpace(name: CGColorSpace.sRGB),
              let ctx = CGContext(
                data: nil, width: w, height: h,
                bitsPerComponent: 8, bytesPerRow: w * 4, space: cs,
                bitmapInfo: (white ? CGImageAlphaInfo.noneSkipLast : .premultipliedLast).rawValue
              ) else { return nil }

        ctx.interpolationQuality = .high
        ctx.setAllowsAntialiasing(true)
        ctx.setShouldAntialias(true)
        var hadDecodeFailure = false

        let rect = CGRect(origin: .zero, size: size)
        if white {
            ctx.setFillColor(CGColor(gray: 1, alpha: 1))
            ctx.fill(rect)
        } else {
            ctx.clear(rect)
        }

        for item in items {
            let localRect = item.frame.applying(toPixels)
                .offsetBy(dx: -bounds.minX, dy: -bounds.minY)
                .applying(CGAffineTransform(scaleX: factor, y: factor))
            drawItem(
                item,
                inFrame: localRect,
                canvasHeight: CGFloat(h),
                pxScale: highResScale * factor,
                in: ctx,
                forExport: true,
                pageFilm: state.pageFilm,
                thumbnail: thumbnail, didFailDecode: &hadDecodeFailure
            )
        }
        if !allowMissingFallback && hadDecodeFailure {
            return nil
        }
        return ctx.makeImage()
    }

    static func write(cgImage: CGImage, to url: URL, format: ExportFormat, jpegQuality: CGFloat = 0.94) -> Bool {
        guard let dest = CGImageDestinationCreateWithURL(url as CFURL, format.uti, 1, nil) else { return false }
        var props: [CFString: Any] = [:]
        if format == .jpeg || format == .heic {
            props[kCGImageDestinationLossyCompressionQuality] = max(0.5, min(1.0, jpegQuality))
        }
        CGImageDestinationAddImage(dest, cgImage, props.isEmpty ? nil : (props as CFDictionary))
        return CGImageDestinationFinalize(dest)
    }

    static func encoded(_ image: CGImage, as uti: CFString) -> Data? {
        let buffer = NSMutableData()
        guard let destination = CGImageDestinationCreateWithData(buffer, uti, 1, nil) else { return nil }
        CGImageDestinationAddImage(destination, image, nil)
        return CGImageDestinationFinalize(destination) ? buffer as Data : nil
    }

    /// 先在渲染队列编码。网页读取 PNG，部分 Mac 软件优先读取 TIFF，两者必须来自同一张位图。
    struct ClipboardImage {
        let width: Int, height: Int
        private let type: NSPasteboard.PasteboardType
        private let data: Data
        private let tiff: Data?

        init?(_ image: CGImage, jpeg: Bool) {
            let format: ExportFormat = jpeg ? .jpeg : .png
            guard let bytes = encoded(image, as: format.uti) else { return nil }
            width = image.width
            height = image.height
            type = NSPasteboard.PasteboardType(format.uti as String)
            data = bytes
            // 超大图只留 PNG，避免剪贴板里再放一份几百 MB 的 TIFF。
            tiff = image.width * image.height <= 30_000_000 ? encoded(image, as: "public.tiff" as CFString) : nil
        }

        func write(to board: NSPasteboard) -> Bool {
            let item = NSPasteboardItem()
            guard item.setData(data, forType: type) else { return false }
            if let tiff { item.setData(tiff, forType: .tiff) }
            board.clearContents()
            return board.writeObjects([item])
        }
    }
}
