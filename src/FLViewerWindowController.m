#import "FLViewerWindowController.h"

@interface FLKeyWindow : NSWindow
@property (nonatomic, copy, nullable) BOOL (^onKeyDown)(NSEvent *event);
@property (nonatomic, copy, nullable) BOOL (^onKeyUp)(NSEvent *event);
@end

@implementation FLKeyWindow
- (void)keyDown:(NSEvent *)event {
    if (self.onKeyDown && self.onKeyDown(event)) return;
    [super keyDown:event];
}
- (void)keyUp:(NSEvent *)event {
    if (self.onKeyUp && self.onKeyUp(event)) return;
    [super keyUp:event];
}
@end

@interface FLStageHostView : NSView
@property (nonatomic, copy, nullable) void (^onLayout)(void);
@end

@implementation FLStageHostView
- (void)layout {
    [super layout];
    if (self.onLayout) self.onLayout();
}
@end

@interface FLBarView : NSView
@property (nonatomic, assign) BOOL bottomBorder;
@end

@implementation FLBarView
- (void)drawRect:(NSRect)dirtyRect {
    [FLColorSurface() setFill];
    NSRectFill(self.bounds);
    [FLColorBorder() setFill];
    if (self.bottomBorder) {
        NSRectFill(NSMakeRect(0, 0, self.bounds.size.width, 1));
    } else {
        NSRectFill(NSMakeRect(0, self.bounds.size.height - 1, self.bounds.size.width, 1));
    }
}
@end

@interface FLToastPillView : NSView
@property (nonatomic, strong) NSTextField *label;
@end

@implementation FLToastPillView
- (instancetype)initWithFrame:(NSRect)frameRect {
    self = [super initWithFrame:frameRect];
    if (self) {
        _label = [NSTextField labelWithString:@""];
        _label.font = [NSFont systemFontOfSize:13 weight:NSFontWeightSemibold];
        _label.textColor = [NSColor whiteColor];
        _label.alignment = NSTextAlignmentCenter;
        _label.translatesAutoresizingMaskIntoConstraints = NO;
        [self addSubview:_label];
        [NSLayoutConstraint activateConstraints:@[
            [_label.leadingAnchor constraintEqualToAnchor:self.leadingAnchor constant:14],
            [_label.trailingAnchor constraintEqualToAnchor:self.trailingAnchor constant:-14],
            [_label.centerYAnchor constraintEqualToAnchor:self.centerYAnchor],
        ]];
    }
    return self;
}
- (void)drawRect:(NSRect)dirtyRect {
    [[NSColor colorWithSRGBRed:0.08 green:0.08 blue:0.11 alpha:0.88] setFill];
    [[NSBezierPath bezierPathWithRoundedRect:self.bounds xRadius:8 yRadius:8] fill];
    [FLColorBorder() setStroke];
    [[NSBezierPath bezierPathWithRoundedRect:NSInsetRect(self.bounds, 0.5, 0.5) xRadius:8 yRadius:8] stroke];
}
@end

@interface FLBgView : NSView
@end
@implementation FLBgView
- (void)drawRect:(NSRect)dirtyRect {
    [FLColorBg() setFill];
    NSRectFill(self.bounds);
}
@end

@interface FLViewerWindowController ()
@property (nonatomic, strong) NSMutableArray<FLPhotoItem *> *mutableAllItems;
@property (nonatomic, strong) NSMutableArray<FLPhotoItem *> *mutableVisibleItems;
@property (nonatomic, assign) NSInteger currentIndex;
@property (nonatomic, assign) BOOL isShowingStartPage;
@property (nonatomic, assign) BOOL pickedOnlyFilter;
@property (nonatomic, assign) NSInteger minStarFilter;
@property (nonatomic, assign) NSInteger colorTagFilter;
@property (nonatomic, assign) BOOL slideshowRunning;
@property (nonatomic, strong, nullable) NSTimer *slideshowTimer;
@property (nonatomic, strong, nullable) NSURL *currentFolderURL;
@property (nonatomic, assign) NSUInteger loadGeneration;

// Trash undo stack: pairs of @{ @"orig": NSURL, @"trash": NSURL }
@property (nonatomic, strong) NSMutableArray<NSDictionary *> *trashUndoStack;

// UI containers
@property (nonatomic, strong) FLBarView *topBar;
@property (nonatomic, strong) FLBarView *statusBar;
@property (nonatomic, strong) FLStageHostView *stageHost;
@property (nonatomic, strong) FLCanvasView *canvasView;
@property (nonatomic, strong) FLFilmstripView *filmstripView;
@property (nonatomic, strong) FLInfoPanelView *infoPanelView;
@property (nonatomic, strong) FLBgView *startPageView;
@property (nonatomic, strong) NSStackView *recentStack;
@property (nonatomic, strong) FLToastPillView *toastView;
@property (nonatomic, strong, nullable) NSTimer *toastTimer;

// Toolbar & status labels
@property (nonatomic, strong) NSButton *btnPick;
@property (nonatomic, strong) NSButton *btnCompare;
@property (nonatomic, strong) NSButton *btnFilmstrip;
@property (nonatomic, strong) NSButton *btnHist;
@property (nonatomic, strong) NSButton *btnInfo;
@property (nonatomic, strong) NSButton *btnSlide;
@property (nonatomic, strong) NSButton *btnFilter;
@property (nonatomic, strong) NSTextField *statusLeftLabel;
@property (nonatomic, strong) NSTextField *statusCenterLabel;
@property (nonatomic, strong) NSTextField *statusRightLabel;
@end

@implementation FLViewerWindowController

- (NSArray<FLPhotoItem *> *)allItems { return [self.mutableAllItems copy]; }
- (NSArray<FLPhotoItem *> *)visibleItems { return [self.mutableVisibleItems copy]; }
- (nullable FLPhotoItem *)currentItem {
    if (self.currentIndex >= 0 && self.currentIndex < (NSInteger)self.mutableVisibleItems.count) {
        return self.mutableVisibleItems[self.currentIndex];
    }
    return nil;
}

- (instancetype)init {
    NSRect rect = NSMakeRect(0, 0, 1220, 800);
    FLKeyWindow *win = [[FLKeyWindow alloc] initWithContentRect:rect
                                                      styleMask:(NSWindowStyleMaskTitled |
                                                                 NSWindowStyleMaskClosable |
                                                                 NSWindowStyleMaskMiniaturizable |
                                                                 NSWindowStyleMaskResizable)
                                                        backing:NSBackingStoreBuffered
                                                          defer:NO];
    win.title = @"Flipic Lens Classic";
    win.minSize = NSMakeSize(680, 460);
    win.backgroundColor = FLColorBg();
    if (@available(macOS 10.14, *)) {
        win.appearance = [NSAppearance appearanceNamed:NSAppearanceNameDarkAqua];
    } else {
        win.appearance = [NSAppearance appearanceNamed:NSAppearanceNameVibrantDark];
    }
    win.releasedWhenClosed = NO;
    [win center];

    self = [super initWithWindow:win];
    if (self) {
        _mutableAllItems = [NSMutableArray array];
        _mutableVisibleItems = [NSMutableArray array];
        _trashUndoStack = [NSMutableArray array];
        _currentIndex = -1;
        _isShowingStartPage = YES;
        win.delegate = self;

        __weak typeof(self) weakSelf = self;
        win.onKeyDown = ^BOOL(NSEvent *ev) { return [weakSelf handleKeyDown:ev]; };
        win.onKeyUp = ^BOOL(NSEvent *ev) { return [weakSelf handleKeyUp:ev]; };

        [self buildUI];
        [self showStartPage];
    }
    return self;
}

- (void)dealloc {
    [self.slideshowTimer invalidate];
    [self.toastTimer invalidate];
}

#pragma mark - UI Construction

- (NSButton *)makeToolButtonWithIcon:(NSString *)iconName title:(nullable NSString *)title tooltip:(NSString *)tip action:(SEL)sel {
    NSButton *b = [[NSButton alloc] initWithFrame:NSMakeRect(0, 0, 32, 26)];
    b.bezelStyle = NSBezelStyleTexturedRounded;
    b.bordered = YES;
    b.target = self;
    b.action = sel;
    b.toolTip = tip;
    if (iconName.length > 0) {
        b.image = [FLIcons iconNamed:iconName size:15 color:FLColorText()];
        b.imagePosition = title.length > 0 ? NSImageLeft : NSImageOnly;
    }
    if (title.length > 0) {
        b.title = title;
        b.font = [NSFont systemFontOfSize:11.5 weight:NSFontWeightMedium];
    } else {
        b.title = @"";
    }
    b.translatesAutoresizingMaskIntoConstraints = NO;
    [b.heightAnchor constraintEqualToConstant:26].active = YES;
    if (title.length == 0) {
        [b.widthAnchor constraintEqualToConstant:32].active = YES;
    }
    return b;
}

