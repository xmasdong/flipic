import AppKit
import CoreGraphics
import Foundation

/// 矢量形状类型：既可独立做海报装饰（底块、细线、空心框、几何点缀），
/// 闭合形状也可直接拖入照片成为异形相框（按形状裁剪照片，完全复用框内构图、描边与投影）。
enum CollageShapeKind: String, Codable, CaseIterable {
    case rectangle
    case ellipse
    case arch
    case capsule
    case diamond
    case hexagon
    case star
    case line

    /// 闭合形状均可承载照片裁剪；直线仅作图形分割与装饰。
    var canHoldPhoto: Bool { self != .line }

    /// 已有照片可直接切换的相框形状列表。
    static var photoMaskKinds: [CollageShapeKind] {
        [.rectangle, .ellipse, .arch, .capsule, .diamond, .hexagon, .star]
    }

    var label: String {
        switch self {
        case .rectangle: return L10n.t("collage.shape.rect", "矩形")
        case .ellipse:   return L10n.t("collage.shape.ellipse", "椭圆")
        case .arch:      return L10n.t("collage.shape.arch", "拱门")
        case .capsule:   return L10n.t("collage.shape.capsule", "胶囊")
        case .diamond:   return L10n.t("collage.shape.diamond", "菱形")
        case .hexagon:   return L10n.t("collage.shape.hexagon", "六边形")
        case .star:      return L10n.t("collage.shape.star", "星形")
        case .line:      return L10n.t("collage.shape.line", "直线")
        }
    }

    /// 新建该形状时的默认归一化尺寸（基于画布宽高比适当调节）。
    func defaultNormalizedSize(canvasAspect: CGFloat) -> CGSize {
        let aspect = max(0.3, min(3.0, canvasAspect))
        switch self {
        case .line:
            return CGSize(width: 0.48, height: max(0.025, 0.032 * aspect))
        case .arch:
            let w: CGFloat = 0.30
            return CGSize(width: w, height: min(0.56, w * aspect * 1.32))
        case .capsule:
            let w: CGFloat = 0.34
            return CGSize(width: w, height: min(0.24, w * aspect * 0.48))
        case .ellipse, .diamond, .hexagon, .star:
            let w: CGFloat = 0.28
            return CGSize(width: w, height: min(0.42, w * aspect))
        case .rectangle:
            let w: CGFloat = 0.36
            return CGSize(width: w, height: min(0.30, w * aspect * 0.65))
        }
    }

