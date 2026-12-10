import Foundation

/// 文件所在的卷（磁盘、存储卡、磁盘映像）的信息：只读吗、可移除吗、什么文件系统、卷标识。
/// 批量转换用它决定默认输出位置，挑片标记用它判断要不要往卡里写（见 CardMarks.swift）
struct VolumeInfo {
    var root: URL
    var name: String
    var uuid: String?
    var capacity: Int64
    var readOnly: Bool
    var removable: Bool
    var ejectable: Bool
    var internalDisk: Bool
    var local: Bool
    /// statfs 的文件系统名：apfs、hfs、msdos、exfat、smbfs…
    var fsType: String

    /// 跨挂载点稳定的卷标识：有 UUID 用 UUID；FAT 卡常常没有，退回「卷名 + 容量」
    var key: String {
        if let uuid, !uuid.isEmpty { return "uuid:" + uuid }
        return "name:\(name)|\(capacity)"
    }
}

enum Volumes {
    static func info(for url: URL) -> VolumeInfo? {
        let path = url.cleanFileURL.path
        var fs = statfs()
        guard statfs(path, &fs) == 0 else { return nil }
        let root = withUnsafePointer(to: &fs.f_mntonname) {
            $0.withMemoryRebound(to: CChar.self, capacity: Int(MAXPATHLEN)) { String(cString: $0) }
        }
        let fsType = withUnsafePointer(to: &fs.f_fstypename) {
            $0.withMemoryRebound(to: CChar.self, capacity: Int(MFSTYPENAMELEN)) { String(cString: $0) }
        }
        let rootURL = URL(fileURLWithPath: root)
        // 卷信息向文件夹本身要（对这个卷上的任何路径都一样）：沙盒版只放行用户授权过的文件夹，不一定能直接读卷根
        var probe = url.cleanFileURL
        while !FileManager.default.fileExists(atPath: probe.path), probe.path != "/" { probe.deleteLastPathComponent() }
        let keys: Set<URLResourceKey> = [.volumeIsReadOnlyKey, .volumeIsRemovableKey, .volumeIsEjectableKey,
                                         .volumeIsInternalKey, .volumeIsLocalKey, .volumeUUIDStringKey,
                                         .volumeNameKey, .volumeTotalCapacityKey]
        let v = try? probe.resourceValues(forKeys: keys)
        // 只读还要看 statfs：挂载标志比资源键更直接
        let ro = (v?.volumeIsReadOnly ?? false) || (fs.f_flags & UInt32(MNT_RDONLY)) != 0
        return VolumeInfo(root: rootURL, name: v?.volumeName ?? rootURL.lastPathComponent,
                          uuid: v?.volumeUUIDString, capacity: Int64(v?.volumeTotalCapacity ?? 0),
                          readOnly: ro, removable: v?.volumeIsRemovable ?? false,
                          ejectable: v?.volumeIsEjectable ?? false,
                          internalDisk: v?.volumeIsInternal ?? true, local: v?.volumeIsLocal ?? true,
                          fsType: fsType)
    }

    /// 这个卷上不该往文件里写挑片标记（访达标签）：
    /// 1. 只读的卷（锁了写保护的卡、只读挂载的磁盘映像、光盘、NTFS）——写不进去；
    /// 2. FAT / exFAT（相机存储卡几乎都是这两种）——它们没有原生的扩展属性，系统用旁边的 `._文件名` 文件（AppleDouble）模拟，
    ///    每打一个标记卡里就多一个 4 KB 的隐藏文件，相机里、Windows 上都看得见。
    /// 不看「是不是可移除」：用 APFS / HFS+ 格式化的外接固态硬盘是工作盘，访达标签写得很好，照旧写；
    /// 反过来，一块 exFAT 的外接盘也会留 `._` 文件，不管它是不是可移除，所以按文件系统判断。
    /// 网络卷（smb / nfs）这一版不动，仍是原来的做法
    static func keepsMarksOffVolume(_ i: VolumeInfo) -> Bool {
        i.readOnly || ["msdos", "exfat"].contains(i.fsType.lowercased())
    }

    /// exFAT / FAT / NTFS / 网络卷等没有原生扩展属性的卷：列目录时绝不请求 .tagNamesKey，
    /// 避免在 macOS 用户态 ExFAT 驱动上触发成千上万次 AppleDouble (._*) 目录查找与机械盘寻道
    /// 列照片文件夹时怎么跳过隐藏文件。系统的 .skipsHiddenFiles 在 exFAT、FAT、NTFS、网络卷上会对每个文件
    /// 再单独查一次属性，而这些文件系统按名字找文件要把目录从头扫一遍：5 万张要 100 多秒，十几万张几十分钟。
    /// 这些卷上改成不带这个选项、自己按文件名开头的点过滤（它们本来也没有 APFS 那种隐藏标志）
    static func hiddenSkipOptions(for folder: URL) -> (options: FileManager.DirectoryEnumerationOptions, filterDotNames: Bool) {
        skipsFinderTags(for: folder) ? ([], true) : ([.skipsHiddenFiles], false)
    }

