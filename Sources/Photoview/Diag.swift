import AppKit
import ImageIO

/// 诊断记录：平时只在内存里留最近几千行（什么都不写盘、不上传），用户在「帮助 › 导出诊断信息…」里点了才存成一个文本文件，
/// 由用户自己发给我们。用来查「在我这里复现不了、只在某块盘上出」的问题。
/// 不记文件名、文件夹名、卷名：照片只记后缀和大小，盘只记文件系统类型和属性
enum Diag {
    private static let lock = NSLock()
    private static var lines: [String] = []
    private static var head = 0
    private static let capacity = 6000
    private static var counters: [String: Int] = [:]
    private static let t0 = CFAbsoluteTimeGetCurrent()

    static func log(_ s: @autoclosure () -> String) {
        let line = String(format: "%9.3f %@ %@", CFAbsoluteTimeGetCurrent() - t0, Thread.isMainThread ? "M" : "b", s())
        lock.lock()
        if lines.count < capacity { lines.append(line) } else { lines[head] = line; head = (head + 1) % capacity }
        lock.unlock()
    }

    static func count(_ key: String, _ n: Int = 1) {
        lock.lock(); counters[key, default: 0] += n; lock.unlock()
    }

    /// 文件只记后缀和大小
    static func tag(_ url: URL) -> String {
        let ext = url.pathExtension.lowercased()
        let size = ExtDiskCache.shared.knownSize(for: url)
        return "[\(ext.isEmpty ? "-" : ext) \(size.map { String(format: "%.1fMB", Double($0) / 1_048_576) } ?? "?")]"
    }

    /// 这个路径所在的卷：文件系统类型和属性，不带名字
    static func volume(_ url: URL) -> String {
        var fs = statfs()
        let path = url.hasDirectoryPath ? url.path : url.deletingLastPathComponent().path
        let t = CFAbsoluteTimeGetCurrent()
        guard statfs(path, &fs) == 0 else { return "statfs failed errno=\(errno)" }
        let dt = CFAbsoluteTimeGetCurrent() - t
        let type = withUnsafePointer(to: &fs.f_fstypename) {
            $0.withMemoryRebound(to: CChar.self, capacity: Int(MFSTYPENAMELEN)) { String(cString: $0) }
        }
        let from = withUnsafePointer(to: &fs.f_mntfromname) {
            $0.withMemoryRebound(to: CChar.self, capacity: Int(MAXPATHLEN)) { String(cString: $0) }
        }
        // 设备名只留种类（disk4s1、//server 这类），不留共享名
        let dev = from.hasPrefix("/dev/") ? String(from.dropFirst(5)) : (from.hasPrefix("//") ? "network" : "other")
        let v = Volumes.cachedInfo(for: url)
        let gb = Double(fs.f_blocks) * Double(fs.f_bsize) / 1e9
        return String(format: "fs=%@ dev=%@ flags=0x%x ro=%d local=%d internal=%d removable=%d ejectable=%d size=%.0fGB blk=%d iosize=%d slow=%d skipTags=%d statfs=%.1fms",
                      type, dev, fs.f_flags, (fs.f_flags & UInt32(MNT_RDONLY)) != 0 ? 1 : 0,
                      v?.local == true ? 1 : 0, v?.internalDisk == true ? 1 : 0, v?.removable == true ? 1 : 0, v?.ejectable == true ? 1 : 0,
                      gb, fs.f_bsize, fs.f_iosize, Volumes.isSlowStorage(url) ? 1 : 0, Volumes.skipsFinderTags(for: url) ? 1 : 0, dt * 1000)
    }

    // MARK: 看门狗：主线程卡住、慢盘车道被占着不放，都记一笔

    private static var watchdog: DispatchSourceTimer?
    static func startWatchdog() {
        guard watchdog == nil else { return }
        let timer = DispatchSource.makeTimerSource(queue: DispatchQueue(label: "com.xmasdong.photoview.diag", qos: .utility))
        timer.schedule(deadline: .now() + 2, repeating: 2)
        var pingSent = 0.0, pingBack = true
        timer.setEventHandler {
            let now = CFAbsoluteTimeGetCurrent()
            if pingBack {
                pingBack = false; pingSent = now
                DispatchQueue.main.async {
                    let late = CFAbsoluteTimeGetCurrent() - pingSent
                    if late > 1 { Diag.log(String(format: "main thread was blocked %.1fs", late)) }
                    pingBack = true
                }
            } else if now - pingSent > 4 {
                Diag.log(String(format: "main thread still blocked after %.0fs", now - pingSent))
            }
            for l in SlowVolumeScheduler.shared.diagSnapshot() where l.busyFor > 3 || l.waiters > 0 && l.busyFor > 1 {
                Diag.log(String(format: "lane busy %.1fs holder=%@ waiters=%d (%@)", l.busyFor, l.holder, l.waiters, l.waiting))
            }
        }
        timer.resume()
        watchdog = timer
    }

