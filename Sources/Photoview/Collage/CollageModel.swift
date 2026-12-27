import AppKit
import Foundation

/// 拼图工作台 Pro 权限桥接（同时兼容开源版与 Pro 版编译）
enum CollageProGate {
    static var isUnlocked: Bool {
        #if FLIPIC_PRO
        return License.isUnlocked
        #else
        return true
        #endif
    }

    static func require(in window: NSWindow?, _ action: @escaping () -> Void) {
        #if FLIPIC_PRO
        License.require(L10n.t("pro.f.collage", "拼图工作台（底图自由拼与成品复用）"), in: window, action)
        #else
        action()
        #endif
    }
}

/// 三大拼图模式
enum CollageMode: Int, CaseIterable, Codable {
    case template = 0   // 模板网格（内置版式 + 自定义 M×N 网格 + 边距/圆角）
    case freeform = 1   // 底图自由拼（多选框选 + 局部模板 + 编组 + 对齐分布 + InDesign 框图分离，Pro）
    case strip = 2      // 长图拼接（竖拼 / 横拼 + 边距/缝隙/圆角 + 成品盒复用）

    var title: String {
        switch self {
        case .template: return L10n.t("collage.mode.template", "模板网格")
        case .freeform: return L10n.t("collage.mode.freeform", "底图自由拼")
        case .strip:    return L10n.t("collage.mode.strip", "长图拼接")
        }
    }

    var isPro: Bool { self == .freeform }
}

/// 画布比例预设（所有预设均保证短边 >= 2160px，彻底避免被低清网图底图拉糊）
enum CollageCanvasPreset: String, CaseIterable, Codable {
    case r3x4   // 小红书 / 朋友圈竖图
    case r4x5   // Instagram 竖图
    case r1x1   // 方形 / 九宫格
    case r2x3   // 竖版全画幅 / 相册
    case r3x2   // 横版全画幅 / 相册
    case r16x9  // 横版海报 / 电影
    case r9x16  // 手机全屏海报
    case followBackground // 跟随底图比例（短边保底 >= 2160px）
    case custom // 自定义画布像素宽高（300...12000 px）

    static let minCustomSide: Int = 300
    static let maxCustomSide: Int = 12000

    var label: String {
        switch self {
        case .r3x4: return "3:4"
        case .r4x5: return "4:5"
        case .r1x1: return "1:1"
        case .r2x3: return "2:3"
        case .r3x2: return "3:2"
        case .r16x9: return "16:9"
        case .r9x16: return "9:16"
        case .followBackground: return L10n.t("collage.ratio.followBg", "跟随底图")
        case .custom: return L10n.t("collage.ratio.custom", "自定义")
        }
    }

    var subtitle: String {
        switch self {
        case .r3x4: return L10n.t("collage.ratio.3x4", "3:4 竖图")
        case .r4x5: return L10n.t("collage.ratio.4x5", "4:5 竖图")
        case .r1x1: return L10n.t("collage.ratio.1x1", "1:1 方形")
        case .r2x3: return L10n.t("collage.ratio.2x3", "2:3 竖画册")
        case .r3x2: return L10n.t("collage.ratio.3x2", "3:2 横画册")
        case .r16x9: return L10n.t("collage.ratio.16x9", "16:9 横海报")
        case .r9x16: return L10n.t("collage.ratio.9x16", "9:16 竖海报")
        case .followBackground: return L10n.t("collage.ratio.followBg", "跟随底图")
        case .custom: return L10n.t("collage.ratio.customSub", "自定义宽 × 高")
        }
    }

    /// 导出 1× 基准像素尺寸（单位与界面所有 px 参数 1:1 严格一致！）
    func pixelSize(backgroundAspect: CGFloat? = nil, customSize: CGSize? = nil, highResScale: CGFloat = 1.0) -> CGSize {
        let base: CGSize
        switch self {
        case .r3x4:  base = CGSize(width: 2160, height: 2880)
        case .r4x5:  base = CGSize(width: 2160, height: 2700)
        case .r1x1:  base = CGSize(width: 2400, height: 2400)
        case .r2x3:  base = CGSize(width: 2160, height: 3240)
        case .r3x2:  base = CGSize(width: 3240, height: 2160)
        case .r16x9: base = CGSize(width: 3200, height: 1800)
        case .r9x16: base = CGSize(width: 1800, height: 3200)
        case .followBackground:
            let ar = max(0.35, min(2.8, backgroundAspect ?? 0.75))
            if ar <= 1.0 {
                let w: CGFloat = 2160
                base = CGSize(width: w, height: (w / ar).rounded())
            } else {
                let h: CGFloat = 2160
                base = CGSize(width: (h * ar).rounded(), height: h)
            }
        case .custom:
            let lo = CGFloat(Self.minCustomSide), hi = CGFloat(Self.maxCustomSide)
            let w = min(hi, max(lo, (customSize?.width ?? 2400).rounded()))
            let h = min(hi, max(lo, (customSize?.height ?? 1800).rounded()))
            base = CGSize(width: w, height: h)
        }
        return CGSize(width: (base.width * highResScale).rounded(),
                      height: (base.height * highResScale).rounded())
    }
}

/// 单张相框比例锁定
enum CollageFrameAspect: String, CaseIterable, Codable {
    case free
    case original
    case r1x1
    case r3x4
    case r4x5
    case r2x3
    case r3x2
    case r16x9
    case r9x16

    var label: String {
        switch self {
        case .free:     return L10n.t("collage.frameRatio.free", "自由")
        case .original: return L10n.t("collage.frameRatio.orig", "原图")
        case .r1x1:     return "1:1"
        case .r3x4:     return "3:4"
        case .r4x5:     return "4:5"
        case .r2x3:     return "2:3"
        case .r3x2:     return "3:2"
        case .r16x9:    return "16:9"
        case .r9x16:    return "9:16"
        }
    }

    func ratio(imageAspect: CGFloat) -> CGFloat? {
        switch self {
        case .free:     return nil
        case .original: return max(0.1, imageAspect)
        case .r1x1:     return 1.0
        case .r3x4:     return 3.0 / 4.0
        case .r4x5:     return 4.0 / 5.0
        case .r2x3:     return 2.0 / 3.0
        case .r3x2:     return 3.0 / 2.0
        case .r16x9:    return 16.0 / 9.0
        case .r9x16:    return 9.0 / 16.0
        }
    }
}

/// 相框内照片填充模式
enum CollageFitMode: Int, Codable, Equatable {
    case fill = 0   // 填满相框（InDesign 经典：严格防脱框夹紧）
    case fit = 1    // 完整显示（不裁切）
}

/// 精简描边预设（真实 1× 导出像素值，界面显示与实际导出 1:1 完全一致！）
enum CollageStrokePreset: Int, CaseIterable, Codable {
    case none = 0
    case thin = 2    // 2 px（在 2160px 高清图上清晰精致的黑细边）
    case medium = 4  // 4 px
    case bold = 8    // 8 px

    var label: String {
        switch self {
        case .none:   return L10n.t("collage.stroke.none", "无")
        case .thin:   return "2 px"
        case .medium: return "4 px"
        case .bold:   return "8 px"
        }
    }

    /// 1× 导出画布下的真实像素宽度
    var exportPixels: CGFloat {
        CGFloat(rawValue)
    }
}

/// 精简描边色板（黑边默认第一顺位）
enum CollageStrokeColor: String, CaseIterable, Codable, Equatable {
    case black = "#141414"
    case white = "#FFFFFF"
    case gold  = "#C8A97E"
    case gray  = "#8C8C8C"

    var nsColor: NSColor { CollageColorHex.color(rawValue) }
}

/// 十六进制颜色辅助
enum CollageColorHex {
    static func color(_ hex: String) -> NSColor {
        let s = hex.trimmingCharacters(in: CharacterSet(charactersIn: "# "))
        guard s.count == 6, let v = UInt32(s, radix: 16) else { return .white }
        let r = CGFloat((v >> 16) & 0xFF) / 255.0
        let g = CGFloat((v >> 8) & 0xFF) / 255.0
        let b = CGFloat(v & 0xFF) / 255.0
        return NSColor(srgbRed: r, green: g, blue: b, alpha: 1.0)
    }

    static func hex(of color: NSColor) -> String {
        let c = color.usingColorSpace(.sRGB) ?? color
        let r = Int(round(max(0, min(1, c.redComponent)) * 255))
        let g = Int(round(max(0, min(1, c.greenComponent)) * 255))
        let b = Int(round(max(0, min(1, c.blueComponent)) * 255))
        return String(format: "#%02X%02X%02X", r, g, b)
    }
}

/// 画布基底类型
enum CollageBackground: Equatable, Codable {
    case solid(String)                           // hex e.g. "#FFFFFF"
    case gradient(String, String, CGFloat)       // startHex, endHex, angleDeg
    case paper(CollagePaperStyle)                // 0 体积程序化高清艺术纸纹
    case image(URL)                              // 用户本地底图库图片

    var isPro: Bool {
        switch self {
        case .solid, .gradient: return false
        case .paper, .image:    return true
        }
    }

    var canRemove: Bool {
        if case .solid = self { return false }
        return true
    }
}

/// 纸纹样式的原始值同时用于草稿和程序纹理的固定种子。
enum CollagePaperStyle: String, CaseIterable, Codable {
    case xuanWarm     // 暖白手抄宣纸
    case cottonWhite  // 细腻棉质画册纸
    case linenSand    // 浅沙亚麻织纹
    case darkroom     // 哑光暗房颗粒
    case kraft, watercolor, bookcloth, emboss, plaster, marble, gilded, leather
    case goldFu, brocadeXi, plumXi, jadeFu, roseXi, pearlXi