- (void)buildUI {
    self.window.opaque = YES;
    FLBgView *root = [[FLBgView alloc] initWithFrame:self.window.contentView.bounds];
    root.autoresizingMask = NSViewWidthSizable | NSViewHeightSizable;
    self.window.contentView = root;

    // 1. Top Toolbar (40pt)
    self.topBar = [[FLBarView alloc] initWithFrame:NSZeroRect];
    self.topBar.bottomBorder = YES;
    self.topBar.translatesAutoresizingMaskIntoConstraints = NO;
    [root addSubview:self.topBar];

    NSButton *btnOpen = [self makeToolButtonWithIcon:@"folder" title:FLStr(@"打开", @"Open") tooltip:FLStr(@"打开照片或文件夹 (⌘O)", @"Open Photo or Folder (⌘O)") action:@selector(openFolderOrFilePanel:)];
    NSButton *btnPrev = [self makeToolButtonWithIcon:@"prev" title:nil tooltip:FLStr(@"上一张 (←)", @"Previous (←)") action:@selector(stepPrevAction:)];
    NSButton *btnNext = [self makeToolButtonWithIcon:@"next" title:nil tooltip:FLStr(@"下一张 (→)", @"Next (→)") action:@selector(stepNextAction:)];
    NSButton *btnFit  = [self makeToolButtonWithIcon:@"fit" title:nil tooltip:FLStr(@"适应窗口 (⌘0)", @"Fit to Window (⌘0)") action:@selector(fitAction:)];
    NSButton *btn100  = [self makeToolButtonWithIcon:@"" title:@"100%" tooltip:FLStr(@"1:1 实际像素 (1 / 按住0)", @"Actual Pixels (1 / Hold 0)") action:@selector(zoom100Action:)];
    NSButton *btnRotL = [self makeToolButtonWithIcon:@"rotL" title:nil tooltip:FLStr(@"逆时针旋转 90° (L)", @"Rotate Left (L)") action:@selector(rotateCCW:)];
    NSButton *btnRotR = [self makeToolButtonWithIcon:@"rotR" title:nil tooltip:FLStr(@"顺时针旋转 90° (R)", @"Rotate Right (R)") action:@selector(rotateCW:)];

    self.btnPick = [self makeToolButtonWithIcon:@"pick" title:FLStr(@"挑中", @"Pick") tooltip:FLStr(@"标记/取消挑中 (P)", @"Toggle Pick (P)") action:@selector(togglePick:)];
    self.btnFilter = [self makeToolButtonWithIcon:@"" title:FLStr(@"全部", @"All") tooltip:FLStr(@"切换仅看已挑中 (F)", @"Filter Picked Only (F)") action:@selector(togglePickedFilter:)];
    self.btnCompare = [self makeToolButtonWithIcon:@"compare" title:nil tooltip:FLStr(@"并排对比 (C)", @"2-Up Compare (C)") action:@selector(toggleCompare:)];
    self.btnFilmstrip = [self makeToolButtonWithIcon:@"filmstrip" title:nil tooltip:FLStr(@"显示/隐藏缩略图栏 (T)", @"Toggle Filmstrip (T)") action:@selector(toggleFilmstrip:)];
    self.btnHist = [self makeToolButtonWithIcon:@"hist" title:nil tooltip:FLStr(@"直方图 (H)", @"Histogram (H)") action:@selector(toggleHistogram:)];
    self.btnInfo = [self makeToolButtonWithIcon:@"info" title:nil tooltip:FLStr(@"照片 EXIF 信息 (I)", @"Photo Info / EXIF (I)") action:@selector(toggleInfoPanel:)];
    self.btnSlide = [self makeToolButtonWithIcon:@"play" title:nil tooltip:FLStr(@"幻灯片放映 (Space)", @"Slideshow (Space)") action:@selector(toggleSlideshow:)];
    NSButton *btnExport = [self makeToolButtonWithIcon:@"export" title:FLStr(@"导出", @"Export") tooltip:FLStr(@"导出照片 / 加 EXIF 相框 (⌘E)", @"Export / EXIF Frame (⌘E)") action:@selector(exportCurrentDialog:)];
    NSButton *btnTrash = [self makeToolButtonWithIcon:@"trash" title:nil tooltip:FLStr(@"移到废纸篓 (⌘⌫)", @"Move to Trash (⌘⌫)") action:@selector(trashCurrent:)];

    NSStackView *leftTools = [NSStackView stackViewWithViews:@[btnOpen, btnPrev, btnNext, btnFit, btn100, btnRotL, btnRotR]];
    leftTools.orientation = NSUserInterfaceLayoutOrientationHorizontal;
    leftTools.spacing = 6;
    leftTools.translatesAutoresizingMaskIntoConstraints = NO;

    NSStackView *rightTools = [NSStackView stackViewWithViews:@[self.btnPick, self.btnFilter, self.btnCompare, self.btnFilmstrip, self.btnHist, self.btnInfo, self.btnSlide, btnExport, btnTrash]];
    rightTools.orientation = NSUserInterfaceLayoutOrientationHorizontal;
    rightTools.spacing = 6;
    rightTools.translatesAutoresizingMaskIntoConstraints = NO;

    [self.topBar addSubview:leftTools];
    [self.topBar addSubview:rightTools];

    // 2. Stage Host (contains Canvas, Filmstrip, InfoPanel, StartPage)
    self.stageHost = [[FLStageHostView alloc] initWithFrame:NSZeroRect];
    self.stageHost.translatesAutoresizingMaskIntoConstraints = NO;
    __weak typeof(self) weakSelf = self;
    self.stageHost.onLayout = ^{ [weakSelf layoutStageViews]; };
    [root addSubview:self.stageHost];

    self.canvasView = [[FLCanvasView alloc] initWithFrame:NSZeroRect];
    self.canvasView.onZoomChanged = ^(CGFloat ratio) { [weakSelf updateStatusBar]; };
    self.canvasView.onDropURLs = ^(NSArray<NSURL *> *urls) {
        if (urls.firstObject) [weakSelf openURL:urls.firstObject];
    };
    self.canvasView.onStepPhoto = ^(NSInteger delta) { [weakSelf stepBy:delta]; };
    [self.stageHost addSubview:self.canvasView];

    self.filmstripView = [[FLFilmstripView alloc] initWithFrame:NSZeroRect];
    self.filmstripView.dockPosition = FLPrefs.filmstripDock;
    self.filmstripView.onSelectIndex = ^(NSInteger idx) { [weakSelf selectIndex:idx]; };
    [self.stageHost addSubview:self.filmstripView];

    self.infoPanelView = [[FLInfoPanelView alloc] initWithFrame:NSZeroRect];
    [self.stageHost addSubview:self.infoPanelView];

    [self buildStartPage];
    [self.stageHost addSubview:self.startPageView];

    // Toast HUD
    self.toastView = [[FLToastPillView alloc] initWithFrame:NSZeroRect];
    self.toastView.hidden = YES;
    self.toastView.translatesAutoresizingMaskIntoConstraints = NO;
    [root addSubview:self.toastView];

    // 3. Bottom Status Bar (26pt)
    self.statusBar = [[FLBarView alloc] initWithFrame:NSZeroRect];
    self.statusBar.bottomBorder = NO;
    self.statusBar.translatesAutoresizingMaskIntoConstraints = NO;
    [root addSubview:self.statusBar];

    self.statusLeftLabel = [NSTextField labelWithString:@""];
    self.statusLeftLabel.font = [NSFont monospacedDigitSystemFontOfSize:11.5 weight:NSFontWeightRegular];
    self.statusLeftLabel.textColor = FLColorTextSecondary();
    self.statusLeftLabel.translatesAutoresizingMaskIntoConstraints = NO;

    self.statusCenterLabel = [NSTextField labelWithString:@""];
    self.statusCenterLabel.font = [NSFont systemFontOfSize:11.5 weight:NSFontWeightMedium];
    self.statusCenterLabel.textColor = FLColorText();
    self.statusCenterLabel.alignment = NSTextAlignmentCenter;
    self.statusCenterLabel.lineBreakMode = NSLineBreakByTruncatingMiddle;
    self.statusCenterLabel.translatesAutoresizingMaskIntoConstraints = NO;

    self.statusRightLabel = [NSTextField labelWithString:@""];
    self.statusRightLabel.font = [NSFont monospacedDigitSystemFontOfSize:11.5 weight:NSFontWeightRegular];
    self.statusRightLabel.textColor = FLColorTextSecondary();
    self.statusRightLabel.alignment = NSTextAlignmentRight;
    self.statusRightLabel.translatesAutoresizingMaskIntoConstraints = NO;

    [self.statusBar addSubview:self.statusLeftLabel];
    [self.statusBar addSubview:self.statusCenterLabel];
    [self.statusBar addSubview:self.statusRightLabel];

    [NSLayoutConstraint activateConstraints:@[
        [self.topBar.topAnchor constraintEqualToAnchor:root.topAnchor],
        [self.topBar.leadingAnchor constraintEqualToAnchor:root.leadingAnchor],
        [self.topBar.trailingAnchor constraintEqualToAnchor:root.trailingAnchor],
        [self.topBar.heightAnchor constraintEqualToConstant:40],

        [leftTools.leadingAnchor constraintEqualToAnchor:self.topBar.leadingAnchor constant:10],
        [leftTools.centerYAnchor constraintEqualToAnchor:self.topBar.centerYAnchor],
        [rightTools.trailingAnchor constraintEqualToAnchor:self.topBar.trailingAnchor constant:-10],
        [rightTools.centerYAnchor constraintEqualToAnchor:self.topBar.centerYAnchor],

        [self.statusBar.leadingAnchor constraintEqualToAnchor:root.leadingAnchor],
        [self.statusBar.trailingAnchor constraintEqualToAnchor:root.trailingAnchor],
        [self.statusBar.bottomAnchor constraintEqualToAnchor:root.bottomAnchor],
        [self.statusBar.heightAnchor constraintEqualToConstant:26],

        [self.statusLeftLabel.leadingAnchor constraintEqualToAnchor:self.statusBar.leadingAnchor constant:12],
        [self.statusLeftLabel.centerYAnchor constraintEqualToAnchor:self.statusBar.centerYAnchor],
        [self.statusCenterLabel.centerXAnchor constraintEqualToAnchor:self.statusBar.centerXAnchor],
        [self.statusCenterLabel.centerYAnchor constraintEqualToAnchor:self.statusBar.centerYAnchor],
        [self.statusCenterLabel.widthAnchor constraintLessThanOrEqualToConstant:420],
        [self.statusRightLabel.trailingAnchor constraintEqualToAnchor:self.statusBar.trailingAnchor constant:-12],
        [self.statusRightLabel.centerYAnchor constraintEqualToAnchor:self.statusBar.centerYAnchor],

        [self.stageHost.topAnchor constraintEqualToAnchor:self.topBar.bottomAnchor],
        [self.stageHost.leadingAnchor constraintEqualToAnchor:root.leadingAnchor],
        [self.stageHost.trailingAnchor constraintEqualToAnchor:root.trailingAnchor],
        [self.stageHost.bottomAnchor constraintEqualToAnchor:self.statusBar.topAnchor],

        [self.toastView.centerXAnchor constraintEqualToAnchor:root.centerXAnchor],
        [self.toastView.bottomAnchor constraintEqualToAnchor:self.statusBar.topAnchor constant:-110],
        [self.toastView.widthAnchor constraintGreaterThanOrEqualToConstant:140],
        [self.toastView.heightAnchor constraintEqualToConstant:30],
    ]];

    self.canvasView.showHistogram = FLPrefs.showHistogram;
    [self layoutStageViews];
    [self syncToolbarState];
}

