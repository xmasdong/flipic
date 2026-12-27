import AppKit
import CoreGraphics
import Foundation

/// 多页项目与模板页：页面增删复制排序改名、撤销、页内编辑互不影响、模板页应用与传播、
/// 多页导出的文件和像素、草稿保存与旧草稿兼容、20 页切换速度，以及三张验收截图。
extension CollageSelfTest {
    /// 用 Task.sleep 让出主队列：自测可能跑在 Task { @MainActor } 里，同步地转 RunLoop 不会执行主队列上的回调。
    @MainActor private static func spin(_ t: TimeInterval = 0.12) async {
        try? await Task.sleep(nanoseconds: UInt64(t * 1_000_000_000))
    }

    @MainActor private static func wait(_ seconds: TimeInterval = 10, until condition: () -> Bool) async -> Bool {
        let deadline = Date().addingTimeInterval(seconds)
        while Date() < deadline {
            if condition() { return true }
            await spin(0.05)
        }
        return condition()
    }

    private static func rgba(_ image: CGImage, _ x: Int, _ y: Int) -> [Int] {
        var px = [UInt8](repeating: 0, count: 4)
        guard let ctx = CGContext(data: &px, width: 1, height: 1, bitsPerComponent: 8, bytesPerRow: 4,
                                  space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                  bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return [] }
        ctx.draw(image, in: CGRect(x: -x, y: -(image.height - 1 - y), width: image.width, height: image.height))
        return px.map(Int.init)
    }

    private static func near(_ a: [Int], _ r: Int, _ g: Int, _ b: Int, _ tol: Int = 3) -> Bool {
        a.count == 4 && abs(a[0] - r) <= tol && abs(a[1] - g) <= tol && abs(a[2] - b) <= tol
    }

    private static func bytes(_ image: CGImage) -> Data {
        let w = image.width, h = image.height
        var data = Data(count: w * h * 4)
        data.withUnsafeMutableBytes { raw in
            if let ctx = CGContext(data: raw.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                                   space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                   bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) {
                ctx.draw(image, in: CGRect(x: 0, y: 0, width: w, height: h))
            }
        }
        return data
    }

    private static func load(_ url: URL) -> CGImage? {
        guard let src = CGImageSourceCreateWithURL(url as CFURL, nil) else { return nil }
        return CGImageSourceCreateImageAtIndex(src, 0, nil)
    }

    private static func residentMegabytes() -> Double {
        var info = mach_task_basic_info()
        var count = mach_msg_type_number_t(MemoryLayout<mach_task_basic_info>.size / MemoryLayout<natural_t>.size)
        let kr = withUnsafeMutablePointer(to: &info) {
            $0.withMemoryRebound(to: integer_t.self, capacity: Int(count)) {
                task_info(mach_task_self_, task_flavor_t(MACH_TASK_BASIC_INFO), $0, &count)
            }
        }
        return kr == KERN_SUCCESS ? Double(info.resident_size) / 1_048_576 : 0
    }

    @MainActor static func verifyPages(_ ctrl: CollageWindowController, _ urls: [URL], _ out: URL) async {
        guard let window = ctrl.window, urls.count >= 9 else { check(false, "Pages: fixtures"); return }
        let pages = ctrl.pages
        let lang = (Locale.preferredLanguages.first ?? "xx").replacingOccurrences(of: "-", with: "_")
        let fm = FileManager.default
        let work = out.appendingPathComponent("pages-work-\(lang)", isDirectory: true)
        try? fm.removeItem(at: work)
        try? fm.createDirectory(at: work, withIntermediateDirectories: true)
        window.setContentSize(NSSize(width: 1320, height: 840))
        func title(_ id: UUID) -> String { pages.project.title(of: id) }
        func pageState(_ id: UUID) -> CollageDocumentState? { pages.project.entry(id)?.state }
        func render(_ state: CollageDocumentState, scale: CGFloat = 1) -> CGImage? {
            CollageRenderer.renderFinalCGImage(state: state, highResScale: scale)
        }
        func fileSize(_ url: URL) -> CGSize? { load(url).map { CGSize(width: $0.width, height: $0.height) } }

        // ---- 1. 新文档就是一页 ----
        ctrl.present(photoURLs: Array(urls.prefix(6)))
        ctrl.switchMode(to: .freeform)
        await spin(0.3)
        check(pages.pageCount == 1 && pages.project.masters.isEmpty && !pages.hasMultiplePages && pages.persistableProject() == nil,
              "Pages: a new document is a one-page project and stays in the old draft format")
        let first = pages.currentID
        let firstItems = ctrl.state.freeformItems.count
        let basePreset = ctrl.state.canvasPreset
        check(firstItems == 6, "Pages: first page holds the six seeded photos")

        // ---- 2. 新建页面继承比例和版式，内容为空；编辑只落在当前页 ----
        pages.addPage()
        await spin()
        let second = pages.currentID
        check(pages.pageCount == 2 && pages.currentPageIndex == 1 && second != first, "Pages: add page appends and selects it")
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.canvasPreset == basePreset && ctrl.state.mode == .freeform
              && ctrl.state.photoSlots.isEmpty, "Pages: new page inherits ratio and mode but starts empty")
        ctrl.placePhotosOnCanvas([urls[6]], replaceIndex: nil, insertIndex: nil, dropNormCenter: CGPoint(x: 0.5, y: 0.5))
        await spin()
        check(ctrl.state.freeformItems.count == 1, "Pages: a photo placed on page 2 lands on page 2")
        pages.select(first)
        await spin()
        check(ctrl.state.freeformItems.count == firstItems && pageState(second)?.freeformItems.count == 1,
              "Pages: page 1 is untouched by page 2 edits")
        var bg = ctrl.state
        bg.background = .solid("#C0D0E0")
        bg.choseSolidColor = true
        ctrl.commitState(bg, actionName: "bg")
        pages.select(second)
        await spin()
        check(ctrl.state.background == .solid("#FFFFFF") && pageState(first)?.background == .solid("#C0D0E0"),
              "Pages: background change on page 1 does not reach page 2")
        check(ctrl.selectedIDs.isEmpty, "Pages: switching pages clears the selection")

        // ---- 3. 页内编辑与页面操作共用一条撤销时间线 ----
        ctrl.performUndo()
        await spin()
        check(pages.currentID == first && ctrl.state.background == .solid("#FFFFFF"), "Pages: undo reverts the page-1 edit and opens that page")
        ctrl.performUndo()
        await spin()
        check(pages.currentID == second && ctrl.state.freeformItems.isEmpty, "Pages: undo reverts the photo on page 2")
        ctrl.performUndo()
        await spin()
        check(pages.pageCount == 1 && pages.currentID == first, "Pages: undo removes the added page")
        for _ in 0..<3 { ctrl.performRedo(); await spin() }
        check(pages.pageCount == 2 && pageState(second)?.freeformItems.count == 1 && pageState(first)?.background == .solid("#C0D0E0"),
              "Pages: three redos replay add, photo and background in order")
        pages.select(second)
        // ---- 4. 复制 ----
        pages.select(first)
        pages.duplicatePages([first])
        await spin()
        check(pages.pageCount == 3 && pages.project.pages[1].id == pages.currentID, "Pages: duplicate inserts the copy after the source and opens it")
        let copyID = pages.currentID
        check(ctrl.state.freeformItems == pageState(first)?.freeformItems && ctrl.state.background == pageState(first)?.background,
              "Pages: duplicate has the same content")
        var trimmed = ctrl.state
        trimmed.freeformItems.removeLast()
        ctrl.commitState(trimmed, actionName: "trim")
        check(pageState(first)?.freeformItems.count == firstItems && ctrl.state.freeformItems.count == firstItems - 1,
              "Pages: editing the duplicate leaves the original alone")
        ctrl.performUndo()
        ctrl.performUndo()
        check(pages.pageCount == 2 && !pages.project.pages.contains { $0.id == copyID }, "Pages: undo walks back through the edit and the duplicate")
        for _ in 0..<2 { ctrl.performRedo() }
        await spin()

        // ---- 5. 改名、排序、删除，都能撤销 ----
        pages.rename(copyID, to: "Ceremony")
        check(title(copyID) == "Ceremony", "Pages: rename")
        ctrl.performUndo()
        check(title(copyID) == L10n.f("collage.pages.pageN", "页面 %d", 2), "Pages: rename is undoable")
        ctrl.performRedo()
        check(title(copyID) == "Ceremony", "Pages: rename redo")
        let orderBefore = pages.project.pages.map(\.id)
        pages.movePages([second], toIndex: 0)
        check(pages.project.pages.first?.id == second && pages.project.pages.count == 3, "Pages: reorder moves a page to the front")
        ctrl.performUndo()
        check(pages.project.pages.map(\.id) == orderBefore, "Pages: reorder is undoable")
        pages.movePages([first], toIndex: 3)
        check(pages.project.pages.last?.id == first, "Pages: reorder to the end")
        ctrl.performUndo()
        let snapshotBeforeDelete = pages.project.pages
        pages.select(copyID)
        pages.deletePages([copyID])
        check(pages.pageCount == 2 && pages.project.entry(copyID) == nil && pages.project.entry(pages.currentID) != nil, "Pages: delete")
        ctrl.performUndo()
        await spin()
        check(pages.project.pages.map(\.id) == snapshotBeforeDelete.map(\.id) && pageState(copyID) == snapshotBeforeDelete[1].state,
              "Pages: delete is undoable and restores the page content")
        ctrl.performRedo()
        ctrl.performUndo()
        pages.deletePages(Set(pages.project.pages.map(\.id)))
        check(pages.pageCount == 3, "Pages: the last page cannot be deleted")

