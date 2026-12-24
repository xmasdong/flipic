import AppKit
import UniformTypeIdentifiers

/// 我的模板：窗口里的各项操作。界面（侧栏模板库、最近在拼右键菜单）只负责调用这里。
extension CollageWindowController {
    // MARK: 存为模板

    /// 当前拼图（所有页面）能做成多少个空相框。
    var templateFrameCount: Int { CollageTemplateMaker.make(from: pages.project).frameCount }

    @discardableResult
    func saveCurrentAsTemplate(named name: String, store: CollageTemplateStore? = CollageTemplateStore.shared) throws -> CollageTemplateInfo {
        guard let store else { throw CocoaError(.fileWriteUnknown) }
        let build = CollageTemplateMaker.make(from: pages.project)
        guard build.frameCount > 0 else { throw CollageTemplateIssue.noFrames }
        return try store.add(build, name: name)
    }

    func promptSaveAsTemplate() {
        guard let window, window.attachedSheet == nil else { return }
        let build = CollageTemplateMaker.make(from: pages.project)
        guard build.frameCount > 0 else { showToast(CollageTemplateIssue.noFrames.localizedDescription); return }
        guard CollageTemplateStore.shared != nil else { return }
        let fallback = L10n.t("tpl.untitled", "未命名模板")
        let base = draftInfo?.name ?? fallback
        CollageTemplatePrompts.askName(in: window, title: L10n.t("tpl.save.title", "存为我的模板"),
                                       message: L10n.f("tpl.save.info", "只保存版式（%d 个相框），不包含你的照片。", build.frameCount),
                                       initial: L10n.f("tpl.save.defaultName", "%@ 版式", base),
                                       button: L10n.t("tpl.save.button", "保存")) { [weak self] name in
            guard let self else { return }
            do {
                let info = try self.saveCurrentAsTemplate(named: name)
                self.showToast(L10n.f("tpl.saved", "已存为模板「%@」（%d 个相框）", info.name, info.frameCount))
            } catch { self.showToast(error.localizedDescription) }
        }
    }

    // MARK: 用模板新建

    @discardableResult
    func newProject(fromTemplate id: UUID, store: CollageTemplateStore? = CollageTemplateStore.shared,
                    assetsDirectory: URL = CollagePaste.directory) -> Bool {
        guard let store else { return false }
        do {
            let made = try store.instantiate(id, assetsDirectory: assetsDirectory)
            guard openProject(made.project, name: made.name, undoName: L10n.t("collage.undo.newFromTemplate", "用模板新建")) else { return false }
            showDocumentUndoToast(L10n.f("tpl.opened", "已用模板「%@」新建，共 %d 个空相框。拖入照片，或点「按顺序填入」", made.name, made.project.emptyFrameCount))
            return true
        } catch {
            showToast(error.localizedDescription)
            return false
        }
    }

    /// 用一个草稿的排版新建（不进模板库）：照片变空相框，其余保留。
    @discardableResult
    func newProject(layoutOf project: CollageProject, name: String) -> Bool {
        let build = CollageTemplateMaker.make(from: project)
        guard build.frameCount > 0 else { showToast(CollageTemplateIssue.noFrames.localizedDescription); return false }
        let fresh = CollageTemplateMaker.instantiate(build.project) { build.assets[$0] }
        guard openProject(fresh, name: L10n.f("tpl.save.defaultName", "%@ 版式", name), undoName: L10n.t("collage.undo.newFromLayout", "用这个排版新建")) else { return false }
        showDocumentUndoToast(L10n.f("tpl.opened", "已用模板「%@」新建，共 %d 个空相框。拖入照片，或点「按顺序填入」", name, fresh.emptyFrameCount))
        return true
    }

    // MARK: 库里的模板

    func renameTemplate(_ id: UUID, to name: String, store: CollageTemplateStore? = CollageTemplateStore.shared) {
        do { _ = try store?.rename(id, to: name) } catch { showToast(error.localizedDescription) }
    }

    @discardableResult
    func updateTemplateFromCurrent(_ id: UUID, store: CollageTemplateStore? = CollageTemplateStore.shared) -> Bool {
        let build = CollageTemplateMaker.make(from: pages.project)
        guard build.frameCount > 0 else { showToast(CollageTemplateIssue.noFrames.localizedDescription); return false }
        do {
            guard let store else { return false }
            try store.backupBeforeUpdate(id)
            let info = try store.update(id, with: build)
            let step = CollageTrayStep(name: L10n.t("collage.undo.updateTemplate", "更新模板"), kind: .templateUpdate(id: id, store: store))
            pages.recordTray(step)
            showUndoToast(L10n.f("tpl.updated", "已更新模板「%@」", info.name)) { [weak self] in self?.pages.undoTray(stepID: step.id) }
            return true
        } catch { showToast(error.localizedDescription); return false }
    }

    /// 移进「最近删除」（30 天内可恢复），并给出带「撤销」的提示条。
    func deleteTemplate(_ id: UUID, store: CollageTemplateStore? = CollageTemplateStore.shared) {
        guard let store else { return }
        let name = store.info(id)?.name ?? ""
        do {
            try store.trash(id)
            showUndoToast(L10n.f("trash.tpl.deleted", "已删除模板「%@」", name)) { [weak self] in
                self?.restoreTemplate(id, store: store)
            }
        } catch { showToast(error.localizedDescription) }
    }

