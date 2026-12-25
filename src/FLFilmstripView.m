#import "FLFilmstripView.h"

@interface FLFilmstripContentView : NSView
@property (nonatomic, weak) FLFilmstripView *owner;
@end

@interface FLFilmstripView ()
@property (nonatomic, strong) NSScrollView *scrollView;
@property (nonatomic, strong) FLFilmstripContentView *contentView;
@property (nonatomic, strong) NSMutableDictionary<NSString *, NSImage *> *loadedThumbs;
@property (nonatomic, strong) NSMutableSet<NSString *> *pendingThumbs;
@end

@implementation FLFilmstripView

- (instancetype)initWithFrame:(NSRect)frameRect {
    self = [super initWithFrame:frameRect];
    if (self) {
        _loadedThumbs = [NSMutableDictionary dictionary];
        _pendingThumbs = [NSMutableSet set];
        _items = @[];
        _selectedIndex = -1;

        _scrollView = [[NSScrollView alloc] initWithFrame:self.bounds];
        _scrollView.autoresizingMask = NSViewWidthSizable | NSViewHeightSizable;
        _scrollView.drawsBackground = YES;
        _scrollView.backgroundColor = FLColorSurface();
        _scrollView.hasHorizontalScroller = YES;
        _scrollView.hasVerticalScroller = NO;
        _scrollView.scrollerStyle = NSScrollerStyleOverlay;
        _scrollView.borderType = NSNoBorder;

        _contentView = [[FLFilmstripContentView alloc] initWithFrame:self.bounds];
        _contentView.owner = self;
        _scrollView.documentView = _contentView;
        [self addSubview:_scrollView];
    }
    return self;
}

- (BOOL)isVertical {
    return self.dockPosition == FLDockLeft || self.dockPosition == FLDockRight;
}

- (CGFloat)cellWidth  { return self.isVertical ? 96.0 : 88.0; }
- (CGFloat)cellHeight { return self.isVertical ? 76.0 : 72.0; }
- (CGFloat)cellGap    { return 8.0; }
- (CGFloat)padding    { return 10.0; }

- (void)setDockPosition:(FLDockPosition)dockPosition {
    _dockPosition = dockPosition;
    self.scrollView.hasHorizontalScroller = !self.isVertical;
    self.scrollView.hasVerticalScroller = self.isVertical;
    [self updateContentSize];
    [self scrollToSelected];
}

- (void)reloadItems:(NSArray<FLPhotoItem *> *)items selectedIndex:(NSInteger)index {
    self.items = items ?: @[];
    self.selectedIndex = index;
    [self updateContentSize];
    [self.contentView setNeedsDisplay:YES];
    [self scrollToSelected];
}

- (void)setSelectedIndex:(NSInteger)selectedIndex {
    _selectedIndex = selectedIndex;
    [self.contentView setNeedsDisplay:YES];
    [self scrollToSelected];
}

- (void)resizeSubviewsWithOldSize:(NSSize)oldSize {
    [super resizeSubviewsWithOldSize:oldSize];
    [self updateContentSize];
}

- (void)updateContentSize {
    NSInteger n = (NSInteger)self.items.count;
    if (self.isVertical) {
        CGFloat w = MAX(self.bounds.size.width, self.cellWidth + self.padding * 2);
        CGFloat h = MAX(self.bounds.size.height, self.padding * 2 + n * (self.cellHeight + self.cellGap));
        self.contentView.frame = NSMakeRect(0, 0, w, h);
    } else {
        CGFloat w = MAX(self.bounds.size.width, self.padding * 2 + n * (self.cellWidth + self.cellGap));
        CGFloat h = MAX(self.bounds.size.height, self.cellHeight + self.padding * 2);
        self.contentView.frame = NSMakeRect(0, 0, w, h);
    }
    [self.contentView setNeedsDisplay:YES];
}

- (NSRect)rectForIndex:(NSInteger)idx {
    if (self.isVertical) {
        CGFloat x = floor((self.contentView.bounds.size.width - self.cellWidth) * 0.5);
        CGFloat y = self.padding + idx * (self.cellHeight + self.cellGap);
        return NSMakeRect(x, y, self.cellWidth, self.cellHeight);
    } else {
        CGFloat x = self.padding + idx * (self.cellWidth + self.cellGap);
        CGFloat y = floor((self.contentView.bounds.size.height - self.cellHeight) * 0.5);
        return NSMakeRect(x, y, self.cellWidth, self.cellHeight);
    }
}

- (void)scrollToSelected {
    if (self.selectedIndex < 0 || self.selectedIndex >= (NSInteger)self.items.count) return;
    NSRect r = [self rectForIndex:self.selectedIndex];
    NSRect target = NSInsetRect(r, -24, -24);
    [self.contentView scrollRectToVisible:target];
}

- (void)requestThumbIfNeededForItem:(FLPhotoItem *)item {
    NSString *p = item.url.path;
    if (!p || self.loadedThumbs[p] || [self.pendingThumbs containsObject:p]) return;
    [self.pendingThumbs addObject:p];
    __weak typeof(self) weakSelf = self;
    [[FLImageLoader shared] loadThumbnailForURL:item.url maxEdge:200 completion:^(NSImage * _Nullable thumb) {
        __strong typeof(weakSelf) self = weakSelf;
        if (!self) return;
        [self.pendingThumbs removeObject:p];
        if (thumb) {
            self.loadedThumbs[p] = thumb;
            [self.contentView setNeedsDisplay:YES];
        }
    }];
}