    var isFestive: Bool {
        switch self {
        case .goldFu, .brocadeXi, .plumXi, .jadeFu, .roseXi, .pearlXi: return true
        default: return false
        }
    }

    var usesLayeredTexture: Bool {
        switch self {
        case .xuanWarm, .cottonWhite, .linenSand, .darkroom: return false
        default: return true
        }
    }

    var title: String {
        switch self {
        case .xuanWarm:    return L10n.t("collage.paper.xuan", "手抄宣纸")
        case .cottonWhite: return L10n.t("collage.paper.cotton", "棉质画册")
        case .linenSand:   return L10n.t("collage.paper.linen", "浅沙亚麻")
        case .darkroom:    return L10n.t("collage.paper.darkroom", "暗房哑黑")
        case .kraft:       return L10n.t("collage.paper.kraft", "原色牛皮纸")
        case .watercolor:  return L10n.t("collage.paper.watercolor", "雾蓝水彩")
        case .bookcloth:   return L10n.t("collage.paper.bookcloth", "青灰书布")
        case .emboss:      return L10n.t("collage.paper.emboss", "象牙压纹")
        case .plaster:     return L10n.t("collage.paper.plaster", "杏粉灰泥")
        case .marble:      return L10n.t("collage.paper.marble", "云灰大理石")
        case .gilded:      return L10n.t("collage.paper.gilded", "朱砂洒金")
        case .leather:     return L10n.t("collage.paper.leather", "靛蓝皮纹")
        case .goldFu:      return L10n.t("collage.paper.goldFu", "鎏金福纸")
        case .brocadeXi:   return L10n.t("collage.paper.brocadeXi", "锦缎双喜")
        case .plumXi:      return L10n.t("collage.paper.plumXi", "梅花报喜")
        case .jadeFu:      return L10n.t("collage.paper.jadeFu", "碧玉团福")
        case .roseXi:      return L10n.t("collage.paper.roseXi", "桃粉喜笺")
        case .pearlXi:     return L10n.t("collage.paper.pearlXi", "珠光双喜")
        }
    }

    var baseHex: String {
        switch self {
        case .xuanWarm:    return "#F3EDE0"
        case .cottonWhite: return "#F8F7F4"
        case .linenSand:   return "#E9E1D2"
        case .darkroom:    return "#1A1A1D"
        case .kraft:       return "#CBA678"
        case .watercolor:  return "#D3E2E5"
        case .bookcloth:   return "#788880"
        case .emboss:      return "#EFE9DB"
        case .plaster:     return "#E8C6B5"
        case .marble:      return "#E9E8E4"
        case .gilded:      return "#952F28"
        case .leather:     return "#27364B"
        case .goldFu:      return "#B5221B"
        case .brocadeXi:   return "#821426"
        case .plumXi:      return "#F6EBD7"
        case .jadeFu:      return "#164F49"
        case .roseXi:      return "#EAC0BA"
        case .pearlXi:     return "#F0E6CF"
        }
    }
}

/// 自由画布内局部套用模板类型（支持任意 M×N 网格及杂志不对称局部版式）
enum CollageLocalTemplateKind: Equatable, Codable {
    case grid(cols: Int, rows: Int)
    case editorial(String) // 引用 CollageTemplates.allBuiltIn 的 id（如 ed-1top-2bot / ed-1top-3bot / ed-mixed-4 / ed-mixed-5）

    var title: String {
        switch self {
        case .grid(let c, let r): return "\(c)×\(r)"
        case .editorial(let id):
            return CollageTemplates.allBuiltIn.first { $0.id == id }?.name ?? id
        }
    }

    var spec: CollageTemplateSpec {
        switch self {
        case .grid(let c, let r):
            return CollageTemplates.customGrid(cols: c, rows: r, maxAxis: CollageTemplates.localAxisLimit)
        case .editorial(let id):
            return CollageTemplates.allBuiltIn.first { $0.id == id }
                ?? CollageTemplates.customGrid(cols: 2, rows: 2)
        }
    }
}

/// 组合的参数化布局元信息（让组合在移动、缩放后依然能实时调节横向/纵向真实像素间距！）
struct CollageGroupLayoutMeta: Equatable, Codable {
    var kind: CollageLocalTemplateKind
    /// 横向真实像素间距（1× 导出画布单位）
    var spacingH: CGFloat
    /// 纵向真实像素间距（1× 导出画布单位）
    var spacingV: CGFloat
    /// 组合整体外框（归一化画布坐标）
    var bounds: CGRect
    /// Optional so old saved groups continue to decode with adaptive cells.
    var cellAspect: CollageFrameAspect? = nil
}

/// 非破坏性组合（Figma / InDesign 语义：保留组内每张原图及各自构图/描边参数，不拍扁成位图！）
struct CollageGroup: Equatable, Codable, Identifiable {
    var id: UUID = UUID()
    var name: String
    var layoutMeta: CollageGroupLayoutMeta? = nil
    /// 外层组合 ID。nil = 顶层组合（旧草稿没有这个字段，按单层组合读入）。
    /// 照片的 `groupID` 始终指向最内层组合；层级关系只由这里表达。
    var parentID: UUID? = nil
}

/// 存入成品盒的可复用非破坏性组合载荷（拖回自由画布直接还原为可编辑组合！）
struct CollageReusableGroupPayload: Equatable, Codable {
    var groupName: String
    /// 成员照片（其 frame 已归一化到组合外框 [0, 1]×[0, 1] 内）
    var items: [CollageItem]
    /// 组合原本的物理宽高比（width / height）
    var aspectRatio: CGFloat
    /// 原始参数化局部网格信息（bounds 已归一化为 (0,0,1,1)）
    var layoutMeta: CollageGroupLayoutMeta?
    /// 嵌套组合的完整层级（含最外层，bounds 已归一化到外框）。旧成品盒条目没有此项，按单层组合还原。
    var nestedGroups: [CollageGroup]? = nil
}

/// 拼图页面或单张照片的非破坏性滤镜配置（nil = 未设 / 跟随页面；lookID == "__none__" = 显式覆盖页面滤镜、保持原图）
struct CollageFilmSpec: Equatable, Codable {
    static let explicitNoneID = "__none__"
    var lookID: String
    var strength: Float = 1.0
    var mist: Float?
    var vignette: Float?

    var isExplicitNone: Bool { lookID == Self.explicitNoneID }

    var cacheKey: String {
        let s = Int((min(max(strength, 0), 1) * 100).rounded())
        let m = mist.map { String(Int((min(max($0, 0), 1) * 100).rounded())) } ?? "-"
        let v = vignette.map { String(Int((min(max($0, 0), 1) * 100).rounded())) } ?? "-"
        return "\(lookID)@\(s)_\(m)_\(v)"
    }
}

/// 画布上的单个照片相框项（自由拼、模板格、长图条目统一使用）
struct CollageItem: Equatable, Codable, Identifiable {
    var id: UUID = UUID()
    /// 跨模式稳定的素材实例 ID（与自由拼图层叠放顺序解耦：自由拼重排 z 序、切到长图换图/删图再切回，精准对应原槽位不串图、不重复！）
    var sourceSlotID: UUID = UUID()
    // 兼容旧草稿，未指定时允许编辑、长图铺满可用宽度或高度。
    var locked: Bool?
    var isLocked: Bool { locked == true }
    var stripScale: CGFloat?
    var stripSize: CGFloat { min(1, max(0.1, stripScale ?? 1)) }
    var url: URL
    /// 在 [0, 1] 归一化画布坐标系中的相框位置与尺寸（左上原点，便于跨分辨率无损导出）
    var frame: CGRect
    /// 框内照片缩放倍率（>= 1.0，1.0 表示刚好严丝合缝填满相框）
    var contentScale: CGFloat = 1.0
    /// 框内照片归一化平移偏移（严格限制在 [-1, 1] 之间，对应可用溢出平移区间，100% 防脱框！）
    var contentOffset: CGPoint = .zero
    var fitMode: CollageFitMode = .fill
    var aspectLock: CollageFrameAspect = .free
    // 旧版保存的组合中这几项为空，默认原色、不透明、正常亮度、无滤镜覆盖。
    var opacity: CGFloat?
    var brightness: CGFloat?
    var monochrome: Bool?
    var film: CollageFilmSpec?
    var textLayer: CollageTextLayer?
    var shapeLayer: CollageShapeLayer?
    var strokePreset: CollageStrokePreset = .none
    var strokeColorHex: String = CollageStrokeColor.black.rawValue
    /// 真实 1× 导出画布圆角像素（0...120 px，界面显示与实际导出 1:1 一致！）
    var cornerRadius: CGFloat = 0
    var shadowEnabled: Bool = false
    var rotationDegrees: CGFloat = 0  // -180...180，自由拼整体旋转（顺时针为正）
    /// 水平 / 垂直翻转（框内内容或文字镜像）。nil 兼容旧草稿，等同未翻转。
    var flipH: Bool?
    var flipV: Bool?
    /// 模板格 / 长图条目的框内内容顺时针 90° 旋转次数（0...3）。nil 兼容旧草稿。自由拼用 rotationDegrees。
    var contentTurns: Int?
    /// 多页项目：此图层是从模板页的哪个图层解除锁定而来（页面自己的副本）。nil 表示普通图层。
    var masterSourceID: UUID?
    var imageAspect: CGFloat = 1.5    // 图片自然宽高比（加载后实时更新）
    /// 所属非破坏性组合 ID（nil 表示独立相框）
    var groupID: UUID? = nil
    /// 空相框的编号（我的模板）。只在 url 是占位地址时有意义，旧草稿没有这一项。
    var placeholderNumber: Int? = nil
}

