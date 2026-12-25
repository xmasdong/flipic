import AppKit
import Foundation

/// 预览成品与画布外背景：纸外裁切、无控制柄、按钮 / 菜单 / 按键 / Esc / 点击开关，背景色持久并真正画出来。
extension CollageSelfTest {
    private static func spin(_ t: TimeInterval = 0.15) { RunLoop.current.run(until: Date().addingTimeInterval(t)) }

    private static func canvasRep(_ ctrl: CollageWindowController) -> NSBitmapImageRep? {
        let v = ctrl.canvasView
        ctrl.window?.layoutIfNeeded()
        spin(0.2)
        guard let rep = v.bitmapImageRepForCachingDisplay(in: v.bounds) else { return nil }
        v.cacheDisplay(in: v.bounds, to: rep)
        return rep
    }

    /// 视图坐标（左下原点）取色。
    private static func sample(_ rep: NSBitmapImageRep, _ canvas: NSView, _ p: CGPoint) -> [CGFloat] {
        let x = Int(p.x * CGFloat(rep.pixelsWide) / canvas.bounds.width)
        let y = Int((canvas.bounds.height - p.y) * CGFloat(rep.pixelsHigh) / canvas.bounds.height)
        guard let c = rep.colorAt(x: max(0, min(rep.pixelsWide - 1, x)), y: max(0, min(rep.pixelsHigh - 1, y)))?.usingColorSpace(.sRGB)
        else { return [-1, -1, -1] }
        return [c.redComponent, c.greenComponent, c.blueComponent]
    }

    private static func close(_ a: [CGFloat], _ rgb: (CGFloat, CGFloat, CGFloat), _ tol: CGFloat = 0.04) -> Bool {
        abs(a[0] - rgb.0) <= tol && abs(a[1] - rgb.1) <= tol && abs(a[2] - rgb.2) <= tol
    }

    private static func sameBytes(_ a: NSBitmapImageRep, _ b: NSBitmapImageRep) -> Bool {
        guard a.pixelsWide == b.pixelsWide, a.pixelsHigh == b.pixelsHigh,
              let da = a.bitmapData, let db = b.bitmapData else { return false }
        return memcmp(da, db, a.bytesPerRow * a.pixelsHigh) == 0
    }

    private static func findButton(_ tip: String, in view: NSView) -> NSButton? {
        if let b = view as? NSButton, b.toolTip == tip { return b }
        for s in view.subviews { if let b = findButton(tip, in: s) { return b } }
        return nil
    }

    private static func key(_ code: UInt16, _ chars: String, _ ctrl: CollageWindowController) {
        guard let w = ctrl.window,
              let e = NSEvent.keyEvent(with: .keyDown, location: .zero, modifierFlags: [], timestamp: 0,
                                       windowNumber: w.windowNumber, context: nil, characters: chars,
                                       charactersIgnoringModifiers: chars, isARepeat: false, keyCode: code) else { return }
        ctrl.canvasView.keyDown(with: e)
    }

    private static func mouse(_ type: NSEvent.EventType, at viewPoint: CGPoint, _ ctrl: CollageWindowController) -> NSEvent? {
        guard let w = ctrl.window else { return nil }
        let p = ctrl.canvasView.convert(viewPoint, to: nil)
        return NSEvent.mouseEvent(with: type, location: p, modifierFlags: [], timestamp: 0,
                                  windowNumber: w.windowNumber, context: nil, eventNumber: 0, clickCount: 1, pressure: 1)
    }

