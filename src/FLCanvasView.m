#import "FLCanvasView.h"

@interface FLCanvasView ()
@property (nonatomic, assign) BOOL isDragging;
@property (nonatomic, assign) BOOL isOptionZooming;
@property (nonatomic, assign) NSPoint dragStartPoint;
@property (nonatomic, assign) NSPoint dragStartPan;
@property (nonatomic, assign) CGFloat dragStartZoom;
@property (nonatomic, assign) BOOL zeroLoupeActive;
@property (nonatomic, assign) CGFloat preLoupeZoom;
@property (nonatomic, assign) NSPoint preLoupePan;
@property (nonatomic, strong, nullable) NSTimer *gifTimer;
@property (nonatomic, assign) NSUInteger gifFrameIndex;
@property (nonatomic, strong, nullable) NSImage *cachedTransformed;
@property (nonatomic, assign) NSInteger cachedRotation;
@property (nonatomic, assign) BOOL cachedFlipH;
@property (nonatomic, assign) BOOL cachedFlipV;
@property (nonatomic, strong, nullable) NSImage *cachedClipping;
@property (nonatomic, strong, nullable) NSImage *cachedPeaking;
@end

@implementation FLCanvasView

- (instancetype)initWithFrame:(NSRect)frameRect {
    self = [super initWithFrame:frameRect];
    if (self) {
        _zoomScale = 1.0;
        _panOffset = NSZeroPoint;
        _cachedRotation = -1;
        [self registerForDraggedTypes:@[NSFilenamesPboardType]];
    }
    return self;
}

- (void)dealloc {
    [self.gifTimer invalidate];
}

- (BOOL)acceptsFirstResponder { return YES; }

- (void)invalidateTransformCache {
    self.cachedTransformed = nil;
    self.cachedRotation = -1;
    self.cachedClipping = nil;
    self.cachedPeaking = nil;
}

- (void)setDecodedImage:(nullable FLDecodedImage *)decoded rotationCW:(NSInteger)rotation flipH:(BOOL)flipH flipV:(BOOL)flipV resetZoom:(BOOL)reset {
    [self.gifTimer invalidate];
    self.gifTimer = nil;
    self.gifFrameIndex = 0;
    self.decoded = decoded;
    _rotationCW = ((rotation % 360) + 360) % 360;
    _flipH = flipH;
    _flipV = flipV;
    [self invalidateTransformCache];
    self.zeroLoupeActive = NO;
    if (reset) {
        self.zoomScale = 1.0;
        self.panOffset = NSZeroPoint;
    }
    if (decoded.isAnimatedGIF && decoded.gifFrames.count > 1) {
        [self scheduleNextGIFFrame];
    }
    [self notifyZoom];
    [self setNeedsDisplay:YES];
}

- (void)setRotationCW:(NSInteger)rotationCW {
    _rotationCW = ((rotationCW % 360) + 360) % 360;
    [self invalidateTransformCache];
    [self setNeedsDisplay:YES];
}

- (void)setFlipH:(BOOL)flipH {
    _flipH = flipH;
    [self invalidateTransformCache];
    [self setNeedsDisplay:YES];
}

- (void)setFlipV:(BOOL)flipV {
    _flipV = flipV;
    [self invalidateTransformCache];
    [self setNeedsDisplay:YES];
}

- (void)setCompareCount:(NSInteger)compareCount {
    _compareCount = compareCount;
    self.zoomScale = 1.0;
    self.panOffset = NSZeroPoint;
    [self notifyZoom];
    [self setNeedsDisplay:YES];
}

- (void)setShowClipping:(BOOL)showClipping {
    _showClipping = showClipping;
    [self setNeedsDisplay:YES];
}

- (void)setShowFocusPeaking:(BOOL)showFocusPeaking {
    _showFocusPeaking = showFocusPeaking;
    [self setNeedsDisplay:YES];
}

- (void)setShowHistogram:(BOOL)showHistogram {
    _showHistogram = showHistogram;
    [self setNeedsDisplay:YES];
}

- (void)scheduleNextGIFFrame {
    [self.gifTimer invalidate];
    self.gifTimer = nil;
    if (!self.decoded.isAnimatedGIF || self.decoded.gifFrames.count < 2) return;
    NSUInteger idx = self.gifFrameIndex % self.decoded.gifFrames.count;
    NSTimeInterval delay = idx < self.decoded.gifDelays.count ? [self.decoded.gifDelays[idx] doubleValue] : 0.08;
    __weak typeof(self) weakSelf = self;
    self.gifTimer = [NSTimer scheduledTimerWithTimeInterval:MAX(0.02, delay) repeats:NO block:^(NSTimer * _Nonnull timer) {
        __strong typeof(weakSelf) self = weakSelf;
        if (!self || !self.decoded.isAnimatedGIF || self.decoded.gifFrames.count < 2) return;
        self.gifFrameIndex = (self.gifFrameIndex + 1) % self.decoded.gifFrames.count;
        [self invalidateTransformCache];
        [self setNeedsDisplay:YES];
        [self scheduleNextGIFFrame];
    }];
}