    /// 在 CoreGraphics 坐标系（左下原点）下生成精确矢量路径。
    func cgPath(in rect: CGRect, cornerRadius: CGFloat = 0) -> CGPath {
        guard rect.width > 0.5, rect.height > 0.5 else {
            return CGPath(rect: rect, transform: nil)
        }
        switch self {
        case .rectangle:
            let r = max(0, min(min(rect.width, rect.height) * 0.48, cornerRadius))
            return CGPath(roundedRect: rect, cornerWidth: r, cornerHeight: r, transform: nil)

        case .ellipse:
            return CGPath(ellipseIn: rect, transform: nil)

        case .capsule:
            let r = min(rect.width, rect.height) * 0.5
            return CGPath(roundedRect: rect, cornerWidth: r, cornerHeight: r, transform: nil)

        case .arch:
            // 平底 + 顶部拱圆（支持任意宽高比，在 CG 坐标系中 maxY 为顶边，minY 为底边）
            let domeH = min(rect.height * 0.65, rect.width * 0.5)
            let springY = rect.maxY - domeH
            let path = CGMutablePath()
            path.move(to: CGPoint(x: rect.minX, y: rect.minY))
            path.addLine(to: CGPoint(x: rect.maxX, y: rect.minY))
            path.addLine(to: CGPoint(x: rect.maxX, y: springY))
            // 用椭圆弧（圆缩放成半椭圆）绘制顶部拱形
            let rx = rect.width * 0.5
            let ry = max(1, domeH)
            let steps = 40
            for i in 1...steps {
                let t = CGFloat(i) / CGFloat(steps) * .pi
                let px = rect.midX + cos(t) * rx
                let py = springY + sin(t) * ry
                path.addLine(to: CGPoint(x: px, y: py))
            }
            path.closeSubpath()
            return path

        case .diamond:
            let path = CGMutablePath()
            path.move(to: CGPoint(x: rect.midX, y: rect.maxY))
            path.addLine(to: CGPoint(x: rect.maxX, y: rect.midY))
            path.addLine(to: CGPoint(x: rect.midX, y: rect.minY))
            path.addLine(to: CGPoint(x: rect.minX, y: rect.midY))
            path.closeSubpath()
            return path

        case .hexagon:
            let path = CGMutablePath()
            let rx = rect.width * 0.5
            let ry = rect.height * 0.5
            for i in 0..<6 {
                let angle = CGFloat(i) * (.pi / 3.0) + (.pi / 2.0)
                let pt = CGPoint(x: rect.midX + cos(angle) * rx, y: rect.midY + sin(angle) * ry)
                if i == 0 { path.move(to: pt) } else { path.addLine(to: pt) }
            }
            path.closeSubpath()
            return path

        case .star:
            let path = CGMutablePath()
            let rx = rect.width * 0.5
            let ry = rect.height * 0.5
            let innerRatio: CGFloat = 0.42
            for i in 0..<10 {
                let angle = CGFloat(i) * (.pi / 5.0) + (.pi / 2.0)
                let rScale: CGFloat = (i % 2 == 0) ? 1.0 : innerRatio
                let pt = CGPoint(x: rect.midX + cos(angle) * rx * rScale,
                                 y: rect.midY + sin(angle) * ry * rScale)
                if i == 0 { path.move(to: pt) } else { path.addLine(to: pt) }
            }
            path.closeSubpath()
            return path

        case .line:
            let path = CGMutablePath()
            path.move(to: CGPoint(x: rect.minX, y: rect.midY))
            path.addLine(to: CGPoint(x: rect.maxX, y: rect.midY))
            return path
        }
    }

    /// 供侧栏按钮使用的 14×14 模板矢量图标（全系统版本兼容，含拱门）。
    func templateIcon(size: CGFloat = 14) -> NSImage {
        let img = NSImage(size: NSSize(width: size, height: size), flipped: false) { bounds in
            guard let ctx = NSGraphicsContext.current?.cgContext else { return false }
            let inset: CGRect
            switch self {
            case .arch:
                inset = bounds.insetBy(dx: size * 0.22, dy: size * 0.10)
            case .capsule:
                inset = bounds.insetBy(dx: size * 0.08, dy: size * 0.28)
            case .ellipse:
                inset = bounds.insetBy(dx: size * 0.12, dy: size * 0.18)
            default:
                inset = bounds.insetBy(dx: 1.5, dy: 1.5)
            }
            let path = self.cgPath(in: inset, cornerRadius: self == .rectangle ? 2 : 0)
            ctx.setStrokeColor(NSColor.labelColor.cgColor)
            ctx.setLineWidth(1.35)
            ctx.setLineCap(.round)
            ctx.setLineJoin(.round)
            ctx.addPath(path)
            ctx.strokePath()
            return true
        }
        img.isTemplate = true
        return img
    }
}

/// 形状图层样式：描述纯矢量形状的填充、描边、虚线，或作为照片相框的裁剪轮廓。
struct CollageShapeLayer: Equatable, Codable {
    var kind: CollageShapeKind
    /// 填充色（#RRGGBB）；nil 表示无填充（透明空心框）。仅纯形状时生效，拖入照片后由照片填充。
    var fillHex: String? = "#1F1F1F"
    /// 填充色独立不透明度（0...1），与图层整体 `item.opacity` 相互独立（0 表示透明填充仅留边框）。
    var fillOpacity: CGFloat = 1.0
    /// 描边宽度（真实 1× 导出像素，0...48）。直线模式下表示线条粗细。
    var strokeWidth: CGFloat = 0
    /// 描边 / 直线颜色（#RRGGBB）。
    var strokeHex: String = "#1F1F1F"
    /// 虚线样式（直线或空心框描边）。
    var dashed: Bool = false