/// 数学防脱框引擎（InDesign "框是框，图是图" 核心数学保证）
enum CollageCropMath {
    struct Placement {
        let drawRect: CGRect
        let maxPanX: CGFloat
        let maxPanY: CGFloat

        /// 当前缩放下是否允许继续平移（若照片严丝合缝贴齐四边且缩放=100%，则返回 false 以提示用户先放大）
        var canPan: Bool { maxPanX > 0.5 || maxPanY > 0.5 }
    }

    static func clampScale(_ scale: CGFloat) -> CGFloat {
        max(1.0, min(5.0, scale.isFinite ? scale : 1.0))
    }

    static func clampOffset(_ offset: CGPoint) -> CGPoint {
        let x = offset.x.isFinite ? max(-1.0, min(1.0, offset.x)) : 0
        let y = offset.y.isFinite ? max(-1.0, min(1.0, offset.y)) : 0
        return CGPoint(x: x, y: y)
    }

    static func placement(
        imageSize: CGSize,
        in frameRect: CGRect,
        fitMode: CollageFitMode,
        contentScale: CGFloat,
        contentOffset: CGPoint
    ) -> Placement {
        guard imageSize.width > 0.5, imageSize.height > 0.5,
              frameRect.width > 0.5, frameRect.height > 0.5 else {
            return Placement(drawRect: frameRect, maxPanX: 0, maxPanY: 0)
        }

        let scale = clampScale(contentScale)
        let off = clampOffset(contentOffset)

        if fitMode == .fit {
            let base = min(frameRect.width / imageSize.width, frameRect.height / imageSize.height)
            let w = imageSize.width * base * scale
            let h = imageSize.height * base * scale
            let maxPanX = max(0, (w - frameRect.width) * 0.5)
            let maxPanY = max(0, (h - frameRect.height) * 0.5)
            let cx = frameRect.midX + off.x * maxPanX
            let cy = frameRect.midY + off.y * maxPanY
            return Placement(drawRect: CGRect(x: cx - w * 0.5, y: cy - h * 0.5, width: w, height: h),
                             maxPanX: maxPanX, maxPanY: maxPanY)
        }

        let base = max(frameRect.width / imageSize.width, frameRect.height / imageSize.height)
        let w = max(frameRect.width, imageSize.width * base * scale)
        let h = max(frameRect.height, imageSize.height * base * scale)
        let maxPanX = max(0, (w - frameRect.width) * 0.5)
        let maxPanY = max(0, (h - frameRect.height) * 0.5)
        let cx = frameRect.midX + off.x * maxPanX
        let cy = frameRect.midY + off.y * maxPanY
        let rect = CGRect(x: cx - w * 0.5, y: cy - h * 0.5, width: w, height: h)
        return Placement(drawRect: rect, maxPanX: maxPanX, maxPanY: maxPanY)
    }

    static func pannedOffset(
        current: CGPoint,
        delta: CGPoint,
        imageSize: CGSize,
        in frameRect: CGRect,
        fitMode: CollageFitMode,
        contentScale: CGFloat
    ) -> CGPoint {
        let p = placement(imageSize: imageSize, in: frameRect, fitMode: fitMode,
                          contentScale: contentScale, contentOffset: current)
        var nx = current.x
        var ny = current.y
        if p.maxPanX > 0.5 { nx += delta.x / p.maxPanX } else { nx = 0 }
        if p.maxPanY > 0.5 { ny += delta.y / p.maxPanY } else { ny = 0 }
        return clampOffset(CGPoint(x: nx, y: ny))
    }
}

/// 模板格子定义（带精确网格行列元信息，彻底杜绝「九宫格中间列变窄」Bug！）
struct CollageTemplateSpec: Identifiable, Equatable {
    let id: String
    let name: String
    let isPro: Bool
    /// 若为规则 M×N 网格则直接记录行列，按扣除 (cols-1)*spacingH 后的净空间严格均分！
    let regularGrid: (cols: Int, rows: Int)?
    /// 每个格子在 [0, 1] 内容区内的相对矩形（左上原点，用于缩略图标与非规则版式）
    let cells: [CGRect]

    var count: Int { cells.count }

    static func == (lhs: CollageTemplateSpec, rhs: CollageTemplateSpec) -> Bool {
        lhs.id == rhs.id && lhs.cells == rhs.cells
    }

    func matchScore(for imageAspects: [CGFloat], canvasAspect: CGFloat) -> CGFloat {
        guard !imageAspects.isEmpty else { return 0 }
        let n = min(cells.count, imageAspects.count)
        var score: CGFloat = 0
        if cells.count == imageAspects.count { score += 2.5 }
        else if cells.count > imageAspects.count { score -= CGFloat(cells.count - imageAspects.count) * 0.45 }
        else { score -= CGFloat(imageAspects.count - cells.count) * 0.35 }

        for i in 0..<n {
            let cell = cells[i]
            let cellAR = (cell.width * canvasAspect) / max(0.01, cell.height)
            let imgAR = max(0.1, imageAspects[i])
            let ratioDiff = max(cellAR / imgAR, imgAR / cellAR)
            score += max(0, 2.0 - ratioDiff)
        }
        return score
    }
}

/// 对齐与分布操作类型（P0 #4）
enum CollageAlignAction {
    case left, centerH, right
    case top, centerV, bottom
}

enum CollageDistributeAction {
    case horizontal, vertical
}

enum CollageUniformSizeAction {
    case width, height, both
}

