#import "FLAppDelegate.h"

#pragma mark - Preferences Window

@interface FLPrefsWindowController : NSWindowController
@property (nonatomic, copy, nullable) void (^onPrefsChanged)(void);
@end

@interface FLPrefsWindowController ()
@property (nonatomic, strong) NSPopUpButton *sortPopup;
@property (nonatomic, strong) NSButton *sortDescCheck;
@property (nonatomic, strong) NSPopUpButton *dockPopup;
@property (nonatomic, strong) NSButton *wheelZoomRadio;
@property (nonatomic, strong) NSButton *wheelNavRadio;
@property (nonatomic, strong) NSButton *cmdWCloseRadio;
@property (nonatomic, strong) NSButton *cmdWStartRadio;
@property (nonatomic, strong) NSButton *keepRunningCheck;
@property (nonatomic, strong) NSTextField *editorLabel;
@end

@implementation FLPrefsWindowController

- (instancetype)init {
    NSWindow *w = [[NSWindow alloc] initWithContentRect:NSMakeRect(0, 0, 500, 340)
                                              styleMask:(NSWindowStyleMaskTitled | NSWindowStyleMaskClosable)
                                                backing:NSBackingStoreBuffered
                                                  defer:NO];
    w.title = FLStr(@"设置 — Flipic Lens Classic", @"Preferences — Flipic Lens Classic");
    w.backgroundColor = FLColorSurface();
    if (@available(macOS 10.14, *)) {
        w.appearance = [NSAppearance appearanceNamed:NSAppearanceNameDarkAqua];
    } else {
        w.appearance = [NSAppearance appearanceNamed:NSAppearanceNameVibrantDark];
    }
    w.releasedWhenClosed = NO;
    [w center];
    self = [super initWithWindow:w];
    if (self) {
        [self buildUI];
        [self reload];
    }
    return self;
}

- (NSTextField *)makeLabel:(NSString *)text {
    NSTextField *l = [NSTextField labelWithString:text];
    l.font = [NSFont systemFontOfSize:12.5 weight:NSFontWeightMedium];
    l.textColor = FLColorTextSecondary();
    l.alignment = NSTextAlignmentRight;
    l.translatesAutoresizingMaskIntoConstraints = NO;
    [l.widthAnchor constraintEqualToConstant:118].active = YES;
    return l;
}

