#import <Cocoa/Cocoa.h>
#import "FLCore.h"
#import "FLCanvasView.h"
#import "FLFilmstripView.h"
#import "FLInfoPanelView.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLViewerWindowController : NSWindowController <NSWindowDelegate>

@property (nonatomic, readonly) NSArray<FLPhotoItem *> *allItems;
@property (nonatomic, readonly) NSArray<FLPhotoItem *> *visibleItems;
@property (nonatomic, readonly) NSInteger currentIndex;
@property (nonatomic, readonly, nullable) FLPhotoItem *currentItem;
@property (nonatomic, readonly) FLCanvasView *canvasView;
@property (nonatomic, readonly) FLFilmstripView *filmstripView;
@property (nonatomic, readonly) FLInfoPanelView *infoPanelView;
@property (nonatomic, readonly) BOOL isShowingStartPage;
@property (nonatomic, readonly) BOOL pickedOnlyFilter;
@property (nonatomic, readonly) NSInteger minStarFilter;
@property (nonatomic, readonly) BOOL slideshowRunning;

- (void)openURL:(NSURL *)url;
- (void)openFolderOrFilePanel:(nullable id)sender;
- (void)stepBy:(NSInteger)delta;
- (void)selectIndex:(NSInteger)index;
- (void)showStartPage;
- (void)handleCmdW:(nullable id)sender;

// Actions callable from menu bar or self-test
- (void)setRating:(NSInteger)stars;
- (void)setColorTag:(NSInteger)tag;
- (void)togglePick:(nullable id)sender;
- (void)togglePickedFilter:(nullable id)sender;
- (void)setMinRatingFilter:(NSInteger)minStars;
- (void)setColorTagFilter:(NSInteger)tag;
- (void)toggleCompare:(nullable id)sender;
- (void)toggleCompare4:(nullable id)sender;
- (void)toggleClipping:(nullable id)sender;
- (void)toggleFocusPeaking:(nullable id)sender;
- (void)toggleFilmstrip:(nullable id)sender;
- (void)setFilmstripDock:(FLDockPosition)dock;
- (void)toggleInfoPanel:(nullable id)sender;
- (void)toggleHistogram:(nullable id)sender;
- (void)toggleSlideshow:(nullable id)sender;
- (void)rotateCW:(nullable id)sender;
- (void)rotateCCW:(nullable id)sender;
- (void)flipHorizontal:(nullable id)sender;
- (void)flipVertical:(nullable id)sender;
- (void)saveRotation:(nullable id)sender;
- (void)exportCurrentDialog:(nullable id)sender;
- (void)exportFilteredToFolder:(nullable id)sender;
- (void)batchConvertDialog:(nullable id)sender;
- (void)setAsWallpaper:(nullable id)sender;
- (void)printCurrent:(nullable id)sender;
- (void)trashCurrent:(nullable id)sender;
- (void)undoTrash:(nullable id)sender;
- (void)revealInFinder:(nullable id)sender;
- (void)renameCurrent:(nullable id)sender;
- (void)copyCurrentImage:(nullable id)sender;
- (void)openInExternalEditor:(nullable id)sender;
- (void)toggleAlwaysOnTop:(nullable id)sender;
- (void)applySortFromPrefs;

@end

NS_ASSUME_NONNULL_END