/// 模板库 + 均分网格算法 + 局部套用模板 + 对齐分布 + 保留构图自动排版
enum CollageTemplates {
    static var allBuiltIn: [CollageTemplateSpec] {
        [
            // ---- 基础网格（免费）----
            gridSpec(id: "grid-1x2", name: L10n.t("collage.tpl.1x2", "上下 2 图"), cols: 1, rows: 2, isPro: false),
            gridSpec(id: "grid-2x1", name: L10n.t("collage.tpl.2x1", "左右 2 图"), cols: 2, rows: 1, isPro: false),
            gridSpec(id: "grid-2x2", name: L10n.t("collage.tpl.2x2", "四宫格 2×2"), cols: 2, rows: 2, isPro: false),
            gridSpec(id: "grid-1x3", name: L10n.t("collage.tpl.1x3", "电影三联 1×3"), cols: 1, rows: 3, isPro: false),
            gridSpec(id: "grid-3x1", name: L10n.t("collage.tpl.3x1", "三栏横排 3×1"), cols: 3, rows: 1, isPro: false),
            gridSpec(id: "grid-2x3", name: L10n.t("collage.tpl.2x3", "六宫格 2×3"), cols: 2, rows: 3, isPro: false),
            gridSpec(id: "grid-3x2", name: L10n.t("collage.tpl.3x2", "六宫格 3×2"), cols: 3, rows: 2, isPro: false),
            gridSpec(id: "grid-3x3", name: L10n.t("collage.tpl.3x3", "九宫格 3×3"), cols: 3, rows: 3, isPro: false),

            // ---- 婚礼 / 极简杂志不对称版式（Pro）----
            CollageTemplateSpec(
                id: "ed-1top-2bot",
                name: L10n.t("collage.tpl.1top2bot", "上 1 大 + 下 2 细节"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 1, height: 0.58),
                    CGRect(x: 0, y: 0.58, width: 0.5, height: 0.42),
                    CGRect(x: 0.5, y: 0.58, width: 0.5, height: 0.42),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-2top-1bot",
                name: L10n.t("collage.tpl.2top1bot", "上 2 细节 + 下 1 大"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 0.5, height: 0.42),
                    CGRect(x: 0.5, y: 0, width: 0.5, height: 0.42),
                    CGRect(x: 0, y: 0.42, width: 1, height: 0.58),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-1left-2right",
                name: L10n.t("collage.tpl.1left2right", "左主右双画册"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 0.62, height: 1),
                    CGRect(x: 0.62, y: 0, width: 0.38, height: 0.5),
                    CGRect(x: 0.62, y: 0.5, width: 0.38, height: 0.5),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-2left-1right",
                name: L10n.t("collage.tpl.2left1right", "左双右主画册"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 0.38, height: 0.5),
                    CGRect(x: 0, y: 0.5, width: 0.38, height: 0.5),
                    CGRect(x: 0.38, y: 0, width: 0.62, height: 1),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-1top-3bot",
                name: L10n.t("collage.tpl.1top3bot", "1 主图 + 3 细节"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 1, height: 0.64),
                    CGRect(x: 0, y: 0.64, width: 1.0 / 3.0, height: 0.36),
                    CGRect(x: 1.0 / 3.0, y: 0.64, width: 1.0 / 3.0, height: 0.36),
                    CGRect(x: 2.0 / 3.0, y: 0.64, width: 1.0 / 3.0, height: 0.36),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-mixed-4",
                name: L10n.t("collage.tpl.mixed4", "横竖混排 4 图"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 0.58, height: 0.56),
                    CGRect(x: 0.58, y: 0, width: 0.42, height: 0.56),
                    CGRect(x: 0, y: 0.56, width: 0.42, height: 0.44),
                    CGRect(x: 0.42, y: 0.56, width: 0.58, height: 0.44),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-mixed-5",
                name: L10n.t("collage.tpl.mixed5", "婚礼画册 5 图"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0, y: 0, width: 0.5, height: 0.54),
                    CGRect(x: 0.5, y: 0, width: 0.5, height: 0.54),
                    CGRect(x: 0, y: 0.54, width: 1.0 / 3.0, height: 0.46),
                    CGRect(x: 1.0 / 3.0, y: 0.54, width: 1.0 / 3.0, height: 0.46),
                    CGRect(x: 2.0 / 3.0, y: 0.54, width: 1.0 / 3.0, height: 0.46),
                ]
            ),
            CollageTemplateSpec(
                id: "ed-editorial-stagger",
                name: L10n.t("collage.tpl.stagger2", "双图留白杂志"),
                isPro: true,
                regularGrid: nil,
                cells: [
                    CGRect(x: 0.04, y: 0.04, width: 0.54, height: 0.62),
                    CGRect(x: 0.46, y: 0.34, width: 0.50, height: 0.62),
                ]
            ),
        ]
    }

    static let localAxisLimit = 36

    static func customGrid(cols: Int, rows: Int, maxAxis: Int = 6) -> CollageTemplateSpec {
        let c = max(1, min(maxAxis, cols))
        let r = max(1, min(maxAxis, rows))
        return gridSpec(id: "custom-\(c)x\(r)", name: "\(c)×\(r)", cols: c, rows: r, isPro: false)
    }

    private static func gridSpec(id: String, name: String, cols: Int, rows: Int, isPro: Bool) -> CollageTemplateSpec {
        var cells: [CGRect] = []
        let cw = 1.0 / CGFloat(cols)
        let ch = 1.0 / CGFloat(rows)
        for row in 0..<rows {
            for col in 0..<cols {
                cells.append(CGRect(x: CGFloat(col) * cw, y: CGFloat(row) * ch, width: cw, height: ch))
            }
        }
        return CollageTemplateSpec(id: id, name: name, isPro: isPro, regularGrid: (cols, rows), cells: cells)
    }

    // Prefer compact layouts with no empty cells. A single row and column
    // have their own buttons in the inspector.
    static func recommendedLocalTemplates(for count: Int) -> [CollageLocalTemplateKind] {
        guard count > 1, count <= localAxisLimit * localAxisLimit else { return [] }
        var layouts: [CollageLocalTemplateKind] = []
        if count <= localAxisLimit {
            layouts = [.grid(cols: count, rows: 1), .grid(cols: 1, rows: count)]
        }
        let minCols = Int(ceil(sqrt(Double(count))))
        let exact = (minCols...localAxisLimit).first { count % $0 == 0 && count / $0 >= 2 }
        let c = exact ?? minCols
        let r = (count + c - 1) / c
        if r > 1 {
            layouts.append(.grid(cols: c, rows: r))
            if r != c { layouts.append(.grid(cols: r, rows: c)) }
        }
        switch count {
        case 2: layouts.append(.editorial("ed-editorial-stagger"))
        case 3: layouts.insert(contentsOf: [.editorial("ed-1top-2bot"), .editorial("ed-1left-2right")], at: 2)
        case 4: layouts += [.editorial("ed-1top-3bot"), .editorial("ed-mixed-4")]
        case 5: layouts.insert(.editorial("ed-mixed-5"), at: 2)
        default: break
        }
        return layouts
    }

    /// 核心精确均分算法（彻底修复 Bug 7 & Bug 8）：
    /// - 所有边距与间距均使用**当前坐标系下的真实像素**（调用方在导出时传 1× 导出像素，在预览时乘 `previewScale`！）
    /// - 规则 M×N 网格：先扣除 `(cols-1)*gapH` 与 `(rows-1)*gapV`，再严格均分，保证九宫格三列宽度 **100.00% 完全一致**！
    /// - 非规则版式（如 1主+3细节、婚礼5图）：按行/列组严格扣除实际缝隙后再均分同排兄弟格，同样保证 3 个细节格宽度完全一致！
    static func resolvedCellRects(
        for spec: CollageTemplateSpec,
        in containerRect: CGRect,
        marginH: CGFloat,
        marginV: CGFloat,
        spacingH: CGFloat,
        spacingV: CGFloat
    ) -> [CGRect] {
        let mh = max(0, min(containerRect.width * 0.35, marginH))
        let mv = max(0, min(containerRect.height * 0.35, marginV))
        let inner = CGRect(
            x: containerRect.minX + mh,
            y: containerRect.minY + mv,
            width: max(1, containerRect.width - mh * 2),
            height: max(1, containerRect.height - mv * 2)
        )

        // 1. 规则 M×N 网格：精确扣除总间距后均分（九宫格中间列与左右列像素完全相等！）
        if let g = spec.regularGrid {
            let cols = max(1, g.cols)
            let rows = max(1, g.rows)
            let gapH = max(0, min(inner.width / CGFloat(cols) * 0.6, spacingH))
            let gapV = max(0, min(inner.height / CGFloat(rows) * 0.6, spacingV))
            // The spacing cap already guarantees positive dimensions. A
            // per-cell minimum would push dense rows outside the selection.
            let cellW = (inner.width - gapH * CGFloat(cols - 1)) / CGFloat(cols)
            let cellH = (inner.height - gapV * CGFloat(rows - 1)) / CGFloat(rows)
            var out: [CGRect] = []
            out.reserveCapacity(cols * rows)
            for row in 0..<rows {
                let y = inner.minY + CGFloat(row) * (cellH + gapV)
                for col in 0..<cols {
                    let x = inner.minX + CGFloat(col) * (cellW + gapH)
                    out.append(CGRect(x: x, y: y, width: cellW, height: cellH))
                }
            }
            return out
        }

        // 2. 非规则不对称版式：按实际共享行/列分段精确扣间距（保证下排 3 细节格等宽、右排 2 格等高！）
        let gapH = max(0, min(inner.width * 0.2, spacingH))
        let gapV = max(0, min(inner.height * 0.2, spacingV))
        return resolveAsymmetricCells(spec.cells, in: inner, gapH: gapH, gapV: gapV)
    }

    private static func resolveAsymmetricCells(_ cells: [CGRect], in inner: CGRect, gapH: CGFloat, gapV: CGFloat) -> [CGRect] {
        let eps: CGFloat = 0.005

        // 检查是否属于「水平分层」（所有格子不跨层，如 1top+2bot / 1top+3bot / mixed4 / mixed5）
        var yBreaks = Set<Int>()
        for c in cells {
            yBreaks.insert(Int((c.minY * 1000).rounded()))
            yBreaks.insert(Int((c.maxY * 1000).rounded()))
        }
        let sortedY = yBreaks.sorted().map { CGFloat($0) / 1000.0 }
        let isHorizontalBands = sortedY.count >= 2 && cells.allSatisfy { c in
            // 每个格子恰好落在某一对相邻 yBreak 内（且没有留白偏置）
            for i in 0..<(sortedY.count - 1) {
                if abs(c.minY - sortedY[i]) < eps && abs(c.maxY - sortedY[i + 1]) < eps {
                    return true
                }
            }
            return false
        }
        if isHorizontalBands && abs(sortedY.first! - 0) < eps && abs(sortedY.last! - 1) < eps {
            let bandCount = sortedY.count - 1
            let availH = max(8, inner.height - gapV * CGFloat(bandCount - 1))
            var bandYs: [(minY: CGFloat, h: CGFloat)] = []
            var curY = inner.minY
            for i in 0..<bandCount {
                let bh = availH * (sortedY[i + 1] - sortedY[i])
                bandYs.append((curY, bh))
                curY += bh + gapV
            }
            return cells.map { c in
                // 找所在水平带
                let bIdx = (0..<bandCount).first { abs(c.minY - sortedY[$0]) < eps } ?? 0
                let by = bandYs[bIdx]
                // 找出同一行里的所有兄弟格按 minX 排序，精确扣除 (k-1)*gapH 后按权重分配宽度！
                let siblings = cells.filter { abs($0.minY - c.minY) < eps && abs($0.maxY - c.maxY) < eps }
                    .sorted { $0.minX < $1.minX }
                let k = siblings.count
                let availW = max(8, inner.width - gapH * CGFloat(max(0, k - 1)))
                var cx = inner.minX
                for sib in siblings {
                    let sw = availW * sib.width
                    if abs(sib.minX - c.minX) < eps && abs(sib.width - c.width) < eps {
                        return CGRect(x: cx, y: by.minY, width: max(4, sw), height: max(4, by.h))
                    }
                    cx += sw + gapH
                }
                return CGRect(x: inner.minX + c.minX * inner.width, y: by.minY,
                              width: max(4, c.width * inner.width), height: max(4, by.h))
            }
        }

        // 检查是否属于「垂直分栏」（如左主右双 / 左双右主）
        var xBreaks = Set<Int>()
        for c in cells {
            xBreaks.insert(Int((c.minX * 1000).rounded()))
            xBreaks.insert(Int((c.maxX * 1000).rounded()))
        }
        let sortedX = xBreaks.sorted().map { CGFloat($0) / 1000.0 }
        let isVerticalBands = sortedX.count >= 2 && cells.allSatisfy { c in
            for i in 0..<(sortedX.count - 1) {
                if abs(c.minX - sortedX[i]) < eps && abs(c.maxX - sortedX[i + 1]) < eps {
                    return true
                }
            }
            return false
        }
        if isVerticalBands && abs(sortedX.first! - 0) < eps && abs(sortedX.last! - 1) < eps {
            let bandCount = sortedX.count - 1
            let availW = max(8, inner.width - gapH * CGFloat(bandCount - 1))
            var bandXs: [(minX: CGFloat, w: CGFloat)] = []
            var curX = inner.minX
            for i in 0..<bandCount {
                let bw = availW * (sortedX[i + 1] - sortedX[i])
                bandXs.append((curX, bw))
                curX += bw + gapH
            }
            return cells.map { c in
                let bIdx = (0..<bandCount).first { abs(c.minX - sortedX[$0]) < eps } ?? 0
                let bx = bandXs[bIdx]
                let siblings = cells.filter { abs($0.minX - c.minX) < eps && abs($0.maxX - c.maxX) < eps }
                    .sorted { $0.minY < $1.minY }
                let k = siblings.count
                let availH = max(8, inner.height - gapV * CGFloat(max(0, k - 1)))
                var cy = inner.minY
                for sib in siblings {
                    let sh = availH * sib.height
                    if abs(sib.minY - c.minY) < eps && abs(sib.height - c.height) < eps {
                        return CGRect(x: bx.minX, y: cy, width: max(4, bx.w), height: max(4, sh))
                    }
                    cy += sh + gapV
                }
                return CGRect(x: bx.minX, y: inner.minY + c.minY * inner.height,
                              width: max(4, bx.w), height: max(4, c.height * inner.height))
            }
        }

        // 兜底（如双图留白杂志等自由错落版式）
        return cells.map { c in
            CGRect(x: inner.minX + c.minX * inner.width,
                   y: inner.minY + c.minY * inner.height,
                   width: max(8, c.width * inner.width),
                   height: max(8, c.height * inner.height))
        }
    }

    /// 自由画布内局部套用模板（P0 #2 核心算法）：
    /// 仅重排选中的 `targetIDs` 照片，在它们的局部外框区域内生成精确等距网格并自动封装为非破坏性组合，
    /// 画布尺寸、底图、其他未选照片位置、以及选中照片已调整的框内构图参数 100% 完整保留！
    static func applyLocalTemplate(
        kind: CollageLocalTemplateKind,
        to targetIDs: [UUID],
        in state: CollageDocumentState,
        canvasSize: CGSize,
        spacingH: CGFloat,
        spacingV: CGFloat,
        explicitBounds: CGRect? = nil,
        existingGroupID: UUID? = nil,
        bringToFront: Bool = false,
        cellAspect: CollageFrameAspect? = nil,
        preserveOrder: Bool = true
    ) -> (newState: CollageDocumentState, groupID: UUID) {
        var next = state
        let idSet = Set(targetIDs)
        let rawIndices = next.freeformItems.indices.filter { idSet.contains(next.freeformItems[$0].id) }
        guard !rawIndices.isEmpty else {
            return (state, existingGroupID ?? UUID())
        }

        // 计算局部套用的目标区域（归一化画布坐标）
        let regionNorm: CGRect
        if let exp = explicitBounds {
            regionNorm = exp
        } else {
            var u = next.freeformItems[rawIndices[0]].frame
            for idx in rawIndices.dropFirst() {
                u = u.union(next.freeformItems[idx].frame)
            }
            // Stay within the original selection. Enlarging even one side
            // here can cover the next row of unselected photos.
            regionNorm = u
        }

        // Manual layout is atomic. Never silently change the requested grid
        // or leave some of the selected photos at their old positions.
        let spec = kind.spec
        guard spec.count >= rawIndices.count else { return (state, existingGroupID ?? UUID()) }
        let oldMeta = existingGroupID.flatMap { id in next.freeformGroups.first { $0.id == id }?.layoutMeta }
        let isStrip = spec.regularGrid.map { $0.cols == 1 || $0.rows == 1 } ?? false
        let sharedAspect = state.freeformItems[rawIndices[0]].aspectLock
        let uniform = rawIndices.allSatisfy { state.freeformItems[$0].aspectLock == sharedAspect }
        // Avoid extreme crops in a single row or column. A fresh rectangular
        // grid still defaults to equal slots unless a ratio was set explicitly.
        let initial: CollageFrameAspect = uniform && sharedAspect != .free && sharedAspect != .original
            ? sharedAspect : (isStrip ? .original : .free)
        let aspect = cellAspect ?? oldMeta?.cellAspect ?? (oldMeta?.kind == kind ? .free : initial)
        let regionPx = CGRect(
            x: regionNorm.minX * canvasSize.width,
            y: regionNorm.minY * canvasSize.height,
            width: regionNorm.width * canvasSize.width,
            height: regionNorm.height * canvasSize.height
        )
        let rects = resolvedCellRects(for: spec, in: regionPx, marginH: 0, marginV: 0,
                                      spacingH: spacingH, spacingV: spacingV)
        // 用户主动点击局部版式（如 3×2 / 2×3 / 杂志版式）时，按画布上当前的视觉位置分配格子：
        // - 同形状重排/半对齐整理：用匈牙利算法全局最小距离匹配，每张图就近吸进最近的格子；
        // - 跨行列拓扑切换（如 3×2 → 2×3）：按当前视觉阅读顺序（从上到下、从左到右）顺次重排，绝不弹回旧导入顺序！
        let memberIndices = preserveOrder
            ? rawIndices
            : orderMembersSpatially(rawIndices, items: state.freeformItems, targetCells: Array(rects.prefix(rawIndices.count)),
                                    targetSpec: spec, canvasSize: canvasSize)
        let cellPxRects = lockCellAspects(rects, spec: spec, aspect: aspect,
                                          members: memberIndices.map { state.freeformItems[$0] })
        guard cellPxRects.count == memberIndices.count else { return (state, existingGroupID ?? UUID()) }

        let gid = existingGroupID ?? UUID()
        let meta = CollageGroupLayoutMeta(kind: kind, spacingH: spacingH, spacingV: spacingV,
                                          bounds: regionNorm, cellAspect: aspect == .free ? nil : aspect)
        if let gIdx = next.freeformGroups.firstIndex(where: { $0.id == gid }) {
            next.freeformGroups[gIdx].layoutMeta = meta
        } else {
            let gName = L10n.f("collage.group.nameFmt", "组合 %@ (%d图)", kind.title, memberIndices.count)
            next.freeformGroups.append(CollageGroup(id: gid, name: gName, layoutMeta: meta))
        }

        // 收集将被移出原组的旧组合 ID（若旧组合仅丢失部分成员，清空其旧网格 layoutMeta 避免元数据错配）
        let affectedOldGroupIDs = Set(memberIndices.compactMap { next.freeformItems[$0].groupID }).subtracting([gid])

        // 仅重排选中照片的 frame 与 groupID，保留已调整的 contentScale / contentOffset / 描边 / 圆角！
        for (slot, itemIdx) in memberIndices.enumerated() {
            let cr = cellPxRects[slot]
            next.freeformItems[itemIdx].frame = CGRect(
                x: cr.minX / max(1, canvasSize.width),
                y: cr.minY / max(1, canvasSize.height),
                width: cr.width / max(1, canvasSize.width),
                height: cr.height / max(1, canvasSize.height)
            )
            next.freeformItems[itemIdx].groupID = gid
            if oldMeta?.kind != kind { next.freeformItems[itemIdx].rotationDegrees = 0 }
            next.freeformItems[itemIdx].aspectLock = aspect
            next.freeformItems[itemIdx].contentOffset = CollageCropMath.clampOffset(next.freeformItems[itemIdx].contentOffset)
        }

        for oldGID in affectedOldGroupIDs {
            if let gi = next.freeformGroups.firstIndex(where: { $0.id == oldGID }) {
                next.freeformGroups[gi].layoutMeta = nil
            }
        }

        // 仅在首次创建局部排版组合时按需提到最上层；否则原地按新格子顺序回填同组槽位（不改相对其他图层的 z 序），
        // 确保后续拖间距/缩放/切换比例始终保持这次确立的新视觉顺序！
        if bringToFront {
            let groupedSet = Set(memberIndices)
            let others = next.freeformItems.enumerated().compactMap { groupedSet.contains($0.offset) ? nil : $0.element }
            let grouped = memberIndices.map { next.freeformItems[$0] }
            next.freeformItems = others + grouped
        } else if !preserveOrder && memberIndices != rawIndices {
            let reordered = memberIndices.map { next.freeformItems[$0] }
            for (pos, item) in zip(rawIndices, reordered) {
                next.freeformItems[pos] = item
            }
        }

        // 清理已空掉的旧组合
        next.pruneEmptyGroups()
        return (next, gid)
    }

    /// 计算画布上的视觉阅读顺序（按行从上到下聚类，同行从左到右排序）：
    /// - 全部叠在同一点（刚批量拖入尚未散开）时保留原始顺序；
    /// - 兼容同排混放高竖图与横图（顶边对齐且纵向重叠超过较矮图 55% 时视为同一行）。
    static func visualReadingOrder(
        _ rawIndices: [Int],
        items: [CollageItem],
        canvasSize: CGSize
    ) -> [Int] {
        let n = rawIndices.count
        guard n > 1 else { return rawIndices }

        let framesPx: [CGRect] = rawIndices.map { idx in
            let f = items[idx].frame
            return CGRect(
                x: f.minX * canvasSize.width,
                y: f.minY * canvasSize.height,
                width: max(1, f.width * canvasSize.width),
                height: max(1, f.height * canvasSize.height)
            )
        }
        let centers = framesPx.map { CGPoint(x: $0.midX, y: $0.midY) }
        let minX = centers.map(\.x).min() ?? 0, maxX = centers.map(\.x).max() ?? 0
        let minY = centers.map(\.y).min() ?? 0, maxY = centers.map(\.y).max() ?? 0
        if max(maxX - minX, maxY - minY) < 12 { return rawIndices }

        let heights = framesPx.map(\.height).sorted()
        let medH = heights[heights.count / 2]
        let rowTol = max(16, medH * 0.45)

        let byY = (0..<n).sorted { a, b in
            if abs(centers[a].y - centers[b].y) > 0.5 { return centers[a].y < centers[b].y }
            if abs(centers[a].x - centers[b].x) > 0.5 { return centers[a].x < centers[b].x }
            return a < b
        }

        struct RowBand {
            var members: [Int]
            var meanY: CGFloat
            var meanTop: CGFloat
            var meanBottom: CGFloat
            var meanH: CGFloat
        }
        var rows: [RowBand] = []
        for k in byY {
            let fr = framesPx[k]
            if var last = rows.last {
                let nearCenter = abs(fr.midY - last.meanY) <= rowTol
                let overlap = min(fr.maxY, last.meanBottom) - max(fr.minY, last.meanTop)
                let shorter = max(1, min(fr.height, last.meanH))
                let sameTopBand = overlap >= shorter * 0.55 && abs(fr.minY - last.meanTop) <= rowTol
                if nearCenter || sameTopBand {
                    last.members.append(k)
                    let cnt = CGFloat(last.members.count)
                    last.meanY = last.members.map { framesPx[$0].midY }.reduce(0, +) / cnt
                    last.meanTop = last.members.map { framesPx[$0].minY }.reduce(0, +) / cnt
                    last.meanBottom = last.members.map { framesPx[$0].maxY }.reduce(0, +) / cnt
                    last.meanH = last.members.map { framesPx[$0].height }.reduce(0, +) / cnt
                    rows[rows.count - 1] = last
                    continue
                }
            }
            rows.append(RowBand(members: [k], meanY: fr.midY, meanTop: fr.minY, meanBottom: fr.maxY, meanH: fr.height))
        }
        for i in rows.indices {
            rows[i].members.sort { a, b in
                if abs(centers[a].x - centers[b].x) > 0.5 { return centers[a].x < centers[b].x }
                if abs(centers[a].y - centers[b].y) > 0.5 { return centers[a].y < centers[b].y }
                return a < b
            }
        }
        return rows.flatMap(\.members).map { rawIndices[$0] }
    }

    /// 按画布视觉位置为局部模板分配格子：
    /// 1) 刚批量拖入且全叠在同一点时，沿用原始顺序；
    /// 2) 规则行列网格（2×3 / 3×2 / 2×2 / 横排 / 竖排 / 自定义行列）：严格遵循最新拖动后的视觉阅读顺序
    ///    （横排直接按左→右，竖排直接按上→下，多行网格按上→下、左→右），确保拖到靠前位置的照片绝不跳序；
    /// 3) 非规则杂志/主副图版式（如左大右二、上大下二）：用精确匈牙利算法求全局最近格子匹配。
    static func orderMembersSpatially(
        _ rawIndices: [Int],
        items: [CollageItem],
        targetCells: [CGRect],
        targetSpec: CollageTemplateSpec,
        canvasSize: CGSize
    ) -> [Int] {
        let n = rawIndices.count
        guard n > 1, targetCells.count == n else { return rawIndices }

        let centers: [CGPoint] = rawIndices.map { idx in
            let f = items[idx].frame
            return CGPoint(x: f.midX * canvasSize.width, y: f.midY * canvasSize.height)
        }
        let minX = centers.map(\.x).min() ?? 0, maxX = centers.map(\.x).max() ?? 0
        let minY = centers.map(\.y).min() ?? 0, maxY = centers.map(\.y).max() ?? 0
        if max(maxX - minX, maxY - minY) < 12 { return rawIndices }

        if let tg = targetSpec.regularGrid {
            if tg.rows == 1 {
                return (0..<n).sorted { a, b in
                    if abs(centers[a].x - centers[b].x) > 0.5 { return centers[a].x < centers[b].x }
                    if abs(centers[a].y - centers[b].y) > 0.5 { return centers[a].y < centers[b].y }
                    return a < b
                }.map { rawIndices[$0] }
            }
            if tg.cols == 1 {
                return (0..<n).sorted { a, b in
                    if abs(centers[a].y - centers[b].y) > 0.5 { return centers[a].y < centers[b].y }
                    if abs(centers[a].x - centers[b].x) > 0.5 { return centers[a].x < centers[b].x }
                    return a < b
                }.map { rawIndices[$0] }
            }
            return visualReadingOrder(rawIndices, items: items, canvasSize: canvasSize)
        }

        // 不规则主副图/杂志版式：常规 2…40 张用精确匈牙利算法做全局最小移动距离匹配
        guard n <= 40 else {
            return visualReadingOrder(rawIndices, items: items, canvasSize: canvasSize)
        }
        let slotCenters = targetCells.map { CGPoint(x: $0.midX, y: $0.midY) }
        var cost = Array(repeating: Array(repeating: 0.0, count: n), count: n)
        for i in 0..<n {
            for j in 0..<n {
                let dx = Double(centers[i].x - slotCenters[j].x)
                let dy = Double(centers[i].y - slotCenters[j].y)
                cost[i][j] = dx * dx + dy * dy
            }
        }
        let slotToMember = solveHungarian(cost: cost)
        return slotToMember.map { rawIndices[$0] }
    }

    /// 精确匈牙利算法（Jonker-Volgenant / Kuhn-Munkres O(n^3)）：
    /// 输入 cost[item][slot]，返回 result[slot] = 分配到该 slot 的 item 下标（总距离全局最小）。
    private static func solveHungarian(cost: [[Double]]) -> [Int] {
        let n = cost.count
        guard n > 0 else { return [] }
        var u = Array(repeating: 0.0, count: n + 1)
        var v = Array(repeating: 0.0, count: n + 1)
        var p = Array(repeating: 0, count: n + 1)
        var way = Array(repeating: 0, count: n + 1)
        for i in 1...n {
            p[0] = i
            var j0 = 0
            var minv = Array(repeating: Double.infinity, count: n + 1)
            var used = Array(repeating: false, count: n + 1)
            repeat {
                used[j0] = true
                let i0 = p[j0]
                var delta = Double.infinity
                var j1 = 0
                for j in 1...n where !used[j] {
                    let cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j] { minv[j] = cur; way[j] = j0 }
                    if minv[j] < delta { delta = minv[j]; j1 = j }
                }
                for j in 0...n {
                    if used[j] { u[p[j]] += delta; v[j] -= delta }
                    else { minv[j] -= delta }
                }
                j0 = j1
            } while p[j0] != 0
            repeat {
                let j1 = way[j0]
                p[j0] = p[j1]
                j0 = j1
            } while j0 != 0
        }
        // p[slot(1..n)] = item(1..n)
        return (1...n).map { max(0, p[$0] - 1) }
    }

    /// 底图自由拼「一键自动排版」（修复 Bug 2 & Bug 6：支持任意张数完整排布，且保留用户已调的缩放/偏移/旋转！）
    static func autoLayoutFreeform(
        items: [CollageItem],
        canvasAspect: CGFloat,
        landscapeBias: Bool,
        preserveCrops: Bool = true
    ) -> [CollageItem] {
        guard !items.isEmpty else { return [] }
        var out = items
        let n = out.count

        let padX: CGFloat = 0.055
        let padY: CGFloat = 0.055
        let innerW = 1.0 - padX * 2
        let innerH = 1.0 - padY * 2

        func fitNormalizedFrame(center: CGPoint, maxW: CGFloat, maxH: CGFloat, imageAspect: CGFloat) -> CGRect {
            let ar = max(0.35, min(2.6, imageAspect))
            let normAR = ar / max(0.2, canvasAspect)
            var w = maxW
            var h = w / normAR
            if h > maxH {
                h = maxH
                w = h * normAR
            }
            return CGRect(x: max(padX, min(1 - padX - w, center.x - w * 0.5)),
                          y: max(padY, min(1 - padY - h, center.y - h * 0.5)),
                          width: w, height: h)
        }

        if n == 1 {
            out[0].frame = fitNormalizedFrame(center: CGPoint(x: 0.5, y: 0.5),
                                              maxW: innerW * 0.84, maxH: innerH * 0.82,
                                              imageAspect: out[0].imageAspect)
        } else if n == 2 {
            if landscapeBias {
                out[0].frame = fitNormalizedFrame(center: CGPoint(x: 0.34, y: 0.45),
                                                  maxW: 0.52, maxH: 0.66, imageAspect: out[0].imageAspect)
                out[1].frame = fitNormalizedFrame(center: CGPoint(x: 0.68, y: 0.56),
                                                  maxW: 0.46, maxH: 0.62, imageAspect: out[1].imageAspect)
            } else {
                out[0].frame = fitNormalizedFrame(center: CGPoint(x: 0.36, y: 0.60),
                                                  maxW: 0.58, maxH: 0.58, imageAspect: out[0].imageAspect)
                out[1].frame = fitNormalizedFrame(center: CGPoint(x: 0.72, y: 0.28),
                                                  maxW: 0.44, maxH: 0.42, imageAspect: out[1].imageAspect)
            }
        } else if n == 3 {
            if landscapeBias {
                out[0].frame = fitNormalizedFrame(center: CGPoint(x: 0.34, y: 0.50),
                                                  maxW: 0.52, maxH: 0.76, imageAspect: out[0].imageAspect)
                out[1].frame = fitNormalizedFrame(center: CGPoint(x: 0.76, y: 0.29),
                                                  maxW: 0.35, maxH: 0.38, imageAspect: out[1].imageAspect)
                out[2].frame = fitNormalizedFrame(center: CGPoint(x: 0.76, y: 0.71),
                                                  maxW: 0.35, maxH: 0.38, imageAspect: out[2].imageAspect)
            } else {
                out[0].frame = fitNormalizedFrame(center: CGPoint(x: 0.50, y: 0.32),
                                                  maxW: innerW * 0.92, maxH: 0.48, imageAspect: out[0].imageAspect)
                out[1].frame = fitNormalizedFrame(center: CGPoint(x: 0.28, y: 0.74),
                                                  maxW: 0.41, maxH: 0.36, imageAspect: out[1].imageAspect)
                out[2].frame = fitNormalizedFrame(center: CGPoint(x: 0.72, y: 0.74),
                                                  maxW: 0.41, maxH: 0.36, imageAspect: out[2].imageAspect)
            }
        } else {
            // 4 张及以上（含 9 张、10 张、12 张）：自适应整洁无重叠分布，完整展示全部照片
            let cols: Int
            if n <= 4 { cols = 2 }
            else if n <= 9 { cols = 3 }
            else if n <= 16 { cols = 4 }
            else if n <= 25 { cols = 5 }
            else { cols = max(5, Int(ceil(sqrt(CGFloat(n) * min(5, max(0.2, canvasAspect)))))) }
            let c = cols + (landscapeBias && n > 4 && n <= 8 ? 1 : 0)
            let rows = Int(ceil(Double(n) / Double(c)))
            // At fixed gaps even a five-column grid runs out of vertical
            // space for a large selection. Reserve at least 85% for photos.
            let gapX = min(0.024, innerW * 0.15 / CGFloat(c))
            let gapY = min(0.022, innerH * 0.15 / CGFloat(rows))
            let cellW = (innerW - gapX * CGFloat(c - 1)) / CGFloat(c)
            let cellH = (innerH - gapY * CGFloat(rows - 1)) / CGFloat(rows)
            for i in 0..<n {
                let row = i / c
                let col = i % c
                let cx = padX + (CGFloat(col) + 0.5) * cellW + CGFloat(col) * gapX
                let cy = padY + (CGFloat(row) + 0.5) * cellH + CGFloat(row) * gapY
                out[i].frame = fitNormalizedFrame(center: CGPoint(x: cx, y: cy),
                                                  maxW: cellW, maxH: cellH, imageAspect: out[i].imageAspect)
            }
        }

        if !preserveCrops {
            for i in out.indices {
                out[i].contentScale = 1.0
                out[i].contentOffset = .zero
                out[i].rotationDegrees = 0
                out[i].aspectLock = .original
            }
        } else {
            for i in out.indices {
                out[i].contentOffset = CollageCropMath.clampOffset(out[i].contentOffset)
                out[i].contentScale = CollageCropMath.clampScale(out[i].contentScale)
            }
        }
        return out
    }

    // MARK: - 多选对齐 / 等距分布 / 统一尺寸（P0 #4）

    /// 将选中集合拆分为「顶层操作单元」（若某组合完整选中则视为一个整体单元，避免打散组合内部布局！）
    struct SelectionUnit {
        let groupID: UUID?
        let indices: [Int]
        let bounds: CGRect
    }

    static func selectionUnits(in state: CollageDocumentState, selectedIDs: Set<UUID>, editingGroupID: UUID?) -> [SelectionUnit] {
        let selIndices = state.freeformItems.indices.filter { selectedIDs.contains(state.freeformItems[$0].id) }
        guard !selIndices.isEmpty else { return [] }

        var units: [SelectionUnit] = []
        var visitedGroups = Set<UUID>()
        for i in selIndices {
            let item = state.freeformItems[i]
            // 当前层的整体：编辑中的组合下，子组合算一个整体，其余照片各算一个。
            if let gid = state.unitGroupID(of: item, editing: editingGroupID) {
                guard visitedGroups.insert(gid).inserted else { continue }
                let members = state.itemIndices(inGroup: gid)
                var b = state.freeformItems[members[0]].frame
                for m in members.dropFirst() { b = b.union(state.freeformItems[m].frame) }
                units.append(SelectionUnit(groupID: gid, indices: members, bounds: b))
            } else {
                units.append(SelectionUnit(groupID: nil, indices: [i], bounds: item.frame))
            }
        }
        return units
    }

    static func applyAlign(_ action: CollageAlignAction, in state: CollageDocumentState, selectedIDs: Set<UUID>, editingGroupID: UUID?) -> CollageDocumentState {
        let units = selectionUnits(in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID)
        guard !units.isEmpty else { return state }
        var next = state

        // 单选对象时：相对画布居中/对齐；多选时：相对选区外包围盒对齐！
        let ref: CGRect
        if units.count == 1 {
            ref = CGRect(x: 0.05, y: 0.05, width: 0.90, height: 0.90)
        } else {
            var u = units[0].bounds
            for unit in units.dropFirst() { u = u.union(unit.bounds) }
            ref = u
        }

        for unit in units {
            var dx: CGFloat = 0, dy: CGFloat = 0
            switch action {
            case .left:    dx = ref.minX - unit.bounds.minX
            case .centerH: dx = (units.count == 1 ? 0.5 : ref.midX) - unit.bounds.midX
            case .right:   dx = ref.maxX - unit.bounds.maxX
            case .top:     dy = ref.minY - unit.bounds.minY
            case .centerV: dy = (units.count == 1 ? 0.5 : ref.midY) - unit.bounds.midY
            case .bottom:  dy = ref.maxY - unit.bounds.maxY
            }
            for i in unit.indices {
                next.freeformItems[i].frame.origin.x += dx
                next.freeformItems[i].frame.origin.y += dy
            }
            if let gid = unit.groupID { next.shiftGroupBounds(in: gid, dx: dx, dy: dy) }
        }
        return next
    }

    static func applyDistribute(_ action: CollageDistributeAction, in state: CollageDocumentState, selectedIDs: Set<UUID>, editingGroupID: UUID?) -> CollageDocumentState {
        let units = selectionUnits(in: state, selectedIDs: selectedIDs, editingGroupID: editingGroupID)
        guard units.count >= 3 else { return state }
        var next = state

        switch action {
        case .horizontal:
            let sorted = units.sorted { $0.bounds.midX < $1.bounds.midX }
            let leftEdge = sorted.first!.bounds.minX
            let rightEdge = sorted.last!.bounds.maxX
            let sumW = sorted.reduce(CGFloat(0)) { $0 + $1.bounds.width }
            let gap = (rightEdge - leftEdge - sumW) / CGFloat(sorted.count - 1)
            var cursor = leftEdge
            for u in sorted {
                let dx = cursor - u.bounds.minX
                for i in u.indices { next.freeformItems[i].frame.origin.x += dx }
                if let gid = u.groupID { next.shiftGroupBounds(in: gid, dx: dx, dy: 0) }
                cursor += u.bounds.width + gap
            }

        case .vertical:
            let sorted = units.sorted { $0.bounds.midY < $1.bounds.midY }
            let topEdge = sorted.first!.bounds.minY
            let bottomEdge = sorted.last!.bounds.maxY
            let sumH = sorted.reduce(CGFloat(0)) { $0 + $1.bounds.height }
            let gap = (bottomEdge - topEdge - sumH) / CGFloat(sorted.count - 1)
            var cursor = topEdge
            for u in sorted {
                let dy = cursor - u.bounds.minY
                for i in u.indices { next.freeformItems[i].frame.origin.y += dy }
                if let gid = u.groupID { next.shiftGroupBounds(in: gid, dx: 0, dy: dy) }
                cursor += u.bounds.height + gap
            }
        }
        return next
    }

    static func applyUniformSize(_ action: CollageUniformSizeAction, in state: CollageDocumentState, selectedIDs: Set<UUID>) -> CollageDocumentState {
        let indices = state.freeformItems.indices.filter { selectedIDs.contains(state.freeformItems[$0].id) }
        guard indices.count >= 2 else { return state }
        var next = state
        let frames = indices.map { next.freeformItems[$0].frame }
        let refFrame = frames[0]

        // 智能保持已有边缘对齐（例如刚点完「顶对齐」再点「同高」，自动锚定顶边不破坏对齐！）
        let eps: CGFloat = 0.0025
        let alignedTop = frames.allSatisfy { abs($0.minY - refFrame.minY) <= eps }
        let alignedBottom = frames.allSatisfy { abs($0.maxY - refFrame.maxY) <= eps }
        let alignedLeft = frames.allSatisfy { abs($0.minX - refFrame.minX) <= eps }
        let alignedRight = frames.allSatisfy { abs($0.maxX - refFrame.maxX) <= eps }

        for i in indices.dropFirst() {
            let cur = next.freeformItems[i].frame
            var w = cur.width, h = cur.height
            switch action {
            case .width:  w = refFrame.width
            case .height: h = refFrame.height
            case .both:   w = refFrame.width; h = refFrame.height
            }
            let nx: CGFloat
            if alignedLeft { nx = cur.minX }
            else if alignedRight { nx = cur.maxX - w }
            else { nx = cur.midX - w * 0.5 }

            let ny: CGFloat
            if alignedTop { ny = cur.minY }
            else if alignedBottom { ny = cur.maxY - h }
            else { ny = cur.midY - h * 0.5 }

            next.freeformItems[i].frame = CGRect(x: nx, y: ny, width: w, height: h)
            next.freeformItems[i].aspectLock = .free
            next.freeformItems[i].contentOffset = CollageCropMath.clampOffset(next.freeformItems[i].contentOffset)
        }
        return next
    }
}