@end

@implementation FLFilmstripContentView

- (BOOL)isFlipped { return YES; }

- (void)drawRect:(NSRect)dirtyRect {
    [FLColorSurface() setFill];
    NSRectFill(self.bounds);

    FLFilmstripView *o = self.owner;
    if (!o || o.items.count == 0) return;

    NSInteger count = (NSInteger)o.items.count;
    for (NSInteger i = 0; i < count; i++) {
        NSRect cell = [o rectForIndex:i];
        if (!NSIntersectsRect(cell, dirtyRect)) continue;
        FLPhotoItem *item = o.items[i];

        NSBezierPath *card = [NSBezierPath bezierPathWithRoundedRect:cell xRadius:6 yRadius:6];
        [FLColorSurfaceElevated() setFill];
        [card fill];

        NSImage *thumb = o.loadedThumbs[item.url.path ?: @""];
        if (thumb) {
            NSGraphicsContext *ngc = [NSGraphicsContext currentContext];
            [ngc saveGraphicsState];
            [[NSBezierPath bezierPathWithRoundedRect:NSInsetRect(cell, 2, 2) xRadius:4 yRadius:4] addClip];
            NSSize ts = thumb.size;
            NSRect box = NSInsetRect(cell, 2, 2);
            if (ts.width > 0 && ts.height > 0) {
                CGFloat scale = MAX(box.size.width / ts.width, box.size.height / ts.height);
                CGFloat dw = ts.width * scale, dh = ts.height * scale;
                NSRect dr = NSMakeRect(NSMidX(box) - dw * 0.5, NSMidY(box) - dh * 0.5, dw, dh);
                [thumb drawInRect:dr fromRect:NSZeroRect operation:NSCompositeSourceOver fraction:1.0 respectFlipped:YES hints:nil];
            }
            [ngc restoreGraphicsState];
        } else {
            [o requestThumbIfNeededForItem:item];
        }

        // Pick indicator (top-left green dot) & Color tag dot
        CGFloat dotX = NSMinX(cell) + 6;
        if (item.picked) {
            [FLColorGreen() setFill];
            [[NSBezierPath bezierPathWithOvalInRect:NSMakeRect(dotX, NSMinY(cell) + 6, 8, 8)] fill];
            dotX += 11;
        }
        NSColor *tagCol = [FLPhotoItem colorForTag:item.colorTag];
        if (tagCol) {
            [tagCol setFill];
            [[NSBezierPath bezierPathWithOvalInRect:NSMakeRect(dotX, NSMinY(cell) + 6, 8, 8)] fill];
        }

        // RAW pill (top-right)
        if (item.isRAW) {
            NSDictionary *ra = @{
                NSFontAttributeName: [NSFont systemFontOfSize:8.5 weight:NSFontWeightBold],
                NSForegroundColorAttributeName: [NSColor whiteColor],
            };
            NSRect pill = NSMakeRect(NSMaxX(cell) - 29, NSMinY(cell) + 5, 24, 13);
            [[NSColor colorWithSRGBRed:0.86 green:0.54 blue:0.12 alpha:0.92] setFill];
            [[NSBezierPath bezierPathWithRoundedRect:pill xRadius:3 yRadius:3] fill];
            [@"RAW" drawAtPoint:NSMakePoint(pill.origin.x + 2.5, pill.origin.y + 1) withAttributes:ra];
        }

        // Rating badge (bottom-left)
        if (item.rating > 0) {
            NSString *stars = [NSString stringWithFormat:@"%ld★", (long)item.rating];
            NSDictionary *sa = @{
                NSFontAttributeName: [NSFont systemFontOfSize:9.5 weight:NSFontWeightBold],
                NSForegroundColorAttributeName: FLColorGold(),
            };
            NSRect pill = NSMakeRect(NSMinX(cell) + 5, NSMaxY(cell) - 18, 24, 14);
            [[NSColor colorWithSRGBRed:0 green:0 blue:0 alpha:0.70] setFill];
            [[NSBezierPath bezierPathWithRoundedRect:pill xRadius:3 yRadius:3] fill];
            [stars drawAtPoint:NSMakePoint(pill.origin.x + 3.5, pill.origin.y + 0.5) withAttributes:sa];
        }

        // Selection border
        if (i == o.selectedIndex) {
            [FLColorAccent() setStroke];
            card.lineWidth = 2.5;
            [card stroke];
        } else {
            [FLColorBorder() setStroke];
            card.lineWidth = 1.0;
            [card stroke];
        }
    }
}

- (void)mouseDown:(NSEvent *)event {
    FLFilmstripView *o = self.owner;
    if (!o) return;
    NSPoint pt = [self convertPoint:event.locationInWindow fromView:nil];
    for (NSInteger i = 0; i < (NSInteger)o.items.count; i++) {
        if (NSPointInRect(pt, [o rectForIndex:i])) {
            if (o.onSelectIndex) o.onSelectIndex(i);
            return;
        }
    }
}

@end