- (nullable NSImage *)currentDisplayImage {
    if (!self.decoded) return nil;
    NSImage *base = self.decoded.image;
    if (self.decoded.isAnimatedGIF && self.decoded.gifFrames.count > 0) {
        base = self.decoded.gifFrames[self.gifFrameIndex % self.decoded.gifFrames.count];
    }
    if (self.rotationCW == 0 && !self.flipH && !self.flipV) return base;
    if (self.cachedTransformed && self.cachedRotation == self.rotationCW && self.cachedFlipH == self.flipH && self.cachedFlipV == self.flipV) {
        return self.cachedTransformed;
    }
    self.cachedTransformed = [FLImageLoader transformedImage:base degreesCW:self.rotationCW flipH:self.flipH flipV:self.flipV];
    self.cachedRotation = self.rotationCW;
    self.cachedFlipH = self.flipH;
    self.cachedFlipV = self.flipV;
    return self.cachedTransformed;
}

- (NSRect)primarySlotRect {
    if (self.compareCount == 2) return NSMakeRect(0, 0, self.bounds.size.width * 0.5, self.bounds.size.height);
    if (self.compareCount == 4) return NSMakeRect(0, 0, self.bounds.size.width * 0.5, self.bounds.size.height * 0.5);
    return self.bounds;
}

- (NSRect)fitRectForImageSize:(CGSize)imgSize inBounds:(NSRect)b {
    if (imgSize.width <= 0 || imgSize.height <= 0 || b.size.width <= 0 || b.size.height <= 0) return NSZeroRect;
    CGFloat pad = (self.compareCount > 0) ? 6.0 : 12.0;
    CGFloat availW = MAX(10, b.size.width - pad * 2);
    CGFloat availH = MAX(10, b.size.height - pad * 2);
    CGFloat scale = MIN(availW / imgSize.width, availH / imgSize.height);
    CGFloat w = imgSize.width * scale;
    CGFloat h = imgSize.height * scale;
    return NSMakeRect(NSMidX(b) - w * 0.5, NSMidY(b) - h * 0.5, w, h);
}

- (CGFloat)actualPixelZoomRatio {
    NSImage *img = [self currentDisplayImage];
    if (!img || img.size.width <= 0) return 1.0;
    NSRect slot = [self primarySlotRect];
    NSRect fit = [self fitRectForImageSize:img.size inBounds:slot];
    CGFloat backing = self.window.backingScaleFactor > 0 ? self.window.backingScaleFactor : 1.0;
    CGFloat renderedPxW = fit.size.width * self.zoomScale * backing;
    return renderedPxW / img.size.width;
}

- (void)notifyZoom {
    if (self.onZoomChanged) self.onZoomChanged(self.actualPixelZoomRatio);
}

- (void)clampPan {
    if (self.zoomScale <= 1.001) {
        self.panOffset = NSZeroPoint;
        return;
    }
    NSImage *img = [self currentDisplayImage];
    if (!img) return;
    NSRect slot = [self primarySlotRect];
    NSRect fit = [self fitRectForImageSize:img.size inBounds:slot];
    CGFloat maxX = MAX(0, (fit.size.width * self.zoomScale - slot.size.width) * 0.5 + 40);
    CGFloat maxY = MAX(0, (fit.size.height * self.zoomScale - slot.size.height) * 0.5 + 40);
    self.panOffset = NSMakePoint(MAX(-maxX, MIN(maxX, self.panOffset.x)),
                                 MAX(-maxY, MIN(maxY, self.panOffset.y)));
}

- (void)fitToWindow {
    self.zoomScale = 1.0;
    self.panOffset = NSZeroPoint;
    [self notifyZoom];
    [self setNeedsDisplay:YES];
}

