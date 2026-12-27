import AppKit

/// 拼图工作台「画面滤镜」与「单图滤镜」面板交互与状态变更（Pro 与免费模式通用，8 款免费滤镜零门槛直用）。
extension CollageWindowController {
    /// 整页画面滤镜区块（模板 / 自由画布 / 长图右侧检查器共用）
    func addPageFilmSection(width innerW: CGFloat) {
        #if FLIPIC_PRO
        let active = state.pageFilm
        inspectorSection("canvas.film", L10n.t("collage.film.section", "画面滤镜"), width: innerW) {
            // 1. 完整分类下拉选单（支持全部 24+ 内置款 + 自定义 .cube LUT）
            let popup = buildFilmPopup(
                width: innerW,
                includeFollowPage: false,
                selectedSpec: active
            ) { [weak self] chosenID in
                self?.choosePageFilmLook(id: chosenID)
            }
            rightStack.addArrangedSubview(popup)

            // 2. 高频一键快选芯片（覆盖常用人像 / 胶片 / 复古 / 电影 / 黑白，免费即可直接点）
            let quickSpecs: [(id: String?, title: String)] = [
                (nil, L10n.t("film.off", "原图")),
                ("warm-portrait", L10n.t("film.warmPortrait", "暖调人像")),
                ("cream-portrait", L10n.t("film.creamPortrait", "奶油肤色")),
                ("classic-nc", L10n.t("film.classicNC", "经典负片 NC")),
                ("polaroid-fade", L10n.t("film.polaroidFade", "拍立得复古")),
                ("teal-orange", L10n.t("film.tealOrange", "青橙电影")),
                ("mono-classic", L10n.t("film.monoClassic", "经典黑白")),
            ]
            for start in stride(from: 0, to: quickSpecs.count, by: 3) {
                let slice = quickSpecs[start..<min(start + 3, quickSpecs.count)]
                let btns = slice.map { entry -> NSButton in
                    let isOn = entry.id == nil ? (active == nil) : (active?.lookID == entry.id)
                    let btn = makeMiniActionButton(entry.title, active: isOn) { [weak self] in
                        self?.choosePageFilmLook(id: entry.id)
                    }
                    if let lid = entry.id, let look = FilmLook.named(lid) { btn.toolTip = look.note }
                    return btn
                }
                rightStack.addArrangedSubview(makeButtonRow(btns, spacing: 4, width: innerW))
            }

            // 3. 强度 / 黑柔 / 暗角 滑块（选中滤镜时展开）
            if let cur = active, let look = FilmLook.named(cur.lookID) {
                rightStack.addArrangedSubview(makeSliderRow(
                    title: L10n.t("film.strength", "强度"),
                    value: CGFloat(cur.strength) * 100,
                    range: 0...100, unit: "%", width: innerW
                ) { [weak self] v, done in
                    var updated = cur
                    updated.strength = Float(v / 100.0)
                    self?.setPageFilm(updated, commit: done)
                })
                rightStack.addArrangedSubview(makeSliderRow(
                    title: L10n.t("film.mist", "黑柔"),
                    value: CGFloat(cur.mist ?? look.mist) * 100,
                    range: 0...100, unit: "%", width: innerW
                ) { [weak self] v, done in
                    var updated = cur
                    updated.mist = Float(v / 100.0)
                    self?.setPageFilm(updated, commit: done)
                })
                rightStack.addArrangedSubview(makeSliderRow(
                    title: L10n.t("film.vignette", "暗角"),
                    value: CGFloat(cur.vignette ?? look.vignette) * 100,
                    range: 0...100, unit: "%", width: innerW
                ) { [weak self] v, done in
                    var updated = cur
                    updated.vignette = Float(v / 100.0)
                    self?.setPageFilm(updated, commit: done)
                })
            }

            // 4. 多页项目一键统一全部页面滤镜
            if pages.pageCount > 1 {
                let applyAllBtn = makeMiniActionButton(
                    L10n.t("collage.film.applyAllPages", "将当前滤镜应用到全部页面"),
                    active: false
                ) { [weak self] in
                    self?.pages.applyCurrentPageFilmToAllPages()
                }
                applyAllBtn.widthAnchor.constraint(equalToConstant: innerW).isActive = true
                rightStack.addArrangedSubview(applyAllBtn)
            }
        }
        #endif
    }