/// 长图拼接方向
enum CollageStripDirection: Int, CaseIterable, Codable {
    case vertical = 0
    case horizontal = 1

    var label: String {
        switch self {
        case .vertical:   return L10n.t("collage.strip.vertical", "竖拼长图")
        case .horizontal: return L10n.t("collage.strip.horizontal", "横拼长图")
        }
    }
}

/// 成品盒条目（同时携带渲染图 URL 与可选的非破坏性可复用组合载荷！）
struct CollageOutputEntry: Equatable, Identifiable, Codable {
    let id: UUID
    let url: URL
    let name: String
    let pixelSize: CGSize
    let createdAt: Date
    /// 若是从选中照片 / 组合保存而来，拖回自由画布时可无损解包为可编辑组合！
    let reusableGroup: CollageReusableGroupPayload?
    // 外接盘未挂载时仍能拖回完整的成品图，不以缺失的组员覆盖成品。
    var availableGroup: CollageReusableGroupPayload? {
        guard let reusableGroup, reusableGroup.items.allSatisfy({
            $0.textLayer != nil || $0.isShapeOnly || FileManager.default.isReadableFile(atPath: $0.url.path)
        }) else { return nil }
        return reusableGroup
    }
}

/// 文档级权威素材槽位账本条目（独立于模板格数容量上限，随文档快照原子撤销/重做！）
struct CollagePhotoSlot: Equatable, Codable {
    var slotID: UUID
    var url: URL
    var imageAspect: CGFloat
    var contentScale: CGFloat = 1.0
    var contentOffset: CGPoint = .zero
    var fitMode: CollageFitMode = .fill
    var opacity: CGFloat?
    var brightness: CGFloat?
    var monochrome: Bool?
    var film: CollageFilmSpec?
}