- (void)buildStartPage {
    self.startPageView = [[FLBgView alloc] initWithFrame:NSZeroRect];

    NSStackView *center = [[NSStackView alloc] initWithFrame:NSZeroRect];
    center.orientation = NSUserInterfaceLayoutOrientationVertical;
    center.alignment = NSLayoutAttributeCenterX;
    center.spacing = 12;
    center.translatesAutoresizingMaskIntoConstraints = NO;

    NSTextField *title = [NSTextField labelWithString:@"Flipic Lens Classic"];
    title.font = [NSFont systemFontOfSize:26 weight:NSFontWeightBold];
    title.textColor = FLColorText();

    NSTextField *sub = [NSTextField labelWithString:FLStr(
        @"专为 macOS 10.13 – 11 打造的轻量极速看图与挑片版 · 支持 RAW / HEIC / XMP 评星",
        @"Lightweight fast photo viewer & culler for macOS 10.13+ · RAW / HEIC / XMP Ratings")];
    sub.font = [NSFont systemFontOfSize:13];
    sub.textColor = FLColorTextSecondary();

    NSButton *openBtn = [NSButton buttonWithTitle:FLStr(@"打开照片或文件夹… (⌘O)", @"Open Photo or Folder… (⌘O)") target:self action:@selector(openFolderOrFilePanel:)];
    openBtn.bezelStyle = NSBezelStyleRounded;
    openBtn.controlSize = NSControlSizeRegular;

    NSTextField *hint = [NSTextField labelWithString:FLStr(
        @"直接把照片或文件夹拖进窗口 · ←/→ 翻页 · 1–5 评星 · P 挑中 · 按住 0 看 100% · C 对比 · I 参数 · H 直方图",
        @"Drop a photo or folder here · ←/→ Browse · 1–5 Rate · P Pick · Hold 0 100% · C Compare · I EXIF · H Histogram")];
    hint.font = [NSFont systemFontOfSize:11.5];
    hint.textColor = FLColorTextSecondary();

    self.recentStack = [[NSStackView alloc] initWithFrame:NSZeroRect];
    self.recentStack.orientation = NSUserInterfaceLayoutOrientationVertical;
    self.recentStack.alignment = NSLayoutAttributeCenterX;
    self.recentStack.spacing = 6;

    [center addArrangedSubview:title];
    [center addArrangedSubview:sub];
    [center addArrangedSubview:openBtn];
    [center addArrangedSubview:hint];
    [center addArrangedSubview:self.recentStack];

    [self.startPageView addSubview:center];
    [NSLayoutConstraint activateConstraints:@[
        [center.centerXAnchor constraintEqualToAnchor:self.startPageView.centerXAnchor],
        [center.centerYAnchor constraintEqualToAnchor:self.startPageView.centerYAnchor constant:-12],
    ]];
}

- (void)rebuildRecentButtons {
    for (NSView *v in [self.recentStack.arrangedSubviews copy]) {
        [self.recentStack removeArrangedSubview:v];
        [v removeFromSuperview];
    }
    NSArray<NSURL *> *recents = [FLPrefs recentURLs];
    if (recents.count == 0) return;
    NSTextField *hdr = [NSTextField labelWithString:FLStr(@"最近打开", @"Recent")];
    hdr.font = [NSFont systemFontOfSize:11 weight:NSFontWeightSemibold];
    hdr.textColor = FLColorTextSecondary();
    [self.recentStack addArrangedSubview:hdr];

    NSUInteger limit = MIN(recents.count, (NSUInteger)5);
    for (NSUInteger i = 0; i < limit; i++) {
        NSURL *u = recents[i];
        NSButton *b = [NSButton buttonWithTitle:u.lastPathComponent target:self action:@selector(openRecentButton:)];
        b.bezelStyle = NSBezelStyleRecessed;
        b.controlSize = NSControlSizeSmall;
        b.toolTip = u.path;
        b.tag = (NSInteger)i;
        [self.recentStack addArrangedSubview:b];
    }
}

- (void)openRecentButton:(NSButton *)sender {
    NSArray<NSURL *> *recents = [FLPrefs recentURLs];
    if (sender.tag >= 0 && (NSUInteger)sender.tag < recents.count) {
        [self openURL:recents[sender.tag]];
    }
}

- (void)layoutStageViews {
    NSRect b = self.stageHost.bounds;
    if (NSIsEmptyRect(b)) return;
    self.startPageView.frame = b;
    self.startPageView.hidden = !self.isShowingStartPage;

    if (self.isShowingStartPage) {
        self.canvasView.hidden = YES;
        self.filmstripView.hidden = YES;
        self.infoPanelView.hidden = YES;
        return;
    }

    self.canvasView.hidden = NO;
    CGFloat x = 0, y = 0, w = b.size.width, h = b.size.height;

    BOOL showInfo = FLPrefs.showInfoPanel;
    self.infoPanelView.hidden = !showInfo;
    if (showInfo) {
        CGFloat iw = 260;
        self.infoPanelView.frame = NSMakeRect(b.size.width - iw, 0, iw, h);
        w -= iw;
    }

    BOOL showStrip = FLPrefs.showFilmstrip && self.mutableVisibleItems.count > 0;
    self.filmstripView.hidden = !showStrip;
    if (showStrip) {
        FLDockPosition dock = FLPrefs.filmstripDock;
        self.filmstripView.dockPosition = dock;
        if (dock == FLDockBottom) {
            CGFloat sh = 92;
            self.filmstripView.frame = NSMakeRect(x, 0, w, sh);
            y += sh;
            h -= sh;
        } else if (dock == FLDockLeft) {
            CGFloat sw = 116;
            self.filmstripView.frame = NSMakeRect(0, 0, sw, h);
            x += sw;
            w -= sw;
        } else {
            CGFloat sw = 116;
            self.filmstripView.frame = NSMakeRect(x + w - sw, 0, sw, h);
            w -= sw;
        }
    }

    self.canvasView.frame = NSMakeRect(x, y, MAX(10, w), MAX(10, h));
}