    /// 选中照片时的「单图滤镜」覆盖控件（支持跟随页面 / 单独原图 / 独立指定某款滤镜与强度）
    func addItemFilmControls(photos: [CollageItem], ids: Set<UUID>, width innerW: CGFloat) {
        #if FLIPIC_PRO
        guard let first = photos.first else { return }
        let rowTitle = NSTextField(labelWithString: L10n.t("collage.film.itemLabel", "单图滤镜"))
        rowTitle.font = .systemFont(ofSize: 11, weight: .medium)
        rowTitle.textColor = .secondaryLabelColor
        rightStack.addArrangedSubview(rowTitle)

        let commonFilm: CollageFilmSpec? = {
            let f = first.film
            return photos.allSatisfy { $0.film == f } ? f : nil
        }()
        let popup = buildFilmPopup(
            width: innerW,
            includeFollowPage: true,
            selectedSpec: commonFilm
        ) { [weak self] chosenID in
            self?.chooseItemFilmLook(ids: ids, id: chosenID)
        }
        rightStack.addArrangedSubview(popup)

        if let f = commonFilm, !f.isExplicitNone, FilmLook.named(f.lookID) != nil {
            rightStack.addArrangedSubview(makeSliderRow(
                title: L10n.t("collage.film.itemStrength", "滤镜强度"),
                value: CGFloat(f.strength) * 100,
                range: 0...100, unit: "%", width: innerW
            ) { [weak self] v, done in
                var updated = f
                updated.strength = Float(v / 100.0)
                self?.setItemFilm(ids: ids, film: updated, commit: done)
            })
        }
        #endif
    }

    #if FLIPIC_PRO
    /// 构建按风格分组的滤镜下拉菜单
    private func buildFilmPopup(
        width: CGFloat,
        includeFollowPage: Bool,
        selectedSpec: CollageFilmSpec?,
        onPick: @escaping (String?) -> Void
    ) -> NSPopUpButton {
        let pop = NSPopUpButton(frame: .zero, pullsDown: false)
        pop.controlSize = .small
        pop.font = .systemFont(ofSize: 11.5)
        pop.widthAnchor.constraint(equalToConstant: width).isActive = true

        var representedIDs: [String?] = []
        func addOption(_ title: String, id: String?, enabled: Bool = true) {
            pop.addItem(withTitle: title)
            pop.lastItem?.isEnabled = enabled
            pop.lastItem?.representedObject = id as AnyObject?
            representedIDs.append(id)
        }

        if includeFollowPage {
            let pageName: String = {
                if let pf = state.pageFilm, let look = FilmLook.named(pf.lookID) {
                    return L10n.f("collage.film.followNamed", "跟随页面（%@）", look.name)
                }
                return L10n.t("collage.film.followPage", "跟随页面")
            }()
            addOption(pageName, id: nil)
            addOption(L10n.t("collage.film.keepOriginal", "原图（不套滤镜）"), id: CollageFilmSpec.explicitNoneID)
        } else {
            addOption(L10n.t("collage.film.none", "原图（无滤镜）"), id: nil)
        }

        let unlocked = License.isUnlocked
        for cat in FilmCategory.allCases {
            let looks = FilmLook.builtIns.filter { $0.category == cat }
            guard !looks.isEmpty else { continue }
            pop.menu?.addItem(.separator())
            representedIDs.append("__sep__")
            let header = NSMenuItem(title: "— \(cat.title) —", action: nil, keyEquivalent: "")
            header.isEnabled = false
            pop.menu?.addItem(header)
            representedIDs.append("__hdr__")
            for look in looks {
                let badge = (!look.isFree && !unlocked) ? "  Pro" : ""
                addOption("\(look.name)\(badge)", id: look.id)
            }
        }
        let customs = CustomLUTStore.shared.looks
        if !customs.isEmpty {
            pop.menu?.addItem(.separator())
            representedIDs.append("__sep__")
            let header = NSMenuItem(title: "— \(L10n.t("film.cat.custom", "LUT")) —", action: nil, keyEquivalent: "")
            header.isEnabled = false
            pop.menu?.addItem(header)
            representedIDs.append("__hdr__")
            for look in customs {
                let badge = !unlocked ? "  Pro" : ""
                addOption("\(look.name)\(badge)", id: look.id)
            }
        }

        // 选中当前匹配项
        let targetID: String? = {
            guard let s = selectedSpec else { return nil }
            return s.lookID
        }()
        if let idx = representedIDs.firstIndex(where: { $0 == targetID }) {
            pop.selectItem(at: idx)
        } else {
            pop.selectItem(at: 0)
        }

        pop.onClick { button in
            guard let p = button as? NSPopUpButton else { return }
            let idx = p.indexOfSelectedItem
            guard representedIDs.indices.contains(idx) else { return }
            let picked = representedIDs[idx]
            if picked == "__sep__" || picked == "__hdr__" { return }
            onPick(picked)
        }
        return pop
    }