- (void)buildUI {
    NSView *root = self.window.contentView;

    self.sortPopup = [[NSPopUpButton alloc] initWithFrame:NSZeroRect pullsDown:NO];
    [self.sortPopup addItemsWithTitles:@[
        FLStr(@"文件名", @"Filename"),
        FLStr(@"修改时间", @"Date Modified"),
        FLStr(@"创建时间", @"Date Created"),
        FLStr(@"文件大小", @"File Size"),
    ]];
    self.sortPopup.target = self; self.sortPopup.action = @selector(sortChanged:);

    self.sortDescCheck = [NSButton checkboxWithTitle:FLStr(@"倒序", @"Descending") target:self action:@selector(sortChanged:)];
    NSStackView *sortRow = [NSStackView stackViewWithViews:@[self.sortPopup, self.sortDescCheck]];
    sortRow.spacing = 10;

    self.dockPopup = [[NSPopUpButton alloc] initWithFrame:NSZeroRect pullsDown:NO];
    [self.dockPopup addItemsWithTitles:@[
        FLStr(@"底部横向", @"Bottom"),
        FLStr(@"左侧竖排", @"Left"),
        FLStr(@"右侧竖排", @"Right"),
    ]];
    self.dockPopup.target = self; self.dockPopup.action = @selector(dockChanged:);

    self.wheelZoomRadio = [NSButton radioButtonWithTitle:FLStr(@"缩放图片", @"Zoom Image") target:self action:@selector(wheelChanged:)];
    self.wheelNavRadio  = [NSButton radioButtonWithTitle:FLStr(@"切换上一张 / 下一张", @"Next / Previous Photo") target:self action:@selector(wheelChanged:)];
    NSStackView *wheelStack = [NSStackView stackViewWithViews:@[self.wheelZoomRadio, self.wheelNavRadio]];
    wheelStack.orientation = NSUserInterfaceLayoutOrientationVertical;
    wheelStack.alignment = NSLayoutAttributeLeading;
    wheelStack.spacing = 4;

    self.cmdWCloseRadio = [NSButton radioButtonWithTitle:FLStr(@"直接关闭窗口", @"Close the window immediately") target:self action:@selector(cmdWChanged:)];
    self.cmdWStartRadio = [NSButton radioButtonWithTitle:FLStr(@"先回到开始页（再按一次关闭）", @"Return to start page first") target:self action:@selector(cmdWChanged:)];
    NSStackView *cmdWStack = [NSStackView stackViewWithViews:@[self.cmdWCloseRadio, self.cmdWStartRadio]];
    cmdWStack.orientation = NSUserInterfaceLayoutOrientationVertical;
    cmdWStack.alignment = NSLayoutAttributeLeading;
    cmdWStack.spacing = 4;

    self.keepRunningCheck = [NSButton checkboxWithTitle:FLStr(@"关掉窗口后留在后台，再开图更快", @"Keep running in background after closing window") target:self action:@selector(keepChanged:)];

    self.editorLabel = [NSTextField labelWithString:FLStr(@"未设置", @"Not Set")];
    self.editorLabel.font = [NSFont systemFontOfSize:12];
    self.editorLabel.textColor = FLColorText();
    NSButton *chooseEd = [NSButton buttonWithTitle:FLStr(@"选择…", @"Choose…") target:self action:@selector(chooseEditor:)];
    chooseEd.bezelStyle = NSBezelStyleRounded; chooseEd.controlSize = NSControlSizeSmall;
    NSButton *clearEd = [NSButton buttonWithTitle:FLStr(@"清除", @"Clear") target:self action:@selector(clearEditor:)];
    clearEd.bezelStyle = NSBezelStyleRounded; clearEd.controlSize = NSControlSizeSmall;
    NSStackView *edRow = [NSStackView stackViewWithViews:@[self.editorLabel, chooseEd, clearEd]];
    edRow.spacing = 8;

    NSGridView *grid = [NSGridView gridViewWithViews:@[
        @[[self makeLabel:FLStr(@"排序方式：", @"Sort By:")], sortRow],
        @[[self makeLabel:FLStr(@"缩略图栏：", @"Filmstrip:")], self.dockPopup],
        @[[self makeLabel:FLStr(@"滚轮操作：", @"Scroll Wheel:")], wheelStack],
        @[[self makeLabel:FLStr(@"按 ⌘W 时：", @"Pressing ⌘W:")], cmdWStack],
        @[[self makeLabel:FLStr(@"后台常驻：", @"Background:")], self.keepRunningCheck],
        @[[self makeLabel:FLStr(@"外部编辑器：", @"External Editor:")], edRow],
    ]];
    grid.rowSpacing = 14;
    grid.columnSpacing = 12;
    grid.rowAlignment = NSGridRowAlignmentFirstBaseline;
    grid.translatesAutoresizingMaskIntoConstraints = NO;
    [root addSubview:grid];

    [NSLayoutConstraint activateConstraints:@[
        [grid.topAnchor constraintEqualToAnchor:root.topAnchor constant:24],
        [grid.leadingAnchor constraintEqualToAnchor:root.leadingAnchor constant:24],
        [grid.trailingAnchor constraintLessThanOrEqualToAnchor:root.trailingAnchor constant:-24],
    ]];
}

- (void)reload {
    [self.sortPopup selectItemAtIndex:FLPrefs.sortKey];
    self.sortDescCheck.state = FLPrefs.sortDescending ? NSControlStateValueOn : NSControlStateValueOff;
    [self.dockPopup selectItemAtIndex:FLPrefs.filmstripDock];
    self.wheelZoomRadio.state = FLPrefs.wheelNavigates ? NSControlStateValueOff : NSControlStateValueOn;
    self.wheelNavRadio.state = FLPrefs.wheelNavigates ? NSControlStateValueOn : NSControlStateValueOff;
    self.cmdWCloseRadio.state = (FLPrefs.cmdWMode == FLCmdWCloseWindow) ? NSControlStateValueOn : NSControlStateValueOff;
    self.cmdWStartRadio.state = (FLPrefs.cmdWMode == FLCmdWReturnStart) ? NSControlStateValueOn : NSControlStateValueOff;
    self.keepRunningCheck.state = FLPrefs.keepRunningInBackground ? NSControlStateValueOn : NSControlStateValueOff;
    NSString *ed = FLPrefs.editorAppPath;
    self.editorLabel.stringValue = ed.length ? [ed.lastPathComponent stringByDeletingPathExtension] : FLStr(@"未设置", @"Not Set");
}

- (void)sortChanged:(id)sender {
    FLPrefs.sortKey = (FLSortKey)self.sortPopup.indexOfSelectedItem;
    FLPrefs.sortDescending = (self.sortDescCheck.state == NSControlStateValueOn);
    if (self.onPrefsChanged) self.onPrefsChanged();
}

- (void)dockChanged:(id)sender {
    FLPrefs.filmstripDock = (FLDockPosition)self.dockPopup.indexOfSelectedItem;
    if (self.onPrefsChanged) self.onPrefsChanged();
}