/// 用户从画布顶部/左侧标尺拉出的自定义参考线（归一化坐标 0...1，只参与预览与吸附，绝不导出到成品）。
struct CollageGuide: Equatable, Codable, Identifiable {
    enum Axis: String, Codable { case horizontal, vertical }
    var id: UUID = UUID()
    var axis: Axis
    /// horizontal: 距画布顶边的归一化距离 (0...1)；vertical: 距画布左边的归一化距离 (0...1)。
    var position: CGFloat
}

/// 完整可撤销的文档快照（所有 px 参数均与 1× 导出像素 1:1 严格一致！）
struct CollageDocumentState: Equatable, Codable {
    var mode: CollageMode = .template
    var canvasPreset: CollageCanvasPreset = .r3x4
    /// 自定义画布尺寸（仅 canvasPreset == .custom 时生效，nil 兼容旧草稿）
    var customCanvasWidth: Int?
    var customCanvasHeight: Int?
    /// 整页统一滤镜（nil 兼容旧草稿，单图可单独覆盖或设为原图）
    var pageFilm: CollageFilmSpec?
    var background: CollageBackground = .solid("#FFFFFF")

    var effectiveCustomCanvasSize: CGSize {
        let lo = CollageCanvasPreset.minCustomSide
        let hi = CollageCanvasPreset.maxCustomSide
        let w = min(hi, max(lo, customCanvasWidth ?? 2400))
        let h = min(hi, max(lo, customCanvasHeight ?? 1800))
        return CGSize(width: w, height: h)
    }
    // 随文档撤销、存草稿。旧草稿没有这两项时，按白色和原有的默认比例处理。
    var underlyingSolidHex: String?
    // nil 兼容旧稿。主动选择白色也算设计的一部分，切换纸纹再移除时保留这个决定。
    var choseSolidColor: Bool?
    var hasDefaultBackground: Bool {
        background == .solid("#FFFFFF") && choseSolidColor != true
    }
    /// 自动去底只去掉未设计的白纸。模板页的底图也属于用户的设计。
    var prefersClearPNG: Bool {
        hasDefaultBackground && (masterLayer?.state.hasDefaultBackground ?? true)
    }
    var retainedBackgroundAspect: CGFloat?

