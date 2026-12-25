import AppKit

extension CollageSelfTest {
    static func textBytes(_ image: CGImage, width: Int, height: Int) -> [UInt8] {
        var data = [UInt8](repeating: 0, count: width * height * 4)
        data.withUnsafeMutableBytes { raw in
            if let ctx = CGContext(data: raw.baseAddress, width: width, height: height, bitsPerComponent: 8, bytesPerRow: width * 4,
                                   space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                   bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) {
                ctx.interpolationQuality = .high
                ctx.draw(image, in: CGRect(x: 0, y: 0, width: width, height: height))
            }
        }
        return data
    }

    /// 文字实际画出的墨迹范围（像素）。
    private static func textInk(_ layer: CollageTextLayer) -> (width: Int, height: Int, bytes: [UInt8])? {
        let n = layer.naturalSize
        let w = Int(ceil(n.width)), h = Int(ceil(n.height))
        guard w > 0, h > 0 else { return nil }
        var data = [UInt8](repeating: 0, count: w * h * 4)
        var minX = w, maxX = -1
        data.withUnsafeMutableBytes { raw in
            guard let ctx = CGContext(data: raw.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                                      space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                      bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return }
            layer.draw(in: ctx, rect: CGRect(x: 0, y: 0, width: w, height: h))
            let p = raw.bindMemory(to: UInt8.self)
            for y in 0..<h { for x in 0..<w where p[(y * w + x) * 4 + 3] > 8 { minX = min(minX, x); maxX = max(maxX, x) } }
        }
        return maxX < 0 ? nil : (maxX - minX + 1, h, data)
    }