    /// contentsOfDirectory 的替身：跳过隐藏文件，但不踩上面那个坑
    static func visibleContents(of folder: URL, keys: [URLResourceKey]?) throws -> [URL] {
        let h = hiddenSkipOptions(for: folder)
        let all = try FileManager.default.contentsOfDirectory(at: folder, includingPropertiesForKeys: keys, options: h.options)
        return h.filterDotNames ? all.filter { !$0.lastPathComponent.hasPrefix(".") } : all
    }

    static func skipsFinderTags(for url: URL) -> Bool {
        guard let vol = cachedInfo(for: url) else { return false }
        let fs = vol.fsType.lowercased()
        return keepsMarksOffVolume(vol) || !vol.local || (!vol.internalDisk && fs != "apfs" && fs != "hfs")
    }

    /// 按卷缓存的完整卷信息，任何线程都能调；给 isSlowStorage 和 ExtDiskCache 共用。
    /// 看一张图要问十几次「这个文件在哪块盘上」，所以绝不能拿文件自己的路径去问系统：exFAT、FAT、NTFS 上
    /// 按名字找一个文件要把目录从头扫一遍，十几万张的文件夹里一次就是零点几秒，一张图光问这个就要好几秒。
    /// 改成问它所在的文件夹，并按文件夹路径记几秒（盘被推出、同一路径换了一块盘，几秒后就能看出来）
    static func cachedInfo(for url: URL) -> VolumeInfo? {
        let path = url.cleanFileURL.path
        let dir = probeDirectory(path: path, isDirectory: url.hasDirectoryPath)
        let now = CFAbsoluteTimeGetCurrent()
        slowLock.lock()
        if let hit = dirCache[dir], now - hit.at < dirCacheTTL { slowLock.unlock(); return hit.info }
        slowLock.unlock()
        var fs = statfs()
        var probe = dir
        if statfs(dir, &fs) != 0 {
            probe = path
            guard statfs(path, &fs) == 0 else { return nil }
        }
        let root = withUnsafePointer(to: &fs.f_mntonname) {
            $0.withMemoryRebound(to: CChar.self, capacity: Int(MAXPATHLEN)) { String(cString: $0) }
        }
        let key = "\(root)|\(fs.f_fsid.val.0)|\(fs.f_fsid.val.1)"
        slowLock.lock()
        var found = infoCache[key]
        slowLock.unlock()
        if found == nil {
            found = info(for: probe == dir ? URL(fileURLWithPath: dir, isDirectory: true) : url)
            guard let built = found else { return nil }
            slowLock.lock(); infoCache[key] = built; slowLock.unlock()
        }
        slowLock.lock()
        if dirCache.count > 512 { dirCache.removeAll(keepingCapacity: true) }
        dirCache[dir] = (found, now)
        slowLock.unlock()
        debugVolumeProbes += 1
        return found
    }

    /// 拿哪个路径去问卷信息：文件问它所在的文件夹；文件夹、没有扩展名的、本身就是挂载点的问它自己
    private static func probeDirectory(path: String, isDirectory: Bool) -> String {
        if isDirectory || path == "/" { return path }
        let ns = path as NSString
        if ns.pathExtension.isEmpty || mountPoints().contains(path) { return path }
        return ns.deletingLastPathComponent
    }

    /// 当前所有挂载点（一次 getfsstat，不碰任何一块盘），记 2 秒
    private static func mountPoints() -> Set<String> {
        let now = CFAbsoluteTimeGetCurrent()
        slowLock.lock()
        if now - mountsAt < 2 { let m = mounts; slowLock.unlock(); return m }
        slowLock.unlock()
        var set = Set<String>()
        let n = getfsstat(nil, 0, MNT_NOWAIT)
        if n > 0 {
            var buf = Array<Darwin.statfs>(repeating: Darwin.statfs(), count: Int(n))
            let got = getfsstat(&buf, Int32(MemoryLayout<Darwin.statfs>.stride * buf.count), MNT_NOWAIT)
            for i in 0..<max(0, Int(got)) {
                set.insert(withUnsafePointer(to: &buf[i].f_mntonname) {
                    $0.withMemoryRebound(to: CChar.self, capacity: Int(MAXPATHLEN)) { String(cString: $0) }
                })
            }
        }
        slowLock.lock(); mounts = set; mountsAt = now; slowLock.unlock()
        return set
    }

    private static let dirCacheTTL: CFAbsoluteTime = 5
    private static var dirCache: [String: (info: VolumeInfo?, at: CFAbsoluteTime)] = [:]
    private static var mounts = Set<String>()
    private static var mountsAt: CFAbsoluteTime = 0
    /// 自测用：真的去问了系统多少次（应该只跟文件夹个数有关，跟照片张数无关）
    nonisolated(unsafe) static var debugVolumeProbes = 0