- (void)wheelChanged:(NSButton *)sender {
    FLPrefs.wheelNavigates = (sender == self.wheelNavRadio);
    [self reload];
}

- (void)cmdWChanged:(NSButton *)sender {
    FLPrefs.cmdWMode = (sender == self.cmdWStartRadio) ? FLCmdWReturnStart : FLCmdWCloseWindow;
    [self reload];
}

- (void)keepChanged:(id)sender {
    FLPrefs.keepRunningInBackground = (self.keepRunningCheck.state == NSControlStateValueOn);
}

- (void)chooseEditor:(id)sender {
    NSOpenPanel *p = [NSOpenPanel openPanel];
    p.directoryURL = [NSURL fileURLWithPath:@"/Applications"];
    p.allowedFileTypes = @[@"app"];
    p.canChooseFiles = YES; p.canChooseDirectories = NO;
    [p beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse r) {
        if (r == NSModalResponseOK && p.URL) {
            FLPrefs.editorAppPath = p.URL.path;
            [self reload];
        }
    }];
}

- (void)clearEditor:(id)sender {
    FLPrefs.editorAppPath = nil;
    [self reload];
}

@end

#pragma mark - App Delegate

@interface FLAppDelegate ()
@property (nonatomic, strong, nullable) FLPrefsWindowController *prefsController;
@property (nonatomic, assign) BOOL openedFilesOnLaunch;
@end

@implementation FLAppDelegate

- (instancetype)init {
    self = [super init];
    if (self) {
        _controllers = [NSMutableArray array];
    }
    return self;
}

- (FLViewerWindowController *)activeController {
    for (FLViewerWindowController *vc in self.controllers) {
        if (vc.window.isKeyWindow) return vc;
    }
    for (FLViewerWindowController *vc in self.controllers) {
        if (vc.window.isVisible) return vc;
    }
    return [self newViewerWindow];
}

- (FLViewerWindowController *)newViewerWindow {
    FLViewerWindowController *vc = [[FLViewerWindowController alloc] init];
    [self.controllers addObject:vc];
    [[NSNotificationCenter defaultCenter] addObserverForName:NSWindowWillCloseNotification
                                                      object:vc.window
                                                       queue:[NSOperationQueue mainQueue]
                                                  usingBlock:^(NSNotification * _Nonnull note) {
        [self.controllers removeObject:vc];
    }];
    [vc showWindow:nil];
    return vc;
}

- (void)applicationDidFinishLaunching:(NSNotification *)notification {
    [self buildMainMenu];

    // Check for automated --selftest <outDir> <photosDir>
    NSArray<NSString *> *args = [[NSProcessInfo processInfo] arguments];
    NSUInteger stIdx = [args indexOfObject:@"--selftest"];
    if (stIdx != NSNotFound && stIdx + 2 < args.count) {
        NSString *outDir = args[stIdx + 1];
        NSString *photosDir = args[stIdx + 2];
        [self performSelector:@selector(runSelfTestArgs:) withObject:@[outDir, photosDir] afterDelay:0.25];
        return;
    }

    if (!self.openedFilesOnLaunch && self.controllers.count == 0) {
        [self newViewerWindow];
    }
}

- (void)application:(NSApplication *)sender openFiles:(NSArray<NSString *> *)filenames {
    self.openedFilesOnLaunch = YES;
    NSString *first = filenames.firstObject;
    if (first.length > 0) {
        FLViewerWindowController *vc = self.controllers.firstObject ?: [self newViewerWindow];
        [vc openURL:[NSURL fileURLWithPath:first]];
        [vc.window makeKeyAndOrderFront:nil];
    }
    [sender replyToOpenOrPrint:NSApplicationDelegateReplySuccess];
}

- (BOOL)applicationShouldTerminateAfterLastWindowClosed:(NSApplication *)sender {
    return !FLPrefs.keepRunningInBackground;
}

- (BOOL)applicationShouldHandleReopen:(NSApplication *)sender hasVisibleWindows:(BOOL)flag {
    if (!flag) {
        [self newViewerWindow];
    }
    return YES;
}

#pragma mark - Menu Bar

- (NSMenuItem *)addItemTo:(NSMenu *)m title:(NSString *)t action:(SEL)act key:(NSString *)k mods:(NSEventModifierFlags)mods target:(nullable id)target {
    NSMenuItem *it = [[NSMenuItem alloc] initWithTitle:t action:act keyEquivalent:k];
    if (mods != 0) it.keyEquivalentModifierMask = mods;
    it.target = target;
    [m addItem:it];
    return it;
}

