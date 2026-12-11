import AppKit

// 宣传片素材：--voices-shots <输出目录> <文件夹>
// 大文件夹打开后的翻页、日期范围面板、筛选后的画面。只截图，不改文件。
extension ViewerViewController {
    func runVoicesShots(outDir: String) {
        guard let window = view.window else { return }
        window.setFrame(CGRect(x: 0, y: 0, width: 1440, height: 900), display: true)
        window.center()
        try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
        var last = -1, stable = 0, waited = 0
        func waitLoaded() {
            let n = folder.totalCount
            stable = (n == last && n > 0) ? stable + 1 : 0
            last = n; waited += 1
            if stable >= 4 || waited > 360 { print("VOICES loaded \(n) after \(Double(waited) * 0.5)s"); sequence() }
            else { DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) { waitLoaded() } }
        }
        func at(_ t: Double, _ f: @escaping () -> Void) { DispatchQueue.main.asyncAfter(deadline: .now() + t, execute: f) }
        func sequence() {
            let total = folder.totalCount
            let stops = [0, 1, 2, 3, total / 2, total / 2 + 1, total - 1]
            var t = 0.3
            for (k, i) in stops.enumerated() {
                at(t) { [weak self] in self?.goTo(i) }
                at(t + 1.2) { [weak self] in self?.pokeControls() }
                at(t + 1.6) { [weak self] in self?.captureWindow(to: "\(outDir)/flip-\(k + 1).png") }
                t += 2.0
            }
            at(t) { [weak self] in self?.goTo(total / 2) }
            at(t + 1.0) { [weak self] in self?.showDateRange(nil) }
            at(t + 2.2) { [weak self] in
                guard let self, let sheet = self.dateRangeSheet else { print("VOICES no sheet"); return }
                print("VOICES sheet default: \(sheet.debugCountText)")
                self.captureWindow(to: "\(outDir)/sheet-all.png", includePanel: sheet.debugPanel)
            }
            let now = Date()
            let (a, b) = DateRangeFilter.bounds(fromDay: now.addingTimeInterval(-29 * 86400), toDay: now)
            at(t + 3.0) { [weak self] in
                guard let sheet = self?.dateRangeSheet else { return }
                sheet.debugSet(basis: .modified, from: now.addingTimeInterval(-29 * 86400), to: now)
                print("VOICES sheet 30d: \(sheet.debugCountText)")
            }
            at(t + 3.8) { [weak self] in
                guard let self, let sheet = self.dateRangeSheet else { return }
                self.captureWindow(to: "\(outDir)/sheet-30d.png", includePanel: sheet.debugPanel)
                if let img = CGWindowListCreateImage(.null, [.optionIncludingWindow], CGWindowID(sheet.debugPanel.windowNumber), [.bestResolution, .boundsIgnoreFraming]),
                   let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: "\(outDir)/sheet-only.png") as CFURL, "public.png" as CFString, 1, nil) {
                    CGImageDestinationAddImage(dest, img, nil); CGImageDestinationFinalize(dest)
                }
            }
            at(t + 4.6) { [weak self] in
                guard let self, let sheet = self.dateRangeSheet else { return }
                window.endSheet(sheet.debugPanel)
                self.dateRangeSheet = nil
                self.applyDateRange(.dateRange(.modified, a, b))
                print("VOICES filtered \(self.folder.count) of \(self.folder.totalCount)")
            }
            at(t + 6.0) { [weak self] in self?.pokeControls() }
            at(t + 6.5) { [weak self] in self?.captureWindow(to: "\(outDir)/filtered.png") }
            at(t + 7.5) { NSApp.terminate(nil) }
        }
        waitLoaded()
    }
}