        // ---- 5b. 页面条多选（Ctrl/Cmd/Shift）、Delete 删除、Ctrl+C / Ctrl+V 复制粘贴 ----
        if let list = pages.strip?.listView {
            func clickPage(_ id: UUID, mods: NSEvent.ModifierFlags = []) {
                guard let pt = list.center(of: id) else { return }
                let winPt = list.convert(pt, to: nil)
                let down = NSEvent.mouseEvent(with: .leftMouseDown, location: winPt, modifierFlags: mods,
                                              timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                              context: nil, eventNumber: 31, clickCount: 1, pressure: 1)!
                let up = NSEvent.mouseEvent(with: .leftMouseUp, location: winPt, modifierFlags: mods,
                                            timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                            context: nil, eventNumber: 32, clickCount: 1, pressure: 0)!
                if mods.contains(.control) {
                    check(list.menu(for: down) == nil, "Pages: Ctrl+LeftClick does not hijack context menu")
                }
                list.mouseDown(with: down)
                list.mouseUp(with: up)
            }
            func keyEvent(_ keyCode: UInt16, chars: String, mods: NSEvent.ModifierFlags = []) -> NSEvent {
                NSEvent.keyEvent(with: .keyDown, location: .zero, modifierFlags: mods,
                                 timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                 context: nil, characters: chars, charactersIgnoringModifiers: chars,
                                 isARepeat: false, keyCode: keyCode)!
            }

            // 1) 单击聚焦页面条 + Ctrl+点击多选
            clickPage(first)
            check(pages.hasPageFocus && pages.selection == [first], "Pages: clicking page strip focuses it for keyboard actions")
            clickPage(second, mods: [.control])
            check(pages.selection == [first, second] && pages.hasPageFocus, "Pages: Ctrl+click toggles multi-page selection")

            // 2) Shift 连续多选保持起点锚点：从 first → copyID → second 应选中全部 3 页
            clickPage(first)
            clickPage(copyID, mods: [.shift])
            check(pages.selection == [first, copyID], "Pages: Shift+click selects contiguous range 1..2")
            clickPage(second, mods: [.shift])
            check(pages.selection == [first, copyID, second], "Pages: second Shift+click keeps anchor and extends to 1..3")
            // 拍一张多选高亮截图
            clickPage(first)
            clickPage(copyID, mods: [.shift])
            await spin(0.15)
            snapshotWindow(window, to: out.appendingPathComponent("pages-multiselect.png"))

            // 3) Ctrl+C / Ctrl+V 复制粘贴选中页面（生成新页且可一步撤销）
            let countBeforePaste = pages.pageCount
            let copyEv = keyEvent(8, chars: "c", mods: [.control])
            let pasteEv = keyEvent(9, chars: "v", mods: [.control])
            check(ctrl.handleWindowKeyEquivalent(copyEv) && pages.hasCopiedPages, "Pages: Ctrl+C copies selected pages")
            check(ctrl.handleWindowKeyEquivalent(pasteEv) && pages.pageCount == countBeforePaste + 2 && pages.hasPageFocus,
                  "Pages: Ctrl+V pastes cloned pages directly and keeps focus (count=\(pages.pageCount))")
            // 再用 Delete 键直接删掉刚粘贴的 2 页
            list.keyDown(with: keyEvent(51, chars: "\u{7f}"))
            check(pages.pageCount == countBeforePaste && pages.hasPageFocus,
                  "Pages: Delete key deletes multi-selected pages directly from page strip")
            // 撤销恢复刚删的 2 页，再撤销恢复到粘贴前的 3 页
            ctrl.performUndo()
            check(pages.pageCount == countBeforePaste + 2, "Pages: undo restores pages deleted via Delete key")
            ctrl.performUndo()
            check(pages.pageCount == countBeforePaste, "Pages: undo removes pages created via Ctrl+V")
            pages.select(first)

            // 4) 跨页复制文本 → 切到第 2 页粘贴保持原位置零偏移，第二次粘贴再错开
            let origFrame = CGRect(x: 0.14, y: 0.72, width: 0.62, height: 0.08)
            var tItem = CollageItem(url: URL(string: "flipic-text://local/" + UUID().uuidString)!, frame: origFrame)
            tItem.textLayer = CollageTextLayer(text: "STARRYTALE'", fontSize: 120, colorHex: "#FF66B2", lineWidth: 1300, autoWidth: false)
            var s1 = ctrl.state
            s1.freeformItems.append(tItem)
            ctrl.commitState(s1, actionName: "add title")
            ctrl.selectFreeformItems(ids: [tItem.id])
            window.makeFirstResponder(ctrl.canvasView)
            ctrl.copyCollageImage()
            _ = await wait(10) { !ctrl.copyInProgress }
            pages.select(second)
            await spin(0.15)
            window.makeFirstResponder(ctrl.canvasView)
            let beforeCrossPaste = ctrl.state.freeformItems.count
            _ = ctrl.pasteImages(from: ctrl.imagePasteboard)
            let pasted1 = ctrl.state.freeformItems.last
            check(ctrl.state.freeformItems.count == beforeCrossPaste + 1 && pasted1?.frame == origFrame,
                  "Pages: cross-page paste preserves exact original frame (\(String(describing: pasted1?.frame)) vs \(origFrame))")
            _ = ctrl.pasteImages(from: ctrl.imagePasteboard)
            let pasted2 = ctrl.state.freeformItems.last
            check(pasted2 != nil && pasted2!.frame.minX != origFrame.minX,
                  "Pages: second paste on target page cascades so duplicate is visible")
            ctrl.performUndo(); ctrl.performUndo()
            pages.select(first)
            ctrl.performUndo()

            // 5) 标尺拉出水平与垂直参考线 + 吸附线注册 + 开关隐藏与关闭磁吸 + 拖回标尺删除
            let cv = ctrl.canvasView
            let savedRulersPref = UserDefaults.standard.object(forKey: CollageCanvasView.showRulersDefaultsKey)
            let savedSnapPref = UserDefaults.standard.object(forKey: CollageCanvasView.snapEnabledDefaultsKey)
            defer {
                if let savedRulersPref { UserDefaults.standard.set(savedRulersPref, forKey: CollageCanvasView.showRulersDefaultsKey) }
                else { UserDefaults.standard.removeObject(forKey: CollageCanvasView.showRulersDefaultsKey) }
                if let savedSnapPref { UserDefaults.standard.set(savedSnapPref, forKey: CollageCanvasView.snapEnabledDefaultsKey) }
                else { UserDefaults.standard.removeObject(forKey: CollageCanvasView.snapEnabledDefaultsKey) }
            }
            cv.showRulers = true
            let cr = cv.canvasRectInView
            func dragInCanvas(from p0: NSPoint, to p1: NSPoint) {
                let w0 = cv.convert(p0, to: nil), w1 = cv.convert(p1, to: nil)
                let d = NSEvent.mouseEvent(with: .leftMouseDown, location: w0, modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber, context: nil, eventNumber: 41, clickCount: 1, pressure: 1)!
                let m = NSEvent.mouseEvent(with: .leftMouseDragged, location: w1, modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber, context: nil, eventNumber: 42, clickCount: 1, pressure: 1)!
                let u = NSEvent.mouseEvent(with: .leftMouseUp, location: w1, modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber, context: nil, eventNumber: 43, clickCount: 1, pressure: 0)!
                cv.mouseDown(with: d); cv.mouseDragged(with: m); cv.mouseUp(with: u)
            }
            dragInCanvas(from: NSPoint(x: cr.midX, y: cv.topRulerRect.midY),
                         to: NSPoint(x: cr.midX, y: cr.maxY - cr.height * 0.25))
            dragInCanvas(from: NSPoint(x: cv.leftRulerRect.midX, y: cr.midY),
                         to: NSPoint(x: cr.minX + cr.width * 0.30, y: cr.midY))
            check(ctrl.state.customGuides.count == 2, "Guides: dragging from top & left rulers creates 2 guides (\(ctrl.state.customGuides.count))")
            // 5b.1 共享参考线：切到另一页同样可见；同比例切页保持画布缩放；跨页已使用角标 + 只看未用过滤
            let otherPageID = pages.project.pages.first { $0.id != pages.currentID }!.id
            let originPageID = pages.currentID
            check(pages.sharesGuidesAcrossPages, "Guides: shared across all pages by default")
            pages.select(otherPageID)
            check(ctrl.state.customGuides.count == 2,
                  "Guides: shared guides appear on other pages immediately (\(ctrl.state.customGuides.count))")
            pages.select(originPageID)
            cv.setCanvasZoom(1.6)
            let zoomedBefore = cv.canvasZoom
            pages.select(otherPageID)
            check(abs(cv.canvasZoom - zoomedBefore) < 0.01,
                  "Pages: switching between same-size pages preserves canvas zoom (\(cv.canvasZoom) vs \(zoomedBefore))")
            pages.select(originPageID)
            cv.fitCanvasToWindow()
            if let usedPhoto = ctrl.state.freeformItems.first(where: { $0.isPhotoItem })?.url {
                pages.select(otherPageID)
                check(ctrl.trayDock.debugIsUsed(usedPhoto),
                      "Tray: photo placed on page 1 remains marked used when viewing page 2")
                let totalBefore = ctrl.trayDock.photoURLs.count
                ctrl.trayDock.setHideUsed(true)
                check(!ctrl.trayDock.photoURLs.contains(usedPhoto) && ctrl.trayDock.photoURLs.count < totalBefore,
                      "Tray: hideUsed filters out photos placed on other pages")
                ctrl.trayDock.setHideUsed(false)
                check(ctrl.trayDock.photoURLs.count == totalBefore,
                      "Tray: disabling hideUsed restores all tray photos")
                pages.select(originPageID)
            }
            let hLines = CollageSnapEngine.canvasLines(axisX: false, state: ctrl.state, includeCustomGuides: cv.rulersVisible)
            let vLines = CollageSnapEngine.canvasLines(axisX: true, state: ctrl.state, includeCustomGuides: cv.rulersVisible)
            check(hLines.contains { abs($0 - 0.25) < 0.02 } && vLines.contains { abs($0 - 0.30) < 0.02 },
                  "Guides: custom guides feed directly into snap engine lines")
            await spin(0.15)
            snapshotWindow(window, to: out.appendingPathComponent("pages-rulers-guides.png"))
            // 关闭标尺开关后，参考线不显示也不再隐形吸附；持久化到 UserDefaults
            ctrl.toggleRulers(nil)
            check(!cv.showRulers && !cv.rulersVisible && !UserDefaults.standard.bool(forKey: CollageCanvasView.showRulersDefaultsKey),
                  "Guides: toggleRulers off hides rulers and persists preference")
            let hHidden = CollageSnapEngine.canvasLines(axisX: false, state: ctrl.state, includeCustomGuides: cv.rulersVisible)
            check(!hHidden.contains { abs($0 - 0.25) < 0.02 },
                  "Guides: hidden guides do not ghost-snap when rulers are toggled off")
            ctrl.toggleRulers(nil)
            // 拖回顶部标尺删除水平参考线
            dragInCanvas(from: NSPoint(x: cr.midX, y: cr.maxY - cr.height * 0.25),
                         to: NSPoint(x: cr.midX, y: cv.topRulerRect.midY))
            check(ctrl.state.customGuides.count == 1, "Guides: dragging guide back onto ruler deletes it")
            ctrl.performUndo(); ctrl.performUndo(); ctrl.performUndo()
            check(ctrl.state.customGuides.isEmpty, "Guides: adding/deleting guides is cleanly undoable")
            pages.select(otherPageID)
            check(ctrl.state.customGuides.isEmpty, "Guides: undoing shared guides clears them across pages")
            pages.select(originPageID)
            pages.setSharesGuidesAcrossPages(false)
            dragInCanvas(from: NSPoint(x: cr.midX, y: cv.topRulerRect.midY),
                         to: NSPoint(x: cr.midX, y: cr.maxY - cr.height * 0.25))
            pages.select(otherPageID)
            check(ctrl.state.customGuides.isEmpty, "Guides: per-page mode isolates new guides to active page")
            pages.select(originPageID)
            ctrl.performUndo()
            pages.setSharesGuidesAcrossPages(true)
            // 5b.4 自定义画布尺寸（W×H px、互换宽高、一键应用全部页面与撤销）
            let prevPreset = ctrl.state.canvasPreset
            ctrl.setCustomCanvasSize(width: 2480, height: 3508, done: true)
            check(ctrl.state.canvasPreset == .custom && CollageRenderer.canvasPixelSize(for: ctrl.state) == CGSize(width: 2480, height: 3508),
                  "CustomCanvas: setCustomCanvasSize applies 2480x3508 px")
            await spin(0.15)
            snapshotWindow(window, to: out.appendingPathComponent("pages-custom-canvas.png"))
            ctrl.swapCanvasOrientation()
            check(CollageRenderer.canvasPixelSize(for: ctrl.state) == CGSize(width: 3508, height: 2480),
                  "CustomCanvas: swapCanvasOrientation swaps W/H to 3508x2480")
            let appliedCount = pages.applyCurrentCanvasSizeToAllPages()
            check(appliedCount >= 1 && pages.project.pages.allSatisfy { CollageRenderer.canvasPixelSize(for: $0.state) == CGSize(width: 3508, height: 2480) },
                  "CustomCanvas: applyCurrentCanvasSizeToAllPages resizes all pages (\(appliedCount))")
            ctrl.performUndo() // 撤销应用全部页面
            ctrl.performUndo() // 撤销互换宽高
            ctrl.performUndo() // 撤销自定义尺寸
            check(ctrl.state.canvasPreset == prevPreset,
                  "CustomCanvas: undo cleanly restores previous canvas preset")

            // 5b.5 拼图滤镜（页面滤镜 + 单图覆盖 + 全页应用 + 导出像素验证 + 撤销）
            #if FLIPIC_PRO
            let rawExport = CollageRenderer.renderFinalCGImage(state: ctrl.state, highResScale: 0.25, thumbnail: true)
            ctrl.setPageFilm(CollageFilmSpec(lookID: "classic-nc", strength: 1.0, mist: 0.2, vignette: 0.25), commit: true)
            check(ctrl.state.pageFilm?.lookID == "classic-nc", "CollageFilm: pageFilm set to classic-nc")
            let filmedExport = CollageRenderer.renderFinalCGImage(state: ctrl.state, highResScale: 0.25, thumbnail: true)
            check(rawExport != nil && filmedExport != nil &&
                  FilmSelfTest.diff(FilmSelfTest.rgba(rawExport!), FilmSelfTest.rgba(filmedExport!)).mean > 1.5,
                  "CollageFilm: pageFilm visibly alters exported collage pixels")
            let appliedFilmPages = pages.applyCurrentPageFilmToAllPages()
            check(appliedFilmPages >= 1 && pages.project.pages.allSatisfy { $0.state.pageFilm?.lookID == "classic-nc" },
                  "CollageFilm: applyCurrentPageFilmToAllPages syncs pageFilm across pages (\(appliedFilmPages))")
            if let firstPhoto = ctrl.state.freeformItems.first(where: { $0.isPhotoItem }) {
                ctrl.setItemFilm(ids: [firstPhoto.id], film: CollageFilmSpec(lookID: CollageFilmSpec.explicitNoneID, strength: 0), commit: true)
                let updatedItem = ctrl.state.freeformItems.first { $0.id == firstPhoto.id }!
                check(CollageRenderer.effectiveFilm(for: updatedItem, pageFilm: ctrl.state.pageFilm) == nil,
                      "CollageFilm: explicitNone per-item override keeps original despite pageFilm")
                ctrl.performUndo() // 撤销单图覆盖
            }
            await spin(0.35)
            // 验证蓝底提示条文字严格垂直居中（不再偏顶贴边）+ 截断按钮自动补全完整 toolTip
            window.contentView?.layoutSubtreeIfNeeded()
            let toastCentered = !ctrl.toastPill.isHidden
                && abs(ctrl.toastLabel.frame.midY - ctrl.toastPill.bounds.midY) <= 1.5
            check(toastCentered, "UIAlign: toastLabel vertically centered inside toastPill (midY=\(String(format: "%.1f", ctrl.toastLabel.frame.midY)) vs \(String(format: "%.1f", ctrl.toastPill.bounds.midY)))")
            let narrowBtn = NSButton(title: "这是一段非常非常长的功能按钮名称", target: nil, action: nil)
            narrowBtn.frame = NSRect(x: 0, y: 0, width: 60, height: 22)
            narrowBtn.lineBreakMode = .byTruncatingTail
            TruncationTooltipMonitor.updateButtonTooltipIfNeeded(narrowBtn)
            check(narrowBtn.toolTip == narrowBtn.title, "AutoTooltip: truncated button automatically receives full title tooltip")
            let customTipBtn = NSButton(title: "这是一段非常长但已有详细提示的按钮", target: nil, action: nil)
            customTipBtn.frame = NSRect(x: 0, y: 0, width: 60, height: 22)
            customTipBtn.toolTip = "保留自定义详细提示"
            TruncationTooltipMonitor.updateButtonTooltipIfNeeded(customTipBtn)
            check(customTipBtn.toolTip == "保留自定义详细提示", "AutoTooltip: preserves existing custom tooltip")
            snapshotWindow(window, to: out.appendingPathComponent("pages-collage-film.png"))
            ctrl.performUndo() // 撤销全页同步
            ctrl.performUndo() // 撤销当前页滤镜
            check(ctrl.state.pageFilm == nil, "CollageFilm: undo cleanly restores pageFilm to nil")
            #endif

            // 5b.6 内置大图选图器 Sheet（缩放滑块 + 目录加载 + 截图 + 选图导入）
            let pickerDir = ctrl.trayDock.photoURLs.first?.deletingLastPathComponent() ?? out
            let picker = CollagePhotoPickerSheet(
                initialFolder: pickerDir,
                existingInBox: Set(ctrl.trayDock.photoURLs),
                onConfirm: { _ in },
                onSystemOpenPanel: {}
            )
            if let sheetWin = picker.window {
                window.beginSheet(sheetWin) { _ in }
                await spin(0.5)
                picker.setThumbSide(210)
                await spin(0.4)
                check(picker.debugPhotoCount >= 1 && abs(picker.thumbSide - 210) < 1,
                      "PhotoPicker: loads folder (\(picker.debugPhotoCount) photos) and resizes thumbnails to 210pt")
                if let firstP = picker.photos.first {
                    picker.toggleSelection(for: firstP)
                    check(picker.debugSelectedCount == 1, "PhotoPicker: toggleSelection selects photo")
                }
                await spin(0.25)
                snapshotWindow(sheetWin, to: out.appendingPathComponent("pages-photo-picker.png"))
                window.endSheet(sheetWin)
                await spin(0.2)
            }

            // 5b.7 照片亮度调节（不透明度下方）+ Option+点击/拖动复制 + 重构取色模块实时联动
            if let photo = ctrl.state.freeformItems.first(where: { $0.isPhotoItem }) {
                let rawBr = CollageRenderer.renderFinalCGImage(state: ctrl.state, highResScale: 0.25, thumbnail: true)
                ctrl.setItemEffects(ids: [photo.id], brightness: 0.55, commit: true)
                let litBr = CollageRenderer.renderFinalCGImage(state: ctrl.state, highResScale: 0.25, thumbnail: true)
                let meanLuma: (CGImage?) -> Double = { img in
                    guard let img else { return 0 }
                    let w = img.width, h = img.height
                    guard w > 0, h > 0 else { return 0 }
                    var rgba = [UInt8](repeating: 0, count: w * h * 4)
                    let cs = CGColorSpace(name: CGColorSpace.sRGB) ?? CGColorSpaceCreateDeviceRGB()
                    rgba.withUnsafeMutableBytes { buf in
                        if let ctx = CGContext(data: buf.baseAddress, width: w, height: h, bitsPerComponent: 8,
                                               bytesPerRow: w * 4, space: cs,
                                               bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) {
                            ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
                        }
                    }
                    var sum = 0.0
                    for i in stride(from: 0, to: rgba.count, by: 4) {
                        sum += Double(rgba[i]) + Double(rgba[i + 1]) + Double(rgba[i + 2])
                    }
                    return sum / max(1, Double(rgba.count / 4) * 3.0)
                }
                check(ctrl.state.freeformItems.first { $0.id == photo.id }?.brightness == 0.55 && meanLuma(litBr) > meanLuma(rawBr) + 2.0,
                      "Brightness: +55% brightens rendered collage photo (\(String(format: "%.1f", meanLuma(rawBr))) -> \(String(format: "%.1f", meanLuma(litBr))))")
                ctrl.performUndo()
                check(ctrl.state.freeformItems.first { $0.id == photo.id }?.brightness == nil,
                      "Brightness: undo restores brightness to default")

                // Option + 点击复制（无拖动 -> 自动微移）
                let countBeforeOpt = ctrl.state.freeformItems.count
                let curCR = cv.canvasRectInView
                let clickPt = cv.convert(NSPoint(
                    x: curCR.minX + photo.frame.midX * curCR.width,
                    y: curCR.maxY - photo.frame.midY * curCR.height
                ), to: nil)
                let optDownEv = NSEvent.mouseEvent(with: .leftMouseDown, location: clickPt, modifierFlags: [.option],
                                                   timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                                   context: nil, eventNumber: 71, clickCount: 1, pressure: 1)!
                let optUpEv = NSEvent.mouseEvent(with: .leftMouseUp, location: clickPt, modifierFlags: [.option],
                                                 timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                                 context: nil, eventNumber: 72, clickCount: 1, pressure: 0)!
                cv.mouseDown(with: optDownEv)
                cv.mouseUp(with: optUpEv)
                check(ctrl.state.freeformItems.count == countBeforeOpt + 1,
                      "OptionDuplicate: Option+click duplicates photo (\(countBeforeOpt) -> \(ctrl.state.freeformItems.count))")
                if let dup = ctrl.state.freeformItems.last {
                    check(dup.id != photo.id && dup.sourceSlotID != photo.sourceSlotID && dup.frame.origin.x > photo.frame.origin.x,
                          "OptionDuplicate: clone has unique ID/slot and visible nudge offset")
                }
                ctrl.performUndo()
                check(ctrl.state.freeformItems.count == countBeforeOpt,
                      "OptionDuplicate: single undo removes Option+click duplicate")

                // Option + 拖动复制（拖到新位置）
                let dragDestPt = cv.convert(NSPoint(
                    x: curCR.minX + photo.frame.midX * curCR.width + 60,
                    y: curCR.maxY - photo.frame.midY * curCR.height - 40
                ), to: nil)
                let odDown = NSEvent.mouseEvent(with: .leftMouseDown, location: clickPt, modifierFlags: [.option],
                                                timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                                context: nil, eventNumber: 73, clickCount: 1, pressure: 1)!
                let odMove = NSEvent.mouseEvent(with: .leftMouseDragged, location: dragDestPt, modifierFlags: [.option],
                                                timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                                context: nil, eventNumber: 74, clickCount: 1, pressure: 1)!
                let odUp = NSEvent.mouseEvent(with: .leftMouseUp, location: dragDestPt, modifierFlags: [.option],
                                              timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber,
                                              context: nil, eventNumber: 75, clickCount: 1, pressure: 0)!
                cv.mouseDown(with: odDown); cv.mouseDragged(with: odMove); cv.mouseUp(with: odUp)
                let origAfterDrag = ctrl.state.freeformItems.first { $0.id == photo.id }
                let cloneAfterDrag = ctrl.state.freeformItems.last
                check(ctrl.state.freeformItems.count == countBeforeOpt + 1
                      && origAfterDrag?.frame == photo.frame
                      && (cloneAfterDrag?.frame.minX ?? 0) > photo.frame.minX + 0.03,
                      "OptionDuplicate: Option+drag leaves original in place and moves clone to drop point")
                ctrl.performUndo()
                check(ctrl.state.freeformItems.count == countBeforeOpt,
                      "OptionDuplicate: single undo removes Option+drag duplicate")
            }

            // 重构颜色模块：切到「纯色」页签，系统色轮拖动实时更新底图与 #HEX，松手提交单步撤销
            if let root = window.contentView { _ = selectBackgroundTab(L10n.t("collage.bg.solid", "纯色"), in: root) }
            await spin(0.15)
            let bgBeforeColor = ctrl.state.background
            _ = ctrl.openBackgroundColorPanel()
            let pickedBlue = NSColor(srgbRed: 0.29, green: 0.56, blue: 0.91, alpha: 1.0)
            let expectedHex = CollageColorHex.hex(of: pickedBlue)
            CollageColorPanelBridge.shared.debugSimulatePick(pickedBlue, commit: false)
            check(ctrl.state.background == .solid(expectedHex) && ctrl.bgHexFieldRef?.stringValue == expectedHex,
                  "ColorModule: live color panel drag updates canvas background and hex field immediately (\(expectedHex))")
            CollageColorPanelBridge.shared.debugSimulatePick(pickedBlue, commit: true)
            check(ctrl.state.background == .solid(expectedHex), "ColorModule: commit retains picked solid color")
            if let photo = ctrl.state.freeformItems.first(where: { $0.isPhotoItem }) {
                cv.selectedIDs = [photo.id]
                ctrl.canvasDidChangeSelection(selectedIDs: [photo.id], singleIndex: 0, editingGroupID: nil)
                ctrl.setItemEffects(ids: [photo.id], brightness: 0.25, commit: true)
            }
            // 滚动右侧检查器到底部以便截图清晰展示「外观：不透明度 + 亮度 + 黑白 + 单图滤镜」
            if let scroll = ctrl.rightStack.enclosingScrollView, let doc = scroll.documentView {
                doc.layoutSubtreeIfNeeded()
                doc.scroll(NSPoint(x: 0, y: max(0, doc.bounds.height - scroll.contentView.bounds.height)))
            }
            await spin(0.3)
            snapshotWindow(window, to: out.appendingPathComponent("pages-brightness-color.png"))
            ctrl.performUndo() // 撤销亮度
            ctrl.performUndo() // 撤销背景颜色
            check(ctrl.state.background == bgBeforeColor, "ColorModule: single undo restores previous canvas background")
            CollageColorPanelBridge.shared.deactivate()
            NSColorPanel.shared.orderOut(nil)

            // 5b.8 用户反馈视频复现：局部网格排版尊重视觉位置（手动换位后切 2×3 保留新顺序 + 半对齐拖放后点 3×2 就近吸附 + 一键互换两图）
            let sixIDs = ctrl.state.freeformItems.prefix(6).map(\.id)
            if sixIDs.count == 6 {
                let idSet6 = Set(sixIDs)
                cv.selectedIDs = idSet6
                ctrl.canvasDidChangeSelection(selectedIDs: idSet6, singleIndex: nil, editingGroupID: nil)
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 3, rows: 2))
                // 场景 A：把原来第 1 格（中上）和第 3 格（左下）手动互换视觉位置
                var manualState = ctrl.state
                let orderedBefore = manualState.freeformItems.filter { idSet6.contains($0.id) }
                let idTopMid = orderedBefore[1].id
                let idBotLeft = orderedBefore[3].id
                let idxA = manualState.freeformItems.firstIndex { $0.id == idTopMid }!
                let idxB = manualState.freeformItems.firstIndex { $0.id == idBotLeft }!
                let tmpFrame = manualState.freeformItems[idxA].frame
                manualState.freeformItems[idxA].frame = manualState.freeformItems[idxB].frame
                manualState.freeformItems[idxB].frame = tmpFrame
                // 模拟在组内拖动后清除旧 layoutMeta
                if let gid = manualState.freeformItems[idxA].groupID,
                   let gi = manualState.freeformGroups.firstIndex(where: { $0.id == gid }) {
                    manualState.freeformGroups[gi].layoutMeta = nil
                }
                ctrl.commitState(manualState, actionName: "manual swap")
                // 切换为 2×3：应该按新的视觉阅读顺序排列（第 2 位是 idBotLeft，第 4 位是 idTopMid，绝不弹回旧导入顺序！）
                cv.selectedIDs = idSet6
                ctrl.canvasDidChangeSelection(selectedIDs: idSet6, singleIndex: nil, editingGroupID: nil)
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 2, rows: 3))
                let after2x3 = ctrl.state.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                check(after2x3[1].id == idBotLeft && after2x3[3].id == idTopMid,
                      "SpatialLayout: 3x2 -> 2x3 preserves manual swapped visual reading order")

                // 场景 B：视频 2:20 半对齐拖拽（把右上和右下拖歪大概互换位置，再点 3×2 自动就近吸附）
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 3, rows: 2))
                var messy = ctrl.state
                let sorted3x2 = messy.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                let idTopRight = sorted3x2[2].id
                let idBotRight = sorted3x2[5].id
                let iTR = messy.freeformItems.firstIndex { $0.id == idTopRight }!
                let iBR = messy.freeformItems.firstIndex { $0.id == idBotRight }!
                let fTR = messy.freeformItems[iTR].frame
                let fBR = messy.freeformItems[iBR].frame
                // 故意拖歪一点（半对齐），模拟用户随手拖到附近再点 3×2 对齐
                messy.freeformItems[iTR].frame = fBR.offsetBy(dx: 0.03, dy: -0.02)
                messy.freeformItems[iBR].frame = fTR.offsetBy(dx: -0.02, dy: 0.03)
                if let gid = messy.freeformItems[iTR].groupID,
                   let gi = messy.freeformGroups.firstIndex(where: { $0.id == gid }) {
                    messy.freeformGroups[gi].layoutMeta = nil
                }
                ctrl.commitState(messy, actionName: "messy drag")
                cv.selectedIDs = idSet6
                ctrl.canvasDidChangeSelection(selectedIDs: idSet6, singleIndex: nil, editingGroupID: nil)
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 3, rows: 2))
                let snapped = ctrl.state.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                check(snapped[2].id == idBotRight && snapped[5].id == idTopRight,
                      "SpatialLayout: messy drag + 3x2 snaps every photo to its nearest target cell")

                // 场景 C：选中 2 张图一键「⇄ 互换两图位置」
                let pairIDs: Set<UUID> = [snapped[0].id, snapped[1].id]
                cv.selectedIDs = pairIDs
                ctrl.canvasDidChangeSelection(selectedIDs: pairIDs, singleIndex: nil, editingGroupID: nil)
                ctrl.swapSelectedTwoFreeformItems()
                let swapped0 = ctrl.state.freeformItems.first { $0.id == snapped[0].id }!
                let swapped1 = ctrl.state.freeformItems.first { $0.id == snapped[1].id }!
                check(swapped0.frame == snapped[1].frame && swapped1.frame == snapped[0].frame,
                      "SwapTwo: one-click swap exchanges frames and order cleanly")

                // 场景 D：把最后一张图直接拖到第一行最前面插队（形成不规则 4+2 行），再点 3×2 / 2×3 快捷排序
                // 必须严格保留最新拖动后的顺序 [F, A, B, C, D, E]，绝不能让原第 1 张 A 被踢到第 2 行或让 C 插到前面！
                var frontDrag = ctrl.state
                let cur6 = frontDrag.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                let idA = cur6[0].id, idB = cur6[1].id, idC = cur6[2].id, idD = cur6[3].id, idE = cur6[4].id, idF = cur6[5].id
                let iA = frontDrag.freeformItems.firstIndex { $0.id == idA }!
                let iF = frontDrag.freeformItems.firstIndex { $0.id == idF }!
                let aFrame = frontDrag.freeformItems[iA].frame
                // 把 F 拖到 A 左侧靠前位置，把 A 略向右挪（第一行变成 [F, A, B, C]，第二行剩 [D, E]）
                frontDrag.freeformItems[iF].frame = CGRect(x: max(0.02, aFrame.minX - 0.08), y: aFrame.minY - 0.01, width: aFrame.width, height: aFrame.height)
                frontDrag.freeformItems[iA].frame = CGRect(x: aFrame.minX + 0.08, y: aFrame.minY + 0.01, width: aFrame.width, height: aFrame.height)
                if let gid = frontDrag.freeformItems[iF].groupID,
                   let gi = frontDrag.freeformGroups.firstIndex(where: { $0.id == gid }) {
                    frontDrag.freeformGroups[gi].layoutMeta = nil
                }
                ctrl.commitState(frontDrag, actionName: "drag F to front")
                cv.selectedIDs = idSet6
                ctrl.canvasDidChangeSelection(selectedIDs: idSet6, singleIndex: nil, editingGroupID: nil)
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 3, rows: 2))
                let afterFront3x2 = ctrl.state.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                    .map(\.id)
                check(afterFront3x2 == [idF, idA, idB, idC, idD, idE],
                      "SpatialLayout: dragging F to front of row (4+2) then 3x2 preserves exact [F,A,B,C,D,E] order")
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 2, rows: 3))
                let afterFront2x3 = ctrl.state.freeformItems.filter { idSet6.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                    .map(\.id)
                check(afterFront2x3 == [idF, idA, idB, idC, idD, idE],
                      "SpatialLayout: 3x2 -> 2x3 preserves [F,A,B,C,D,E] order")

                // 场景 E：5 张非整除张数（3+2 行）从 3×2 切 2×3，绝不跳序
                let idSet5 = Set([idF, idA, idB, idC, idD])
                cv.selectedIDs = idSet5
                ctrl.canvasDidChangeSelection(selectedIDs: idSet5, singleIndex: nil, editingGroupID: nil)
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 3, rows: 2))
                _ = ctrl.applyLocalTemplateToSelection(kind: .grid(cols: 2, rows: 3))
                let after5 = ctrl.state.freeformItems.filter { idSet5.contains($0.id) }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                    .map(\.id)
                check(after5 == [idF, idA, idB, idC, idD],
                      "SpatialLayout: 5-photo uneven rows 3x2 -> 2x3 preserves exact visual order")

                // 场景 F：整页重排（竖版排版）同样保留最新拖动后的视觉顺序（idF 保持第 1 张）
                ctrl.runAutoLayout(landscape: false)
                let afterAuto = ctrl.state.freeformItems.filter { $0.isPhotoItem }
                    .sorted { abs($0.frame.midY - $1.frame.midY) > 0.05 ? $0.frame.midY < $1.frame.midY : $0.frame.midX < $1.frame.midX }
                check(afterAuto.first?.id == idF,
                      "SpatialLayout: runAutoLayout preserves dragged front photo order")

                // 全部撤销恢复原状
                for _ in 0..<12 { ctrl.performUndo() }
            }

            cv.showRulers = false
            await spin(0.1)
            snapshotWindow(window, to: out.appendingPathComponent("pages-rulers-off.png"))
        }

        // ---- 6. 模板页 ----
        // 用一张留白的页面做模板页的受体，保证页面自己的内容不遮住模板页。
        pages.select(second)
        let blank = second
        var blankState = ctrl.state
        blankState.freeformItems = []
        blankState.photoSlots = []
        ctrl.commitState(blankState, actionName: "blank")
        pages.newMaster()
        await spin()
        check(pages.editingMaster && pages.project.masters.count == 1 && pages.pageCount == 3, "Master: new master opens for editing")
        let masterID = pages.currentID
        check(title(masterID) == L10n.f("collage.pages.masterN", "%@-模板", "A"), "Master: automatic name A")
        var m = ctrl.state
        m.background = .solid("#336699")
        m.choseSolidColor = true
        var decor = CollageItem(url: urls[7], frame: CGRect(x: 0.08, y: 0.08, width: 0.34, height: 0.26))
        decor.imageAspect = CollageRenderer.imageAspect(for: urls[7])
        m.freeformItems = [decor]
        m.photoSlots = []
        ctrl.commitState(m, actionName: "master")
        pages.leaveMaster()
        await spin()
        check(!pages.editingMaster && pages.currentID == second, "Master: finishing returns to the previous page")
        func pageImage(_ id: UUID) -> CGImage? {
            guard let entry = pages.project.entry(id) else { return nil }
            return render(pages.renderable(entry))
        }
        let masterOnly = render(pages.project.masters[0].state)
        let before = pageImage(blank)
        check(before.map { near(rgba($0, 4, 4), 255, 255, 255) } == true, "Master: page is white before applying")
        pages.applyMaster(masterID, to: [blank])
        await spin(0.4)
        let after = pageImage(blank)
        let size = CollageRenderer.canvasPixelSize(for: ctrl.state)
        let cx = Int(size.width * 0.25), cy = Int(size.height * 0.20)
        check(after.map { near(rgba($0, 4, 4), 0x33, 0x66, 0x99) } == true, "Master: master background shows on a page with the default background")
        if let after, let masterOnly {
            check(rgba(after, cx, cy) == rgba(masterOnly, cx, cy) && rgba(after, cx, cy) != rgba(masterOnly, 3, 3),
                  "Master: master photo is drawn on the page")
        } else { check(false, "Master: render") }
        check(ctrl.state.masterLayer != nil && ctrl.state.freeformItems.isEmpty, "Master: the page itself holds none of the master items")
        // 页面自己的底色优先；模板页的内容仍然显示。
        ctrl.chooseSolid("#FFCC00")
        await spin(0.3)
        let own = pageImage(blank)
        if let own, let masterOnly {
            check(near(rgba(own, 4, size.height > 10 ? Int(size.height) - 6 : 0), 255, 0xCC, 0x00)
                  && rgba(own, cx, cy) == rgba(masterOnly, cx, cy), "Master: page background wins, master content stays")
        } else { check(false, "Master: own background render") }
        ctrl.performUndo()
        await spin(0.3)
        // 模板页不能在页面上被选中。
        window.layoutIfNeeded()
        let p = canvasNormToWindowPt(CGPoint(x: 0.25, y: 0.20), canvas: ctrl.canvasView)
        let down = NSEvent.mouseEvent(with: .leftMouseDown, location: p, modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime,
                                      windowNumber: window.windowNumber, context: nil, eventNumber: 31, clickCount: 1, pressure: 1)!
        let up = NSEvent.mouseEvent(with: .leftMouseUp, location: p, modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime,
                                    windowNumber: window.windowNumber, context: nil, eventNumber: 31, clickCount: 1, pressure: 1)!
        ctrl.canvasView.mouseDown(with: down)
        ctrl.canvasView.mouseUp(with: up)
        await spin()
        check(ctrl.selectedIDs.isEmpty && ctrl.state.freeformItems.isEmpty, "Master: master items cannot be selected on the page")
        ctrl.canvasView.selectAllFreeformItems()
        check(ctrl.selectedIDs.isEmpty, "Master: select all on the page does not grab master items")

        // 修改模板页：所有链接页面都跟着变。
        pages.applyMasterToAll(masterID)
        check(pages.project.pages.allSatisfy { $0.masterID == masterID }, "Master: apply to all pages links every page")
        pages.switchTo(masterID)
        await spin()
        var red = ctrl.state
        red.background = .solid("#CC3333")
        ctrl.commitState(red, actionName: "master red")
        pages.leaveMaster()
        await spin(0.3)
        let linked = pageImage(blank)
        check(linked.map { near(rgba($0, 4, 4), 0xCC, 0x33, 0x33) } == true, "Master: editing the master updates a linked page")
        ctrl.canvasView.hideChromeForSnapshot = true
        func forceDraw() {
            let v = ctrl.canvasView
            if let rep = v.bitmapImageRepForCachingDisplay(in: v.bounds) { v.cacheDisplay(in: v.bounds, to: rep) }
        }
        check(await wait(8) { forceDraw(); return ctrl.canvasView.masterLayerReady }, "Master: canvas draws the master layer")
        await spin(0.2)
        if let rep = ctrl.canvasView.bitmapImageRepForCachingDisplay(in: ctrl.canvasView.bounds) {
            ctrl.canvasView.cacheDisplay(in: ctrl.canvasView.bounds, to: rep)
            let r = ctrl.canvasView.canvasRectInView
            let sx = Int((r.minX + 6) * CGFloat(rep.pixelsWide) / ctrl.canvasView.bounds.width)
            let sy = Int((ctrl.canvasView.bounds.height - r.maxY + 6) * CGFloat(rep.pixelsHigh) / ctrl.canvasView.bounds.height)
            let c = rep.colorAt(x: sx, y: sy)?.usingColorSpace(.sRGB)
            NSLog("PAGES canvas sample at (%d,%d) of %dx%d: %@", sx, sy, rep.pixelsWide, rep.pixelsHigh, String(describing: c))
            // 截图经显示色彩空间转换，只判断是红色而不是白色。
            check(c != nil && (c?.redComponent ?? 0) > 0.7 && (c?.greenComponent ?? 1) < 0.45 && (c?.blueComponent ?? 1) < 0.4,
                  "Master: live canvas shows the master background")
        } else { check(false, "Master: canvas snapshot") }
        ctrl.canvasView.hideChromeForSnapshot = false
        pages.applyMaster(nil, to: [blank])
        await spin(0.3)
        check(pageImage(blank).map { near(rgba($0, 4, 4), 255, 255, 255) } == true && ctrl.state.masterLayer == nil,
              "Master: choosing none unlinks the page")
        ctrl.performUndo()
        check(pages.project.pages.first { $0.id == blank }?.masterID == masterID, "Master: unlink is undoable")
        ctrl.performUndo()
        check(pages.editingMaster && ctrl.state.background == .solid("#336699"), "Master: undo reaches the master edit and opens the master")
        ctrl.performUndo()
        check(!pages.editingMaster && pages.project.pages.contains { $0.masterID == nil }, "Master: apply-to-all is undoable")
        pages.applyMasterToAll(masterID)

        // 删除模板页：页面解除链接；撤销后恢复。
        pages.deleteMaster(masterID)
        check(pages.project.masters.isEmpty && pages.project.pages.allSatisfy { $0.masterID == nil }, "Master: deleting a master unlinks its pages")
        ctrl.performUndo()
        check(pages.project.masters.count == 1 && pages.project.pages.allSatisfy { $0.masterID == masterID }, "Master: deleting a master is undoable")


        // ---- 6b. 解除锁定模板页图层（页面级覆盖） ----
        pages.select(blank)
        await spin(0.3)
        let overridePage = blank
        let decorID = pages.project.masters[0].state.freeformItems[0].id
        let decorFrame = pages.project.masters[0].state.freeformItems[0].frame
        func clickEvent(_ type: NSEvent.EventType, _ norm: CGPoint, _ flags: NSEvent.ModifierFlags = []) -> NSEvent {
            NSEvent.mouseEvent(with: type, location: canvasNormToWindowPt(norm, canvas: ctrl.canvasView), modifierFlags: flags,
                               timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: window.windowNumber, context: nil,
                               eventNumber: 41, clickCount: 1, pressure: 1)!
        }
        func menuTitles(_ norm: CGPoint) -> [String] {
            ctrl.canvasView.menu(for: clickEvent(.rightMouseDown, norm))?.items.map(\.title) ?? []
        }
        let hitPoint = CGPoint(x: decorFrame.midX, y: decorFrame.midY)
        check(pages.visibleMasterItem(atNormalized: hitPoint)?.id == decorID && pages.visibleMasterItem(atNormalized: CGPoint(x: 0.9, y: 0.9)) == nil,
              "Override: master item is found under the pointer, nothing elsewhere")
        check(menuTitles(hitPoint) == [L10n.t("collage.pages.override", "在此页解除锁定")],
              "Override: right-click on a master item offers to override it on this page")
        let beforeOverride = pageImage(overridePage)
        let pageStateBefore = ctrl.state
        // ⌥⌘ 点按：模板页图层变成本页的副本。
        window.layoutIfNeeded()
        ctrl.canvasView.mouseDown(with: clickEvent(.leftMouseDown, hitPoint, [.command, .option]))
        ctrl.canvasView.mouseUp(with: clickEvent(.leftMouseUp, hitPoint, [.command, .option]))
        await spin(0.3)
        let local = ctrl.state.freeformItems.first
        check(ctrl.state.freeformItems.count == 1 && local?.masterSourceID == decorID && local?.id != decorID
              && ctrl.state.hiddenMasterItems == [decorID] && ctrl.selectedIDs == [local?.id ?? UUID()],
              "Override: command-option click makes a page copy that remembers its master item, hides the original and selects the copy")
        check(local.map { abs($0.frame.minX - decorFrame.minX) < 1e-6 && abs($0.frame.width - decorFrame.width) < 1e-6 && $0.url == urls[7] } == true,
              "Override: the copy keeps position and content")
        let afterOverride = pageImage(overridePage)
        check(beforeOverride != nil && afterOverride != nil && bytes(beforeOverride!) == bytes(afterOverride!),
              "Override: page renders identically before and after, the master item is not drawn twice")
        check(pages.visibleMasterItem(atNormalized: hitPoint) == nil, "Override: the hidden master item can no longer be picked on this page")
        check(await wait(3) { menuTitles(hitPoint).contains(L10n.t("collage.pages.restoreItem", "恢复为模板页内容")) },
              "Override: right-click on the copy offers to restore the master content")
        // 检查器里的提示。
        func allViews(_ v: NSView) -> [NSView] { [v] + v.subviews.flatMap(allViews) }
        let indicator = window.contentView.map { allViews($0).contains { ($0 as? NSTextField)?.stringValue == L10n.t("collage.pages.overridden", "已从模板页解除锁定") } } ?? false
        check(indicator, "Override: inspector shows that the item was unlocked from the master page")
        // 只改本页：把副本挪开，本页原位置露出模板页底色；其他页的模板页图层不受影响。
        var moved = ctrl.state
        moved.freeformItems[0].frame.origin.x += 0.4
        ctrl.commitState(moved, actionName: "move override")
        let movedImage = pageImage(overridePage)
        check(movedImage.map { near(rgba($0, Int(size.width * 0.25), Int(size.height * 0.20)), 0x33, 0x66, 0x99) } == true,
              "Override: editing the copy changes this page only; its old spot shows the master background")
        if let other = pages.project.pages.first(where: { $0.id != overridePage && $0.masterID == masterID }), let layer = pages.renderable(other).masterLayer {
            check(CollageRenderer.visibleMaster(layer, page: pages.renderable(other)).freeformItems.contains { $0.id == decorID } && other.state.hiddenMasterItems == nil,
                  "Override: other pages still show the master item")
        } else { check(false, "Override: other page") }
        // 模板页之后再改：新图层更新，解除锁定的保持本页版本。
        let keptCopy = ctrl.state.freeformItems[0]
        pages.switchTo(masterID)
        await spin(0.2)
        var master2 = ctrl.state
        var extra = CollageItem(url: urls[8], frame: CGRect(x: 0.55, y: 0.6, width: 0.3, height: 0.25))
        extra.imageAspect = CollageRenderer.imageAspect(for: urls[8])
        master2.freeformItems.append(extra)
        master2.freeformItems[0].frame.origin.y += 0.1
        ctrl.commitState(master2, actionName: "master edit")
        pages.leaveMaster()
        await spin(0.3)
        check(ctrl.state.freeformItems.first == keptCopy, "Override: master edit leaves the overridden copy as the page had it")
        if let layer = ctrl.state.masterLayer {
            let visible = CollageRenderer.visibleMaster(layer, page: ctrl.state).freeformItems.map(\.id)
            check(visible == [extra.id], "Override: master edit still reaches the items that were not overridden")
        } else { check(false, "Override: master layer") }
        // 恢复单个。
        pages.restoreMasterItem(localID: keptCopy.id)
        await spin(0.2)
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.hiddenMasterItems == nil && ctrl.state.photoSlots.isEmpty,
              "Override: restoring one item removes the copy and shows the master item again")
        ctrl.performUndo()
        check(ctrl.state.freeformItems.count == 1 && ctrl.state.hiddenMasterItems == [decorID], "Override: restore is undoable")
        pages.restoreMasterItem(localID: keptCopy.id)
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.hiddenMasterItems == nil, "Override: restored again after the undo check")
        // 恢复全部。
        pages.overrideMasterItem(decorID)
        pages.overrideMasterItem(extra.id)
        check(ctrl.state.freeformItems.count == 2 && Set(ctrl.state.hiddenMasterItems ?? []) == [decorID, extra.id], "Override: two items overridden")
        let twoOverrides = ctrl.state
        let menuHasAll = pages.strip?.listView.pageMenu([overridePage]).items.contains {
            $0.title == L10n.t("collage.pages.restoreAll", "恢复全部模板页内容") && $0.isEnabled } ?? false
        check(menuHasAll, "Override: page right-click offers to restore all master content")
        pages.restoreAllOverrides(on: [overridePage])
        await spin(0.2)
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.hiddenMasterItems == nil, "Override: restore all resets the page")
        ctrl.performUndo()
        check(ctrl.state.freeformItems == twoOverrides.freeformItems && ctrl.state.hiddenMasterItems == twoOverrides.hiddenMasterItems
              && ctrl.state.photoSlots == twoOverrides.photoSlots, "Override: restore all is undoable")
        // 草稿往返：隐藏表和图层来源保存下来，渲染一致。
        let overrideRender = pageImage(overridePage)
        let overrideStore = CollageDraftStore(root: work.appendingPathComponent("override-drafts"), imports: work.appendingPathComponent("override-imports"))
        let overrideInfo = CollageDraftInfo(id: UUID(), name: "Override", edited: Date(), mode: ctrl.state.mode)
        var overrideDraft = CollageDraft(info: overrideInfo, state: ctrl.state, photos: [])
        overrideDraft.state.masterLayer = nil
        overrideDraft.project = pages.persistableProject()
        var overrideSaved = false
        overrideStore.save(overrideDraft) { _ in overrideSaved = true }
        _ = await wait(10) { overrideSaved }
        let overrideLoaded = try? overrideStore.load(overrideInfo.id).draft
        let loadedPage = overrideLoaded?.project?.pages.first { $0.id == overridePage }
        check(loadedPage?.state.hiddenMasterItems?.count == 2 && loadedPage?.state.freeformItems.filter { $0.masterSourceID != nil }.count == 2
              && overrideLoaded?.project == overrideDraft.project, "Override: drafts keep hidden master items and the copies' source ids")
        pages.load(overrideLoaded?.project, fallback: overrideLoaded?.state ?? ctrl.state)
        await spin(0.3)
        check(pages.currentID == overridePage && ctrl.state.hiddenMasterItems?.count == 2, "Override: reopened draft restores the overrides")
        let reopened = pageImage(overridePage)
        check(overrideRender != nil && reopened != nil && bytes(overrideRender!) == bytes(reopened!), "Override: reopened draft renders pixel for pixel the same")
        // 换模板页清掉覆盖，可撤销。
        pages.newMaster()
        let masterB = pages.currentID
        pages.leaveMaster()
        pages.select(overridePage)
        let withOverrides = ctrl.state
        pages.applyMaster(masterB, to: [overridePage])
        await spin(0.3)
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.hiddenMasterItems == nil && ctrl.state.masterLayer != nil,
              "Override: replacing the master clears the page's overrides")
        ctrl.performUndo()
        await spin(0.3)
        check(ctrl.state.hiddenMasterItems?.count == 2 && ctrl.state.freeformItems.count == 2 && pages.masterID(of: overridePage) == masterID,
              "Override: replacing the master is undoable and brings the overrides back")
        _ = withOverrides
        pages.applyMaster(nil, to: [overridePage])
        check(ctrl.state.freeformItems.isEmpty && ctrl.state.hiddenMasterItems == nil && ctrl.state.masterLayer == nil, "Override: removing the master clears the overrides")
        ctrl.performUndo()
        check(ctrl.state.freeformItems.count == 2, "Override: removing the master is undoable")
        // 换模板页后，这一页撤销栈里更早的状态也不能带着旧覆盖图层回来。
        func hasOverrides(_ s: CollageDocumentState) -> Bool {
            s.freeformItems.contains { $0.masterSourceID != nil } || !(s.hiddenMasterItems ?? []).isEmpty
        }
        check(ctrl.undoStack.contains(where: hasOverrides), "Override: fixture history holds older states with overrides")
        pages.applyMaster(masterB, to: [overridePage])
        var afterSwap = ctrl.state
        afterSwap.background = .solid("#445566")
        afterSwap.choseSolidColor = true
        ctrl.commitState(afterSwap, actionName: "after master swap")
        check(!ctrl.undoStack.contains(where: hasOverrides) && !ctrl.redoStack.contains(where: hasOverrides),
              "Override: history of a page whose master was replaced holds no stale override items")
        ctrl.performUndo()
        check(!hasOverrides(ctrl.state) && ctrl.state.background != .solid("#445566"),
              "Override: undoing the next edit does not resurrect overrides")
        ctrl.performUndo()
        await spin(0.3)
        check(ctrl.state.freeformItems.count == 2 && pages.masterID(of: overridePage) == masterID,
              "Override: undoing the master swap itself still brings the overrides back")
        pages.deleteMaster(masterB)
        // 还原到测试前的状态，后面的导出和草稿检查不受影响。
        pages.restoreAllOverrides(on: [overridePage])
        var cleanup = ctrl.state
        cleanup.masterLayer = nil
        check(pages.project.masters.count == 1 && ctrl.state.hiddenMasterItems == nil, "Override: cleaned up")
        _ = (cleanup, pageStateBefore)

        // ---- 7. 导出 ----
        // 页面 2 换成 1:1 的另一尺寸，确认逐页尺寸。
        pages.select(second)
        var squareState = ctrl.state
        squareState.canvasPreset = .r1x1
        ctrl.commitState(squareState, actionName: "square")
        pages.select(first)
        pages.select(copyID, toggle: true)
        await spin(0.2)
        check(pages.selectedPageCount == 2 && pages.selection.contains(first), "Export: command-click builds a multi-page selection")
        let panel = CollageExportPanel(selection: nil, source: work, last: nil, controller: ctrl)
        check(panel.pageScopePopup.numberOfItems == 3 && !panel.exportsMultiplePages, "Export: sheet lists current, selected and all pages")
        panel.formatPopup.selectItem(at: CollageRenderer.ExportFormat.png.rawValue)
        _ = panel.formatPopup.sendAction(panel.formatPopup.action, to: panel.formatPopup.target)
        panel.transparent.state = .off
        _ = panel.transparent.sendAction(panel.transparent.action, to: panel.transparent.target)
        panel.pageScopePopup.selectItem(at: 1)
        _ = panel.pageScopePopup.sendAction(panel.pageScopePopup.action, to: panel.pageScopePopup.target)
        check(panel.exportsMultiplePages && panel.targetPages.count == 2 && !panel.rangePicker.isEnabled, "Export: selected-pages scope")
        let selectedDst = work.appendingPathComponent("Wedding.png")
        ctrl.writeExport(to: selectedDst, snapshot: ctrl.state, options: panel)
        let selectedNames = panel.targetPages.map { "Wedding-" + String(format: "%02d", $0.number) + ".png" }
        _ = await wait(30) { selectedNames.allSatisfy { fm.fileExists(atPath: work.appendingPathComponent($0).path) } }
        check(await wait(1) { selectedNames.allSatisfy { fm.fileExists(atPath: work.appendingPathComponent($0).path) } },
              "Export: selected pages write one file each")
        let writtenSelected = (try? fm.contentsOfDirectory(atPath: work.path).filter { $0.hasPrefix("Wedding-") }.sorted()) ?? []
        check(writtenSelected == ["Wedding-01.png", "Wedding-02.png"] && selectedNames == writtenSelected,
              "Export: only the selected pages are written, named project-01, project-02")
        for page in panel.targetPages {
            let url = work.appendingPathComponent("Wedding-" + String(format: "%02d", page.number) + ".png")
            if let img = load(url), let expected = render(page.state) {
                check(img.width == expected.width && img.height == expected.height && bytes(img) == bytes(expected),
                      "Export: \(url.lastPathComponent) matches the rendered page pixel for pixel")
            } else { check(false, "Export: read \(url.lastPathComponent)") }
        }
        // 全部页面：每页一个文件，尺寸各自对应。
        let all = CollageExportPanel(selection: nil, source: work, last: nil, controller: ctrl)
        all.formatPopup.selectItem(at: CollageRenderer.ExportFormat.png.rawValue)
        _ = all.formatPopup.sendAction(all.formatPopup.action, to: all.formatPopup.target)
        all.transparent.state = .off
        all.pageScopePopup.selectItem(at: all.pageScopePopup.numberOfItems - 1)
        _ = all.pageScopePopup.sendAction(all.pageScopePopup.action, to: all.pageScopePopup.target)
        let allDst = work.appendingPathComponent("Album.png")
        ctrl.writeExport(to: allDst, snapshot: ctrl.state, options: all)
        let allNames = all.targetPages.map { "Album-" + String(format: "%02d", $0.number) + ".png" }
        check(await wait(40) { allNames.allSatisfy { fm.fileExists(atPath: work.appendingPathComponent($0).path) } },
              "Export: all pages write one file each")
        var sizesOK = true
        for page in all.targetPages {
            let url = work.appendingPathComponent("Album-" + String(format: "%02d", page.number) + ".png")
            if fileSize(url) != CollageRenderer.canvasPixelSize(for: page.state) { sizesOK = false }
        }
        check(allNames.count == pages.pageCount && sizesOK, "Export: each file has its own page size (3:4 and 1:1)")
        // 当前页：只写一个文件，走原来的单文件路径。
        let current = CollageExportPanel(selection: nil, source: work, last: nil, controller: ctrl)
        current.formatPopup.selectItem(at: CollageRenderer.ExportFormat.png.rawValue)
        _ = current.formatPopup.sendAction(current.formatPopup.action, to: current.formatPopup.target)
        current.transparent.state = .off
        let currentDst = work.appendingPathComponent("Only.png")
        ctrl.writeExport(to: currentDst, snapshot: ctrl.state, options: current)
        check(await wait(20) { fm.fileExists(atPath: currentDst.path) }
              && !current.exportsMultiplePages && fileSize(currentDst) == CollageRenderer.canvasPixelSize(for: ctrl.state),
              "Export: current page keeps the single-file path")
        // 同名文件要先问：导出面板自己不覆盖。再导一次到同一名称，不确认就不改动。
        let stamp = (try? fm.attributesOfItem(atPath: work.appendingPathComponent(allNames[0]).path)[.modificationDate]) as? Date
        await spin(0.1)
        ctrl.writeExport(to: allDst, snapshot: ctrl.state, options: all)
        await spin(0.5)
        check(window.attachedSheet != nil, "Export: existing files raise a replace confirmation")
        if let sheet = window.attachedSheet {
            let cancel = sheet.contentView.flatMap { v -> NSButton? in
                @MainActor func find(_ view: NSView) -> NSButton? {
                    if let b = view as? NSButton, b.title == L10n.t("alert.cancel", "取消") { return b }
                    for s in view.subviews { if let f = find(s) { return f } }
                    return nil
                }
                return find(v)
            }
            cancel?.performClick(nil)
            await spin(0.4)
        }
        let stampAfter = (try? fm.attributesOfItem(atPath: work.appendingPathComponent(allNames[0]).path)[.modificationDate]) as? Date
        check(window.attachedSheet == nil && stamp == stampAfter, "Export: cancelling the confirmation leaves files untouched")

        // 复制和存入成品盒只处理当前页。
        pages.select(second)
        await spin(0.3)
        let board = ctrl.imagePasteboard
        board.clearContents()
        ctrl.copyCollageImage()
        _ = await wait(20) { !ctrl.copyInProgress }
        let pngData = board.data(forType: .png)
        let copied = pngData.flatMap { NSBitmapImageRep(data: $0) }
        let want = CollageRenderer.canvasPixelSize(for: ctrl.state)
        check(copied?.pixelsWide == Int(want.width) && copied?.pixelsHigh == Int(want.height),
              "Copy: command-C copies only the current page (\(Int(want.width))x\(Int(want.height)))")
        let boxBefore = CollageOutputStore.shared.entries.count
        ctrl.saveToOutputBox()
        let saved = await wait(20) { CollageOutputStore.shared.entries.count > boxBefore }
        check(saved && CollageOutputStore.shared.entries.first?.pixelSize == want, "Output box: saves the current page only")

        // ---- 8. 草稿：保存全部页面和模板页，旧草稿读成一页 ----
        let store = CollageDraftStore(root: work.appendingPathComponent("drafts"), imports: work.appendingPathComponent("imports"))
        pages.select(first)
        pages.select(copyID)
        let info = CollageDraftInfo(id: UUID(), name: "Wedding set", edited: Date(), mode: ctrl.state.mode)
        var draft = CollageDraft(info: info, state: ctrl.state, photos: Array(urls.prefix(4)))
        draft.state.masterLayer = nil
        draft.project = pages.persistableProject()
        let savedProject = draft.project
        var finished = false
        store.save(draft) { _ in finished = true }
        _ = await wait(10) { finished }
        let loaded = try? store.load(info.id).draft
        check(loaded?.project == savedProject && loaded?.project?.pages.count == pages.pageCount
              && loaded?.project?.masters.count == 1 && loaded?.state == draft.state,
              "Drafts: pages, masters, links and the current page round-trip through the store")
        check(loaded?.project?.allStates.allSatisfy { $0.masterLayer == nil } == true, "Drafts: the render-time master copy is never written")
        let rows = (try? store.rows(active: nil)) ?? []
        check(await wait(10) { ((try? store.rows(active: nil))?.first?.thumbnail) != nil }, "Drafts: list thumbnail is rendered")
        if let thumb = ((try? store.rows(active: nil))?.first?.thumbnail).flatMap(load), let first = pages.project.pages.first {
            let page1 = CollageRenderer.canvasPixelSize(for: pages.renderable(first))
            check(abs(CGFloat(thumb.width) / CGFloat(thumb.height) - page1.width / page1.height) < 0.02, "Drafts: thumbnail is page 1")
        } else { check(false, "Drafts: thumbnail file") }
        _ = rows
        // 重新装入：状态完全一致，页面历史清空，当前页是保存时的那一页。
        let reopenFrom = pages.project
        pages.load(loaded?.project, fallback: loaded?.state ?? ctrl.state)
        await spin(0.3)
        check(pages.project.pages == reopenFrom.pages && pages.project.masters == reopenFrom.masters && pages.currentID == copyID
              && ctrl.state.masterLayer != nil && ctrl.state.freeformItems == pageState(copyID)?.freeformItems,
              "Drafts: reopening restores every page, master and the current page")
        // 旧草稿（没有 project 这一项）：一页。
        var old = CollageDraft(info: CollageDraftInfo(id: UUID(), name: "Old", edited: Date(), mode: .template),
                               state: CollageDocumentState(), photos: [])
        old.project = nil
        var oldSaved = false
        store.save(old) { _ in oldSaved = true }
        _ = await wait(10) { oldSaved }
        let oldFile = work.appendingPathComponent("drafts/\(old.info.id.uuidString)/draft.plist")
        let plist = (try? Data(contentsOf: oldFile)).flatMap { try? PropertyListSerialization.propertyList(from: $0, format: nil) } as? [String: Any]
        check(plist != nil && plist?["project"] == nil && plist?["masterLayer"] == nil, "Drafts: a one-page draft keeps the old file layout")
        let oldLoaded = try? store.load(old.info.id).draft
        pages.load(oldLoaded?.project, fallback: oldLoaded?.state ?? CollageDocumentState())
        await spin(0.2)
        check(oldLoaded?.project == nil && oldLoaded?.state == old.state && pages.pageCount == 1 && pages.project.masters.isEmpty,
              "Drafts: an old single-canvas draft has no project and opens as one page, unchanged")
        // 带有 masterLayer 的恶意或损坏 project 也能读（修复链接和当前页）。
        var broken = savedProject
        broken?.currentID = UUID()
        if var b = broken, !b.pages.isEmpty {
            b.pages[0].masterID = UUID()
            let fixed = b.repaired(fallback: CollageDocumentState())
            check(fixed.entry(fixed.currentID) != nil && fixed.pages[0].masterID == nil, "Drafts: broken current page and master links are repaired")
        }

        // ---- 9. 20 页，每页 9 张照片：切换速度、内存、缩略图 ----
        ctrl.present(photoURLs: Array(urls.prefix(9)))
        ctrl.switchMode(to: .freeform)
        await spin(0.3)
        let seed = pages.currentID
        let memoryStart = residentMegabytes()
        for _ in 0..<19 { pages.duplicatePages([seed]) }
        await spin(0.3)
        NSLog("PAGES perf: after 19 duplicates resident +%.0f MB", residentMegabytes() - memoryStart)
        check(pages.pageCount == 20 && pages.project.pages.allSatisfy { $0.state.freeformItems.count == 9 }, "Perf: 20 pages with 9 photos each")
        let ids = pages.project.pages.map(\.id)
        var times: [Double] = []
        for round in 0..<2 {
            for id in (round == 0 ? ids : ids.reversed()) {
                let t0 = CFAbsoluteTimeGetCurrent()
                pages.select(id)
                times.append(CFAbsoluteTimeGetCurrent() - t0)
            }
        }
        NSLog("PAGES perf: after 40 switches resident +%.0f MB", residentMegabytes() - memoryStart)
        let average = times.reduce(0, +) / Double(times.count)
        NSLog("PAGES perf: %d switches, average %.1f ms, max %.1f ms", times.count, average * 1000, (times.max() ?? 0) * 1000)
        check(average < 0.08 && (times.max() ?? 1) < 0.35, String(format: "Perf: switching 20 pages averages %.1f ms (max %.1f ms)", average * 1000, (times.max() ?? 0) * 1000))
        let key0 = CFAbsoluteTimeGetCurrent()
        pages.step(-1); pages.step(1)
        check(CFAbsoluteTimeGetCurrent() - key0 < 0.2 && pages.currentID == ids[1], "Perf: command-arrow page keys step forward and back")
        pages.refreshThumbs()
        let settled = await wait(60) { pages.thumbnailsSettled }
        if !settled { NSLog("PAGES thumbnails stuck: %@", pages.debugThumbState) }
        check(settled, "Perf: thumbnails for 20 pages render off the main thread")
        let thumbBytes = pages.thumbs.values.reduce(0) { $0 + Int($1.size.width * $1.size.height * 4) }
        let memoryGrowth = residentMegabytes() - memoryStart
        NSLog("PAGES perf: resident growth %.0f MB, thumbnails %d (%.1f MB)", memoryGrowth, pages.thumbs.count, Double(thumbBytes) / 1_048_576)
        check(memoryGrowth < 400 && Double(thumbBytes) / 1_048_576 < 40, String(format: "Perf: memory stays sane (+%.0f MB resident, thumbnails %.1f MB)", memoryGrowth, Double(thumbBytes) / 1_048_576))
        // 编辑后缩略图跟着更新。
        let target = ids[7]
        pages.select(target)
        let oldThumb = pages.thumbs[target]?.tiffRepresentation
        var tweaked = ctrl.state
        tweaked.background = .solid("#223344")
        tweaked.choseSolidColor = true
        tweaked.freeformItems = Array(tweaked.freeformItems.prefix(2))
        ctrl.commitState(tweaked, actionName: "tweak")
        _ = await wait(10) { pages.thumbs[target]?.tiffRepresentation != oldThumb }
        check(pages.thumbs[target]?.tiffRepresentation != oldThumb, "Perf: the edited page thumbnail refreshes after a pause")

        await verifyOutputRegression(ctrl, urls, out)

        // ---- 10. 三张验收截图 ----
        NSLog("PAGES showcase begin")
        await buildShowcase(ctrl, urls, lang: lang, out: out)
        pages.reloadUI()
    }

    private static func forceDrawView(_ ctrl: CollageWindowController) {
        let v = ctrl.canvasView
        if let rep = v.bitmapImageRepForCachingDisplay(in: v.bounds) { v.cacheDisplay(in: v.bounds, to: rep) }
    }

    @MainActor private static func buildShowcase(_ ctrl: CollageWindowController, _ urls: [URL], lang: String, out: URL) async {
        guard let window = ctrl.window else { return }
        let pages = ctrl.pages
        ctrl.present(photoURLs: Array(urls.prefix(4)))
        ctrl.applyCustomGrid(cols: 2, rows: 2, alsoRatio: .r3x4)
        await spin(0.2)
        var s = ctrl.state
        s.templateMarginV = 150
        s.templateMarginH = 70
        s.templateSpacingH = 22
        s.templateSpacingV = 22
        ctrl.commitState(s, actionName: "layout")
        let p1 = pages.currentID
        let groups: [[URL]] = [Array(urls[4..<8]), [urls[8], urls[0], urls[2], urls[5]], [urls[3], urls[1], urls[7], urls[6]]]
        for group in groups {
            pages.addPage()
            ctrl.placePhotosOnCanvas(group, replaceIndex: nil, insertIndex: nil)
            await spin(0.1)
        }
        pages.rename(pages.project.pages[0].id, to: lang.hasPrefix("zh") ? "合影" : "Family")
        pages.newMaster()
        var master = ctrl.state
        master.templateItems = Array(repeating: nil, count: master.activeTemplateSpec.count)
        master.background = .solid("#F3EDE2")
        master.choseSolidColor = true
        ctrl.commitState(master, actionName: "master")
        // 模板页上的标题。直接写入文字图层，不经过文字检查器。
        var titled = ctrl.state
        let layer = CollageTextLayer(text: "SMITH  &  JONES", fontSize: 64, colorHex: "#4A3F35")
        let natural = layer.naturalSize
        let canvas = CollageRenderer.canvasPixelSize(for: titled)
        let width = min(0.6, natural.width / canvas.width)
        var title = CollageItem(url: URL(string: "flipic-text://local/" + UUID().uuidString)!,
                                frame: CGRect(x: 0.5 - width / 2, y: 0.012,
                                              width: width, height: width * canvas.width / canvas.height * natural.height / natural.width))
        title.textLayer = layer
        title.imageAspect = natural.width / natural.height
        title.aspectLock = .original
        titled.freeformItems.append(title)
        ctrl.commitState(titled, actionName: "title")
        let masterA = pages.currentID
        pages.leaveMaster()
        pages.newMaster()
        var second = ctrl.state
        second.background = .solid("#1F2A36")
        second.choseSolidColor = true
        ctrl.commitState(second, actionName: "master b")
        let masterB = pages.currentID
        pages.leaveMaster()
        pages.applyMaster(masterA, to: Set(pages.project.pages.prefix(3).map(\.id)))
        pages.applyMaster(masterB, to: Set(pages.project.pages.suffix(1).map(\.id)))
        pages.select(pages.project.pages[1].id)
        pages.select(pages.project.pages[2].id, toggle: true)
        _ = p1
        window.setContentSize(NSSize(width: 1320, height: 840))
        NSLog("PAGES showcase built pages=%d masters=%d", pages.pageCount, pages.project.masters.count)
        _ = await wait(30) { forceDrawView(ctrl); return pages.thumbnailsSettled && ctrl.canvasView.masterLayerReady }
        await spin(0.5)
        snapshotWindow(window, to: out.appendingPathComponent("pages-editor-\(lang).png"))
        pages.overview?.open()
        await spin(0.5)
        snapshotWindow(window, to: out.appendingPathComponent("pages-overview-\(lang).png"))
        pages.overview?.close()
        await spin(0.2)
        ctrl.exportCollage()
        _ = await wait(5) { ctrl.activeExportPanel != nil }
        if let export = ctrl.activeExportPanel {
            export.panel.directoryURL = out
            export.pageScopePopup.selectItem(at: export.pageScopePopup.numberOfItems - 1)
            _ = export.pageScopePopup.sendAction(export.pageScopePopup.action, to: export.pageScopePopup.target)
            export.formatPopup.selectItem(at: CollageRenderer.ExportFormat.png.rawValue)
            _ = export.formatPopup.sendAction(export.formatPopup.action, to: export.formatPopup.target)
            await spin(1.2)
            if let accessory = export.panel.accessoryView {
                snapshotView(accessory, to: out.appendingPathComponent("pages-export-\(lang).png"))
            }
            check(export.exportsMultiplePages, "Screens: export sheet shows the page scopes")
            export.panel.cancel(nil)
            _ = await wait(5) { ctrl.activeExportPanel == nil }
        } else { check(false, "Screens: export sheet did not open") }
    }
}

