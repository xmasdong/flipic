# Flipic Lens Classic (macOS 10.13+)

Pure Objective-C + AppKit + ImageIO legacy edition of Flipic Lens, built on the isolated `legacy-10.13` branch with **zero Swift runtime dependencies** and strict `-mmacosx-version-min=10.13 -Werror=unguarded-availability-new` verification.

## Features
- Zero-import folder browsing (`←/→`) across 30+ image & camera RAW formats + animated GIF playback + async ±2 prefetching
- Fujifilm RAF embedded-JPEG fallback for newer Fuji bodies on older macOS
- Hold `0` for 100% focus inspection at cursor, Option+drag center zoom, scroll/pinch zoom & pan
- 1–5 star ratings persisted to Lightroom/Bridge/Capture One compatible `.xmp` sidecars + `P` Pick flags + Picked/Star filters
- 2-up Side-by-Side Compare (`C`) with synchronized zoom & pan
- Live RGB + Luminance Histogram (`H`) and EXIF Info Sidebar (`I`) with one-click Copy EXIF
- Bottom / Left / Right dockable Filmstrip (`T`)
- 90° rotation (`R`/`L`, `⌘S`), Slideshow (`Space`), Export JPEG/PNG/TIFF with optional EXIF Gallery Border Frame / Watermark / Strip GPS (`⌘E`), Batch Export Originals + XMP (`⇧⌘E`), Print (`⌘P`), Move to Trash + Undo Trash (`⌘⌫`/`⌘Z`), Rename (`Return`), configurable `⌘W` close behavior (`⌘,`)

## Build & Notarize
```bash
./scripts/build_classic.sh            # Build universal .app + strict 10.13 ABI check
./scripts/build_classic.sh --release  # Developer ID sign + DMG + Apple notarization
```