- (void)windowDidResize:(NSNotification *)notification {
    [self layoutStageViews];
}

#pragma mark - Toast HUD

- (void)showToast:(NSString *)msg {
    self.toastView.label.stringValue = msg;
    self.toastView.hidden = NO;
    [self.toastTimer invalidate];
    __weak typeof(self) weakSelf = self;
    self.toastTimer = [NSTimer scheduledTimerWithTimeInterval:1.6 repeats:NO block:^(NSTimer * _Nonnull timer) {
        weakSelf.toastView.hidden = YES;
    }];
}

#pragma mark - Opening & Sorting

- (void)openFolderOrFilePanel:(id)sender {
    NSOpenPanel *panel = [NSOpenPanel openPanel];
    panel.canChooseFiles = YES;
    panel.canChooseDirectories = YES;
    panel.allowsMultipleSelection = NO;
    panel.title = FLStr(@"打开照片或文件夹", @"Open Photo or Folder");
    [panel beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse resp) {
        if (resp == NSModalResponseOK && panel.URL) {
            [self openURL:panel.URL];
        }
    }];
}

- (void)openURL:(NSURL *)url {
    BOOL isDir = NO;
    if (![[NSFileManager defaultManager] fileExistsAtPath:url.path isDirectory:&isDir]) return;

    NSURL *folderURL = isDir ? url : [url URLByDeletingLastPathComponent];
    NSURL *targetFile = isDir ? nil : url;
    self.currentFolderURL = folderURL;
    [FLPrefs addRecentURL:folderURL];

    NSArray<NSURL *> *contents = [[NSFileManager defaultManager] contentsOfDirectoryAtURL:folderURL
                                                               includingPropertiesForKeys:@[NSURLFileSizeKey, NSURLContentModificationDateKey, NSURLCreationDateKey, NSURLIsDirectoryKey]
                                                                                  options:NSDirectoryEnumerationSkipsHiddenFiles
                                                                                    error:nil];
    NSMutableArray<FLPhotoItem *> *items = [NSMutableArray array];
    for (NSURL *u in contents) {
        NSNumber *d = nil;
        [u getResourceValue:&d forKey:NSURLIsDirectoryKey error:nil];
        if (d.boolValue) continue;
        if (FLIsSupportedImageURL(u)) {
            [items addObject:[FLPhotoItem itemWithURL:u]];
        }
    }

    self.mutableAllItems = items;
    self.pickedOnlyFilter = NO;
    self.minStarFilter = 0;
    self.colorTagFilter = 0;
    [self sortAllItems];
    [self rebuildVisibleItemsKeepingURL:targetFile];

    if (self.mutableVisibleItems.count == 0) {
        [self showToast:FLStr(@"该文件夹中没有支持的图片", @"No supported images found in folder")];
        [self showStartPage];
        return;
    }

    self.isShowingStartPage = NO;
    [self layoutStageViews];
    [self loadCurrentPhotoResetZoom:YES];
    [self.window makeFirstResponder:self.canvasView];
}

- (void)sortAllItems {
    FLSortKey key = FLPrefs.sortKey;
    BOOL desc = FLPrefs.sortDescending;
    [self.mutableAllItems sortUsingComparator:^NSComparisonResult(FLPhotoItem *a, FLPhotoItem *b) {
        NSComparisonResult r = NSOrderedSame;
        switch (key) {
            case FLSortKeyName:
                r = [a.fileName localizedStandardCompare:b.fileName];
                break;
            case FLSortKeyModified:
                r = [(a.modifiedDate ?: [NSDate distantPast]) compare:(b.modifiedDate ?: [NSDate distantPast])];
                break;
            case FLSortKeyCreated:
                r = [(a.createdDate ?: [NSDate distantPast]) compare:(b.createdDate ?: [NSDate distantPast])];
                break;
            case FLSortKeySize:
                if (a.fileSize < b.fileSize) r = NSOrderedAscending;
                else if (a.fileSize > b.fileSize) r = NSOrderedDescending;
                break;
        }
        if (r == NSOrderedSame) r = [a.fileName localizedStandardCompare:b.fileName];
        if (desc) {
            if (r == NSOrderedAscending) return NSOrderedDescending;
            if (r == NSOrderedDescending) return NSOrderedAscending;
        }
        return r;
    }];
}

- (void)applySortFromPrefs {
    NSURL *keep = self.currentItem.url;
    [self sortAllItems];
    [self rebuildVisibleItemsKeepingURL:keep];
    if (!self.isShowingStartPage && self.mutableVisibleItems.count > 0) {
        [self loadCurrentPhotoResetZoom:NO];
    }
}

- (void)rebuildVisibleItemsKeepingURL:(nullable NSURL *)keepURL {
    NSMutableArray<FLPhotoItem *> *vis = [NSMutableArray array];
    for (FLPhotoItem *it in self.mutableAllItems) {
        if (self.pickedOnlyFilter && !it.picked) continue;
        if (self.minStarFilter > 0 && it.rating < self.minStarFilter) continue;
        if (self.colorTagFilter > 0 && it.colorTag != self.colorTagFilter) continue;
        [vis addObject:it];
    }
    self.mutableVisibleItems = vis;
    NSInteger nextIdx = -1;
    if (vis.count > 0) {
        nextIdx = 0;
        if (keepURL) {
            for (NSInteger i = 0; i < (NSInteger)vis.count; i++) {
                if ([vis[i].url.path isEqualToString:keepURL.path]) {
                    nextIdx = i;
                    break;
                }
            }
        }
    }
    self.currentIndex = nextIdx;
    [self.filmstripView reloadItems:vis selectedIndex:nextIdx];
}

- (void)showStartPage {
    [self stopSlideshow];
    self.isShowingStartPage = YES;
    self.canvasView.compareCount = 0;
    [self.canvasView setDecodedImage:nil rotationCW:0 flipH:NO flipV:NO resetZoom:YES];
    self.window.title = @"Flipic Lens Classic";
    [self rebuildRecentButtons];
    [self layoutStageViews];
    [self updateStatusBar];
    [self syncToolbarState];
}

#pragma mark - Navigation & Loading

- (void)stepBy:(NSInteger)delta {
    if (self.mutableVisibleItems.count == 0) return;
    NSInteger next = self.currentIndex + delta;
    if (next < 0) next = (NSInteger)self.mutableVisibleItems.count - 1;
    if (next >= (NSInteger)self.mutableVisibleItems.count) next = 0;
    [self selectIndex:next];
}

- (void)selectIndex:(NSInteger)index {
    if (index < 0 || index >= (NSInteger)self.mutableVisibleItems.count) return;
    self.currentIndex = index;
    self.filmstripView.selectedIndex = index;
    [self loadCurrentPhotoResetZoom:YES];
}

- (void)loadCurrentPhotoResetZoom:(BOOL)resetZoom {
    FLPhotoItem *item = self.currentItem;
    if (!item) {
        [self.canvasView setDecodedImage:nil rotationCW:0 flipH:NO flipV:NO resetZoom:YES];
        [self.infoPanelView updateWithItem:nil exif:nil];
        [self updateStatusBar];
        return;
    }

    self.loadGeneration++;
    NSUInteger gen = self.loadGeneration;
    self.window.title = [NSString stringWithFormat:@"%@ — Flipic Lens Classic", item.fileName];
    [self syncToolbarState];
    [self updateStatusBar];

    __weak typeof(self) weakSelf = self;
    [[FLImageLoader shared] loadImageForURL:item.url maxEdge:0 completion:^(FLDecodedImage * _Nullable decoded) {
        __strong typeof(weakSelf) self = weakSelf;
        if (!self || self.loadGeneration != gen) return;
        [self.canvasView setDecodedImage:decoded rotationCW:item.rotation flipH:item.flipH flipV:item.flipV resetZoom:resetZoom];
        self.canvasView.histogram = decoded.histogram;
        [self.canvasView setNeedsDisplay:YES];
        [self updateStatusBar];
    }];

    // Load EXIF metadata async
    dispatch_async(dispatch_get_global_queue(QOS_CLASS_USER_INITIATED, 0), ^{
        FLExifInfo *exif = [FLExifInfo extractFromURL:item.url];
        dispatch_async(dispatch_get_main_queue(), ^{
            __strong typeof(weakSelf) self = weakSelf;
            if (!self || self.loadGeneration != gen) return;
            [self.infoPanelView updateWithItem:item exif:exif];
        });
    });

    // Compare mode (2-up or 4-up)
    if (self.canvasView.compareCount > 0 && self.mutableVisibleItems.count >= 2) {
        NSInteger slots = MIN(self.canvasView.compareCount, (NSInteger)self.mutableVisibleItems.count);
        NSMutableArray *imgs = [NSMutableArray arrayWithCapacity:slots];
        NSMutableArray *titles = [NSMutableArray arrayWithCapacity:slots];
        for (NSInteger k = 0; k < slots; k++) {
            NSInteger idx = (self.currentIndex + k) % (NSInteger)self.mutableVisibleItems.count;
            FLPhotoItem *ci = self.mutableVisibleItems[idx];
            [titles addObject:[NSString stringWithFormat:@"%ld. %@", (long)(idx + 1), ci.fileName]];
            [imgs addObject:[[FLDecodedImage alloc] init]];
        }
        self.canvasView.compareTitles = titles;
        self.canvasView.compareImages = imgs;
        for (NSInteger k = 0; k < slots; k++) {
            NSInteger idx = (self.currentIndex + k) % (NSInteger)self.mutableVisibleItems.count;
            FLPhotoItem *ci = self.mutableVisibleItems[idx];
            [[FLImageLoader shared] loadImageForURL:ci.url maxEdge:0 completion:^(FLDecodedImage * _Nullable decK) {
                __strong typeof(weakSelf) self = weakSelf;
                if (!self || self.loadGeneration != gen || !decK) return;
                NSMutableArray *cur = [self.canvasView.compareImages mutableCopy] ?: [NSMutableArray array];
                if ((NSUInteger)k < cur.count) {
                    cur[k] = decK;
                    self.canvasView.compareImages = cur;
                    [self.canvasView setNeedsDisplay:YES];
                }
            }];
        }
    } else {
        self.canvasView.compareImages = nil;
        self.canvasView.compareTitles = nil;
    }

    // Prefetch adjacent +-2 photos
    NSMutableArray<NSURL *> *pre = [NSMutableArray array];
    NSInteger count = (NSInteger)self.mutableVisibleItems.count;
    for (NSInteger d = -2; d <= 2; d++) {
        if (d == 0) continue;
        NSInteger idx = self.currentIndex + d;
        if (idx >= 0 && idx < count) [pre addObject:self.mutableVisibleItems[idx].url];
    }
    [[FLImageLoader shared] prefetchURLs:pre maxEdge:0];
}