    /// 填充是否完全透明（无填充或填充不透明度为 0）。
    var isFillVisiblyTransparent: Bool {
        fillHex == nil || fillOpacity <= 0.005
    }

    enum CodingKeys: String, CodingKey {
        case kind, fillHex, fillOpacity, strokeWidth, strokeHex, dashed
    }

    init(kind: CollageShapeKind, fillHex: String? = "#1F1F1F", fillOpacity: CGFloat = 1.0,
         strokeWidth: CGFloat = 0, strokeHex: String = "#1F1F1F", dashed: Bool = false) {
        self.kind = kind
        self.fillHex = fillHex
        self.fillOpacity = max(0, min(1, fillOpacity))
        self.strokeWidth = strokeWidth
        self.strokeHex = strokeHex
        self.dashed = dashed
    }

    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: CodingKeys.self)
        kind = try c.decode(CollageShapeKind.self, forKey: .kind)
        fillHex = try c.decodeIfPresent(String.self, forKey: .fillHex)
        let rawOp = try c.decodeIfPresent(CGFloat.self, forKey: .fillOpacity) ?? 1.0
        fillOpacity = max(0, min(1, rawOp))
        strokeWidth = try c.decodeIfPresent(CGFloat.self, forKey: .strokeWidth) ?? 0
        strokeHex = try c.decodeIfPresent(String.self, forKey: .strokeHex) ?? "#1F1F1F"
        dashed = try c.decodeIfPresent(Bool.self, forKey: .dashed) ?? false
    }

    /// 便捷预设：实心色块 / 柔光半透明底板 / 空心细线框 / 装饰分割线
    static func defaultLayer(for kind: CollageShapeKind, hollow: Bool = false) -> CollageShapeLayer {
        if kind == .line {
            return CollageShapeLayer(kind: .line, fillHex: nil, fillOpacity: 0, strokeWidth: 4, strokeHex: "#1F1F1F", dashed: false)
        }
        if hollow {
            return CollageShapeLayer(kind: kind, fillHex: nil, fillOpacity: 0, strokeWidth: 4, strokeHex: "#1F1F1F", dashed: false)
        }
        return CollageShapeLayer(kind: kind, fillHex: "#1F1F1F", fillOpacity: 1.0, strokeWidth: 0, strokeHex: "#1F1F1F", dashed: false)
    }
}

extension CollageItem {
    static let shapeScheme = "flipic-shape"

    /// 是否为尚未填充照片的纯矢量形状（矩形色块、空心框、圆、直线等）。
    var isShapeOnly: Bool { shapeLayer != nil && url.scheme == Self.shapeScheme }

    /// 是否真正包含外部照片文件（排除文字、模板占位空框、纯形状）。
    var isPhotoItem: Bool { textLayer == nil && !isPlaceholder && !isShapeOnly }

    /// 自由画布上能否接受从照片盒/访达拖入的照片（普通相框、占位框、以及所有闭合形状）。
    var canAcceptDroppedPhoto: Bool {
        guard textLayer == nil, !isLocked else { return false }
        if let shape = shapeLayer { return shape.kind.canHoldPhoto }
        return true
    }

    static func makeShapeItem(
        kind: CollageShapeKind,
        hollow: Bool = false,
        canvasAspect: CGFloat,
        center: CGPoint = CGPoint(x: 0.5, y: 0.5),
        opacity: CGFloat? = nil
    ) -> CollageItem {
        let size = kind.defaultNormalizedSize(canvasAspect: canvasAspect)
        let frame = CGRect(
            x: max(0.02, min(0.98 - size.width, center.x - size.width / 2)),
            y: max(0.02, min(0.98 - size.height, center.y - size.height / 2)),
            width: size.width,
            height: size.height
        )
        let url = URL(string: "\(Self.shapeScheme)://local/\(UUID().uuidString)")!
        var item = CollageItem(url: url, frame: frame)
        item.shapeLayer = CollageShapeLayer.defaultLayer(for: kind, hollow: hollow)
        item.opacity = opacity ?? 1.0
        item.aspectLock = .free
        item.imageAspect = size.width / max(0.001, size.height)
        return item
    }
}