    // ---- 模板网格模式（真实 1× 导出像素）----
    var templateID: String = "grid-2x2"
    var useCustomGrid: Bool = false
    var customCols: Int = 3
    var customRows: Int = 3
    var templateLink: CollageSpacingLink?
    var templateMarginH: CGFloat = 48
    var templateMarginV: CGFloat = 48
    var templateSpacingH: CGFloat = 20
    var templateSpacingV: CGFloat = 20
    var templateCornerRadius: CGFloat = 0
    var templateStroke: CollageStrokePreset = .none
    var templateStrokeColorHex: String = CollageStrokeColor.black.rawValue
    var templateItems: [CollageItem?] = []

    // ---- 底图自由拼模式（支持非破坏性多组编组 + 局部模板）----
    var freeformItems: [CollageItem] = []
    var freeformGroups: [CollageGroup] = []

    // ---- 长图拼接模式（真实 1× 导出像素）----
    var stripDirection: CollageStripDirection = .vertical
    var stripBasePixels: Int = 2160
    var stripMarginH: CGFloat = 0
    var stripMarginV: CGFloat = 0
    var stripSpacing: CGFloat = 0
    var stripCornerRadius: CGFloat = 0
    var stripStroke: CollageStrokePreset = .none
    var stripStrokeColorHex: String = CollageStrokeColor.black.rawValue
    var stripItems: [CollageItem] = []

