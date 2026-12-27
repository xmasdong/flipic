import AppKit

/// 拼图统一取色桥接器：
/// 直接接管 `NSColorPanel.shared`（持久 target/action + `isContinuous = true`），
/// 彻底解决系统 `NSColorWell` 在侧栏重建后断连、拖色轮不生效、无法实时联动底图与 #HEX 的问题。
/// 同时内置原生 `NSColorSampler` 屏幕/照片吸管取色。
final class CollageColorPanelBridge: NSObject {
    static let shared = CollageColorPanelBridge()

    private var activeID: UUID?
    private var onChange: ((NSColor, Bool) -> Void)?
    private var pendingCommitWork: DispatchWorkItem?
    private var lastColor: NSColor?
    private var hasUncommittedChange = false

    private override init() {
        super.init()
        NotificationCenter.default.addObserver(
            self,
            selector: #selector(panelWillClose(_:)),
            name: NSWindow.willCloseNotification,
            object: NSColorPanel.shared
        )
    }

    /// 打开系统颜色面板并持续同步色轮/滑块/面板吸管的每一次拖动。
    /// - Parameters:
    ///   - initialColor: 面板初始颜色
    ///   - showsAlpha: 是否允许调透明度（底图为 false，形状填充为 true）
    ///   - onChange: `(color, isFinalCommit)` —— 拖动中 `false` 实时预览，停手或关闭面板时 `true` 提交单步撤销
    @discardableResult
    func open(
        initialColor: NSColor,
        showsAlpha: Bool = false,
        onChange: @escaping (NSColor, Bool) -> Void
    ) -> UUID {
        commitPendingIfNeeded()
        let id = UUID()
        activeID = id
        self.onChange = onChange
        lastColor = initialColor
        hasUncommittedChange = false

        let panel = NSColorPanel.shared
        panel.showsAlpha = showsAlpha
        panel.isContinuous = true
        panel.setTarget(nil)
        panel.setAction(nil)
        panel.color = initialColor
        panel.setTarget(self)
        panel.setAction(#selector(panelColorChanged(_:)))
        panel.orderFront(nil)
        return id
    }

    /// 外部改了颜色（例如点了预设圆点、吸管、输入 #HEX）时同步更新打开着的色轮，避免色轮停留在旧颜色。
    func syncPanelColorIfActive(_ id: UUID?, color: NSColor) {
        guard let id, id == activeID else { return }
        let panel = NSColorPanel.shared
        guard panel.isVisible else { return }
        panel.setTarget(nil)
        panel.color = color
        panel.setTarget(self)
        lastColor = color
    }

    /// 关闭当前会话并提交未落盘的改动
    func deactivate(_ id: UUID? = nil) {
        if let id, id != activeID { return }
        commitPendingIfNeeded()
        activeID = nil
        onChange = nil
        let panel = NSColorPanel.shared
        panel.setTarget(nil)
        panel.setAction(nil)
    }

    /// 调用 macOS 原生放大镜吸管，可在画布照片或屏幕任意位置精准取色。
    static func sampleColor(completion: @escaping (NSColor?) -> Void) {
        NSColorSampler().show { selected in
            DispatchQueue.main.async {
                completion(selected?.usingColorSpace(.sRGB) ?? selected)
            }
        }
    }

    @objc private func panelColorChanged(_ sender: NSColorPanel) {
        guard activeID != nil else { return }
        let color = sender.color.usingColorSpace(.sRGB) ?? sender.color
        lastColor = color
        hasUncommittedChange = true
        onChange?(color, false)

        pendingCommitWork?.cancel()
        let work = DispatchWorkItem { [weak self] in
            self?.commitPendingIfNeeded()
        }
        pendingCommitWork = work
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.35, execute: work)
    }

    @objc private func panelWillClose(_ note: Notification) {
        commitPendingIfNeeded()
        activeID = nil
        onChange = nil
    }

    private func commitPendingIfNeeded() {
        pendingCommitWork?.cancel()
        pendingCommitWork = nil
        guard hasUncommittedChange, let c = lastColor else { return }
        hasUncommittedChange = false
        onChange?(c, true)
    }

