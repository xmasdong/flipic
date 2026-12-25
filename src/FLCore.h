#import <Cocoa/Cocoa.h>
#import <ImageIO/ImageIO.h>

NS_ASSUME_NONNULL_BEGIN

// Bilingual localization helper (follows macOS language or --lang override)
BOOL FLIsChinese(void);
NSString *FLStr(NSString *zh, NSString *en);

// Explicit dark-studio palette (100% consistent on macOS 10.13 through macOS 26)
NSColor *FLColorBg(void);
NSColor *FLColorSurface(void);
NSColor *FLColorSurfaceElevated(void);
NSColor *FLColorBorder(void);
NSColor *FLColorText(void);
NSColor *FLColorTextSecondary(void);
NSColor *FLColorAccent(void);
NSColor *FLColorGold(void);
NSColor *FLColorGreen(void);

typedef NS_ENUM(NSInteger, FLSortKey) {
    FLSortKeyName = 0,
    FLSortKeyModified = 1,
    FLSortKeyCreated = 2,
    FLSortKeySize = 3,
};

typedef NS_ENUM(NSInteger, FLDockPosition) {
    FLDockBottom = 0,
    FLDockLeft = 1,
    FLDockRight = 2,
};

typedef NS_ENUM(NSInteger, FLCmdWMode) {
    FLCmdWCloseWindow = 0,
    FLCmdWReturnStart = 1,
};

// Persisted user preferences
@interface FLPrefs : NSObject
@property (class, nonatomic) FLSortKey sortKey;
@property (class, nonatomic) BOOL sortDescending;
@property (class, nonatomic) FLDockPosition filmstripDock;
@property (class, nonatomic) BOOL showFilmstrip;
@property (class, nonatomic) BOOL showInfoPanel;
@property (class, nonatomic) BOOL showHistogram;
@property (class, nonatomic) FLCmdWMode cmdWMode;
@property (class, nonatomic) BOOL keepRunningInBackground;
@property (class, nonatomic) BOOL wheelNavigates;
@property (class, nonatomic, nullable) NSString *editorAppPath;
+ (NSArray<NSURL *> *)recentURLs;
+ (void)addRecentURL:(NSURL *)url;
+ (void)clearRecentURLs;
@end

// Supported image & RAW extension utilities
BOOL FLIsSupportedImageURL(NSURL *url);
BOOL FLIsRAWURL(NSURL *url);

@interface FLPhotoItem : NSObject
@property (nonatomic, strong) NSURL *url;
@property (nonatomic, copy) NSString *fileName;
@property (nonatomic, assign) unsigned long long fileSize;
@property (nonatomic, strong, nullable) NSDate *modifiedDate;
@property (nonatomic, strong, nullable) NSDate *createdDate;
@property (nonatomic, assign) NSInteger rating;     // 0..5 (synced with XMP sidecar)
@property (nonatomic, assign) NSInteger colorTag;   // 0=None, 1=Red(6), 2=Yellow(7), 3=Green(8), 4=Blue(9)
@property (nonatomic, assign) BOOL picked;          // P flag
@property (nonatomic, assign) NSInteger rotation;   // 0, 90, 180, 270 CW degrees
@property (nonatomic, assign) BOOL flipH;
@property (nonatomic, assign) BOOL flipV;
@property (nonatomic, readonly) BOOL isRAW;
+ (instancetype)itemWithURL:(NSURL *)url;
+ (nullable NSColor *)colorForTag:(NSInteger)tag;
+ (NSString *)nameForTag:(NSInteger)tag;
@end

// XMP sidecar (<basename>.xmp) + pick flags persistence
@interface FLCullingStore : NSObject
+ (NSInteger)readXMPRatingForImageURL:(NSURL *)imageURL;
+ (BOOL)writeXMPRating:(NSInteger)rating forImageURL:(NSURL *)imageURL;
+ (NSInteger)readXMPColorTagForImageURL:(NSURL *)imageURL;
+ (BOOL)writeXMPColorTag:(NSInteger)tag forImageURL:(NSURL *)imageURL;
+ (BOOL)isPickedURL:(NSURL *)imageURL;
+ (void)setPicked:(BOOL)picked forURL:(NSURL *)imageURL;
@end