extension CollageSelfTest {
    /// 用相同路径换文件，检查实际画布像素，而不是只检查缓存条目数。
    @MainActor private static func verifyPhotoReopen(_ ctrl: CollageWindowController, _ work: URL) async {
        let file = work.appendingPathComponent("same-name.png")
        let canvas = ctrl.canvasView
        let renderer = CollageRenderer.self
        func replace(_ red: Bool, portrait: Bool = false) throws {
            let w = portrait ? 360 : 540, h = portrait ? 540 : 360
            let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                                space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
            ctx.setFillColor(red ? CGColor(red: 0.87, green: 0.24, blue: 0.18, alpha: 1)
                                 : CGColor(red: 0.11, green: 0.38, blue: 0.85, alpha: 1))
            ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
            let rep = NSBitmapImageRep(cgImage: ctx.makeImage()!)
            try rep.representation(using: .png, properties: [:])!.write(to: file, options: .atomic)
        }
        func openAndCheck(_ name: String, red: Bool, portrait: Bool = false) async {
            CollageWindowController.open(photoURLs: [file])
            guard await wait(6, until: { !ctrl.isOpening && ctrl.window?.isVisible == true }) else {
                check(false, "Reopen: \(name) failed to open"); return
            }
            canvas.hideChromeForSnapshot = true
            defer { canvas.hideChromeForSnapshot = false }
            ctrl.window?.layoutIfNeeded()
            canvas.fitCanvasToWindow()
            let ready = await wait(8) {
                canvas.needsDisplay = true
                canvas.displayIfNeeded()
                return renderer.debugPinnedCount > 0 && !renderer.hasPendingPreviews
            }
            let rect = canvas.canvasRectInView.integral.intersection(canvas.bounds)
            guard ready, let rep = canvas.bitmapImageRepForCachingDisplay(in: rect) else {
                check(false, "Reopen: \(name) did not finish decoding"); return
            }
            canvas.cacheDisplay(in: rect, to: rep)
            let path = work.appendingPathComponent(name + "-canvas.png")
            try? rep.representation(using: .png, properties: [:])?.write(to: path)
            let output = work.appendingPathComponent(name + "-export.png")
            if let image = renderer.renderFinalCGImage(state: ctrl.state, targetSize: CGSize(width: 360, height: 480)) {
                _ = renderer.write(cgImage: image, to: output, format: .png)
            }
            func correct(_ image: CGImage?) -> Bool {
                guard let image else { return false }
                let px = rgba(image, image.width / 2, image.height / 2)
                return px.count == 4 && (red ? px[0] - px[2] : px[2] - px[0]) > 90
            }
            check(correct(load(path)) && correct(load(output)), "Reopen: \(name) live canvas and written PNG show the new source")
            let aspect = ctrl.state.templateItems.compactMap { $0 }.first?.imageAspect ?? 0
            check(abs(aspect - (portrait ? 2.0 / 3.0 : 1.5)) < 0.01, "Reopen: \(name) current source aspect \(aspect)")
        }
        do {
            try replace(true)
            _ = ImageLoader.shared.info(for: file)
            await openAndCheck("original", red: true)
            ctrl.window?.close()
            forceDrawView(ctrl)
            await spin()
            let shared = renderer.cachedPreview(url: file, minPixel: 1200) != nil
            check(renderer.debugPinnedCount == 0 && !shared && ctrl.trayDock.visibleCards.isEmpty,
                  "Reopen: close and last redraw leave pins=\(renderer.debugPinnedCount) cached=\(shared) cards=\(ctrl.trayDock.visibleCards.count)")
            try replace(false)
            await openAndCheck("replaced", red: false)
            ctrl.handlePreviewPressure(critical: false)
            check(renderer.debugPinnedCount == 0, "Reopen: memory warning releases strong references")
            forceDrawView(ctrl)
            check(renderer.debugPinnedCount > 0, "Reopen: visible canvas can pin the next draw")
            ctrl.handlePreviewPressure(critical: true)
            check(renderer.debugPinnedCount == 0 && renderer.cachedPreview(url: file, minPixel: 1200) == nil,
                  "Reopen: critical pressure clears both caches")
            forceDrawView(ctrl)
            ctrl.window?.close()
            await spin(0.35)
            check(!renderer.hasPendingPreviews && renderer.debugPinnedCount == 0, "Reopen: late completion cannot pin into a closed window")
            try replace(true, portrait: true)
            await openAndCheck("portrait", red: true, portrait: true)
        } catch { check(false, "Reopen: \(error)") }
    }
}