    /// 测试辅助：模拟用户在系统颜色面板里拖选了一个新颜色并松手提交
    func debugSimulatePick(_ color: NSColor, commit: Bool = true) {
        guard activeID != nil else { return }
        let c = color.usingColorSpace(.sRGB) ?? color
        lastColor = c
        hasUncommittedChange = !commit
        onChange?(c, commit)
    }
}

/// 稳定的自绘色块按钮：替代易断连的 `NSColorWell`，支持原位实时刷新颜色、显示透明棋盘格底。
final class CollageColorSwatchButton: NSButton {
    var swatchColor: NSColor = .white {
        didSet { needsDisplay = true }
    }

    init(color: NSColor, width: CGFloat = 34, height: CGFloat = 22) {
        self.swatchColor = color
        super.init(frame: NSRect(x: 0, y: 0, width: width, height: height))
        title = ""
        isBordered = false
        bezelStyle = .regularSquare
        refusesFirstResponder = true
        translatesAutoresizingMaskIntoConstraints = false
        widthAnchor.constraint(equalToConstant: width).isActive = true
        heightAnchor.constraint(equalToConstant: height).isActive = true
        toolTip = L10n.t("collage.color.openWheel", "点击打开颜色面板，拖动实时生效")
    }

    required init?(coder: NSCoder) { fatalError() }

    override func draw(_ dirtyRect: NSRect) {
        let r = bounds.insetBy(dx: 0.5, dy: 0.5)
        let path = NSBezierPath(roundedRect: r, xRadius: 5, yRadius: 5)
        NSGraphicsContext.saveGraphicsState()
        path.addClip()
        // 透明棋盘格底（方便识别半透明/无填充）
        NSColor(white: 0.86, alpha: 1).setFill()
        r.fill()
        NSColor(white: 0.68, alpha: 1).setFill()
        let tile: CGFloat = 5
        var y = r.minY
        var row = 0
        while y < r.maxY {
            var x = r.minX + (row % 2 == 0 ? 0 : tile)
            while x < r.maxX {
                NSRect(x: x, y: y, width: tile, height: tile).fill()
                x += tile * 2
            }
            y += tile
            row += 1
        }
        swatchColor.setFill()
        r.fill()
        NSGraphicsContext.restoreGraphicsState()

        NSColor.labelColor.withAlphaComponent(0.28).setStroke()
        path.lineWidth = 1
        path.stroke()
    }
}

// MARK: - 拼图窗口统一纯色底图面板与实时联动逻辑

