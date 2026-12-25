#import <Cocoa/Cocoa.h>
#import "FLCore.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLInfoPanelView : NSView
- (void)updateWithItem:(nullable FLPhotoItem *)item exif:(nullable FLExifInfo *)exif;
@end

NS_ASSUME_NONNULL_END
