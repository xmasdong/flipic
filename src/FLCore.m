#import "FLCore.h"
#import <CoreServices/CoreServices.h>

#pragma mark - Localization & Theme Colors

static NSNumber *gForceChinese = nil;

BOOL FLIsChinese(void) {
    if (gForceChinese != nil) return [gForceChinese boolValue];
    NSArray<NSString *> *args = [[NSProcessInfo processInfo] arguments];
    NSUInteger idx = [args indexOfObject:@"--lang"];
    if (idx != NSNotFound && idx + 1 < args.count) {
        NSString *l = [args[idx + 1] lowercaseString];
        gForceChinese = @([l hasPrefix:@"zh"]);
        return [gForceChinese boolValue];
    }
    NSString *pref = [NSLocale preferredLanguages].firstObject ?: @"en";
    gForceChinese = @([[pref lowercaseString] hasPrefix:@"zh"]);
    return [gForceChinese boolValue];
}

NSString *FLStr(NSString *zh, NSString *en) {
    return FLIsChinese() ? zh : en;
}

NSColor *FLColorBg(void)              { return [NSColor colorWithSRGBRed:0.075 green:0.078 blue:0.086 alpha:1.0]; }
NSColor *FLColorSurface(void)         { return [NSColor colorWithSRGBRed:0.118 green:0.122 blue:0.133 alpha:1.0]; }
NSColor *FLColorSurfaceElevated(void) { return [NSColor colorWithSRGBRed:0.165 green:0.172 blue:0.188 alpha:1.0]; }
NSColor *FLColorBorder(void)          { return [NSColor colorWithSRGBRed:1.0 green:1.0 blue:1.0 alpha:0.10]; }
NSColor *FLColorText(void)            { return [NSColor colorWithSRGBRed:0.92 green:0.93 blue:0.95 alpha:1.0]; }
NSColor *FLColorTextSecondary(void)   { return [NSColor colorWithSRGBRed:0.62 green:0.64 blue:0.69 alpha:1.0]; }
NSColor *FLColorAccent(void)          { return [NSColor colorWithSRGBRed:0.23 green:0.53 blue:0.98 alpha:1.0]; }
NSColor *FLColorGold(void)            { return [NSColor colorWithSRGBRed:0.98 green:0.76 blue:0.20 alpha:1.0]; }
NSColor *FLColorGreen(void)           { return [NSColor colorWithSRGBRed:0.22 green:0.80 blue:0.46 alpha:1.0]; }

#pragma mark - Preferences

@implementation FLPrefs

+ (FLSortKey)sortKey {
    return (FLSortKey)[[NSUserDefaults standardUserDefaults] integerForKey:@"fl.sortKey"];
}
+ (void)setSortKey:(FLSortKey)sortKey {
    [[NSUserDefaults standardUserDefaults] setInteger:sortKey forKey:@"fl.sortKey"];
}
+ (BOOL)sortDescending {
    return [[NSUserDefaults standardUserDefaults] boolForKey:@"fl.sortDesc"];
}
+ (void)setSortDescending:(BOOL)sortDescending {
    [[NSUserDefaults standardUserDefaults] setBool:sortDescending forKey:@"fl.sortDesc"];
}
+ (FLDockPosition)filmstripDock {
    return (FLDockPosition)[[NSUserDefaults standardUserDefaults] integerForKey:@"fl.filmstripDock"];
}
+ (void)setFilmstripDock:(FLDockPosition)filmstripDock {
    [[NSUserDefaults standardUserDefaults] setInteger:filmstripDock forKey:@"fl.filmstripDock"];
}
+ (BOOL)showFilmstrip {
    id v = [[NSUserDefaults standardUserDefaults] objectForKey:@"fl.showFilmstrip"];
    return v ? [v boolValue] : YES;
}
+ (void)setShowFilmstrip:(BOOL)showFilmstrip {
    [[NSUserDefaults standardUserDefaults] setBool:showFilmstrip forKey:@"fl.showFilmstrip"];
}
+ (BOOL)showInfoPanel {
    return [[NSUserDefaults standardUserDefaults] boolForKey:@"fl.showInfo"];
}
+ (void)setShowInfoPanel:(BOOL)showInfoPanel {
    [[NSUserDefaults standardUserDefaults] setBool:showInfoPanel forKey:@"fl.showInfo"];
}
+ (BOOL)showHistogram {
    return [[NSUserDefaults standardUserDefaults] boolForKey:@"fl.showHistogram"];
}
+ (void)setShowHistogram:(BOOL)showHistogram {
    [[NSUserDefaults standardUserDefaults] setBool:showHistogram forKey:@"fl.showHistogram"];
}
+ (FLCmdWMode)cmdWMode {
    id v = [[NSUserDefaults standardUserDefaults] objectForKey:@"fl.cmdWMode"];
    return v ? (FLCmdWMode)[v integerValue] : FLCmdWCloseWindow;
}
+ (void)setCmdWMode:(FLCmdWMode)cmdWMode {
    [[NSUserDefaults standardUserDefaults] setInteger:cmdWMode forKey:@"fl.cmdWMode"];
}
+ (BOOL)keepRunningInBackground {
    id v = [[NSUserDefaults standardUserDefaults] objectForKey:@"fl.keepRunning"];
    return v ? [v boolValue] : YES;
}
+ (void)setKeepRunningInBackground:(BOOL)keepRunningInBackground {
    [[NSUserDefaults standardUserDefaults] setBool:keepRunningInBackground forKey:@"fl.keepRunning"];
}
+ (BOOL)wheelNavigates {
    return [[NSUserDefaults standardUserDefaults] boolForKey:@"fl.wheelNav"];
}
+ (void)setWheelNavigates:(BOOL)wheelNavigates {
    [[NSUserDefaults standardUserDefaults] setBool:wheelNavigates forKey:@"fl.wheelNav"];
}
+ (NSString *)editorAppPath {
    return [[NSUserDefaults standardUserDefaults] stringForKey:@"fl.editorApp"];
}
+ (void)setEditorAppPath:(NSString *)editorAppPath {
    if (editorAppPath.length > 0) {
        [[NSUserDefaults standardUserDefaults] setObject:editorAppPath forKey:@"fl.editorApp"];
    } else {
        [[NSUserDefaults standardUserDefaults] removeObjectForKey:@"fl.editorApp"];
    }
}

+ (NSArray<NSURL *> *)recentURLs {
    NSArray<NSString *> *paths = [[NSUserDefaults standardUserDefaults] stringArrayForKey:@"fl.recents"] ?: @[];
    NSMutableArray<NSURL *> *out = [NSMutableArray array];
    NSFileManager *fm = [NSFileManager defaultManager];
    for (NSString *p in paths) {
        if ([fm fileExistsAtPath:p]) {
            [out addObject:[NSURL fileURLWithPath:p]];
        }
    }
    return out;
}

+ (void)addRecentURL:(NSURL *)url {
    if (!url.isFileURL) return;
    NSMutableArray<NSString *> *paths = [([[NSUserDefaults standardUserDefaults] stringArrayForKey:@"fl.recents"] ?: @[]) mutableCopy];
    [paths removeObject:url.path];
    [paths insertObject:url.path atIndex:0];
    if (paths.count > 10) [paths removeObjectsInRange:NSMakeRange(10, paths.count - 10)];
    [[NSUserDefaults standardUserDefaults] setObject:paths forKey:@"fl.recents"];
}

+ (void)clearRecentURLs {
    [[NSUserDefaults standardUserDefaults] removeObjectForKey:@"fl.recents"];
}

@end

#pragma mark - Extensions & Photo Item

static NSSet<NSString *> *FLSupportedExtensions(void) {
    static NSSet<NSString *> *set = nil;
    static dispatch_once_t onceToken;
    dispatch_once(&onceToken, ^{
        set = [NSSet setWithArray:@[
            @"jpg", @"jpeg", @"png", @"heic", @"heif", @"tif", @"tiff", @"gif", @"bmp", @"psd", @"tga", @"jp2", @"j2k", @"webp", @"ico", @"icns",
            @"cr2", @"cr3", @"crw", @"nef", @"nrw", @"arw", @"srf", @"sr2", @"raf", @"dng", @"orf", @"rw2", @"pef", @"srw", @"3fr", @"fff", @"iiq", @"mos", @"mrw", @"rwl", @"x3f", @"erf", @"mef"
        ]];
    });
    return set;
}

static NSSet<NSString *> *FLRAWExtensions(void) {
    static NSSet<NSString *> *set = nil;
    static dispatch_once_t onceToken;
    dispatch_once(&onceToken, ^{
        set = [NSSet setWithArray:@[
            @"cr2", @"cr3", @"crw", @"nef", @"nrw", @"arw", @"srf", @"sr2", @"raf", @"dng", @"orf", @"rw2", @"pef", @"srw", @"3fr", @"fff", @"iiq", @"mos", @"mrw", @"rwl", @"x3f", @"erf", @"mef"
        ]];
    });
    return set;
}