    static func verifyText(_ ctrl: CollageWindowController, _ urls: [URL], _ out: URL) {
        guard let window = ctrl.window, urls.count >= 2 else { check(false, "Text: fixtures"); return }
        let lang = (Locale.preferredLanguages.first ?? "xx").replacingOccurrences(of: "-", with: "_")
        func spin(_ t: TimeInterval = 0.15) { RunLoop.current.run(until: Date().addingTimeInterval(t)) }
        func views(_ v: NSView) -> [NSView] { [v] + v.subviews.flatMap(views) }
        func click(_ v: NSView) {
            let e = NSEvent.mouseEvent(with: .leftMouseDown, location: .zero, modifierFlags: [], timestamp: 0,
                                       windowNumber: window.windowNumber, context: nil, eventNumber: 1, clickCount: 1, pressure: 1)!
            v.mouseDown(with: e)
        }
        let defaults = UserDefaults.standard
        let keys = [CollagePalette.recentKey, CollagePalette.pinsKey]
        let savedDefaults = keys.map { ($0, defaults.object(forKey: $0)) }
        defer { for (k, v) in savedDefaults { if let v { defaults.set(v, forKey: k) } else { defaults.removeObject(forKey: k) } } }
        keys.forEach { defaults.removeObject(forKey: $0) }

        // 1. 字间距改变排出的宽度（模型与真实像素）
        var plain = CollageTextLayer(text: "Starrytale Photography", fontSize: 80, autoWidth: true)
        var spaced = plain
        spaced.tracking = 12
        let count = CGFloat(plain.text.utf16.count)
        let wPlain = plain.naturalSize.width, wSpaced = spaced.naturalSize.width
        check(wSpaced - wPlain > 12 * (count - 2) && wSpaced - wPlain < 12 * (count + 2),
              "Text: tracking 12px widens the line by about 12 x characters (\(wSpaced - wPlain))")
        var tight = plain
        tight.tracking = -4
        check(tight.naturalSize.width < wPlain - 4 * (count - 3), "Text: negative tracking tightens")
        if let a = textInk(plain), let b = textInk(spaced) {
            check(b.width - a.width > 12 * (Int(count) - 3), "Text: rendered ink grows with tracking (\(a.width) -> \(b.width))")
        } else { check(false, "Text: ink measurement") }
        plain.tracking = 0

        // 2. 色值解析
        let valid: [(String, String)] = [("#ff00AA", "#FF00AA"), ("ff00aa", "#FF00AA"), ("#f0a", "#FF00AA"), ("F0A", "#FF00AA"),
                                         ("  #abc ", "#AABBCC"), ("#000000", "#000000"), ("fff", "#FFFFFF")]
        check(valid.allSatisfy { CollageColorLibrary.parseHex($0.0) == $0.1 }, "Text: hex parse accepts #RRGGBB, RRGGBB, #RGB, RGB")
        let invalid = ["", "#", "#12", "#12345", "#1234567", "GGGGGG", "#zz0", "##fff", "12 34 56", "#ff00aa00", "红色"]
        check(invalid.allSatisfy { CollageColorLibrary.parseHex($0) == nil }, "Text: hex parse rejects invalid input")

        // 3. 最近用色与常用色持久
        for i in 0..<13 { CollageColorLibrary.noteUsed(String(format: "#%02X%02X%02X", i * 10, 40, 90)) }
        CollageColorLibrary.noteUsed("#0A285A")
        let recent = CollageColorLibrary.recent
        check(recent.count == 10 && recent.first == "#0A285A" && Set(recent).count == 10
              && (defaults.stringArray(forKey: CollagePalette.recentKey) ?? []) == recent,
              "Text: recent colors keep 10 distinct, newest first, in UserDefaults")
        CollageColorLibrary.save("#c0392b")
        CollageColorLibrary.save("#C0392B")
        CollageColorLibrary.save("123")
        check(CollageColorLibrary.saved == ["#112233", "#C0392B"]
              && defaults.stringArray(forKey: CollagePalette.pinsKey) == ["#112233", "#C0392B"], "Text: saved colors persist without duplicates")
        CollageColorLibrary.removeSaved("#112233")
        check(CollageColorLibrary.saved == ["#C0392B"], "Text: saved color can be removed")

        // 4. 自动宽度不换行，固定宽度才换行
        let long = "Starrytale' Photography / Susu and Liu sir s wedding / June 29 2023 CD  and then a rather long extra tail"
        let auto = CollageTextLayer(text: long, fontSize: 60, autoWidth: true)
        let one = CollageTextLayer(text: "Short", fontSize: 60, autoWidth: true)
        let fixed = CollageTextLayer(text: long, fontSize: 60, lineWidth: 700)
        // 一行的高度允许有字体回退造成的小差别（阿拉伯语系统语言下数字和斜杠会换用别的回退字体，行高多出几点），
        // 但绝不能是两行。
        check(abs(auto.naturalSize.height - one.naturalSize.height) < one.naturalSize.height * 0.1 && auto.naturalSize.width > 2400,
              "Text: auto width keeps one line however long (\(Int(auto.naturalSize.width)) x \(Int(auto.naturalSize.height)))")
        check(fixed.naturalSize.width == 700 && fixed.naturalSize.height > one.naturalSize.height * 2.5,
              "Text: fixed width wraps (\(Int(fixed.naturalSize.height)))")

        // 5. 旧草稿与新字段的编码
        let oldJSON = ##"{"text":"旧文字","fontName":"Helvetica","fontSize":50,"colorHex":"#112233","paragraphSpacing":10,"firstLineIndent":2,"alignment":2,"lineWidth":900}"##
        if let old = try? JSONDecoder().decode(CollageTextLayer.self, from: Data(oldJSON.utf8)) {
            check(old == CollageTextLayer(text: "旧文字", fontName: "Helvetica", fontSize: 50, colorHex: "#112233", paragraphSpacing: 10,
                                          firstLineIndent: 2, alignment: 2, lineWidth: 900)
                  && old.autoWidth == false && old.tracking == 0 && old.runs == nil && old.naturalSize.width == 900,
                  "Text: old draft text decodes unchanged (fixed width, one style)")
            let reencoded = String(data: (try? JSONEncoder().encode(old)) ?? Data(), encoding: .utf8) ?? ""
            check(!reencoded.contains("runs") && !reencoded.contains("autoWidth") && !reencoded.contains("tracking"),
                  "Text: untouched old text re-encodes without new keys")
        } else { check(false, "Text: old draft decode") }
        var rich = CollageTextLayer(text: "Wedding Day", fontSize: 90, colorHex: "#222222", autoWidth: true)
        rich.apply(.colorHex("#c0392b"), to: NSRange(location: 8, length: 3))
        rich.apply(.fontSize(140), to: NSRange(location: 0, length: 7))
        rich.apply(.tracking(6), to: NSRange(location: 3, length: 6))
        if let data = try? JSONEncoder().encode(rich), let back = try? JSONDecoder().decode(CollageTextLayer.self, from: data) {
            let a = textInk(rich), b = textInk(back)
            check(back == rich && rich.runs != nil && rich.runs!.reduce(0, { $0 + $1.length }) == 11
                  && rich.style(at: 9).colorHex == "#C0392B" && rich.style(at: 0).fontSize == 140 && rich.style(at: 5).tracking == 6
                  && rich.style(at: 7).fontSize == 90 && a?.bytes == b?.bytes,
                  "Text: attributed runs round-trip through Codable and draw the same pixels")
        } else { check(false, "Text: runs codable") }
        var wholeAgain = rich
        wholeAgain.apply(.colorHex("#101010"), to: nil)
        wholeAgain.apply(.fontSize(100), to: nil)
        wholeAgain.apply(.tracking(0), to: NSRange(location: 0, length: 11))
        check(wholeAgain.runs == nil && wholeAgain.colorHex == "#101010" && wholeAgain.fontSize == 100 && wholeAgain.tracking == 0,
              "Text: whole-box style overrides all runs and returns to a single style")

        // 6. 画布：新文字自动宽度、右栏文字框、拖边柄变固定宽度
        // 自成一体：不依赖前面测试留下的状态。
        ctrl.closeCanvasTextEditor(refocusCanvas: false)
        ctrl.present(photoURLs: [urls[0]])
        ctrl.switchMode(to: .freeform)
        ctrl.selectFreeformItems(ids: [])
        ctrl.exitGroupEdit()
        var blank = ctrl.state
        blank.freeformItems = []
        blank.background = .solid("#FFFFFF")
        ctrl.commitState(blank, actionName: "Text test page")
        ctrl.canvasView.isPreviewingFinal = false
        ctrl.canvasView.hideChromeForSnapshot = false
        ctrl.canvasView.isEditingContent = false
        window.makeFirstResponder(ctrl.canvasView)
        ctrl.canvasView.fitCanvasToWindow()
        spin(0.3)
        ctrl.beginNewCaption()
        guard let editor = ctrl.inlineText else { check(false, "Text: new caption editor"); return }
        window.layoutIfNeeded(); spin(0.2)
        let undoBefore = ctrl.undoCount
        editor.input.string = "Starrytale' Photography\nSusu and Liu sir s wedding\nJune 29 2023 CD"
        editor.input.didChangeText()
        guard let first = ctrl.state.freeformItems.last, let layer0 = first.textLayer else { check(false, "Text: caption not created win=\(editor.window != nil) mode=\(ctrl.state.mode) items=\(ctrl.state.freeformItems.count) layer=\(editor.doc.text.count) str=\(editor.input.string.count) del=\(editor.input.delegate === editor) ts=\(editor.input.textStorage != nil) same=\(editor === ctrl.inlineText)"); return }
        let canvasPx = CollageRenderer.canvasPixelSize(for: ctrl.state)
        let nat0 = layer0.naturalSize
        check(layer0.autoWidth && first.frame.width <= 0.841 && abs(first.frame.width * canvasPx.width / (first.frame.height * canvasPx.height) - nat0.width / nat0.height) < 0.02,
              "Text: new text layer is auto width and the box matches its natural size")
        let centerX0 = first.frame.midX
        editor.input.string = "Starrytale' Photography\nSusu and Liu sir s wedding\nJune 29 2023 CD  -  a much longer last line than before"
        editor.input.didChangeText()
        guard let grown = ctrl.state.freeformItems.last, let layer1 = grown.textLayer else { return }
        let scale0 = first.frame.width * canvasPx.width / nat0.width
        let scale1 = grown.frame.width * canvasPx.width / layer1.naturalSize.width
        check(layer1.naturalSize.height == nat0.height && layer1.naturalSize.width > nat0.width && grown.frame.width > first.frame.width
              && abs(grown.frame.midX - centerX0) < 0.002 && abs(scale1 - scale0) < 0.001,
              "Text: typing a long line grows the box, no wrap, same text size, centered anchor")
        check(ctrl.undoCount == undoBefore + 1, "Text: continuous typing is one undo step")

        // 拖右边柄：变成固定宽度，换行，字号不变
        let id = grown.id
        ctrl.selectFreeformItems(ids: [id])
        spin(0.2)
        let canvas = ctrl.canvasView
        let r = ctrl.state.freeformItems.first { $0.id == id }!.frame
        let startAspect = layer1.fontSize
        dispatchMouseDrag(in: ctrl, fromNorm: CGPoint(x: r.maxX, y: r.midY), toNorm: CGPoint(x: r.minX + r.width * 0.45, y: r.midY))
        spin(0.2)
        if let dragged = ctrl.state.freeformItems.first(where: { $0.id == id }), let l = dragged.textLayer {
            check(!l.autoWidth && l.fontSize == startAspect && l.lineWidth < layer1.naturalSize.width * 0.6 && l.naturalSize.height > layer1.naturalSize.height
                  && abs(dragged.frame.minX - r.minX) < 0.0005 && dragged.frame.width < r.width * 0.5
                  && abs(dragged.frame.width * canvasPx.width / l.naturalSize.width - r.width * canvasPx.width / layer1.naturalSize.width) < 0.001,
                  "Text: dragging the side handle fixes the width, text wraps, size unchanged auto=\(l.autoWidth) lw=\(l.lineWidth) nat=\(layer1.naturalSize) fr=\(dragged.frame) r=\(r)")
            check(ctrl.inlineText?.widthMode.selectedSegment == 1, "Text: panel shows fixed width mode after the drag")
        } else { check(false, "Text: dragged item missing") }
        _ = canvas

        // 7. 右栏：颜色块、色值、字间距；每次操作一步撤销
        guard let editor2 = ctrl.inlineText, editor2.itemID == id else { check(false, "Text: editor after drag"); return }
        CollageColorLibrary.save("#C0392B")
        editor2.rebuildSwatches()
        spin(0.1)
        let rootViews = views(editor2)
        let swatch = rootViews.first { $0.identifier?.rawValue == "collage.swatch.#C0392B" }
        let beforeSwatch = ctrl.undoCount
        if let swatch { click(swatch) }
        check(swatch != nil && ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.colorHex == "#C0392B"
              && ctrl.undoCount == beforeSwatch + 1, "Text: clicking a swatch applies the color in one undo")
        guard let editor3 = ctrl.inlineText else { return }
        editor3.hexField.stringValue = "f80"
        editor3.controlTextDidEndEditing(Notification(name: NSControl.textDidEndEditingNotification, object: editor3.hexField))
        check(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.colorHex == "#FF8800" && editor3.hexField.stringValue == "#FF8800"
              && ctrl.undoCount == beforeSwatch + 2 && CollageColorLibrary.recent.first == "#FF8800", "Text: hex field accepts 3-digit shorthand")
        editor3.setStyle(.tracking(9), key: "~tracking")
        editor3.setStyle(.tracking(11), key: "~tracking")
        check(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.tracking == 11 && ctrl.undoCount == beforeSwatch + 3,
              "Text: tracking scrub coalesces into one undo and reaches the canvas")
        ctrl.performUndo()
        check(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.tracking == 0
              && ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.colorHex == "#FF8800", "Text: undo reverts only the last edit")
        ctrl.performRedo()

        // 8. 一个文本框里的分段样式：选一段改字体、字号、颜色、字间距
        guard let editor4 = ctrl.inlineText else { return }
        editor4.input.string = "Susu and Liu\nJune 29 2023 CD"
        editor4.input.didChangeText()
        editor4.setStyle(.fontSize(60), key: "!reset")
        editor4.setStyle(.tracking(0), key: "!reset2")
        editor4.input.setSelectedRange(NSRange(location: 0, length: 12))
        editor4.setStyle(.fontSize(150), key: "!size")
        editor4.setStyle(.colorHex("#C0392B"), key: "!color")
        editor4.setStyle(.tracking(8), key: "!tr")
        let faces = NSFontManager.shared.availableMembers(ofFontFamily: "Georgia") ?? []
        if let name = faces.first?.first as? String { editor4.setStyle(.fontName(name), key: "!font") }
        guard let richItem = ctrl.state.freeformItems.first(where: { $0.id == id }), let rl = richItem.textLayer else { return }
        check(rl.hasRichRuns && rl.style(at: 3).fontSize == 150 && rl.style(at: 3).colorHex == "#C0392B" && rl.style(at: 3).tracking == 8
              && rl.style(at: 20).fontSize == 60 && rl.style(at: 20).colorHex != "#C0392B" && rl.style(at: 20).tracking == 0
              && rl.text == "Susu and Liu\nJune 29 2023 CD" && editor4.input.string == rl.text,
              "Text: selected range carries its own font, size, color and tracking")
        check(editor4.scopeRange?.length == 12, "Text: panel reports the selection as the style scope")

        // 8b. 最近使用的字体：顺序、去重、上限、持久化、已卸载隐藏、分段改字体也计入、菜单样式与耗时
        let fams = Array(CollageFontLibrary.installedFamilies.prefix(12))
        CollageFontLibrary.resetRecent()
        for f in fams.prefix(10) { CollageFontLibrary.noteUsed(family: f) }
        CollageFontLibrary.noteUsed(family: fams[5])
        let expectRecent = [fams[5]] + fams.prefix(10).reversed().filter { $0 != fams[5] }.prefix(7)
        check(CollageFontLibrary.recent == expectRecent && CollageFontLibrary.recent.count == 8 && Set(CollageFontLibrary.recent).count == 8,
              "Text: recent fonts keep most-recent-first order, dedupe and cap at 8")
        check(UserDefaults.standard.stringArray(forKey: CollageFontLibrary.recentKey) == expectRecent, "Text: recent fonts persist in UserDefaults")
        UserDefaults.standard.set(["No Such Font Family"] + expectRecent, forKey: CollageFontLibrary.recentKey)
        check(CollageFontLibrary.recent == expectRecent, "Text: uninstalled font family is hidden from recents")
        CollageFontLibrary.resetRecent()
        editor4.input.setSelectedRange(NSRange(location: 13, length: 5))
        editor4.setStyle(.fontName(NSFont(name: "Georgia", size: 12)?.fontName ?? "Georgia"), key: "!rf1")
        editor4.input.setSelectedRange(NSRange(location: 0, length: 4))
        if let menloFace = (NSFontManager.shared.availableMembers(ofFontFamily: "Menlo")?.first?.first as? String) {
            editor4.setStyle(.fontName(menloFace), key: "!rf2")
        }
        check(CollageFontLibrary.recent == ["Menlo", "Georgia"], "Text: range font change updates recents (\(CollageFontLibrary.recent))")
        let fontItems = editor4.fontPicker.itemArray
        check(fontItems.count > 4 && fontItems[0].title == L10n.t("collage.edit.recentFonts", "最近使用") && !fontItems[0].isEnabled
              && fontItems[1].title == "Menlo" && fontItems[2].title == "Georgia" && fontItems[3].isSeparatorItem
              && fontItems[4].tag == CollageFontMenuController.systemTag,
              "Text: font popup lists a recents section, a separator, then system font and all families")
        check(editor4.fontPicker.titleOfSelectedItem == "Menlo" && !editor4.fontMenu.isSystemSelected, "Text: popup shows the family of the selection")
        CollageFontLibrary.dropTitleCache()
        editor4.fontMenu.rebuild(selecting: "Menlo")
        let t0 = CFAbsoluteTimeGetCurrent()
        editor4.fontMenu.menuNeedsUpdate(editor4.fontPicker.menu!)
        let openMs = (CFAbsoluteTimeGetCurrent() - t0) * 1000
        let nFam = CollageFontLibrary.installedFamilies.count
        FileHandle.standardError.write(Data("Text: font popup cold open styling \(String(format: "%.1f", openMs)) ms for \(nFam) families\n".utf8))
        check(openMs < 200, "Text: font popup opens fast (\(String(format: "%.1f", openMs)) ms, \(nFam) families)")
        let styledItems = editor4.fontPicker.itemArray.filter { $0.tag == 0 && !$0.isSeparatorItem }
        let badItems = styledItems.filter { $0.attributedTitle?.string != $0.title || $0.title.isEmpty }
        FileHandle.standardError.write(Data("Text: unstyled items \(badItems.count) of \(styledItems.count) \(badItems.prefix(3).map { $0.title })\n".utf8))
        let warmStart = CFAbsoluteTimeGetCurrent()
        CollageFontLibrary.prewarm()
        while CollageFontLibrary.isPrewarming, CFAbsoluteTimeGetCurrent() - warmStart < 5 { spin(0.05) }
        editor4.fontMenu.rebuild(selecting: "Menlo")
        let w0 = CFAbsoluteTimeGetCurrent()
        editor4.fontMenu.menuNeedsUpdate(editor4.fontPicker.menu!)
        let warmMs = (CFAbsoluteTimeGetCurrent() - w0) * 1000
        FileHandle.standardError.write(Data("Text: font popup warm open styling \(String(format: "%.1f", warmMs)) ms\n".utf8))
        check(warmMs < 50, "Text: font popup opens in \(String(format: "%.1f", warmMs)) ms once the background warm-up is done")
        check(styledItems.count >= nFam && styledItems.allSatisfy { $0.attributedTitle?.string == $0.title && !$0.title.isEmpty },
              "Text: every family keeps its plain title (type-to-select) and carries a styled title")
        CollageFontLibrary.resetRecent()
        editor4.fontMenu.rebuild(selecting: "Menlo")
        spin(0.2)

        // 字体菜单悬停实时预览：高亮切换时画布实时变字但不加撤销步骤，关闭取消后还原原字体
        if let menu = editor4.fontPicker.menu,
           let hoverItem = menu.items.first(where: { $0.tag == 0 && $0.isEnabled && $0.title == "Georgia" }) {
            let undoBeforeHover = ctrl.undoCount
            let checkLoc = editor4.scopeRange?.location ?? 0
            let fontBeforeHover = ctrl.state.freeformItems.first(where: { $0.id == editor4.itemID })?.textLayer?.style(at: checkLoc).fontName
            editor4.fontMenu.menuWillOpen(menu)
            editor4.fontMenu.menu(menu, willHighlight: hoverItem)
            let previewFont = canvas.state.freeformItems.first(where: { $0.id == editor4.itemID })?.textLayer?.style(at: checkLoc).fontName
            let previewFamily = previewFont.flatMap { NSFont(name: $0, size: 12)?.familyName }
            check(previewFamily == "Georgia" && ctrl.undoCount == undoBeforeHover,
                  "Text: hovering a font in menu live-previews on canvas without adding undo (family=\(previewFamily ?? "-"))")
            editor4.fontMenu.menuDidClose(menu)
            spin(0.15)
            let restoredFont = canvas.state.freeformItems.first(where: { $0.id == editor4.itemID })?.textLayer?.style(at: checkLoc).fontName
            check(restoredFont == fontBeforeHover && ctrl.undoCount == undoBeforeHover,
                  "Text: closing font menu without picking restores original font cleanly")
        }

        // 形状填充独立透明度与向下兼容解码：0% 透明仅留边框、半透明填充与边框独立
        do {
            let oldShapeJSON = ##"{"kind":"rectangle","fillHex":"#1F1F1F","strokeWidth":4,"strokeHex":"#FFFFFF","dashed":false}"##
            let decodedOld = try? JSONDecoder().decode(CollageShapeLayer.self, from: Data(oldShapeJSON.utf8))
            check(decodedOld?.fillOpacity == 1.0 && decodedOld?.isFillVisiblyTransparent == false,
                  "Shape: legacy JSON without fillOpacity decodes with fillOpacity=1.0")
            let semi = CollageShapeLayer(kind: .rectangle, fillHex: "#C84B31", fillOpacity: 0.35, strokeWidth: 6, strokeHex: "#1F1F1F", dashed: false)
            let rt = (try? JSONEncoder().encode(semi)).flatMap { try? JSONDecoder().decode(CollageShapeLayer.self, from: $0) }
            check(rt == semi && semi.isFillVisiblyTransparent == false, "Shape: fillOpacity round-trips through Codable")
            let clearFill = CollageShapeLayer(kind: .rectangle, fillHex: "#1F1F1F", fillOpacity: 0.0, strokeWidth: 4, strokeHex: "#1F1F1F", dashed: false)
            check(clearFill.isFillVisiblyTransparent, "Shape: 0% fillOpacity reports isFillVisiblyTransparent=true")
        }

        // 画布预览、导出 PNG、复制渲染同一份富文本：逐像素比对
        // 只留文字和纯白底，避免照片预览与导出的重采样差异混进比对。
        var textOnly = ctrl.state
        textOnly.freeformItems = textOnly.freeformItems.filter { $0.textLayer != nil }
        textOnly.background = .solid("#FFFFFF")
        ctrl.commitState(textOnly, actionName: "Text only")
        spin(0.3)
        canvas.hideChromeForSnapshot = true
        canvas.display()
        spin(0.2)
        let cr = canvas.canvasRectInView
        if let rep = canvas.bitmapImageRepForCachingDisplay(in: cr), let exported = CollageRenderer.renderFinalCGImage(state: ctrl.state) {
            canvas.cacheDisplay(in: cr, to: rep)
            if let snap = rep.cgImage {
                let w = snap.width, h = snap.height
                let a = textBytes(snap, width: w, height: h)
                let b = textBytes(exported, width: w, height: h)
                let frame = richItem.frame
                let x0 = Int(frame.minX * CGFloat(w)), x1 = min(w, Int(frame.maxX * CGFloat(w)) + 1)
                let y0 = Int(frame.minY * CGFloat(h)), y1 = min(h, Int(frame.maxY * CGFloat(h)) + 1)
                var diff = 0, total = 0, ink = 0
                for y in max(0, y0)..<y1 { for x in max(0, x0)..<x1 {
                    let i = (y * w + x) * 4
                    for c in 0..<3 { diff += abs(Int(a[i + c]) - Int(b[i + c])); total += 1 }
                    if a[i] != a[(max(0, y0) * w + max(0, x0)) * 4] { ink += 1 }
                } }
                let mean = Double(diff) / Double(max(1, total))
                // 画布截图与导出图按同一尺寸重采样后比对，小字号的抗锯齿差异在全链里 2.8–4.1 之间浮动（满分 255），阈值取 6
                check(ink > 200 && mean < 6.0, "Text: canvas preview and exported pixels agree for rich text (mean diff \(String(format: "%.2f", mean)), ink \(ink))")
                try? exported.png().write(to: out.appendingPathComponent("text-export-\(lang).png"))
            } else { check(false, "Text: canvas snapshot image") }
        } else { check(false, "Text: canvas snapshot or export") }
        canvas.hideChromeForSnapshot = false
        // 复制 / 透明 PNG 与画布共用同一路径：同一图层两次绘制逐字节一致
        if let a = textInk(rl), let b = textInk(rl) { check(a.bytes == b.bytes, "Text: repeated draw of the rich layer is byte-identical") }

        // 9. 双击文字：画布原位编辑，Esc 取消，⌘Return 提交
        ctrl.selectFreeformItems(ids: [])
        let countBeforeEdit = ctrl.undoCount
        let originalText = rl.text
        ctrl.canvasEditText(id)
        spin(0.3)
        guard let overlay = ctrl.textSession.overlay, let panel = ctrl.inlineText else { check(false, "Text: overlay did not open"); return }
        check(overlay.superview === canvas && canvas.hiddenTextItemID == id && overlay.string == originalText
              && window.firstResponder === overlay && overlay.frame.width > 20,
              "Text: double-click opens an on-canvas editor holding the same text")
        let ovRect = ctrl.textOverlayRect(for: ctrl.state.freeformItems.first { $0.id == id }!)
        check(abs(overlay.frame.minX - ovRect.minX) < 0.5 && abs(overlay.frame.width - ovRect.width) < 0.5, "Text: editor sits over the text box")
        let firstFont = overlay.textStorage?.attribute(.font, at: 0, effectiveRange: nil) as? NSFont
        let lastFont = overlay.textStorage?.attribute(.font, at: max(0, originalText.utf16.count - 1), effectiveRange: nil) as? NSFont
        check((firstFont?.pointSize ?? 0) > (lastFont?.pointSize ?? 0) * 1.8, "Text: editor shows the mixed sizes at the canvas zoom")
        overlay.setSelectedRange(NSRange(location: 0, length: 0))
        window.layoutIfNeeded(); spin(0.2)
        snapshotWindow(window, to: out.appendingPathComponent("text-edit-\(lang).png"))
        overlay.string = "Mia and Leo"
        overlay.didChangeText()
        check(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text == "Mia and Leo" && panel.input.string == "Mia and Leo",
              "Text: typing on the canvas updates the document and the panel text box")
        panel.input.string = "Mia and Leo Forever"
        panel.input.didChangeText()
        check(overlay.string == "Mia and Leo Forever" && ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text == "Mia and Leo Forever",
              "Text: typing in the panel updates the on-canvas editor")
        overlay.onCommit?()
        check(ctrl.textSession.overlay == nil && canvas.hiddenTextItemID == nil
              && ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text == "Mia and Leo Forever" && ctrl.undoCount > countBeforeEdit,
              "Text: Command-Return commits the on-canvas edit")
        let committed = ctrl.state
        let countCommitted = ctrl.undoCount
        ctrl.canvasEditText(id)
        spin(0.2)
        if let o2 = ctrl.textSession.overlay {
            o2.string = "Discard me"
            o2.didChangeText()
            check(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text == "Discard me", "Text: second edit applies live")
            o2.onCancel?()
            spin(0.2)
            check(ctrl.textSession.overlay == nil && ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text == "Mia and Leo Forever"
                  && ctrl.undoCount == countCommitted && ctrl.state.freeformItems == committed.freeformItems,
                  "Text: Esc cancels the on-canvas edit and restores the text ov=\(ctrl.textSession.overlay == nil) txt=\(ctrl.state.freeformItems.first { $0.id == id }?.textLayer?.text ?? "nil") undo=\(ctrl.undoCount)/\(countCommitted) base=\(String(describing: ctrl.textSession.baseline)) eq=\(ctrl.state.freeformItems == committed.freeformItems)")
        } else { check(false, "Text: second overlay") }

        // 10. 右栏截图（选中、有分段样式）
        ctrl.selectFreeformItems(ids: [id])
        spin(0.3)
        if let e = ctrl.inlineText {
            e.input.setSelectedRange(NSRange(location: 0, length: 3))
            window.layoutIfNeeded(); spin(0.3)
        }
        snapshotWindow(window, to: out.appendingPathComponent("text-inspector-\(lang).png"))
        ctrl.selectFreeformItems(ids: [])
    }
}

private extension CGImage {
    func png() throws -> Data {
        let rep = NSBitmapImageRep(cgImage: self)
        guard let data = rep.representation(using: .png, properties: [:]) else { throw CocoaError(.fileWriteUnknown) }
        return data
    }
}