- (void)zoomToActualPixelsAtPoint:(NSPoint)viewPoint {
    NSImage *img = [self currentDisplayImage];
    if (!img || img.size.width <= 0) return;
    NSRect slot = [self primarySlotRect];
    NSRect fit = [self fitRectForImageSize:img.size inBounds:slot];
    CGFloat backing = self.window.backingScaleFactor > 0 ? self.window.backingScaleFactor : 1.0;
    CGFloat targetScale = img.size.width / MAX(1.0, fit.size.width * backing);
    targetScale = MAX(1.0, MIN(16.0, targetScale));
    CGFloat factor = targetScale / MAX(0.01, self.zoomScale);
    [self zoomByFactor:factor aroundPoint:viewPoint];
}

- (void)zoomByFactor:(CGFloat)factor aroundPoint:(NSPoint)viewPoint {
    CGFloat next = MAX(0.5, MIN(16.0, self.zoomScale * factor));
    if (fabs(next - 1.0) < 0.04) next = 1.0;
    CGFloat ratio = next / MAX(0.01, self.zoomScale);
    NSPoint center = NSMakePoint(NSMidX(self.bounds), NSMidY(self.bounds));
    CGFloat dx = viewPoint.x - center.x;
    CGFloat dy = viewPoint.y - center.y;
    self.panOffset = NSMakePoint((self.panOffset.x - dx) * ratio + dx,
                                 (self.panOffset.y - dy) * ratio + dy);
    self.zoomScale = next;
    [self clampPan];
    [self notifyZoom];
    [self setNeedsDisplay:YES];
}

- (void)beginZeroLoupeAtCurrentMouse {
    if (self.zeroLoupeActive || !self.decoded) return;
    self.zeroLoupeActive = YES;
    self.preLoupeZoom = self.zoomScale;
    self.preLoupePan = self.panOffset;
    NSPoint winPt = self.window.mouseLocationOutsideOfEventStream;
    NSPoint pt = [self convertPoint:winPt fromView:nil];
    if (!NSPointInRect(pt, self.bounds)) pt = NSMakePoint(NSMidX(self.bounds), NSMidY(self.bounds));
    [self zoomToActualPixelsAtPoint:pt];
}

- (void)endZeroLoupe {
    if (!self.zeroLoupeActive) return;
    self.zeroLoupeActive = NO;
    self.zoomScale = self.preLoupeZoom;
    self.panOffset = self.preLoupePan;
    [self notifyZoom];
    [self setNeedsDisplay:YES];
}

#pragma mark - Drawing

- (void)drawImage:(NSImage *)img inSlot:(NSRect)slot caption:(nullable NSString *)caption overlays:(BOOL)allowOverlays {
    if (!img) return;
    NSGraphicsContext *ngc = [NSGraphicsContext currentContext];
    [ngc saveGraphicsState];
    [[NSBezierPath bezierPathWithRect:slot] addClip];
    ngc.imageInterpolation = (self.actualPixelZoomRatio > 2.5) ? NSImageInterpolationNone : NSImageInterpolationHigh;

    NSRect fit = [self fitRectForImageSize:img.size inBounds:slot];
    CGFloat w = fit.size.width * self.zoomScale;
    CGFloat h = fit.size.height * self.zoomScale;
    NSRect drawRect = NSMakeRect(NSMidX(slot) - w * 0.5 + self.panOffset.x,
                                 NSMidY(slot) - h * 0.5 + self.panOffset.y,
                                 w, h);
    [img drawInRect:drawRect fromRect:NSZeroRect operation:NSCompositeSourceOver fraction:1.0];

    if (allowOverlays && self.showClipping) {
        if (!self.cachedClipping) self.cachedClipping = [FLImageLoader createClippingOverlayForImage:img];
        if (self.cachedClipping) {
            [self.cachedClipping drawInRect:drawRect fromRect:NSZeroRect operation:NSCompositeSourceOver fraction:0.85];
        }
    }
    if (allowOverlays && self.showFocusPeaking) {
        if (!self.cachedPeaking) self.cachedPeaking = [FLImageLoader createFocusPeakingOverlayForImage:img];
        if (self.cachedPeaking) {
            [self.cachedPeaking drawInRect:drawRect fromRect:NSZeroRect operation:NSCompositeSourceOver fraction:0.90];
        }
    }

    if (caption.length > 0) {
        NSDictionary *attrs = @{
            NSFontAttributeName: [NSFont systemFontOfSize:11 weight:NSFontWeightMedium],
            NSForegroundColorAttributeName: FLColorText(),
        };
        NSSize sz = [caption sizeWithAttributes:attrs];
        NSRect pill = NSMakeRect(NSMinX(slot) + 12, NSMaxY(slot) - 34, sz.width + 16, 22);
        [[NSColor colorWithSRGBRed:0 green:0 blue:0 alpha:0.68] setFill];
        [[NSBezierPath bezierPathWithRoundedRect:pill xRadius:6 yRadius:6] fill];
        [caption drawAtPoint:NSMakePoint(pill.origin.x + 8, pill.origin.y + 4) withAttributes:attrs];
    }
    [ngc restoreGraphicsState];
}

