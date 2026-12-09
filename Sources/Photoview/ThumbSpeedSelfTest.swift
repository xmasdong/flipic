import AppKit

extension ViewerViewController {
    /// --thumbspeedtest <文件>：打开一张照片，隔一段看一次缩略图栏里有多少格已经有图；再往后跳几次各看一遍。
    /// 然后像幻灯片那样每秒翻一张，看翻下一张之前清晰图到没到；最后查问了几次「文件在哪块盘上」（只该跟文件夹数有关）。
    /// 可选 --lanedelay <秒> 每次读盘多花这么久，模拟机械盘。最后一行 THUMBSPEED done failures=N
    func runThumbSpeedTest(file: String) {
        func log(_ s: String) { print("THUMBSPEED \(s)"); fflush(stdout) }
        let t0 = CFAbsoluteTimeGetCurrent()
        func since() -> String { String(format: "%.2fs", CFAbsoluteTimeGetCurrent() - t0) }
        func state(_ tag: String) {
            let cells = filmstrip.collectionView.visibleItems().compactMap { $0 as? FilmstripItem }
            let have = cells.filter(\.debugHasThumb).count
            log("\(tag) at \(since()): thumbs \(have)/\(cells.count) index=\(folder.index) count=\(folder.count)")
        }
        var failures = 0
        func check(_ ok: Bool, _ what: String) { if !ok { failures += 1 }; log("\(ok ? "ok  " : "FAIL") \(what)") }
        let args = CommandLine.arguments
        if let i = args.firstIndex(of: "--lanedelay"), i + 1 < args.count, let d = Double(args[i + 1]) { DiskIO.debugLaneDelay = d; log("lane delay \(d)s") }
        Volumes.debugVolumeProbes = 0
        open(url: URL(fileURLWithPath: file))
        var t = 0.0
        func at(_ dt: Double, _ f: @escaping () -> Void) { t += dt; DispatchQueue.main.asyncAfter(deadline: .now() + t, execute: f) }
        for d in [0.3, 0.3, 0.4, 1.0, 1.0] { at(d) { state("open") } }
        for j in 1...4 {
            at(0.2) {
                self.folder.jump(to: min(self.folder.index + 700, self.folder.count - 1))
                self.showImage(resetToFit: false)
                log("jump \(j) -> index \(self.folder.index)")
            }
            for d in [0.3, 0.4, 0.8, 1.5] { at(d) { state("jump \(j)") } }
        }
        // 连按右方向键 3 秒，停下后看
        at(0.2) {
            log("hold right 3s")
            var n = 0
            func step() { n += 1; self.navigateForward(nil); if n < 100 { DispatchQueue.main.asyncAfter(deadline: .now() + 0.03, execute: step) } }
            step()
        }
        for d in [3.2, 0.5, 1.0, 2.0] { at(d) { state("after hold") } }
        // 幻灯片：每秒翻一张，翻之前上一张的清晰图应该已经在屏幕上
        var sharp = 0
        let slides = 8
        for k in 0..<slides {
            at(1.0) {
                if k > 0 {
                    let ok = self.debugShownSharp && self.imageView.debugHasImage
                    if ok { sharp += 1 }
                    log("slide \(k) at \(since()): sharp=\(ok ? 1 : 0) index=\(self.folder.index)")
                }
                if k < slides - 1 { self.navigateForward(nil) }
            }
        }
        at(0.2) {
            check(sharp == slides - 1, "slideshow: sharp image on screen before every next slide (\(sharp)/\(slides - 1))")
            let probes = Volumes.debugVolumeProbes
            check(probes <= 40, "volume lookups do not grow with photo count (\(probes) for \(self.folder.count) photos)")
            log("done failures=\(failures)"); NSApp.terminate(nil)
        }
    }
}
