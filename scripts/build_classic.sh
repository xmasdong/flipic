#!/bin/bash
# 编译、校验 macOS 10.13 ABI 兼容性、签名并公证 Flipic Lens Classic（纯 Objective-C，零 Swift 依赖）
# 用法：
#   ./scripts/build_classic.sh          # 编译通用二进制 + 严格 10.13 符号校验 + 组装 .app（不公证，便于自测）
#   ./scripts/build_classic.sh --release # 完整 Developer ID 签名 + DMG + Apple 公证
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION=$(/usr/libexec/PlistBuddy -c "Print CFBundleShortVersionString" Resources/Info.plist)
OUT="build"
APP="$OUT/Flipic Lens Classic.app"
DMG="$OUT/Flipic-Lens-Classic-$VERSION-macOS10.13.dmg"
SRCS=(src/main.m src/FLCore.m src/FLCanvasView.m src/FLFilmstripView.m src/FLInfoPanelView.m src/FLViewerWindowController.m src/FLAppDelegate.m)
FRAMEWORKS=(-framework Cocoa -framework ImageIO -framework QuartzCore -framework CoreServices)
COMMON_FLAGS=(-O2 -fobjc-arc -Wall -Werror=unguarded-availability-new -Wno-deprecated-declarations)

rm -rf "$OUT"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"

echo "==> Compiling x86_64 slice (strict macOS 10.13 deployment target)..."
clang -arch x86_64 -mmacosx-version-min=10.13 "${COMMON_FLAGS[@]}" "${SRCS[@]}" "${FRAMEWORKS[@]}" -o "$OUT/FlipicClassic-x86_64"

echo "==> Strict macOS 10.13 ABI verification on x86_64 slice..."
otool -l "$OUT/FlipicClassic-x86_64" | grep -A3 "LC_VERSION_MIN_MACOSX"
if ! otool -l "$OUT/FlipicClassic-x86_64" | grep -A2 "LC_VERSION_MIN_MACOSX" | grep -q "version 10.13"; then
    echo "✘ x86_64 slice is NOT targeting macOS 10.13!" >&2
    exit 1
fi
echo "--- Linked libraries (x86_64) ---"
otool -L "$OUT/FlipicClassic-x86_64"
if otool -L "$OUT/FlipicClassic-x86_64" | grep -iE "swift|UniformTypeIdentifiers|CryptoKit|Vision|StoreKit|Spatial"; then
    echo "✘ Found post-10.13 or Swift runtime dependency in x86_64 slice!" >&2
    exit 1
fi
echo "✔ x86_64 slice passed strict macOS 10.13 ABI check (zero Swift / post-10.13 libs)"

echo "==> Compiling arm64 slice (macOS 11.0+ for Apple Silicon)..."
clang -arch arm64 -mmacosx-version-min=11.0 "${COMMON_FLAGS[@]}" "${SRCS[@]}" "${FRAMEWORKS[@]}" -o "$OUT/FlipicClassic-arm64"

echo "==> Creating universal binary..."
lipo -create "$OUT/FlipicClassic-x86_64" "$OUT/FlipicClassic-arm64" -output "$APP/Contents/MacOS/FlipicClassic"
rm -f "$OUT/FlipicClassic-x86_64" "$OUT/FlipicClassic-arm64"
strip -x "$APP/Contents/MacOS/FlipicClassic"

cp Resources/Info.plist "$APP/Contents/Info.plist"
cp Resources/Flipic.icns "$APP/Contents/Resources/Flipic.icns"

if [ "${1:-}" != "--release" ]; then
    codesign --force --sign - "$APP"
    echo "✔ Built ad-hoc app for local test: $APP"
    exit 0
fi

# Developer ID 签名 + 公证 + DMG
ENV_FILE="${DEVID_ENV:-scripts/devid.env}"
[ -f "$ENV_FILE" ] && source "$ENV_FILE"
: "${IDENTITY:?缺少 IDENTITY}"
: "${KEY_ID:?缺少 KEY_ID}"
: "${ISSUER:?缺少 ISSUER}"
KEY_PATH="${KEY_PATH:-$HOME/.appstoreconnect/private_keys/AuthKey_${KEY_ID}.p8}"

codesign --force --options runtime --timestamp --sign "$IDENTITY" "$APP"
codesign --verify --strict --verbose=2 "$APP"

STAGE="$OUT/dmg-stage"
mkdir -p "$STAGE"
cp -R "$APP" "$STAGE/"
ln -s /Applications "$STAGE/Applications"
hdiutil create -volname "Flipic Lens Classic" -srcfolder "$STAGE" -ov -format UDZO "$DMG" >/dev/null
rm -rf "$STAGE"
codesign --force --timestamp --sign "$IDENTITY" "$DMG"

AUTH=(--key "$KEY_PATH" --key-id "$KEY_ID" --issuer "$ISSUER")
SUB_ID=$(xcrun notarytool submit "$DMG" "${AUTH[@]}" --output-format json | python3 -c 'import json,sys; print(json.load(sys.stdin).get("id",""))')
[ -n "$SUB_ID" ] || { echo "✘ 公证提交失败" >&2; exit 1; }
echo "公证提交 ID: $SUB_ID"
while true; do
    STATUS=$(xcrun notarytool info "$SUB_ID" "${AUTH[@]}" --output-format json 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin).get("status",""))' 2>/dev/null || true)
    echo "$(date +%H:%M) ${STATUS:-查询中}"
    case "$STATUS" in
        Accepted) break ;;
        Invalid|Rejected) xcrun notarytool log "$SUB_ID" "${AUTH[@]}" >&2 || true; exit 1 ;;
    esac
    sleep 25
done
xcrun stapler staple "$DMG"
xcrun stapler validate "$DMG"
spctl --assess --type open --context context:primary-signature --verbose=2 "$DMG"
echo "✔ 签名公证完成: $DMG"