    /// 慢存储：外接盘（USB 机械硬盘、读卡器）、可移除 / 可推出的盘、网络卷。
    /// 这些盘随机读贵（机械盘每次寻道约 10ms，USB 带宽也小），后台分析要少开几路、按目录顺序读。
    /// 环境变量 FLIPIC_SLOW_STORAGE=1 / 0 或测试钩子 debugForceSlow 可强制覆盖
    static var debugForceSlow: Bool?
    static func isSlowStorage(_ url: URL) -> Bool {
        if let forced = debugForceSlow ?? slowOverride { return forced }
        return cachedInfo(for: url).map { !$0.internalDisk || $0.removable || $0.ejectable || !$0.local } ?? false
    }

    private static let slowOverride: Bool? = {
        switch ProcessInfo.processInfo.environment["FLIPIC_SLOW_STORAGE"] {
        case "1": return true
        case "0": return false
        default: return nil
        }
    }()
    private static let slowLock = NSLock()
    private static var infoCache: [String: VolumeInfo] = [:]

    /// 只读，或者是可移除 / 可推出的盘：批量转换默认不往这里写
    static func isReadOnlyOrRemovable(_ url: URL) -> Bool {
        guard let i = info(for: url) else { return false }
        return i.readOnly || i.removable || i.ejectable
    }
}

/// 批量读文件与慢盘单车道 I/O 调度器：
/// - 内置盘（APFS SSD）照旧多核并发拉满；
/// - 外接慢盘 / ExFAT 机械盘 / 网络卷按卷严格单车道顺序读（每块盘同时最多 1 个读盘任务，绝不让多线程抢磁头），
///   按优先级排程：当前正在看的大图（interactive）永远插队最先执行 > 可见缩略图（visible）> 顺序预读（prefetch）> 后台星级/EXIF/清理（background）。
enum DiskIO {
    enum Priority: Int, Comparable {
        case background = 0
        case prefetch = 1
        case visible = 2
        case interactive = 3
        static func < (lhs: Priority, rhs: Priority) -> Bool { lhs.rawValue < rhs.rawValue }
    }

    static func width(for url: URL?) -> Int {
        guard let url, Volumes.isSlowStorage(url) else { return 0 }
        // 机械盘只要超过 1 路并发就会来回抢磁头，吞吐从 120 MB/s 掉到 5–10 MB/s；严格单路顺序读最快
        return 1
    }

    /// width <= 0 或不小于 n：和 concurrentPerform(iterations: n) 一样；否则 width 路，每路一段连续的下标
    static func forEach(_ n: Int, width: Int, _ body: (Int) -> Void) {
        guard n > 0 else { return }
        guard width > 0, width < n else { DispatchQueue.concurrentPerform(iterations: n, execute: body); return }
        if width == 1 {
            for i in 0..<n { body(i) }
            return
        }
        let per = (n + width - 1) / width
        DispatchQueue.concurrentPerform(iterations: width) { lane in
            for i in lane * per..<min(n, (lane + 1) * per) { body(i) }
        }
    }

    /// 按 urls 里第一个文件所在的卷决定并发
    static func forEach(_ urls: [URL], _ body: (Int) -> Void) {
        forEach(urls.count, width: width(for: urls.first), body)
    }

    /// 按卷串行执行一段慢盘 I/O（支持优先级插队与取消跳过）；内置快盘直接原地执行不排队
    @discardableResult
    static func run<T>(for url: URL, priority: Priority, isCancelled: (() -> Bool)? = nil, _ work: () -> T?) -> T? {
        if isCancelled?() == true { return nil }
        guard Volumes.isSlowStorage(url) else { return work() }
        let key = Volumes.cachedInfo(for: url)?.key ?? "slow-default"
        // 自测钩子：每次占着车道读盘多花这么久，在内置 SSD 上模拟机械盘（默认 0，正常使用不走这里）
        if debugLaneDelay > 0 {
            let delay = debugLaneDelay
            return SlowVolumeScheduler.shared.perform(volumeKey: key, priority: priority, estimate: readEstimate(url),
                                                      isCancelled: isCancelled) { Thread.sleep(forTimeInterval: delay); return work() }
        }
        return SlowVolumeScheduler.shared.perform(volumeKey: key, priority: priority, estimate: readEstimate(url),
                                                  isCancelled: isCancelled, work)
    }

    /// 仅自测用：慢盘车道里每次读盘额外停留的秒数
    static var debugLaneDelay: TimeInterval = 0

    /// 这个文件打算读进内存多少字节（给内存预算排队用）：只用目录枚举时登记的大小，不碰外接盘。
    /// RAW 只读前缀，超过整读上限的大文件走 ImageIO 按需读，不占内存预算
    private static func readEstimate(_ url: URL) -> Int {
        guard let size = ExtDiskCache.shared.knownSize(for: url), size > 0 else { return 0 }
        if Video.isVideo(url) { return 0 }
        if CleanupUnit.isRaw(url) { return Int(min(size, Int64(fastRawPrefix))) }
        return size < Int64(wholeFileLimit) ? Int(size) : 0
    }

