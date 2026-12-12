import AppKit

/// 看图窗口的统一时间线撤销 / 重做记录（按操作先后顺序入栈，不再只撤删图）
enum ViewerUndoAction {
    struct RatingChange {
        let url: URL
        let old: Int
        let new: Int
    }

    struct MarkChange {
        let url: URL
        let old: Bool
        let new: Bool
    }

    struct TagChange {
        let url: URL
        let old: TagColorSet
        let new: TagColorSet
    }

    case rating(items: [RatingChange], count: Int, focus: URL?)
    case mark(items: [MarkChange], count: Int, focus: URL?)
    case tag(items: [TagChange], count: Int, focus: URL?)
    case rotate(url: URL, delta: Int)
    /// 撤销栈里存刚删掉的记录；重做栈里存放回原处的路径，重做时再移回废纸篓
    case trash(ViewerViewController.TrashRecord)
    case trashRedo(urls: [URL], photo: URL?)

    var undoMenuTitle: String {
        switch self {
        case .rating: return L10n.t("menu.undoRating", "撤销评分")
        case .mark: return L10n.t("menu.undoMark", "撤销标记")
        case .tag: return L10n.t("menu.undoTag", "撤销颜色标签")
        case .rotate: return L10n.t("menu.undoRotate", "撤销旋转")
        case .trash, .trashRedo: return L10n.t("menu.undoTrash", "撤销删除")
        }
    }

    var redoMenuTitle: String {
        switch self {
        case .rating: return L10n.t("menu.redoRating", "重做评分")
        case .mark: return L10n.t("menu.redoMark", "重做标记")
        case .tag: return L10n.t("menu.redoTag", "重做颜色标签")
        case .rotate: return L10n.t("menu.redoRotate", "重做旋转")
        case .trash, .trashRedo: return L10n.t("menu.redoTrash", "重做删除")
        }
    }
}

extension ViewerViewController {
    private static let maxUndoDepth = 50

    func pushUndo(_ action: ViewerUndoAction) {
        undoStack.append(action)
        if undoStack.count > Self.maxUndoDepth {
            undoStack.removeFirst(undoStack.count - Self.maxUndoDepth)
        }
        redoStack.removeAll()
    }

    /// 文件菜单「放回刚才删掉的照片」手动恢复后，同步移除撤销栈里对应的同一条删除记录
    func removeMatchingTrashFromUndo(_ rec: TrashRecord) {
        let keys = Set(rec.moved.keys)
        if let idx = undoStack.lastIndex(where: {
            if case .trash(let r) = $0 { return Set(r.moved.keys) == keys }
            return false
        }) {
            undoStack.remove(at: idx)
        }
    }

    /// 供「编辑 › 撤销」（⌘Z）调用：输入框内照常撤销文字，其余按时间线严格回退上一步
    func performViewerUndo(_ sender: Any?) {
        if let w = view.window, w.firstResponder is NSText { w.undoManager?.undo(); return }
        guard !isProcessing else { return }
        while let action = undoStack.popLast() {
            if applyUndoAction(action, isRedo: false) { return }
        }
        // 本会话操作栈已空但跨重启/跨窗口仍记录着最近删除：兜底恢复
        if Self.canRestoreTrash {
            restoreLastTrash(sender)
        }
    }

    /// 供「编辑 › 重做」（⇧⌘Z）调用
    @objc func redo(_ sender: Any?) {
        if let w = view.window, w.firstResponder is NSText { w.undoManager?.redo(); return }
        guard !isProcessing else { return }
        while let action = redoStack.popLast() {
            if applyUndoAction(action, isRedo: true) { return }
        }
    }

