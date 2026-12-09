import AppKit

/// 主线程忙了多久：挂在主 run loop 上，量每一圈从醒来到又要睡之间的时间，记下最长的一圈
final class StallTracker {
    private(set) var maxBusy = 0.0
    private(set) var worstAt = 0.0
    private var start: CFAbsoluteTime = 0
    private var observer: CFRunLoopObserver?
    private let t0 = CFAbsoluteTimeGetCurrent()
    /// 截图、自测自己的准备工作不算
    var paused = false

    func begin() {
        start = CFAbsoluteTimeGetCurrent()
        let acts = CFRunLoopActivity.afterWaiting.rawValue | CFRunLoopActivity.beforeWaiting.rawValue
        observer = CFRunLoopObserverCreateWithHandler(nil, acts, true, 0) { [weak self] _, act in
            guard let self else { return }
            let now = CFAbsoluteTimeGetCurrent()
            if act == .afterWaiting { self.start = now; return }
            if self.start > 0 {
                let busy = now - self.start
                if !self.paused, busy > self.maxBusy { self.maxBusy = busy; self.worstAt = now - self.t0 }
            }
            self.start = 0
        }
        CFRunLoopAddObserver(CFRunLoopGetMain(), observer, .commonModes)
    }

    /// 清零重新量一段
    func reset() { maxBusy = 0; worstAt = 0 }
    func end() { if let o = observer { CFRunLoopRemoveObserver(CFRunLoopGetMain(), o, .commonModes) } }
}

extension ViewerViewController {
    /// --bigfoldertest <输出文件夹> <照片>：双击打开一张照片，量首图上屏、主线程最长卡顿、完整列表装上的时间，
    /// 以及装上之后当前照片不变、前后翻到的是相邻文件、重排和对盘不卡。最后一行 BIGFOLDER summary
    /// 可选：--listdelay <秒> 给列目录加延迟模拟慢盘；--taglimit <张数> 改「列目录时就读标签」的上限；
    /// --expect-marked <张数> 列完后已标记的张数；--sync-extra 1 再测对盘、增删文件；--no-sort 1 跳过排序
    func runBigFolderTest(outDir: String, file: String) {
        let args = CommandLine.arguments
        func arg(_ name: String) -> String? { args.firstIndex(of: name).flatMap { $0 + 1 < args.count ? args[$0 + 1] : nil } }
        var failures = 0
        func log(_ s: String) { print("BIGFOLDER \(s)"); fflush(stdout) }
        func check(_ ok: Bool, _ what: String) { if !ok { failures += 1 }; log("\(ok ? "ok  " : "FAIL") \(what)") }
        func ms(_ t: Double) -> String { String(format: "%.0fms", t * 1000) }

        try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
        if let d = arg("--listdelay").flatMap(Double.init) { FolderModel.debugListDelay = d; log("debug list delay \(d)s") }
        if let b = arg("--listbudget").flatMap(Double.init) { Self.listingBudget = b; log("list budget \(b)s") }
        if arg("--forceslow") != nil { Volumes.debugForceSlow = true; log("forced slow storage") }
        if let d = arg("--lanedelay").flatMap(Double.init) { DiskIO.debugLaneDelay = d; log("lane delay \(d)s") }
        Self.slowSyncInterval = 0
        if let n = arg("--taglimit").flatMap(Int.init) { FolderModel.inlineTagLimit = n }
        let fileURL = URL(fileURLWithPath: file).standardizedFileURL
        let dir = fileURL.deletingLastPathComponent()
        let tracker = StallTracker()
        tracker.begin()
        let t0 = CFAbsoluteTimeGetCurrent()
        func since() -> Double { CFAbsoluteTimeGetCurrent() - t0 }

        // 传的是文件夹：测「打开文件夹」这条路。等待时要有「正在读取」提示，列完第一张上屏、提示收掉
        var isDirArg: ObjCBool = false
        if FileManager.default.fileExists(atPath: fileURL.path, isDirectory: &isDirArg), isDirArg.boolValue {
            if let d = arg("--statusdelay").flatMap(Double.init) { Self.listingStatusDelay = d }
            let limit = arg("--wait").flatMap(Double.init) ?? 600
            var statusSeen = false, shot = false
            var lastLog = -10.0
            var lastStatus: String?
            open(url: fileURL)
            log("folder open(url:) returned after \(ms(since())); partial=\(folder.isPartial ? 1 : 0) count=\(folder.count)")
            let wasPartial = folder.isPartial
            func poll() {
                let st = debugListingStatus
                if st != nil { statusSeen = true }
                if st != lastStatus, since() - lastLog > 2 || (st == nil) != (lastStatus == nil) {
                    lastLog = since()
                    log("status at \(ms(since())): \(st ?? "(hidden)")")
                }
                lastStatus = st
                if st != nil, !shot, since() > Self.listingStatusDelay + 0.5 {
                    shot = true
                    tracker.paused = true; captureWindow(to: outDir + "/folder-waiting.png", raw: true); tracker.paused = false
                }
                if !folder.isPartial, imageView.debugHasImage || folder.count == 0 {
                    log("folder list ready, first image on screen at \(ms(since())); count=\(folder.count); longest main-thread stall \(ms(tracker.maxBusy)) at +\(ms(tracker.worstAt))")
                    if wasPartial, since() > Self.listingStatusDelay + 0.3 { check(statusSeen, "reading status was shown while waiting") }
                    check(debugListingStatus == nil, "reading status hidden once the list is ready")
                    check(tracker.maxBusy < 0.4, "main-thread stall < 400ms (\(ms(tracker.maxBusy)))")
                    tracker.paused = true; captureWindow(to: outDir + "/folder-ready.png", raw: true)
                    print("BIGFOLDER summary failures=\(failures)"); fflush(stdout)
                    tracker.end(); NSApp.terminate(nil); return
                }
                if since() > limit {
                    check(false, "folder list ready within \(Int(limit))s (status: \(st ?? "none"))")
                    print("BIGFOLDER summary failures=\(failures)"); fflush(stdout)
                    tracker.end(); NSApp.terminate(nil); return
                }
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.02, execute: poll)
            }
            poll()
            return
        }