    /// 整个读进内存再解码的文件大小上限（再大的交给 ImageIO 按需读）
    static let wholeFileLimit = 64 << 20
    private static let fastRawPrefix = 4 << 20
    /// 读进内存的文件达到这个大小，读完立刻把磁盘让给下一个任务，解码在车道外并发做
    static let yieldAfterBytes = 8 << 20

    /// 开启内核顺序预读（F_RDAHEAD）并以大块（1 MB）一次性顺序读入内存，
    /// 绕开 macOS 用户态 ExFAT 上 ImageIO 几十次 4KB–64KB 碎片小读的 IPC 往返惩罚。
    ///
    /// 在慢盘车道（DiskIO.run）里调用时：读完 ≥ yieldAfterBytes 的整文件就立刻释放车道，
    /// 解码在车道之外进行，磁头马上去读下一个文件，读和解码重叠。读进内存的字节计入 ReadBudget（Data 释放时归还）；
    /// 同一个文件刚被另一个任务读进内存、还没释放时直接共享那份内存，不再读第二遍盘
    static func readFileData(_ url: URL, maxBytes: Int? = nil) -> Data? {
        let lease = SlowVolumeScheduler.currentLease
        if let lease, !lease.held { SlowVolumeScheduler.shared.reacquire(lease) }
        let tOpen = CFAbsoluteTimeGetCurrent()
        let fd = Darwin.open(url.path, O_RDONLY)
        guard fd >= 0 else { Diag.log("read: open FAILED errno=\(errno) \(Diag.tag(url))"); Diag.count("read.openFailed"); return nil }
        defer { Darwin.close(fd) }
        _ = Darwin.fcntl(fd, F_RDAHEAD, 1)
        var st = stat()
        guard Darwin.fstat(fd, &st) == 0, st.st_size > 0 else { Diag.log("read: fstat failed or empty file size=\(st.st_size) errno=\(errno) \(Diag.tag(url))"); Diag.count("read.empty"); return nil }
        let openCost = CFAbsoluteTimeGetCurrent() - tOpen
        if openCost > 0.3 { Diag.log(String(format: "read: open+fstat took %.2fs %@", openCost, Diag.tag(url))) }
        ReadStats.addOpen(CFAbsoluteTimeGetCurrent() - tOpen, sinceAcquire: lease.map { tOpen - $0.acquiredAt })
        let fileSize = Int(st.st_size)
        let target = maxBytes.map { min($0, fileSize) } ?? fileSize
        guard target > 0 else { return nil }
        let whole = target == fileSize
        let shareKey = whole ? "\(url.cleanFileURL.path)|\(fileSize)|\(st.st_mtimespec.tv_sec).\(st.st_mtimespec.tv_nsec)" : nil
        if let shareKey, let blob = ReadBlob.lookup(shareKey) {
            ReadBlob.debugShared += 1
            if let lease, lease.held, blob.count >= yieldAfterBytes { SlowVolumeScheduler.shared.yield(lease) }
            return blob.data
        }
        guard var buf = malloc(target) else { return nil }
        var offset = 0
        let readStart = CFAbsoluteTimeGetCurrent()
        defer {
            let dt = CFAbsoluteTimeGetCurrent() - readStart
            ReadStats.add(bytes: offset, secs: dt)
            lease?.readSecs += dt
        }
        while offset < target {
            let want = min(1 << 20, target - offset)
            let n = Darwin.read(fd, buf + offset, want)
            if n <= 0 {
                Diag.log("read: read() returned \(n) errno=\(errno) at \(offset)/\(target) \(Diag.tag(url))"); Diag.count("read.short")
                break
            }
            offset += n
        }
        let readCost = CFAbsoluteTimeGetCurrent() - readStart
        Diag.count("read.files"); Diag.count("read.bytesKB", offset >> 10)
        if readCost > 0.5 { Diag.log(String(format: "read: %.1fMB took %.2fs %@", Double(offset) / 1_048_576, readCost, Diag.tag(url))) }
        guard offset > 0 else { free(buf); return nil }
        // 有的系统在个别外接盘上，普通读取会成功返回、内容却全是 0（文件本身完好，绕过系统缓存再读就正常）。
        // 开头一整段都是 0 的照片不存在，遇到就换不经缓存的方式重读一遍。
        if offset >= 512, isAllZero(buf, min(offset, 4096)) {
            Diag.count("read.zeroHead")
            if let alt = readUncached(url.path, target: target), !isAllZero(alt.ptr, min(alt.count, 4096)) {
                Diag.count("read.zeroHead.recovered")
                Diag.log("read: zero head, uncached re-read ok \(Diag.tag(url))")
                free(buf); buf = alt.ptr; offset = alt.count
            } else {
                Diag.log("read: zero head, uncached re-read did not help \(Diag.tag(url))")
            }
        }
        if ReadStats.trace, offset >= yieldAfterBytes { ReadStats.traceLong("whole-read " + url.lastPathComponent, 99, lease?.priority ?? .background) }
        // 预留的额度换成实际读进来的字节
        if let lease, lease.reserved > 0 { ReadBudget.shared.release(lease.reserved); lease.reserved = 0 }
        let blob = ReadBlob(ptr: buf, count: offset, shareKey: offset == fileSize ? shareKey : nil)
        if let lease, lease.held, offset >= yieldAfterBytes { SlowVolumeScheduler.shared.yield(lease) }
        return blob.data
    }