extension CollageSelfTest {
    /// 从不同页面发起同一次批量导出，验证实际 PNG 的透明度、尺寸和用户偏好。
    @MainActor static func verifyOutputRegression(_ ctrl: CollageWindowController, _ urls: [URL], _ out: URL) async {
        let work = out.appendingPathComponent("output-" + UUID().uuidString, isDirectory: true)
        do { try FileManager.default.createDirectory(at: work, withIntermediateDirectories: true) }
        catch { check(false, "Output: \(error)"); return }
        await verifyPhotoReopen(ctrl, work)
        resetCollageTestState(ctrl, Array(urls.prefix(2)))
        ctrl.switchMode(to: .freeform)
        let pages = ctrl.pages
        let first = pages.currentID
        var white = ctrl.state
        white.canvasPreset = .r2x3
        for i in white.freeformItems.indices {
            white.freeformItems[i].frame = CGRect(x: 0.1 + 0.42 * CGFloat(i), y: 0.15, width: 0.38, height: 0.35)
        }
        ctrl.commitState(white, actionName: "white")
        pages.addPage()
        let second = pages.currentID
        var xi = ctrl.state
        xi.freeformItems = Array(white.freeformItems.prefix(1))
        xi.background = .paper(.brocadeXi)
        xi.canvasPreset = .r3x2
        ctrl.commitState(xi, actionName: "paper")
        pages.select(first)

        func select(_ popup: NSPopUpButton, _ index: Int) {
            popup.selectItem(at: index)
            _ = popup.sendAction(popup.action, to: popup.target)
        }
        func input(_ panel: CollageExportPanel, _ field: NSTextField, _ value: Int) {
            field.stringValue = String(value)
            panel.controlTextDidChange(Notification(name: NSControl.textDidChangeNotification, object: field))
        }
        func png(multi: Bool = true) -> CollageExportPanel {
            let panel = CollageExportPanel(selection: nil, source: work, last: nil, controller: ctrl)
            select(panel.formatPopup, CollageRenderer.ExportFormat.png.rawValue)
            if multi { select(panel.pageScopePopup, panel.pageScopePopup.numberOfItems - 1) }
            panel.addToBox.state = .off
            return panel
        }
        func valid(_ panel: CollageExportPanel) -> Bool {
            do { try panel.panel(panel.panel, validate: work.appendingPathComponent("check.png")); return true }
            catch { return false }
        }
        func save(_ panel: CollageExportPanel, _ name: String) async {
            guard valid(panel) else { check(false, "Output: invalid \(name)"); return }
            ctrl.writeExport(to: work.appendingPathComponent(name + ".png"), snapshot: ctrl.state, options: panel)
            check(await wait(20) { ctrl.exportBtn.isEnabled }, "Output: \(name) finished")
        }
        func image(_ name: String) -> CGImage? { load(work.appendingPathComponent(name + ".png")) }
        func verify(_ name: String, _ w: Int, _ h: Int, alpha: Int) {
            guard let cg = image(name) else { check(false, "Output: \(name) not written"); return }
            let pixel = rgba(cg, 2, 2)
            check(cg.width == w && cg.height == h && pixel.last == alpha,
                  "Output: \(name) \(cg.width)x\(cg.height) corner \(pixel), expected \(w)x\(h) alpha \(alpha)")
        }

        ctrl.exportCollage()
        await spin(0.5)
        guard let sheet = ctrl.activeExportPanel else { check(false, "Output: missing native panel"); return }
        select(sheet.formatPopup, CollageRenderer.ExportFormat.png.rawValue)
        select(sheet.pageScopePopup, sheet.pageScopePopup.numberOfItems - 1)
        check(!sheet.pageBackgroundPopup.isHidden && sheet.transparent.isHidden && sheet.scalePopup.item(at: 2)?.isEnabled == true,
              "Output: multi-page PNG offers per-page backgrounds and custom dimensions")
        sheet.widthField.selectText(nil)
        if let editor = sheet.widthField.currentEditor() as? NSTextView {
            editor.insertText("600", replacementRange: NSRange(location: 0, length: editor.string.utf16.count))
        } else { check(false, "Output: could not type into native width field") }
        await spin(0.55)
        check(sheet.validSize && valid(sheet) && sheet.output.size == CGSize(width: 600, height: 900) && sheet.preview.image != nil,
              "Output: typed width 600 in native panel and validated its 600x900 preview")
        if let accessory = sheet.panel.accessoryView {
            snapshotView(accessory, to: work.appendingPathComponent("custom-panel.png"))
            let hint = sheet.pagesHint.convert(sheet.pagesHint.bounds, to: accessory)
            let menu = sheet.pageBackgroundPopup.convert(sheet.pageBackgroundPopup.bounds, to: accessory)
            check(accessory.bounds.contains(hint) && accessory.bounds.contains(menu) && !hint.intersects(menu),
                  "Output: background selector and custom-size hint fit in the native sheet")
        }
        await save(sheet, "from-white")
        sheet.panel.cancel(nil)
        _ = await wait(4) { ctrl.activeExportPanel == nil }
        verify("from-white-01", 600, 900, alpha: 0)
        verify("from-white-02", 600, 400, alpha: 255)

        pages.select(second)
        let auto = png()
        input(auto, auto.widthField, 600)
        await save(auto, "from-xi")
        for page in ["01", "02"] {
            let left = image("from-white-" + page), right = image("from-xi-" + page)
            check(left != nil && left.map(bytes) == right.map(bytes), "Output: page \(page) pixels independent of starting page")
        }
        if let paper = image("from-xi-02") {
            let px = rgba(paper, 2, 2)
            check(px.count == 4 && px[0] > px[1] + 40, "Output: designed paper remains red, not flattened to white")
        }
        input(auto, auto.heightField, 600)
        select(auto.pageBackgroundPopup, 1)
        await save(auto, "keep")
        verify("keep-01", 400, 600, alpha: 255)
        verify("keep-02", 900, 600, alpha: 255)
        select(auto.pageBackgroundPopup, 2)
        await save(auto, "clear")
        verify("clear-01", 400, 600, alpha: 0)
        verify("clear-02", 900, 600, alpha: 0)
        select(auto.formatPopup, CollageRenderer.ExportFormat.jpeg.rawValue)
        check(auto.pageBackgroundPopup.isHidden && auto.pageOutputs.allSatisfy {
            if case .canvas = $0.scope { return true }; return false
        }, "Output: JPEG ignores PNG background choices")
        input(auto, auto.heightField, 10000)
        check(!auto.validSize && !valid(auto) && auto.pageOutputs.isEmpty && auto.dimensions.stringValue.contains("2"),
              "Output: reject the whole batch when only page 2 exceeds 120 megapixels")

        pages.newMaster(from: second)
        let master = pages.currentID
        pages.applyMaster(master, to: [first])
        pages.select(first)
        let inherited = png(multi: false)
        input(inherited, inherited.widthField, 600)
        check(inherited.transparent.state == .off && ctrl.state.masterLayer != nil, "Output: inherited paper disables automatic transparency")
        ctrl.canvasView.discardMasterPreview()
        forceDrawView(ctrl)
        ctrl.handlePreviewPressure(critical: true)
        check(await wait(6) { ctrl.canvasView.masterLayerReady }, "Reopen: an interrupted master preview reloads after critical pressure")
        await save(inherited, "master")
        verify("master", 600, 900, alpha: 255)
        inherited.transparent.performClick(nil)
        await save(inherited, "master-clear")
        verify("master-clear", 600, 900, alpha: 0)

        pages.select(second)
        var missing = ctrl.state
        missing.background = .image(work.appendingPathComponent("missing.png"))
        ctrl.commitState(missing, actionName: "missing")
        pages.select(first)
        let preflight = png()
        check(!valid(preflight), "Output: automatic mode detects a missing background on a later page")
        select(preflight.pageBackgroundPopup, 2)
        check(valid(preflight), "Output: explicit transparency skips unused background files")
        pages.select(second)
        ctrl.commitState(xi, actionName: "restore")

        CollageCopyScale.current = 1
        ctrl.exportCollage()
        await spin(0.45)
        if let panel = ctrl.activeExportPanel {
            select(panel.scalePopup, 1)
            panel.panel.cancel(nil)
            _ = await wait(4) { ctrl.activeExportPanel == nil }
            check(ctrl.activeExportPanel == nil && CollageCopyScale.current == 1,
                  "Output: cancelling native panel after 1.5x leaves copy and drag at 1x")
        } else { check(false, "Output: cancel panel did not open") }

        let success = png(multi: false)
        select(success.scalePopup, 1)
        check(CollageCopyScale.current == 1, "Output: pending preset does not affect the clipboard")
        await save(success, "success")
        check(image("success") != nil && CollageCopyScale.current == 1.5, "Output: successful single-page preset is remembered")
        let failed = png()
        select(failed.scalePopup, 0)
        ctrl.writeExport(to: work.appendingPathComponent("nonexistent/fail.png"), snapshot: ctrl.state, options: failed)
        _ = await wait(20) { ctrl.exportBtn.isEnabled }
        check(CollageCopyScale.current == 1.5 && image("nonexistent/fail-01") == nil, "Output: failed batch does not commit the preset")
        await save(failed, "success-all")
        check(image("success-all-02") != nil && CollageCopyScale.current == 1, "Output: success on every page commits the preset")
        CollageCopyScale.current = 3
        let custom = png()
        select(custom.scalePopup, 1)
        input(custom, custom.widthField, 240)
        await save(custom, "custom")
        check(CollageCopyScale.current == 3, "Output: custom export preserves a 3x copy preference")
        resetCollageTestState(ctrl, urls)
    }
}
