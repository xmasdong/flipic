#import <Cocoa/Cocoa.h>
#import "FLAppDelegate.h"

int main(int argc, const char * argv[]) {
    @autoreleasepool {
        NSApplication *app = [NSApplication sharedApplication];
        [app setActivationPolicy:NSApplicationActivationPolicyRegular];
        FLAppDelegate *delegate = [[FLAppDelegate alloc] init];
        app.delegate = delegate;
        [app run];
    }
    return 0;
}
