#import <Cocoa/Cocoa.h>
#import <QuartzCore/QuartzCore.h>
#import "FLCore.h"
#import "FLViewerWindowController.h"

NS_ASSUME_NONNULL_BEGIN

@interface FLAppDelegate : NSObject <NSApplicationDelegate>
@property (nonatomic, strong) NSMutableArray<FLViewerWindowController *> *controllers;
- (FLViewerWindowController *)newViewerWindow;
@end

NS_ASSUME_NONNULL_END