    // MARK: 导出

    private static func sysctlString(_ name: String) -> String {
        var size = 0
        sysctlbyname(name, nil, &size, nil, 0)
        guard size > 0 else { return "?" }
        var buf = [CChar](repeating: 0, count: size)
        sysctlbyname(name, &buf, &size, nil, 0)
        return String(cString: buf)
    }

    /// 最多等 limit 秒；到时间还没跑完就写「超时」，导出不能被一个卡住的读盘拖死
    private static func timed(_ name: String, limit: Double = 10, _ work: @escaping () -> String) -> String {
        let done = DispatchSemaphore(value: 0)
        var result = ""
        let t = CFAbsoluteTimeGetCurrent()
        DispatchQueue.global(qos: .userInitiated).async { result = work(); done.signal() }
        if done.wait(timeout: .now() + limit) == .success {
            return String(format: "%@: %@ (%.0fms)", name, result, (CFAbsoluteTimeGetCurrent() - t) * 1000)
        }
        return String(format: "%@: TIMEOUT, still running after %.0fs", name, limit)
    }

    /// 当场把当前这张图读一遍、解一遍，分别走「直接读」和「排队读（软件平时走的路）」
    private static func probe(_ url: URL, neighbours: [URL], maxPixel: CGFloat) -> [String] {
        var out: [String] = []
        out.append(timed("stat current") {
            var st = stat()
            return stat(url.path, &st) == 0 ? "ok size=\(st.st_size)" : "FAILED errno=\(errno)"
        })
        out.append(timed("stat \(neighbours.count) neighbours") {
            var st = stat(); var bad = 0
            for u in neighbours where stat(u.path, &st) != 0 { bad += 1 }
            return "failed=\(bad)"
        })
        var data: Data?
        out.append(timed("direct open+read whole file", limit: 20) {
            let fd = open(url.path, O_RDONLY)
            guard fd >= 0 else { return "open FAILED errno=\(errno)" }
            defer { close(fd) }
            var st = stat()
            guard fstat(fd, &st) == 0 else { return "fstat FAILED errno=\(errno)" }
            let want = Int(min(st.st_size, 64 << 20))
            var d = Data(count: want)
            var got = 0, err: Int32 = 0
            d.withUnsafeMutableBytes { raw in
                while got < want {
                    let n = read(fd, raw.baseAddress! + got, min(1 << 20, want - got))
                    if n <= 0 { err = errno; break }
                    got += n
                }
            }
            d.count = got
            data = d
            let headHex = d.prefix(12).map { String(format: "%02x", $0) }.joined()
            return "size=\(st.st_size) read=\(got) errno=\(err) head=\(headHex)"
        })
        out.append(timed("zero scan of that read") {
            guard let data, !data.isEmpty else { return "no data" }
            var zeros = 0, firstNonZero = -1, zeroPages = 0, pages = 0
            data.withUnsafeBytes { (raw: UnsafeRawBufferPointer) in
                var i = 0
                while i < raw.count {
                    let end = min(i + 4096, raw.count); var pageZero = true
                    for j in i..<end { if raw[j] == 0 { zeros += 1 } else { pageZero = false; if firstNonZero < 0 { firstNonZero = j } } }
                    pages += 1; if pageZero { zeroPages += 1 }
                    i = end
                }
            }
            return "bytes=\(data.count) zeroBytes=\(zeros) firstNonZero=\(firstNonZero) zeroPages=\(zeroPages)/\(pages)"
        })
        out.append(timed("small read (32 bytes, new fd)") {
            let fd = open(url.path, O_RDONLY)
            guard fd >= 0 else { return "open FAILED errno=\(errno)" }
            defer { close(fd) }
            var b = [UInt8](repeating: 0xAA, count: 32)
            let n = read(fd, &b, 32)
            return "n=\(n) head=\(b.prefix(12).map { String(format: "%02x", $0) }.joined())"
        })
        out.append(timed("pread 16 bytes at 4096 and at middle") {
            let fd = open(url.path, O_RDONLY)
            guard fd >= 0 else { return "open FAILED errno=\(errno)" }
            defer { close(fd) }
            var st = stat(); _ = fstat(fd, &st)
            var r: [String] = []
            for off in [off_t(4096), st.st_size / 2] {
                var b = [UInt8](repeating: 0xAA, count: 16)
                let n = pread(fd, &b, 16, off)
                r.append("@\(off) n=\(n) \(b.map { String(format: "%02x", $0) }.joined())")
            }
            return r.joined(separator: "  ")
        })
        out.append(timed("uncached read (F_NOCACHE)", limit: 20) {
            var st = stat()
            guard stat(url.path, &st) == 0 else { return "stat FAILED" }
            let want = Int(min(st.st_size, 64 << 20))
            guard let r = DiskIO.readUncached(url.path, target: want) else { return "FAILED" }
            defer { free(r.ptr) }
            let b = r.ptr.assumingMemoryBound(to: UInt8.self)
            let head = (0..<min(12, r.count)).map { String(format: "%02x", b[$0]) }.joined()
            var zeroPages = 0, pages = 0, i = 0
            while i < r.count { let n = min(4096, r.count - i); if DiskIO.isAllZero(r.ptr + i, n) { zeroPages += 1 }; pages += 1; i += n }
            let d = Data(bytes: r.ptr, count: r.count)
            var dec = "nil"
            if let src = CGImageSourceCreateWithData(d as CFData, nil) {
                let opts: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: 512, kCGImageSourceShouldCacheImmediately: true]
                dec = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary).map { "\($0.width)x\($0.height)" } ?? "NIL"
            }
            return "read=\(r.count) head=\(head) zeroPages=\(zeroPages)/\(pages) decode=\(dec)"
        })
        out.append(timed("mmap head") {
            guard let d = try? Data(contentsOf: url, options: .alwaysMapped) else { return "FAILED" }
            return "count=\(d.count) head=\(d.prefix(12).map { String(format: "%02x", $0) }.joined())"
        })
        out.append(timed("ImageIO decode from memory") {
            guard let data, !data.isEmpty else { return "no data" }
            guard let src = CGImageSourceCreateWithData(data as CFData, nil) else { return "CGImageSourceCreateWithData nil" }
            let type = CGImageSourceGetType(src) as String? ?? "?"
            let status = CGImageSourceGetStatus(src).rawValue
            let props = CGImageSourceCopyPropertiesAtIndex(src, 0, nil) as? [String: Any]
            let w = props?["PixelWidth"] as? Int ?? 0, h = props?["PixelHeight"] as? Int ?? 0
            let opts: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceCreateThumbnailWithTransform: true,
                                         kCGImageSourceThumbnailMaxPixelSize: 1024, kCGImageSourceShouldCacheImmediately: true]
            let img = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary)
            return "type=\(type) status=\(status) pixels=\(w)x\(h) depth=\(props?["Depth"] ?? "?") model=\(props?["ColorModel"] ?? "?") thumb=\(img.map { "\($0.width)x\($0.height)" } ?? "NIL")"
        })
        out.append(timed("ImageIO decode by URL") {
            guard let src = CGImageSourceCreateWithURL(url as CFURL, nil) else { return "CGImageSourceCreateWithURL nil" }
            let opts: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: 512,
                                         kCGImageSourceShouldCacheImmediately: true]
            let img = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary)
            return "thumb=\(img.map { "\($0.width)x\($0.height)" } ?? "NIL")"
        })
        out.append(timed("app path: lane(interactive) + loader.preview", limit: 20) {
            let img = DiskIO.run(for: url, priority: .interactive) { ImageLoader.shared.preview(for: url, maxPixel: maxPixel) }
            return img.map { "ok \($0.width)x\($0.height)" } ?? "NIL"
        })
        out.append(timed("app path: lane(visible) + loader.thumb", limit: 20) {
            let img = DiskIO.run(for: url, priority: .visible) { ImageLoader.shared.thumb(for: url) }
            return img.map { "ok \($0.width)x\($0.height)" } ?? "NIL"
        })
        return out
    }

    /// state：窗口这边的现状（由 ViewerViewController 拼好）；current：当前这张；neighbours：前后几张
    static func export(state: [String], current: URL?, neighbours: [URL], maxPixel: CGFloat, done: @escaping (URL?) -> Void) {
        log("export requested")
        DispatchQueue.global(qos: .userInitiated).async {
            var out: [String] = []
            let info = Bundle.main.infoDictionary
            out.append("Flipic Lens diagnostics")
            out.append("app \(info?["CFBundleShortVersionString"] ?? "?") (\(info?["CFBundleVersion"] ?? "?"))  macOS \(ProcessInfo.processInfo.operatingSystemVersionString)")
            out.append("mac \(sysctlString("hw.model"))  cpu \(sysctlString("machdep.cpu.brand_string"))  cores \(ProcessInfo.processInfo.activeProcessorCount)  ram \(ProcessInfo.processInfo.physicalMemory >> 30)GB")
            out.append("uptime of this run \(Int(CFAbsoluteTimeGetCurrent() - t0))s")
            out.append("")
            out.append("== window state")
            out += state
            out.append("")
            out.append("== lanes right now")
            let lanes = SlowVolumeScheduler.shared.diagSnapshot()
            if lanes.isEmpty { out.append("(none)") }
            for l in lanes { out.append(String(format: "busy=%d for %.1fs holder=%@ waiters=%d (%@)", l.busy ? 1 : 0, l.busyFor, l.holder, l.waiters, l.waiting)) }
            out.append(ReadStats.summary)
            if let current {
                out.append("")
                out.append("== live probe of the current photo \(tag(current))")
                out += probe(current, neighbours: neighbours, maxPixel: maxPixel)
                out.append("lanes after probe: " + SlowVolumeScheduler.shared.diagSnapshot().map { String(format: "busy=%d %.1fs holder=%@ waiters=%d", $0.busy ? 1 : 0, $0.busyFor, $0.holder, $0.waiters) }.joined(separator: " | "))
            }
            out.append("")
            out.append("== counters")
            lock.lock()
            let cs = counters.sorted { $0.key < $1.key }
            let recent = Array(lines[head...] + lines[..<head])
            lock.unlock()
            out += cs.map { "\($0.key) = \($0.value)" }
            out.append("")
            out.append("== recent events (seconds since launch, M = main thread)")
            out += recent
            // 各线程此刻停在哪：系统自带的 sample 采 3 秒
            out.append("")
            out.append("== sample")
            let tmp = FileManager.default.temporaryDirectory.appendingPathComponent("flipic-sample-\(getpid()).txt")
            let p = Process()
            p.executableURL = URL(fileURLWithPath: "/usr/bin/sample")
            p.arguments = ["\(getpid())", "3", "-file", tmp.path]
            p.standardOutput = FileHandle.nullDevice
            p.standardError = FileHandle.nullDevice
            if (try? p.run()) != nil {
                let deadline = Date().addingTimeInterval(25)
                while p.isRunning, Date() < deadline { Thread.sleep(forTimeInterval: 0.2) }
                if p.isRunning { p.terminate(); out.append("(sample timed out)") }
                if var text = try? String(contentsOf: tmp, encoding: .utf8) {
                    // 采样里会带安装路径，把用户名抹掉
                    text = text.replacingOccurrences(of: NSHomeDirectory(), with: "~")
                    out.append(text)
                }
                try? FileManager.default.removeItem(at: tmp)
            } else {
                out.append("(could not run sample)")
            }
            let f = DateFormatter()
            f.dateFormat = "yyyyMMdd-HHmmss"
            let name = "Flipic-diagnostics-\(f.string(from: Date())).txt"
            // 自测时存到指定文件夹，不往桌面放
            let override = ProcessInfo.processInfo.environment["FLIPIC_DIAG_DIR"].map { URL(fileURLWithPath: $0, isDirectory: true) }
            let dirs = [override, FileManager.default.urls(for: .desktopDirectory, in: .userDomainMask).first,
                        FileManager.default.urls(for: .downloadsDirectory, in: .userDomainMask).first,
                        FileManager.default.temporaryDirectory].compactMap { $0 }
            var saved: URL?
            for d in dirs {
                let u = d.appendingPathComponent(name)
                if (try? out.joined(separator: "\n").write(to: u, atomically: true, encoding: .utf8)) != nil { saved = u; break }
            }
            DispatchQueue.main.async { done(saved) }
        }
    }
}