    // ---- 文档级权威素材槽位账本（独立于各模式容量上限，任意切换/缩扩模板/撤销重做均 100% 精准不丢图、不解散组合！）----
    var photoSlots: [CollagePhotoSlot] = []
    /// 用户是否显式清空过画布（区分「首次空白」与「主动清空」，切换模式后绝不擅自拉回照片盒或改底色！）
    var userClearedCanvas: Bool = false
    /// 多页项目：当前页所链接模板页的渲染期副本，只在内存里。由 CollagePageManager 维护，不写入草稿，也不参与撤销。
    var masterLayer: CollageMasterLayer?
    /// 多页项目：此页上已解除锁定的模板页图层 ID。模板页里这些图层在本页不再显示，由页面自己的副本代替。
    var hiddenMasterItems: [UUID]?
    /// 用户拉出的自定义参考线（nil 兼容旧草稿与模板）。
    var guides: [CollageGuide]?
    var customGuides: [CollageGuide] { guides ?? [] }

    var activeTemplateSpec: CollageTemplateSpec {
        if useCustomGrid {
            return CollageTemplates.customGrid(cols: customCols, rows: customRows)
        }
        return CollageTemplates.allBuiltIn.first { $0.id == templateID }
            ?? CollageTemplates.allBuiltIn[2]
    }

    mutating func upsertPhotoSlot(
        slotID: UUID,
        url: URL,
        imageAspect: CGFloat,
        contentScale: CGFloat = 1.0,
        contentOffset: CGPoint = .zero,
        fitMode: CollageFitMode = .fill,
        opacity: CGFloat? = nil, brightness: CGFloat? = nil, monochrome: Bool? = nil, film: CollageFilmSpec? = nil
    ) {
        guard url.isFileURL else { return }  // 自由拼文字层不占用照片槽位
        if let idx = photoSlots.firstIndex(where: { $0.slotID == slotID }) {
            photoSlots[idx].url = url
            photoSlots[idx].imageAspect = imageAspect
            photoSlots[idx].contentScale = contentScale
            photoSlots[idx].contentOffset = contentOffset
            photoSlots[idx].fitMode = fitMode
        } else {
            photoSlots.append(CollagePhotoSlot(
                slotID: slotID,
                url: url,
                imageAspect: imageAspect,
                contentScale: contentScale,
                contentOffset: contentOffset,
                fitMode: fitMode, opacity: opacity, brightness: brightness, monochrome: monochrome, film: film
            ))
        }
        userClearedCanvas = false
    }

    /// 同步保存模板模式下各格的构图参数（缩放/偏移/填充）到对应槽位，缩减模板格数后再切回多格版式时 100% 恢复原构图！
    mutating func syncTemplateCropsToPhotoSlots() {
        for case let item? in templateItems {
            if let idx = photoSlots.firstIndex(where: { $0.slotID == item.sourceSlotID }),
               photoSlots[idx].url == item.url {
                photoSlots[idx].contentScale = item.contentScale
                photoSlots[idx].contentOffset = item.contentOffset
                photoSlots[idx].fitMode = item.fitMode
            }
        }
    }

    mutating func insertPhotoSlot(_ slot: CollagePhotoSlot, at index: Int? = nil) {
        if let idx = photoSlots.firstIndex(where: { $0.slotID == slot.slotID }) {
            photoSlots[idx] = slot
        } else if let idx = index {
            photoSlots.insert(slot, at: max(0, min(photoSlots.count, idx)))
        } else {
            photoSlots.append(slot)
        }
        userClearedCanvas = false
    }

    mutating func removePhotoSlots(_ slotIDs: Set<UUID>) {
        guard !slotIDs.isEmpty else { return }
        photoSlots.removeAll { slotIDs.contains($0.slotID) }
        if photoSlots.isEmpty {
            userClearedCanvas = true
        }
    }

    mutating func clearAllPhotoSlots() {
        photoSlots.removeAll()
        userClearedCanvas = true
    }

    /// 收集当前文档引用的全部磁盘文件路径（含隐藏于小模板外的槽位，清空成品盒绝不灰块！）
    func allReferencedFilePaths() -> Set<String> {
        var paths = Set<String>()
        if case .image(let u) = background { paths.insert(u.path) }
        for slot in photoSlots { paths.insert(slot.url.path) }
        for it in templateItems.compactMap({ $0 }) { paths.insert(it.url.path) }
        for it in freeformItems { paths.insert(it.url.path) }
        for it in stripItems { paths.insert(it.url.path) }
        if let master = masterLayer?.state { paths.formUnion(master.allReferencedFilePaths()) }
        return paths
    }

    /// 自动清理已无成员的空组合
    mutating func pruneEmptyGroups() {
        var active = Set<UUID>()
        for gid in Set(freeformItems.compactMap(\.groupID)) { active.formUnion(groupChain(ofGroup: gid)) }
        freeformGroups.removeAll { !active.contains($0.id) }
        let known = Set(freeformGroups.map(\.id))
        for i in freeformGroups.indices {
            if let p = freeformGroups[i].parentID, !known.contains(p) { freeformGroups[i].parentID = nil }
        }
        // 只剩一个子组合、自己没有直属照片的外层组合没有意义，收起这一层。
        var changed = true
        while changed {
            changed = false
            let direct = Set(freeformItems.compactMap(\.groupID))
            for g in freeformGroups where !direct.contains(g.id) {
                let kids = freeformGroups.filter { $0.parentID == g.id }
                guard kids.count == 1, let ki = freeformGroups.firstIndex(where: { $0.id == kids[0].id }) else { continue }
                freeformGroups[ki].parentID = g.parentID
                freeformGroups.removeAll { $0.id == g.id }
                changed = true
                break
            }
        }
    }
}