- (void)syncToolbarState {
    FLPhotoItem *it = self.currentItem;
    self.btnPick.title = (it && it.picked) ? FLStr(@"已挑中", @"Picked") : FLStr(@"挑中", @"Pick");
    self.btnPick.image = [FLIcons iconNamed:@"pick" size:15 color:(it && it.picked) ? FLColorGreen() : FLColorText()];
    if (self.pickedOnlyFilter) {
        self.btnFilter.title = FLStr(@"仅已挑中", @"Picked");
    } else if (self.minStarFilter > 0) {
        self.btnFilter.title = [NSString stringWithFormat:@"≥%ld★", (long)self.minStarFilter];
    } else {
        self.btnFilter.title = FLStr(@"全部", @"All");
    }
    self.btnCompare.image = [FLIcons iconNamed:@"compare" size:15 color:(self.canvasView.compareCount > 0) ? FLColorAccent() : FLColorText()];
    self.btnFilmstrip.image = [FLIcons iconNamed:@"filmstrip" size:15 color:FLPrefs.showFilmstrip ? FLColorAccent() : FLColorText()];
    self.btnHist.image = [FLIcons iconNamed:@"hist" size:15 color:FLPrefs.showHistogram ? FLColorAccent() : FLColorText()];
    self.btnInfo.image = [FLIcons iconNamed:@"info" size:15 color:FLPrefs.showInfoPanel ? FLColorAccent() : FLColorText()];
    self.btnSlide.image = [FLIcons iconNamed:@"play" size:15 color:self.slideshowRunning ? FLColorAccent() : FLColorText()];
}

- (void)updateStatusBar {
    if (self.isShowingStartPage || !self.currentItem) {
        self.statusLeftLabel.stringValue = FLStr(@"就绪", @"Ready");
        self.statusCenterLabel.stringValue = @"";
        self.statusRightLabel.stringValue = @"macOS 10.13+ Classic";
        return;
    }
    FLPhotoItem *it = self.currentItem;
    self.statusLeftLabel.stringValue = [NSString stringWithFormat:@"%ld / %ld%@",
                                        (long)(self.currentIndex + 1),
                                        (long)self.mutableVisibleItems.count,
                                        self.pickedOnlyFilter ? FLStr(@" (已挑中)", @" (Picked)") : @""];

    NSMutableString *mid = [it.fileName mutableCopy];
    if (it.picked) [mid appendString:FLStr(@"  ·  ● 已挑中", @"  ·  ● Picked")];
    if (it.colorTag > 0) [mid appendFormat:@"  ·  [%@]", [FLPhotoItem nameForTag:it.colorTag]];
    if (it.rating > 0) {
        [mid appendString:@"  ·  "];
        for (NSInteger i = 0; i < it.rating; i++) [mid appendString:@"★"];
    }
    self.statusCenterLabel.stringValue = mid;

    CGSize px = self.canvasView.decoded ? self.canvasView.decoded.pixelSize : CGSizeZero;
    NSInteger zoomPct = (NSInteger)llround(self.canvasView.actualPixelZoomRatio * 100.0);
    if (px.width > 0) {
        self.statusRightLabel.stringValue = [NSString stringWithFormat:@"%.0f × %.0f  ·  %ld%%", px.width, px.height, (long)zoomPct];
    } else {
        self.statusRightLabel.stringValue = [NSString stringWithFormat:@"%ld%%", (long)zoomPct];
    }
}

#pragma mark - Actions

- (void)stepPrevAction:(id)sender { [self stepBy:-1]; }
- (void)stepNextAction:(id)sender { [self stepBy:1]; }
- (void)fitAction:(id)sender { [self.canvasView fitToWindow]; }
- (void)zoom100Action:(id)sender {
    [self.canvasView zoomToActualPixelsAtPoint:NSMakePoint(NSMidX(self.canvasView.bounds), NSMidY(self.canvasView.bounds))];
}

- (void)setRating:(NSInteger)stars {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    NSInteger next = (it.rating == stars) ? 0 : MAX(0, MIN(5, stars));
    it.rating = next;
    [FLCullingStore writeXMPRating:next forImageURL:it.url];
    [self.filmstripView reloadItems:self.mutableVisibleItems selectedIndex:self.currentIndex];
    [self updateStatusBar];
    if (next == 0) {
        [self showToast:FLStr(@"已清除星级 (XMP)", @"Rating Cleared (XMP)")];
    } else {
        NSMutableString *s = [NSMutableString string];
        for (NSInteger i = 0; i < next; i++) [s appendString:@"★"];
        [self showToast:[NSString stringWithFormat:@"%@  (XMP)", s]];
    }
    if (self.minStarFilter > 0 && next < self.minStarFilter) {
        [self rebuildVisibleItemsKeepingURL:nil];
        [self loadCurrentPhotoResetZoom:YES];
    }
}

- (void)togglePick:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    it.picked = !it.picked;
    [FLCullingStore setPicked:it.picked forURL:it.url];
    [self.filmstripView reloadItems:self.mutableVisibleItems selectedIndex:self.currentIndex];
    [self syncToolbarState];
    [self updateStatusBar];
    [self showToast:it.picked ? FLStr(@"● 已挑中", @"● Picked") : FLStr(@"取消挑中", @"Unpicked")];
    if (self.pickedOnlyFilter && !it.picked) {
        [self rebuildVisibleItemsKeepingURL:nil];
        [self loadCurrentPhotoResetZoom:YES];
    }
}

