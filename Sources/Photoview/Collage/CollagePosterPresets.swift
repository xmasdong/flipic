import AppKit
import Foundation

/// 一键海报字组预设：落到自由画布后自动编组（或单项），双击文字即可修改内容，
/// 相机参数条会自动从当前画布/选中照片读取真实 EXIF（相机、镜头、焦距、光圈、快门、ISO）。
enum CollagePosterPreset: String, CaseIterable {
    case magazineTitle
    case minimalDate
    case cameraExifBar
    case arcStamp

    var label: String {
        switch self {
        case .magazineTitle: return L10n.t("collage.preset.magazine", "杂志标题")
        case .minimalDate:   return L10n.t("collage.preset.dateBadge", "日期角标")
        case .cameraExifBar: return L10n.t("collage.preset.exifBar", "相机参数条")
        case .arcStamp:      return L10n.t("collage.preset.arcStamp", "拱形抬头")
        }
    }

    /// 生成可加入 `freeformItems` 的图层列表及（多元素时的）编组记录。
    func buildItems(canvasPx: CGSize, samplePhotoURL: URL?, isDarkBackground: Bool) -> (items: [CollageItem], group: CollageGroup?) {
        let fgHex = isDarkBackground ? "#F5F5F5" : "#1F1F1F"
        let subHex = isDarkBackground ? "#CCCCCC" : "#555555"
        let canvasW = max(1, canvasPx.width)
        let canvasH = max(1, canvasPx.height)
        let canvasAR = canvasW / canvasH

        func makeTextItem(_ layer: CollageTextLayer, center: CGPoint, maxNormW: CGFloat = 0.84) -> CollageItem {
            let nat = layer.naturalSize
            let w = min(maxNormW, nat.width / canvasW)
            let h = w * canvasW / canvasH * nat.height / max(1, nat.width)
            let fit = min(1, 0.9 / max(0.001, h))
            let fw = w * fit
            let fh = h * fit
            let url = URL(string: "flipic-text://local/" + UUID().uuidString)!
            var item = CollageItem(url: url, frame: CGRect(x: center.x - fw / 2, y: center.y - fh / 2, width: fw, height: fh))
            item.textLayer = layer
            item.imageAspect = nat.width / max(1, nat.height)
            item.aspectLock = .original
            return item
        }

        switch self {
        case .magazineTitle:
            let gid = UUID()
            let serif = NSFont(name: "Georgia-Bold", size: 96)?.fontName
                ?? NSFont(name: "TimesNewRomanPS-BoldMT", size: 96)?.fontName
                ?? NSFont.systemFont(ofSize: 96, weight: .bold).fontName
            var title = CollageTextLayer(text: "MOMENTS", fontName: serif, fontSize: 104, colorHex: fgHex,
                                         alignment: 1, tracking: 14, autoWidth: true)
            title.uppercase = true
            var sub = CollageTextLayer(text: "Photography Collection · 2026",
                                       fontName: NSFont.systemFont(ofSize: 32, weight: .medium).fontName,
                                       fontSize: 32, colorHex: subHex, alignment: 1, tracking: 8, autoWidth: true)
            sub.uppercase = true

            var titleItem = makeTextItem(title, center: CGPoint(x: 0.5, y: 0.16))
            var lineItem = CollageItem.makeShapeItem(kind: .line, hollow: true, canvasAspect: canvasAR,
                                                     center: CGPoint(x: 0.5, y: titleItem.frame.maxY + 0.018))
            lineItem.frame = CGRect(x: 0.36, y: titleItem.frame.maxY + 0.012, width: 0.28, height: 0.014)
            lineItem.shapeLayer?.strokeWidth = 3
            lineItem.shapeLayer?.strokeHex = subHex
            var subItem = makeTextItem(sub, center: CGPoint(x: 0.5, y: lineItem.frame.maxY + 0.022))

            titleItem.groupID = gid
            lineItem.groupID = gid
            subItem.groupID = gid
            return ([titleItem, lineItem, subItem], CollageGroup(id: gid, name: label))

        case .minimalDate:
            let gid = UUID()
            let df = DateFormatter()
            df.dateFormat = "yyyy.MM.dd"
            let dateStr = df.string(from: Date())
            var body = CollageTextLayer(text: "\(dateStr)\nSPECIAL STORY",
                                        fontName: NSFont.systemFont(ofSize: 36, weight: .medium).fontName,
                                        fontSize: 36, colorHex: fgHex, paragraphSpacing: 6, alignment: 0,
                                        tracking: 4, autoWidth: true)
            body.lineHeightMultiple = 1.25
            body.uppercase = true

            var textItem = makeTextItem(body, center: CGPoint(x: 0.24, y: 0.86))
            var bar = CollageItem.makeShapeItem(kind: .rectangle, hollow: false, canvasAspect: canvasAR,
                                                center: CGPoint(x: textItem.frame.minX - 0.018, y: textItem.frame.midY))
            bar.frame = CGRect(x: max(0.03, textItem.frame.minX - 0.018),
                               y: textItem.frame.minY + 0.004,
                               width: 0.0045,
                               height: max(0.03, textItem.frame.height - 0.008))
            bar.shapeLayer?.fillHex = fgHex

            bar.groupID = gid
            textItem.groupID = gid
            return ([bar, textItem], CollageGroup(id: gid, name: label))

        case .cameraExifBar:
            let exifLine = Self.formatExifSummary(from: samplePhotoURL)
            var pill = CollageTextLayer(text: exifLine,
                                        fontName: NSFont.monospacedSystemFont(ofSize: 30, weight: .medium).fontName,
                                        fontSize: 30, colorHex: "#FFFFFF", alignment: 1, tracking: 2, autoWidth: true)
            pill.backdropHex = "#141414"
            pill.backdropOpacity = 0.74
            pill.backdropPadding = 32
            pill.backdropCornerRadius = 60
            let item = makeTextItem(pill, center: CGPoint(x: 0.5, y: 0.90), maxNormW: 0.88)
            return ([item], nil)

        case .arcStamp:
            let gid = UUID()
            var arc = CollageTextLayer(text: "FINE ART PHOTOGRAPHY",
                                       fontName: NSFont.systemFont(ofSize: 38, weight: .semibold).fontName,
                                       fontSize: 38, colorHex: fgHex, alignment: 1, tracking: 10, autoWidth: true)
            arc.arc = 28
            arc.uppercase = true
            let year = String(Calendar.current.component(.year, from: Date()))
            let serif = NSFont(name: "Georgia", size: 42)?.fontName ?? NSFont.systemFont(ofSize: 42, weight: .medium).fontName
            let sub = CollageTextLayer(text: "— \(year) —", fontName: serif, fontSize: 42, colorHex: subHex,
                                       alignment: 1, tracking: 6, autoWidth: true)

            var arcItem = makeTextItem(arc, center: CGPoint(x: 0.5, y: 0.16), maxNormW: 0.65)
            var subItem = makeTextItem(sub, center: CGPoint(x: 0.5, y: arcItem.frame.maxY - 0.015), maxNormW: 0.45)
            arcItem.groupID = gid
            subItem.groupID = gid
            return ([arcItem, subItem], CollageGroup(id: gid, name: label))
        }
    }