    static func isAllZero(_ p: UnsafeRawPointer, _ n: Int) -> Bool {
        let b = p.assumingMemoryBound(to: UInt8.self)
        for i in 0..<n where b[i] != 0 { return false }
        return true
    }

    /// 不经系统缓存读文件开头 target 字节（F_NOCACHE，页对齐缓冲）。返回的指针用 free 释放。
    static func readUncached(_ path: String, target: Int) -> (ptr: UnsafeMutableRawPointer, count: Int)? {
        guard target > 0 else { return nil }
        let fd = Darwin.open(path, O_RDONLY)
        guard fd >= 0 else { return nil }
        defer { Darwin.close(fd) }
        _ = Darwin.fcntl(fd, F_NOCACHE, 1)
        _ = Darwin.fcntl(fd, F_RDAHEAD, 0)
        let cap = (target + 16383) & ~16383
        var p: UnsafeMutableRawPointer?
        guard posix_memalign(&p, 16384, cap) == 0, let buf = p else { return nil }
        var got = 0
        while got < target {
            let n = Darwin.read(fd, buf + got, min(1 << 20, cap - got))
            if n <= 0 { break }
            got += n
        }
        got = min(got, target)
        guard got > 0 else { free(buf); return nil }
        return (buf, got)
    }

    /// 从指定偏移量起大块顺序读最多 maxBytes（RAW 内嵌 JPEG 在 4 MB 之后时使用）
    static func readFileSlice(_ url: URL, offset: Int, maxBytes: Int) -> Data? {
        guard offset >= 0, maxBytes > 0 else { return nil }
        if let lease = SlowVolumeScheduler.currentLease, !lease.held { SlowVolumeScheduler.shared.reacquire(lease) }
        let fd = Darwin.open(url.path, O_RDONLY)
        guard fd >= 0 else { return nil }
        defer { Darwin.close(fd) }
        _ = Darwin.fcntl(fd, F_RDAHEAD, 1)
        var st = stat()
        guard Darwin.fstat(fd, &st) == 0 else { return nil }
        let fileSize = Int(st.st_size)
        guard offset < fileSize else { return nil }
        let target = min(maxBytes, fileSize - offset)
        var data = Data(count: target)
        let got = data.withUnsafeMutableBytes { raw -> Int in
            guard let base = raw.baseAddress else { return 0 }
            var done = 0
            while done < target {
                let want = min(1 << 20, target - done)
                let n = Darwin.pread(fd, base + done, want, off_t(offset + done))
                if n <= 0 { break }
                done += n
            }
            return done
        }
        guard got > 0 else { return nil }
        if got < target { data.count = got }
        return data
    }

    /// 测试统计：慢盘调度器峰值并发数（应始终 ≤ 1）与调度总次数
    static var debugSlowMaxConcurrent: Int { SlowVolumeScheduler.shared.debugMaxConcurrent }
    static var debugSlowScheduled: Int { SlowVolumeScheduler.shared.debugTotalScheduled }
    static func debugResetSlowStats() { SlowVolumeScheduler.shared.debugResetStats(); ReadBudget.shared.debugResetPeak(); ReadBlob.debugShared = 0; ReadStats.reset() }
    /// 当前线程正握着慢盘车道（这时不该在里面睡着等别的东西）
    static var holdsLane: Bool { SlowVolumeScheduler.currentLease?.held == true }

    /// 测试统计：读进内存的字节数峰值（含排队预留）、共享同一份内存省下的读盘次数、预算排队等待次数
    static var debugReadBudgetPeak: Int { ReadBudget.shared.peak }
    static var debugReadShared: Int { ReadBlob.debugShared }
    static var debugReadBudgetWaits: Int { ReadBudget.shared.waits }
    static var debugLaneYields: Int { SlowVolumeScheduler.shared.debugYields }
}