- (void)buildMainMenu {
    NSMenu *main = [[NSMenu alloc] init];

    // App Menu
    NSMenuItem *appItem = [[NSMenuItem alloc] init];
    NSMenu *appMenu = [[NSMenu alloc] initWithTitle:@"Flipic Lens Classic"];
    [self addItemTo:appMenu title:FLStr(@"关于 Flipic Lens Classic", @"About Flipic Lens Classic") action:@selector(showAbout:) key:@"" mods:0 target:self];
    [appMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:appMenu title:FLStr(@"设置…", @"Preferences…") action:@selector(showPrefs:) key:@"," mods:NSEventModifierFlagCommand target:self];
    [appMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:appMenu title:FLStr(@"隐藏 Flipic Lens Classic", @"Hide Flipic Lens Classic") action:@selector(hide:) key:@"h" mods:NSEventModifierFlagCommand target:nil];
    [self addItemTo:appMenu title:FLStr(@"退出 Flipic Lens Classic", @"Quit Flipic Lens Classic") action:@selector(terminate:) key:@"q" mods:NSEventModifierFlagCommand target:nil];
    appItem.submenu = appMenu;
    [main addItem:appItem];

    // File Menu
    NSMenuItem *fileItem = [[NSMenuItem alloc] init];
    NSMenu *fileMenu = [[NSMenu alloc] initWithTitle:FLStr(@"文件", @"File")];
    [self addItemTo:fileMenu title:FLStr(@"新建窗口", @"New Window") action:@selector(menuNewWindow:) key:@"n" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:fileMenu title:FLStr(@"打开照片或文件夹…", @"Open Photo or Folder…") action:@selector(menuOpen:) key:@"o" mods:NSEventModifierFlagCommand target:self];
    [fileMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:fileMenu title:FLStr(@"导出照片 / EXIF 相框…", @"Export Photo / EXIF Frame…") action:@selector(menuExport:) key:@"e" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:fileMenu title:FLStr(@"批量转换 / 缩放当前列表…", @"Batch Convert / Resize Visible…") action:@selector(menuBatchConvert:) key:@"" mods:0 target:self];
    [self addItemTo:fileMenu title:FLStr(@"批量导出当前列表原图…", @"Export Visible Originals to Folder…") action:@selector(menuExportFolder:) key:@"e" mods:(NSEventModifierFlagCommand | NSEventModifierFlagShift) target:self];
    [self addItemTo:fileMenu title:FLStr(@"设为桌面壁纸", @"Set as Desktop Wallpaper") action:@selector(menuWallpaper:) key:@"" mods:0 target:self];
    [self addItemTo:fileMenu title:FLStr(@"保存旋转修改", @"Save Rotation") action:@selector(menuSaveRotation:) key:@"s" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:fileMenu title:FLStr(@"打印…", @"Print…") action:@selector(menuPrint:) key:@"p" mods:NSEventModifierFlagCommand target:self];
    [fileMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:fileMenu title:FLStr(@"在外部编辑器中打开", @"Open in External Editor") action:@selector(menuOpenEditor:) key:@"" mods:0 target:self];
    [self addItemTo:fileMenu title:FLStr(@"在 Finder 中显示", @"Reveal in Finder") action:@selector(menuReveal:) key:@"r" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:fileMenu title:FLStr(@"重命名…", @"Rename…") action:@selector(menuRename:) key:@"" mods:0 target:self];
    [self addItemTo:fileMenu title:FLStr(@"移到废纸篓", @"Move to Trash") action:@selector(menuTrash:) key:@"\b" mods:NSEventModifierFlagCommand target:self];
    [fileMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:fileMenu title:FLStr(@"关闭窗口", @"Close Window") action:@selector(menuCloseWindow:) key:@"w" mods:NSEventModifierFlagCommand target:self];
    fileItem.submenu = fileMenu;
    [main addItem:fileItem];

    // Edit Menu
    NSMenuItem *editItem = [[NSMenuItem alloc] init];
    NSMenu *editMenu = [[NSMenu alloc] initWithTitle:FLStr(@"编辑", @"Edit")];
    [self addItemTo:editMenu title:FLStr(@"撤销删除", @"Undo Trash") action:@selector(menuUndoTrash:) key:@"z" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:editMenu title:FLStr(@"复制图片", @"Copy Image") action:@selector(menuCopy:) key:@"c" mods:NSEventModifierFlagCommand target:self];
    [editMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:editMenu title:FLStr(@"顺时针旋转 90°", @"Rotate Right 90°") action:@selector(menuRotR:) key:@"]" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:editMenu title:FLStr(@"逆时针旋转 90°", @"Rotate Left 90°") action:@selector(menuRotL:) key:@"[" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:editMenu title:FLStr(@"水平翻转", @"Flip Horizontal") action:@selector(menuFlipH:) key:@"h" mods:(NSEventModifierFlagCommand | NSEventModifierFlagShift) target:self];
    [self addItemTo:editMenu title:FLStr(@"垂直翻转", @"Flip Vertical") action:@selector(menuFlipV:) key:@"v" mods:(NSEventModifierFlagCommand | NSEventModifierFlagShift) target:self];
    editItem.submenu = editMenu;
    [main addItem:editItem];

    // View Menu
    NSMenuItem *viewItem = [[NSMenuItem alloc] init];
    NSMenu *viewMenu = [[NSMenu alloc] initWithTitle:FLStr(@"显示", @"View")];
    [self addItemTo:viewMenu title:FLStr(@"放大", @"Zoom In") action:@selector(menuZoomIn:) key:@"=" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:viewMenu title:FLStr(@"缩小", @"Zoom Out") action:@selector(menuZoomOut:) key:@"-" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:viewMenu title:FLStr(@"适应窗口", @"Fit to Window") action:@selector(menuFit:) key:@"0" mods:NSEventModifierFlagCommand target:self];
    [self addItemTo:viewMenu title:FLStr(@"实际像素 (100%)", @"Actual Size (100%)") action:@selector(menuZoom100:) key:@"1" mods:NSEventModifierFlagCommand target:self];
    [viewMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:viewMenu title:FLStr(@"双图并排对比 (C)", @"2-Up Compare (C)") action:@selector(menuCompare:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"四图并排对比 (⇧C)", @"4-Up Compare (⇧C)") action:@selector(menuCompare4:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"过曝/暗部警示 (J)", @"Highlight/Shadow Clipping (J)") action:@selector(menuClipping:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"峰值对焦辅助 (K)", @"Focus Peaking (K)") action:@selector(menuPeaking:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"照片 EXIF 信息 (I)", @"Photo Info / EXIF (I)") action:@selector(menuInfo:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"直方图 (H)", @"Histogram (H)") action:@selector(menuHist:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"缩略图栏 (T)", @"Filmstrip (T)") action:@selector(menuFilmstrip:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"缩略图停靠：底部", @"Filmstrip: Bottom") action:@selector(menuDockBottom:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"缩略图停靠：左侧", @"Filmstrip: Left") action:@selector(menuDockLeft:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"缩略图停靠：右侧", @"Filmstrip: Right") action:@selector(menuDockRight:) key:@"" mods:0 target:self];
    [viewMenu addItem:[NSMenuItem separatorItem]];
    [self addItemTo:viewMenu title:FLStr(@"幻灯片放映 (Space)", @"Slideshow (Space)") action:@selector(menuSlideshow:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"窗口置顶", @"Always on Top") action:@selector(menuAlwaysOnTop:) key:@"" mods:0 target:self];
    [self addItemTo:viewMenu title:FLStr(@"切换全屏", @"Toggle Full Screen") action:@selector(toggleFullScreen:) key:@"f" mods:(NSEventModifierFlagCommand | NSEventModifierFlagControl) target:nil];
    viewItem.submenu = viewMenu;
    [main addItem:viewItem];

    // Culling Menu
    NSMenuItem *cullItem = [[NSMenuItem alloc] init];
    NSMenu *cullMenu = [[NSMenu alloc] initWithTitle:FLStr(@"挑片", @"Culling")];
    [self addItemTo:cullMenu title:FLStr(@"标记/取消挑中 (P)", @"Toggle Pick (P)") action:@selector(menuPick:) key:@"" mods:0 target:self];
    [self addItemTo:cullMenu title:FLStr(@"仅看已挑中 (F)", @"Show Picked Only (F)") action:@selector(menuFilterPicked:) key:@"" mods:0 target:self];
    [cullMenu addItem:[NSMenuItem separatorItem]];
    for (NSInteger s = 0; s <= 5; s++) {
        NSString *t = (s == 0) ? FLStr(@"筛选：全部星级", @"Filter: All Ratings")
                               : [NSString stringWithFormat:FLStr(@"筛选：≥ %ld 星", @"Filter: ≥ %ld Stars"), (long)s];
        NSMenuItem *fi = [self addItemTo:cullMenu title:t action:@selector(menuFilterStars:) key:@"" mods:0 target:self];
        fi.tag = s;
    }
    [cullMenu addItem:[NSMenuItem separatorItem]];
    NSArray<NSString *> *tagNames = @[FLStr(@"颜色筛选：全部", @"Color Filter: All"), FLStr(@"仅红色 (6)", @"Red Only (6)"), FLStr(@"仅黄色 (7)", @"Yellow Only (7)"), FLStr(@"仅绿色 (8)", @"Green Only (8)"), FLStr(@"仅蓝色 (9)", @"Blue Only (9)")];
    for (NSInteger t = 0; t <= 4; t++) {
        NSMenuItem *ci = [self addItemTo:cullMenu title:tagNames[t] action:@selector(menuFilterColor:) key:@"" mods:0 target:self];
        ci.tag = t;
    }
    cullItem.submenu = cullMenu;
    [main addItem:cullItem];

    // Window Menu
    NSMenuItem *winItem = [[NSMenuItem alloc] init];
    NSMenu *winMenu = [[NSMenu alloc] initWithTitle:FLStr(@"窗口", @"Window")];
    [self addItemTo:winMenu title:FLStr(@"最小化", @"Minimize") action:@selector(performMiniaturize:) key:@"m" mods:NSEventModifierFlagCommand target:nil];
    winItem.submenu = winMenu;
    [main addItem:winItem];

    NSApp.mainMenu = main;
    NSApp.windowsMenu = winMenu;
}