    private static func formatExifSummary(from url: URL?) -> String {
        guard let url, FileManager.default.fileExists(atPath: url.path) else {
            return "FUJIFILM GFX100 II · 55mm · f/2.8 · 1/200s · ISO 400"
        }
        let info = ExifReader.info(url: url)
        let allEntries = info.common + info.sections.flatMap(\.rows)
        func pick(_ keys: [String]) -> String? {
            for k in keys {
                if let e = allEntries.first(where: { $0.label == k || $0.label.localizedCaseInsensitiveContains(k) }) {
                    let v = e.value.trimmingCharacters(in: .whitespacesAndNewlines)
                    if !v.isEmpty { return v }
                }
            }
            return nil
        }
        let camera = pick([L10n.t("exif.camera", "相机"), "Camera", "相机"])
        let focal = pick([L10n.t("exif.focal", "焦距"), "Focal Length", "焦距"])
        let aperture = pick([L10n.t("exif.aperture", "光圈"), "Aperture", "光圈"])
        let shutter = pick([L10n.t("exif.shutter", "快门"), "Shutter", "快门"])
        let iso = pick([L10n.t("exif.iso", "ISO"), "ISO"])
        var parts: [String] = []
        if let camera { parts.append(camera) }
        if let focal { parts.append(focal) }
        if let aperture { parts.append(aperture) }
        if let shutter { parts.append(shutter) }
        if let iso { parts.append(iso.uppercased().hasPrefix("ISO") ? iso : "ISO \(iso)") }
        return parts.isEmpty ? url.deletingPathExtension().lastPathComponent : parts.joined(separator: "  ·  ")
    }
}