- (void)drawHistogramInRect:(NSRect)box {
    FLHistogramData *h = self.histogram;
    if (!h || h.maxCount == 0) return;
    [[NSColor colorWithSRGBRed:0.06 green:0.06 blue:0.08 alpha:0.84] setFill];
    NSBezierPath *bg = [NSBezierPath bezierPathWithRoundedRect:box xRadius:8 yRadius:8];
    [bg fill];
    [FLColorBorder() setStroke];
    bg.lineWidth = 1.0;
    [bg stroke];

    NSRect inner = NSInsetRect(box, 10, 10);
    CGContextRef ctx = [[NSGraphicsContext currentContext] CGContext];
    CGContextSaveGState(ctx);
    CGContextSetBlendMode(ctx, kCGBlendModeScreen);

    const uint32_t *channels[4] = { h.red, h.green, h.blue, h.luma };
    NSColor *colors[4] = {
        [NSColor colorWithSRGBRed:0.95 green:0.25 blue:0.25 alpha:0.70],
        [NSColor colorWithSRGBRed:0.22 green:0.85 blue:0.38 alpha:0.70],
        [NSColor colorWithSRGBRed:0.25 green:0.55 blue:0.98 alpha:0.75],
        [NSColor colorWithSRGBRed:0.85 green:0.85 blue:0.88 alpha:0.28],
    };
    CGFloat maxC = (CGFloat)h.maxCount;
    for (int c = 0; c < 4; c++) {
        CGContextBeginPath(ctx);
        CGContextMoveToPoint(ctx, NSMinX(inner), NSMinY(inner));
        for (int i = 0; i < 256; i++) {
            CGFloat x = NSMinX(inner) + (CGFloat)i / 255.0 * inner.size.width;
            CGFloat norm = MIN(1.0, (CGFloat)channels[c][i] / maxC);
            CGFloat y = NSMinY(inner) + pow(norm, 0.55) * inner.size.height;
            CGContextAddLineToPoint(ctx, x, y);
        }
        CGContextAddLineToPoint(ctx, NSMaxX(inner), NSMinY(inner));
        CGContextClosePath(ctx);
        CGContextSetFillColorWithColor(ctx, colors[c].CGColor);
        CGContextFillPath(ctx);
    }
    CGContextRestoreGState(ctx);
}

- (void)drawRect:(NSRect)dirtyRect {
    [FLColorBg() setFill];
    NSRectFill(self.bounds);

    NSImage *mainImg = [self currentDisplayImage];
    if (!mainImg) return;

    if (self.compareCount == 2 && self.compareImages.count >= 2) {
        CGFloat midX = floor(self.bounds.size.width * 0.5);
        NSRect leftSlot = NSMakeRect(0, 0, midX - 1, self.bounds.size.height);
        NSRect rightSlot = NSMakeRect(midX + 1, 0, self.bounds.size.width - midX - 1, self.bounds.size.height);
        [self drawImage:mainImg inSlot:leftSlot caption:(self.compareTitles.count > 0 ? self.compareTitles[0] : nil) overlays:YES];
        [self drawImage:self.compareImages[1].image inSlot:rightSlot caption:(self.compareTitles.count > 1 ? self.compareTitles[1] : nil) overlays:NO];
        [FLColorBorder() setFill];
        NSRectFill(NSMakeRect(midX - 1, 0, 2, self.bounds.size.height));
    } else if (self.compareCount == 4 && self.compareImages.count >= 2) {
        CGFloat midX = floor(self.bounds.size.width * 0.5);
        CGFloat midY = floor(self.bounds.size.height * 0.5);
        NSRect slots[4] = {
            NSMakeRect(0, midY + 1, midX - 1, self.bounds.size.height - midY - 1),
            NSMakeRect(midX + 1, midY + 1, self.bounds.size.width - midX - 1, self.bounds.size.height - midY - 1),
            NSMakeRect(0, 0, midX - 1, midY - 1),
            NSMakeRect(midX + 1, 0, self.bounds.size.width - midX - 1, midY - 1),
        };
        for (NSUInteger i = 0; i < MIN((NSUInteger)4, self.compareImages.count); i++) {
            NSImage *im = (i == 0) ? mainImg : self.compareImages[i].image;
            NSString *cap = i < self.compareTitles.count ? self.compareTitles[i] : nil;
            [self drawImage:im inSlot:slots[i] caption:cap overlays:(i == 0)];
        }
        [FLColorBorder() setFill];
        NSRectFill(NSMakeRect(midX - 1, 0, 2, self.bounds.size.height));
        NSRectFill(NSMakeRect(0, midY - 1, self.bounds.size.width, 2));
    } else {
        [self drawImage:mainImg inSlot:self.bounds caption:nil overlays:YES];
    }

    if (self.showHistogram && self.histogram) {
        NSRect hb = NSMakeRect(self.bounds.size.width - 234, self.bounds.size.height - 118, 220, 104);
        [self drawHistogramInRect:hb];
    }
}

