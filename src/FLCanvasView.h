#import <Cocoa/Cocoa.h>
#import "FLCore.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLCanvasView : NSView

@property (nonatomic, strong, nullable) FLDecodedImage *decoded;
@property (nonatomic, strong, nullable) FLDecodedImage *compareDecoded;
@property (nonatomic, copy, nullable) NSString *compareTitleLeft;
@property (nonatomic, copy, nullable) NSString *compareTitleRight;
@property (nonatomic, assign) BOOL compareMode;
@property (nonatomic, assign) NSInteger rotationCW;
@property (nonatomic, assign) CGFloat zoomScale;          // 1.0 = Fit to window
@property (nonatomic, assign) NSPoint panOffset;          // in view points
@property (nonatomic, assign) BOOL showHistogram;
@property (nonatomic, strong, nullable) FLHistogramData *histogram;
@property (nonatomic, assign, readonly) CGFloat actualPixelZoomRatio; // e.g. 1.0 = 100%

@property (nonatomic, copy, nullable) void (^onZoomChanged)(CGFloat pixelRatio);
@property (nonatomic, copy, nullable) void (^onDropURLs)(NSArray<NSURL *> *urls);
@property (nonatomic, copy, nullable) void (^onStepPhoto)(NSInteger delta);

- (void)setDecodedImage:(nullable FLDecodedImage *)decoded rotationCW:(NSInteger)rotation resetZoom:(BOOL)reset;
- (void)fitToWindow;
- (void)zoomToActualPixelsAtPoint:(NSPoint)viewPoint;
- (void)zoomByFactor:(CGFloat)factor aroundPoint:(NSPoint)viewPoint;
- (void)beginZeroLoupeAtCurrentMouse;
- (void)endZeroLoupe;

@end

NS_ASSUME_NONNULL_END