// EXIF & Metadata info (includes Fujifilm RAF embedded-JPEG fallback)
@interface FLExifInfo : NSObject
@property (nonatomic, copy) NSString *camera;
@property (nonatomic, copy) NSString *lens;
@property (nonatomic, copy) NSString *focalLength;
@property (nonatomic, copy) NSString *aperture;
@property (nonatomic, copy) NSString *shutterSpeed;
@property (nonatomic, copy) NSString *iso;
@property (nonatomic, copy) NSString *exposureBias;
@property (nonatomic, copy) NSString *metering;
@property (nonatomic, copy) NSString *flash;
@property (nonatomic, copy) NSString *whiteBalance;
@property (nonatomic, copy) NSString *dateTaken;
@property (nonatomic, copy) NSString *colorProfile;
@property (nonatomic, copy) NSString *gpsString;
@property (nonatomic, assign) NSInteger pixelWidth;
@property (nonatomic, assign) NSInteger pixelHeight;
@property (nonatomic, assign) unsigned long long fileSize;
@property (nonatomic, copy) NSString *formatName;
@property (nonatomic, readonly) NSString *summaryBarString;
@property (nonatomic, readonly) NSArray<NSArray<NSString *> *> *detailRows;
+ (FLExifInfo *)extractFromURL:(NSURL *)url;
@end

// RGB + Luminance 256-bin histogram
@interface FLHistogramData : NSObject
@property (nonatomic, readonly) const uint32_t *red;
@property (nonatomic, readonly) const uint32_t *green;
@property (nonatomic, readonly) const uint32_t *blue;
@property (nonatomic, readonly) const uint32_t *luma;
@property (nonatomic, assign) uint32_t maxCount;
+ (nullable FLHistogramData *)computeFromCGImage:(CGImageRef)image;
@end

// Decoded image container (supports animated GIF frames too)
@interface FLDecodedImage : NSObject
@property (nonatomic, strong) NSImage *image;
@property (nonatomic, assign) CGSize pixelSize;
@property (nonatomic, strong, nullable) FLHistogramData *histogram;
@property (nonatomic, assign) BOOL isAnimatedGIF;
@property (nonatomic, copy, nullable) NSArray<NSImage *> *gifFrames;
@property (nonatomic, copy, nullable) NSArray<NSNumber *> *gifDelays;
@end

// Fast ImageIO loader with LRU cache + async prefetcher + thumbnail cache
@interface FLImageLoader : NSObject
+ (instancetype)shared;
- (void)clearCache;
- (void)loadImageForURL:(NSURL *)url
                maxEdge:(CGFloat)maxEdge
             completion:(void (^)(FLDecodedImage * _Nullable decoded))completion;
- (void)prefetchURLs:(NSArray<NSURL *> *)urls maxEdge:(CGFloat)maxEdge;
- (void)loadThumbnailForURL:(NSURL *)url
                    maxEdge:(CGFloat)maxEdge
                 completion:(void (^)(NSImage * _Nullable thumb))completion;
+ (nullable CGImageRef)createCGImageForURL:(NSURL *)url maxEdge:(CGFloat)maxEdge CF_RETURNS_RETAINED;
+ (NSImage *)rotatedImage:(NSImage *)image degreesCW:(NSInteger)degrees;
+ (NSImage *)transformedImage:(NSImage *)image degreesCW:(NSInteger)degrees flipH:(BOOL)flipH flipV:(BOOL)flipV;
+ (nullable NSImage *)createClippingOverlayForImage:(NSImage *)image;
+ (nullable NSImage *)createFocusPeakingOverlayForImage:(NSImage *)image;
+ (BOOL)saveRotatedImageAtURL:(NSURL *)url degreesCW:(NSInteger)degrees error:(NSError **)outError;
@end

// Export options & writer (supports EXIF gallery border frame & watermark)
typedef NS_ENUM(NSInteger, FLExportFormat) {
    FLExportJPEG = 0,
    FLExportPNG = 1,
    FLExportTIFF = 2,
};

@interface FLExportOptions : NSObject
@property (nonatomic, assign) FLExportFormat format;
@property (nonatomic, assign) CGFloat jpegQuality;     // 0.5..1.0
@property (nonatomic, assign) NSInteger maxEdge;       // 0 = original
@property (nonatomic, assign) BOOL stripMetadata;
@property (nonatomic, assign) BOOL addExifBorder;
@property (nonatomic, copy) NSString *watermarkText;
@property (nonatomic, assign) NSInteger rotationCW;
@end

@interface FLExporter : NSObject
+ (BOOL)exportURL:(NSURL *)srcURL
            toURL:(NSURL *)dstURL
          options:(FLExportOptions *)options
            error:(NSError **)outError;
+ (NSInteger)copyItems:(NSArray<FLPhotoItem *> *)items
              toFolder:(NSURL *)folderURL
                 error:(NSError **)outError;
@end

// Pure CoreGraphics vector icons (100% macOS 10.13 safe, zero SF Symbols)
@interface FLIcons : NSObject
+ (NSImage *)iconNamed:(NSString *)name size:(CGFloat)size color:(NSColor *)color;
@end

NS_ASSUME_NONNULL_END