#pragma mark - Menu Actions

- (void)showAbout:(id)sender {
    NSString *ver = [[NSBundle mainBundle] objectForInfoDictionaryKey:@"CFBundleShortVersionString"] ?: @"1.0.0";
    NSAlert *a = [[NSAlert alloc] init];
    a.messageText = [NSString stringWithFormat:@"Flipic Lens Classic %@", ver];
    a.informativeText = FLStr(
        @"专为 macOS 10.13 High Sierra – macOS 11 旧系统打造的纯原生轻量极速看图与挑片版。\n\n支持 RAW / HEIC / GIF、XMP 评星与挑中筛选、并排对比、实时直方图、EXIF 信息与相框导出。\n官网：https://flipic.app",
        @"Native lightweight photo viewer & culler crafted for macOS 10.13 High Sierra through macOS 11.\n\nSupports RAW / HEIC / GIF, XMP ratings & pick filtering, 2-up compare, live histogram, EXIF inspector and gallery border export.\nhttps://flipic.app");
    [a runModal];
}

- (void)showPrefs:(id)sender {
    if (!self.prefsController) {
        self.prefsController = [[FLPrefsWindowController alloc] init];
        __weak typeof(self) weakSelf = self;
        self.prefsController.onPrefsChanged = ^{
            for (FLViewerWindowController *vc in weakSelf.controllers) {
                [vc applySortFromPrefs];
                [vc setFilmstripDock:FLPrefs.filmstripDock];
            }
        };
    }
    [self.prefsController reload];
    [self.prefsController showWindow:nil];
    [self.prefsController.window makeKeyAndOrderFront:nil];
}