/// 测试统计：读盘循环本身的吞吐（只算 read() 循环里的时间，不含排队和解码）
enum ReadStats {
    private static let lock = NSLock()
    private static var bytes = 0
    private static var secs = 0.0
    static func add(bytes b: Int, secs s: Double) { lock.lock(); bytes += b; secs += s; lock.unlock() }
    static var decodeSecs = 0.0
    static var decodeCalls = 0
    static var laneBusySecs = 0.0
    static func addDecode(_ s: Double) { lock.lock(); decodeSecs += s; decodeCalls += 1; lock.unlock() }
    static func addLaneBusy(_ s: Double) { lock.lock(); laneBusySecs += s; lock.unlock() }
    static var preYieldSecs = 0.0, preYieldN = 0, noYieldSecs = 0.0, noYieldN = 0
    static let trace = ProcessInfo.processInfo.environment["FLIPIC_LANE_TRACE"] == "1"
    static func traceLong(_ what: String, _ secs: Double, _ pri: DiskIO.Priority) {
        guard trace, secs > 0.25 else { return }
        let frames = Thread.callStackSymbols.filter { $0.contains("Flipic") }.prefix(9).map { line -> String in
            let parts = line.split(separator: " ", omittingEmptySubsequences: true)
            return parts.dropFirst(3).prefix(4).joined(separator: " ")
        }
        print("LANETRACE \(what) \(String(format: "%.2f", secs))s pri=\(pri) :: " + frames.joined(separator: " <- "))
    }
    static var openSecs = 0.0, openN = 0, beforeOpenSecs = 0.0
    static func addOpen(_ s: Double, sinceAcquire: Double?) { lock.lock(); openSecs += s; openN += 1; beforeOpenSecs += sinceAcquire ?? 0; lock.unlock() }
    static func addPreYield(_ s: Double) { lock.lock(); preYieldSecs += s; preYieldN += 1; lock.unlock() }
    static func addNoYield(_ s: Double) { lock.lock(); noYieldSecs += s; noYieldN += 1; lock.unlock() }
    static func reset() { lock.lock(); bytes = 0; secs = 0; decodeSecs = 0; decodeCalls = 0; laneBusySecs = 0; preYieldSecs = 0; preYieldN = 0; openSecs = 0; openN = 0; beforeOpenSecs = 0; noYieldSecs = 0; noYieldN = 0; lock.unlock() }
    static var summary: String {
        lock.lock(); defer { lock.unlock() }
        return String(format: "readLoop bytes=%.0fMB time=%.1fs => %.0f MB/s while reading; laneBusy=%.1fs (preRead overhead before yield %.1fs over %d ops, held without yield %.1fs over %d ops); open+fstat total %.1fs over %d calls, lane-acquire-to-open %.1fs; imageio decode calls=%d total=%.1fs (avg %.2fs)",
                      Double(bytes) / 1_048_576, secs, secs > 0 ? Double(bytes) / 1_048_576 / secs : 0, laneBusySecs, preYieldSecs, preYieldN, noYieldSecs, noYieldN, openSecs, openN, beforeOpenSecs, decodeCalls, decodeSecs, decodeCalls > 0 ? decodeSecs / Double(decodeCalls) : 0)
    }
}

/// 慢盘上「读进内存、还没解码完」的字节预算。读（车道内）比解码快时，不让已读入内存的文件无限堆积：
/// 非 interactive 的任务在抢车道之前先到这里排队，已占用 + 它要读的超过上限就等（最多等几秒，等不到也放行，绝不死等）；
/// interactive（当前看的图）不排队。额度在 Data 释放（解码完）时归还
final class ReadBudget {
    static let shared = ReadBudget()
    static let capBytes = 160 << 20
    private let cond = NSCondition()
    private var inFlight = 0
    private(set) var peak = 0
    private(set) var waits = 0

    func debugResetPeak() { cond.lock(); peak = inFlight; waits = 0; cond.unlock() }

    /// 预留 estimate 字节；返回是否因为超额等过
    func admit(estimate: Int, wait: Bool, isCancelled: (() -> Bool)?) {
        cond.lock()
        if wait, estimate > 0 {
            let deadline = Date().addingTimeInterval(8)
            var counted = false
            while inFlight > 0, inFlight + estimate > Self.capBytes, Date() < deadline, isCancelled?() != true {
                if !counted { waits += 1; counted = true }
                _ = cond.wait(until: Date().addingTimeInterval(0.2))
            }
        }
        inFlight += estimate
        peak = max(peak, inFlight)
        cond.unlock()
    }

    func add(_ n: Int) {
        cond.lock(); inFlight += n; peak = max(peak, inFlight); cond.unlock()
    }

    func release(_ n: Int) {
        cond.lock(); inFlight -= n; cond.broadcast(); cond.unlock()
    }
}

/// 读进内存的一个文件（整个读）。Data 都指向它的内存，所有引用释放后才归还预算；
/// 同一个文件在它还活着时被再次要求整读，直接共享这份内存
final class ReadBlob {
    let ptr: UnsafeMutableRawPointer
    let count: Int
    private let shareKey: String?
    static var debugShared = 0
    private static let lock = NSLock()
    private static var table: [String: WeakBlob] = [:]
    private final class WeakBlob { weak var blob: ReadBlob?; init(_ b: ReadBlob) { blob = b } }