- (void)togglePickedFilter:(id)sender {
    self.pickedOnlyFilter = !self.pickedOnlyFilter;
    [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
    if (self.mutableVisibleItems.count == 0 && self.pickedOnlyFilter) {
        self.pickedOnlyFilter = NO;
        [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
        [self showToast:FLStr(@"当前没有已挑中的照片（按 P 标记）", @"No picked photos yet (press P to pick)")];
        return;
    }
    [self syncToolbarState];
    [self loadCurrentPhotoResetZoom:YES];
    [self showToast:self.pickedOnlyFilter ? FLStr(@"仅看已挑中", @"Showing Picked Only") : FLStr(@"显示全部照片", @"Showing All Photos")];
}

- (void)setMinRatingFilter:(NSInteger)minStars {
    self.minStarFilter = MAX(0, MIN(5, minStars));
    [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
    if (self.mutableVisibleItems.count == 0 && self.minStarFilter > 0) {
        self.minStarFilter = 0;
        [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
        [self showToast:FLStr(@"没有符合该星级的照片", @"No photos match this rating")];
        return;
    }
    [self syncToolbarState];
    [self loadCurrentPhotoResetZoom:YES];
}

- (void)setColorTag:(NSInteger)tag {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    NSInteger next = (it.colorTag == tag) ? 0 : MAX(0, MIN(4, tag));
    it.colorTag = next;
    [FLCullingStore writeXMPColorTag:next forImageURL:it.url];
    [self.filmstripView reloadItems:self.mutableVisibleItems selectedIndex:self.currentIndex];
    [self updateStatusBar];
    if (next == 0) {
        [self showToast:FLStr(@"已清除颜色标签 (XMP)", @"Color Label Cleared (XMP)")];
    } else {
        [self showToast:[NSString stringWithFormat:FLStr(@"颜色标签：%@ (XMP)", @"Color Label: %@ (XMP)"), [FLPhotoItem nameForTag:next]]];
    }
    if (self.colorTagFilter > 0 && next != self.colorTagFilter) {
        [self rebuildVisibleItemsKeepingURL:nil];
        [self loadCurrentPhotoResetZoom:YES];
    }
}

- (void)setColorTagFilter:(NSInteger)tag {
    _colorTagFilter = MAX(0, MIN(4, tag));
    [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
    if (self.mutableVisibleItems.count == 0 && _colorTagFilter > 0) {
        _colorTagFilter = 0;
        [self rebuildVisibleItemsKeepingURL:self.currentItem.url];
        [self showToast:FLStr(@"没有符合该颜色标签的照片", @"No photos with this color label")];
        return;
    }
    [self syncToolbarState];
    [self loadCurrentPhotoResetZoom:YES];
}

- (void)toggleCompare:(id)sender {
    if (self.mutableVisibleItems.count < 2) {
        [self showToast:FLStr(@"需要至少 2 张照片才能对比", @"Need at least 2 photos to compare")];
        return;
    }
    self.canvasView.compareCount = (self.canvasView.compareCount == 2) ? 0 : 2;
    [self syncToolbarState];
    [self loadCurrentPhotoResetZoom:YES];
    if (self.canvasView.compareCount == 2) [self showToast:FLStr(@"双图并排对比 (C)", @"2-Up Compare (C)")];
}

- (void)toggleCompare4:(id)sender {
    if (self.mutableVisibleItems.count < 2) {
        [self showToast:FLStr(@"需要至少 2 张照片才能对比", @"Need at least 2 photos to compare")];
        return;
    }
    self.canvasView.compareCount = (self.canvasView.compareCount == 4) ? 0 : 4;
    [self syncToolbarState];
    [self loadCurrentPhotoResetZoom:YES];
    if (self.canvasView.compareCount == 4) [self showToast:FLStr(@"四图并排对比 (⇧C)", @"4-Up Compare (⇧C)")];
}

- (void)toggleClipping:(id)sender {
    self.canvasView.showClipping = !self.canvasView.showClipping;
    [self showToast:self.canvasView.showClipping ? FLStr(@"过曝/暗部警示：开（红过曝 · 蓝死黑）", @"Clipping Warning: On (Red High · Blue Low)")
                                                 : FLStr(@"过曝/暗部警示：关", @"Clipping Warning: Off")];
}

- (void)toggleFocusPeaking:(id)sender {
    self.canvasView.showFocusPeaking = !self.canvasView.showFocusPeaking;
    [self showToast:self.canvasView.showFocusPeaking ? FLStr(@"峰值对焦辅助：开", @"Focus Peaking: On")
                                                     : FLStr(@"峰值对焦辅助：关", @"Focus Peaking: Off")];
}

- (void)flipHorizontal:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    it.flipH = !it.flipH;
    self.canvasView.flipH = it.flipH;
    [self showToast:FLStr(@"水平翻转", @"Flipped Horizontally")];
}

- (void)flipVertical:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    it.flipV = !it.flipV;
    self.canvasView.flipV = it.flipV;
    [self showToast:FLStr(@"垂直翻转", @"Flipped Vertically")];
}

- (void)batchConvertDialog:(id)sender {
    NSArray<FLPhotoItem *> *targets = self.mutableVisibleItems;
    if (targets.count == 0) return;
    NSOpenPanel *op = [NSOpenPanel openPanel];
    op.canChooseFiles = NO; op.canChooseDirectories = YES; op.canCreateDirectories = YES;
    op.prompt = FLStr(@"批量转换到此文件夹", @"Convert Here");
    op.title = [NSString stringWithFormat:FLStr(@"批量转换 / 缩放 %lu 张照片", @"Batch Convert / Resize %lu Photos"), (unsigned long)targets.count];

    NSView *acc = [[NSView alloc] initWithFrame:NSMakeRect(0, 0, 360, 108)];
    NSTextField *fLbl = [NSTextField labelWithString:FLStr(@"格式：", @"Format:")];
    fLbl.frame = NSMakeRect(8, 76, 72, 18); fLbl.alignment = NSTextAlignmentRight;
    NSPopUpButton *fPop = [[NSPopUpButton alloc] initWithFrame:NSMakeRect(84, 73, 110, 24) pullsDown:NO];
    [fPop addItemsWithTitles:@[@"JPEG", @"PNG", @"TIFF"]];
    NSTextField *eLbl = [NSTextField labelWithString:FLStr(@"长边：", @"Max Edge:")];
    eLbl.frame = NSMakeRect(200, 76, 62, 18); eLbl.alignment = NSTextAlignmentRight;
    NSTextField *eField = [[NSTextField alloc] initWithFrame:NSMakeRect(266, 74, 78, 22)];
    eField.placeholderString = FLStr(@"原尺寸", @"Original");
    NSButton *chkStrip = [NSButton checkboxWithTitle:FLStr(@"移除 EXIF 与 GPS 隐私信息", @"Strip EXIF & GPS") target:nil action:nil];
    chkStrip.frame = NSMakeRect(84, 42, 260, 20);
    NSButton *chkBorder = [NSButton checkboxWithTitle:FLStr(@"批量添加白色 EXIF 相框", @"Add EXIF Gallery Border") target:nil action:nil];
    chkBorder.frame = NSMakeRect(84, 14, 260, 20);
    for (NSView *v in @[fLbl, fPop, eLbl, eField, chkStrip, chkBorder]) [acc addSubview:v];
    op.accessoryView = acc;

    [op beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse resp) {
        if (resp != NSModalResponseOK || !op.URL) return;
        FLExportOptions *opt = [[FLExportOptions alloc] init];
        opt.format = (FLExportFormat)fPop.indexOfSelectedItem;
        opt.jpegQuality = 0.90;
        opt.maxEdge = MAX(0, eField.integerValue);
        opt.stripMetadata = (chkStrip.state == NSControlStateValueOn);
        opt.addExifBorder = (chkBorder.state == NSControlStateValueOn);
        NSString *ext = (opt.format == FLExportPNG) ? @"png" : (opt.format == FLExportTIFF ? @"tiff" : @"jpg");
        [self showToast:FLStr(@"正在批量转换…", @"Converting…")];
        dispatch_async(dispatch_get_global_queue(QOS_CLASS_USER_INITIATED, 0), ^{
            NSInteger okCount = 0;
            for (FLPhotoItem *it in targets) {
                NSString *name = [[it.fileName stringByDeletingPathExtension] stringByAppendingPathExtension:ext];
                NSURL *dst = [op.URL URLByAppendingPathComponent:name];
                if ([FLExporter exportURL:it.url toURL:dst options:opt error:nil]) okCount++;
            }
            dispatch_async(dispatch_get_main_queue(), ^{
                [self showToast:[NSString stringWithFormat:FLStr(@"批量转换完成：%ld 张", @"Converted %ld Photos"), (long)okCount]];
            });
        });
    }];
}

- (void)setAsWallpaper:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    NSScreen *sc = self.window.screen ?: [NSScreen mainScreen];
    NSError *err = nil;
    if (sc && [[NSWorkspace sharedWorkspace] setDesktopImageURL:it.url forScreen:sc options:@{} error:&err]) {
        [self showToast:FLStr(@"已设为桌面壁纸", @"Set as Desktop Wallpaper")];
    } else if (err) {
        [[NSAlert alertWithError:err] beginSheetModalForWindow:self.window completionHandler:nil];
    }
}

- (void)toggleFilmstrip:(id)sender {
    FLPrefs.showFilmstrip = !FLPrefs.showFilmstrip;
    [self layoutStageViews];
    [self syncToolbarState];
}

- (void)setFilmstripDock:(FLDockPosition)dock {
    FLPrefs.filmstripDock = dock;
    FLPrefs.showFilmstrip = YES;
    [self layoutStageViews];
    [self syncToolbarState];
}

- (void)toggleInfoPanel:(id)sender {
    FLPrefs.showInfoPanel = !FLPrefs.showInfoPanel;
    [self layoutStageViews];
    [self syncToolbarState];
}

- (void)toggleHistogram:(id)sender {
    FLPrefs.showHistogram = !FLPrefs.showHistogram;
    self.canvasView.showHistogram = FLPrefs.showHistogram;
    [self syncToolbarState];
}

- (void)toggleSlideshow:(id)sender {
    if (self.slideshowRunning) {
        [self stopSlideshow];
        [self showToast:FLStr(@"幻灯片已暂停", @"Slideshow Paused")];
    } else {
        if (self.mutableVisibleItems.count < 2) return;
        self.slideshowRunning = YES;
        [self syncToolbarState];
        [self showToast:FLStr(@"开始幻灯片放映 (3s)", @"Slideshow Started (3s)")];
        __weak typeof(self) weakSelf = self;
        self.slideshowTimer = [NSTimer scheduledTimerWithTimeInterval:3.0 repeats:YES block:^(NSTimer * _Nonnull timer) {
            [weakSelf stepBy:1];
        }];
    }
}

- (void)stopSlideshow {
    self.slideshowRunning = NO;
    [self.slideshowTimer invalidate];
    self.slideshowTimer = nil;
    [self syncToolbarState];
}

- (void)rotateCW:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    it.rotation = (it.rotation + 90) % 360;
    self.canvasView.rotationCW = it.rotation;
    [self showToast:[NSString stringWithFormat:FLStr(@"旋转 %ld°（按 ⌘S 保存）", @"Rotated %ld° (⌘S to Save)"), (long)it.rotation]];
}