        var firstImageAt: Double?
        var sharpAt: Double?
        var adoptedAt: Double?
        var partialSeen = false
        var phase = 0
        var openStall = 0.0
        var shotsDone = false
        var statusShot = false

        func shoot(_ name: String) {
            tracker.paused = true
            captureWindow(to: outDir + "/" + name, raw: true)
            tracker.paused = false
        }

        onFullListAdopted = { adoptedAt = since() }

        open(url: fileURL)
        let openCall = since()
        partialSeen = folder.isPartial
        log("open(url:) returned after \(ms(openCall)); partial=\(partialSeen ? 1 : 0) count=\(folder.count) current=\(folder.current?.url.lastPathComponent ?? "-")")
        if !partialSeen { adoptedAt = openCall }

        func finish() {
            // --stress <秒>：收尾前连翻页、隔几秒触发一次对盘，给外面 sample 采样用；顺带记下这段里主线程最长一圈
            if let secs = arg("--stress").flatMap(Double.init), secs > 0 {
                log("stress phase \(secs)s: arrows every 60ms, folderDidChange every 2s (pid \(getpid()))")
                tracker.reset()
                let end = CFAbsoluteTimeGetCurrent() + secs
                var n = 0
                func tick() {
                    if CFAbsoluteTimeGetCurrent() > end {
                        log("stress: longest main-thread stall \(ms(tracker.maxBusy)) at +\(ms(tracker.worstAt)); steps=\(n)")
                        check(tracker.maxBusy < 0.25, "stress stall < 250ms (\(ms(tracker.maxBusy)))")
                        print("BIGFOLDER summary failures=\(failures)"); fflush(stdout)
                        tracker.end(); NSApp.terminate(nil); return
                    }
                    n += 1
                    navigateForward(nil)
                    if n % 33 == 0 { folderDidChange() }
                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.06, execute: tick)
                }
                tick()
                return
            }
            tracker.end()
            print("BIGFOLDER summary failures=\(failures)")
            fflush(stdout)
            NSApp.terminate(nil)
        }

        func expectedNames() -> [String] {
            let names = (try? FileManager.default.contentsOfDirectory(atPath: dir.path)) ?? []
            return names.filter { !$0.hasPrefix(".") && FolderModel.isListable($0) }
                .sorted { $0.localizedStandardCompare($1) == .orderedAscending }
        }

        // 阶段 1：等首图
        func pollFirst() {
            let want = folder.current.flatMap { loader.cachedInfo(for: $0.url)?.pixelSize }
            if firstImageAt == nil, imageView.debugHasImage { firstImageAt = since() }
            if sharpAt == nil, imageView.debugHasImage, want != nil, imageView.pixelSize == want { sharpAt = since() }
            if firstImageAt != nil, !shotsDone {
                shotsDone = true
                openStall = tracker.maxBusy
                if folder.isPartial { partialSeen = true }
                shoot("before-adopt.png")
                log("first image on screen at \(ms(firstImageAt!)) (sharp at \(sharpAt.map(ms) ?? "n/a")); partial at that moment=\(folder.isPartial ? 1 : 0); count=\(folder.count)")
                log("longest main-thread stall until first image: \(ms(openStall)) at +\(ms(tracker.worstAt))")
            }
            if !statusShot, let st = debugListingStatus, imageView.debugHasImage {
                statusShot = true
                log("reading status over the photo at \(ms(since())): \(st)")
                shoot("status-over-photo.png")
            }
            if since() > 60 { check(false, "first image within 60s"); finish(); return }
            if firstImageAt == nil || adoptedAt == nil { DispatchQueue.main.asyncAfter(deadline: .now() + 0.01, execute: pollFirst); return }
            afterAdopt()
        }

        func afterAdopt() {
            let stallToAdopt = tracker.maxBusy
            log("full list adopted at \(ms(adoptedAt!)); final count=\(folder.count); longest main-thread stall from open to adoption: \(ms(stallToAdopt)) at +\(ms(tracker.worstAt))")
            check(firstImageAt! < 0.6, "first image within 0.6s (\(ms(firstImageAt!)))")
            check(stallToAdopt < 0.25, "main-thread stall during open and adoption < 250ms (\(ms(stallToAdopt)))")
            check(!folder.isPartial, "list no longer partial")
            check(folder.current?.url.standardizedFileURL == fileURL, "current URL unchanged after adoption (\(folder.current?.url.lastPathComponent ?? "-"))")
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.4) {
                shoot("after-adopt.png")
                self.bigFolderVerify(tracker: tracker, expectedNames: expectedNames, fileURL: fileURL, arg: arg, check: check, log: log, ms: ms, finish: finish)
            }
        }
        _ = phase
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.01, execute: pollFirst)
    }

    private func bigFolderVerify(tracker: StallTracker, expectedNames: @escaping () -> [String], fileURL: URL,
                                 arg: @escaping (String) -> String?, check: @escaping (Bool, String) -> Void,
                                 log: @escaping (String) -> Void, ms: @escaping (Double) -> String,
                                 finish: @escaping () -> Void) {
        let count = folder.count
        // 另一个线程按名字独立排出期望的顺序，和列表对照
        DispatchQueue.global(qos: .userInitiated).async {
            let names = expectedNames()
            DispatchQueue.main.async {
                check(names.count == count, "count matches directory (\(count) vs \(names.count))")
                let listed = self.folder.items.map { $0.url.lastPathComponent }
                check(listed == names, "list order equals independent localizedStandardCompare order")
                guard let pos = names.firstIndex(of: fileURL.lastPathComponent), names.count > 2 else {
                    log("too few files for neighbour check")
                    self.bigFolderSortAndSync(tracker: tracker, names: names, fileURL: fileURL, arg: arg, check: check, log: log, ms: ms, finish: finish)
                    return
                }
                tracker.reset()
                let nextName = names[(pos + 1) % names.count], prevName = names[(pos - 1 + names.count) % names.count]
                self.navigateForward(nil)
                check(self.folder.current?.url.lastPathComponent == nextName, "next lands on \(nextName) (got \(self.folder.current?.url.lastPathComponent ?? "-"))")
                self.navigateBackward(nil)
                check(self.folder.current?.url.lastPathComponent == fileURL.lastPathComponent, "back lands on \(fileURL.lastPathComponent)")
                self.navigateBackward(nil)
                check(self.folder.current?.url.lastPathComponent == prevName, "previous lands on \(prevName) (got \(self.folder.current?.url.lastPathComponent ?? "-"))")
                self.navigateForward(nil)
                log("longest main-thread stall over 4 arrow steps: \(ms(tracker.maxBusy))")
                check(tracker.maxBusy < 0.2, "arrow step stall < 200ms (\(ms(tracker.maxBusy)))")
                self.bigFolderSortAndSync(tracker: tracker, names: names, fileURL: fileURL, arg: arg, check: check, log: log, ms: ms, finish: finish)
            }
        }
    }

    private func bigFolderSortAndSync(tracker: StallTracker, names: [String], fileURL: URL,
                                      arg: @escaping (String) -> String?, check: @escaping (Bool, String) -> Void,
                                      log: @escaping (String) -> Void, ms: @escaping (Double) -> String,
                                      finish: @escaping () -> Void) {
        func syncStep() {
            guard arg("--sync-extra") != nil else { return tagStep() }
            // 往文件夹里放一张新照片（硬链接），对盘后应该按名字排进去、当前这张不动
            let dir = fileURL.deletingLastPathComponent()
            let extra = dir.appendingPathComponent("img_zzz_new.jpg")
            let cur = folder.current?.url
            let before = folder.count
            unlink(extra.path)
            check(link(fileURL.path, extra.path) == 0, "created extra file")
            tracker.reset()
            let t = CFAbsoluteTimeGetCurrent()
            folderDidChange()
            let call = CFAbsoluteTimeGetCurrent() - t
            log("folderDidChange() returned after \(ms(call))")
            func waitAdded(_ n: Int) {
                if folder.count == before + 1 || n > 2400 {
                    log("sync add visible after \(ms(CFAbsoluteTimeGetCurrent() - t))")
                    check(folder.count == before + 1, "extra file added (\(before) -> \(folder.count))")
                    check(folder.current?.url == cur, "current unchanged after sync")
                    check(folder.items.map(\.url.lastPathComponent).sorted(by: { $0.localizedStandardCompare($1) == .orderedAscending }) == folder.items.map(\.url.lastPathComponent) || folder.count > 50_000,
                          "extra file sorted into place")
                    log("longest main-thread stall during sync add: \(ms(tracker.maxBusy))")
                    check(tracker.maxBusy < 0.25, "sync add stall < 250ms (\(ms(tracker.maxBusy)))")
                    unlink(extra.path)
                    tracker.reset()
                    folderDidChange(removing: true)
                    func waitRemoved(_ m: Int) {
                        if folder.count == before || m > 2400 {
                            check(folder.count == before, "extra file removed again (\(folder.count))")
                            check(folder.current?.url == cur, "current unchanged after removal")
                            log("longest main-thread stall during sync remove: \(ms(tracker.maxBusy))")
                            check(tracker.maxBusy < 0.25, "sync remove stall < 250ms (\(ms(tracker.maxBusy)))")
                            tagStep()
                        } else { DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { waitRemoved(m + 1) } }
                    }
                    waitRemoved(0)
                } else { DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { waitAdded(n + 1) } }
            }
            waitAdded(0)
        }
        func tagStep() {
            guard let want = arg("--expect-marked").flatMap(Int.init) else { return finish() }
            func waitTags(_ n: Int) {
                if !folder.tagsPending || n > 400 {
                    check(!folder.tagsPending, "tags loaded")
                    let marked = folder.allItems.filter(\.marked).count
                    check(marked == want, "marked count after tag load = \(marked), want \(want)")
                    check(folder.setMarkedOnly(true), "marked-only filter accepted")
                    check(folder.count == want, "marked-only shows \(folder.count), want \(want)")
                    _ = folder.setMarkedOnly(false)
                    finish()
                } else { DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { waitTags(n + 1) } }
            }
            waitTags(0)
        }
        guard arg("--no-sort") == nil, folder.count > 1 else { return syncStep() }
        // 反向排序（张数多的走后台排序），当前这张不动，列表正好倒过来
        let cur = folder.current?.url
        tracker.reset()
        let t = CFAbsoluteTimeGetCurrent()
        var done = false
        onSortApplied = { done = true }
        FolderModel.followsFinder = false
        toggleSortReversed(nil)
        let call = CFAbsoluteTimeGetCurrent() - t
        log("toggleSortReversed() returned after \(ms(call))")
        func waitSort(_ n: Int) {
            let big = folder.count > Self.bigFolderCount
            if done || !big || n > 2400 {
                check(folder.current?.url == cur, "current unchanged after re-sort")
                check(folder.items.map(\.url.lastPathComponent) == names.reversed() || names.count > 100_000 && folder.items.first?.url.lastPathComponent == names.last,
                      "list reversed after sort toggle")
                log("longest main-thread stall during sort toggle: \(ms(tracker.maxBusy))")
                check(tracker.maxBusy < 0.25, "sort toggle stall < 250ms (\(ms(tracker.maxBusy)))")
                toggleSortReversed(nil)
                if big { onSortApplied = { syncStep() } } else { syncStep() }
            } else { DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) { waitSort(n + 1) } }
        }
        waitSort(0)
    }
}