- (void)menuNewWindow:(id)s     { [self newViewerWindow]; }
- (void)menuOpen:(id)s          { [[self activeController] openFolderOrFilePanel:s]; }
- (void)menuExport:(id)s        { [[self activeController] exportCurrentDialog:s]; }
- (void)menuBatchConvert:(id)s  { [[self activeController] batchConvertDialog:s]; }
- (void)menuWallpaper:(id)s     { [[self activeController] setAsWallpaper:s]; }
- (void)menuExportFolder:(id)s  { [[self activeController] exportFilteredToFolder:s]; }
- (void)menuSaveRotation:(id)s  { [[self activeController] saveRotation:s]; }
- (void)menuPrint:(id)s         { [[self activeController] printCurrent:s]; }
- (void)menuOpenEditor:(id)s    { [[self activeController] openInExternalEditor:s]; }
- (void)menuReveal:(id)s        { [[self activeController] revealInFinder:s]; }
- (void)menuRename:(id)s        { [[self activeController] renameCurrent:s]; }
- (void)menuTrash:(id)s         { [[self activeController] trashCurrent:s]; }
- (void)menuUndoTrash:(id)s     { [[self activeController] undoTrash:s]; }
- (void)menuCopy:(id)s          { [[self activeController] copyCurrentImage:s]; }
- (void)menuRotR:(id)s          { [[self activeController] rotateCW:s]; }
- (void)menuRotL:(id)s          { [[self activeController] rotateCCW:s]; }
- (void)menuFlipH:(id)s         { [[self activeController] flipHorizontal:s]; }
- (void)menuFlipV:(id)s         { [[self activeController] flipVertical:s]; }
- (void)menuCompare:(id)s       { [[self activeController] toggleCompare:s]; }
- (void)menuCompare4:(id)s      { [[self activeController] toggleCompare4:s]; }
- (void)menuClipping:(id)s      { [[self activeController] toggleClipping:s]; }
- (void)menuPeaking:(id)s       { [[self activeController] toggleFocusPeaking:s]; }
- (void)menuInfo:(id)s          { [[self activeController] toggleInfoPanel:s]; }
- (void)menuHist:(id)s          { [[self activeController] toggleHistogram:s]; }
- (void)menuFilmstrip:(id)s     { [[self activeController] toggleFilmstrip:s]; }
- (void)menuDockBottom:(id)s    { [[self activeController] setFilmstripDock:FLDockBottom]; }
- (void)menuDockLeft:(id)s      { [[self activeController] setFilmstripDock:FLDockLeft]; }
- (void)menuDockRight:(id)s     { [[self activeController] setFilmstripDock:FLDockRight]; }
- (void)menuSlideshow:(id)s     { [[self activeController] toggleSlideshow:s]; }
- (void)menuAlwaysOnTop:(id)s   { [[self activeController] toggleAlwaysOnTop:s]; }
- (void)menuPick:(id)s          { [[self activeController] togglePick:s]; }
- (void)menuFilterPicked:(id)s  { [[self activeController] togglePickedFilter:s]; }
- (void)menuFilterStars:(NSMenuItem *)s { [[self activeController] setMinRatingFilter:s.tag]; }
- (void)menuFilterColor:(NSMenuItem *)s { [[self activeController] setColorTagFilter:s.tag]; }

