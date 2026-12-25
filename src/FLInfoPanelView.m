#import "FLInfoPanelView.h"

@interface FLFlippedDocView : NSView
@end
@implementation FLFlippedDocView
- (BOOL)isFlipped { return YES; }
@end

@interface FLInfoPanelView ()
@property (nonatomic, strong) NSScrollView *scrollView;
@property (nonatomic, strong) NSStackView *stack;
@property (nonatomic, strong) NSTextField *titleLabel;
@property (nonatomic, strong) NSTextField *summaryLabel;
@property (nonatomic, strong) NSStackView *rowsStack;
@property (nonatomic, strong) NSButton *exifCopyButton;
@property (nonatomic, copy) NSString *exifCopyText;
@end

@implementation FLInfoPanelView

- (instancetype)initWithFrame:(NSRect)frameRect {
    self = [super initWithFrame:frameRect];
    if (self) {
        _scrollView = [[NSScrollView alloc] initWithFrame:self.bounds];
        _scrollView.autoresizingMask = NSViewWidthSizable | NSViewHeightSizable;
        _scrollView.drawsBackground = YES;
        _scrollView.backgroundColor = FLColorSurface();
        _scrollView.hasVerticalScroller = YES;
        _scrollView.scrollerStyle = NSScrollerStyleOverlay;
        _scrollView.borderType = NSNoBorder;

        FLFlippedDocView *doc = [[FLFlippedDocView alloc] initWithFrame:NSMakeRect(0, 0, 260, 400)];
        doc.translatesAutoresizingMaskIntoConstraints = NO;

        _stack = [[NSStackView alloc] initWithFrame:NSZeroRect];
        _stack.orientation = NSUserInterfaceLayoutOrientationVertical;
        _stack.alignment = NSLayoutAttributeLeading;
        _stack.spacing = 10;
        _stack.edgeInsets = NSEdgeInsetsMake(14, 14, 16, 14);
        _stack.translatesAutoresizingMaskIntoConstraints = NO;

        _titleLabel = [NSTextField labelWithString:FLStr(@"照片信息", @"Photo Info")];
        _titleLabel.font = [NSFont systemFontOfSize:13 weight:NSFontWeightSemibold];
        _titleLabel.textColor = FLColorText();
        _titleLabel.lineBreakMode = NSLineBreakByTruncatingMiddle;
        _titleLabel.preferredMaxLayoutWidth = 232;

        _summaryLabel = [NSTextField labelWithString:@""];
        _summaryLabel.font = [NSFont monospacedDigitSystemFontOfSize:11.5 weight:NSFontWeightMedium];
        _summaryLabel.textColor = FLColorAccent();
        _summaryLabel.preferredMaxLayoutWidth = 232;

        _rowsStack = [[NSStackView alloc] initWithFrame:NSZeroRect];
        _rowsStack.orientation = NSUserInterfaceLayoutOrientationVertical;
        _rowsStack.alignment = NSLayoutAttributeLeading;
        _rowsStack.spacing = 7;

        _exifCopyButton = [NSButton buttonWithTitle:FLStr(@"复制拍摄参数", @"Copy EXIF") target:self action:@selector(copyExif:)];
        _exifCopyButton.bezelStyle = NSBezelStyleRounded;
        _exifCopyButton.controlSize = NSControlSizeSmall;

        [_stack addArrangedSubview:_titleLabel];
        [_stack addArrangedSubview:_summaryLabel];
        [_stack addArrangedSubview:_rowsStack];
        [_stack addArrangedSubview:_exifCopyButton];

        [doc addSubview:_stack];
        [NSLayoutConstraint activateConstraints:@[
            [_stack.topAnchor constraintEqualToAnchor:doc.topAnchor],
            [_stack.leadingAnchor constraintEqualToAnchor:doc.leadingAnchor],
            [_stack.trailingAnchor constraintEqualToAnchor:doc.trailingAnchor],
            [_stack.bottomAnchor constraintEqualToAnchor:doc.bottomAnchor],
            [doc.widthAnchor constraintEqualToConstant:260],
        ]];

        _scrollView.documentView = doc;
        [self addSubview:_scrollView];
    }
    return self;
}

- (void)drawRect:(NSRect)dirtyRect {
    [FLColorSurface() setFill];
    NSRectFill(self.bounds);
    [FLColorBorder() setFill];
    NSRectFill(NSMakeRect(0, 0, 1, self.bounds.size.height));
}

- (void)updateWithItem:(nullable FLPhotoItem *)item exif:(nullable FLExifInfo *)exif {
    for (NSView *v in [self.rowsStack.arrangedSubviews copy]) {
        [self.rowsStack removeArrangedSubview:v];
        [v removeFromSuperview];
    }
    if (!item || !exif) {
        self.titleLabel.stringValue = FLStr(@"照片信息", @"Photo Info");
        self.summaryLabel.stringValue = @"";
        self.exifCopyText = @"";
        return;
    }
    self.titleLabel.stringValue = item.fileName;
    self.summaryLabel.stringValue = exif.summaryBarString;
    self.summaryLabel.hidden = (exif.summaryBarString.length == 0);

    NSMutableArray<NSString *> *copyLines = [NSMutableArray array];
    [copyLines addObject:item.fileName];
    for (NSArray<NSString *> *pair in exif.detailRows) {
        NSString *k = pair[0], *v = pair[1];
        [copyLines addObject:[NSString stringWithFormat:@"%@: %@", k, v]];

        NSStackView *row = [[NSStackView alloc] initWithFrame:NSZeroRect];
        row.orientation = NSUserInterfaceLayoutOrientationHorizontal;
        row.alignment = NSLayoutAttributeFirstBaseline;
        row.spacing = 8;

        NSTextField *kl = [NSTextField labelWithString:k];
        kl.font = [NSFont systemFontOfSize:11.5];
        kl.textColor = FLColorTextSecondary();
        kl.alignment = NSTextAlignmentRight;
        kl.translatesAutoresizingMaskIntoConstraints = NO;
        [kl.widthAnchor constraintEqualToConstant:68].active = YES;

        NSTextField *vl = [NSTextField wrappingLabelWithString:v];
        vl.font = [NSFont monospacedDigitSystemFontOfSize:11.5 weight:NSFontWeightRegular];
        vl.textColor = FLColorText();
        vl.selectable = YES;
        vl.preferredMaxLayoutWidth = 154;

        [row addArrangedSubview:kl];
        [row addArrangedSubview:vl];
        [self.rowsStack addArrangedSubview:row];
    }
    self.exifCopyText = [copyLines componentsJoinedByString:@"\n"];
}

- (void)copyExif:(id)sender {
    if (self.exifCopyText.length == 0) return;
    NSPasteboard *pb = [NSPasteboard generalPasteboard];
    [pb clearContents];
    [pb setString:self.exifCopyText forType:NSPasteboardTypeString];
}

@end
