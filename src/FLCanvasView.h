#import <Cocoa/Cocoa.h>
#import "FLCore.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLCanvasView : NSView

@property (nonatomic, strong, nullable) FLDecodedImage *decoded;
@property (nonatomic, copy, nullable) NSArray<FLDecodedImage *> *compareImages; // 2 or 4 items when compareCount > 0
@property (nonatomic, copy, nullable) NSArray<NSString *> *compareTitles;
@property (nonatomic, assign) NSInteger compareCount;     // 0 = single, 2 = 2-up, 4 = 4-up
@property (nonatomic, assign) NSInteger rotationCW;
@property (nonatomic, assign) BOOL flipH;
@property (nonatomic, assign) BOOL flipV;
@property (nonatomic, assign) BOOL showClipping;          // J: highlight/shadow clipping warning
@property (nonatomic, assign) BOOL showFocusPeaking;      // K: green focus peaking overlay
@property (nonatomic, assign) CGFloat zoomScale;          // 1.0 = Fit to window
@property (nonatomic, assign) NSPoint panOffset;          // in view points
@property (nonatomic, assign) BOOL showHistogram;
@property (nonatomic, strong, nullable) FLHistogramData *histogram;
@property (nonatomic, assign, readonly) CGFloat actualPixelZoomRatio; // e.g. 1.0 = 100%

@property (nonatomic, copy, nullable) void (^onZoomChanged)(CGFloat pixelRatio);
@property (nonatomic, copy, nullable) void (^onDropURLs)(NSArray<NSURL *> *urls);
@property (nonatomic, copy, nullable) void (^onStepPhoto)(NSInteger delta);

- (void)setDecodedImage:(nullable FLDecodedImage *)decoded rotationCW:(NSInteger)rotation flipH:(BOOL)flipH flipV:(BOOL)flipV resetZoom:(BOOL)reset;
- (void)fitToWindow;
- (void)zoomToActualPixelsAtPoint:(NSPoint)viewPoint;
- (void)zoomByFactor:(CGFloat)factor aroundPoint:(NSPoint)viewPoint;
- (void)beginZeroLoupeAtCurrentMouse;
- (void)endZeroLoupe;

@end

NS_ASSUME_NONNULL_END