- (void)rotateCCW:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    it.rotation = (it.rotation + 270) % 360;
    self.canvasView.rotationCW = it.rotation;
    [self showToast:[NSString stringWithFormat:FLStr(@"旋转 %ld°（按 ⌘S 保存）", @"Rotated %ld° (⌘S to Save)"), (long)it.rotation]];
}

- (void)saveRotation:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it || it.rotation % 360 == 0) return;
    NSError *err = nil;
    if ([FLImageLoader saveRotatedImageAtURL:it.url degreesCW:it.rotation error:&err]) {
        it.rotation = 0;
        [self loadCurrentPhotoResetZoom:NO];
        [self showToast:FLStr(@"已保存旋转修改", @"Rotation Saved")];
    } else if (err) {
        NSAlert *a = [NSAlert alertWithError:err];
        [a beginSheetModalForWindow:self.window completionHandler:nil];
    }
}

- (void)exportCurrentDialog:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;

    NSSavePanel *sp = [NSSavePanel savePanel];
    sp.title = FLStr(@"导出照片", @"Export Photo");
    NSString *stem = [it.fileName stringByDeletingPathExtension];
    sp.nameFieldStringValue = [stem stringByAppendingString:@"-export.jpg"];

    // Accessory view: Format, Quality, Max Edge, EXIF Border, Watermark, Strip Metadata
    NSView *acc = [[NSView alloc] initWithFrame:NSMakeRect(0, 0, 380, 168)];
    NSPopUpButton *fmtPopup = [[NSPopUpButton alloc] initWithFrame:NSMakeRect(92, 134, 120, 24) pullsDown:NO];
    [fmtPopup addItemsWithTitles:@[@"JPEG", @"PNG", @"TIFF"]];
    NSTextField *fmtLbl = [NSTextField labelWithString:FLStr(@"格式：", @"Format:")];
    fmtLbl.frame = NSMakeRect(12, 137, 76, 18); fmtLbl.alignment = NSTextAlignmentRight;

    NSTextField *edgeLbl = [NSTextField labelWithString:FLStr(@"长边限制：", @"Max Edge:")];
    edgeLbl.frame = NSMakeRect(216, 137, 74, 18); edgeLbl.alignment = NSTextAlignmentRight;
    NSTextField *edgeField = [[NSTextField alloc] initWithFrame:NSMakeRect(294, 135, 72, 22)];
    edgeField.placeholderString = FLStr(@"原尺寸", @"Original");

    NSTextField *qLbl = [NSTextField labelWithString:FLStr(@"画质：", @"Quality:")];
    qLbl.frame = NSMakeRect(12, 104, 76, 18); qLbl.alignment = NSTextAlignmentRight;
    NSSlider *qSlider = [NSSlider sliderWithValue:92 minValue:50 maxValue:100 target:nil action:nil];
    qSlider.frame = NSMakeRect(92, 102, 220, 22);
    NSTextField *qVal = [NSTextField labelWithString:@"92%"];
    qVal.frame = NSMakeRect(318, 104, 48, 18);

    NSButton *chkBorder = [NSButton checkboxWithTitle:FLStr(@"添加白色 EXIF 参数相框", @"Add White EXIF Gallery Frame") target:nil action:nil];
    chkBorder.frame = NSMakeRect(92, 72, 270, 20);

    NSButton *chkStrip = [NSButton checkboxWithTitle:FLStr(@"移除 EXIF 与 GPS 隐私信息", @"Strip EXIF & GPS Metadata") target:nil action:nil];
    chkStrip.frame = NSMakeRect(92, 46, 270, 20);

    NSTextField *wmLbl = [NSTextField labelWithString:FLStr(@"水印文字：", @"Watermark:")];
    wmLbl.frame = NSMakeRect(12, 14, 76, 18); wmLbl.alignment = NSTextAlignmentRight;
    NSTextField *wmField = [[NSTextField alloc] initWithFrame:NSMakeRect(92, 12, 274, 22)];
    wmField.placeholderString = FLStr(@"可选，留空不加水印", @"Optional");

    for (NSView *v in @[fmtLbl, fmtPopup, edgeLbl, edgeField, qLbl, qSlider, qVal, chkBorder, chkStrip, wmLbl, wmField]) {
        [acc addSubview:v];
    }
    sp.accessoryView = acc;

    [sp beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse resp) {
        if (resp != NSModalResponseOK || !sp.URL) return;
        FLExportOptions *opt = [[FLExportOptions alloc] init];
        opt.format = (FLExportFormat)fmtPopup.indexOfSelectedItem;
        opt.jpegQuality = qSlider.doubleValue / 100.0;
        opt.maxEdge = MAX(0, edgeField.integerValue);
        opt.addExifBorder = (chkBorder.state == NSControlStateValueOn);
        opt.stripMetadata = (chkStrip.state == NSControlStateValueOn);
        opt.watermarkText = wmField.stringValue ?: @"";
        opt.rotationCW = it.rotation;
        NSError *err = nil;
        if ([FLExporter exportURL:it.url toURL:sp.URL options:opt error:&err]) {
            [self showToast:FLStr(@"导出成功", @"Exported")];
        } else if (err) {
            [[NSAlert alertWithError:err] beginSheetModalForWindow:self.window completionHandler:nil];
        }
    }];
}

- (void)exportFilteredToFolder:(id)sender {
    NSArray<FLPhotoItem *> *targets = self.mutableVisibleItems;
    if (targets.count == 0) return;
    NSOpenPanel *op = [NSOpenPanel openPanel];
    op.canChooseFiles = NO;
    op.canChooseDirectories = YES;
    op.canCreateDirectories = YES;
    op.prompt = FLStr(@"导出到此文件夹", @"Export Here");
    op.title = [NSString stringWithFormat:FLStr(@"批量导出 %lu 张原图（含 XMP）", @"Export %lu Originals (+ XMP)"), (unsigned long)targets.count];
    [op beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse resp) {
        if (resp != NSModalResponseOK || !op.URL) return;
        NSError *err = nil;
        NSInteger n = [FLExporter copyItems:targets toFolder:op.URL error:&err];
        [self showToast:[NSString stringWithFormat:FLStr(@"已复制 %ld 张照片", @"Copied %ld Photos"), (long)n]];
    }];
}

- (void)printCurrent:(id)sender {
    NSImage *img = self.canvasView.decoded.image;
    if (!img) return;
    if (self.currentItem.rotation % 360 != 0) {
        img = [FLImageLoader rotatedImage:img degreesCW:self.currentItem.rotation];
    }
    NSPrintInfo *pi = [[NSPrintInfo sharedPrintInfo] copy];
    pi.horizontalPagination = NSFitPagination;
    pi.verticalPagination = NSFitPagination;
    pi.horizontallyCentered = YES;
    pi.verticallyCentered = YES;
    NSImageView *iv = [[NSImageView alloc] initWithFrame:NSMakeRect(0, 0, pi.paperSize.width - 72, pi.paperSize.height - 72)];
    iv.image = img;
    iv.imageScaling = NSImageScaleProportionallyUpOrDown;
    NSPrintOperation *op = [NSPrintOperation printOperationWithView:iv printInfo:pi];
    [op runOperationModalForWindow:self.window delegate:nil didRunSelector:nil contextInfo:NULL];
}

- (void)trashCurrent:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    NSURL *trashedURL = nil;
    NSError *err = nil;
    if (![[NSFileManager defaultManager] trashItemAtURL:it.url resultingItemURL:&trashedURL error:&err]) {
        if (err) [[NSAlert alertWithError:err] beginSheetModalForWindow:self.window completionHandler:nil];
        return;
    }
    if (trashedURL) {
        [self.trashUndoStack addObject:@{ @"orig": it.url, @"trash": trashedURL }];
    }
    NSInteger oldIdx = self.currentIndex;
    [self.mutableAllItems removeObject:it];
    [self rebuildVisibleItemsKeepingURL:nil];
    if (self.mutableVisibleItems.count == 0) {
        [self showStartPage];
    } else {
        self.currentIndex = MIN(oldIdx, (NSInteger)self.mutableVisibleItems.count - 1);
        self.filmstripView.selectedIndex = self.currentIndex;
        [self loadCurrentPhotoResetZoom:YES];
    }
    [self showToast:FLStr(@"已移到废纸篓（⌘Z 可撤销）", @"Moved to Trash (⌘Z to Undo)")];
}