- (void)menuZoomIn:(id)s {
    FLCanvasView *cv = [self activeController].canvasView;
    [cv zoomByFactor:1.35 aroundPoint:NSMakePoint(NSMidX(cv.bounds), NSMidY(cv.bounds))];
}
- (void)menuZoomOut:(id)s {
    FLCanvasView *cv = [self activeController].canvasView;
    [cv zoomByFactor:(1.0 / 1.35) aroundPoint:NSMakePoint(NSMidX(cv.bounds), NSMidY(cv.bounds))];
}
- (void)menuFit:(id)s { [[self activeController].canvasView fitToWindow]; }
- (void)menuZoom100:(id)s {
    FLCanvasView *cv = [self activeController].canvasView;
    [cv zoomToActualPixelsAtPoint:NSMakePoint(NSMidX(cv.bounds), NSMidY(cv.bounds))];
}
- (void)menuCloseWindow:(id)s {
    NSWindow *kw = NSApp.keyWindow;
    if (!kw) return;
    for (FLViewerWindowController *vc in self.controllers) {
        if (vc.window == kw) {
            [vc handleCmdW:s];
            return;
        }
    }
    [kw performClose:nil];
}

#pragma mark - Built-in Automated Self-Test (--selftest <outDir> <photosDir>)

- (void)runSelfTestArgs:(NSArray<NSString *> *)pair {
    [self runSelfTestOutDir:pair[0] photosDir:pair[1]];
}

