import AppKit

/// 只保留本进程最后一次复制的图层。系统剪贴板上没有原片路径、文字或可反序列化的草稿。
struct CollageSelection {
    let items: [CollageItem]
    private let groups: [CollageGroup]
    private let bounds: CGRect
    private let pixels: CGSize

    init?(_ items: [CollageItem], in state: CollageDocumentState) {
        guard state.mode == .freeform, !items.isEmpty else { return nil }
        self.items = items
        let ids = Set(items.map(\.id))
        // 组内只选一张时不能把未选的成员或原组的网格信息带入副本。
        // 嵌套时只带走「成员全部入选」的组合（含外层），其余层级在副本里不存在。
        var candidates = Set<UUID>()
        for item in items { candidates.formUnion(state.groupChain(of: item)) }
        let complete = candidates.filter { state.itemIDs(inGroup: $0).isSubset(of: ids) }
        groups = state.freeformGroups.filter { complete.contains($0.id) }.map { g in
            var copy = g
            if let p = g.parentID, !complete.contains(p) { copy.parentID = nil }
            return copy
        }
        bounds = items.reduce(CGRect.null) { $0.union($1.frame) }
        pixels = CollageRenderer.canvasPixelSize(for: state)
        guard !bounds.isEmpty, bounds.width.isFinite, bounds.height.isFinite else { return nil }
    }

    /// 成品盒使用相对坐标，与原画布大小无关。
    func reusableGroup(named name: String? = nil) -> CollageReusableGroupPayload {
        // 只有一个最外层组合且包含全部照片：沿用它的名称和网格；否则只带层级，名称取默认。
        let roots = groups.filter { $0.parentID == nil }
        let group: CollageGroup? = {
            guard roots.count == 1, let root = roots.first else { return nil }
            let leaf = Set(items.compactMap(\.groupID))
            let members = Set(groups.filter { $0.id == root.id || isDescendant($0, of: root.id) }.map(\.id))
            return items.allSatisfy { $0.groupID.map(members.contains) == true } && leaf.isSubset(of: members) ? root : nil
        }()
        func norm(_ r: CGRect) -> CGRect {
            CGRect(x: (r.minX - bounds.minX) / bounds.width, y: (r.minY - bounds.minY) / bounds.height,
                   width: r.width / bounds.width, height: r.height / bounds.height)
        }
        let normalized = items.map { item -> CollageItem in
            var copy = item
            copy.frame = norm(item.frame)
            return copy
        }
        var meta = group?.layoutMeta
        meta?.bounds = CGRect(x: 0, y: 0, width: 1, height: 1)
        var nested: [CollageGroup]? = nil
        if groups.contains(where: { $0.parentID != nil }) || (groups.count > 1) {
            nested = groups.map { g in
                var c = g
                if var m = c.layoutMeta { m.bounds = norm(m.bounds); c.layoutMeta = m }
                return c
            }
        }
        return CollageReusableGroupPayload(
            groupName: name ?? group?.name ?? L10n.f("collage.group.savedFmt", "组合 %d图", items.count),
            items: normalized, aspectRatio: (bounds.width * pixels.width) / (bounds.height * pixels.height),
            layoutMeta: meta, nestedGroups: nested)
    }

    private func isDescendant(_ g: CollageGroup, of rootID: UUID) -> Bool {
        var cur = g.parentID
        var guardN = 0
        while let c = cur, guardN < 32 {
            if c == rootID { return true }
            cur = groups.first { $0.id == c }?.parentID
            guardN += 1
        }
        return false
    }

    /// 原样保留层级、分组和网格，不执行会重排照片的「重新应用模板」。
    /// `inPlace = true` 用于跨页首次粘贴：保持 100% 原始坐标不偏移、不夹回。
    func paste(into state: inout CollageDocumentState, index: Int, inPlace: Bool = false) -> Set<UUID> {
        let canvas = CollageRenderer.canvasPixelSize(for: state)
        let size = CGSize(width: bounds.width * pixels.width, height: bounds.height * pixels.height)
        let scale: CGFloat = pixels == canvas ? 1 : min(1, canvas.width / size.width, canvas.height / size.height)
        let sx = pixels.width * scale / canvas.width, sy = pixels.height * scale / canvas.height
        let x: CGFloat
        let y: CGFloat
        if inPlace {
            if pixels == canvas {
                x = bounds.minX
                y = bounds.minY
            } else {
                x = bounds.midX - (bounds.width * sx) / 2
                y = bounds.midY - (bounds.height * sy) / 2
            }
        } else {
            let offset = CGFloat(24 * (index % 8 + 1))
            func start(_ lo: CGFloat, _ hi: CGFloat, _ edge: CGFloat, _ mid: CGFloat) -> CGFloat {
                let length = hi - lo
                let origin = pixels == canvas ? lo : mid - length / 2
                guard length < 1 else { return pixels == canvas ? lo : (1 - length) / 2 }
                let delta = offset / edge
                return max(0, min(1 - length, origin + (origin + length + delta <= 1 ? delta : -delta)))
            }
            x = start(bounds.minX * sx, bounds.maxX * sx, canvas.width, bounds.midX)
            y = start(bounds.minY * sy, bounds.maxY * sy, canvas.height, bounds.midY)
        }
        func place(_ r: CGRect) -> CGRect {
            CGRect(x: x + (r.minX - bounds.minX) * sx, y: y + (r.minY - bounds.minY) * sy,
                   width: r.width * sx, height: r.height * sy)
        }
        var groupsBySource = [UUID: UUID]()
        for original in groups { groupsBySource[original.id] = UUID() }
        for original in groups {
            var copy = original
            copy.id = groupsBySource[original.id]!
            copy.parentID = original.parentID.flatMap { groupsBySource[$0] }
            if var meta = original.layoutMeta {
                meta.bounds = place(meta.bounds)
                meta.spacingH *= scale
                meta.spacingV *= scale
                copy.layoutMeta = meta
            }
            state.freeformGroups.append(copy)
        }
        var ids = Set<UUID>()
        for original in items {
            var item = original
            item.id = UUID()
            item.sourceSlotID = UUID()
            item.groupID = original.groupID.flatMap { groupsBySource[$0] }
            item.frame = place(original.frame)
            if item.isShapeOnly {
                item.url = URL(string: "\(CollageItem.shapeScheme)://local/" + item.id.uuidString)!
            } else if item.textLayer == nil {
                state.upsertPhotoSlot(slotID: item.sourceSlotID, url: item.url, imageAspect: item.imageAspect,
                                      contentScale: item.contentScale, contentOffset: item.contentOffset,
                                      fitMode: item.fitMode, opacity: item.opacity, monochrome: item.monochrome)
            } else {
                item.url = URL(string: "flipic-text://local/" + item.id.uuidString)!
            }
            state.freeformItems.append(item)
            ids.insert(item.id)
        }
        state.userClearedCanvas = false
        return ids
    }
}

struct CollageLocalCopy {
    let selection: CollageSelection
    let board: NSPasteboard
    let change: Int
    let sourcePageID: UUID
    var pastes = 0
    var pastesByPage: [UUID: Int] = [:]

    func matches(_ other: NSPasteboard) -> Bool {
        board.name == other.name && change == other.changeCount
    }
}