    /// 返回 false 表示该记录已失效（例如未保存的旋转已切离那张图），调用方继续弹下一条
    private func applyUndoAction(_ action: ViewerUndoAction, isRedo: Bool) -> Bool {
        switch action {
        case .rating(let items, let count, let focus):
            guard !items.isEmpty else { return false }
            let pairs = items.map { ($0.url, isRedo ? $0.new : $0.old) }
            let rollback = items.map { ($0.url, isRedo ? $0.old : $0.new) }
            for (u, v) in pairs {
                ratingCache[u] = v
                folder.setRating(v, url: u)
            }
            updateRatingLabel()
            if !exifPanel.isHidden { updateExifPanel() }
            if isRedo { undoStack.append(action) } else { redoStack.append(action) }
            let unique = Set(pairs.map(\.1))
            let valDesc: String? = unique.count == 1 ? unique.first.map { $0 == 0 ? L10n.t("rating.cleared", "已取消评分") : Rating.stars($0) } : nil
            let msg: String
            if count > 1 {
                msg = isRedo
                    ? L10n.f("undo.redidRatingMany", "已重做评分 · %d 张", count)
                    : L10n.f("undo.undidRatingMany", "已撤销评分 · %d 张", count)
            } else if let valDesc {
                msg = isRedo
                    ? L10n.f("undo.redidRatingVal", "已重做评分：%@", valDesc)
                    : L10n.f("undo.undidRatingVal", "已撤销评分：%@", valDesc)
            } else {
                msg = isRedo ? L10n.t("undo.redidRating", "已重做评分") : L10n.t("undo.undidRating", "已撤销评分")
            }
            if let focus, folder.current?.url != focus {
                flash("\(msg)（\(focus.lastPathComponent)）", seconds: 1.8)
            } else {
                flash(msg, seconds: 1.4)
            }
            ratingQueue.async { [weak self] in
                var failed: [URL] = []
                for (u, v) in pairs {
                    if !Rating.write(v, to: u) { failed.append(u) }
                }
                guard !failed.isEmpty else { return }
                let failedSet = Set(failed)
                DispatchQueue.main.async {
                    guard let self else { return }
                    for (u, prev) in rollback where failedSet.contains(u) {
                        self.ratingCache[u] = prev
                        self.folder.setRating(prev, url: u)
                    }
                    self.updateRatingLabel()
                    self.flash(failed.contains { Volumes.info(for: $0)?.readOnly == true }
                               ? L10n.t("rating.readOnly", "这张卡是只读的，评分没有写入")
                               : L10n.f("rating.failed", "评分没能写入：%@", failed.map(\.lastPathComponent).joined(separator: "、")), seconds: 4)
                }
            }
            return true

        case .mark(let items, let count, let focus):
            guard !items.isEmpty else { return false }
            let pairs = items.map { ($0.url, isRedo ? $0.new : $0.old) }
            let rollback = items.map { ($0.url, isRedo ? $0.old : $0.new) }
            for (u, on) in pairs { folder.setMarked(on, url: u) }
            refreshMarks()
            if isRedo { undoStack.append(action) } else { redoStack.append(action) }
            let msg: String
            if count > 1 {
                msg = isRedo
                    ? L10n.f("undo.redidMarkMany", "已重做标记 · %d 张", count)
                    : L10n.f("undo.undidMarkMany", "已撤销标记 · %d 张", count)
            } else {
                msg = isRedo ? L10n.t("undo.redidMark", "已重做标记") : L10n.t("undo.undidMark", "已撤销标记")
            }
            if let focus, folder.current?.url != focus {
                flash("\(msg)（\(focus.lastPathComponent)）", seconds: 1.8)
            } else {
                flash(msg, seconds: 1.4)
            }
            ratingQueue.async { [weak self] in
                let results = pairs.map { ($0.0, Marks.setResult($0.1, for: $0.0)) }
                let failed = results.filter { $0.1 != .ok }.map(\.0)
                guard !failed.isEmpty else { return }
                let failedSet = Set(failed)
                let readOnly = results.contains { $0.1 == .readOnly }
                DispatchQueue.main.async {
                    guard let self else { return }
                    for (u, prev) in rollback where failedSet.contains(u) {
                        self.folder.setMarked(prev, url: u)
                    }
                    self.refreshMarks()
                    self.flash(readOnly ? L10n.t("msg.markReadOnly", "这张卡是只读的，原来打的标记没法取消")
                               : L10n.f("msg.markFailed", "标记没能写入：%@", failed.map(\.lastPathComponent).joined(separator: "、")), seconds: 4)
                }
            }
            return true

        case .tag(let items, let count, let focus):
            guard !items.isEmpty else { return false }
            let pairs = items.map { ($0.url, isRedo ? $0.new : $0.old) }
            let rollback = items.map { ($0.url, isRedo ? $0.old : $0.new) }
            for (u, set) in pairs { folder.setTagColors(set, url: u) }
            refreshTags()
            if isRedo { undoStack.append(action) } else { redoStack.append(action) }
            let msg: String
            if count > 1 {
                msg = isRedo
                    ? L10n.f("undo.redidTagMany", "已重做颜色标签 · %d 张", count)
                    : L10n.f("undo.undidTagMany", "已撤销颜色标签 · %d 张", count)
            } else {
                msg = isRedo ? L10n.t("undo.redidTag", "已重做颜色标签") : L10n.t("undo.undidTag", "已撤销颜色标签")
            }
            if let focus, folder.current?.url != focus {
                flash("\(msg)（\(focus.lastPathComponent)）", seconds: 1.8)
            } else {
                flash(msg, seconds: 1.4)
            }
            ratingQueue.async { [weak self] in
                var failed: [URL] = []
                for (u, targetSet) in pairs {
                    var ok = FinderTags.clearColors(for: u)
                    if ok {
                        for c in targetSet.colors {
                            if !FinderTags.set(c, on: true, for: u) { ok = false; break }
                        }
                    }
                    if ok { _ = Rating.writeLabel(targetSet.colors.first, to: u) }
                    if !ok { failed.append(u) }
                }
                guard !failed.isEmpty else { return }
                let failedSet = Set(failed)
                DispatchQueue.main.async {
                    guard let self else { return }
                    for (u, prev) in rollback where failedSet.contains(u) {
                        self.folder.setTagColors(prev, url: u)
                    }
                    self.refreshTags()
                    self.flash(failed.contains { Volumes.info(for: $0)?.readOnly == true }
                               ? L10n.t("tag.readOnly", "这张卡是只读的，颜色标签没有写入")
                               : L10n.f("msg.tagFailed", "颜色标签没能写入：%@", failed.map(\.lastPathComponent).joined(separator: "、")), seconds: 4)
                }
            }
            return true

        case .rotate(let url, let delta):
            guard savingURL == nil, folder.current?.url == url else { return false }
            imageView.rotate(clockwise: isRedo ? delta : -delta)
            if isRedo { undoStack.append(action) } else { redoStack.append(action) }
            flash(isRedo ? L10n.t("undo.redidRotate", "已重做旋转") : L10n.t("undo.undidRotate", "已撤销旋转"), seconds: 1.2)
            return true

        case .trash(let rec):
            guard !isRedo else { return false }
            let back = restoreTrashRecord(rec)
            guard !back.isEmpty else { return false }
            redoStack.append(.trashRedo(urls: back, photo: rec.photo))
            return true

        case .trashRedo(let urls, let photo):
            guard isRedo else { return false }
            let fm = FileManager.default
            let existing = urls.filter { fm.fileExists(atPath: $0.path) }
            guard !existing.isEmpty else { return false }
            let gen = generation
            isProcessing = true
            Trash.trash(existing) { [weak self] out in
                guard let self else { return }
                self.isProcessing = false
                guard !out.moved.isEmpty else {
                    self.flash(Trash.summary(out, count: 0), seconds: 3)
                    return
                }
                let rec = TrashRecord(moved: out.moved, photo: photo)
                Self.lastTrash = rec
                self.undoStack.append(.trash(rec))
                guard self.generation == gen else { return }
                let gone = Set(out.moved.keys)
                for u in gone { self.loader.evict(url: u) }
                if !gone.isEmpty { self.folder.remove(urls: gone) }
                self.filmstrip.collectionView.reloadData()
                if self.folder.count > 0 {
                    self.showImage(resetToFit: false)
                } else {
                    self.imageView.set(image: nil, resetToFit: true, isNew: true)
                    self.emptyState.isHidden = false
                    self.updateControlsPresence()
                    self.emptyHint.stringValue = L10n.t("ui.noMore", "文件夹里没有更多图片了")
                    self.updateHUD()
                }
                self.flash(Trash.summary(out, count: Trash.photoCount(in: gone)), seconds: 3)
            }
            return true
        }
    }