extension CollageWindowController {
    /// 统一重构后的「纯色与取色」面板（模板侧栏 + 自由画布纯色页签共用）：
    /// 预设色点 + [实时色块 / 吸管取色 / #HEX / 复制 / 固定] + 自动莫兰迪色 + 我的颜色 / 最近使用
    func buildUnifiedSolidColorPanel(width: CGFloat, twoRowPresets: Bool) -> NSView {
        let wrap = NSStackView()
        wrap.orientation = .vertical
        wrap.alignment = .leading
        wrap.spacing = 8
        wrap.translatesAutoresizingMaskIntoConstraints = false
        wrap.widthAnchor.constraint(equalToConstant: width).isActive = true

        let currentHex: String = {
            if case .solid(let h) = state.background { return h.uppercased() }
            return "#FFFFFF"
        }()

        // 1. 常用预设色点
        if twoRowPresets {
            let row1 = NSStackView(); row1.orientation = .horizontal; row1.spacing = 7
            let row2 = NSStackView(); row2.orientation = .horizontal; row2.spacing = 7
            for (i, preset) in CollageBackgrounds.solidPresets.enumerated() {
                let isSel = currentHex.caseInsensitiveCompare(preset.hex) == .orderedSame
                    && state.background == .solid(preset.hex)
                let dot = makeColorDot(hex: preset.hex, selected: isSel, tooltip: preset.name) { [weak self] in
                    self?.chooseSolid(preset.hex)
                }
                if i < 4 { row1.addArrangedSubview(dot) } else { row2.addArrangedSubview(dot) }
            }
            wrap.addArrangedSubview(row1)
            wrap.addArrangedSubview(row2)
        } else {
            let swatches = NSStackView()
            swatches.orientation = .horizontal
            swatches.spacing = 6
            for preset in CollageBackgrounds.solidPresets.prefix(6) {
                let isSel = state.background == .solid(preset.hex)
                swatches.addArrangedSubview(makeColorDot(hex: preset.hex, selected: isSel, tooltip: preset.name) { [weak self] in
                    self?.chooseSolid(preset.hex)
                })
            }
            wrap.addArrangedSubview(swatches)
        }

        // 2. 核心取色条：[当前色块(开色轮)] [吸管取色] [#HEX 输入] [复制] [固定]
        let swatchBtn = CollageColorSwatchButton(color: CollageColorHex.color(currentHex), width: 32, height: 22)
        bgColorSwatchRef = swatchBtn
        swatchBtn.onClick { [weak self] _ in
            self?.openBackgroundColorPanel()
        }

        let dropperBtn = NSButton(
            image: NSImage(systemSymbolName: "eyedropper.halffull", accessibilityDescription: L10n.t("collage.color.eyedropper", "吸管取色"))
                ?? NSImage(systemSymbolName: "eyedropper", accessibilityDescription: nil)!,
            target: nil,
            action: nil
        )
        dropperBtn.bezelStyle = .rounded
        dropperBtn.controlSize = .small
        dropperBtn.refusesFirstResponder = true
        dropperBtn.toolTip = L10n.t("collage.color.eyedropperTip", "从照片或屏幕任意位置吸取颜色")
        dropperBtn.onClick { [weak self] _ in
            CollageColorPanelBridge.sampleColor { color in
                guard let color else { return }
                self?.chooseSolid(CollageColorHex.hex(of: color))
            }
        }

        let hexField = NSTextField(string: currentHex)
        hexField.font = .monospacedSystemFont(ofSize: 11.5, weight: .medium)
        hexField.controlSize = .small
        hexField.widthAnchor.constraint(equalToConstant: 74).isActive = true
        hexField.toolTip = L10n.t("collage.edit.hex", "输入十六进制色值，回车应用")
        hexField.cell?.sendsActionOnEndEditing = false
        hexField.target = self
        hexField.action = #selector(applyHexFromColorModule(_:))
        bgHexFieldRef = hexField

        let copyBtn = NSButton(
            image: NSImage(systemSymbolName: "doc.on.doc", accessibilityDescription: L10n.t("collage.btn.copy", "复制"))!,
            target: nil, action: nil
        )
        copyBtn.bezelStyle = .rounded
        copyBtn.controlSize = .small
        copyBtn.refusesFirstResponder = true
        copyBtn.toolTip = L10n.t("collage.color.copyHex", "复制色值")
        copyBtn.onClick { [weak self, weak hexField] _ in
            guard let code = CollagePalette.normalized(hexField?.stringValue ?? "") else { NSSound.beep(); return }
            NSPasteboard.general.clearContents()
            NSPasteboard.general.setString(code, forType: .string)
            self?.showToast(L10n.f("collage.color.copied", "已复制色值 %@", code))
        }

        let isPinned = CollagePalette.colors(CollagePalette.pinsKey).contains(currentHex)
        let pinBtn = NSButton(
            image: NSImage(systemSymbolName: isPinned ? "pin.fill" : "pin",
                           accessibilityDescription: L10n.t("collage.edit.pin", "固定或取消固定颜色"))!,
            target: nil, action: nil
        )
        pinBtn.bezelStyle = .rounded
        pinBtn.controlSize = .small
        pinBtn.refusesFirstResponder = true
        pinBtn.toolTip = L10n.t("collage.edit.pin", "固定或取消固定颜色")
        pinBtn.onClick { [weak self, weak hexField] _ in
            guard let code = CollagePalette.normalized(hexField?.stringValue ?? "") else { NSSound.beep(); return }
            CollagePalette.remember(code, pin: true)
            self?.chooseSolid(code)
        }

        let coreRow = NSStackView(views: [swatchBtn, dropperBtn, hexField, copyBtn, pinBtn])
        coreRow.orientation = .horizontal
        coreRow.alignment = .centerY
        coreRow.spacing = 4
        wrap.addArrangedSubview(coreRow)

        // 3. 自动取莫兰迪色
        let morandiBtn = makeMiniActionButton(L10n.t("collage.bg.autoMorandi", "自动取莫兰迪色"), active: false) { [weak self] in
            guard let self else { return }
            let urls = self.currentCanvasPhotoURLs()
            let hex = CollageBackgrounds.extractMorandiHex(from: urls.isEmpty ? self.photoBoxURLs : urls)
            self.chooseSolid(hex)
        }
        morandiBtn.image = NSImage(systemSymbolName: "sparkles", accessibilityDescription: nil)
        morandiBtn.imagePosition = .imageLeading
        morandiBtn.widthAnchor.constraint(equalToConstant: width).isActive = true
        wrap.addArrangedSubview(morandiBtn)

        // 4. 我的颜色 & 最近使用
        for (key, heading) in [(CollagePalette.pinsKey, L10n.t("collage.edit.pins", "我的颜色")),
                               (CollagePalette.recentKey, L10n.t("collage.edit.recent", "最近使用"))] {
            let colors = CollagePalette.colors(key)
            guard !colors.isEmpty else { continue }
            let label = NSTextField(labelWithString: heading)
            label.font = .systemFont(ofSize: 11)
            label.textColor = .secondaryLabelColor
            wrap.addArrangedSubview(label)
            for start in stride(from: 0, to: colors.count, by: 7) {
                let dots = NSStackView()
                dots.orientation = .horizontal
                dots.spacing = 6
                for code in colors.dropFirst(start).prefix(7) {
                    dots.addArrangedSubview(makeColorDot(hex: code, selected: code == currentHex, tooltip: code) { [weak self] in
                        self?.chooseSolid(code)
                    })
                }
                wrap.addArrangedSubview(dots)
            }
        }
        return wrap
    }