    init(ptr: UnsafeMutableRawPointer, count: Int, shareKey: String?) {
        self.ptr = ptr
        self.count = count
        self.shareKey = shareKey
        ReadBudget.shared.add(count)
        if let shareKey {
            Self.lock.lock()
            if Self.table.count > 64 { Self.table = Self.table.filter { $0.value.blob != nil } }
            Self.table[shareKey] = WeakBlob(self)
            Self.lock.unlock()
        }
    }

    deinit {
        free(ptr)
        ReadBudget.shared.release(count)
    }

    static func lookup(_ key: String) -> ReadBlob? {
        lock.lock(); defer { lock.unlock() }
        return table[key]?.blob
    }

    /// 零拷贝的 Data；Data 活着 blob 就活着
    var data: Data {
        Data(bytesNoCopy: ptr, count: count, deallocator: .custom { [self] _, _ in withExtendedLifetime(self) {} })
    }
}

/// 一个线程当前持有（或刚让出）的慢盘车道
final class LaneLease {
    let volumeKey: String
    let priority: DiskIO.Priority
    var held = true
    var reserved: Int
    var acquiredAt = CFAbsoluteTimeGetCurrent()
    var readSecs = 0.0
    init(volumeKey: String, priority: DiskIO.Priority, reserved: Int) {
        self.volumeKey = volumeKey; self.priority = priority; self.reserved = reserved
    }
}

/// 按卷维护的优先级单车道门控：同卷任意时刻最多 1 个线程真正碰磁盘，
/// 高优先级任务（当前看图 / 缩放）永远插在后台任务（星级 / EXIF / 清理 / 离屏预热）之前拿到磁头。
/// 任务可以在读完大文件后让出车道（yield），自己接着解码，下一个任务立刻开始读下一个文件
final class SlowVolumeScheduler {
    static let shared = SlowVolumeScheduler()

    private static let leaseKey = "flipic.lane.lease"
    static var currentLease: LaneLease? {
        get { Thread.current.threadDictionary[leaseKey] as? LaneLease }
        set {
            if let newValue { Thread.current.threadDictionary[leaseKey] = newValue }
            else { Thread.current.threadDictionary.removeObject(forKey: leaseKey) }
        }
    }

    private final class Waiter {
        let priority: DiskIO.Priority
        let seq: UInt64
        let sem = DispatchSemaphore(value: 0)
        init(priority: DiskIO.Priority, seq: UInt64) { self.priority = priority; self.seq = seq }
    }

    private final class Lane {
        var busy = false
        var busySince = 0.0
        var holder: DiskIO.Priority?
        var waiters: [Waiter] = []
    }

    /// 诊断用：每条车道现在忙不忙、忙了多久、谁占着、几个在等
    func diagSnapshot() -> [(busy: Bool, busyFor: Double, holder: String, waiters: Int, waiting: String)] {
        lock.lock(); defer { lock.unlock() }
        let now = CFAbsoluteTimeGetCurrent()
        return lanes.values.map { l in
            var byPri: [String: Int] = [:]
            for w in l.waiters { byPri["\(w.priority)", default: 0] += 1 }
            return (l.busy, l.busy ? now - l.busySince : 0, l.holder.map { "\($0)" } ?? "-", l.waiters.count,
                    byPri.sorted { $0.key < $1.key }.map { "\($0.key):\($0.value)" }.joined(separator: " "))
        }
    }

    private let lock = NSLock()
    private var lanes: [String: Lane] = [:]
    private var nextSeq: UInt64 = 0
    private var activeCount = 0
    private(set) var debugMaxConcurrent = 0
    private(set) var debugTotalScheduled = 0
    private(set) var debugYields = 0

    func debugResetStats() {
        lock.lock()
        debugMaxConcurrent = 0
        debugTotalScheduled = 0
        debugYields = 0
        lock.unlock()
    }

    func perform<T>(volumeKey: String, priority: DiskIO.Priority, estimate: Int = 0, isCancelled: (() -> Bool)?, _ work: () -> T?) -> T? {
        if isCancelled?() == true { return nil }
        // 先在车道外排内存预算（不占磁头），再抢车道
        ReadBudget.shared.admit(estimate: estimate, wait: priority != .interactive, isCancelled: isCancelled)
        let lease = LaneLease(volumeKey: volumeKey, priority: priority, reserved: estimate)
        let previous = Self.currentLease
        acquire(volumeKey: volumeKey, priority: priority)
        lease.acquiredAt = CFAbsoluteTimeGetCurrent()
        Self.currentLease = lease
        defer {
            Self.currentLease = previous
            if lease.held {
                let held = CFAbsoluteTimeGetCurrent() - lease.acquiredAt
                ReadStats.addNoYield(held)
                ReadStats.traceLong("held-without-yield", held, priority)
                if held > 0.5 { Diag.log(String(format: "lane held %.2fs pri=%@ (read %.2fs)", held, "\(priority)", lease.readSecs)) }
                releaseLane(volumeKey: volumeKey)
            }
            if lease.reserved > 0 { ReadBudget.shared.release(lease.reserved) }
        }
        if isCancelled?() == true { return nil }
        lock.lock()
        debugTotalScheduled += 1
        lock.unlock()
        return work()
    }