    static func verifyPreview(_ ctrl: CollageWindowController, _ urls: [URL], _ out: URL) {
        guard let window = ctrl.window else { check(false, "Preview: window"); return }
        let canvas = ctrl.canvasView
        let defaults = UserDefaults.standard
        let savedRaw = defaults.object(forKey: CollagePasteboard.defaultsKey)
        defer {
            if let savedRaw { defaults.set(savedRaw, forKey: CollagePasteboard.defaultsKey) }
            else { defaults.removeObject(forKey: CollagePasteboard.defaultsKey) }
            CollagePasteboard.current = (savedRaw as? Int).flatMap(CollagePasteboard.init(rawValue:)) ?? .dark
        }

        ctrl.present(photoURLs: Array(urls.prefix(9)))
        ctrl.switchMode(to: .freeform)
        spin(0.3)
        check(!canvas.isPreviewingFinal, "Preview: starts off")

        // 一张压住右边纸边、大半在纸外的照片，一张在纸内。
        var a = CollageItem(url: urls[0], frame: CGRect(x: 0.08, y: 0.12, width: 0.45, height: 0.6))
        a.imageAspect = CollageRenderer.imageAspect(for: urls[0])
        var b = CollageItem(url: urls[1 % urls.count], frame: CGRect(x: 0.72, y: 0.2, width: 0.6, height: 0.55))
        b.imageAspect = CollageRenderer.imageAspect(for: urls[1 % urls.count])
        var doc = ctrl.state
        doc.freeformItems = [a, b]
        doc.freeformGroups = []
        doc.background = .solid("#F3EBDD")
        ctrl.commitState(doc, actionName: "Preview test")
        canvas.fitCanvasToWindow()
        spin(0.5)
        canvas.selectedIDs = [b.id]
        spin(0.2)

        let cr = canvas.canvasRectInView
        let outsidePoint = CGPoint(x: cr.maxX + (canvas.bounds.width - cr.maxX) * 0.5, y: cr.minY + cr.height * 0.45)
        let hasRoom = canvas.bounds.width - cr.maxX > 24
        check(hasRoom, "Preview: fixture leaves room outside the page")

        // 1. 暗色底：编辑态下，纸外照片是半透明的，所以不等于底色。
        CollagePasteboard.current = .dark
        let normalDark = canvasRep(ctrl)
        if let rep = normalDark {
            check(!close(sample(rep, canvas, outsidePoint), CollagePasteboard.dark.rgb, 0.05),
                  "Preview: normal view shows the off-page photo outside the page")
        }

        // 2. 白色底下的截图 + 预览
        CollagePasteboard.current = .white
        spin(0.2)
        let normalWhite = canvasRep(ctrl)
        snapshotWindow(window, to: out.appendingPathComponent("preview-1-normal-white.png"))
        if let rep = normalWhite {
            check(!close(sample(rep, canvas, outsidePoint), CollagePasteboard.white.rgb, 0.02),
                  "Preview: white pasteboard keeps the off-page photo visible")
        }

        // 3. 按钮开关
        let button = findButton(CollagePreviewText.tooltip, in: window.contentView ?? NSView())
        check(button != nil, "Preview: toolbar button exists with tooltip")
        button?.performClick(nil)
        spin(0.3)
        check(canvas.isPreviewingFinal && button?.state == .on, "Preview: toolbar button turns preview on")
        let previewWhite = canvasRep(ctrl)
        snapshotWindow(window, to: out.appendingPathComponent("preview-2-final-white.png"))
        if let rep = previewWhite {
            check(close(sample(rep, canvas, outsidePoint), CollagePasteboard.white.rgb, 0.02),
                  "Preview: outside the page equals the pasteboard colour")
            check(close(sample(rep, canvas, CGPoint(x: cr.maxX + 14, y: cr.midY)), CollagePasteboard.white.rgb, 0.04),
                  "Preview: pixel just outside the page edge is clipped")
        }
        if let n = normalWhite, let p = previewWhite { check(!sameBytes(n, p), "Preview: differs from normal view") }

        // 取消选中后画面不变 = 预览里没有选中框、柄、徽标
        canvas.selectedIDs = []
        spin(0.2)
        if let p = previewWhite, let q = canvasRep(ctrl) { check(sameBytes(p, q), "Preview: no selection frame or handles drawn") }
        canvas.selectedIDs = [b.id]
        spin(0.1)

        button?.performClick(nil)
        spin(0.2)
        check(!canvas.isPreviewingFinal && button?.state == .off, "Preview: toolbar button turns preview off")

        // 4. 菜单项
        var menuItem: NSMenuItem?
        for top in NSApp.mainMenu?.items ?? [] {
            for it in top.submenu?.items ?? [] where it.title == CollagePreviewText.title { menuItem = it }
        }
        check(menuItem != nil && menuItem?.keyEquivalent == "p" && menuItem?.keyEquivalentModifierMask == [.command, .shift],
              "Preview: View menu item with Cmd-Shift-P")
        if let it = menuItem, let action = it.action {
            _ = NSApp.sendAction(action, to: ctrl, from: it)
            spin(0.2)
            check(canvas.isPreviewingFinal, "Preview: menu item turns preview on")
            _ = ctrl.validateMenuItem(it)
            check(it.state == .on, "Preview: menu item shows a check while previewing")
            _ = NSApp.sendAction(action, to: ctrl, from: it)
            spin(0.2)
            check(!canvas.isPreviewingFinal, "Preview: menu item turns preview off")
        }

        // 5. 按键：反斜杠开，Esc 关；再开，点画布关
        key(42, "\\", ctrl)
        check(canvas.isPreviewingFinal, "Preview: backslash key turns preview on")
        key(53, "\u{1b}", ctrl)
        check(!canvas.isPreviewingFinal, "Preview: Esc leaves preview")
        key(42, "\\", ctrl)
        key(51, "\u{7f}", ctrl)   // Delete 在预览中不该删东西
        check(ctrl.state.freeformItems.count == 2, "Preview: editing keys are ignored while previewing")
        if let down = mouse(.leftMouseDown, at: CGPoint(x: cr.midX, y: cr.midY), ctrl) { canvas.mouseDown(with: down) }
        if let up = mouse(.leftMouseUp, at: CGPoint(x: cr.midX, y: cr.midY), ctrl) { canvas.mouseUp(with: up) }
        check(!canvas.isPreviewingFinal, "Preview: clicking the canvas leaves preview")
        check(ctrl.state.freeformItems.count == 2 && ctrl.state.freeformItems[0].frame == a.frame,
              "Preview: the exit click does not move anything")

        // 6. 模板模式与长图模式
        ctrl.switchMode(to: .template)
        spin(0.4)
        canvas.fitCanvasToWindow()
        canvas.selectedIndex = 0
        spin(0.3)
        let templateNormal = canvasRep(ctrl)
        canvas.isPreviewingFinal = true
        let templatePreview = canvasRep(ctrl)
        check(canvas.isPreviewingFinal, "Preview: works in template mode")
        if let n = templateNormal, let p = templatePreview { check(!sameBytes(n, p), "Preview: template selection frame hidden") }
        canvas.isPreviewingFinal = false

        ctrl.switchMode(to: .strip)
        spin(0.4)
        var sdoc = ctrl.state
        sdoc.stripItems = Array(urls.prefix(3)).map {
            var it = CollageItem(url: $0, frame: CGRect(x: 0, y: 0, width: 1, height: 1))
            it.imageAspect = CollageRenderer.imageAspect(for: $0)
            return it
        }
        ctrl.commitState(sdoc, actionName: "Preview strip")
        canvas.fitCanvasToWindow()
        canvas.selectedIndex = 0
        spin(0.4)
        let stripNormal = canvasRep(ctrl)
        canvas.isPreviewingFinal = true
        let stripPreview = canvasRep(ctrl)
        check(canvas.isPreviewingFinal, "Preview: works in strip mode")
        if let n = stripNormal, let p = stripPreview { check(!sameBytes(n, p), "Preview: strip selection frame hidden") }
        canvas.isPreviewingFinal = false
        ctrl.switchMode(to: .freeform)
        spin(0.3)
        check(!canvas.isPreviewingFinal, "Preview: left off after tests")

        // 7. 画布外背景：持久化、真正画出、右键菜单
        let freeCR = canvas.canvasRectInView
        let rulerInset = canvas.rulersVisible ? CollageCanvasView.rulerThickness : 0
        let corner = CGPoint(x: rulerInset + 6, y: 6)
        let cornerFree = !freeCR.insetBy(dx: -6, dy: -6).contains(corner)
        for option in CollagePasteboard.allCases {
            CollagePasteboard.current = option
            spin(0.15)
            check(defaults.integer(forKey: CollagePasteboard.defaultsKey) == option.rawValue,
                  "Pasteboard: \(option) persisted in UserDefaults")
            if cornerFree, let rep = canvasRep(ctrl) {
                let got = sample(rep, canvas, corner)
                NSLog("PREVIEWTEST corner %@ = %@ want %@", "\(option)", "\(got)", "\(option.rgb)")
                check(close(got, option.rgb, 0.09), "Pasteboard: \(option) is drawn outside the page")
            }
        }
        check(CollagePasteboard.dark.title != CollagePasteboard.white.title && !CollagePasteboard.menuTitle.isEmpty,
              "Pasteboard: option titles exist")

        CollagePasteboard.current = .white
        canvas.selectedIDs = [ctrl.state.freeformItems[0].id]
        spin(0.2)
        snapshotWindow(window, to: out.appendingPathComponent("preview-3-selected-white.png"))
        CollagePasteboard.current = .dark
        spin(0.2)
        snapshotWindow(window, to: out.appendingPathComponent("preview-4-selected-dark.png"))

        let freeCR2 = canvas.canvasRectInView
        let outsideEmpty = CGPoint(x: rulerInset + 6, y: freeCR2.minY - 6 > 6 ? 6 : canvas.bounds.height - rulerInset - 6)
        if !freeCR2.contains(outsideEmpty), let w = ctrl.window,
           let ev = NSEvent.mouseEvent(with: .rightMouseDown, location: canvas.convert(outsideEmpty, to: nil), modifierFlags: [],
                                       timestamp: 0, windowNumber: w.windowNumber, context: nil, eventNumber: 0, clickCount: 1, pressure: 1) {
            let menu = canvas.menu(for: ev)
            let sub = menu?.items.first { $0.title == CollagePasteboard.menuTitle }?.submenu
            check(sub?.items.count == 5, "Pasteboard: right-click outside the page offers 5 options")
            check(sub?.items.first(where: { $0.state == .on })?.tag == CollagePasteboard.dark.rawValue,
                  "Pasteboard: right-click menu checks the current colour")
            if let item = sub?.items.first(where: { $0.tag == CollagePasteboard.lightGray.rawValue }), let action = item.action {
                _ = NSApp.sendAction(action, to: item.target, from: item)
                check(CollagePasteboard.current == .lightGray, "Pasteboard: choosing from the right-click menu applies it")
            }
            canvas.isPreviewingFinal = true
            check(canvas.menu(for: ev) == nil, "Preview: no context menu while previewing")
            canvas.isPreviewingFinal = false
        } else {
            check(false, "Pasteboard: found an empty point outside the page for right-click")
        }
        canvas.selectedIDs = []

        // 8. 原位文字编辑框：进预览、切页都要收起，不能盖在别的页面或预览上。
        ctrl.beginNewCaption()
        if let editor = ctrl.inlineText {
            editor.input.string = "Overlay check"
            editor.input.didChangeText()
            spin(0.2)
            if let textID = ctrl.state.freeformItems.last(where: { $0.textLayer != nil })?.id {
                ctrl.openCanvasTextEditor(textID)
                check(ctrl.textSession.overlay != nil, "Preview: on-canvas text editor opens")
                ctrl.toggleFinalPreview(nil)
                check(canvas.isPreviewingFinal && ctrl.textSession.overlay == nil, "Preview: entering preview closes the on-canvas text editor")
                ctrl.toggleFinalPreview(nil)
                spin(0.1)
                ctrl.openCanvasTextEditor(textID)
                check(ctrl.textSession.overlay != nil, "Preview: on-canvas text editor reopens after preview")
                ctrl.pages.addPage()
                spin(0.2)
                check(ctrl.textSession.overlay == nil && canvas.hiddenTextItemID == nil,
                      "Pages: switching pages closes the on-canvas text editor")
            } else { check(false, "Preview: text item for overlay check") }
        } else { check(false, "Preview: caption editor for overlay check") }
    }
}