BOOL FLIsSupportedImageURL(NSURL *url) {
    NSString *ext = url.pathExtension.lowercaseString;
    return ext.length > 0 && [FLSupportedExtensions() containsObject:ext];
}

BOOL FLIsRAWURL(NSURL *url) {
    NSString *ext = url.pathExtension.lowercaseString;
    return ext.length > 0 && [FLRAWExtensions() containsObject:ext];
}

@implementation FLPhotoItem

+ (instancetype)itemWithURL:(NSURL *)url {
    FLPhotoItem *item = [[FLPhotoItem alloc] init];
    item.url = url;
    item.fileName = url.lastPathComponent ?: @"";
    NSNumber *sizeNum = nil;
    NSDate *modDate = nil;
    NSDate *creDate = nil;
    [url getResourceValue:&sizeNum forKey:NSURLFileSizeKey error:nil];
    [url getResourceValue:&modDate forKey:NSURLContentModificationDateKey error:nil];
    [url getResourceValue:&creDate forKey:NSURLCreationDateKey error:nil];
    item.fileSize = sizeNum ? sizeNum.unsignedLongLongValue : 0;
    item.modifiedDate = modDate;
    item.createdDate = creDate;
    item.rating = [FLCullingStore readXMPRatingForImageURL:url];
    item.colorTag = [FLCullingStore readXMPColorTagForImageURL:url];
    item.picked = [FLCullingStore isPickedURL:url];
    item.rotation = 0;
    return item;
}

+ (nullable NSColor *)colorForTag:(NSInteger)tag {
    switch (tag) {
        case 1: return [NSColor colorWithSRGBRed:0.95 green:0.28 blue:0.28 alpha:1.0]; // Red
        case 2: return [NSColor colorWithSRGBRed:0.96 green:0.78 blue:0.18 alpha:1.0]; // Yellow
        case 3: return [NSColor colorWithSRGBRed:0.24 green:0.82 blue:0.46 alpha:1.0]; // Green
        case 4: return [NSColor colorWithSRGBRed:0.26 green:0.56 blue:0.98 alpha:1.0]; // Blue
        default: return nil;
    }
}

+ (NSString *)nameForTag:(NSInteger)tag {
    switch (tag) {
        case 1: return FLStr(@"红色", @"Red");
        case 2: return FLStr(@"黄色", @"Yellow");
        case 3: return FLStr(@"绿色", @"Green");
        case 4: return FLStr(@"蓝色", @"Blue");
        default: return FLStr(@"无", @"None");
    }
}

- (BOOL)isRAW {
    return FLIsRAWURL(self.url);
}

@end

#pragma mark - Culling Store (XMP Sidecar + Pick Marks)

@implementation FLCullingStore