- (void)undoTrash:(id)sender {
    NSDictionary *rec = self.trashUndoStack.lastObject;
    if (!rec) { NSBeep(); return; }
    [self.trashUndoStack removeLastObject];
    NSURL *orig = rec[@"orig"], *trash = rec[@"trash"];
    NSError *err = nil;
    if ([[NSFileManager defaultManager] moveItemAtURL:trash toURL:orig error:&err]) {
        FLPhotoItem *restored = [FLPhotoItem itemWithURL:orig];
        [self.mutableAllItems addObject:restored];
        [self sortAllItems];
        [self rebuildVisibleItemsKeepingURL:orig];
        self.isShowingStartPage = NO;
        [self layoutStageViews];
        [self loadCurrentPhotoResetZoom:YES];
        [self showToast:FLStr(@"已从废纸篓放回", @"Restored from Trash")];
    }
}

- (void)revealInFinder:(id)sender {
    if (!self.currentItem) return;
    [[NSWorkspace sharedWorkspace] activateFileViewerSelectingURLs:@[self.currentItem.url]];
}

- (void)renameCurrent:(id)sender {
    FLPhotoItem *it = self.currentItem;
    if (!it) return;
    NSAlert *a = [[NSAlert alloc] init];
    a.messageText = FLStr(@"重命名照片", @"Rename Photo");
    [a addButtonWithTitle:FLStr(@"确定", @"OK")];
    [a addButtonWithTitle:FLStr(@"取消", @"Cancel")];
    NSTextField *tf = [[NSTextField alloc] initWithFrame:NSMakeRect(0, 0, 280, 24)];
    tf.stringValue = it.fileName;
    a.accessoryView = tf;
    [a beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse resp) {
        if (resp != NSAlertFirstButtonReturn) return;
        NSString *newName = [tf.stringValue stringByTrimmingCharactersInSet:[NSCharacterSet whitespaceAndNewlineCharacterSet]];
        if (newName.length == 0 || [newName isEqualToString:it.fileName]) return;
        NSURL *dst = [[it.url URLByDeletingLastPathComponent] URLByAppendingPathComponent:newName];
        NSError *err = nil;
        if ([[NSFileManager defaultManager] moveItemAtURL:it.url toURL:dst error:&err]) {
            // Also move XMP sidecar if present
            NSURL *oldXmp = [[it.url URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
            if ([[NSFileManager defaultManager] fileExistsAtPath:oldXmp.path]) {
                NSURL *newXmp = [[dst URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
                [[NSFileManager defaultManager] moveItemAtURL:oldXmp toURL:newXmp error:nil];
            }
            it.url = dst;
            it.fileName = newName;
            [self sortAllItems];
            [self rebuildVisibleItemsKeepingURL:dst];
            [self loadCurrentPhotoResetZoom:NO];
            [self showToast:FLStr(@"已重命名", @"Renamed")];
        } else if (err) {
            [[NSAlert alertWithError:err] beginSheetModalForWindow:self.window completionHandler:nil];
        }
    }];
}

- (void)copyCurrentImage:(id)sender {
    NSImage *img = self.canvasView.decoded.image;
    if (!img) return;
    NSPasteboard *pb = [NSPasteboard generalPasteboard];
    [pb clearContents];
    [pb writeObjects:@[img]];
    [self showToast:FLStr(@"已复制图片到剪贴板", @"Image Copied")];
}

- (void)openInExternalEditor:(id)sender {
    if (!self.currentItem) return;
    NSString *appPath = FLPrefs.editorAppPath;
    if (appPath.length > 0 && [[NSFileManager defaultManager] fileExistsAtPath:appPath]) {
        [[NSWorkspace sharedWorkspace] openFile:self.currentItem.url.path withApplication:appPath];
    } else {
        [[NSWorkspace sharedWorkspace] openURL:self.currentItem.url];
    }
}

- (void)toggleAlwaysOnTop:(id)sender {
    BOOL on = (self.window.level != NSFloatingWindowLevel);
    self.window.level = on ? NSFloatingWindowLevel : NSNormalWindowLevel;
    [self showToast:on ? FLStr(@"窗口已置顶", @"Always on Top: On") : FLStr(@"取消窗口置顶", @"Always on Top: Off")];
}

- (void)handleCmdW:(id)sender {
    if (FLPrefs.cmdWMode == FLCmdWCloseWindow || self.isShowingStartPage) {
        [self.window performClose:nil];
        return;
    }
    [self showStartPage];
}

#pragma mark - Keyboard Handling

- (BOOL)handleKeyDown:(NSEvent *)event {
    if ([self.window.firstResponder isKindOfClass:[NSTextView class]]) return NO;
    NSEventModifierFlags mods = event.modifierFlags & NSEventModifierFlagDeviceIndependentFlagsMask;
    NSString *ch = event.charactersIgnoringModifiers.lowercaseString ?: @"";
    unsigned short code = event.keyCode;

    if (mods == 0) {
        if (code == 123) { [self stepBy:-1]; return YES; } // Left
        if (code == 124) { [self stepBy:1]; return YES; }  // Right
        if (code == 126 && (FLPrefs.filmstripDock == FLDockLeft || FLPrefs.filmstripDock == FLDockRight)) {
            [self stepBy:-1]; return YES;
        }
        if (code == 125 && (FLPrefs.filmstripDock == FLDockLeft || FLPrefs.filmstripDock == FLDockRight)) {
            [self stepBy:1]; return YES;
        }
        if (code == 53) { // Esc
            if (self.slideshowRunning) { [self stopSlideshow]; return YES; }
            if (self.canvasView.compareCount > 0) { self.canvasView.compareCount = 0; [self syncToolbarState]; [self loadCurrentPhotoResetZoom:YES]; return YES; }
            if (self.canvasView.zoomScale > 1.05) { [self.canvasView fitToWindow]; return YES; }
            return NO;
        }
        if (code == 49) { [self toggleSlideshow:nil]; return YES; } // Space
        if (code == 36) { [self renameCurrent:nil]; return YES; }   // Return
        if ([ch isEqualToString:@"0"]) {
            if (!event.isARepeat) [self.canvasView beginZeroLoupeAtCurrentMouse];
            return YES;
        }
        if ([ch isEqualToString:@"1"]) { [self setRating:1]; return YES; }
        if ([ch isEqualToString:@"2"]) { [self setRating:2]; return YES; }
        if ([ch isEqualToString:@"3"]) { [self setRating:3]; return YES; }
        if ([ch isEqualToString:@"4"]) { [self setRating:4]; return YES; }
        if ([ch isEqualToString:@"5"]) { [self setRating:5]; return YES; }
        if ([ch isEqualToString:@"6"]) { [self setColorTag:1]; return YES; }
        if ([ch isEqualToString:@"7"]) { [self setColorTag:2]; return YES; }
        if ([ch isEqualToString:@"8"]) { [self setColorTag:3]; return YES; }
        if ([ch isEqualToString:@"9"]) { [self setColorTag:4]; return YES; }
        if ([ch isEqualToString:@"p"]) { [self togglePick:nil]; return YES; }
        if ([ch isEqualToString:@"f"]) { [self togglePickedFilter:nil]; return YES; }
        if ([ch isEqualToString:@"c"]) { [self toggleCompare:nil]; return YES; }
        if ([ch isEqualToString:@"j"]) { [self toggleClipping:nil]; return YES; }
        if ([ch isEqualToString:@"k"]) { [self toggleFocusPeaking:nil]; return YES; }
        if ([ch isEqualToString:@"t"]) { [self toggleFilmstrip:nil]; return YES; }
        if ([ch isEqualToString:@"i"]) { [self toggleInfoPanel:nil]; return YES; }
        if ([ch isEqualToString:@"h"]) { [self toggleHistogram:nil]; return YES; }
        if ([ch isEqualToString:@"r"]) { [self rotateCW:nil]; return YES; }
        if ([ch isEqualToString:@"l"]) { [self rotateCCW:nil]; return YES; }
    }
    if (mods == NSEventModifierFlagShift && [ch isEqualToString:@"c"]) {
        [self toggleCompare4:nil];
        return YES;
    }
    return NO;
}

- (BOOL)handleKeyUp:(NSEvent *)event {
    NSString *ch = event.charactersIgnoringModifiers.lowercaseString ?: @"";
    if ([ch isEqualToString:@"0"]) {
        [self.canvasView endZeroLoupe];
        return YES;
    }
    return NO;
}

@end