    private func choosePageFilmLook(id: String?) {
        guard let id else {
            setPageFilm(nil, commit: true)
            return
        }
        guard let look = FilmLook.named(id) else { return }
        FilmGate.require(look, in: window) { [weak self] in
            let strength = self?.state.pageFilm?.strength ?? 1.0
            self?.setPageFilm(CollageFilmSpec(lookID: look.id, strength: strength), commit: true)
        }
    }

    private func chooseItemFilmLook(ids: Set<UUID>, id: String?) {
        guard let id else {
            setItemFilm(ids: ids, film: nil, commit: true)
            return
        }
        if id == CollageFilmSpec.explicitNoneID {
            setItemFilm(ids: ids, film: CollageFilmSpec(lookID: CollageFilmSpec.explicitNoneID, strength: 0), commit: true)
            return
        }
        guard let look = FilmLook.named(id) else { return }
        FilmGate.require(look, in: window) { [weak self] in
            self?.setItemFilm(ids: ids, film: CollageFilmSpec(lookID: look.id, strength: 1.0), commit: true)
        }
    }
    #endif

    /// 设置当前页的画面滤镜（支持滑块实时预览与单步撤销）
    func setPageFilm(_ film: CollageFilmSpec?, commit: Bool = true) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        next.pageFilm = film
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            let wasSameLook = before.pageFilm?.lookID == next.pageFilm?.lookID
            commitTransition(from: before, to: next, actionName: L10n.t("collage.film.undoPage", "画面滤镜"))
            if !wasSameLook { rebuildRightInspector() }
        } else {
            state = next
            canvasView.state = next
            canvasView.needsDisplay = true
        }
    }

    /// 设置选中照片的独立滤镜（nil = 跟随页面；explicitNoneID = 强制原图；其余为独立滤镜）
    func setItemFilm(ids: Set<UUID>, film: CollageFilmSpec?, commit: Bool = true) {
        if sliderDragStartState == nil && !commit { sliderDragStartState = state }
        var next = state
        let slots = Set(activeOrderedItems(for: state.mode, in: state).filter { ids.contains($0.id) }.map(\.sourceSlotID))
        for i in next.photoSlots.indices where slots.contains(next.photoSlots[i].slotID) {
            next.photoSlots[i].film = film
        }
        for i in next.freeformItems.indices where slots.contains(next.freeformItems[i].sourceSlotID) && next.freeformItems[i].isPhotoItem {
            next.freeformItems[i].film = film
        }
        for i in next.stripItems.indices where slots.contains(next.stripItems[i].sourceSlotID) && next.stripItems[i].isPhotoItem {
            next.stripItems[i].film = film
        }
        for i in next.templateItems.indices {
            if var item = next.templateItems[i], slots.contains(item.sourceSlotID), item.isPhotoItem {
                item.film = film
                next.templateItems[i] = item
            }
        }
        if commit {
            let before = sliderDragStartState ?? state
            sliderDragStartState = nil
            commitTransition(from: before, to: next, actionName: L10n.t("collage.film.undoItem", "单图滤镜"))
            rebuildRightInspector()
        } else {
            state = next
            canvasView.state = next
            canvasView.needsDisplay = true
        }
    }
}
