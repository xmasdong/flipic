import AppKit
import UniformTypeIdentifiers

/// `Flipic --startinvitetest <工作文件夹>`：开始页「把 Flipic 设为默认看图软件？」邀请的出现规则。
/// 不改系统默认：「是不是 Flipic 打开」「是不是在临时位置」和设置动作都换成假的；偏好设置测完还原。
/// 截图 invite-<语言>.png。最后一行 STARTINVITE summary
extension AppDelegate {
    func runStartInviteTest(outDir: String) {
        var checks = 0, failures = 0
        func check(_ ok: Bool, _ what: String) { checks += 1; if !ok { failures += 1 }; print("STARTINVITE \(ok ? "ok  " : "FAIL") \(what)") }
        let fm = FileManager.default
        let root = URL(fileURLWithPath: outDir).appendingPathComponent("photos")
        try? fm.removeItem(at: root)
        try? fm.createDirectory(at: root, withIntermediateDirectories: true)
        let photo = root.appendingPathComponent("a.jpg")
        let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 800, pixelsHigh: 533, bitsPerSample: 8, samplesPerPixel: 4,
                                   hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
        try? rep.representation(using: .jpeg, properties: [:])?.write(to: photo)
        let lang = (UserDefaults.standard.stringArray(forKey: "AppleLanguages")?.first ?? "x").replacingOccurrences(of: "/", with: "-")

        let d = UserDefaults.standard
        let saved = (StartInvite.done, StartInvite.shows, DefaultPrompt.shownTypes, DefaultPrompt.disabled)
        func fresh() {   // 全新安装
            StartInvite.done = false; StartInvite.shows = 0
            StartInvite.shownThisSession = false; DefaultPrompt.barShownThisSession = false
            DefaultPrompt.shownTypes = []; DefaultPrompt.disabled = false
        }
        func nextLaunch() { StartInvite.shownThisSession = false; DefaultPrompt.barShownThisSession = false }
        var isDefault = false
        DefaultViewer.isFlipicOverride = { _ in isDefault }
        DefaultViewer.temporaryLocationOverride = false
        var makeCalls = 0
        DefaultViewer.makeOverride = {
            makeCalls += 1; isDefault = true
            return DefaultViewer.MakeResult(succeeded: DefaultViewer.types.count, failed: 0, firstError: nil)
        }

        func viewers() -> [ViewerViewController] {
            NSApp.windows.filter { $0.isVisible }.compactMap { $0.contentViewController as? ViewerViewController }
        }
        var v: ViewerViewController? { viewers().first }
        func refresh() { v?.refreshStartInvite() }
        func shown() -> Bool { v?.debugStartInviteVisible ?? false }

        var steps: [(Double, () -> Void)] = []
        var t = 0.0
        func at(_ dt: Double, _ f: @escaping () -> Void) { t += dt; steps.append((t, f)) }

        // 0. 请求里带 d：现在是不是默认，按假的判断走
        at(0.1) {
            isDefault = true
            check(UpdateChecker.isDefaultViewer, "0 假的「已是默认」：d 取 1")
            isDefault = false
            check(!UpdateChecker.isDefaultViewer, "0 假的「不是默认」：d 取 0")
        }
        // 1. 第一次启动、不是默认：出，并记一次启动
        at(0.1) { fresh(); refresh() }
        at(0.3) {
            check(shown(), "1 第一次启动、不是默认：出邀请")
            check(StartInvite.shows == 1 && StartInvite.shownThisSession, "1 记下一次启动（\(StartInvite.shows)）")
            refresh()
            check(StartInvite.shows == 1, "1 同一次运行里刷新多次只记一次（\(StartInvite.shows)）")
            v?.view.layoutSubtreeIfNeeded()
        }
        at(0.5) { v?.captureWindow(to: "\(outDir)/invite-\(lang).png", raw: true) }
        // 2. 已经是默认：不出
        at(0.1) { fresh(); isDefault = true; refresh() }
        at(0.3) { check(!shown() && StartInvite.shows == 0, "2 已经是默认：不出，也不记次数") }
        // 3. 临时位置：不出
        at(0.1) { fresh(); isDefault = false; DefaultViewer.temporaryLocationOverride = true; refresh() }
        at(0.3) { check(!shown(), "3 从磁盘映像 / 临时位置运行：不出"); DefaultViewer.temporaryLocationOverride = false }
        // 4. 「以后再说」：收起，永久不再出
        at(0.1) { fresh(); refresh() }
        at(0.3) {
            check(shown(), "4 出邀请")
            v?.startInviteLater(nil)
            check(!shown() && StartInvite.done, "4 点「以后再说」：收起并记下")
            nextLaunch(); refresh()
            check(!shown(), "4 下次启动不再出")
        }
        // 5. 「设为默认」：走设置动作，收起，提示，永久不再出
        at(0.1) { fresh(); isDefault = false; refresh() }
        at(0.3) {
            check(shown(), "5 出邀请")
            v?.startInviteMake(nil)
        }
        at(0.5) {
            check(makeCalls == 1, "5 走了设置动作（\(makeCalls) 次）")
            check(!shown() && StartInvite.done, "5 点「设为默认」：收起并记下")
            check(v?.debugLastFlash == L10n.t("dp.done", "以后双击照片都会用 Flipic 打开"), "5 提示「\(v?.debugLastFlash ?? "")」")
            isDefault = false; nextLaunch(); refresh()
            check(!shown(), "5 下次启动不再出（即使又不是默认了）")
        }
        // 6. 最多两次启动：没回答就打开文件夹，下次启动再出一次，第三次不出
        at(0.1) { fresh(); isDefault = false; refresh() }
        at(0.3) {
            check(shown() && StartInvite.shows == 1, "6 第 1 次启动：出")
            v?.emptyState.isHidden = true   // 没回答就去打开了文件夹
            refresh()
            check(!shown(), "6 打开了文件夹：这次收起")
            v?.emptyState.isHidden = false
            check(!StartInvite.done, "6 没回答，不算答过")
            nextLaunch(); refresh()
            check(shown() && StartInvite.shows == 2, "6 第 2 次启动：再出一次（\(StartInvite.shows)）")
            nextLaunch(); refresh()
            check(!shown() && StartInvite.shows == 2, "6 第 3 次启动：不再出（\(StartInvite.shows)）")
        }
        // 7. 和访达打开照片的底部提示条不同一次运行里一起出
        at(0.1) { fresh(); isDefault = false; DefaultPrompt.barShownThisSession = true; refresh() }
        at(0.3) {
            check(!shown(), "7 这次运行里底部提示条出过：邀请不出")
            fresh(); refresh()
            check(shown(), "7 没出过：邀请出")
            check(!DefaultPrompt.shouldPrompt(for: .jpeg), "7 邀请出过之后，这次运行里底部提示条不再出")
            nextLaunch()
            check(DefaultPrompt.shouldPrompt(for: .jpeg), "7 下次启动底部提示条恢复")
        }
        // 8. 邀请显示时打开照片：窗口里邀请随开始页一起藏起来
        at(0.1) { fresh(); refresh() }
        at(0.3) { check(shown(), "8 出邀请"); self.application(NSApp, open: [photo]) }
        at(1.0) { check(!shown(), "8 打开照片后邀请不在了") }
        at(0.2) {
            StartInvite.done = saved.0; StartInvite.shows = saved.1
            DefaultPrompt.shownTypes = saved.2; DefaultPrompt.disabled = saved.3
            _ = d
            DefaultViewer.isFlipicOverride = nil
            DefaultViewer.temporaryLocationOverride = nil
            DefaultViewer.makeOverride = nil
            print("STARTINVITE summary checks=\(checks) failures=\(failures)")
            fflush(stdout)
            exit(failures == 0 ? 0 : 1)
        }
        for (dt, f) in steps { DispatchQueue.main.asyncAfter(deadline: .now() + dt, execute: f) }
    }
}