+ (NSURL *)xmpURLForImageURL:(NSURL *)imageURL {
    return [[imageURL URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
}

+ (NSInteger)readXMPRatingForImageURL:(NSURL *)imageURL {
    NSURL *xmpURL = [self xmpURLForImageURL:imageURL];
    NSString *xml = [NSString stringWithContentsOfURL:xmpURL encoding:NSUTF8StringEncoding error:nil];
    if (!xml) return 0;
    NSRegularExpression *re1 = [NSRegularExpression regularExpressionWithPattern:@"xmp:Rating\\s*=\\s*\"([0-5])\"" options:0 error:nil];
    NSTextCheckingResult *m = [re1 firstMatchInString:xml options:0 range:NSMakeRange(0, xml.length)];
    if (m && m.numberOfRanges > 1) {
        return [[xml substringWithRange:[m rangeAtIndex:1]] integerValue];
    }
    NSRegularExpression *re2 = [NSRegularExpression regularExpressionWithPattern:@"<xmp:Rating>\\s*([0-5])\\s*</xmp:Rating>" options:0 error:nil];
    m = [re2 firstMatchInString:xml options:0 range:NSMakeRange(0, xml.length)];
    if (m && m.numberOfRanges > 1) {
        return [[xml substringWithRange:[m rangeAtIndex:1]] integerValue];
    }
    return 0;
}

+ (BOOL)writeXMPRating:(NSInteger)rating forImageURL:(NSURL *)imageURL {
    rating = MAX(0, MIN(5, rating));
    NSURL *xmpURL = [self xmpURLForImageURL:imageURL];
    NSString *existing = [NSString stringWithContentsOfURL:xmpURL encoding:NSUTF8StringEncoding error:nil];
    NSString *output = nil;
    if (existing.length > 0) {
        NSMutableString *mut = [existing mutableCopy];
        NSRegularExpression *reAttr = [NSRegularExpression regularExpressionWithPattern:@"xmp:Rating\\s*=\\s*\"-?[0-5]\"" options:0 error:nil];
        NSRegularExpression *reTag  = [NSRegularExpression regularExpressionWithPattern:@"<xmp:Rating>\\s*-?[0-5]\\s*</xmp:Rating>" options:0 error:nil];
        if ([reAttr numberOfMatchesInString:mut options:0 range:NSMakeRange(0, mut.length)] > 0) {
            [reAttr replaceMatchesInString:mut options:0 range:NSMakeRange(0, mut.length)
                              withTemplate:[NSString stringWithFormat:@"xmp:Rating=\"%ld\"", (long)rating]];
        } else if ([reTag numberOfMatchesInString:mut options:0 range:NSMakeRange(0, mut.length)] > 0) {
            [reTag replaceMatchesInString:mut options:0 range:NSMakeRange(0, mut.length)
                             withTemplate:[NSString stringWithFormat:@"<xmp:Rating>%ld</xmp:Rating>", (long)rating]];
        } else {
            NSRange descRange = [mut rangeOfString:@"<rdf:Description"];
            if (descRange.location != NSNotFound) {
                NSUInteger insertAt = NSMaxRange(descRange);
                [mut insertString:[NSString stringWithFormat:@" xmp:Rating=\"%ld\"", (long)rating] atIndex:insertAt];
            } else {
                mut = nil;
            }
        }
        output = mut;
    }
    if (!output) {
        if (rating == 0) {
            // If no existing XMP and rating reset to 0, don't create an empty sidecar
            return YES;
        }
        output = [NSString stringWithFormat:
                  @"<?xpacket begin=\"\" id=\"W5M0MpCehiHzreSzNTczkc9d\"?>\n"
                  "<x:xmpmeta xmlns:x=\"adobe:ns:meta/\">\n"
                  " <rdf:RDF xmlns:rdf=\"http://www.w3.org/1999/02/22-rdf-syntax-ns#\">\n"
                  "  <rdf:Description rdf:about=\"\"\n"
                  "    xmlns:xmp=\"http://ns.adobe.com/xap/1.0/\"\n"
                  "    xmp:Rating=\"%ld\"/>\n"
                  " </rdf:RDF>\n"
                  "</x:xmpmeta>\n"
                  "<?xpacket end=\"w\"?>\n", (long)rating];
    }
    return [output writeToURL:xmpURL atomically:YES encoding:NSUTF8StringEncoding error:nil];
}

+ (NSInteger)readXMPColorTagForImageURL:(NSURL *)imageURL {
    NSURL *xmpURL = [self xmpURLForImageURL:imageURL];
    NSString *xml = [NSString stringWithContentsOfURL:xmpURL encoding:NSUTF8StringEncoding error:nil];
    if (!xml) return 0;
    NSRegularExpression *re = [NSRegularExpression regularExpressionWithPattern:@"xmp:Label\\s*=\\s*\"([^\"]+)\"" options:0 error:nil];
    NSTextCheckingResult *m = [re firstMatchInString:xml options:0 range:NSMakeRange(0, xml.length)];
    if (!m || m.numberOfRanges < 2) return 0;
    NSString *lbl = [[xml substringWithRange:[m rangeAtIndex:1]] lowercaseString];
    if ([lbl isEqualToString:@"red"]) return 1;
    if ([lbl isEqualToString:@"yellow"]) return 2;
    if ([lbl isEqualToString:@"green"]) return 3;
    if ([lbl isEqualToString:@"blue"]) return 4;
    return 0;
}

+ (BOOL)writeXMPColorTag:(NSInteger)tag forImageURL:(NSURL *)imageURL {
    NSString *lbl = @"";
    switch (tag) {
        case 1: lbl = @"Red"; break;
        case 2: lbl = @"Yellow"; break;
        case 3: lbl = @"Green"; break;
        case 4: lbl = @"Blue"; break;
        default: lbl = @""; break;
    }
    NSURL *xmpURL = [self xmpURLForImageURL:imageURL];
    NSString *existing = [NSString stringWithContentsOfURL:xmpURL encoding:NSUTF8StringEncoding error:nil];
    NSString *output = nil;
    if (existing.length > 0) {
        NSMutableString *mut = [existing mutableCopy];
        NSRegularExpression *re = [NSRegularExpression regularExpressionWithPattern:@"\\s*xmp:Label\\s*=\\s*\"[^\"]*\"" options:0 error:nil];
        [re replaceMatchesInString:mut options:0 range:NSMakeRange(0, mut.length) withTemplate:@""];
        if (lbl.length > 0) {
            NSRange descRange = [mut rangeOfString:@"<rdf:Description"];
            if (descRange.location != NSNotFound) {
                [mut insertString:[NSString stringWithFormat:@" xmp:Label=\"%@\"", lbl] atIndex:NSMaxRange(descRange)];
            }
        }
        output = mut;
    } else if (lbl.length > 0) {
        output = [NSString stringWithFormat:
                  @"<?xpacket begin=\"\" id=\"W5M0MpCehiHzreSzNTczkc9d\"?>\n"
                  "<x:xmpmeta xmlns:x=\"adobe:ns:meta/\">\n"
                  " <rdf:RDF xmlns:rdf=\"http://www.w3.org/1999/02/22-rdf-syntax-ns#\">\n"
                  "  <rdf:Description rdf:about=\"\"\n"
                  "    xmlns:xmp=\"http://ns.adobe.com/xap/1.0/\"\n"
                  "    xmp:Label=\"%@\"/>\n"
                  " </rdf:RDF>\n"
                  "</x:xmpmeta>\n"
                  "<?xpacket end=\"w\"?>\n", lbl];
    } else {
        return YES;
    }
    return [output writeToURL:xmpURL atomically:YES encoding:NSUTF8StringEncoding error:nil];
}

+ (NSMutableDictionary<NSString *, NSNumber *> *)pickDict {
    static NSMutableDictionary *dict = nil;
    static dispatch_once_t onceToken;
    dispatch_once(&onceToken, ^{
        NSDictionary *saved = [[NSUserDefaults standardUserDefaults] dictionaryForKey:@"fl.pickedPaths"];
        dict = saved ? [saved mutableCopy] : [NSMutableDictionary dictionary];
    });
    return dict;
}

+ (BOOL)isPickedURL:(NSURL *)imageURL {
    return [[self pickDict][imageURL.path] boolValue];
}

+ (void)setPicked:(BOOL)picked forURL:(NSURL *)imageURL {
    if (!imageURL.path) return;
    NSMutableDictionary *d = [self pickDict];
    if (picked) {
        d[imageURL.path] = @YES;
    } else {
        [d removeObjectForKey:imageURL.path];
    }
    [[NSUserDefaults standardUserDefaults] setObject:d forKey:@"fl.pickedPaths"];
}

@end

#pragma mark - EXIF Metadata (with Fujifilm RAF Embedded-JPEG Fallback)

static NSData *FLExtractRAFEmbeddedJPEG(NSURL *url) {
    NSFileHandle *fh = [NSFileHandle fileHandleForReadingFromURL:url error:nil];
    if (!fh) return nil;
    NSData *header = [fh readDataOfLength:160];
    if (header.length < 92) { [fh closeFile]; return nil; }
    const uint8_t *b = header.bytes;
    if (memcmp(b, "FUJIFILMCCD-RAW", 15) != 0) { [fh closeFile]; return nil; }
    uint32_t jpegOffset = OSReadBigInt32(b, 84);
    uint32_t jpegLength = OSReadBigInt32(b, 88);
    if (jpegOffset < 128 || jpegLength < 1024 || jpegLength > 64 * 1024 * 1024) {
        [fh closeFile];
        return nil;
    }
    [fh seekToFileOffset:jpegOffset];
    NSData *jpeg = [fh readDataOfLength:jpegLength];
    [fh closeFile];
    if (jpeg.length >= 4) {
        const uint8_t *jb = jpeg.bytes;
        if (jb[0] == 0xFF && jb[1] == 0xD8) return jpeg;
    }
    return nil;
}

static NSString *FLFormatShutter(double sec) {
    if (sec <= 0) return @"";
    if (sec >= 0.5) {
        if (fabs(sec - round(sec)) < 0.05) return [NSString stringWithFormat:@"%.0fs", round(sec)];
        return [NSString stringWithFormat:@"%.1fs", sec];
    }
    double denom = round(1.0 / sec);
    return [NSString stringWithFormat:@"1/%.0fs", MAX(1.0, denom)];
}

static NSString *FLFormatFileSize(unsigned long long bytes) {
    if (bytes < 1024) return [NSString stringWithFormat:@"%llu B", bytes];
    if (bytes < 1024 * 1024) return [NSString stringWithFormat:@"%.1f KB", bytes / 1024.0];
    return [NSString stringWithFormat:@"%.2f MB", bytes / (1024.0 * 1024.0)];
}

@implementation FLExifInfo

+ (FLExifInfo *)extractFromURL:(NSURL *)url {
    FLExifInfo *info = [[FLExifInfo alloc] init];
    info.camera = @""; info.lens = @""; info.focalLength = @""; info.aperture = @"";
    info.shutterSpeed = @""; info.iso = @""; info.exposureBias = @""; info.metering = @"";
    info.flash = @""; info.whiteBalance = @""; info.dateTaken = @""; info.colorProfile = @"";
    info.gpsString = @"";
    info.formatName = url.pathExtension.uppercaseString ?: @"IMAGE";

    NSNumber *sizeNum = nil;
    [url getResourceValue:&sizeNum forKey:NSURLFileSizeKey error:nil];
    info.fileSize = sizeNum ? sizeNum.unsignedLongLongValue : 0;

    NSDictionary *props = nil;
    CGImageSourceRef src = CGImageSourceCreateWithURL((__bridge CFURLRef)url, NULL);
    if (src) {
        props = CFBridgingRelease(CGImageSourceCopyPropertiesAtIndex(src, 0, NULL));
        CFRelease(src);
    }

    NSDictionary *exif = props[(NSString *)kCGImagePropertyExifDictionary];
    NSDictionary *tiff = props[(NSString *)kCGImagePropertyTIFFDictionary];
    if ((!exif || !tiff[(NSString *)kCGImagePropertyTIFFModel]) && [url.pathExtension.lowercaseString isEqualToString:@"raf"]) {
        NSData *rafJpeg = FLExtractRAFEmbeddedJPEG(url);
        if (rafJpeg) {
            CGImageSourceRef jsrc = CGImageSourceCreateWithData((__bridge CFDataRef)rafJpeg, NULL);
            if (jsrc) {
                NSDictionary *jprops = CFBridgingRelease(CGImageSourceCopyPropertiesAtIndex(jsrc, 0, NULL));
                CFRelease(jsrc);
                if (jprops) {
                    if (!props) props = jprops;
                    if (!exif) exif = jprops[(NSString *)kCGImagePropertyExifDictionary];
                    if (!tiff || !tiff[(NSString *)kCGImagePropertyTIFFModel]) tiff = jprops[(NSString *)kCGImagePropertyTIFFDictionary];
                }
            }
        }
    }

    if (props) {
        info.pixelWidth = [props[(NSString *)kCGImagePropertyPixelWidth] integerValue];
        info.pixelHeight = [props[(NSString *)kCGImagePropertyPixelHeight] integerValue];
        NSString *prof = props[(NSString *)kCGImagePropertyProfileName];
        if (prof.length > 0) info.colorProfile = prof;

        NSString *make = [tiff[(NSString *)kCGImagePropertyTIFFMake] stringByTrimmingCharactersInSet:[NSCharacterSet whitespaceAndNewlineCharacterSet]] ?: @"";
        NSString *model = [tiff[(NSString *)kCGImagePropertyTIFFModel] stringByTrimmingCharactersInSet:[NSCharacterSet whitespaceAndNewlineCharacterSet]] ?: @"";
        if (model.length > 0 && make.length > 0 && [model.lowercaseString hasPrefix:make.lowercaseString]) {
            info.camera = model;
        } else if (make.length > 0 && model.length > 0) {
            info.camera = [NSString stringWithFormat:@"%@ %@", make, model];
        } else {
            info.camera = model.length > 0 ? model : make;
        }

        NSString *lens = exif[(NSString *)kCGImagePropertyExifLensModel];
        if (!lens.length) {
            NSDictionary *aux = props[(NSString *)kCGImagePropertyExifAuxDictionary];
            lens = aux[(NSString *)kCGImagePropertyExifAuxLensModel];
        }
        if (lens.length > 0) info.lens = lens;

        NSNumber *fl = exif[(NSString *)kCGImagePropertyExifFocalLength];
        NSNumber *fl35 = exif[(NSString *)kCGImagePropertyExifFocalLenIn35mmFilm];
        if (fl && fl.doubleValue > 0) {
            if (fl35 && fl35.integerValue > 0 && fabs(fl35.doubleValue - fl.doubleValue) >= 2.0) {
                info.focalLength = [NSString stringWithFormat:@"%.0fmm (%ldmm)", fl.doubleValue, (long)fl35.integerValue];
            } else {
                info.focalLength = [NSString stringWithFormat:@"%.0fmm", fl.doubleValue];
            }
        }

        NSNumber *fnum = exif[(NSString *)kCGImagePropertyExifFNumber];
        if (fnum && fnum.doubleValue > 0) {
            info.aperture = [NSString stringWithFormat:@"f/%.1f", fnum.doubleValue];
        }

        NSNumber *exp = exif[(NSString *)kCGImagePropertyExifExposureTime];
        if (exp && exp.doubleValue > 0) {
            info.shutterSpeed = FLFormatShutter(exp.doubleValue);
        }

        NSArray *isos = exif[(NSString *)kCGImagePropertyExifISOSpeedRatings];
        if ([isos isKindOfClass:[NSArray class]] && isos.count > 0) {
            info.iso = [NSString stringWithFormat:@"ISO %@", isos.firstObject];
        }

        NSNumber *bias = exif[(NSString *)kCGImagePropertyExifExposureBiasValue];
        if (bias) {
            double b = bias.doubleValue;
            info.exposureBias = fabs(b) < 0.05 ? @"0 EV" : [NSString stringWithFormat:@"%+.1f EV", b];
        }

        NSNumber *wb = exif[(NSString *)kCGImagePropertyExifWhiteBalance];
        if (wb) info.whiteBalance = (wb.integerValue == 0) ? FLStr(@"自动", @"Auto") : FLStr(@"手动", @"Manual");

        NSNumber *flash = exif[(NSString *)kCGImagePropertyExifFlash];
        if (flash) info.flash = (flash.integerValue & 1) ? FLStr(@"已闪光", @"Fired") : FLStr(@"未闪光", @"Off");

        NSString *dt = exif[(NSString *)kCGImagePropertyExifDateTimeOriginal] ?: tiff[(NSString *)kCGImagePropertyTIFFDateTime];
        if (dt.length >= 10) {
            NSString *fixed = [dt stringByReplacingOccurrencesOfString:@":" withString:@"-" options:0 range:NSMakeRange(0, 10)];
            info.dateTaken = fixed;
        }

        NSDictionary *gps = props[(NSString *)kCGImagePropertyGPSDictionary];
        NSNumber *lat = gps[(NSString *)kCGImagePropertyGPSLatitude];
        NSNumber *lon = gps[(NSString *)kCGImagePropertyGPSLongitude];
        if (lat && lon) {
            NSString *latRef = gps[(NSString *)kCGImagePropertyGPSLatitudeRef] ?: @"N";
            NSString *lonRef = gps[(NSString *)kCGImagePropertyGPSLongitudeRef] ?: @"E";
            info.gpsString = [NSString stringWithFormat:@"%.4f°%@, %.4f°%@", fabs(lat.doubleValue), latRef, fabs(lon.doubleValue), lonRef];
        }
    }
    return info;
}

- (NSString *)summaryBarString {
    NSMutableArray<NSString *> *parts = [NSMutableArray array];
    if (self.focalLength.length) [parts addObject:self.focalLength];
    if (self.aperture.length) [parts addObject:self.aperture];
    if (self.shutterSpeed.length) [parts addObject:self.shutterSpeed];
    if (self.iso.length) [parts addObject:self.iso];
    return [parts componentsJoinedByString:@"  ·  "];
}

- (NSArray<NSArray<NSString *> *> *)detailRows {
    NSMutableArray *rows = [NSMutableArray array];
    void (^add)(NSString *, NSString *) = ^(NSString *k, NSString *v) {
        if (v.length > 0) [rows addObject:@[k, v]];
    };
    add(FLStr(@"相机", @"Camera"), self.camera);
    add(FLStr(@"镜头", @"Lens"), self.lens);
    add(FLStr(@"焦距", @"Focal Length"), self.focalLength);
    add(FLStr(@"光圈", @"Aperture"), self.aperture);
    add(FLStr(@"快门", @"Shutter"), self.shutterSpeed);
    add(@"ISO", self.iso);
    add(FLStr(@"曝光补偿", @"Exp. Bias"), self.exposureBias);
    add(FLStr(@"白平衡", @"White Balance"), self.whiteBalance);
    add(FLStr(@"闪光灯", @"Flash"), self.flash);
    add(FLStr(@"拍摄时间", @"Date Taken"), self.dateTaken);
    if (self.pixelWidth > 0 && self.pixelHeight > 0) {
        double mp = (self.pixelWidth * self.pixelHeight) / 1000000.0;
        add(FLStr(@"尺寸", @"Dimensions"), [NSString stringWithFormat:@"%ld × %ld (%.1f MP)", (long)self.pixelWidth, (long)self.pixelHeight, mp]);
    }
    add(FLStr(@"格式", @"Format"), self.formatName);
    add(FLStr(@"大小", @"File Size"), FLFormatFileSize(self.fileSize));
    add(FLStr(@"色彩配置", @"Color Profile"), self.colorProfile);
    add(FLStr(@"位置", @"GPS"), self.gpsString);
    return rows;
}

@end

#pragma mark - Histogram

@implementation FLHistogramData {
    uint32_t _r[256], _g[256], _b[256], _l[256];
}

- (const uint32_t *)red   { return _r; }
- (const uint32_t *)green { return _g; }
- (const uint32_t *)blue  { return _b; }
- (const uint32_t *)luma  { return _l; }

+ (nullable FLHistogramData *)computeFromCGImage:(CGImageRef)image {
    if (!image) return nil;
    size_t w = CGImageGetWidth(image);
    size_t h = CGImageGetHeight(image);
    if (w == 0 || h == 0) return nil;
    // Downsample to max 256px for <1ms computation
    size_t tw = w, th = h;
    if (tw > 256 || th > 256) {
        double scale = 256.0 / (double)MAX(tw, th);
        tw = MAX(1, (size_t)(tw * scale));
        th = MAX(1, (size_t)(th * scale));
    }
    size_t bytesPerRow = tw * 4;
    uint8_t *buf = calloc(th, bytesPerRow);
    if (!buf) return nil;
    CGColorSpaceRef cs = CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef ctx = CGBitmapContextCreate(buf, tw, th, 8, bytesPerRow, cs,
                                             kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    CGColorSpaceRelease(cs);
    if (!ctx) { free(buf); return nil; }
    CGContextSetInterpolationQuality(ctx, kCGInterpolationLow);
    CGContextDrawImage(ctx, CGRectMake(0, 0, tw, th), image);
    CGContextRelease(ctx);

    FLHistogramData *data = [[FLHistogramData alloc] init];
    size_t total = tw * th;
    for (size_t i = 0; i < total; i++) {
        uint8_t r = buf[i * 4 + 0];
        uint8_t g = buf[i * 4 + 1];
        uint8_t b = buf[i * 4 + 2];
        uint8_t l = (uint8_t)((77 * r + 150 * g + 29 * b) >> 8);
        data->_r[r]++;
        data->_g[g]++;
        data->_b[b]++;
        data->_l[l]++;
    }
    free(buf);
    uint32_t mx = 1;
    // Ignore extreme 0 and 255 spikes slightly so midtones stay readable
    for (int i = 2; i < 254; i++) {
        if (data->_r[i] > mx) mx = data->_r[i];
        if (data->_g[i] > mx) mx = data->_g[i];
        if (data->_b[i] > mx) mx = data->_b[i];
        if (data->_l[i] > mx) mx = data->_l[i];
    }
    data.maxCount = mx;
    return data;
}

@end

#pragma mark - Decoded Image & Image Loader

@implementation FLDecodedImage
@end

@interface FLImageLoader ()
@property (nonatomic, strong) NSCache<NSString *, FLDecodedImage *> *imageCache;
@property (nonatomic, strong) NSCache<NSString *, NSImage *> *thumbCache;
@property (nonatomic, strong) dispatch_queue_t decodeQueue;
@property (nonatomic, strong) dispatch_queue_t thumbQueue;
@end

@implementation FLImageLoader

+ (instancetype)shared {
    static FLImageLoader *inst = nil;
    static dispatch_once_t onceToken;
    dispatch_once(&onceToken, ^{ inst = [[FLImageLoader alloc] init]; });
    return inst;
}

- (instancetype)init {
    self = [super init];
    if (self) {
        _imageCache = [[NSCache alloc] init];
        _imageCache.countLimit = 12;
        _thumbCache = [[NSCache alloc] init];
        _thumbCache.countLimit = 300;
        _decodeQueue = dispatch_queue_create("com.flipic.classic.decode", DISPATCH_QUEUE_CONCURRENT);
        _thumbQueue = dispatch_queue_create("com.flipic.classic.thumb", DISPATCH_QUEUE_CONCURRENT);
    }
    return self;
}

- (void)clearCache {
    [self.imageCache removeAllObjects];
    [self.thumbCache removeAllObjects];
}

+ (nullable CGImageRef)createCGImageForURL:(NSURL *)url maxEdge:(CGFloat)maxEdge {
    CGImageSourceRef src = CGImageSourceCreateWithURL((__bridge CFURLRef)url, NULL);
    CGImageRef cg = NULL;
    if (src) {
        if (maxEdge > 0) {
            NSDictionary *opts = @{
                (id)kCGImageSourceCreateThumbnailFromImageAlways: @YES,
                (id)kCGImageSourceCreateThumbnailWithTransform: @YES,
                (id)kCGImageSourceThumbnailMaxPixelSize: @(maxEdge),
                (id)kCGImageSourceShouldCacheImmediately: @YES,
            };
            cg = CGImageSourceCreateThumbnailAtIndex(src, 0, (__bridge CFDictionaryRef)opts);
        } else {
            // Respect EXIF orientation by reading orientation property & applying transform via thumbnail or full decode
            NSDictionary *props = CFBridgingRelease(CGImageSourceCopyPropertiesAtIndex(src, 0, NULL));
            NSInteger w = [props[(NSString *)kCGImagePropertyPixelWidth] integerValue];
            NSInteger h = [props[(NSString *)kCGImagePropertyPixelHeight] integerValue];
            NSInteger orient = [props[(NSString *)kCGImagePropertyOrientation] integerValue];
            if (orient > 1 && MAX(w, h) > 0) {
                NSDictionary *opts = @{
                    (id)kCGImageSourceCreateThumbnailFromImageAlways: @YES,
                    (id)kCGImageSourceCreateThumbnailWithTransform: @YES,
                    (id)kCGImageSourceThumbnailMaxPixelSize: @(MAX(w, h)),
                    (id)kCGImageSourceShouldCacheImmediately: @YES,
                };
                cg = CGImageSourceCreateThumbnailAtIndex(src, 0, (__bridge CFDictionaryRef)opts);
            } else {
                NSDictionary *opts = @{ (id)kCGImageSourceShouldCacheImmediately: @YES };
                cg = CGImageSourceCreateImageAtIndex(src, 0, (__bridge CFDictionaryRef)opts);
            }
        }
        CFRelease(src);
    }
    // Fujifilm RAF embedded-JPEG fallback if macOS 10.13 CoreRAW cannot decode newer body
    if (!cg && [url.pathExtension.lowercaseString isEqualToString:@"raf"]) {
        NSData *rafJpeg = FLExtractRAFEmbeddedJPEG(url);
        if (rafJpeg) {
            CGImageSourceRef jsrc = CGImageSourceCreateWithData((__bridge CFDataRef)rafJpeg, NULL);
            if (jsrc) {
                if (maxEdge > 0) {
                    NSDictionary *opts = @{
                        (id)kCGImageSourceCreateThumbnailFromImageAlways: @YES,
                        (id)kCGImageSourceCreateThumbnailWithTransform: @YES,
                        (id)kCGImageSourceThumbnailMaxPixelSize: @(maxEdge),
                        (id)kCGImageSourceShouldCacheImmediately: @YES,
                    };
                    cg = CGImageSourceCreateThumbnailAtIndex(jsrc, 0, (__bridge CFDictionaryRef)opts);
                } else {
                    cg = CGImageSourceCreateImageAtIndex(jsrc, 0, NULL);
                }
                CFRelease(jsrc);
            }
        }
    }
    return cg;
}

- (nullable FLDecodedImage *)decodeSynchronouslyURL:(NSURL *)url maxEdge:(CGFloat)maxEdge {
    // Check animated GIF
    if ([url.pathExtension.lowercaseString isEqualToString:@"gif"]) {
        CGImageSourceRef src = CGImageSourceCreateWithURL((__bridge CFURLRef)url, NULL);
        if (src) {
            size_t count = CGImageSourceGetCount(src);
            if (count > 1) {
                NSMutableArray<NSImage *> *frames = [NSMutableArray arrayWithCapacity:count];
                NSMutableArray<NSNumber *> *delays = [NSMutableArray arrayWithCapacity:count];
                CGSize pxSize = CGSizeZero;
                size_t limit = MIN(count, (size_t)240);
                for (size_t i = 0; i < limit; i++) {
                    CGImageRef f = CGImageSourceCreateImageAtIndex(src, i, NULL);
                    if (!f) continue;
                    CGSize sz = CGSizeMake(CGImageGetWidth(f), CGImageGetHeight(f));
                    if (pxSize.width == 0) pxSize = sz;
                    [frames addObject:[[NSImage alloc] initWithCGImage:f size:sz]];
                    CGImageRelease(f);
                    NSDictionary *p = CFBridgingRelease(CGImageSourceCopyPropertiesAtIndex(src, i, NULL));
                    NSDictionary *gp = p[(NSString *)kCGImagePropertyGIFDictionary];
                    double d = [gp[(NSString *)kCGImagePropertyGIFUnclampedDelayTime] doubleValue];
                    if (d <= 0) d = [gp[(NSString *)kCGImagePropertyGIFDelayTime] doubleValue];
                    if (d < 0.02) d = 0.08;
                    [delays addObject:@(d)];
                }
                CFRelease(src);
                if (frames.count > 1) {
                    FLDecodedImage *dec = [[FLDecodedImage alloc] init];
                    dec.image = frames.firstObject;
                    dec.pixelSize = pxSize;
                    dec.isAnimatedGIF = YES;
                    dec.gifFrames = frames;
                    dec.gifDelays = delays;
                    return dec;
                }
            } else {
                CFRelease(src);
            }
        }
    }

    CGImageRef cg = [FLImageLoader createCGImageForURL:url maxEdge:maxEdge];
    if (!cg) return nil;
    CGSize sz = CGSizeMake(CGImageGetWidth(cg), CGImageGetHeight(cg));
    NSImage *img = [[NSImage alloc] initWithCGImage:cg size:sz];
    FLHistogramData *hist = [FLHistogramData computeFromCGImage:cg];
    CGImageRelease(cg);
    FLDecodedImage *dec = [[FLDecodedImage alloc] init];
    dec.image = img;
    dec.pixelSize = sz;
    dec.histogram = hist;
    return dec;
}

- (NSString *)cacheKeyForURL:(NSURL *)url maxEdge:(CGFloat)maxEdge {
    return [NSString stringWithFormat:@"%@#%.0f", url.path ?: @"", maxEdge];
}

- (void)loadImageForURL:(NSURL *)url maxEdge:(CGFloat)maxEdge completion:(void (^)(FLDecodedImage * _Nullable))completion {
    NSString *key = [self cacheKeyForURL:url maxEdge:maxEdge];
    FLDecodedImage *cached = [self.imageCache objectForKey:key];
    if (cached) {
        completion(cached);
        return;
    }
    dispatch_async(self.decodeQueue, ^{
        FLDecodedImage *dec = [self decodeSynchronouslyURL:url maxEdge:maxEdge];
        if (dec) [self.imageCache setObject:dec forKey:key];
        dispatch_async(dispatch_get_main_queue(), ^{
            completion(dec);
        });
    });
}

- (void)prefetchURLs:(NSArray<NSURL *> *)urls maxEdge:(CGFloat)maxEdge {
    for (NSURL *u in urls) {
        NSString *key = [self cacheKeyForURL:u maxEdge:maxEdge];
        if ([self.imageCache objectForKey:key]) continue;
        dispatch_async(self.decodeQueue, ^{
            if ([self.imageCache objectForKey:key]) return;
            FLDecodedImage *dec = [self decodeSynchronouslyURL:u maxEdge:maxEdge];
            if (dec) [self.imageCache setObject:dec forKey:key];
        });
    }
}

- (void)loadThumbnailForURL:(NSURL *)url maxEdge:(CGFloat)maxEdge completion:(void (^)(NSImage * _Nullable))completion {
    NSString *key = [self cacheKeyForURL:url maxEdge:maxEdge];
    NSImage *cached = [self.thumbCache objectForKey:key];
    if (cached) {
        completion(cached);
        return;
    }
    dispatch_async(self.thumbQueue, ^{
        CGImageRef cg = [FLImageLoader createCGImageForURL:url maxEdge:maxEdge];
        NSImage *img = nil;
        if (cg) {
            img = [[NSImage alloc] initWithCGImage:cg size:NSMakeSize(CGImageGetWidth(cg), CGImageGetHeight(cg))];
            CGImageRelease(cg);
            [self.thumbCache setObject:img forKey:key];
        }
        dispatch_async(dispatch_get_main_queue(), ^{
            completion(img);
        });
    });
}

+ (NSImage *)rotatedImage:(NSImage *)image degreesCW:(NSInteger)degrees {
    return [self transformedImage:image degreesCW:degrees flipH:NO flipV:NO];
}

+ (NSImage *)transformedImage:(NSImage *)image degreesCW:(NSInteger)degrees flipH:(BOOL)flipH flipV:(BOOL)flipV {
    NSInteger d = ((degrees % 360) + 360) % 360;
    if ((d == 0 && !flipH && !flipV) || !image) return image;
    CGImageRef cg = [image CGImageForProposedRect:NULL context:nil hints:nil];
    if (!cg) return image;
    size_t w = CGImageGetWidth(cg), h = CGImageGetHeight(cg);
    size_t nw = (d == 90 || d == 270) ? h : w;
    size_t nh = (d == 90 || d == 270) ? w : h;
    CGColorSpaceRef cs = CGImageGetColorSpace(cg) ?: CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef ctx = CGBitmapContextCreate(NULL, nw, nh, 8, 0, cs, kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    if (!ctx) return image;
    CGContextTranslateCTM(ctx, nw * 0.5, nh * 0.5);
    if (flipH) CGContextScaleCTM(ctx, -1.0, 1.0);
    if (flipV) CGContextScaleCTM(ctx, 1.0, -1.0);
    CGContextRotateCTM(ctx, -d * M_PI / 180.0);
    CGContextDrawImage(ctx, CGRectMake(-((CGFloat)w) * 0.5, -((CGFloat)h) * 0.5, w, h), cg);
    CGImageRef out = CGBitmapContextCreateImage(ctx);
    CGContextRelease(ctx);
    if (!out) return image;
    NSImage *res = [[NSImage alloc] initWithCGImage:out size:NSMakeSize(nw, nh)];
    CGImageRelease(out);
    return res;
}

+ (nullable NSImage *)createClippingOverlayForImage:(NSImage *)image {
    CGImageRef cg = [image CGImageForProposedRect:NULL context:nil hints:nil];
    if (!cg) return nil;
    size_t w = CGImageGetWidth(cg), h = CGImageGetHeight(cg);
    if (w == 0 || h == 0) return nil;
    size_t tw = w, th = h;
    if (tw > 1200 || th > 1200) {
        double sc = 1200.0 / (double)MAX(tw, th);
        tw = MAX(1, (size_t)(tw * sc)); th = MAX(1, (size_t)(th * sc));
    }
    size_t bpr = tw * 4;
    uint8_t *buf = calloc(th, bpr);
    if (!buf) return nil;
    CGColorSpaceRef cs = CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef ctx = CGBitmapContextCreate(buf, tw, th, 8, bpr, cs, kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    if (!ctx) { CGColorSpaceRelease(cs); free(buf); return nil; }
    CGContextDrawImage(ctx, CGRectMake(0, 0, tw, th), cg);
    size_t n = tw * th;
    for (size_t i = 0; i < n; i++) {
        uint8_t r = buf[i*4], g = buf[i*4+1], b = buf[i*4+2];
        if (r >= 252 && g >= 252 && b >= 252) {
            buf[i*4] = 240; buf[i*4+1] = 35; buf[i*4+2] = 35; buf[i*4+3] = 190;
        } else if (r <= 3 && g <= 3 && b <= 3) {
            buf[i*4] = 30; buf[i*4+1] = 110; buf[i*4+2] = 245; buf[i*4+3] = 190;
        } else {
            buf[i*4] = 0; buf[i*4+1] = 0; buf[i*4+2] = 0; buf[i*4+3] = 0;
        }
    }
    CGImageRef out = CGBitmapContextCreateImage(ctx);
    CGContextRelease(ctx);
    CGColorSpaceRelease(cs);
    free(buf);
    if (!out) return nil;
    NSImage *res = [[NSImage alloc] initWithCGImage:out size:NSMakeSize(tw, th)];
    CGImageRelease(out);
    return res;
}

+ (nullable NSImage *)createFocusPeakingOverlayForImage:(NSImage *)image {
    CGImageRef cg = [image CGImageForProposedRect:NULL context:nil hints:nil];
    if (!cg) return nil;
    size_t w = CGImageGetWidth(cg), h = CGImageGetHeight(cg);
    if (w < 4 || h < 4) return nil;
    size_t tw = w, th = h;
    if (tw > 1200 || th > 1200) {
        double sc = 1200.0 / (double)MAX(tw, th);
        tw = MAX(4, (size_t)(tw * sc)); th = MAX(4, (size_t)(th * sc));
    }
    size_t bpr = tw * 4;
    uint8_t *src = calloc(th, bpr);
    uint8_t *dst = calloc(th, bpr);
    if (!src || !dst) { free(src); free(dst); return nil; }
    CGColorSpaceRef cs = CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef sctx = CGBitmapContextCreate(src, tw, th, 8, bpr, cs, kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    if (!sctx) { CGColorSpaceRelease(cs); free(src); free(dst); return nil; }
    CGContextDrawImage(sctx, CGRectMake(0, 0, tw, th), cg);
    CGContextRelease(sctx);

    uint8_t *luma = malloc(tw * th);
    if (luma) {
        for (size_t i = 0; i < tw * th; i++) {
            luma[i] = (uint8_t)((77 * src[i*4] + 150 * src[i*4+1] + 29 * src[i*4+2]) >> 8);
        }
        for (size_t y = 1; y + 1 < th; y++) {
            for (size_t x = 1; x + 1 < tw; x++) {
                int gx = -luma[(y-1)*tw + (x-1)] + luma[(y-1)*tw + (x+1)]
                         - 2*luma[y*tw + (x-1)]  + 2*luma[y*tw + (x+1)]
                         - luma[(y+1)*tw + (x-1)] + luma[(y+1)*tw + (x+1)];
                int gy = -luma[(y-1)*tw + (x-1)] - 2*luma[(y-1)*tw + x] - luma[(y-1)*tw + (x+1)]
                         + luma[(y+1)*tw + (x-1)] + 2*luma[(y+1)*tw + x] + luma[(y+1)*tw + (x+1)];
                int mag = abs(gx) + abs(gy);
                if (mag > 190) {
                    size_t idx = (y * tw + x) * 4;
                    dst[idx] = 35; dst[idx+1] = 240; dst[idx+2] = 110; dst[idx+3] = 215;
                }
            }
        }
        free(luma);
    }
    free(src);
    CGContextRef dctx = CGBitmapContextCreate(dst, tw, th, 8, bpr, cs, kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    CGImageRef out = dctx ? CGBitmapContextCreateImage(dctx) : NULL;
    if (dctx) CGContextRelease(dctx);
    CGColorSpaceRelease(cs);
    free(dst);
    if (!out) return nil;
    NSImage *res = [[NSImage alloc] initWithCGImage:out size:NSMakeSize(tw, th)];
    CGImageRelease(out);
    return res;
}

+ (BOOL)saveRotatedImageAtURL:(NSURL *)url degreesCW:(NSInteger)degrees error:(NSError **)outError {
    NSInteger d = ((degrees % 360) + 360) % 360;
    if (d == 0) return YES;
    if (FLIsRAWURL(url)) {
        if (outError) {
            *outError = [NSError errorWithDomain:@"FLClassic" code:10 userInfo:@{
                NSLocalizedDescriptionKey: FLStr(@"RAW 原片不支持直接覆盖写入旋转，请使用「导出为…」另存。",
                                                 @"RAW files cannot be overwritten with rotation. Use Export As instead.")
            }];
        }
        return NO;
    }
    CGImageRef src = [self createCGImageForURL:url maxEdge:0];
    if (!src) return NO;
    NSImage *orig = [[NSImage alloc] initWithCGImage:src size:NSMakeSize(CGImageGetWidth(src), CGImageGetHeight(src))];
    CGImageRelease(src);
    NSImage *rot = [self rotatedImage:orig degreesCW:d];
    CGImageRef rotCG = [rot CGImageForProposedRect:NULL context:nil hints:nil];
    if (!rotCG) return NO;

    NSString *ext = url.pathExtension.lowercaseString;
    CFStringRef uti = kUTTypeJPEG;
    if ([ext isEqualToString:@"png"]) uti = kUTTypePNG;
    else if ([ext isEqualToString:@"tif"] || [ext isEqualToString:@"tiff"]) uti = kUTTypeTIFF;

    NSURL *tmp = [[url URLByDeletingLastPathComponent] URLByAppendingPathComponent:[NSString stringWithFormat:@".flipic-rot-%@.%@", NSUUID.UUID.UUIDString, ext]];
    CGImageDestinationRef dst = CGImageDestinationCreateWithURL((__bridge CFURLRef)tmp, uti, 1, NULL);
    if (!dst) return NO;
    NSDictionary *props = (uti == kUTTypeJPEG) ? @{ (id)kCGImageDestinationLossyCompressionQuality: @0.94 } : @{};
    CGImageDestinationAddImage(dst, rotCG, (__bridge CFDictionaryRef)props);
    BOOL ok = CGImageDestinationFinalize(dst);
    CFRelease(dst);
    if (!ok) {
        [[NSFileManager defaultManager] removeItemAtURL:tmp error:nil];
        return NO;
    }
    NSURL *replaced = nil;
    ok = [[NSFileManager defaultManager] replaceItemAtURL:url withItemAtURL:tmp backupItemName:nil options:0 resultingItemURL:&replaced error:outError];
    [[FLImageLoader shared] clearCache];
    return ok;
}

@end

#pragma mark - Exporter (with EXIF Gallery Border Frame & Watermark)

@implementation FLExportOptions
- (instancetype)init {
    self = [super init];
    if (self) {
        _format = FLExportJPEG;
        _jpegQuality = 0.92;
        _maxEdge = 0;
        _stripMetadata = NO;
        _addExifBorder = NO;
        _watermarkText = @"";
        _rotationCW = 0;
    }
    return self;
}
@end

@implementation FLExporter

+ (BOOL)exportURL:(NSURL *)srcURL toURL:(NSURL *)dstURL options:(FLExportOptions *)options error:(NSError **)outError {
    CGImageRef baseCG = [FLImageLoader createCGImageForURL:srcURL maxEdge:options.maxEdge];
    if (!baseCG) {
        if (outError) {
            *outError = [NSError errorWithDomain:@"FLClassic" code:20 userInfo:@{
                NSLocalizedDescriptionKey: FLStr(@"无法解码源照片。", @"Could not decode source image.")
            }];
        }
        return NO;
    }

    NSImage *workImg = [[NSImage alloc] initWithCGImage:baseCG size:NSMakeSize(CGImageGetWidth(baseCG), CGImageGetHeight(baseCG))];
    CGImageRelease(baseCG);
    if (options.rotationCW % 360 != 0) {
        workImg = [FLImageLoader rotatedImage:workImg degreesCW:options.rotationCW];
    }
    CGImageRef drawCG = [workImg CGImageForProposedRect:NULL context:nil hints:nil];
    if (!drawCG) return NO;

    CGFloat iw = CGImageGetWidth(drawCG);
    CGFloat ih = CGImageGetHeight(drawCG);
    CGFloat padSide = options.addExifBorder ? round(MAX(iw, ih) * 0.045) : 0;
    CGFloat padBottom = options.addExifBorder ? round(MAX(iw, ih) * 0.125) : 0;
    CGFloat outW = iw + padSide * 2;
    CGFloat outH = ih + padSide + padBottom;

    CGColorSpaceRef cs = CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
    CGContextRef ctx = CGBitmapContextCreate(NULL, (size_t)outW, (size_t)outH, 8, 0, cs,
                                             kCGImageAlphaPremultipliedLast | kCGBitmapByteOrder32Big);
    CGColorSpaceRelease(cs);
    if (!ctx) return NO;

    if (options.addExifBorder) {
        CGContextSetRGBFillColor(ctx, 0.985, 0.985, 0.982, 1.0);
        CGContextFillRect(ctx, CGRectMake(0, 0, outW, outH));
    }
    CGRect photoRect = CGRectMake(padSide, padBottom, iw, ih);
    CGContextDrawImage(ctx, photoRect, drawCG);

    // Draw EXIF border caption or watermark using NSGraphicsContext
    if (options.addExifBorder || options.watermarkText.length > 0) {
        NSGraphicsContext *ngc = [NSGraphicsContext graphicsContextWithCGContext:ctx flipped:NO];
        [NSGraphicsContext saveGraphicsState];
        [NSGraphicsContext setCurrentContext:ngc];

        if (options.addExifBorder) {
            FLExifInfo *exif = [FLExifInfo extractFromURL:srcURL];
            NSString *line1 = exif.camera.length ? exif.camera : [srcURL.lastPathComponent stringByDeletingPathExtension];
            if (exif.lens.length) line1 = [NSString stringWithFormat:@"%@  ·  %@", line1, exif.lens];
            NSString *line2 = exif.summaryBarString;
            CGFloat f1 = MAX(14, round(padBottom * 0.24));
            CGFloat f2 = MAX(12, round(padBottom * 0.18));
            NSDictionary *a1 = @{
                NSFontAttributeName: [NSFont systemFontOfSize:f1 weight:NSFontWeightSemibold],
                NSForegroundColorAttributeName: [NSColor colorWithSRGBRed:0.13 green:0.13 blue:0.15 alpha:1.0],
            };
            NSDictionary *a2 = @{
                NSFontAttributeName: [NSFont monospacedDigitSystemFontOfSize:f2 weight:NSFontWeightRegular],
                NSForegroundColorAttributeName: [NSColor colorWithSRGBRed:0.42 green:0.43 blue:0.47 alpha:1.0],
            };
            NSSize s1 = [line1 sizeWithAttributes:a1];
            NSSize s2 = line2.length ? [line2 sizeWithAttributes:a2] : NSZeroSize;
            CGFloat totalH = s1.height + (line2.length ? s2.height + f2 * 0.35 : 0);
            CGFloat baseY = (padBottom - totalH) * 0.5;
            if (line2.length) {
                [line2 drawAtPoint:NSMakePoint((outW - s2.width) * 0.5, baseY) withAttributes:a2];
                [line1 drawAtPoint:NSMakePoint((outW - s1.width) * 0.5, baseY + s2.height + f2 * 0.35) withAttributes:a1];
            } else {
                [line1 drawAtPoint:NSMakePoint((outW - s1.width) * 0.5, baseY) withAttributes:a1];
            }
        }

        if (options.watermarkText.length > 0) {
            CGFloat wf = MAX(18, round(MIN(iw, ih) * 0.032));
            NSShadow *sh = [[NSShadow alloc] init];
            sh.shadowOffset = NSMakeSize(0, -1.5);
            sh.shadowBlurRadius = 4.0;
            sh.shadowColor = [NSColor colorWithSRGBRed:0 green:0 blue:0 alpha:0.65];
            NSDictionary *wa = @{
                NSFontAttributeName: [NSFont systemFontOfSize:wf weight:NSFontWeightMedium],
                NSForegroundColorAttributeName: [NSColor colorWithSRGBRed:1 green:1 blue:1 alpha:0.86],
                NSShadowAttributeName: sh,
            };
            NSSize ws = [options.watermarkText sizeWithAttributes:wa];
            CGFloat margin = MAX(16, round(MIN(iw, ih) * 0.025));
            [options.watermarkText drawAtPoint:NSMakePoint(NSMaxX(photoRect) - ws.width - margin, NSMinY(photoRect) + margin)
                                withAttributes:wa];
        }

        [NSGraphicsContext restoreGraphicsState];
    }

    CGImageRef finalCG = CGBitmapContextCreateImage(ctx);
    CGContextRelease(ctx);
    if (!finalCG) return NO;

    CFStringRef uti = kUTTypeJPEG;
    if (options.format == FLExportPNG) uti = kUTTypePNG;
    else if (options.format == FLExportTIFF) uti = kUTTypeTIFF;

    NSMutableDictionary *meta = [NSMutableDictionary dictionary];
    if (!options.stripMetadata) {
        CGImageSourceRef src = CGImageSourceCreateWithURL((__bridge CFURLRef)srcURL, NULL);
        if (src) {
            NSDictionary *srcProps = CFBridgingRelease(CGImageSourceCopyPropertiesAtIndex(src, 0, NULL));
            CFRelease(src);
            if (srcProps[(NSString *)kCGImagePropertyExifDictionary]) meta[(NSString *)kCGImagePropertyExifDictionary] = srcProps[(NSString *)kCGImagePropertyExifDictionary];
            if (srcProps[(NSString *)kCGImagePropertyTIFFDictionary]) {
                NSMutableDictionary *t = [srcProps[(NSString *)kCGImagePropertyTIFFDictionary] mutableCopy];
                t[(NSString *)kCGImagePropertyTIFFOrientation] = @1;
                meta[(NSString *)kCGImagePropertyTIFFDictionary] = t;
            }
            if (srcProps[(NSString *)kCGImagePropertyGPSDictionary]) meta[(NSString *)kCGImagePropertyGPSDictionary] = srcProps[(NSString *)kCGImagePropertyGPSDictionary];
        }
    }
    meta[(NSString *)kCGImagePropertyOrientation] = @1;
    if (options.format == FLExportJPEG) {
        meta[(NSString *)kCGImageDestinationLossyCompressionQuality] = @(MAX(0.5, MIN(1.0, options.jpegQuality)));
    }

    CGImageDestinationRef dst = CGImageDestinationCreateWithURL((__bridge CFURLRef)dstURL, uti, 1, NULL);
    if (!dst) { CGImageRelease(finalCG); return NO; }
    CGImageDestinationAddImage(dst, finalCG, (__bridge CFDictionaryRef)meta);
    BOOL ok = CGImageDestinationFinalize(dst);
    CFRelease(dst);
    CGImageRelease(finalCG);
    return ok;
}

+ (NSInteger)copyItems:(NSArray<FLPhotoItem *> *)items toFolder:(NSURL *)folderURL error:(NSError **)outError {
    NSFileManager *fm = [NSFileManager defaultManager];
    NSInteger copied = 0;
    for (FLPhotoItem *it in items) {
        NSString *base = [it.fileName stringByDeletingPathExtension];
        NSString *ext = it.fileName.pathExtension;
        NSURL *dst = [folderURL URLByAppendingPathComponent:it.fileName];
        int suffix = 2;
        while ([fm fileExistsAtPath:dst.path]) {
            NSString *cand = ext.length ? [NSString stringWithFormat:@"%@-%d.%@", base, suffix++, ext]
                                        : [NSString stringWithFormat:@"%@-%d", base, suffix++];
            dst = [folderURL URLByAppendingPathComponent:cand];
        }
        if ([fm copyItemAtURL:it.url toURL:dst error:outError]) {
            copied++;
            // Copy XMP sidecar if present
            NSURL *xmp = [[it.url URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
            if ([fm fileExistsAtPath:xmp.path]) {
                NSURL *dstXmp = [[dst URLByDeletingPathExtension] URLByAppendingPathExtension:@"xmp"];
                [fm copyItemAtURL:xmp toURL:dstXmp error:nil];
            }
        }
    }
    return copied;
}

@end

#pragma mark - Vector Icons (100% CoreGraphics, Zero SF Symbols)

@implementation FLIcons

+ (NSImage *)iconNamed:(NSString *)name size:(CGFloat)size color:(NSColor *)color {
    NSImage *img = [NSImage imageWithSize:NSMakeSize(size, size) flipped:NO drawingHandler:^BOOL(NSRect r) {
        CGContextRef ctx = [[NSGraphicsContext currentContext] CGContext];
        CGContextSetStrokeColorWithColor(ctx, color.CGColor);
        CGContextSetFillColorWithColor(ctx, color.CGColor);
        CGContextSetLineWidth(ctx, 1.45);
        CGContextSetLineCap(ctx, kCGLineCapRound);
        CGContextSetLineJoin(ctx, kCGLineJoinRound);
        CGFloat s = size;

        if ([name isEqualToString:@"folder"]) {
            CGMutablePathRef p = CGPathCreateMutable();
            CGPathMoveToPoint(p, NULL, s*0.14, s*0.24);
            CGPathAddLineToPoint(p, NULL, s*0.86, s*0.24);
            CGPathAddLineToPoint(p, NULL, s*0.86, s*0.72);
            CGPathAddLineToPoint(p, NULL, s*0.48, s*0.72);
            CGPathAddLineToPoint(p, NULL, s*0.38, s*0.82);
            CGPathAddLineToPoint(p, NULL, s*0.14, s*0.82);
            CGPathCloseSubpath(p);
            CGContextAddPath(ctx, p); CGContextStrokePath(ctx); CGPathRelease(p);
        } else if ([name isEqualToString:@"prev"]) {
            CGContextMoveToPoint(ctx, s*0.64, s*0.20);
            CGContextAddLineToPoint(ctx, s*0.34, s*0.50);
            CGContextAddLineToPoint(ctx, s*0.64, s*0.80);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"next"]) {
            CGContextMoveToPoint(ctx, s*0.36, s*0.20);
            CGContextAddLineToPoint(ctx, s*0.66, s*0.50);
            CGContextAddLineToPoint(ctx, s*0.36, s*0.80);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"rotL"]) {
            CGContextAddArc(ctx, s*0.52, s*0.48, s*0.28, M_PI*0.65, -M_PI*0.35, 1);
            CGContextStrokePath(ctx);
            CGContextMoveToPoint(ctx, s*0.26, s*0.72);
            CGContextAddLineToPoint(ctx, s*0.24, s*0.52);
            CGContextAddLineToPoint(ctx, s*0.44, s*0.56);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"rotR"]) {
            CGContextAddArc(ctx, s*0.48, s*0.48, s*0.28, M_PI*0.35, M_PI*1.35, 0);
            CGContextStrokePath(ctx);
            CGContextMoveToPoint(ctx, s*0.74, s*0.72);
            CGContextAddLineToPoint(ctx, s*0.76, s*0.52);
            CGContextAddLineToPoint(ctx, s*0.56, s*0.56);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"compare"]) {
            CGContextStrokeRect(ctx, CGRectMake(s*0.14, s*0.20, s*0.32, s*0.60));
            CGContextStrokeRect(ctx, CGRectMake(s*0.54, s*0.20, s*0.32, s*0.60));
        } else if ([name isEqualToString:@"filmstrip"]) {
            CGContextStrokeRect(ctx, CGRectMake(s*0.14, s*0.22, s*0.72, s*0.56));
            CGContextMoveToPoint(ctx, s*0.14, s*0.42); CGContextAddLineToPoint(ctx, s*0.86, s*0.42);
            CGContextMoveToPoint(ctx, s*0.38, s*0.22); CGContextAddLineToPoint(ctx, s*0.38, s*0.42);
            CGContextMoveToPoint(ctx, s*0.62, s*0.22); CGContextAddLineToPoint(ctx, s*0.62, s*0.42);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"hist"]) {
            CGContextMoveToPoint(ctx, s*0.14, s*0.22);
            CGContextAddLineToPoint(ctx, s*0.86, s*0.22);
            CGContextMoveToPoint(ctx, s*0.18, s*0.22);
            CGContextAddLineToPoint(ctx, s*0.32, s*0.54);
            CGContextAddLineToPoint(ctx, s*0.46, s*0.40);
            CGContextAddLineToPoint(ctx, s*0.62, s*0.78);
            CGContextAddLineToPoint(ctx, s*0.82, s*0.22);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"info"]) {
            CGContextStrokeEllipseInRect(ctx, CGRectMake(s*0.16, s*0.16, s*0.68, s*0.68));
            CGContextMoveToPoint(ctx, s*0.50, s*0.30); CGContextAddLineToPoint(ctx, s*0.50, s*0.54);
            CGContextStrokePath(ctx);
            CGContextFillEllipseInRect(ctx, CGRectMake(s*0.46, s*0.63, s*0.08, s*0.08));
        } else if ([name isEqualToString:@"export"]) {
            CGContextMoveToPoint(ctx, s*0.22, s*0.46);
            CGContextAddLineToPoint(ctx, s*0.22, s*0.20);
            CGContextAddLineToPoint(ctx, s*0.78, s*0.20);
            CGContextAddLineToPoint(ctx, s*0.78, s*0.46);
            CGContextMoveToPoint(ctx, s*0.50, s*0.34);
            CGContextAddLineToPoint(ctx, s*0.50, s*0.82);
            CGContextMoveToPoint(ctx, s*0.34, s*0.66);
            CGContextAddLineToPoint(ctx, s*0.50, s*0.82);
            CGContextAddLineToPoint(ctx, s*0.66, s*0.66);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"trash"]) {
            CGContextMoveToPoint(ctx, s*0.20, s*0.74); CGContextAddLineToPoint(ctx, s*0.80, s*0.74);
            CGContextMoveToPoint(ctx, s*0.38, s*0.74); CGContextAddLineToPoint(ctx, s*0.42, s*0.84);
            CGContextAddLineToPoint(ctx, s*0.58, s*0.84); CGContextAddLineToPoint(ctx, s*0.62, s*0.74);
            CGContextMoveToPoint(ctx, s*0.28, s*0.74); CGContextAddLineToPoint(ctx, s*0.32, s*0.20);
            CGContextAddLineToPoint(ctx, s*0.68, s*0.20); CGContextAddLineToPoint(ctx, s*0.72, s*0.74);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"play"]) {
            CGContextMoveToPoint(ctx, s*0.32, s*0.22);
            CGContextAddLineToPoint(ctx, s*0.78, s*0.50);
            CGContextAddLineToPoint(ctx, s*0.32, s*0.78);
            CGContextClosePath(ctx);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"fit"]) {
            CGFloat a = s*0.18, b = s*0.36, c = s*0.64, d = s*0.82;
            CGContextMoveToPoint(ctx, a, b); CGContextAddLineToPoint(ctx, a, a); CGContextAddLineToPoint(ctx, b, a);
            CGContextMoveToPoint(ctx, c, a); CGContextAddLineToPoint(ctx, d, a); CGContextAddLineToPoint(ctx, d, b);
            CGContextMoveToPoint(ctx, d, c); CGContextAddLineToPoint(ctx, d, d); CGContextAddLineToPoint(ctx, c, d);
            CGContextMoveToPoint(ctx, b, d); CGContextAddLineToPoint(ctx, a, d); CGContextAddLineToPoint(ctx, a, c);
            CGContextStrokePath(ctx);
        } else if ([name isEqualToString:@"pick"]) {
            CGContextMoveToPoint(ctx, s*0.26, s*0.18);
            CGContextAddLineToPoint(ctx, s*0.26, s*0.82);
            CGContextAddLineToPoint(ctx, s*0.76, s*0.66);
            CGContextAddLineToPoint(ctx, s*0.26, s*0.48);
            CGContextStrokePath(ctx);
        }
        return YES;
    }];
    img.template = NO;
    return img;
}

@end