#pragma mark - Mouse, Wheel, Pinch & Drag-Drop

- (void)mouseDown:(NSEvent *)event {
    [self.window makeFirstResponder:self];
    NSPoint pt = [self convertPoint:event.locationInWindow fromView:nil];
    if (event.clickCount == 2) {
        if (self.zoomScale > 1.05) {
            [self fitToWindow];
        } else {
            [self zoomToActualPixelsAtPoint:pt];
        }
        return;
    }
    self.dragStartPoint = pt;
    if ((event.modifierFlags & NSEventModifierFlagOption) != 0) {
        self.isOptionZooming = YES;
        self.dragStartZoom = self.zoomScale;
        return;
    }
    if (self.zoomScale > 1.01) {
        self.isDragging = YES;
        self.dragStartPan = self.panOffset;
        [[NSCursor closedHandCursor] push];
    }
}

- (void)mouseDragged:(NSEvent *)event {
    NSPoint pt = [self convertPoint:event.locationInWindow fromView:nil];
    if (self.isOptionZooming) {
        CGFloat dx = pt.x - self.dragStartPoint.x;
        CGFloat dy = pt.y - self.dragStartPoint.y;
        CGFloat delta = dx - dy * 0.5;
        CGFloat target = MAX(0.5, MIN(16.0, self.dragStartZoom * pow(2.0, delta / 160.0)));
        CGFloat factor = target / MAX(0.01, self.zoomScale);
        [self zoomByFactor:factor aroundPoint:NSMakePoint(NSMidX(self.bounds), NSMidY(self.bounds))];
        return;
    }
    if (self.isDragging) {
        self.panOffset = NSMakePoint(self.dragStartPan.x + (pt.x - self.dragStartPoint.x),
                                     self.dragStartPan.y + (pt.y - self.dragStartPoint.y));
        [self clampPan];
        [self setNeedsDisplay:YES];
    }
}

- (void)mouseUp:(NSEvent *)event {
    if (self.isDragging) {
        [NSCursor pop];
        self.isDragging = NO;
    }
    self.isOptionZooming = NO;
}

- (void)scrollWheel:(NSEvent *)event {
    if (FLPrefs.wheelNavigates && (event.modifierFlags & NSEventModifierFlagCommand) == 0) {
        if (fabs(event.scrollingDeltaY) > 1.5 && self.onStepPhoto) {
            static NSTimeInterval lastStep = 0;
            NSTimeInterval now = [NSDate timeIntervalSinceReferenceDate];
            if (now - lastStep > 0.14) {
                lastStep = now;
                self.onStepPhoto(event.scrollingDeltaY > 0 ? -1 : 1);
            }
        }
        return;
    }
    NSPoint pt = [self convertPoint:event.locationInWindow fromView:nil];
    CGFloat dy = event.hasPreciseScrollingDeltas ? event.scrollingDeltaY * 0.012 : event.scrollingDeltaY * 0.08;
    if (fabs(dy) > 0.001) {
        [self zoomByFactor:exp(dy) aroundPoint:pt];
    }
}

- (void)magnifyWithEvent:(NSEvent *)event {
    NSPoint pt = [self convertPoint:event.locationInWindow fromView:nil];
    [self zoomByFactor:(1.0 + event.magnification) aroundPoint:pt];
}

- (NSDragOperation)draggingEntered:(id<NSDraggingInfo>)sender {
    return NSDragOperationCopy;
}

- (BOOL)performDragOperation:(id<NSDraggingInfo>)sender {
    NSArray<NSString *> *paths = [[sender draggingPasteboard] propertyListForType:NSFilenamesPboardType];
    if (![paths isKindOfClass:[NSArray class]] || paths.count == 0) return NO;
    NSMutableArray<NSURL *> *urls = [NSMutableArray array];
    for (NSString *p in paths) [urls addObject:[NSURL fileURLWithPath:p]];
    if (self.onDropURLs) self.onDropURLs(urls);
    return YES;
}

@end