- (void)snapshotWindow:(NSWindow *)w toPath:(NSString *)path {
    [w layoutIfNeeded];
    NSView *v = w.contentView;
    [v layoutSubtreeIfNeeded];
    [w displayIfNeeded];
    [CATransaction flush];
    NSRect b = v.bounds;
    CGFloat scale = w.backingScaleFactor > 0 ? w.backingScaleFactor : 2.0;
    size_t pw = (size_t)ceil(b.size.width * scale);
    size_t ph = (size_t)ceil(b.size.height * scale);
    CGColorSpaceRef cs = CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef ctx = CGBitmapContextCreate(NULL, pw, ph, 8, 0, cs, kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    CGColorSpaceRelease(cs);
    if (!ctx) return;
    CGContextScaleCTM(ctx, scale, scale);
    [v.layer renderInContext:ctx];
    CGImageRef cg = CGBitmapContextCreateImage(ctx);
    CGContextRelease(ctx);
    if (!cg) return;
    CGImageDestinationRef dst = CGImageDestinationCreateWithURL((__bridge CFURLRef)[NSURL fileURLWithPath:path], kUTTypePNG, 1, NULL);
    if (dst) {
        CGImageDestinationAddImage(dst, cg, NULL);
        CGImageDestinationFinalize(dst);
        CFRelease(dst);
    }
    CGImageRelease(cg);
}

- (void)runSelfTestOutDir:(NSString *)outDir photosDir:(NSString *)photosDir {
    [[NSFileManager defaultManager] createDirectoryAtPath:outDir withIntermediateDirectories:YES attributes:nil error:nil];
    __block int pass = 0, fail = 0;
    void (^check)(BOOL, NSString *) = ^(BOOL ok, NSString *msg) {
        if (ok) { pass++; fprintf(stderr, "CLASSICTEST PASS: %s\n", msg.UTF8String); }
        else    { fail++; fprintf(stderr, "CLASSICTEST FAIL: %s\n", msg.UTF8String); }
    };

    FLViewerWindowController *vc = [self newViewerWindow];
    [vc.window orderFrontRegardless];

    // 1. Open folder
    [vc openURL:[NSURL fileURLWithPath:photosDir]];
    check(!vc.isShowingStartPage && vc.visibleItems.count >= 2,
          [NSString stringWithFormat:@"Opened folder (%lu photos)", (unsigned long)vc.visibleItems.count]);

    // Wait briefly for async image + EXIF + histogram + thumbnails
    [[NSRunLoop currentRunLoop] runUntilDate:[NSDate dateWithTimeIntervalSinceNow:0.8]];
    check(vc.canvasView.decoded != nil, @"Main image decoded");

    // 2. Enable EXIF panel + Histogram + Filmstrip, rate 4 stars (XMP), pick photo
    FLPrefs.showInfoPanel = YES;
    FLPrefs.showHistogram = YES;
    FLPrefs.showFilmstrip = YES;
    [vc setFilmstripDock:FLDockBottom];
    vc.canvasView.showHistogram = YES;
    if (vc.currentItem.rating != 0) [vc setRating:vc.currentItem.rating];
    if (vc.currentItem.picked) [vc togglePick:nil];
    [vc setRating:4];
    [vc togglePick:nil];
    [[NSRunLoop currentRunLoop] runUntilDate:[NSDate dateWithTimeIntervalSinceNow:0.6]];
    check(vc.currentItem.rating == 4, @"Star rating set to 4");
    check([FLCullingStore readXMPRatingForImageURL:vc.currentItem.url] == 4, @"XMP sidecar persisted rating=4");
    check(vc.currentItem.picked, @"Pick flag toggled on");
    check(vc.canvasView.histogram != nil && vc.canvasView.histogram.maxCount > 0, @"Live RGB histogram computed");
    [self snapshotWindow:vc.window toPath:[outDir stringByAppendingPathComponent:@"classic-main-zh.png"]];

    // 3. Test 2-up & 4-up Compare + Color Tag (XMP) + Clipping & Focus Peaking overlays
    [vc setColorTag:1];
    check(vc.currentItem.colorTag == 1 && [FLCullingStore readXMPColorTagForImageURL:vc.currentItem.url] == 1, @"XMP color tag persisted (Red)");
    [vc toggleClipping:nil];
    [vc toggleFocusPeaking:nil];
    check(vc.canvasView.showClipping && vc.canvasView.showFocusPeaking, @"Clipping (J) & Focus Peaking (K) toggled on");
    [vc toggleClipping:nil];
    [vc toggleFocusPeaking:nil];
    [vc setFilmstripDock:FLDockLeft];
    [vc toggleCompare4:nil];
    [[NSRunLoop currentRunLoop] runUntilDate:[NSDate dateWithTimeIntervalSinceNow:0.6]];
    check(vc.canvasView.compareCount == 4 && vc.canvasView.compareImages.count == 4, @"4-up Compare mode loaded 4 photos");
    [self snapshotWindow:vc.window toPath:[outDir stringByAppendingPathComponent:@"classic-compare4-left.png"]];
    [vc toggleCompare4:nil];
    [vc setFilmstripDock:FLDockBottom];

    // 4. Test Export with EXIF Border + Watermark
    FLExportOptions *opt = [[FLExportOptions alloc] init];
    opt.format = FLExportJPEG;
    opt.jpegQuality = 0.9;
    opt.maxEdge = 1200;
    opt.addExifBorder = YES;
    opt.watermarkText = @"Flipic Classic";
    NSURL *exportURL = [NSURL fileURLWithPath:[outDir stringByAppendingPathComponent:@"classic-export-border.jpg"]];
    BOOL expOK = [FLExporter exportURL:vc.currentItem.url toURL:exportURL options:opt error:nil];
    check(expOK && [[NSFileManager defaultManager] fileExistsAtPath:exportURL.path], @"Export with EXIF border & watermark succeeded");

    // 5. Test Picked filter
    [vc togglePickedFilter:nil];
    check(vc.pickedOnlyFilter && vc.visibleItems.count == 1, @"Picked-only filter narrowed list to 1");
    [vc togglePickedFilter:nil];

    // 6. Clean up XMP & pick state created during test
    [vc setRating:4]; // toggles back to 0
    [vc setColorTag:1]; // toggles back to 0
    [vc togglePick:nil];
    NSURL *xmp = [[vc.currentItem.url URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
    [[NSFileManager defaultManager] removeItemAtURL:xmp error:nil];

    // 7. Test Cmd+W two-choice behavior
    FLPrefs.cmdWMode = FLCmdWReturnStart;
    [vc handleCmdW:nil];
    check(vc.isShowingStartPage, @"Cmd+W (returnToStart) returns to Start Page");
    FLPrefs.cmdWMode = FLCmdWCloseWindow;
    [vc handleCmdW:nil];
    check(!vc.window.isVisible, @"Cmd+W (closeWindow) closes window cleanly");

    fprintf(stderr, "CLASSICTEST summary: pass=%d fail=%d\n", pass, fail);
    exit(fail == 0 ? 0 : 1);
}

@end
