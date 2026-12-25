#import <Cocoa/Cocoa.h>
#import "FLCore.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLFilmstripView : NSView
@property (nonatomic, copy) NSArray<FLPhotoItem *> *items;
@property (nonatomic, assign) NSInteger selectedIndex;
@property (nonatomic, assign) FLDockPosition dockPosition;
@property (nonatomic, copy, nullable) void (^onSelectIndex)(NSInteger index);
- (void)reloadItems:(NSArray<FLPhotoItem *> *)items selectedIndex:(NSInteger)index;
- (void)scrollToSelected;
@end

NS_ASSUME_NONNULL_END
