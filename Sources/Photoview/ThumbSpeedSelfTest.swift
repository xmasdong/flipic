import AppKit

extension ViewerViewController {
    /// --thumbspeedtest <文件>：打开一张照片，隔一段看一次缩略图栏里有多少格已经有图；再往后跳几次各看一遍。
    /// 最后一行 THUMBSPEED done
    func runThumbSpeedTest(file: String) {
        func log(_ s: String) { print("THUMBSPEED \(s)"); fflush(stdout) }
        let t0 = CFAbsoluteTimeGetCurrent()
        func since() -> String { String(format: "%.2fs", CFAbsoluteTimeGetCurrent() - t0) }
        func state(_ tag: String) {
            let cells = filmstrip.collectionView.visibleItems().compactMap { $0 as? FilmstripItem }
            let have = cells.filter(\.debugHasThumb).count
            log("\(tag) at \(since()): thumbs \(have)/\(cells.count) index=\(folder.index) count=\(folder.count)")
        }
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
        at(0.2) { log("done"); NSApp.terminate(nil) }
    }
}
