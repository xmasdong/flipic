import AppKit

extension ViewerViewController {
    /// --daterangetest <输出文件夹>：日期范围筛选的边界、基准、清除、空结果、17 万张计数速度，以及面板截图。最后一行 DATERANGE summary
    func runDateRangeTest(outDir: String) {
        var checks = 0, failures = 0
        func check(_ ok: Bool, _ what: String) { checks += 1; if !ok { failures += 1 }; print("DATERANGE \(ok ? "ok  " : "FAIL") \(what)") }
        let fm = FileManager.default
        let base = URL(fileURLWithPath: outDir)
        let dir = base.appendingPathComponent("photos")
        try? fm.removeItem(at: dir)
        try? fm.createDirectory(at: dir, withIntermediateDirectories: true)
        let cal = Calendar.current
        let day0 = cal.date(from: DateComponents(year: 2026, month: 1, day: 10))!
        func day(_ n: Int, hour: Int = 12, minute: Int = 0) -> Date {
            cal.date(byAdding: .minute, value: hour * 60 + minute, to: cal.date(byAdding: .day, value: n, to: day0)!)!
        }
        // 12 张：f05 在第 45 天 23:59（结束日当天最晚），f06 在第 46 天 00:00（后一天零点）；f03 在第 20 天 00:00（起始日零点）
        let offsets = [0, 5, 12, 20, 31, 45, 46, 75, 90, 100, 120, 140]
        let times: [Date] = offsets.enumerated().map { i, o in
            switch i {
            case 3: return day(o, hour: 0)
            case 5: return day(o, hour: 23, minute: 59)
            case 6: return day(o, hour: 0)
            default: return day(o)
            }
        }
        for i in 0..<12 {
            let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 32, pixelsHigh: 32, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true,
                                       isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
            let u = dir.appendingPathComponent(String(format: "f%02d.jpg", i))
            try? rep.representation(using: .jpeg, properties: [:])?.write(to: u)
            // 先改修改时间，再改创建时间（先设更早的修改时间会把创建时间一起拉早）；创建时间用反过来的那天
            try? fm.setAttributes([.modificationDate: times[i]], ofItemAtPath: u.path)
            try? fm.setAttributes([.creationDate: times[11 - i]], ofItemAtPath: u.path)
        }
        open(url: dir)
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) { [self] in
            let all = folder.allItems
            check(folder.totalCount == 12, "列出 12 张 (\(folder.totalCount))")
            check(!all.contains { $0.modified == nil || $0.created == nil }, "每张都有修改和创建时间")
            check(all.first { $0.url.lastPathComponent == "f05.jpg" }?.modified.map { abs($0.timeIntervalSince(times[5])) < 2 } == true, "修改时间读回来和设的一致")
            let (from20, to45) = DateRangeFilter.bounds(fromDay: day(20), toDay: day(45))
            // (a) 范围覆盖已知的 3 张
            check(folder.setFilter(.dateRange(.modified, from20, to45)), "(a) 修改时间 20..45 天可应用")
            let names = Set(folder.items.map(\.url.lastPathComponent))
            check(names == ["f03.jpg", "f04.jpg", "f05.jpg"], "(a) 刚好是 f03 f04 f05 \(names.sorted())")
            // (b) 边界：结束日 23:59 的在，后一天 00:00 的不在；起始日 00:00 的在
            check(names.contains("f05.jpg") && !names.contains("f06.jpg"), "(b) 结束日当天 23:59 的包含，后一天 00:00 的不包含")
            check(names.contains("f03.jpg"), "(b) 起始日 00:00 的包含")
            check(folder.matchingCount == 3, "matchingCount = 3")
            // (c) 换成创建时间：f_i 的创建时间 = times[11 - i]，第 20..45 天对应 11-i ∈ {3,4,5}，i ∈ {6,7,8}
            let (from20c, to45c) = DateRangeFilter.bounds(fromDay: day(20), toDay: day(45))
            check(folder.setFilter(.dateRange(.created, from20c, to45c)), "(c) 创建时间可应用")
            let cn = Set(folder.items.map(\.url.lastPathComponent))
            check(cn == ["f06.jpg", "f07.jpg", "f08.jpg"], "(c) 创建时间 20..45 天是 f06 f07 f08 \(cn.sorted())")
            // (d) 清除
            check(folder.setFilter(nil) && folder.count == 12 && folder.filter == nil, "(d) 清除后回到 12 张")
            // (e) 空结果：拒绝，列表不变
            let (a, b) = DateRangeFilter.bounds(fromDay: day(200), toDay: day(210))
            check(folder.setFilter(.dateRange(.modified, a, b)) == false && folder.count == 12 && folder.filter == nil, "(e) 空结果被拒绝，列表不变")
            check(folder.setFilter(.dateRange(.modified, from20, to45)) && !folder.setFilter(.dateRange(.modified, a, b)) && folder.count == 3,
                  "(e) 已有筛选时空结果被拒绝，原筛选保留")
            _ = folder.setFilter(nil)
            // 添加时间：本机 APFS 有，但只验证可选项逻辑
            check(DateRangeFilter.availableBases(all).contains(.added) == all.contains { $0.added != nil }, "添加时间只在有数据时提供")
            if all.contains(where: { $0.added != nil }) {
                // 这些文件都是刚放进来的：按添加时间筛「今天」应当全中，筛「前天到昨天」应当一张没有
                let now = Date()
                let (t0, t1) = DateRangeFilter.bounds(fromDay: now.addingTimeInterval(-86400), toDay: now.addingTimeInterval(86400))
                check(folder.setFilter(.dateRange(.added, t0, t1)) && folder.count == 12, "添加时间：昨天到明天命中全部 12 张 (\(folder.count))")
                _ = folder.setFilter(nil)
                let (y0, y1) = DateRangeFilter.bounds(fromDay: now.addingTimeInterval(-10 * 86400), toDay: now.addingTimeInterval(-3 * 86400))
                check(folder.setFilter(.dateRange(.added, y0, y1)) == false && folder.count == 12, "添加时间：十天前到三天前没有照片，被拒绝")
                _ = folder.setFilter(nil)
            }
            var noAdded = all; for i in noAdded.indices { noAdded[i].added = nil }
            check(DateRangeFilter.availableBases(noAdded) == [.modified, .created], "没有添加时间的文件夹只提供修改和创建")
            check(DateRangeFilter.span(all, basis: .modified).map { abs($0.0.timeIntervalSince(times[0])) < 2 && abs($0.1.timeIntervalSince(times[11])) < 2 } == true, "最早最晚日期")

            // (f) 17 万张内存计数
            var big = [ImageItem](); big.reserveCapacity(170_000)
            for i in 0..<170_000 {
                var it = ImageItem(url: URL(fileURLWithPath: "/x/\(i).jpg"))
                it.modified = Date(timeIntervalSince1970: 1_600_000_000 + Double(i) * 300)
                it.created = it.modified
                big.append(it)
            }
            let (bf, bt) = DateRangeFilter.bounds(fromDay: Date(timeIntervalSince1970: 1_620_000_000), toDay: Date(timeIntervalSince1970: 1_650_000_000))
            let t0 = CFAbsoluteTimeGetCurrent()
            let n = DateRangeFilter.count(big, hidden: [], basis: .modified, from: bf, to: bt)
            let sp = DateRangeFilter.span(big, basis: .modified)
            let dt = CFAbsoluteTimeGetCurrent() - t0
            check(dt < 0.2 && n > 0 && sp != nil, String(format: "(f) 17 万张计数 + 取范围 %.3f 秒 (<0.2)，命中 %d", dt, n))

            // 快捷键：默认 ⇧D，不和别的功能的默认键撞，按下走到同一个面板
            let dc = ShortcutAction.dateRange.defaultCombo
            let clash = ShortcutAction.allCases.filter { $0 != .dateRange && $0.defaultCombo != nil && $0.defaultCombo == dc }
            check(dc != nil && clash.isEmpty, "快捷键默认 \(dc?.display ?? "-")，没有和别的默认键重复 \(clash.map { $0.rawValue })")
            check(dc.map { Shortcuts.isReserved($0) } == false, "默认键不是保留键")
            // 面板：打开、检查实时计数、截图
            self.perform(.dateRange)
            guard let sheet = self.dateRangeSheet else { check(false, "面板打开"); finish(); return }
            check(view.window?.attachedSheet != nil, "面板挂在看图窗口上")
            check(sheet.debugCountText.contains("12"), "默认范围覆盖全部：\(sheet.debugCountText)")
            sheet.debugSet(basis: .modified, from: day(20), to: day(45))
            check(sheet.debugCountText.contains("3") && sheet.debugApplyEnabled, "实时计数跟着变：\(sheet.debugCountText)")
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.6) {
                if let img = CGWindowListCreateImage(.null, [.optionIncludingWindow], CGWindowID(sheet.debugPanel.windowNumber), [.bestResolution, .boundsIgnoreFraming]),
                   let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: "\(outDir)/daterange-sheet.png") as CFURL, "public.png" as CFString, 1, nil) {
                    CGImageDestinationAddImage(dest, img, nil); CGImageDestinationFinalize(dest)
                    print("DATERANGE screenshot \(outDir)/daterange-sheet.png")
                } else { check(false, "截图") }
                sheet.debugSet(basis: .modified, from: day(200), to: day(210))
                check(sheet.debugCountText.contains("0") && !sheet.debugApplyEnabled, "0 张时应用不可点：\(sheet.debugCountText)")
                sheet.debugSet(basis: .modified, from: day(20), to: day(45))
                // 经面板应用，再看菜单打勾和顶部条
                self.applyDateRange(.dateRange(.modified, from20, to45))
                check(self.folder.count == 3, "经 applyDateRange 应用后 3 张")
                check(!self.debugFilterPill.hidden && self.debugFilterPill.text.contains("3 / 12"), "顶部条：\(self.debugFilterPill.text)")
                let item = NSMenuItem(title: "", action: #selector(ViewerViewController.showDateRange(_:)), keyEquivalent: "")
                _ = self.validateMenuItem(item)
                check(item.state == .on, "筛选开着时菜单项打勾")
                self.clearFilter(nil)
                _ = self.validateMenuItem(item)
                check(item.state == .off && self.folder.count == 12, "清除后菜单项不打勾，回到 12 张")
                finish()
            }
        }
        func finish() {
            try? fm.removeItem(at: dir)
            print("DATERANGE summary checks=\(checks) failures=\(failures)")
            exit(failures == 0 ? 0 : 1)
        }
    }
}