    /// 放回指定的删除记录，并同步维护 Self.lastTrash（若匹配则回退到栈里前一条删图记录）
    @discardableResult
    func restoreTrashRecord(_ rec: TrashRecord) -> [URL] {
        guard let dir = (rec.photo ?? rec.moved.keys.first)?.deletingLastPathComponent() else { return [] }
        let recKeys = Set(rec.moved.keys)
        if let last = Self.lastTrash, Set(last.moved.keys) == recKeys {
            let prevTrash = undoStack.reversed().compactMap { act -> TrashRecord? in
                if case .trash(let r) = act, Set(r.moved.keys) != recKeys { return r }
                return nil
            }.first
            Self.lastTrash = prevTrash
        }
        let fm = FileManager.default
        var back: [URL] = []
        for (orig, trashed) in rec.moved where !fm.fileExists(atPath: orig.path) {
            if (try? fm.moveItem(at: trashed, to: orig)) != nil { back.append(orig) }
        }
        guard !back.isEmpty else { return [] }
        let cur = folder.current?.url
        let show = rec.photo.flatMap { back.contains($0) ? $0 : nil }
            ?? cur.flatMap { fm.fileExists(atPath: $0.path) ? $0 : nil } ?? dir
        open(url: show)
        flash(Trash.appendingTypes(L10n.f("pro.restored", "已放回 %d 个文件", back.count),
                                   files: back, photoCount: Trash.photoCount(in: back), includeFileCount: false),
              seconds: 2.8)
        return back
    }
}