    @objc private func applyHexFromColorModule(_ sender: NSTextField) {
        guard sender.window === window else { return }
        chooseSolid(sender.stringValue)
        window?.makeFirstResponder(canvasView)
    }

    /// 打开画布底色系统取色面板（持久桥接，拖动色轮实时变底色，不重建侧栏、不断连，停手合并为 1 步撤销）
    @discardableResult
    func openBackgroundColorPanel() -> UUID {
        let initial: NSColor = {
            if case .solid(let h) = state.background { return CollageColorHex.color(h) }
            return .white
        }()
        let id = CollageColorPanelBridge.shared.open(initialColor: initial, showsAlpha: false) { [weak self] color, isCommit in
            guard let self else { return }
            let hex = CollageColorHex.hex(of: color)
            self.applyLiveSolidBackground(hex, commit: isCommit)
        }
        bgColorSessionID = id
        return id
    }

    /// 拖动色轮时原位实时刷新画布、色块和 #HEX 输入框；松手/关闭面板时再落盘单步撤销并记入最近使用
    func applyLiveSolidBackground(_ rawHex: String, commit: Bool) {
        guard let hex = CollagePalette.normalized(rawHex) else { return }
        if !commit {
            if bgColorDragStartState == nil { bgColorDragStartState = state }
            var next = state
            next.choseSolidColor = true
            next.underlyingSolidHex = nil
            next.background = .solid(hex)
            state = next
            canvasView.state = next
            canvasView.needsDisplay = true
            bgColorSwatchRef?.swatchColor = CollageColorHex.color(hex)
            if let field = bgHexFieldRef, window?.firstResponder !== field.currentEditor() {
                field.stringValue = hex
            }
            return
        }
        let before = bgColorDragStartState ?? state
        bgColorDragStartState = nil
        var next = state
        next.choseSolidColor = true
        next.underlyingSolidHex = nil
        next.background = .solid(hex)
        CollagePalette.remember(hex)
        bgColorSwatchRef?.swatchColor = CollageColorHex.color(hex)
        bgHexFieldRef?.stringValue = hex
        if before != next {
            commitTransition(from: before, to: next, actionName: L10n.t("collage.undo.bg", "更改画布底图"))
        } else {
            rebuildLeftSidebar()
        }
        CollageColorPanelBridge.shared.syncPanelColorIfActive(bgColorSessionID, color: CollageColorHex.color(hex))
    }
}