    /// 读完了，磁盘让给下一个等着的任务，本线程继续解码
    func yield(_ lease: LaneLease) {
        guard lease.held else { return }
        lease.held = false
        let pre = CFAbsoluteTimeGetCurrent() - lease.acquiredAt - lease.readSecs
        ReadStats.addPreYield(pre)
        ReadStats.traceLong("pre-read", pre, lease.priority)
        lock.lock(); debugYields += 1; lock.unlock()
        releaseLane(volumeKey: lease.volumeKey)
    }

    /// 让出过车道的任务又要读盘了：按原来的优先级重新排队
    func reacquire(_ lease: LaneLease) {
        guard !lease.held else { return }
        acquire(volumeKey: lease.volumeKey, priority: lease.priority)
        lease.held = true
        lease.acquiredAt = CFAbsoluteTimeGetCurrent()
        lease.readSecs = 0
    }

    private func acquire(volumeKey: String, priority: DiskIO.Priority) {
        let waiter: Waiter?
        lock.lock()
        let lane = lanes[volumeKey] ?? {
            let l = Lane()
            lanes[volumeKey] = l
            return l
        }()
        if !lane.busy {
            lane.busy = true
            waiter = nil
        } else {
            nextSeq &+= 1
            let w = Waiter(priority: priority, seq: nextSeq)
            lane.waiters.append(w)
            waiter = w
        }
        lock.unlock()
        let waitStart = CFAbsoluteTimeGetCurrent()
        if let waiter { waiter.sem.wait() }
        let waited = CFAbsoluteTimeGetCurrent() - waitStart
        if waited > 0.5 { Diag.log(String(format: "lane wait %.2fs pri=%@", waited, "\(priority)")) }
        Diag.count("lane.acquire.\(priority)")
        lock.lock()
        activeCount += 1
        if activeCount > debugMaxConcurrent { debugMaxConcurrent = activeCount }
        lanes[volumeKey]?.busySince = CFAbsoluteTimeGetCurrent()
        lanes[volumeKey]?.holder = priority
        lock.unlock()
    }

    private func releaseLane(volumeKey: String) {
        lock.lock()
        activeCount -= 1
        guard let lane = lanes[volumeKey] else { lock.unlock(); return }
        ReadStats.addLaneBusy(CFAbsoluteTimeGetCurrent() - lane.busySince)
        if lane.waiters.isEmpty {
            lane.busy = false
            lock.unlock()
            return
        }
        // 选出优先级最高的等待者；同为 interactive 时后到先服务（快速连翻优先最新那张），其余先进先出（保持目录顺序读）
        var bestIdx = 0
        for i in 1..<lane.waiters.count {
            let a = lane.waiters[i], b = lane.waiters[bestIdx]
            if a.priority != b.priority {
                if a.priority > b.priority { bestIdx = i }
            } else if a.priority == .interactive {
                if a.seq > b.seq { bestIdx = i }
            } else if a.seq < b.seq {
                bestIdx = i
            }
        }
        let next = lane.waiters.remove(at: bestIdx)
        lock.unlock()
        next.sem.signal()
    }
}

extension URL {
    /// standardizedFileURL 的替身：只整理路径字符串（去掉 . 和 ..、重复的斜杠），绝不碰磁盘。
    /// 系统那个在新版 macOS 上会顺手查一次文件在不在（faccessat）。exFAT、FAT、NTFS 上按名字找一个文件要把目录从头扫一遍，
    /// 十几万张的文件夹里给每张照片各调一次就是几个小时，期间攥着的锁把读图全堵死（用户那边一直黑屏就是这个）。
    /// 软件里所有拿 URL 当键、做比较的地方都用这个，两边口径一致
    var cleanFileURL: URL {
        guard isFileURL else { return self }
        let p = path
        if baseURL == nil, p.hasPrefix("/"), !p.contains("/./"), !p.contains("/../"), !p.contains("//"),
           !p.hasSuffix("/."), !p.hasSuffix("/..") { return self }
        var parts: [Substring] = []
        for c in absoluteURL.path.split(separator: "/", omittingEmptySubsequences: true) {
            if c == "." { continue }
            if c == ".." { if !parts.isEmpty { parts.removeLast() }; continue }
            parts.append(c)
        }
        return URL(fileURLWithPath: "/" + parts.joined(separator: "/"), isDirectory: hasDirectoryPath)
    }
}