    func restoreTemplate(_ id: UUID, store: CollageTemplateStore? = CollageTemplateStore.shared) {
        do {
            try store?.restore(id)
            let name = store?.info(id)?.name ?? ""
            showToast(L10n.f("trash.tpl.restored", "已恢复模板「%@」", name))
        } catch { showToast(error.localizedDescription) }
    }

    func exportTemplate(_ id: UUID, to url: URL, store: CollageTemplateStore? = CollageTemplateStore.shared) throws {
        guard let store else { throw CocoaError(.fileWriteUnknown) }
        try store.fileData(id).write(to: url, options: .atomic)
    }

    @discardableResult
    func importTemplateFile(_ url: URL, store: CollageTemplateStore? = CollageTemplateStore.shared) -> Bool {
        do {
            guard let store else { return false }
            let info = try store.importFile(Data(contentsOf: url))
            let step = CollageTrayStep(name: L10n.t("collage.undo.importTemplate", "导入模板"), kind: .templateAdd(id: info.id, store: store))
            pages.recordTray(step)
            showUndoToast(L10n.f("tpl.imported", "已导入模板「%@」", info.name)) { [weak self] in self?.pages.undoTray(stepID: step.id) }
            return true
        } catch {
            showToast(error.localizedDescription)
            return false
        }
    }

    // MARK: 按顺序填入

    /// 填入哪些照片：选中的；没有选中就用照片盒里还没放上画布的全部（按托盘当前排序）。
    func photosForFillInOrder() -> [URL] {
        let selected = trayDock.selectedURLs
        if !selected.isEmpty { return selected }
        var used = Set<String>()
        for s in pages.project.allStates {
            for item in s.activeItems where item.isPhotoItem { used.insert(item.url.path) }
        }
        return trayDock.photoURLs.filter { !used.contains($0.path) }
    }

    @discardableResult
    func fillEmptyFramesInOrder(photos given: [URL]? = nil, match: Bool = CollageFillOrder.matchOrientation,
                                aspect: ((URL) -> CGFloat)? = nil) -> CollageFillOrder.Result {
        var result = CollageFillOrder.Result()
        let frames = pages.project.emptyFrameCount
        guard frames > 0 else {
            showToast(L10n.t("tpl.fill.noFrames", "没有空相框可填"))
            return result
        }
        let photos = given ?? photosForFillInOrder()
        guard !photos.isEmpty else {
            showToast(L10n.t("tpl.fill.noPhotos", "照片盒里没有可填入的照片（已放上画布的不重复使用）"))
            result.leftoverFrames = frames
            return result
        }
        pages.performBulk(L10n.t("tpl.fill", "按顺序填入")) { project in
            if let aspect { result = CollageFillOrder.fill(&project, photos: photos, match: match, aspect: aspect) }
            else { result = CollageFillOrder.fill(&project, photos: photos, match: match) }
        }
        if result.leftoverFrames > 0 {
            showToast(L10n.f("tpl.fill.leftFrames", "已填入 %d 张，还剩 %d 个空相框", result.filled, result.leftoverFrames))
        } else if result.leftoverPhotos > 0 {
            showToast(L10n.f("tpl.fill.leftPhotos", "已填入 %d 张，还有 %d 张照片没用上", result.filled, result.leftoverPhotos))
        } else {
            showToast(L10n.f("tpl.fill.done", "已填入 %d 张", result.filled))
        }
        return result
    }
}

enum CollageTemplateIssue: LocalizedError {
    case noFrames
    var errorDescription: String? {
        L10n.t("tpl.noFrames", "这个拼图里没有照片相框，没法存成模板")
    }
}

/// 弹窗：取名、确认。
enum CollageTemplatePrompts {
    static func askName(in window: NSWindow, title: String, message: String, initial: String, button: String,
                        completion: @escaping (String) -> Void) {
        let alert = NSAlert()
        alert.messageText = title
        alert.informativeText = message
        let input = NSTextField(frame: NSRect(x: 0, y: 0, width: 300, height: 24))
        input.stringValue = initial
        input.usesSingleLineMode = true
        input.lineBreakMode = .byTruncatingTail
        alert.accessoryView = input
        alert.addButton(withTitle: button)
        alert.addButton(withTitle: L10n.t("alert.cancel", "取消"))
        alert.window.initialFirstResponder = input
        alert.beginSheetModal(for: window) { response in
            guard response == .alertFirstButtonReturn else { return }
            let name = input.stringValue.trimmingCharacters(in: .whitespacesAndNewlines)
            if !name.isEmpty { completion(name) }
        }
    }

    /// 危险操作的确认：默认按钮是「取消」，回车不会误删。
    static func confirm(in window: NSWindow, message: String, info: String, action: String, destructive: Bool,
                        completion: @escaping () -> Void) {
        let alert = NSAlert()
        alert.messageText = message
        alert.informativeText = info
        let go = alert.addButton(withTitle: action)
        go.hasDestructiveAction = destructive
        go.keyEquivalent = ""
        alert.addButton(withTitle: L10n.t("alert.cancel", "取消")).keyEquivalent = "\r"
        alert.beginSheetModal(for: window) { response in
            if response == .alertFirstButtonReturn { completion() }
        }
    }

    static var fileTypes: [UTType] { UTType(filenameExtension: CollageTemplateFile.fileExtension).map { [$0] } ?? [] }
}
