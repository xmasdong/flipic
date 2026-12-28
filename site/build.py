#!/usr/bin/env python3
"""生成 flipic.app 官网：中文在根目录，英文在 /en/。
用法：python3 site/build.py   产出到 site/public，再在 site/ 下 wrangler deploy（Worker 静态资源 + flipic.app 自定义域名）
截图、图标、安装包从 docs/ 复制（docs/ 继续给 GitHub Pages 上的旧地址用）。"""
import html, json, re, shutil
from pathlib import Path

from release_history import COPY as HISTORY_COPY, add_translated_notes, load_releases, render_history
from features_page import home_features_cta, load_all_feature_locales, render_features_page
from pro_studio import render_pro_studio_blocks
from honest_discount import load_honest_discount_guides
from locales.compare_guides import load_compare_guides
from locales.compare_guides_v2 import load_compare_guides_v2
from locales.studio import EXPORT_PNG, PNG_SCOPES, STUDIO

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DOCS = REPO / "docs"
OUT = ROOT / "public"
BASE = "https://flipic.app"
UPDATED = "2026-12-27"
# 水印功能 1.0.43 发布后改成 True；False 时站点里不出现任何水印文字和图片
SHOW_WATERMARK = True
# Windows 版候补名单：首页的留邮箱区块、首屏的「用 Windows？」链接、隐私政策里的说明。False 时三处都不生成（Worker 的 /api/waitlist 不受影响）
SHOW_WINDOWS_WAITLIST = True
VERSION = json.loads((DOCS / "version.json").read_text())["version"]
RELEASES = load_releases()
COLLAGE_GUIDES = "/en/guides/mac-photo-collage-maker-grid-freeform/"
EXPORTS = ROOT / "src" / "exports"
SIZE = f"{(DOCS / 'download' / 'Flipic.dmg').stat().st_size / 1_000_000:.1f} MB"
# 样式和脚本按内容取版本号：它们缓存一年，内容一变地址就变
import hashlib
# 截图也一样：放进按内容命名的子文件夹，换了图地址就变
SHOTS_V = hashlib.sha1(b"".join(f.read_bytes() for f in sorted((REPO / "docs/shots").iterdir()) if f.is_file() and (SHOW_WATERMARK or not f.name.startswith("wm-")))).hexdigest()[:8]
SHOTS = f"/shots/{SHOTS_V}/"
EXPORT_V = hashlib.sha1(b"".join(f.read_bytes() for f in sorted(EXPORTS.glob("*.png")))).hexdigest()[:8]
EXPORT_URL = f"/exports/{EXPORT_V}/"
MEDIA_DIR = (ROOT / "media_dist") if (ROOT / "media_dist").exists() else (REPO / "docs/media")
MEDIA_FILES = sorted(f for f in MEDIA_DIR.iterdir() if f.is_file() and f.name.startswith("flipic-lens-promo-")) if MEDIA_DIR.exists() else []
MEDIA_V = hashlib.sha1(b"".join(f.read_bytes() for f in MEDIA_FILES)).hexdigest()[:8] if MEDIA_FILES else "00000000"
MEDIA = f"/media/{MEDIA_V}/"
ASSET_V = hashlib.sha1((ROOT / "src/site.css").read_bytes() + (ROOT / "src/site.js").read_bytes()).hexdigest()[:10]
GITHUB = "https://github.com/xmasdong/flipic"
# IndexNow：发布后把网址推给 Bing / Yandex 等，密钥本来就是公开放在网站上的
INDEXNOW_KEY = "b3c572183d825917ef4d3b1eae8c1035"


def github_stars():
    """生成时读一次星标数写进页面，不在浏览器里加载 GitHub 的脚本；读不到就只显示按钮"""
    import subprocess
    try:
        out = subprocess.run(["gh", "api", "repos/xmasdong/flipic", "--jq", ".stargazers_count"],
                             capture_output=True, text=True, timeout=20)
        return int(out.stdout.strip())
    except Exception:
        return None


STARS = github_stars()
GITHUB_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 '
               '5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 '
               '1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 '
               '0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 '
               '3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')

# 多语种元信息与对等页面组（严格互指 hreflang）
LOCALE_ORDER = ("zh", "zh-hant", "en", "ja", "ko", "de", "fr", "es", "it", "ru", "vi", "tr", "pt-br", "ar")
EXTRA_LOCALES = ("ja", "zh-hant", "ko", "de", "fr", "es")
LITE_LOCALES = ("it", "ru", "vi", "tr", "pt-br", "ar")
LOCALE_META = {
    "zh":      {"bcp47": "zh-CN",   "og": "zh_CN", "label": "简体中文",   "home": "/"},
    "zh-hant": {"bcp47": "zh-Hant", "og": "zh_TW", "label": "繁體中文",   "home": "/zh-hant/"},
    "en":      {"bcp47": "en",      "og": "en_US", "label": "English",    "home": "/en/"},
    "ja":      {"bcp47": "ja",      "og": "ja_JP", "label": "日本語",     "home": "/ja/"},
    "ko":      {"bcp47": "ko",      "og": "ko_KR", "label": "한국어",     "home": "/ko/"},
    "de":      {"bcp47": "de",      "og": "de_DE", "label": "Deutsch",    "home": "/de/"},
    "fr":      {"bcp47": "fr",      "og": "fr_FR", "label": "Français",   "home": "/fr/"},
    "es":      {"bcp47": "es",      "og": "es_ES", "label": "Español",    "home": "/es/"},
    "it":      {"bcp47": "it",      "og": "it_IT", "label": "Italiano",   "home": "/it/"},
    "ru":      {"bcp47": "ru",      "og": "ru_RU", "label": "Русский",    "home": "/ru/"},
    "vi":      {"bcp47": "vi",      "og": "vi_VN", "label": "Tiếng Việt", "home": "/vi/"},
    "tr":      {"bcp47": "tr",      "og": "tr_TR", "label": "Türkçe",     "home": "/tr/"},
    "pt-br":   {"bcp47": "pt-BR",   "og": "pt_BR", "label": "Português",  "home": "/pt-br/"},
    "ar":      {"bcp47": "ar",      "og": "ar_AR", "label": "العربية",    "home": "/ar/", "dir": "rtl"},
}
LITE_EN_PATHS = {
    "/en/",
    "/en/features/",
    "/en/pro/",
    "/en/guides/",
    "/en/guides/mac-preview-next-image/",
    "/en/guides/view-exif-data-photo-info-mac/",
    "/en/guides/mac-photo-collage-maker-grid-freeform/",
    "/en/guides/print-multiple-photos-one-page-contact-sheet-mac/",
    "/en/guides/open-source-image-viewers-mac/",
    "/en/guides/combine-photos-side-by-side-vertical-mac/",
    "/en/guides/batch-resize-compress-images-mac/",
    "/en/guides/copy-text-from-image-mac-offline/",
    "/en/guides/mac-photo-viewer-like-windows/",
    "/en/guides/batch-convert-heic-to-jpg-mac/",
    "/en/guides/view-raw-files-mac/",
    "/en/guides/fix-wrong-image-extension-mac/",
    "/en/guides/turbocollage-collageit-alternative-mac/",
    "/en/guides/canva-vs-local-collage-maker-mac/",
    "/en/guides/photoshop-indesign-photo-collage-alternative-mac/",
    "/en/guides/honeyview-bandiview-alternative-mac/",
    "/en/guides/irfanview-for-mac/",
    "/en/guides/fastrawviewer-alternative-mac/",
    "/en/guides/xnview-mp-alternative-mac/",
    "/en/guides/adobe-bridge-alternative-mac/",
    "/en/guides/photo-mechanic-alternative-mac/",
    "/en/guides/flowvision-alternative/",
    "/en/guides/cull-before-lightroom/",
    "/en/guides/compare-photos-side-by-side-mac/",
    "/en/guides/check-shutter-count-serial-copyright-proof-mac/",
    "/en/guides/exif-photo-frame-mac/",
    "/en/guides/faststone-acdsee-alternative-mac/",
    "/en/guides/lightroom-culling-alternative-mac/",
    "/en/guides/apolloone-alternative/",
    "/en/guides/cube-lut-preview-photos-mac/",
    "/en/guides/check-focus-histogram-zebra-mac/",
}
MULTI_LOCALE_EN_PATHS = {
    "/en/",
    "/en/features/",
    "/en/pro/",
    "/en/compare/",
    "/en/guides/",
    "/en/changelog/",
    "/en/guides/cull-large-photo-folders-exfat-mac/",
    "/en/guides/multi-camera-raw-jpg-culling-export-mac/",
    "/en/guides/photo-mechanic-alternative-mac/",
    "/en/guides/fastrawviewer-alternative-mac/",
    "/en/guides/adobe-bridge-alternative-mac/",
    "/en/guides/mac-preview-next-image/",
    "/en/guides/cull-before-lightroom/",
    "/en/guides/cull-photos-on-mac/",
    "/en/guides/fast-photo-viewer-external-hard-drive-mac/",
    "/en/guides/mac-photo-viewer-benchmark/",
    "/en/guides/open-source-image-viewers-mac/",
    "/en/guides/xnview-mp-alternative-mac/",
    "/en/guides/apolloone-alternative/",
    "/en/guides/flowvision-alternative/",
    "/en/guides/read-iptc-caption-mac/",
    "/en/guides/view-raw-files-mac/",
    "/en/guides/irfanview-for-mac/",
    "/en/guides/batch-convert-heic-to-jpg-mac/",
    "/en/guides/check-focus-histogram-zebra-mac/",
    "/en/guides/compare-photos-side-by-side-mac/",
    "/en/guides/mac-photo-collage-maker-grid-freeform/",
    "/en/guides/check-shutter-count-serial-copyright-proof-mac/",
    "/en/guides/print-multiple-photos-one-page-contact-sheet-mac/",
    "/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
    "/en/guides/exif-photo-frame-mac/",
    "/en/guides/match-client-photo-list-mac/",
    "/en/guides/exif-batch-rename-photos-mac/",
    "/en/guides/cube-lut-preview-photos-mac/",
    "/en/guides/fix-wrong-image-extension-mac/",
    "/en/guides/view-exif-data-photo-info-mac/",
    "/en/guides/combine-photos-side-by-side-vertical-mac/",
    "/en/guides/batch-resize-compress-images-mac/",
    "/en/guides/copy-text-from-image-mac-offline/",
    "/en/guides/mac-photo-viewer-like-windows/",
    "/en/guides/turbocollage-collageit-alternative-mac/",
    "/en/guides/canva-vs-local-collage-maker-mac/",
    "/en/guides/photoshop-indesign-photo-collage-alternative-mac/",
    "/en/guides/honeyview-bandiview-alternative-mac/",
    "/en/guides/faststone-acdsee-alternative-mac/",
    "/en/guides/lightroom-culling-alternative-mac/",
    "/en/guides/flipic-lens-crack-free-download/",
}
GLOBE_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
              'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
              '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/>'
              '<path d="M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>')

# 中英页面一一对应，用来写 hreflang 和语言切换
PAIRS = {
    "/": "/en/",
    "/features/": "/en/features/",
    "/guides/mac-next-image/": "/en/guides/mac-preview-next-image/",
    "/guides/heic-to-jpg-mac/": "/en/guides/batch-convert-heic-to-jpg-mac/",
    "/guides/windows-image-viewer-for-mac/": "/en/guides/irfanview-for-mac/",
    "/guides/cull-event-photos/": "/en/guides/cull-photos-on-mac/",
    "/pro/": "/en/pro/",
    "/guides/mac-image-viewer-recommend/": "/en/guides/open-source-image-viewers-mac/",
    "/guides/flowvision-mac/": "/en/guides/flowvision-alternative/",
    "/guides/adobe-bridge-mac/": "/en/guides/adobe-bridge-alternative-mac/",
    "/guides/photo-mechanic-mac/": "/en/guides/photo-mechanic-alternative-mac/",
    "/guides/xnview-mp-mac/": "/en/guides/xnview-mp-alternative-mac/",
    "/guides/fastrawviewer-mac/": "/en/guides/fastrawviewer-alternative-mac/",
    "/compare/": "/en/compare/",
    "/guides/read-iptc-caption-mac/": "/en/guides/read-iptc-caption-mac/",
    "/guides/mac-view-raw/": "/en/guides/view-raw-files-mac/",
    "/guides/external-drive-slow-photos-mac/": "/en/guides/fast-photo-viewer-external-hard-drive-mac/",
    "/guides/mac-photo-viewer-benchmark/": "/en/guides/mac-photo-viewer-benchmark/",
    "/guides/exif-photo-frame-mac/": "/en/guides/exif-photo-frame-mac/",
    "/guides/check-focus-histogram-zebra-mac/": "/en/guides/check-focus-histogram-zebra-mac/",
    "/guides/match-client-photo-list-mac/": "/en/guides/match-client-photo-list-mac/",
    "/guides/exif-batch-rename-photos-mac/": "/en/guides/exif-batch-rename-photos-mac/",
    "/guides/cube-lut-preview-photos-mac/": "/en/guides/cube-lut-preview-photos-mac/",
    "/guides/fix-wrong-image-extension-mac/": "/en/guides/fix-wrong-image-extension-mac/",
    "/guides/mac-large-photo-folder-exfat-compare/": "/en/guides/cull-large-photo-folders-exfat-mac/",
    "/guides/mac-raw-jpg-culling-export-compare/": "/en/guides/multi-camera-raw-jpg-culling-export-mac/",
    "/guides/mac-photo-collage-grid-freeform/": "/en/guides/mac-photo-collage-maker-grid-freeform/",
    "/guides/mac-check-shutter-count-exif-copyright-proof/": "/en/guides/check-shutter-count-serial-copyright-proof-mac/",
    "/guides/mac-batch-print-photos-contact-sheet-pdf/": "/en/guides/print-multiple-photos-one-page-contact-sheet-mac/",
    "/guides/mac-view-psd-ico-icns-webp-avif-finder-icons/": "/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
    "/guides/mac-view-exif-photo-info/": "/en/guides/view-exif-data-photo-info-mac/",
    "/guides/mac-merge-combine-photos-long-strip/": "/en/guides/combine-photos-side-by-side-vertical-mac/",
    "/guides/mac-batch-resize-compress-images/": "/en/guides/batch-resize-compress-images-mac/",
    "/guides/mac-copy-text-from-image-ocr/": "/en/guides/copy-text-from-image-mac-offline/",
    "/guides/mac-collage-software-compare/": "/en/guides/turbocollage-collageit-alternative-mac/",
    "/guides/canva-meitu-collage-mac-alternative/": "/en/guides/canva-vs-local-collage-maker-mac/",
    "/guides/ps-indesign-wedding-album-collage-mac/": "/en/guides/photoshop-indesign-photo-collage-alternative-mac/",
    "/guides/honeyview-mac-alternative/": "/en/guides/honeyview-bandiview-alternative-mac/",
    "/guides/faststone-acdsee-mac-alternative/": "/en/guides/faststone-acdsee-alternative-mac/",
    "/guides/lightroom-culling-mac-alternative/": "/en/guides/lightroom-culling-alternative-mac/",
    "/guides/apolloone-mac/": "/en/guides/apolloone-alternative/",
    "/guides/flipic-lens-crack-free-download/": "/en/guides/flipic-lens-crack-free-download/",
    "/guides/": "/en/guides/",
    "/changelog/": "/en/changelog/",
}

# Pro 购买：Stripe 付款链接和价格。没填时页面显示「即将开放购买」
# Mac App Store 上的 Flipic Lens（改名前的名字在 private.json 的 store_app_name）。中国大陆区没有上架
APP_STORE_URL = "https://apps.apple.com/app/id6829623097"
APP_STORE_REVIEW_URL = APP_STORE_URL + "?action=write-review"
PRO_BUY_URL = "https://buy.stripe.com/9B66oI6Rg3uocmU2BAcbC02"
# 官网标注为限时价（只在官网，软件里不显示价格）
PRO_PRICE_NOTE = {"zh": "限时价 "}
PRO_PRICE = {"zh": "¥68", "en": "$12.99", "ja": "$12.99", "zh-hant": "$12.99", "ko": "$12.99", "de": "$12.99", "fr": "$12.99", "es": "$12.99",
             "it": "$12.99", "ru": "$12.99", "vi": "$12.99", "tr": "$12.99", "pt-br": "$12.99", "ar": "$12.99"}
PRO_VALUE = {
    "zh": (68, "CNY"), "en": (12.99, "USD"), "ja": (12.99, "USD"),
    "zh-hant": (12.99, "USD"), "ko": (12.99, "USD"), "de": (12.99, "USD"),
    "fr": (12.99, "USD"), "es": (12.99, "USD"),
    "it": (12.99, "USD"), "ru": (12.99, "USD"), "vi": (12.99, "USD"),
    "tr": (12.99, "USD"), "pt-br": (12.99, "USD"), "ar": (12.99, "USD"),
}   # GA4 begin_checkout 的金额
# GA4（媒体资源 flipic.app）。欧洲经济区、英国、瑞士默认不写统计 cookie（Consent Mode 无 cookie 请求），其他地区照常统计；
# 广告相关一律关闭。埋点在 src/site.js，付款成功页的 purchase 在 pay.flipic.app 的 worker 里
GA_ID = "G-YBHEXX64G3"
GA_EEA = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"]
# 隐私政策和用户协议里要写明的三项，由用户填写；有一项没填，这两页就不生成，页脚也不放链接
LEGAL = {
    "operator": {"zh": "Flipic Lens 团队", "en": "Flipic Lens Team"},   # 运营主体
    "email": "support@flipic.app",      # 联系邮箱，Cloudflare Email Routing 转发
    "refund_days": 14,                  # 官网购买 Pro 后几天内可以退款
    "effective": "2026-11-18",   # 生效日期；隐私政策新增候补名单一节时改成当天
}
# Mac App Store 版的名字只放在本机的 site/private.json（不进公开仓库）；没有时页面写「Mac App Store 版」
_private = ROOT / "private.json"
STORE_NAME = json.loads(_private.read_text()).get("store_app_name", "") if _private.exists() else ""
LEGAL_READY = bool(LEGAL["operator"]["zh"] and LEGAL["operator"]["en"] and LEGAL["email"] and LEGAL["refund_days"])
if LEGAL_READY:
    PAIRS.update({"/privacy/": "/en/privacy/", "/terms/": "/en/terms/"})
PAIRS_REV = {v: k for k, v in PAIRS.items()}

# 统一构造每个页面严格互指的多语种映射 ALT_MAP[path] = {lang_code: path}
ALT_MAP = {}
for _zh_p, _en_p in PAIRS.items():
    _grp = {"zh": _zh_p, "en": _en_p}
    if _en_p in MULTI_LOCALE_EN_PATHS:
        _suffix = _en_p[len("/en"):]
        for _loc in EXTRA_LOCALES:
            _grp[_loc] = f"/{_loc}{_suffix}"
    if _en_p in LITE_EN_PATHS:
        _suffix = _en_p[len("/en"):]
        for _loc in LITE_LOCALES:
            _grp[_loc] = f"/{_loc}{_suffix}"
    for _p in _grp.values():
        ALT_MAP[_p] = _grp

# 仅有英文 + 多语种（无简体中文对等页）的多语种组
for _en_p in MULTI_LOCALE_EN_PATHS | LITE_EN_PATHS:
    if _en_p not in ALT_MAP:
        _grp = {"en": _en_p}
        _suffix = _en_p[len("/en"):]
        if _en_p in MULTI_LOCALE_EN_PATHS:
            for _loc in EXTRA_LOCALES:
                _grp[_loc] = f"/{_loc}{_suffix}"
        if _en_p in LITE_EN_PATHS:
            for _loc in LITE_LOCALES:
                _grp[_loc] = f"/{_loc}{_suffix}"
        for _p in _grp.values():
            ALT_MAP[_p] = _grp

# 单语种专属指南也要自引用 hreflang（避免被审计为缺失）
for _solo_lang, _solo_path in [
    ("zh", "/guides/star-rating-lightroom/"),
    ("zh", "/guides/burst-closed-eyes-cleanup/"),
]:
    if _solo_path not in ALT_MAP:
        ALT_MAP[_solo_path] = {_solo_lang: _solo_path}

DOWNLOAD_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                 'stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></svg>')

T = {
    "zh": {
        "lang": "zh-CN", "home": "/", "features": "功能", "guides": "指南", "faq": "常见问题",
        "other": "English", "download": "免费下载 Mac 版", "github_alt": "也可以从 <a href=\"{gh}/releases/latest\">GitHub</a> 下载，或者到 <a href=\"{store}\">Mac App Store</a>（中国大陆区暂未上架；已从商店下载欢迎<a href=\"{review}\">留一条评价</a>）",
        "facts": ["免费开源", f"安装包约 {SIZE}", "macOS 12 或更新", "Apple 芯片与 Intel 通用", "已通过 Apple 公证", "不用账号"],
        "phone": "Flipic Lens 是 Mac 软件，手机上装不了。复制网址，到 Mac 的浏览器里打开就能下载。",
        "phone_btn": "复制网址 flipic.app", "phone_done": "已复制，到 Mac 上粘贴打开",
        "crumbs_home": "Flipic Lens", "crumbs_guides": "指南", "updated": "更新于 " + UPDATED,
        "cta": "Flipic Lens 是一款免费开源的 Mac 看图软件，双击一张图，左右键就能翻完整个文件夹。",
        "related": "相关指南",
        "footer_credit": "截图中的照片来自 Wikimedia Commons，均为 CC0：圣托里尼 Aidan Meyer、Anthony Delanoix，布莱德湖 Aleš Krivec，哈尔施塔特 Fineas Anton、Martin Horák，冰岛 Alexandre Godreau，优胜美地 John Salzarulo，阳朔 Manon Boyer。",
        "footer_line": "Flipic Lens {v} · MIT 开源 · 原名 PixDeck",
        "src": "源代码", "feedback": "反馈问题", "releases": "更新记录",
        "privacy": "隐私政策", "terms": "用户协议",
    },
    "en": {
        "lang": "en", "home": "/en/", "features": "Features", "guides": "Guides", "faq": "FAQ",
        "other": "中文", "download": "Download for Mac, free", "github_alt": "or get it from <a href=\"{gh}/releases/latest\">GitHub</a> or the <a href=\"{store}\">Mac App Store</a> (installed from there? <a href=\"{review}\">leave a rating</a>)",
        "facts": ["Free and open source", f"About {SIZE} download", "macOS 12 or later", "Apple silicon and Intel", "Notarized by Apple", "No account needed"],
        "phone": "Flipic Lens is a Mac app and can't be installed on a phone. Copy the address and open it in a browser on your Mac.",
        "phone_btn": "Copy flipic.app", "phone_done": "Copied. Paste it on your Mac.",
        "crumbs_home": "Flipic Lens", "crumbs_guides": "Guides", "updated": "Updated " + UPDATED,
        "cta": "Flipic Lens is a free, open-source image viewer for Mac: double-click one photo and page through the whole folder with the arrow keys.",
        "related": "More guides",
        "footer_credit": "Photos in the screenshots are from Wikimedia Commons, all CC0: Santorini by Aidan Meyer and Anthony Delanoix, Lake Bled by Aleš Krivec, Hallstatt by Fineas Anton and Martin Horák, Iceland by Alexandre Godreau, Yosemite by John Salzarulo, Yangshuo by Manon Boyer.",
        "footer_line": "Flipic Lens {v} · MIT licensed · formerly PixDeck",
        "src": "Source code", "feedback": "Feedback", "releases": "Release notes",
        "privacy": "Privacy", "terms": "Terms",
    },
}


def esc(s):
    return html.escape(s, quote=True)


def og_image_url(lang):
    return f"{BASE}/og.jpg" if lang == "zh" else f"{BASE}/og-en.jpg"


# 按哥飞 SEO 铁律：已有稳定搜索流量的页面冻结 TDH，不在这里二次改写标题/描述
FROZEN_TDH_PATHS = {
    "/",
    "/en/",
    "/en/guides/mac-preview-next-image/",
    "/en/guides/irfanview-for-mac/",
    "/en/guides/mac-photo-viewer-like-windows/",
    "/guides/mac-next-image/",
    "/guides/mac-image-viewer-recommend/",
}


def fit_meta_title(title, lang, path):
    if path in FROZEN_TDH_PATHS:
        return title
    title = re.sub(r"\s+", " ", title).strip()
    is_cjk = lang in ("zh", "zh-hant", "ja", "ko")
    lim = 36 if is_cjk else 65
    if len(title) <= lim:
        return title
    # 1) 优先去掉末尾品牌后缀 " | Flipic Lens"
    stripped = re.sub(r"\s*\|\s*Flipic Lens\s*$", "", title).strip()
    if len(stripped) <= lim:
        return stripped
    title = stripped
    # 2) 去掉末尾冗余括号说明，例如 " (2026 Comparison)" / "（2026）"
    no_paren = re.sub(r"\s*(?:\([^)]{0,28}\)|（[^）]{0,20}）)\s*$", "", title).strip()
    if len(no_paren) >= (12 if is_cjk else 28) and len(no_paren) <= lim:
        return no_paren
    if len(no_paren) < len(title) and len(no_paren) >= (12 if is_cjk else 28):
        title = no_paren
    if len(title) <= lim:
        return title
    # 3) 按自然分隔符或词边界收口，不切断单词，也不留未闭合括号
    cut = title[:lim]
    if is_cjk:
        for sep in ("：", "？", "｜", "，", "、", "—", " "):
            idx = cut.rfind(sep)
            if idx >= int(lim * 0.55):
                res = cut[:idx].rstrip(" ：:，,、|｜-—")
                break
        else:
            res = cut.rstrip(" ：:，,、|｜-—")
    else:
        for sep in (" — ", " – ", ": ", " | ", " - ", " "):
            idx = cut.rfind(sep)
            if idx >= int(lim * 0.6):
                res = cut[:idx].rstrip(" :,-–—|")
                break
        else:
            res = cut.rstrip(" :,-–—|")
    if res.count("(") > res.count(")"):
        res = res[:res.rfind("(")].rstrip(" :,-–—|")
    if res.count("（") > res.count("）"):
        res = res[:res.rfind("（")].rstrip(" ：:，,、|｜-—")
    return res


def fit_meta_desc(desc, lang, path):
    if path in FROZEN_TDH_PATHS:
        return desc
    desc = re.sub(r"\s+", " ", desc).strip()
    is_cjk = lang in ("zh", "zh-hant", "ja", "ko")
    lim = 95 if is_cjk else 165
    if len(desc) <= lim:
        return desc
    cut = desc[:lim - 1]
    if is_cjk:
        for sep in ("。", "！", "？", "；", "，"):
            idx = cut.rfind(sep)
            if idx >= int(lim * 0.6):
                return cut[:idx].rstrip(" ，,、；;：:·") + ("？" if sep == "？" else "。")
        return cut.rstrip(" ，,、；;：:·") + "。"
    for sep in (". ", "! ", "? ", "; ", ", "):
        idx = cut.rfind(sep)
        if idx >= int(lim * 0.6):
            return cut[:idx].rstrip(" ,;:") + "."
    idx = cut.rfind(" ")
    if idx >= int(lim * 0.6):
        return cut[:idx].rstrip(" ,;:") + "…"
    return cut.rstrip(" ,;:") + "…"


def head(lang, path, title, desc, schema, og_type="website"):
    t = T[lang]
    title = fit_meta_title(title, lang, path)
    desc = fit_meta_desc(desc, lang, path)
    grp = ALT_MAP.get(path)
    alts = ""
    og_alt_lines = []
    if grp:
        alt_lines = []
        for code in LOCALE_ORDER:
            if code in grp:
                alt_lines.append(f'<link rel="alternate" hreflang="{LOCALE_META[code]["bcp47"]}" href="{BASE}{grp[code]}">')
                if code != lang:
                    og_alt_lines.append(f'<meta property="og:locale:alternate" content="{LOCALE_META[code]["og"]}">')
        if "en" in grp:
            alt_lines.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}{grp["en"]}">')
        elif "zh" in grp and len(grp) == 1:
            alt_lines.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}{grp["zh"]}">')
        alts = "\n".join(alt_lines) + "\n"
    og_alts = ("\n".join(og_alt_lines) + "\n") if og_alt_lines else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    og_loc = t.get("og_locale", LOCALE_META[lang]["og"])
    og_img = og_image_url(lang)
    skip_txt = t.get("skip", "跳到正文" if lang == "zh" else "Skip to content")
    dir_attr = f' dir="{LOCALE_META[lang]["dir"]}"' if LOCALE_META[lang].get("dir") else ""
    rss_href = f"{BASE}/rss.xml" if lang in ("zh", "zh-hant") else f"{BASE}/en/rss.xml"
    rss_title = "Flipic Lens 指南订阅" if lang in ("zh", "zh-hant") else "Flipic Lens Guides"
    return f"""<!doctype html>
<html lang="{t['lang']}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="content-language" content="{t['lang']}">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" type="application/rss+xml" title="{esc(rss_title)}" href="{rss_href}">
{alts}<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/icon-256.png">
<meta name="theme-color" content="#f5f2ea">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Flipic Lens">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:locale" content="{og_loc}">
{og_alts}<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/site.css?v={ASSET_V}">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:{json.dumps(GA_EEA)}}});
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});
gtag('js',new Date());gtag('config','{GA_ID}',{{site_lang:'{lang}'}});</script>
{ld}
</head>
<body>
<a class="skip" href="#main">{esc(skip_txt)}</a>
"""


def header(lang, path):
    t = T[lang]
    grp = ALT_MAP.get(path) or {}
    home = t["home"]
    pro_path = t.get("pro_path", "/pro/" if lang == "zh" else "/en/pro/")
    guides_hub = t.get("guides_hub_path", "/guides/" if lang == "zh" else "/en/guides/")
    lang_aria = t.get("lang_aria", "切换语言" if lang == "zh" else "Language")
    lang_items = []
    for code in LOCALE_ORDER:
        meta = LOCALE_META[code]
        target = grp.get(code, meta["home"])
        cur = ' aria-current="page"' if code == lang else ""
        lang_items.append(
            f'<a class="lang" href="{target}" hreflang="{meta["bcp47"]}" data-lang-code="{code}"{cur}>{meta["label"]}</a>'
        )
    lang_menu = (
        f'<details class="lang-menu">'
        f'<summary aria-label="{esc(lang_aria)}">{GLOBE_ICON}<span>{LOCALE_META[lang]["label"]}</span></summary>'
        f'<div class="lang-list">{"".join(lang_items)}</div>'
        f'</details>'
    )
    features_href = f"{home}features/"
    return f"""<header class="wrap top">
  <a class="brand" href="{home}"><img src="/icon-256.png" alt="" aria-hidden="true" width="30" height="30">Flipic Lens</a>
  <nav>
    <a href="{features_href}">{t['features']}</a>
    <a href="{guides_hub}">{t['guides']}</a>
    <a href="{home}#faq">{t['faq']}</a>
    <a href="{pro_path}">Pro</a>
    {lang_menu}
    {gh_button(lang)}
  </nav>
</header>
"""


def gh_button(lang):
    label = T[lang].get("gh_label", "在 GitHub 上给 Flipic Lens 点星" if lang == "zh" else "Star Flipic Lens on GitHub")
    count = f'<span class="gh-count">{STARS}</span>' if STARS is not None else ""
    return (f'<a class="gh" href="{GITHUB}" aria-label="{esc(label)}" rel="noopener">'
            f'<span class="gh-main">{GITHUB_ICON}<span class="gh-text">Star</span></span>{count}</a>')


def download_block(lang, big=True, brew=False, win=False):
    t = T[lang]
    brew_prefix = t.get("brew", "或者用 Homebrew 装：" if lang == "zh" else "Or with Homebrew: ")
    brew_line = (f'\n<p class="brew">{brew_prefix}'
                 '<code>brew install xmasdong/flipic/flipic-lens</code></p>') if brew else ""
    facts = "".join(f"<li>{f}</li>" for f in t["facts"])
    if brew:
        history = t.get("changelog_path", "/changelog/" if lang == "zh" else "/en/changelog/")
        facts += (f'<li><a href="{history}">{t["releases"]}</a></li>'
                  f'<li><a href="{history}#downloads">{(HISTORY_COPY.get(lang) or HISTORY_COPY["en"])[0]}</a></li>')
    win_link = f'\n  <a class="alt win-link" href="#windows">{WAITLIST[lang]["link"]}</a>' if win else ""
    return f"""<div class="get">
  <a class="btn" href="/download/Flipic.dmg" download>{DOWNLOAD_ICON}{t['download']}</a>
  <span class="alt">{t['github_alt'].format(gh=GITHUB, store=APP_STORE_URL, review=APP_STORE_REVIEW_URL)}</span>{win_link}
</div>
<ul class="facts">{facts}</ul>{brew_line}
<div class="on-phone"><p>{t['phone']}</p><button class="copy" type="button" data-url="https://flipic.app" data-done="{t['phone_done']}">{t['phone_btn']}</button></div>"""


def legal_links(lang):
    if not LEGAL_READY:
        return ""
    t = T[lang]
    pre = t.get("legal_prefix", "" if lang == "zh" else "/en")
    hl = "" if lang in ("zh", "en") else (' hreflang="zh-CN"' if pre == "" else ' hreflang="en"')
    return f' · <a href="{pre}/privacy/"{hl}>{t["privacy"]}</a> · <a href="{pre}/terms/"{hl}>{t["terms"]}</a>'


def footer(lang):
    t = T[lang]
    links = [(g["path"], g["short"]) for g in GUIDES[lang] if not g.get("unlisted")]
    nav = "".join(f'<a href="{p}">{esc(n)}</a>' for p, n in links)
    pre = t.get("legal_prefix", "" if lang == "zh" else "/en")
    changelog_path = t.get("changelog_path", f"{pre}/changelog/")
    footer_line = t['footer_line'].format(v=VERSION)
    if footer_line.startswith("Flipic Lens"):
        footer_line = f'<a href="{t["home"]}">Flipic Lens</a>' + footer_line[len("Flipic Lens"):]
    return f"""<footer class="wrap">
  <nav>{nav}</nav>
  <p>{footer_line} · <a href="{GITHUB}">{t['src']}</a> · <a href="{GITHUB}/issues">{t['feedback']}</a> · <a href="{changelog_path}">{t['releases']}</a>{legal_links(lang)}</p>
  <p>{t['footer_credit']}</p>
</footer>
<script src="/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": f"{BASE}/#organization",
        "name": "Flipic Lens",
        "alternateName": ["Flipic", "Flipic Lens for Mac"],
        "url": f"{BASE}/",
        "logo": {"@type": "ImageObject", "url": f"{BASE}/icon-256.png", "width": 256, "height": 256},
        "sameAs": [
            APP_STORE_URL,
            GITHUB,
            "https://github.com/xmasdong/homebrew-flipic",
        ],
    }


def website_schema(lang):
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": f"{BASE}/#website",
        "name": "Flipic Lens",
        "alternateName": ["Flipic", "Flipic Lens for Mac"],
        "url": f"{BASE}/",
        "publisher": {"@id": f"{BASE}/#organization"},
        "inLanguage": T[lang]["lang"],
    }


def app_schema(lang, desc):
    t = T[lang]
    features = t.get("app_features") or (
        [
            "不导入建库，方向键翻看整个文件夹照片与相机 RAW",
            "按住 0 鼠标处 100% 放大看对焦；C / ⇧C 两张或四张同步对比",
            "1–5 星评分与颜色标签写标准 XMP（Lightroom / Capture One 互通）",
            "H 直方图、J 过曝/死黑警示、K 焦点峰值、A 相机对焦框",
            "清理模式：本机识别相似连拍、重复、闭眼与模糊照片",
            "外接硬盘本机 SSD 预览缓存（500 MB LRU）与 RAW 4 MB 前缀快扫",
            "EXIF 参数相框、EXIF 模板批量重命名、批量转格式、加水印与导出脱敏",
            "可选 Pro：工作台宫格、放大到眼睛、按客户文件名清单挑图、自定义 .cube 3D LUT",
        ] if lang == "zh" else [
            "Catalog-free folder browsing for photos and camera RAW with arrow keys",
            "Hold 0 for 100% zoom at pointer; C / Shift-C synced 2-up and 4-up comparison",
            "1–5 star ratings and color labels written as standard XMP (Lightroom & Capture One compatible)",
            "Single-viewer H histogram, J highlight/shadow clipping, K focus peaking, A camera AF point",
            "On-device Cleanup Mode for bursts, duplicates, closed eyes and blur",
            "External drive local SSD preview cache (500 MB LRU) and 4 MB RAW embedded-preview scan",
            "EXIF photo frame, EXIF template batch rename, batch convert, export watermarks and serial stripping",
            "Optional Pro: Workbench project grid, zoom to eyes, match from client filename list, custom .cube 3D LUTs",
        ]
    )
    pre = t.get("legal_prefix", "" if lang == "zh" else "/en")
    changelog_path = t.get("changelog_path", f"{pre}/changelog/")
    return {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "@id": f"{BASE}/#software",
        "name": "Flipic Lens",
        # 「Flipic Lens」这个词常被当成拼错的 flip icon / flipaclip，写全称帮搜索引擎认出是哪个软件
        "alternateName": ["Flipic", "PixDeck", "Flipic for Mac", "Flipic Lens for Mac", "Flipic Image Viewer", "Flipic Lens Image Viewer", "Flipic 看图", "Flipic Lens 看图"],
        "sameAs": [APP_STORE_URL, GITHUB, f"{GITHUB}/releases", "https://github.com/xmasdong/homebrew-flipic"],
        "author": {"@id": f"{BASE}/#organization"},
        "publisher": {"@id": f"{BASE}/#organization"},
        "mainEntityOfPage": f"{BASE}{t['home']}",
        "operatingSystem": "macOS 12+", "applicationCategory": "MultimediaApplication",
        "softwareVersion": VERSION, "fileSize": SIZE.replace(" ", ""),
        "releaseNotes": f"{BASE}{changelog_path}",
        "featureList": [*features, *studio_feature_list(lang)],
        "downloadUrl": f"{BASE}/download/Flipic.dmg", "installUrl": f"{BASE}/download/Flipic.dmg",
        "image": og_image_url(lang), "screenshot": f"{BASE}{SHOTS}browse-01.webp",
        "url": f"{BASE}{t['home']}", "inLanguage": t["lang"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "license": "https://opensource.org/licenses/MIT", "isAccessibleForFree": True,
        "codeRepository": GITHUB, "description": desc,
    }


def faq_schema(items, lang=None):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}
    if lang and lang in T:
        data["inLanguage"] = T[lang]["lang"]
    return data


def crumbs_schema(lang, title, path, parent_guides=True):
    t = T[lang]
    guides_hub = t.get("guides_hub_path", "/guides/" if lang == "zh" else "/en/guides/")
    items = [{"@type": "ListItem", "position": 1, "name": "Flipic Lens", "item": f"{BASE}{t['home']}"}]
    if parent_guides:
        items.append({"@type": "ListItem", "position": 2, "name": t["crumbs_guides"], "item": f"{BASE}{guides_hub}"})
        items.append({"@type": "ListItem", "position": 3, "name": title, "item": f"{BASE}{path}"})
    else:
        items.append({"@type": "ListItem", "position": 2, "name": title, "item": f"{BASE}{path}"})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def shot(name, alt, w=1440, h=900, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="shot" src="{SHOTS}{name}" alt="{esc(alt)}" width="{w}" height="{h}" {load}>'


def collage_samples_html(lang):
    if lang == "zh":
        caps = [
            ("collage-poster-export.webp", 1080, 1440, "1.2.0 杂志海报成品：拱门与圆形异形相框 + 空心细线框 + 杂志标题与底部胶囊标签", "拱门与圆形异形相框 · 杂志海报成品（1.2.0）"),
            ("collage-poster-template.webp", 1080, 1440, "导出 .flipiclayout 模板：装饰框与文字原样保留，异形照片变为编号虚线占位框", "导出 .flipiclayout 模板 · 保留异形占位框"),
            ("collage-sample-editorial.webp", 1600, 1200, "宣纸底图 · 1 主图 + 3 细节自由画册排版", "宣纸底图 · 1 主图 + 3 细节自由画册"),
        ]
    elif lang == "zh-hant":
        caps = [
            ("collage-poster-export.webp", 1080, 1440, "1.2.0 雜誌海報成品：拱門與圓形異形相框、空心細線框與海報字組", "拱門與圓形異形相框 · 雜誌海報成品（1.2.0）"),
            ("collage-poster-template.webp", 1080, 1440, "匯出 .flipiclayout 範本：裝飾框與文字原樣保留，異形相片變為編號虛線佔位框", "匯出 .flipiclayout 範本 · 保留異形佔位框"),
            ("collage-sample-editorial.webp", 1600, 1200, "宣紙底圖 · 1 主圖 + 3 細節自由畫冊排版", "宣紙底圖 · 1 主圖 + 3 細節自由畫冊"),
        ]
    elif lang == "ja":
        caps = [
            ("collage-poster-export.webp", 1080, 1440, "アーチ型・円形マスク枠とポスター文字を組み合わせた雑誌風コラージュ", "アーチ＆円形マスク枠 · ポスター仕上がり例"),
            ("collage-poster-template.webp", 1080, 1440, "装飾枠と文字を残したまま再利用できる .flipiclayout テンプレート", "再利用できる .flipiclayout テンプレート書き出し"),
            ("collage-sample-editorial.webp", 1600, 1200, "和紙風背景 · メイン1枚＋サブ3枚の自由配置アルバム", "和紙風背景 · メイン1＋サブ3（自由配置）"),
        ]
    elif lang == "ko":
        caps = [
            ("collage-poster-export.webp", 1080, 1440, "아치·원형 사진 마스크와 포스터 타이포그래피로 완성한 매거진 포스터", "아치·원형 사진 마스크 · 매거진 포스터"),
            ("collage-poster-template.webp", 1080, 1440, "장식 도형과 텍스트를 그대로 유지한 .flipiclayout 템플릿 내보내기", ".flipiclayout 템플릿 내보내기 (마스크 자리표시)"),
            ("collage-sample-editorial.webp", 1600, 1200, "한지 질감 배경 · 메인 1장 + 서브 3장 자유 배치 앨범", "한지 질감 · 메인 1 + 서브 3 (자유 캔버스)"),
        ]
    else:
        caps = [
            ("collage-poster-export.webp", 1080, 1440, "Magazine poster built in Collage Studio 1.2 with Arch and Circle photo masks, outline frame and typography", "Arch & Circle photo masks · Magazine poster"),
            ("collage-poster-template.webp", 1080, 1440, "Reusable .flipiclayout template keeping decorative shapes and text while converting masked photos into numbered placeholders", "Reusable .flipiclayout template with masked placeholders"),
            ("collage-sample-editorial.webp", 1600, 1200, "Warm paper backdrop with 1 hero portrait and 3 balanced detail frames", "Warm paper · 1 hero + 3 details (Freeform)"),
        ]
    items = "".join(f"<figure>{shot(img, alt, w, h)}<figcaption>{esc(cap)}</figcaption></figure>" for img, w, h, alt, cap in caps)
    return f'<div class="collage-samples">{items}</div>\n'


# ---------------------------------------------------------------- 首页内容

HOME = {
    "zh": {
        "title": "Flipic Lens：免费开源 Mac 看图软件｜方向键翻图、EXIF、识字与挑片",
        "desc": "轻量免费的 Mac 看图软件：双击一张就能用方向键翻完整个文件夹，支持 46+ 图片与相机 RAW 格式、按 I 查 EXIF 拍摄参数与地点、直接复制图里的文字、批量打印与拼图，还能打星挑片对接 Lightroom。",
        "eyebrow": "轻量快速的免费 Mac 看图软件",
        "h1": "双击一张，<br>方向键翻遍整个文件夹",
        "lede": "Mac 自带的「预览」只能翻一起打开的那几张。用 Flipic Lens 打开任意图片，左右键就能翻完整个文件夹——支持 46+ 格式与动图，按 I 查看 EXIF 拍摄参数与地点，打开即复制图中文字，还能拼图和批量打印。摄影师也可以直接看 RAW、查焦点、打星对接 Lightroom。",
        "deck_hint": "这是 Flipic Lens 的实际界面，按键盘上的 <kbd>←</kbd><kbd>→</kbd> 可以翻页",
        "deck_alt": "Flipic Lens 浏览文件夹中的第 {n} 张照片", "prev": "上一张", "next": "下一张",
        "features": [
            ("filmstrip.webp", "Flipic Lens 底部缩略图栏与左右翻页按钮", "翻片不用先导入",
             "<p>双击文件夹里任意一张，<kbd>→</kbd> 下一张，<kbd>←</kbd> 上一张，整个文件夹都能翻到。右上角点 <kbd>⇅</kbd>（或右键菜单「排序方式」）随时切换跟随访达、文件名、拍摄时间、添加时间、大小或标星，不用进设置；底部缩略图栏支持滚轮和触控板自由横滑浏览，鼠标侧键直接切换上一张 / 下一张。</p>"
             "<p>后面几张会先在后台准备好，4800 万像素的照片按住方向键一直翻也跟得上。外接机械硬盘和 ExFAT 存储卡的预览会自动缓存到 Mac 内置 SSD，再次打开或重插硬盘翻图接近本地速度。按一下 <kbd>空格</kbd>，窗口会贴合照片比例。</p>"),
            ("zoom.webp", "Flipic Lens 在鼠标位置放大到 100% 查看对焦", "看清楚焦点对没对上",
             "<p>鼠标移到眼睛上按住 <kbd>0</kbd>，就以那儿为中心放大到 100%，对没对上一下就看出来了，松手回到整张。用触控板捏合或者滚轮缩放，也是围着鼠标的位置放大。</p>"
             "<p>连拍里拿不准留哪张的话，按 <kbd>C</kbd> 把两张并排放（<kbd>⇧C</kbd> 四张），放大、拖动的时候一起动，方便对着同一个地方比。</p>"),
            ("inspect-suite.webp", "Flipic Lens 单图摄影质检：左下角实时 RGB 直方图、画面红斜纹过曝警示、青绿焦点峰值、绿色相机对焦框，以及顶部工作台入口与快捷排序按钮", "直方图、过曝、峰值、对焦框，单图直接看",
             "<p>看图时不用切去后期软件就能做完技术质检：按 <kbd>H</kbd> 开实时 RGB 与亮度直方图（底部标出死黑与过曝占比），按 <kbd>J</kbd> 开过曝红斜纹与暗部蓝斜纹警示，按 <kbd>K</kbd> 开青绿焦点峰值，按 <kbd>A</kbd> 叠加相机原始对焦框。</p>"
             "<p>支持 EXIF SubjectArea、XMP MWG-RS 以及索尼、富士机身 MakerNotes 对焦区域，旋转 90° 后叠加层自动跟着对齐。这四项摄影质检全部免费。</p>"),
            ("settings.webp", "Flipic Lens 设置窗口：快捷键可以自己改", "打的星 Lightroom 也认",
             "<p><kbd>1</kbd> 到 <kbd>5</kbd> 打星，再按一次同样的数字取消，<kbd>6</kbd> 到 <kbd>9</kbd> 打红黄绿蓝颜色标签，<kbd>P</kbd> 标记要留的。星级和颜色标签都按标准 XMP（含 <code>xmp:Label</code>）保存，Lightroom、Bridge、Capture One 全部读得到；JPEG 和 HEIC 只改元数据不重新压缩，RAW 写在旁边同名 .xmp 文件里。</p>"
             "<p>想把眼前这张原图拷走，右键选「复制到文件夹…」。要拷走一批，按 <kbd>⇧P</kbd> 只看已标记的照片，或按星级筛选。再按 <kbd>⇧⌘E</kbd>，选「当前筛选结果」和「复制」。快捷键可以在设置里改。</p>"),
            ("cleanup.webp", "Flipic Lens 清理模式：相似连拍分组与推荐保留", "让它先把废片找出来",
             "<p>一场活动拍下来几百张，可以按 <kbd>⇧⌘K</kbd> 打开清理模式。它在你自己的 Mac 上把整个文件夹过一遍，相似的连拍、一模一样的文件、闭眼的、糊的分别归到一起，每组里标出最清楚的那张。</p>"
             "<p>删哪些还是你说了算，点了「移到废纸篓」才会删，删错了 <kbd>⌘Z</kbd> 能撤回来。同名的 RAW 和 JPG 会一起处理。</p>"),
            ("exif.webp", "Flipic Lens 照片信息面板显示相机、镜头与拍摄参数", "参数按 I 才出来",
             "<p>平时画面上只有照片，想看参数就按 <kbd>I</kbd>，窗口右边会列出相机、镜头、快门、光圈、ISO、拍摄时间、IPTC 标题图说与色域，照片自动让到左边，不会被挡住，看完按 <kbd>Esc</kbd> 关掉。</p>"
             "<p>带位置的照片下面有一块小地图，点「显示地图」才联网加载。在国内拍的照片会自动换算国内地图坐标，红点落在实际拍摄位置，不会偏几百米。iPhone 拍的 HDR 照片也能按 HDR 显示。完整说明见 <a href=\"/guides/mac-view-exif-photo-info/\">Mac 查看照片 EXIF 与元数据信息指南</a>。</p>"),
            ("exif-frame.webp", "Flipic Lens EXIF 参数相框：圣托里尼照片配上白色留白边框，底边自动排版 SONY ILCE-7M4、FE 35mm F1.4 GM 与 35mm ƒ/8 1/2000s ISO 100 拍摄参数", "带拍摄参数的相框，一键加好",
             "<p>发小红书、朋友圈或者做作品集想留白并标出机身镜头，按 <kbd>⇧B</kbd> 打开加边框，勾选「拍摄参数」就会在底边自动排版相机型号、镜头、焦距、光圈、快门、ISO 和拍摄日期。</p>"
             "<p>支持原比例等宽、4:5、1:1、16:9 等常见社媒比例，以及白、黑、模糊背景和自定义底色，深浅底色自动切换字色。单张另存、⌘S 导出、批量转换格式和 Pro 导出预设都能直接套用，全部免费。</p>"),
        ],
        "film_feature": ("film.webp", "Flipic Lens 胶片与风格滤镜面板：24 款分类滤镜缩略图与强度、黑柔、暗角、颗粒、光晕滑块", "24 款胶片与风格滤镜，全工作台通用",
             "<p>按 <kbd>⇧F</kbd> 打开滤镜面板，内置 24 款精调风格，分为<strong>人像、胶片、复古、电影、黑白</strong>五大分类，每一格实时渲染当前照片的预览效果，点一下即换；覆盖看图器、图片工作台（含多图对比）与拼图工作台（支持整页统一套用与单张独立覆盖）。</p>"
             "<p>除了强度、颗粒与光晕外，新增 GPU 实时<strong>黑柔（Black Mist）</strong>与<strong>暗角（Vignette）</strong>光学滤镜。翻页时效果持续保留，按住 <kbd>\\</kbd> 对比原图，<kbd>G</kbd> 一键开关，<kbd>,</kbd> 和 <kbd>.</kbd> 顺手切换上一款、下一款。</p>"
             "<p>全程非破坏性预览，原图丝毫不动。满意后点「另存一份…」，EXIF、IPTC 与地理位置完整保留；⌘S 导出、批量转换格式、导出预设与拼图整页导出均原生同步。视频、动图与 HDR 照片自动跳过。</p>"
             "<p>免费版即开放 <strong>8 款跨全分类滤镜</strong>（暖调人像、奶油肤色、日常暖黄、经典负片 NC、拍立得复古、青橙电影、经典黑白、柔调黑白），其余 16 款与自定义 <code>.cube</code> 3D LUT 导入为 Pro 功能，试用期内全量可用。</p>"),
        "wm_feature": ("wm-editor.webp", "Flipic Lens 导出水印编辑窗口：平铺的文字水印预览在一张示意证件上", "导出的副本加水印",
             "<p>拿照片去办事、发样片给客户或者署个名，可以给导出的副本加水印。文字或者你自己的图片（比如 logo）都行，可以斜着平铺满整张，也可以放在九个位置里的某一处。大小、透明度、颜色和角度都能调。</p>"
             "<p>自带三个起点：证件用途、样片、署名，改几个字就能用。文字里支持 <code>{index}</code> 自动序号，发样片选图时方便客户按编号回复；每次导出时还能单独填一行字，只对这一次导出有效，存好的水印不变。</p>"
             "<p>⌘S 导出、批量转换格式和导出预设（Pro）里都能选，也可以从「文件 › 加水印导出…」直接进。原照片不会被改，视频和动图会跳过。水印能让别人不方便直接拿去用，但拦不住有心人，重要的东西别只靠它。</p>"),
        "more_title": "其他功能",
        "more": [
            ("打开照片就能选字、复制图里的文字（免费）", "打开照片就开始识别图里的文字，不用等，直接拖选复制或查询；右键「复制图中全部文字」一次拿走整张。截图、文档、表格可以在「设置 › 看图 › 文字」下载约 13 MB 的识别模型，认得更准，表格粘贴到 Numbers、Excel 保留单元格。全部在本机完成，不上传图片。"),
            ("看图与工作台快捷排序（⇅）+ 底部缩略图栏自由横滑", "看图页右上角（及右键菜单）和工作台 5 种视图顶栏都有 ⇅ 排序按钮，随时切换跟随访达、文件名、拍摄时间、添加时间、大小或标星。底部胶片缩略图栏支持滚轮和触控板自由横滑浏览整组照片（点选再切大图），鼠标侧键 3/4 直接切上一张 / 下一张；工作台宫格按住 ⌥ + 滚轮也可翻图。"),
            ("检测并一键修复错误的图片后缀（免费）", "豆包、即梦或网页保存的 PNG / WebP 常被写成 .jpg，导致 Mac 访达不显示缩略图、Photoshop 报错。Flipic Lens 打开即在顶部与照片信息栏提示真实格式，支持单张无损修正，也可通过「工具 › 修复错误的图片后缀…」一键扫描整文件夹，无损改后缀或转为标准 JPEG（透明底自动铺白），同步改名 .xmp / .MOV。"),
            ("ExFAT 与外接机械硬盘深度冷读取加速", "针对外接机械硬盘、ExFAT 存储卡与网络盘：POSIX 顺序大块读盘、按卷优先级单通道顺序调度、RAW 前 4 MB 内嵌预览优先、跳过无效扩展属性寻道，并把预览与缩略图缓存到 Mac 内置 SSD（上限 500 MB，最久未访问自动清理，可在「设置 › 看图」开关或清空）。"),
            ("拍摄地点地图，国内照片不偏移", "按 I 打开照片信息，带位置的照片能看到拍在哪。国内拍的照片会先把 GPS 坐标换算成国内地图用的坐标，不会偏几百米；香港、澳门、台湾和国外的照片不用换算。地图点了才加载。"),
            ("一次看四张（工作台支持 2–9 张）与全场景批量导出", "单图看图按 ⇧C 可以四张一起并排看，放大、拖动一起动；Pro 工作台里框选 2–9 张即可多图同屏对比，支持 5 图上 3 下 2 铺满、同步缩放与右侧照片信息栏联动。看图与工作台均支持 ⌘A 全选及批量导出为（⌘S）、调整尺寸、加水印与导出预设。"),
            ("用后期软件打开", "按 ⌘E 用 Photoshop、Lightroom 或 Capture One 打开当前照片，有同名 RAW 时打开 RAW。"),
            ("RAW 和 JPG 当一张看（Pro）", "RAW 加 JPG 一起拍的话，同名的两个文件只显示一张，按 V 换着看。打星、标记、删除都只算一张。"),
            ("按客户文件名清单挑图（Pro）", "客户从微信或邮件发来一堆选片编号（如 IMG_0123、0456），在「照片 › 按文件名清单挑图…」里整段粘贴，自动匹配文件夹里的原图（支持 .JPG 跨扩展名匹配同名 .ARW/RAW），一键筛选、标记或导出。"),
            ("自定义 .cube 3D LUT 导入（Pro）", "在胶片滤镜面板（⇧F）直接导入索尼、富士、达芬奇或 Adobe 的 .cube 3D LUT（超过 64 级自动重采样），支持强度调节、实时翻页预览、导出与预设。"),
            ("修图前后对比（Pro）", "修好导出的那张跟原片叠在一起，按住 \\ 看原片，一松手就是修过的。"),
            ("按星级分文件夹（Pro）", "挑完可以按星级一下分到几个子文件夹里，也可以用 ⌥1 到 ⌥9 把照片丢进常用的文件夹。"),
            ("窗口置顶和分享", "点右上角的图钉，窗口就一直浮在最上面，修图时拿来对照参考图挺方便。分享按钮能用隔空投送、信息、邮件发出去。"),
            ("幻灯片", "每张停 1 到 10 秒，切换的渐变时长也能调。单击暂停，暂停时可以手动翻页和打星。"),
            ("HEIC 批量转 JPG", "整个文件夹一次转成 JPEG、PNG 或 HEIC，可以选保存到哪里，不会覆盖同名文件，原图不动，转到一半可以取消。"),
            ("JPG + RAW 同步无损旋转、裁剪和拉直", "转 90° 只改方向标记，JPEG、HEIC 和 Canon CR3 等 20 种相机 RAW 均不重新编码、零画质损失；同文件夹存在同名 JPG/HEIC 与 RAW 时，旋转覆盖保存自动同步旋转两者（无论是否开启合并显示）。按 ⇧R 裁剪与拉直，RAW 裁剪另存为 JPEG 不改原图。"),
            ("照片里写的说明", "按 I 打开照片信息，文件里写的标题和说明（IPTC）显示在最上面，下面是作者、署名、版权、地名和关键词，文字可以选中复制。按 ⇧I 在「常用」和「全部」之间切换。这些信息只能看，Flipic Lens 不改。"),
            ("说明翻译", "说明的语言和界面语言不一样时，说明下面会出现「翻译」按钮，译文显示在原文下方。用的是 macOS 自带的翻译，在本机完成，需要 macOS 15 或更新。"),
            ("EXIF 模板批量重命名与视频伴随文件同步", "支持 {date}、{time}、{camera}、{focal}、{name}、{seq} 变量、5 套摄影预设与前 3 张实时预览，也兼容直接填前缀自动编号；同步改名/移动/删除 .xmp、实况 .MOV 及大疆 .LRF/.SRT、GoPro .LRV/.THM、索尼 .XML 视频伴随文件。导出前能看到预估体积。"),
            ("导出限尺寸、去位置与去序列号", "⌘S 导出和批量转换格式时，可设长边像素、目标大小上限（MB）、转 sRGB；拍摄信息默认保留，位置信息和相机/镜头序列号都可以单独抹掉。"),
            ("颜色标签（XMP + 访达互通）", "按 6、7、8、9 打红、黄、绿、蓝标签，再按一次取消。同时写入访达标签与标准 xmp:Label，在 Lightroom 和 Capture One 里也能认出来。"),
            ("缩略图上点右键", "在底部缩略图上选一张或几张，点右键就能送去后期软件，设好了软件时菜单第一项直接写软件名和张数。「打开方式」里能临时换别的软件，评分、标签、标记、复制、分享、移到废纸篓在这里也能用。"),
            ("裁剪记住上次的比例", "下次进入裁剪，默认用上次完成裁剪时的比例，横图裁 3:2，换到竖图会自动变成 2:3。"),
            ("导出预设（Pro）", "把常用的导出方式存成预设，一步导出一批照片：格式、质量、尺寸上限、保存位置、文件名模板、胶片/LUT、水印和参数相框都记在里面，快捷键是 ⌥⌘1 到 ⌥⌘9。"),
            ("批量打印与一页多图 PDF（⌘P，免费）", "选中一张或多张照片直接按 ⌘P，可选每页 1、2、4、6、9 或 16 张排版，支持完整显示 / 铺满裁切、页面边距、自动旋转适配纸张与下方打印文件名，还能直接存储为多页 PDF 联系表。"),
            ("格式彩色角标与 18 套访达文件图标（免费）", "覆盖 JPG、PNG、HEIC、WebP、AVIF、JXL、PSD、ICO、ICNS、EXR、TGA、GIF 动图、实况照片与 26 种相机 RAW 等 46+ 格式，Mac 访达里自带 18 套按颜色区分的文件图标；大图与缩略图也可在「设置 › 看图」开启格式彩色角标。"),
            ("语言", "支持 14 种语言，跟随系统设置。"),
        ],
        "vs_title": "和「预览」的区别",
        "vs_head": ("", "预览", "Flipic Lens"),
        "vs": [
            ("打开一张后看下一张", "要回访达全选再打开", "直接按 ← →"),
            ("在鼠标处放大到 100%", "没有单键操作", "按 0"),
            ("打星（Lightroom 能读）", "不支持", "按 1–5"),
            ("挑出连拍、闭眼、模糊", "不支持", "清理模式"),
            ("同名 RAW 和 JPG 一起处理", "不支持", "删除、90° 旋转、清理时一起走"),
            ("HEIC 批量转 JPG", "可以，要逐步导出", "整个文件夹一次转完"),
        ],
        "keys_title": "常用快捷键",
        "keys": [("← →", "上一张 / 下一张"), ("空格", "窗口贴合照片比例"), ("0", "按住时在鼠标处放大到 100%，松手恢复"),
                 ("I / ⇧I", "照片信息（常用 / 全部）"), ("H / J / K / A", "直方图 / 过曝警示 / 焦点峰值 / 相机对焦框"),
                 ("⇧R / ⇧B", "裁剪与拉直 / EXIF 参数相框"), ("I / ⌘I", "基础参数 / Pro 专业 EXIF 与版权证明"), ("⌘P", "批量打印多张照片 / 存 PDF"), ("1–5", "打 1 到 5 星，再按一次取消"), ("6–9", "红、黄、绿、蓝颜色标签（XMP + 访达）"),
                 ("C / ⇧C", "并排对比 2 张 / 4 张"), ("⌘E", "在后期软件中编辑"),
                 ("⇧⌘K", "清理模式"), ("⇧F", "胶片滤镜与 .cube LUT"), ("⌘⌫", "移到废纸篓"), ("⌘,", "设置，快捷键都能改")],
        "guides_title": "指南",
        "faq": [
            ("Flipic Lens 收费吗？", "看图、评星、标记、筛选、导出、清理、两款胶片滤镜这些都免费，没有广告，也不用注册账号，代码以 MIT 协议开源在 GitHub。另有可选的 <a href=\"/pro/\">Pro</a>，限时价 ¥68 一次买断，下载后可以先试用 7 天，只加了批量处理、另外八款胶片滤镜和几个专业功能，大多数人用不上。"),
            ("Flipic Lens 和 App Store 上的 Flipic 是同一个吗？", "不是。Flipic Lens 原名 Flipic（更早叫 PixDeck），是 Mac 看图挑片软件；App Store 上的「Flipic: Photo Organizer」是另一位开发者的 iPhone App。为了区分，2026 年 11 月起改名 Flipic Lens，下载地址、激活码和设置都不变。"),
            ("Mac App Store 上能下载吗？", "能，在 <a href=\"" + APP_STORE_URL + "\">Mac App Store</a> 搜 Flipic Lens" + (f"（上架时叫 {STORE_NAME}）" if STORE_NAME else "") + "，免费下载，中国大陆区暂未上架。App Store 版安装即享 7 天免绑卡 Pro 全功能免费体验，到期自动回到永久免费版、不会自动扣费；需要长期使用 Pro 时可在 App 内按月、按年订阅或一次买断，付款和续订由 Apple 处理。它和官网版是分开买的：官网的激活码在 App Store 版里用不了，App Store 里买的 Pro 也不能用在官网版上。"),
            ("从网上下载的安全吗？", "安装包用 Developer ID 签名，并通过了 Apple 公证，macOS 安装时会自动校验。Flipic Lens 没有账号，照片只在本机处理。"),
            ("能代替 Lightroom 挑片吗？", "挑片可以用它。在 Flipic Lens 里翻一遍、打星、删掉废片，打的星 Lightroom 和 Capture One 都读得到。调色修图还是回原来的软件，按 ⌘E 就能把当前这张在那边打开。"),
            ("和 Bridge、Photo Mechanic、Lightroom 有什么不同？", "Bridge 更像素材和元数据工具，Photo Mechanic 强在拷卡、IPTC 和交付，Lightroom Classic 要先进目录再挑。Flipic Lens 只做打开文件夹、翻页、看焦点、打星、标记和清理这一段，挑完再把留下的导入后期。完整对比见 <a href=\"/compare/\">Mac 看图与挑片软件对比</a>。"),
            ("能看到照片里写的图说（IPTC）吗？", "能。按 I 打开照片信息，文件里写的标题（IPTC Headline）和说明（IPTC Description）显示在面板最上面，下面是作者、署名、版权、地名和关键词。文字可以选中复制，说明里的网址可以点开，按 ⇧I 能在「常用」和「全部」之间切换。说明的语言和界面语言不一样时，说明下面有「翻译」按钮，译文显示在原文下方，用的是 macOS 自带的翻译，在本机完成，文字不会发到服务器，需要 macOS 15 或更新。这些信息只能看，Flipic Lens 不编辑 IPTC 和其他元数据。具体步骤见 <a href=\"/guides/read-iptc-caption-mac/\">Mac 上怎么看照片里的说明</a>。"),
            ("照片的拍摄地点在地图上偏了几百米，怎么回事？", "国内地图用的不是照片里存的国际通用 GPS 坐标，直接放上去会偏几百米。在中国大陆拍的照片，Flipic Lens 会先换算成地图用的坐标再标点，iPhone 拍的照片会落在实际拍摄的地方，点开「地图」App 也一样。面板上显示的坐标数字还是照片里的原值。"),
            ("Mac 上怎么看下一张图片？", "用 Flipic Lens 双击任意一张图片，按右方向键就是下一张，左方向键是上一张，同一个文件夹里的图片都能翻到。"),
            ("怎么设为默认看图软件？", "打开 Flipic Lens 的设置（⌘,），在「通用」里点「设为默认看图软件」，常见图片格式和相机 RAW 一次设好。"),
            ("能不能一次看很多张，像宫格那样？", "免费版翻片时，底部有胶片缩略图栏（支持滚轮与触控板自由横滑浏览），单图窗口也免费自带直方图（H）、过曝警示（J）、焦点峰值（K）、相机对焦框（A）与快捷排序（⇅）。Pro 的工作台（⌥⌘B）把每场拍摄当一个项目，提供宫格、宫格+大图、胶片条（T）、单张和 2–9 张多图对比 5 种视图，侧栏可折叠（⌃⌘S），顶部实时显示 1★–5★ 数量角标，最右侧可一键展开一屏照片信息卡片（I），下载后可先免费试用 7 天。"),
            ("外接硬盘上看图和 RAW 会不会很慢？", "针对外接机械硬盘、存储卡和网络盘，Flipic Lens 会把屏幕级预览图与缩略图缓存到 Mac 内置 SSD（上限 500 MB，最久未访问自动清理，可在「设置 › 看图 › 外接盘加速」开关或清空），同时对 RAW 做前 4 MB 内嵌预览快扫并切单通道顺序读。再次打开或拔盘重插同一块硬盘时翻图接近本地速度，放大到 100% 仍读原图。详见 <a href=\"/guides/external-drive-slow-photos-mac/\">Mac 外接硬盘打开照片慢的原因与提速办法</a>。"),
            ("支持哪些格式？", "内置支持 JPEG、PNG、HEIC、WebP、GIF 动图、实况照片、TIFF、BMP、JP2、AVIF、JPEG XL、PSD、ICO、ICNS、TGA、OpenEXR、Radiance HDR、索尼/佳能/尼康/富士等 26 种相机 RAW，以及 MP4/MOV/M4V 视频，并在访达自带 18 套彩色识别图标。详细清单见 <a href=\"/guides/mac-view-psd-ico-icns-webp-avif-finder-icons/\">Mac 看图支持格式与访达图标指南</a>。"),
            ("Intel 芯片的 Mac 能用吗？", "能。Flipic Lens 同时支持 Apple 芯片和 Intel 芯片，需要 macOS 12 或更新版本。"),
            ("以前装过 PixDeck 怎么办？", "Flipic Lens 就是改名后的 PixDeck。把「应用程序」里的 PixDeck 拖进废纸篓，再装 Flipic Lens，原来的设置都会保留。"),
        ],
        "wm_faq": [("导出的照片能加水印吗？", "能，免费。⌘S 导出、批量转换格式里选「水印」，或者从「文件 › 加水印导出…」进入。可以用文字或自己的图片，平铺或放在九个位置之一，大小、透明度、颜色、角度都能调。原照片不会被改，视频和动图会跳过。水印只能让别人不方便直接拿去用，防不住有心人。")],
        "end": "下载 Flipic Lens",
    },
    "en": {
        "title": "Flipic Lens: Fast, Free Mac Photo Viewer (Arrow Keys, EXIF & RAW)",
        "desc": "Free open-source Mac image viewer for everyone: double-click one photo to browse the whole folder with arrow keys. View 46+ formats & RAW, inspect EXIF info (I), copy text, print, make collages, and rate for Lightroom.",
        "eyebrow": "Fast, lightweight, free Mac photo viewer",
        "h1": "Open one photo,<br>arrow through the folder",
        "lede": "macOS Preview stops at the files you opened together. Flipic Lens reads the whole folder instantly—just double-click any image and press ← →. Open 46+ formats and camera RAW, press I to inspect EXIF & location, copy text straight from photos, print multi-up PDFs, make collages, and rate shots for Lightroom.",
        "deck_hint": "This is the real Flipic Lens window. Press <kbd>←</kbd><kbd>→</kbd> on your keyboard to page through",
        "deck_alt": "Flipic Lens showing photo {n} in a folder", "prev": "Previous", "next": "Next",
        "features": [
            ("filmstrip.webp", "Flipic Lens thumbnail strip and navigation arrows", "Page through the card, no import",
             "<p>Double-click any photo in the folder and press <kbd>→</kbd> for the next one or <kbd>←</kbd> for the previous one. Click <kbd>⇅</kbd> at the top right (or right-click › Sort By) to switch between Same as Finder, Name, Date Taken, Date Added, Size or Rating on the fly; scroll freely along the bottom filmstrip with a wheel or trackpad, and use mouse side buttons to flip photos.</p>"
             "<p>The next few photos are prepared in the background, and external hard drive or ExFAT SD card previews cache to your Mac’s internal SSD so reopening or reconnecting browses at near-local speed. Press <kbd>Space</kbd> and the window wraps to the photo’s aspect ratio.</p>"),
            ("zoom.webp", "Flipic Lens zooming to 100% at the pointer to check focus", "Hold 0 to check focus",
             "<p>Point at the eyes or whatever needs to be sharp and hold <kbd>0</kbd> to zoom to 100% around it; you can tell at once whether it’s in focus. Let go to see the whole photo. Pinch and scroll-wheel zoom also center on the pointer.</p>"
             "<p>Not sure which frame in a burst is sharper? Press <kbd>C</kbd> to put two side by side (<kbd>⇧C</kbd> for four); zooming and dragging move them together, so you compare the same spot.</p>"),
            ("inspect-suite-en.webp", "Flipic Lens single-viewer inspection suite showing a live RGB histogram at the bottom left, red highlight clipping zebras, cyan focus peaking, a green camera AF point reticle, and the top Workbench and Quick Sort bar", "Histogram, clipping, focus peaking &amp; AF point",
             "<p>Run a full technical check before importing anywhere: press <kbd>H</kbd> for a live RGB &amp; luminance histogram (with shadow and highlight clipping %), <kbd>J</kbd> for red highlight and blue shadow zebra overlays, <kbd>K</kbd> for cyan focus peaking, and <kbd>A</kbd> to overlay the camera’s AF focus box.</p>"
             "<p>Reads EXIF SubjectArea, XMP MWG-RS, plus Sony and Fujifilm MakerNotes AF metadata, and keeps every overlay aligned when you rotate 90°. All four inspection tools are completely free.</p>"),
            ("settings-en.webp", "Flipic Lens Settings window with editable shortcuts", "Ratings and marks that Lightroom sees",
             "<p>Press <kbd>1</kbd> to <kbd>5</kbd> to rate (the same number again clears it), <kbd>6</kbd> to <kbd>9</kbd> for red, yellow, green or blue color labels, and <kbd>P</kbd> to mark keepers. Ratings and labels save as standard XMP (including <code>xmp:Label</code>), which Lightroom, Bridge and Capture One read; JPEG and HEIC metadata updates without recompression, and RAW ratings go into a same-name .xmp sidecar.</p>"
             "<p>Right-click a photo and choose Copy to Folder to save the original. For a batch, press <kbd>⇧P</kbd> to show marked photos or filter by rating. Press <kbd>⇧⌘E</kbd>, then choose Current filter results and Copy. You can change the shortcuts in Settings.</p>"),
            ("cleanup-en.webp", "Flipic Lens Cleanup Mode grouping similar bursts", "Bursts, closed eyes and blur, found for you",
             "<p>After an event, press <kbd>⇧⌘K</kbd> for Cleanup Mode. Flipic Lens checks the folder on your Mac and groups similar bursts, exact duplicates, closed eyes and blurry shots, marking the sharpest photo in each group.</p>"
             "<p>You decide what goes. Nothing is deleted until you click Move to Trash, and <kbd>⌘Z</kbd> undoes it. RAW and JPG files with the same name are handled together.</p>"),
            ("exif.webp", "Flipic Lens photo info panel with camera, lens and exposure", "Shooting details when you need them",
             "<p>Normally the window shows only the photo. Press <kbd>I</kbd> to see the camera, lens, shutter speed, aperture, ISO, date taken, IPTC captions and color profile along the right side; the photo slides over so nothing is covered. Press <kbd>Esc</kbd> to close it.</p>"
             "<p>Photos with GPS data get a small map that loads only when you click Show Map, with automatic coordinate alignment for photos taken in mainland China. See our <a href=\"/en/guides/view-exif-data-photo-info-mac/\">Mac EXIF metadata viewer guide</a>.</p>"),
            ("exif-frame-en.webp", "Flipic Lens EXIF photo frame on a Santorini photo inside a white museum border, typesetting SONY ILCE-7M4, FE 35mm F1.4 GM, and 35mm f/8 1/2000s ISO 100 along the bottom edge", "EXIF photo frames in one shortcut",
             "<p>Press <kbd>⇧B</kbd> to frame a photo for Instagram, portfolios or print previews, and tick Photo info to automatically typeset the camera body, lens, focal length, aperture, shutter speed, ISO and date along the bottom edge.</p>"
             "<p>Choose even original-ratio margins or social presets like 4:5, 1:1 and 16:9 with white, black, blurred or custom backgrounds—text contrast adapts automatically. Works for single saves, Export (⌘S), Batch Convert and Pro export presets, completely free.</p>"),
        ],
        "film_feature": ("film-en.webp", "Flipic Lens Film & Style Looks panel: 24 categorized swatches with Strength, Black Mist, Vignette, Grain and Halation sliders", "24 film & style looks across every workspace",
             "<p>Press <kbd>⇧F</kbd> to open the Film &amp; Style panel with 24 handcrafted looks grouped into <strong>Portrait, Film, Retro, Cinema and B&amp;W</strong>. Every swatch previews your current photo live across the Viewer, Photo Workbench (including Compare) and Collage Studio (both page-wide and per-photo overrides).</p>"
             "<p>Fine-tune Strength, GPU <strong>Black Mist</strong>, <strong>Vignette</strong>, Grain and Halation. Looks carry smoothly as you flip through a shoot; hold <kbd>\\</kbd> to check the original, press <kbd>G</kbd> to toggle, and <kbd>,</kbd> / <kbd>.</kbd> to step through looks.</p>"
             "<p>Previews stay 100% non-destructive. Click Save a Copy… to bake the look with EXIF, captions and GPS intact, or apply across Export (⌘S), Batch Convert, export presets and Collage exports. Videos, animated images and HDR photos are skipped automatically.</p>"
             "<p><strong>8 looks across all five categories are completely free</strong> (Warm Portrait, Cream Portrait, Daily Gold, Classic NC, Polaroid Fade, Teal &amp; Orange, Classic B&amp;W and Soft B&amp;W). The remaining 16 looks and custom <code>.cube</code> 3D LUT import are unlocked with Pro and during the 7-day trial.</p>"),
        "wm_feature": ("wm-editor-en.webp", "Flipic Lens Export Watermarks window: a tiled text watermark previewed on a sample ID card", "Watermark the copies you export",
             "<p>Sending a copy of an ID, or a proof to a client? Add a watermark to the exported copy: text, or your own picture such as a logo, tiled diagonally across the photo or placed once in one of nine positions. Size, opacity, color and angle are adjustable.</p>"
             "<p>Three starting styles are built in: For verification only, Proof and Signature. Text supports an automatic <code>{index}</code> sequence number for numbered client proofs, and you can type a one-off line for a single export without changing your saved watermark.</p>"
             "<p>Pick one in Export (⌘S), Batch Convert Format and, with Pro, export presets, or go straight to File › Export with Watermark…. Originals are never changed, and videos and animated images are skipped. A watermark makes reuse harder but does not prevent it, so don’t rely on it alone for anything important.</p>"),
        "more_title": "More features",
        "more": [
            ("Select and copy text in any photo (free)", "Text in a photo is recognized as soon as it opens: drag to select, copy or look it up, or right-click › Copy All Text in Image to take the whole page. For screenshots, documents and tables, download the optional ~13 MB recognition model in Settings › Viewing › Text for much higher accuracy; tables paste into Numbers or Excel with cells intact. Everything runs on your Mac and no images are uploaded."),
            ("Quick sort (⇅) + free-scrolling bottom filmstrip", "Both the Viewer top-right bar (plus right-click › Sort By) and all 5 Workbench views have a ⇅ quick sort menu for Same as Finder, Name, Capture Date, Date Added, Size or Rating. Scroll freely along the bottom filmstrip with a mouse wheel or trackpad without changing the preview (click any thumbnail to switch, or use mouse side buttons 3/4 to flip photos)."),
            ("Detect & fix mismatched image extensions (Free)", "PNG or WebP images saved as .jpg break Finder thumbnails and Photoshop. Flipic Lens flags mismatches on open in a top banner and Photo Info, and Tools › Fix Mismatched Extensions… scans a whole folder in milliseconds to losslessly rename extensions (syncing .xmp/.MOV) or convert to real JPEG with white transparency flattening."),
            ("Deep ExFAT & external hard drive cold-read acceleration", "On external HDDs, ExFAT SD cards and network shares: POSIX sequential large-chunk reads, per-volume priority serial I/O, 4 MB RAW prefix embedded previews, zero Finder-tag/AppleDouble seeks, plus a 500 MB local SSD preview & thumbnail cache (toggle or clear in Settings › Viewing)."),
            ("Location map that lines up in China", "Press I and photos with a location show where they were taken. Photos from mainland China are converted to the coordinates maps there use, so the pin isn’t a few hundred metres off; Hong Kong, Macau, Taiwan and the rest of the world need no conversion. The map loads only when you ask for it."),
            ("Four up in Viewer, 2–9 up in Workbench & batch export", "Press ⇧C in the Viewer to compare four burst frames side by side with synced zoom and pan; Pro Workbench lets you select 2 to 9 photos for adaptive multi-pane comparison synced with the right Photo Info card. Both Viewer and Workbench support ⌘A Select All plus batch Export As (⌘S), Resize, Watermark and Export Presets."),
            ("Open in your editor", "⌘E opens the current photo in Photoshop, Lightroom or Capture One, or its RAW file if there is one with the same name."),
            ("RAW and JPG as one (Pro)", "If you shoot RAW + JPG, the two files with the same name show as one photo; press V to switch between them. Ratings, marks and deletes count once."),
            ("Match from a client’s filename list (Pro)", "Paste a client’s messy list of filenames or trailing numbers from chat or email (Photo › Match from Filename List…) to match files across extensions (.JPG → .ARW) and RAW+JPG pairs, then filter, mark or export."),
            ("Custom .cube 3D LUT import (Pro)", "Import 17/33/64/65-point .cube 3D LUTs from Sony, Fujifilm, DaVinci Resolve or Adobe directly in the Film Looks panel (⇧F), with live swatches, Strength slider, Export and preset support."),
            ("Before and after (Pro)", "Put an edited export next to its original: hold \\ to see the original, release to see the edit."),
            ("Sort by rating (Pro)", "When you’re done, split the folder into subfolders by stars in one go, or send photos to favorite folders with ⌥1 to ⌥9."),
            ("Keep on top and share", "Click the pin at the top right to keep the window above other apps, handy for a reference image while editing. The share button sends the photo by AirDrop, Messages or Mail."),
            ("Slideshow", "Each photo stays 1 to 10 seconds and the crossfade length is adjustable. Click to pause; while paused you can page and rate."),
            ("Batch convert HEIC to JPG", "Convert a whole folder to JPEG, PNG or HEIC. Choose where the results go; files with the same name are never overwritten, the originals are left alone, and you can cancel part way."),
            ("Paired JPG + RAW lossless 90° rotation, crop & straighten", "90° turns only update the orientation tag across JPEG, HEIC and 20 camera RAW formats (including Canon .CR3) with zero re-encoding. When a folder has a paired JPG/HEIC and RAW, saving an overwrite 90° rotation syncs both files together automatically. ⇧R crops and straightens (RAW crops save as JPEG without altering the RAW)."),
            ("Captions stored in the file", "Press I and the headline and caption written into the file (IPTC) are shown at the top of the info panel, above the creator, credit, copyright, place and keywords. The text can be selected and copied. ⇧I switches between Essentials and All. Flipic Lens reads this data and does not edit it."),
            ("Translate a caption", "When a caption is in a different language from the interface, a Translate button appears under it and the translation is shown below the original. It uses the translation built into macOS, on your Mac, and needs macOS 15 or later."),
            ("EXIF template batch rename & video companion sync", "Rename folders with {date}, {time}, {camera}, {focal}, {name} and {seq} tokens, 5 presets and live preview (plain prefixes still auto-number), keeping .xmp / .MOV plus DJI (.LRF/.SRT), GoPro (.LRV/.THM) and Sony (.XML) video companions in sync across delete, move, copy and rename. Export shows an estimated file size beforehand."),
            ("Size limits, GPS & serial stripping on export", "Export (⌘S) and Batch Convert can cap the long edge in pixels, target a file size in MB and convert to sRGB. Shooting info stays by default, while GPS location and camera/lens serial numbers can be stripped independently."),
            ("Color tags (XMP + Finder)", "Press 6, 7, 8 or 9 for red, yellow, green or blue; press again to clear. Writes both Finder tags and standard xmp:Label so Lightroom and Capture One read them too."),
            ("Right-click on thumbnails", "Select one or several photos in the thumbnail strip and right-click to send them to your editor; when one is set, the first item names it and the count. Open With lets you pick another app for this time, and rating, tags, marks, copy, share and Move to Trash work here too."),
            ("Crop remembers the ratio", "The next crop starts with the ratio you last finished with. 3:2 on a landscape photo becomes 2:3 on a portrait one."),
            ("Export presets (Pro)", "Save the ways you usually export and deliver a batch in one step: format, quality, size limits, destination, file name template, film/LUT, watermark and EXIF frame are all remembered. Shortcuts are ⌥⌘1 to ⌥⌘9."),
            ("Native batch print & PDF contact sheets (⌘P, free)", "Select one or many photos and press ⌘P to print 1, 2, 4, 6, 9 or 16 photos per page with Fit / Fill & Crop, margins, auto-rotate to match paper, optional filenames underneath, and Save as PDF."),
            ("Format color badges & 18 Finder file icons (free)", "Opens 46+ image & camera RAW formats including PSD, ICO, ICNS, WebP, AVIF, JPEG XL, EXR, TGA, animated GIF, Live Photos and 26 camera RAW formats—with 18 color-coded Finder file icons and an optional corner format pill in Settings › Viewing."),
            ("Languages", "14 interface languages, following your system setting."),
        ],
        "vs_title": "How it differs from Preview",
        "vs_head": ("", "Preview", "Flipic Lens"),
        "vs": [
            ("Next image after opening one", "Go back and select all in Finder", "Just press ← →"),
            ("Zoom to 100% at the pointer", "No single key", "Press 0"),
            ("Star ratings Lightroom can read", "No", "Press 1–5"),
            ("Find bursts, closed eyes, blur", "No", "Cleanup Mode"),
            ("RAW and JPG pairs handled together", "No", "Delete, 90° rotate & cleanup"),
            ("Batch convert HEIC to JPG", "Yes, export step by step", "A whole folder at once"),
        ],
        "keys_title": "Keyboard shortcuts",
        "keys": [("← →", "Previous / next photo"), ("Space", "Wrap the window to the photo"), ("0", "Zoom to 100% at the pointer; hold to peek"),
                 ("I / ⇧I", "Photo info (Essentials / All)"), ("H / J / K / A", "Histogram / clipping / peaking / AF point"),
                 ("⇧R / ⇧B", "Crop & Straighten / EXIF photo frame"), ("I / ⌘I", "Photo info / Pro EXIF & Copyright Proof"), ("⌘P", "Batch print photos / Save as PDF"), ("1–5", "Rate one to five stars; again to clear"), ("6–9", "Red, yellow, green, blue tags (XMP + Finder)"),
                 ("C / ⇧C", "Compare 2 or 4 photos side by side"), ("⌘E", "Edit in your photo editor"),
                 ("⇧⌘K", "Cleanup Mode"), ("⇧F", "Film Looks & .cube LUTs"), ("⌘⌫", "Move to Trash"), ("⌘,", "Settings; change any shortcut")],
        "guides_title": "Guides",
        "faq": [
            ("Is Flipic Lens free?", "Viewing, ratings, marks, filtering, export, Cleanup Mode and two film looks are free, with no ads and no account, and the code is MIT licensed on GitHub. There is an optional <a href=\"/en/pro/\">Pro</a> upgrade, $12.99 once, with a 7-day trial in every download. It adds batch tools, the other eight film looks and a few pro features; most people won’t need it."),
            ("Is Flipic Lens the same as Flipic on the App Store?", "No. Flipic Lens was formerly Flipic (and PixDeck before that) and is a Mac culling app. “Flipic: Photo Organizer” on the App Store is an iPhone app from another developer. We renamed to Flipic Lens in November 2026 to keep the two apart; download links, license keys and settings are unchanged."),
            ("Is Flipic Lens on the Mac App Store?", "Yes. Search for Flipic Lens on the <a href=\"" + APP_STORE_URL + "\">Mac App Store</a>" + (f" (it launched there as {STORE_NAME})" if STORE_NAME else "") + "; it is a free download, not available in mainland China. New installs include a 7-day complimentary Pro preview with no payment required, automatically returning to the permanent free version on day 8; Pro is available as a monthly or yearly subscription or a one-time purchase, handled by Apple. It is bought separately from the website version: a license key from flipic.app doesn’t work in the App Store version, and Pro bought on the App Store doesn’t carry over to the website version."),
            ("Is the download safe?", "It is signed with a Developer ID and notarized by Apple; macOS checks it on install. Flipic Lens has no account and keeps photos on your Mac."),
            ("Can it replace Lightroom for culling?", "For culling, yes; for editing, no. Page through, check focus, rate, mark and delete rejects in Flipic Lens, and Lightroom or Capture One will read the ratings. Edit in the app you already use; ⌘E opens the current photo there."),
            ("How is Flipic Lens different from Bridge, Photo Mechanic or Lightroom?", "Bridge is an asset and metadata browser, Photo Mechanic is built for ingest, IPTC and delivery, and Lightroom Classic works from an imported catalog. Flipic Lens covers the catalog-free first pass: open a folder, page, check focus, rate, mark and clean up, then send the keepers to your editor. See the <a href=\"/en/compare/\">full comparison</a>."),
            ("Can I read the caption or IPTC data stored in a photo?", "Yes. Press I and the headline (IPTC Headline) and caption (IPTC Description) written into the file are shown at the top of the info panel, followed by the creator, credit, copyright, place and keywords. The text can be selected and copied, links in a caption can be clicked, and ⇧I switches the panel between Essentials and All. When the caption is in a different language from the interface, a Translate button under it shows a translation below the original. Translation uses the one built into macOS and runs on your Mac, so the text is not sent to a server; it needs macOS 15 or later. Flipic Lens only reads this data and does not edit IPTC or other metadata. Steps are in <a href=\"/en/guides/read-iptc-caption-mac/\">how to read an IPTC caption on a Mac</a>."),
            ("Why is a photo’s location a few hundred metres off on the map?", "In mainland China, maps use a different coordinate system from the standard GPS coordinates stored in photos, so a pin placed directly ends up a few hundred metres away. Flipic Lens converts coordinates for photos taken there before placing the pin, and does the same when opening Maps. The coordinates shown as text are still the values stored in the photo."),
            ("How do I see the next image on a Mac?", "Double-click any image in Flipic Lens and press the right arrow key for the next one, the left arrow for the previous one, across the whole folder."),
            ("How do I make it my default viewer?", "Open Settings (⌘,) and click Make Default Viewer under General; common image formats and camera RAW are set in one go."),
            ("Can I see many photos at once, in a grid?", "The free version includes a free-scrolling bottom filmstrip, single-viewer histogram (H), clipping zebras (J), focus peaking (K), camera AF point (A) and quick sort (⇅). Pro adds the Workbench (⌥⌘B): one project per shoot with a collapsible sidebar (⌃⌘S), live per-star counts, five view modes including Filmstrip (T) and 2–9 photo multi-compare, and a one-screen Photo Info card on the right (I), with a 7-day trial in every download."),
            ("Is it fast with photos on an external hard drive?", "For external hard drives, SD cards and network shares, Flipic Lens caches screen-sized previews and thumbnails on your Mac’s internal SSD (up to 500 MB with automatic LRU cleanup; toggle or clear in Settings › Viewing › External drives), scans only the first 4 MB of RAW files for embedded previews, and switches to single-lane sequential I/O on slow storage. Reopening or reconnecting the same drive browses at near-local speed, while 100% zoom always reads the original. See <a href=\"/en/guides/fast-photo-viewer-external-hard-drive-mac/\">why photos open slowly from an external hard drive on Mac</a>."),
            ("Which formats are supported?", "JPEG, PNG, HEIC, WebP, animated GIF, Live Photos, TIFF, BMP, JP2, AVIF, JPEG XL, Photoshop PSD, ICO, ICNS, TGA, OpenEXR, Radiance HDR, 26 camera RAW formats (Sony, Canon, Nikon, Fujifilm and more), plus MP4/MOV/M4V video—with 18 color-coded Finder document icons. See the full list in our <a href=\"/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/\">supported Mac image formats &amp; Finder icons guide</a>."),
            ("Does it run on Intel Macs?", "Yes. Flipic Lens is universal for Apple silicon and Intel and needs macOS 12 or later."),
        ],
        "wm_faq": [("Can I add a watermark to exported photos?", "Yes, and it is free. Choose a watermark in Export (⌘S) or Batch Convert Format, or use File › Export with Watermark…. It can be text or your own picture, tiled or placed in one of nine positions, with size, opacity, color and angle adjustable. Originals are never changed, and videos and animated images are skipped. A watermark makes reuse harder but cannot prevent it.")],
        "end": "Download Flipic Lens",
    },
}

# ---------------------------------------------------------------- 指南

GUIDES = {"zh": [], "en": []}


def paging_demo(lang):
    h = HOME[lang]
    first = f'<img class="on" src="{SHOTS}browse-01.webp" alt="{esc(h["deck_alt"].format(n=1))}" width="1440" height="900" loading="lazy">'
    return f"""<div class="paging-demo" role="group" tabindex="0" aria-label="Flipic Lens · {esc(h['prev'])} / {esc(h['next'])}">
    <div class="frame" id="frame" data-total="8" data-base="{SHOTS}" data-alt="{esc(h['deck_alt'])}">{first}</div>
    <div class="deck">
      <span class="hint-keys">{h['deck_hint']}</span>
      <span class="keys">
        <button type="button" data-step="-1" aria-label="{h['prev']}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
        <span class="count" id="count" aria-live="polite">1 / 8</span>
        <button type="button" data-step="1" aria-label="{h['next']}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
      </span>
    </div>
  </div>"""


def png_guide(lang):
    title, selection, sizing, alt, backgrounds, keep, clear = EXPORT_PNG[lang]
    panel = f"collage-export-{lang}.png"
    w, h = png_size(panel)
    def example(name, caption, width, height):
        url = f"{EXPORT_URL}collage-{name}.png"
        label = f"{esc(caption)} · {width} × {height}"
        return (f'<figure><a href="{url}"><img src="{url}" width="{width}" height="{height}" '
                f'loading="lazy" alt="{label} PNG"></a><figcaption>{label}</figcaption></figure>')

    group, page = PNG_SCOPES[lang]
    return f"""<section id="png-export">
<h2>{esc(title)}</h2>
<p>{esc(selection)}</p>
<div class="png-examples crop-examples">{example("selection", group, 1104, 2478)}{example("canvas", page, 2160, 3240)}</div>
<p>{esc(sizing)}</p>
<figure class="export-panel"><a href="{EXPORT_URL}{panel}"><img class="shot" src="{EXPORT_URL}{panel}" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}"></a></figure>
<p>{esc(backgrounds)}</p>
<div class="png-examples">{example("paper", keep, 900, 600)}{example("transparent", clear, 900, 600)}</div>
</section>"""


def png_size(name):
    with (EXPORTS / name).open("rb") as png:
        header = png.read(24)
    if header[1:4] != b"PNG":
        raise ValueError(name)
    return int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")


def guide(lang, path, title, short, desc, summary, body, howto=None, faq=None, title_suffix=True,
          updated=UPDATED, published=UPDATED):
    published = min(published, updated)   # 发布日期不能晚于更新日期（默认值 UPDATED 会比手写的 updated 新）
    GUIDES[lang].append(dict(path=path, title=title, short=short, desc=desc, summary=summary, body=body,
                             howto=howto, faq=faq, title_suffix=title_suffix, updated=updated, published=published))


guide("zh", "/guides/mac-next-image/", "Mac 预览怎么看下一张照片？方向键翻图的三种方法",
      "Mac 看照片怎么翻下一张",
      "在 Mac 预览里点选侧边栏缩略图，按上下键切换照片。只有一张缩略图时，先在访达多选打开。也可以按空格快速查看，或只打开一张就浏览整个文件夹。",
      "预览的缩略图、空格快速查看、双击一张翻整个文件夹",
      f"""<p><strong>在「预览」里打开「显示 › 缩略图」，点一下左侧缩略图，按 <kbd>↓</kbd> 看下一张，按 <kbd>↑</kbd> 看上一张。</strong> 如果左边只有一张图，说明这个窗口只打开了一个文件。按方向键无法直接翻到同一文件夹里的其他照片。</p>
<h2>在「预览」里一次打开多张照片</h2>
<ol><li>回到访达，按住 <kbd>⌘</kbd> 点选要看的照片。文件夹里全是照片时，可以按 <kbd>⌘A</kbd> 全选。</li>
<li>右键选「打开方式 › 预览」，在侧栏点一张缩略图，按上下方向键切换。</li>
<li>如果每张图都开了一个窗口，到「预览 › 设置 › 图像」选择在同一个窗口打开成组文件，再重新打开这批照片。可对照 <a href="https://support.apple.com/zh-cn/guide/preview/prvw1085/mac">Apple 的设置说明</a>。</li></ol>
<h2>只想快速扫一遍，用空格键</h2>
<p>在访达选中几张照片，按一次<kbd>空格</kbd>打开「快速查看」，用 <kbd>←</kbd> <kbd>→</kbd> 浏览选中的照片。再按空格就能回到访达。</p>
<h2>只打开一张，直接左右翻整个文件夹</h2>
<p>右键一张照片，选「打开方式 › Flipic Lens」。按 <kbd>→</kbd> 看下一张，<kbd>←</kbd> 回上一张，底部缩略图显示同文件夹的照片。可以先在下面用方向键或按钮试翻。</p>
{paging_demo("zh")}
<p>在 Mac 版里，把鼠标移到人物眼睛上，按住 <kbd>0</kbd> 原地放大到 100%，松开恢复全图。按 <kbd>1</kbd> 到 <kbd>5</kbd> 打星后，底部缩略图也能看到星级。看图和打星都免费。</p>
<p>想让同类图片以后双击就能翻，在访达选一张 JPG，按 <kbd>⌘I</kbd> 显示简介，在「打开方式」选择 Flipic Lens，点「全部更改」。HEIC、PNG 等格式可以分别设置。更多选择见<a href="/guides/mac-image-viewer-recommend/"> Mac 看图软件推荐</a>。</p>""",
      faq=[
          ("为什么按方向键只会移动大图？", "焦点可能还在放大的图片上。点左侧缩略图再按上下方向键。侧栏只有一张时，回到访达多选几张一起打开。"),
          ("MacBook 可以不全选就看下一张吗？", "可以。用 Flipic Lens 打开一张照片，按右方向键就能看同一文件夹里的下一张。用系统预览也可以只选几张一起打开。"),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-07")

guide("zh", "/guides/heic-to-jpg-mac/", "Mac HEIC 批量转 JPG",
      "Mac 批量 HEIC 转 JPG",
      "iPhone 拍的 HEIC 照片发到 Windows 打不开。Mac 上不装付费软件也能批量转 JPG：访达快速操作、预览导出、终端 sips 命令，以及用 Flipic Lens 整个文件夹一次转完。",
      "访达快速操作、预览导出、sips 命令、整个文件夹一次转",
      f"""<p>iPhone 默认用 HEIC 存照片，体积小，但很多 Windows 电脑、网页表单和旧软件打不开。Mac 自带的工具就能转，区别在于一次能转多少、要点几下。</p>
<h2>办法一：访达右键「转换图像」</h2>
<ol><li>在访达里选中要转的 HEIC 照片（可以多选）。</li><li>右键，选「快速操作」›「转换图像」。</li><li>格式选 JPEG，图像大小选「实际大小」，点「转换为 JPEG」。</li></ol>
<p>转好的 JPG 会放在原图旁边。这是 macOS 12 起自带的功能，几十张以内很方便。</p>
<h2>办法二：在「预览」里导出</h2>
<p>把照片全选后用预览打开，在左侧边栏 <kbd>⌘A</kbd> 全选缩略图，选「文件」›「导出所选图像…」，在选项里把格式改成 JPEG。适合想顺便调质量的时候。</p>
<h2>办法三：终端里用 sips 命令</h2>
<p>macOS 自带 <code>sips</code> 命令。进入照片所在的文件夹后运行：</p>
<pre><code>mkdir -p jpg && for f in *.HEIC *.heic; do [ -e "$f" ] && sips -s format jpeg "$f" --out "jpg/${{f%.*}}.jpg"; done</code></pre>
<p>转好的文件在 <code>jpg</code> 子文件夹里，原图不动。几千张也能一次跑完，就是要会用终端。</p>
<h2>办法四：用 Flipic Lens，整个文件夹一次转完</h2>
<ol><li>用 Flipic Lens 打开要转换的文件夹。</li><li>菜单「工具」›「批量转换格式」，或按 <kbd>⇧⌘C</kbd>。</li><li>选 JPEG，拖动滑杆调质量，开始转换。</li></ol>
<figure>{shot('convert.webp', 'Flipic Lens 批量转换格式对话框，可选 JPEG、PNG、HEIC 与质量')}<figcaption>转好的文件放进子文件夹，原图不动。</figcaption></figure>
<p>Flipic Lens 也能反过来把 JPEG、PNG 转成 HEIC 省空间，同样整个文件夹一次转完。</p>""",
      howto=["用 Flipic Lens 打开要转换的文件夹", "选择工具 › 批量转换格式（⇧⌘C）", "格式选 JPEG，调好质量后开始转换"])

guide("zh", "/guides/windows-image-viewer-for-mac/", "IrfanView 有 Mac 版吗？三款支持方向键翻图的替代软件",
      "Honeyview、IrfanView 的 Mac 替代",
      "Honeyview（蜂蜜浏览器）和 IrfanView 都只有 Windows 版。刚换到 Mac 想要同样的看图手感，可以看看 Flipic Lens、XnView MP、qView 这几个能在 Mac 上用的看图软件。",
      "Windows 看图软件没有 Mac 版时，按手感和需求挑一个",
      f"""<p><a href="https://www.irfanview.com/faq.htm">IrfanView 官方常见问题</a>说明目前没有原生 Mac 版。如果你习惯在 Windows 上双击一张、左右翻完整个文件夹，下面可以直接试用 Flipic Lens 的翻页演示。</p>
{paging_demo("zh")}
<h2>Honeyview 和 IrfanView 有 Mac 版吗</h2>
<p>没有。Honeyview 由 Bandisoft 开发，只出了 Windows 版；IrfanView 官方也只支持 Windows。网上的「Mac 版」要么是别的软件，要么是用 Wine 套壳运行，不建议装来路不明的安装包。</p>
<h2>Mac 上可以用的替代</h2>
<p><strong>Flipic Lens</strong> 的基础看图免费开源，官网安装包约 {SIZE}。在访达右键一张照片，选「打开方式 › Flipic Lens」，用 <kbd>←</kbd> <kbd>→</kbd> 翻整个文件夹。滚轮缩放，按住 <kbd>0</kbd> 在鼠标处检查焦点，还能<a href="/guides/heic-to-jpg-mac/">批量把 HEIC 转成 JPG</a>。</p>
<p><strong>XnView MP</strong>：功能很全的跨平台看图和管理软件，个人使用免费。适合需要大量格式转换、元数据编辑的人，界面比较复杂。</p>
<p><strong>qView</strong>：开源的极简看图软件，界面几乎只有图片。功能少，适合只想打开看看的人。</p>
<h2>换过来后常见的几处不同</h2>
<ul><li><strong>设成默认：</strong>在访达选一张图按 ⌘I，展开「打开方式」，选 Flipic Lens 后点「全部更改」，即可应用到同类图片。</li><li><strong>删除照片：</strong>Mac 上是 <kbd>⌘⌫</kbd> 移到废纸篓，不是 Delete 键。</li><li><strong>滚轮方向：</strong>Mac 默认是「自然滚动」，方向和 Windows 相反，可以在系统设置里改，或用 Mos 只改鼠标。</li></ul>
<figure>{shot('zoom.webp', 'Flipic Lens 在鼠标位置放大到 100%')}<figcaption>按住 0 在鼠标处放大到 100%，松手回到全图。</figcaption></figure>""", updated="2026-12-20", published="2026-12-18")

guide("zh", "/guides/cull-event-photos/", "Mac 上怎么挑活动照片",
      "活动照片快速挑片",
      "会议、婚礼、活动一拍就是几百张。讲一个在 Mac 上挑片的流程：先自动挑出连拍、闭眼、模糊的废片，再快速翻看打星，最后把留下的交给 Lightroom 修。",
      "先清废片，再打星，最后交给后期",
      f"""<p>活动照片最花时间的不是修图，是从几百张里挑出能用的几十张。下面这个流程用 Flipic Lens 一个软件就能走完，照片不用导进任何图库。</p>
<h2>第一步：先让软件挑出明显的废片</h2>
<p>用 Flipic Lens 打开整个文件夹，按 <kbd>⇧⌘K</kbd> 进入清理模式。它在本机检查每一张，分成四类：相似连拍、内容完全相同、闭眼、模糊或虚焦。连拍组里推荐保留最清楚、没人闭眼的那张，其余默认勾上。</p>
<figure>{shot('cleanup.webp', 'Flipic Lens 清理模式按相似连拍分组并推荐保留', 1440, 967)}<figcaption>闭眼的照片会框出是哪张脸，空格放大检查。</figcaption></figure>
<p>只有你按「移到废纸篓」才会删除，删错了 <kbd>⌘Z</kbd> 撤销。自动判断会有误判，删之前过一眼。</p>
<h2>第二步：快速翻看，用星级标出要的</h2>
<p>剩下的照片按 <kbd>→</kbd> 一张张翻，喜欢的按 <kbd>1</kbd> 到 <kbd>5</kbd> 打星，想看细节就把鼠标停在脸上按 <kbd>0</kbd> 放大到 100%。也可以开幻灯片放映，看到好的单击暂停，打完星再单击继续。</p>
<p>星级按 XMP 标准写入：JPEG、HEIC 写进文件本身，专有 RAW 写在同名 .xmp 文件里，原始文件不动。</p>
<h2>第三步：把选好的交给后期</h2>
<p>在 Flipic Lens 设置里选好 Lightroom、Photoshop 或 Capture One，看到要修的照片按 <kbd>⌘E</kbd> 打开，同名 RAW 在时打开 RAW。导入 Lightroom 时，刚才打的星级也会一起带过去，可以直接按星级筛选。</p>
<p>打完星在 Lightroom 里怎么读，见 <a href="/guides/star-rating-lightroom/">Mac 照片打星，Lightroom 能认吗</a>；连拍、闭眼和拍糊的照片怎么先分组，见 <a href="/guides/burst-closed-eyes-cleanup/">连拍、闭眼、拍糊的照片，Mac 上先挑再删</a>。</p>""",
      howto=["用 Flipic Lens 打开整个文件夹，按 ⇧⌘K 进入清理模式", "确认要删的连拍、闭眼、模糊照片，移到废纸篓", "翻看剩下的照片，按 1–5 打星", "按 ⌘E 把选中的照片交给 Lightroom 或 Photoshop"], updated="2026-11-07")

guide("en", "/en/guides/mac-preview-next-image/", "How to Go to Next Photo in Mac Preview (3 Ways + Arrow Keys)",
      "Next photo in Mac Preview",
      "Arrow keys not moving to the next photo in Mac Preview? Use ⌘A + ⌘O, Spacebar Quick Look, or a free Mac viewer that browses whole folders on double-click.",
      "Use Preview’s thumbnail sidebar, Quick Look or the arrow keys in a folder viewer",
      f"""<p><strong>In Preview, choose View › Thumbnails, click a thumbnail and press <kbd>↓</kbd> for the next photo or <kbd>↑</kbd> for the previous one.</strong> If the sidebar shows just one image, Preview has only that file open. It won’t automatically load the next file in your Finder folder.</p>
<table><thead><tr><th>Method</th><th>How to open</th><th>Next / previous key</th><th>Reads whole folder from 1 double-click?</th></tr></thead><tbody>
<tr><td>Mac Preview (default)</td><td>Select files in Finder (<kbd>⌘A</kbd>), then <kbd>⌘O</kbd></td><td><kbd>↓</kbd> / <kbd>↑</kbd> in sidebar (or <kbd>fn</kbd>+<kbd>↓</kbd>)</td><td>No — only selected files</td></tr>
<tr><td>Finder Quick Look</td><td>Select files in Finder, press <kbd>Space</kbd></td><td><kbd>←</kbd> / <kbd>→</kbd> (or <kbd>↑</kbd> / <kbd>↓</kbd> in list view)</td><td>No — follows Finder selection</td></tr>
<tr><td><a href="/en/">Flipic Lens</a> (free)</td><td>Double-click any one photo</td><td><kbd>→</kbd> / <kbd>←</kbd> or two-finger swipe</td><td>Yes — entire folder automatically</td></tr>
</tbody></table>
<h2>How to open several photos in one Preview window</h2>
<ol><li>In Finder, select the pictures you want. In a folder containing only photos, <kbd>⌘A</kbd> selects all of them.</li>
<li>Control-click the selection and choose <strong>Open With › Preview</strong>. This also works when another app is your default viewer.</li>
<li>Choose <strong>View › Thumbnails</strong>. Select the first thumbnail and use <kbd>↓</kbd> or <kbd>↑</kbd>. If the large image scrolls, click the sidebar again.</li></ol>
<p>If each file opens in a separate window, choose <strong>Preview › Settings › Images › Open groups of files in the same window</strong>, then reopen the selection. See Apple’s <a href="https://support.apple.com/guide/preview/display-several-files-in-one-preview-window-prvw1085/mac">window settings</a>.</p>
<h2>Which key moves to the next image on a MacBook?</h2>
<p><kbd>Page Down</kbd> can advance an image or scroll one screen when zoomed in. On a compact MacBook keyboard use <kbd>fn</kbd> + <kbd>↓</kbd>. For an unambiguous next or previous photo, use the thumbnail sidebar. See <a href="https://support.apple.com/guide/preview/cpprvw0003/mac">Apple’s Preview shortcuts</a>.</p>
<h2>Quick Look without opening Preview</h2>
<p>Select several photos in Finder, press <kbd>Space</kbd> and use <kbd>←</kbd> or <kbd>→</kbd> to move through the selection. Press <kbd>Space</kbd> again to close <a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">Quick Look</a>.</p>
<h2>Browse a whole folder after opening just one photo</h2>
<p>In Finder, right-click one photo and choose <strong>Open With › Flipic Lens</strong>. Press <kbd>→</kbd> for the next photo or <kbd>←</kbd> to go back. The free viewer reads the folder and shows its photos in the filmstrip. Try the arrow keys or the buttons below.</p>
{paging_demo("en")}
<p>In the Mac app, hold <kbd>0</kbd> over a detail to check focus at 100%. Press <kbd>1</kbd>–<kbd>5</kbd> to rate the photo. Stars stay visible on its thumbnail as you browse.</p>
<p>To make double-click work for every JPEG, select one in Finder and press <kbd>⌘I</kbd>. Under <strong>Open with</strong>, select Flipic Lens and click <strong>Change All</strong>. Repeat for other file types you want to change. See <a href="/en/guides/mac-photo-viewer-like-windows/">Windows-style photo browsing on Mac</a> or <a href="/en/guides/view-raw-files-mac/">opening camera RAW files</a>.</p>""",
      faq=[
          ("Why are the arrow keys moving the image instead of showing the next photo?",
           "The large image has focus. Choose View › Thumbnails and click a thumbnail. Use the up and down keys there to move between the photos open in that window."),
          ("Can I go to the next photo on a Mac without selecting all the files?",
           "Yes. Open one photo with Flipic Lens and press the right arrow. In Preview, select just the photos you want in Finder and open them together."),
      ], title_suffix=False, updated="2026-12-27", published="2026-11-01")

guide("en", "/en/guides/batch-convert-heic-to-jpg-mac/", "How to batch convert HEIC to JPG on Mac",
      "Batch convert HEIC to JPG",
      "Four free ways to batch convert iPhone HEIC photos to JPG on a Mac: Finder Convert Image, Preview export, the sips command, or Flipic Lens.",
      "Finder quick action, Preview, sips, or a whole folder at once",
      f"""<p>iPhones save photos as HEIC: small files, but many Windows PCs, web forms and older apps can't open them. Your Mac can convert them without paid software; the difference is how many at a time and how many clicks.</p>
<h2>1. Finder: Convert Image</h2>
<ol><li>Select the HEIC files in Finder.</li><li>Control-click and choose Quick Actions › Convert Image.</li><li>Pick JPEG and Actual Size, then click Convert to JPEG.</li></ol>
<p>The JPGs appear next to the originals. Built in since macOS 12; handy for a few dozen files.</p>
<h2>2. Export from Preview</h2>
<p>Open the photos together in Preview, select all thumbnails in the sidebar, choose File › Export Selected Images…, and set the format to JPEG in Options.</p>
<h2>3. The sips command in Terminal</h2>
<pre><code>mkdir -p jpg && for f in *.HEIC *.heic; do [ -e "$f" ] && sips -s format jpeg "$f" --out "jpg/${{f%.*}}.jpg"; done</code></pre>
<p>Run it inside the photo folder. Results go to a <code>jpg</code> subfolder and thousands of files are fine.</p>
<h2>4. Flipic Lens: a whole folder at once</h2>
<ol><li>Open the folder in Flipic Lens.</li><li>Choose Tools › Batch Convert, or press <kbd>⇧⌘C</kbd>.</li><li>Pick JPEG, set the quality and start.</li></ol>
<figure>{shot('convert.webp', 'Flipic Lens batch convert dialog with JPEG, PNG and HEIC')}<figcaption>Converted files go into a subfolder; originals stay untouched.</figcaption></figure>""",
      howto=["Open the folder in Flipic Lens", "Choose Tools › Batch Convert (⇧⌘C)", "Pick JPEG, set the quality and start the conversion"])

guide("en", "/en/guides/irfanview-for-mac/", "IrfanView for Mac: 3 Free Native macOS Alternatives (2026)",
      "IrfanView alternatives for Mac",
      "No official IrfanView DMG exists for macOS. Compare Flipic Lens (arrow keys, EXIF, batch convert), XnView MP & qView—3 free native Mac photo viewers.",
      "Choose a native viewer by how you browse, resize or convert photos",
      f"""<p><strong>There is no native IrfanView for Mac.</strong> The <a href="https://www.irfanview.com/faq.htm">IrfanView FAQ</a> describes running the Windows app with a compatibility layer. If a Windows-only plug-in is essential, check it there first.</p>
<h2>Which Mac app fits your IrfanView workflow?</h2>
<table><thead><tr><th>IrfanView habit</th><th><a href="/en/">Flipic Lens</a> (Free / MIT)</th><th>XnView MP (Free personal)</th><th>qView (Free / GPL)</th></tr></thead><tbody>
<tr><td>Double-click 1 photo + <kbd>←</kbd> <kbd>→</kbd> folder</td><td>Yes (native Swift, instant)</td><td>Yes (via browser tab)</td><td>Yes (minimalist)</td></tr>
<tr><td>Wheel zoom &amp; 100% check</td><td>Wheel + hold <kbd>0</kbd> at pointer</td><td>Wheel zoom</td><td>Wheel zoom</td></tr>
<tr><td>EXIF / image info (<kbd>I</kbd>)</td><td>Full EXIF, GPS map &amp; camera AF</td><td>Full EXIF / IPTC</td><td>Basic info</td></tr>
<tr><td>Batch convert / resize / rename</td><td>Built-in (<kbd>⇧⌘C</kbd>, EXIF rename)</td><td>Extensive batch processor</td><td>No</td></tr>
<tr><td>Slideshow &amp; multi-photo print</td><td>Built-in + contact sheets</td><td>Built-in</td><td>Slideshow only</td></tr>
<tr><td>Apple Silicon &amp; Intel native</td><td>Universal (macOS 12+)</td><td>Universal</td><td>Universal</td></tr>
</tbody></table>
<ul><li><a href="/en/">Flipic Lens</a> opens a whole folder from one photo, zooms at the pointer and can batch convert images. The viewer and batch converter are free on macOS 12 or later, on Intel and Apple silicon.</li>
<li><a href="https://interversehq.com/qview/">qView</a> is a minimal choice for viewing individual photos in an uncluttered window.</li>
<li><a href="https://www.xnview.com/en/xnviewmp/">XnView MP</a> combines a thumbnail browser, file organization and batch processing across Mac and Windows.</li></ul>
<h2>Try arrow-key browsing on a Mac</h2>
<p>Use the buttons or arrow keys below to try the Flipic Lens filmstrip. In the app, right-click a single image in Finder, choose Open With › Flipic Lens and use <kbd>←</kbd> <kbd>→</kbd> to browse. Scroll to zoom or hold <kbd>0</kbd> to check a detail at 100%.</p>
{paging_demo("en")}
<h2>Batch resize and convert photos</h2>
<p>Select several pictures, press <kbd>⇧⌘C</kbd> for <strong>Batch Convert Format</strong> and choose the format and output size. Start with a new destination folder so you can compare the output with the originals. See <a href="/en/guides/batch-convert-heic-to-jpg-mac/">batch conversion from HEIC to JPG</a>.</p>
<p>For the default viewer and zoom controls, follow the <a href="/en/guides/mac-photo-viewer-like-windows/">Windows Photos workflow on Mac</a>. For other choices, see <a href="/en/guides/open-source-image-viewers-mac/">open-source Mac image viewers</a>.</p>""",
      faq=[("Can I download an IrfanView DMG for macOS?", "IrfanView distributes a Windows program. Flipic Lens, qView and XnView MP have native Mac downloads.")],
      title_suffix=False, updated="2026-12-27", published="2026-12-18")

guide("en", "/en/guides/mac-photo-viewer-like-windows/", "Mac Photo Viewer Like Windows (Free, Arrow Keys & Wheel Zoom)",
      "Mac photo viewer like Windows",
      "Missing Windows Photos or Honeyview on Mac? Open one image and press ← → to browse the whole folder, scroll to zoom, inspect EXIF & hit ⌘⌫ to delete.",
      "The double-click, arrow, zoom and delete loop, rebuilt on a Mac",
      f"""<p>Right-click one photo in Finder and choose <strong>Open With › Flipic Lens</strong>. Use <kbd>←</kbd> or <kbd>→</kbd> to move through its folder and scroll to zoom. Try the same arrow keys on these eight screenshots.</p>
{paging_demo("en")}
<h2>Rate the shots you want to keep</h2>
<p>Press <kbd>1</kbd>–<kbd>5</kbd> to give a photo a star rating. The stars appear in the filmstrip, so you can find that shot again without leaving the large view.</p>
<h2>Where Preview stops</h2>
<p>Preview is an editor and a document viewer, not a folder browser. Double-click one image and it opens exactly that file. Apple's shortcut list sends the Up and Down arrows to the sidebar and Page Down to the next image in the window, so the keys only reach documents already open (<a href="https://support.apple.com/guide/preview/cpprvw0003/mac">Apple Preview shortcuts</a>). See <a href="/en/guides/mac-preview-next-image/">how to open several photos in one Preview window</a>.</p>
<h2>Where Quick Look stops</h2>
<p>Quick Look is closer because it follows the Finder selection. Select files, press <kbd>Space</kbd>, and the Left and Right arrows move through the selected items (<a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">Apple Quick Look guide</a>). It is still a preview window tied to the Finder selection, not a viewer with a folder behind it: zoom is <kbd>⌘+</kbd> and <kbd>⌘-</kbd> rather than the wheel, and closing the window ends the session.</p>
<h2>Flipic Lens: the Windows-style loop on a Mac</h2>
<p>Flipic Lens is a free, open-source Mac photo viewer that reads the folder directly. Double-click any photo, press <kbd>→</kbd> for the next one and <kbd>←</kbd> for the previous one; the strip along the bottom is the rest of the folder. The wheel zooms around the pointer, a pinch zooms on the trackpad, and holding <kbd>0</kbd> shows 100% at the pointer, with the fit view back when you let go. <kbd>⌘⌫</kbd> moves the current photo to the Trash and <kbd>⌘Z</kbd> puts back the last one. Ratings 1 to 5 and <kbd>P</kbd> marks are there when you want them, and the stars are standard XMP that Lightroom reads.</p>
<h2>Set it as the default photo viewer</h2>
<p>In Finder, select a photo, press <kbd>⌘I</kbd> and choose Flipic Lens under <strong>Open with</strong>. Click <strong>Change All</strong> to set the default for files of this type. Repeat for any other formats you use.</p>
<p>If you also need image conversion, see <a href="/en/guides/irfanview-for-mac/">IrfanView alternatives for Mac</a>. Prefer a waterfall grid with video browsing? Compare <a href="/en/guides/flowvision-alternative/">FlowVision for macOS vs Flipic Lens</a>.</p>""",
      howto=["Double-click any photo in Finder to open it in Flipic Lens", "Press the right arrow key for the next photo and the left arrow for the previous one", "Scroll or pinch to zoom; hold 0 for 100% at the pointer", "Press ⌘⌫ to move a reject to the Trash"],
      faq=[
          ("Is there a free Mac photo viewer like Windows Photos?",
           "Yes. Flipic Lens is free and open source, reads a folder without importing, and pages with the arrow keys after one double-click."),
          ("Is there a Mac image viewer with arrow keys?",
           "Not one built in that reads a folder from a single double-click. Preview needs the photos opened together, Quick Look moves through a selection, and Flipic Lens reads the folder."),
          ("How do I zoom and delete like in Windows Photos?",
           "In Flipic Lens use the wheel or a pinch to zoom, hold 0 for 100% at the pointer, and press ⌘⌫ to move the photo to the Trash; ⌘Z puts it back."),
          ("How do I set Flipic Lens as my default photo viewer?",
           "Select an image in Finder, press ⌘I, choose Flipic Lens under Open with and click Change All for that type."),
          ("Is this the same as an IrfanView alternative?",
           "No. IrfanView is a specific Windows app; this page is about the Windows Photos habit. The IrfanView page covers that replacement."),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-13")

guide("en", "/en/guides/cull-photos-on-mac/", "How to cull hundreds of event photos on a Mac",
      "Cull event photos on Mac",
      "A fast culling workflow on Mac: remove bursts, closed eyes and blur automatically, rate the rest with 1–5, then open keepers in Lightroom.",
      "Clear the rejects, rate the rest, hand off to your editor",
      f"""<p>The slow part of an event shoot isn't editing; it's finding the fifty usable frames among hundreds. This workflow runs in <a href="/en/">Flipic Lens</a> alone, with no catalog import.</p>
<h2>1. Let the app find the obvious rejects</h2>
<p>Open the folder in Flipic Lens and press <kbd>⇧⌘K</kbd> for Cleanup Mode. It checks every photo on your Mac and groups similar bursts, exact duplicates, closed eyes and blurry or out-of-focus shots, suggesting the sharpest blink-free frame of each burst.</p>
<figure>{shot('cleanup-en.webp', 'Flipic Lens Cleanup Mode grouping bursts and suggesting a keeper', 1440, 967)}<figcaption>Faces flagged for closed eyes are outlined; Space zooms in to check.</figcaption></figure>
<p>Nothing is deleted until you press Move to Trash, and <kbd>⌘Z</kbd> undoes it. Detection can be wrong, so look before you delete.</p>
<h2>2. Page through and rate</h2>
<p>Press <kbd>→</kbd> through what's left and <kbd>1</kbd>–<kbd>5</kbd> to rate (if the arrow keys stop after one photo in Preview, see <a href="/en/guides/mac-preview-next-image/">how to go to the next photo on a Mac</a>). Rest the pointer on a face and press <kbd>0</kbd> to check focus at 100%. Or run a slideshow, click to pause on a good one, rate it, click to resume.</p>
<p>Ratings are standard XMP: inside JPEG and HEIC files, in a same-name .xmp sidecar for proprietary RAW, leaving the RAW untouched.</p>
<h2>3. Hand the keepers to your editor</h2>
<p>Choose Lightroom, Photoshop or Capture One in Settings and press <kbd>⌘E</kbd> on a photo to open it there, the RAW if one sits next to the JPEG. Lightroom picks up the star ratings on import, so you can filter by them right away.</p>
<p>For the side-by-side view itself, see <a href="/en/guides/compare-photos-side-by-side-mac/">how to compare similar photos side by side on Mac</a>.</p>""",
      howto=["Open the folder in Flipic Lens and press ⇧⌘K for Cleanup Mode", "Review the suggested bursts, closed eyes and blurry shots and move them to the Trash", "Page through the rest and rate with 1–5", "Press ⌘E to open keepers in Lightroom or Photoshop"], updated="2026-11-07")


guide("zh", "/guides/mac-image-viewer-recommend/", "Mac 看图软件推荐，按文件夹翻图、瀑布流和 RAW 挑片来选",
      "Mac 看图软件推荐",
      "想双击一张就用方向键看下一张，还是用瀑布流浏览素材？比较 Flipic Lens、FlowVision、qView 等 Mac 看图软件的免费功能、RAW 打星、网格和批量导出。",
      "免费开源、免费、付费三类 Mac 看图软件实测，各自适合什么人",
      f"""<p>双击照片后想用方向键翻完整个文件夹，可以试 Flipic Lens 或 qView。整理参考图和视频，先看 <a href="/guides/flowvision-mac/">FlowVision 的瀑布流</a>。要看 RAW 传感器数据的直方图，可以看 <a href="/guides/fastrawviewer-mac/">FastRawViewer</a>。下文列出了各款软件的用途和收费方式。</p>
<h2>先试试在文件夹里左右翻图</h2>
<p>下面是 Flipic Lens 的实际界面。用方向键试翻，留意底部缩略图。Mac 端可以按 <kbd>1</kbd> 到 <kbd>5</kbd> 打星，按住 <kbd>0</kbd> 看焦点，选好照片后到<a href="/guides/mac-photo-collage-grid-freeform/#png-export">拼图工作台导出透明 PNG</a>。基础看图、打星和常规网格免费，底图自由拼需要 Pro。</p>
{paging_demo("zh")}
<h2>免费开源 Mac 看图软件</h2>
<table><thead><tr><th>软件</th><th>协议</th><th>适合谁</th></tr></thead><tbody>
<tr><td><a href="/">Flipic Lens</a></td><td>MIT</td><td>只用 Mac、想要 Windows 看图软件手感：双击一张后方向键翻整个文件夹，按 0 在鼠标处放大到 100%，免费带 H/J/K/A 质检与外接硬盘 SSD 缓存，支持相机 RAW、XMP 打星与挑片</td></tr>
<tr><td><a href="/guides/flowvision-mac/">FlowVision</a></td><td>GPL-3.0</td><td>喜欢按瀑布流或网格一次浏览整个文件夹，也看视频；Swift 原生 Mac 软件。详见 <a href="/guides/flowvision-mac/">FlowVision 和 Flipic Lens 对比</a></td></tr>
<tr><td>PicView</td><td>GPL-3.0</td><td>Mac 和 Windows 都用；支持格式多，包含相机 RAW；支持 <code>brew install picview</code></td></tr>
<tr><td>qView</td><td>GPL-3.0</td><td>只想极简看图、界面越干净越好；几乎只有图片和标题栏，方向键翻页</td></tr>
<tr><td>nomacs</td><td>GPL-3.0</td><td>Windows、Linux 上用惯了 nomacs；功能全面，RAW 用 LibRaw 解码</td></tr>
<tr><td>Oculante</td><td>MIT</td><td>看重打开速度和简单修图；Rust 编写，跨平台</td></tr>
<tr><td>ImageGlass</td><td>GPL-3.0</td><td>Windows 老用户；Mac 版支持 macOS 14 与 Apple 芯片，Pro 功能另行付费</td></tr>
</tbody></table>
<p>不太推荐的：Phew 只能打开 FLIF 格式，作者已声明不再维护；Sequential 的维护分支 2024 年 9 月之后未再发布新版。</p>
<h2>免费但不开源</h2>
<p><strong>XnView MP</strong>：个人和教育用途免费，公司商用需购授权。支持 500 多种格式，管理、批量转换、改元数据都很强，适合重度批处理，界面信息密度偏高。</p>
<p><strong>Picview</strong>（App Store）：免费，模仿 Windows「照片」的用法，方向键翻页。</p>
<h2>付费 Mac 看图与挑片软件</h2>
<p><strong>Lyn</strong>：29.99 美元，15 天试用，支持 HDR 和 RAW，更新活跃。<strong>FastRawViewer</strong>：23.99 美元可装两台电脑，直接解 RAW 传感器数据而非内嵌预览图，带直方图和过曝评估，适合严肃挑 RAW。<strong>ApolloOne</strong>：有免费版与付费版，偏摄影师元数据整理与多视图查看。</p>
<h2>Mac 看图软件怎么选（按场景对号入座）</h2>
<ul><li><strong>双击一张直接方向键翻整个文件夹，兼顾轻量化与挑片：</strong><a href="/">Flipic Lens</a>、qView 或 PicView，其中 Flipic Lens 最接近 Windows 看图手感，且支持 RAW、EXIF、XMP 打星与外接盘加速。</li><li><strong>偏爱瀑布流 / 网格浏览照片和视频：</strong><a href="/guides/flowvision-mac/">FlowVision</a>。</li><li><strong>重度检查 RAW 传感器级曝光与直方图：</strong><a href="/guides/fastrawviewer-mac/">FastRawViewer</a>。</li><li><strong>需要大而全的格式转换、目录与元数据管理：</strong><a href="/guides/xnview-mp-mac/">XnView MP</a> 或 <a href="/guides/adobe-bridge-mac/">Adobe Bridge</a>。</li></ul>
<p>说明一下：Flipic Lens 是本站开发的软件。看图、方向键翻页、打星、标记、筛选、质检、无损旋转与导出均免费开源（MIT）；另有可选的付费 Pro，包含工作台宫格、底图自由拼、按内容或文字搜索等工具，日常看图完全不需要买。</p>
<p>想先看 RAW 再决定用哪个软件，步骤见 <a href="/guides/mac-view-raw/">Mac 上怎么快速看 RAW 照片</a>；只想解决系统预览翻不了下一张，见 <a href="/guides/mac-next-image/">Mac 预览怎么看下一张图片</a>；完整十款软件横评见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ("Mac 看图软件哪个好？",
           "只想要双击后用方向键翻整个文件夹、打开快又免费开源，优先试 Flipic Lens 或 qView；喜欢瀑布流网格看图和视频，选 FlowVision；需要全能管理与格式转换，选 XnView MP；重度挑相机 RAW 看传感器直方图，选 FastRawViewer。"),
          ("Mac 上免费又开源的看图软件有哪些？",
           "目前仍在维护的开源 Mac 看图软件主要有 Flipic Lens（MIT）、FlowVision（GPL-3.0）、PicView（GPL-3.0）、qView（GPL-3.0）、nomacs 和 Oculante。"),
          ("Mac 看相机 RAW 照片用什么看图软件？",
           "日常挑片打星、看对焦框和直方图可以用免费开源的 Flipic Lens，支持 ARW、CR3、NEF、RAF、DNG 等 20 多种 RAW 且星级写入标准 .xmp；需要传感器原始数据直方图和阴影恢复预览可选 FastRawViewer。"),
          ("FlowVision 和 Flipic Lens 哪个更适合我？",
           "FlowVision 主打瀑布流/网格一次浏览整个文件夹和视频；Flipic Lens 主打双击单张方向键极速翻页、按住 0 查 100% 焦点、XMP 打星和外接硬盘 SSD 缓存。两者都免费开源，详细对比见 FlowVision 和 Flipic Lens 对比页。"),
          ("怎么把第三方看图软件设为 Mac 默认打开方式？",
           "在访达选中一张图片按 ⌘I，在「打开方式」里选定软件后点「全部更改」。不同文件格式可分别设置。"),
      ], title_suffix=False, updated="2026-12-27", published="2026-11-01")

guide("en", "/en/guides/open-source-image-viewers-mac/", "7 Best Free Open-Source Mac Image Viewers (2026 Tested)",
      "Open-source image viewers for Mac",
      "Tested 7 free open-source Mac photo viewers that let you double-click one image and browse the whole folder with arrow keys (Flipic Lens, qView, more).",
      "Seven maintained options, what each is good at, and two to skip",
      f"""<p>Preview only moves between files you opened together, so after you double-click one photo you can't page through the rest of the folder. The viewers below fix that and are all open source. Everything here was checked in November 2026 against each project's site, GitHub releases and licenses; check the project pages for current versions.</p>
<h2>The short list</h2>
<table><thead><tr><th>Viewer</th><th>License</th><th>Good for</th></tr></thead><tbody>
<tr><td>Flipic Lens</td><td>MIT</td><td>Mac-only users who want the Windows-viewer feel: arrow keys through the folder, 0 to zoom to 100% at the pointer, ratings, marks and culling</td></tr>
<tr><td>PicView</td><td>GPL-3.0</td><td>People on both Mac and Windows; a long format list including camera RAW; <code>brew install picview</code></td></tr>
<tr><td><a href="/en/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>Browsing a folder as a waterfall grid, with video; a native Swift app</td></tr>
<tr><td>qView</td><td>GPL-3.0</td><td>The most minimal option: just the image and a title bar, arrow keys to page</td></tr>
<tr><td>nomacs</td><td>GPL-3.0</td><td>People who already use it on Windows or Linux; feature-rich, RAW through LibRaw</td></tr>
<tr><td>Oculante</td><td>MIT (parts GPL)</td><td>Speed plus light editing; written in Rust</td></tr>
<tr><td>ImageGlass</td><td>GPL-3.0</td><td>Longtime Windows users; the Mac version just left beta, needs macOS 14 and Apple silicon, and Pro features are paid</td></tr>
</tbody></table>
<h2>Two to skip</h2>
<p>Phew only opens FLIF files and its author says it is no longer maintained. The maintained fork of Sequential hasn't shipped a release since September 2024.</p>
<h2>If open source isn't a requirement</h2>
<p>XnView MP is free for private and educational use and handles 500+ formats, with strong batch and metadata tools. FastRawViewer ($23.99 for two computers) renders RAW data itself with histograms and focus peaking, which makes it the specialist for culling RAW files. Lyn ($29.99) is a polished paid browser with HDR and RAW support.</p>
<h2>How to choose</h2>
<ul><li>You just want to double-click a photo and arrow through the folder: <a href="/en/">Flipic Lens</a>, qView or PicView. Flipic Lens is the closest to <a href="/en/guides/irfanview-for-mac/">IrfanView for Mac</a> or <a href="/en/guides/honeyview-bandiview-alternative-mac/">Honeyview</a> in feel.</li><li>You mostly cull RAW and need focus and histograms: FastRawViewer.</li><li>You want one big tool that also organizes and converts: XnView MP.</li><li>You like grids: <a href="/en/guides/flowvision-alternative/">FlowVision for macOS</a>.</li></ul>
<p>Disclosure: Flipic Lens is made by the people behind this site. Viewing, ratings, marks, filtering and export are free and MIT-licensed; an optional paid Pro adds batch tools that most people won't need.</p>
<figure>{shot('filmstrip.webp', 'Flipic Lens thumbnail strip and arrow-key paging')}<figcaption>Flipic Lens: double-click a photo, then arrow through the folder.</figcaption></figure>
<p>If you are deciding between Photo Mechanic and a lighter viewer, see <a href="/en/guides/photo-mechanic-alternative-mac/">Photo Mechanic alternative for Mac</a>; for the RAW workflow itself, see <a href="/en/guides/view-raw-files-mac/">how to quickly view RAW files on a Mac</a>. The full field is in <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""", title_suffix=False, updated="2026-12-27", published="2026-11-01")

guide("en", "/en/guides/flowvision-alternative/", "FlowVision for macOS: Official Download, Review & Alternative",
      "FlowVision macOS vs Flipic Lens",
      "Get the official FlowVision macOS download and compare its waterfall grid with Flipic Lens—arrow-key browsing, RAW+JPG culling, XMP stars & SSD cache.",
      "Two free, open-source macOS photo viewers compared head-to-head",
      f"""<p>Looking for the Mac download? Get <a href="https://flowvision.app/en/">FlowVision from its official site</a> or <a href="https://github.com/netdcy/FlowVision/releases">GitHub releases</a>. Its waterfall layout is useful for scanning mixed folders of images and video. To step through a shoot, check focus and select RAW files by rating, try the free Flipic Lens viewer below.</p>
<p><a href="/guides/flowvision-mac/" lang="zh-CN" hreflang="zh-CN">中文版 · FlowVision 和 Flipic Lens 怎么选</a></p>
<h2>FlowVision on macOS vs Flipic Lens at a glance</h2>
<table><thead><tr><th>Feature</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>
<tr><td>Price</td><td>Free</td><td>Free core; optional one-time Pro</td></tr>
<tr><td>License</td><td>GPL-3.0</td><td>MIT (core viewer)</td></tr>
<tr><td>Minimum macOS</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple silicon &amp; Intel)</td></tr>
<tr><td>Primary view</td><td>Waterfall &amp; grid browser</td><td>Single-photo viewer + bottom filmstrip (<a href="/en/pro/">Pro Workbench</a> for project grids)</td></tr>
<tr><td>Camera RAW</td><td>Yes</td><td>Yes (20+ RAW formats + paired JPG/RAW lossless 90° rotate)</td></tr>
<tr><td>Video playback</td><td>Built into the same grid view</td><td>Plays MP4/MOV/M4V inline in folder sequence</td></tr>
<tr><td>Culling &amp; XMP ratings</td><td>File management, tags &amp; ratings</td><td>1–5 XMP stars &amp; 6–9 color labels (Lightroom / Capture One readable), Cleanup Mode</td></tr>
<tr><td>Focus &amp; exposure checks</td><td>Basic view &amp; zoom</td><td>Free <kbd>0</kbd> hold-to-100% zoom, <kbd>H</kbd> histogram, <kbd>J</kbd> clipping, <kbd>K</kbd> peaking, <kbd>A</kbd> AF point</td></tr>
<tr><td>External drive / SD card cache</td><td>Standard folder reads</td><td>Built-in 500 MB local Mac SSD preview cache + sequential HDD reads</td></tr>
<tr><td>Best for</td><td>Browsing reference libraries &amp; mixed photo/video folders</td><td>Fast arrow-key culling after a shoot without importing</td></tr>
</tbody></table>
<h2>FlowVision on macOS: strengths and limits</h2>
<p>FlowVision shines when you think visually in whole folders. Its signature waterfall layout displays images of mixed aspect ratios side by side without awkward cropping, making it a strong macOS browser for download folders, design references, and mixed photo/video archives. You can move, copy, rename, tag, and jump across folders directly while browsing. It is written in native Swift, licensed under GPL-3.0, and runs on macOS 11.0 or later.</p>
<h2>Try browsing the same way you would cull a shoot</h2>
{paging_demo("en")}
<p>In Flipic Lens on Mac, press <kbd>1</kbd>–<kbd>5</kbd> to rate a photo, then look for its stars in the filmstrip. In the export panel, choose <strong>RAW only</strong> and keep the XMP sidecars to take those ratings with you. See the <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">RAW and JPG export guide</a>.</p>
<h2>Flipic Lens on macOS: strengths and limits</h2>
<p><a href="/en/">Flipic Lens</a> starts from the opposite workflow: one photo fills the window, with a free-scrolling filmstrip along the bottom. Double-click any photo in Finder and press <kbd>←</kbd> <kbd>→</kbd> to step through the entire folder. Hold <kbd>0</kbd> to inspect 100% sharpness right under your pointer, press <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> for live RGB histogram, highlight clipping, focus peaking and camera AF points, and press <kbd>1</kbd>–<kbd>5</kbd> to write standard XMP star ratings (non-destructive <code>.xmp</code> sidecars for RAW). Cleanup Mode groups bursts, duplicates, closed eyes and blur locally on your Mac, and an internal 500 MB SSD cache speeds up external hard drives and ExFAT SD cards. The core viewer is MIT-licensed ({SIZE} download, macOS 12+).</p>
<p>Where Flipic Lens does less in the free edition: if you primarily want a waterfall grid for browsing mixed reference folders or heavy folder-tree file management, FlowVision gives you that grid upfront for free (Flipic Lens puts its multi-folder project grid in the optional Pro Workbench).</p>
<h2>FlowVision vs Flipic Lens: which is better?</h2>
<ul><li><strong>Choose FlowVision for macOS</strong> if you want a free waterfall or grid layout to scan whole folders of images and videos at once, or if you need macOS 11 support.</li><li><strong>Choose Flipic Lens for macOS</strong> if you want Windows-style arrow-key browsing from one double-click, fast RAW culling on external drives, XMP star ratings for Lightroom/Capture One, and free focus peaking/histogram/AF-point overlays.</li><li><strong>Keep both installed:</strong> Both apps are free, lightweight, open-source native macOS apps with no catalog lock-in, so many Mac users use FlowVision for visual folder grids and Flipic Lens as their default double-click photo viewer.</li></ul>
<h2>FlowVision facts and links</h2>
<p>FlowVision is maintained at <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> and <a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, camera RAW and video). For the broader macOS lineup, see <a href="/en/compare/">Compare Mac photo viewers and culling tools</a> or <a href="/en/guides/open-source-image-viewers-mac/">Open-source Mac image viewers</a>.</p>""",
      faq=[
          ("FlowVision vs Flipic Lens: which is better on macOS?",
           "FlowVision is better if you browse folders primarily in a waterfall or grid view alongside videos (or run macOS 11). Flipic Lens is better if you double-click one photo to page with arrow keys, check 100% focus/histograms/AF points, cull RAW shoots on external drives, and sync XMP star ratings to Lightroom or Capture One."),
          ("Is FlowVision free and open source for macOS?",
           "Yes. FlowVision is free and open source under GPL-3.0, and Flipic Lens's core viewer and culling tools are free and open source under MIT."),
          ("Does FlowVision support camera RAW and video on macOS?",
           "Yes. FlowVision supports camera RAW formats and plays video files directly in its macOS folder browser. Flipic Lens also opens 20+ camera RAW formats and inline MP4/MOV videos, adding lossless 90-degree paired JPG+RAW rotation and an external-drive SSD cache."),
          ("Is there a FlowVision alternative on macOS for arrow-key photo culling?",
           "Flipic Lens is the closest open-source macOS alternative if you prefer single-photo arrow-key culling over a waterfall grid: double-click any photo, page with ← →, hold 0 for 100% zoom, and rate 1–5 in standard XMP."),
          ("Can I use FlowVision and Flipic Lens on the same photo folders?",
           "Yes. Neither app imports your photos into a proprietary database; both read your existing Finder folders directly."),
      ], title_suffix=False, updated="2026-12-27", published="2026-11-07")

guide("zh", "/guides/flowvision-mac/", "FlowVision macOS 和 Flipic Lens 怎么选？两款开源看图软件对比",
      "FlowVision 和 Flipic Lens 对比",
      "FlowVision 和 Flipic Lens 都是免费开源的原生 macOS 看图软件。一篇对比瀑布流网格浏览、方向键翻页挑片、RAW 与外接硬盘速度、XMP 打星和视频支持，帮你决定哪个更适合自己。",
      "两款原生开源 macOS 看图软件对比：瀑布流网格 vs 方向键单图挑片",
      f"""<p>找 FlowVision macOS 版可以去 <a href="https://flowvision.app/zh-cn/">FlowVision 中文官网</a>或 <a href="https://github.com/netdcy/FlowVision/releases">GitHub 发布页</a>。它适合用瀑布流浏览照片和视频。拍完一场活动，要逐张放大看对焦、打星、只导出选中的 RAW，可以试 Flipic Lens 的免费查看器。</p>
<h2>FlowVision 与 Flipic Lens 核心对比</h2>
<table><thead><tr><th>对比项</th><th>FlowVision（macOS）</th><th>Flipic Lens（macOS）</th></tr></thead><tbody>
<tr><td>价格</td><td>免费</td><td>核心免费开源；可选一次买断 Pro</td></tr>
<tr><td>开源协议</td><td>GPL-3.0</td><td>基础看图 MIT</td></tr>
<tr><td>系统要求</td><td>macOS 11.0+</td><td>macOS 12.0+（Apple 芯片 / Intel 通用）</td></tr>
<tr><td>主打视图</td><td>瀑布流 / 网格浏览整个文件夹</td><td>单张大图 + 底部缩略图栏（Pro 工作台带项目宫格）</td></tr>
<tr><td>相机 RAW</td><td>支持</td><td>支持（20+ 种 RAW，支持 JPG+RAW 同步无损 90° 旋转）</td></tr>
<tr><td>视频播放</td><td>在网格与浏览视图中直接播放</td><td>文件夹翻页中直接播放 MP4 / MOV / M4V</td></tr>
<tr><td>挑片与 XMP 打星</td><td>偏文件夹管理、标签与评分</td><td>1–5 星与 6–9 颜色标签写标准 XMP（Lightroom / Capture One 直读），带连拍/闭眼清理模式</td></tr>
<tr><td>对焦与曝光质检</td><td>常规浏览与缩放</td><td>免费自带 <kbd>0</kbd> 原地 100% 放大、<kbd>H</kbd> 直方图、<kbd>J</kbd> 过曝斑马纹、<kbd>K</kbd> 焦点峰值、<kbd>A</kbd> 相机对焦框</td></tr>
<tr><td>外接硬盘 / 存储卡加速</td><td>常规文件夹读取</td><td>内置 500 MB 本机 SSD 预览缓存 + 顺序读优化</td></tr>
<tr><td>最适合</td><td>看图库、参考素材、图片视频混放的文件夹</td><td>导完卡不导入直接方向键快速挑片，或替代 Windows 看图软件</td></tr>
</tbody></table>
<h2>什么时候选 FlowVision？</h2>
<p>如果你习惯打开一个文件夹就先用瀑布流或网格一览全局（例如设计参考图、下载目录、照片与视频混放的归档文件夹），并且希望直接在网格里做移动、拷贝、重命名和目录跳转，FlowVision 非常顺手。它采用 GPL-3.0 开源，同时兼容到 macOS 11.0，老系统 Mac 也能直接装。</p>
<h2>什么时候选 Flipic Lens？</h2>
<p>如果你想要「双击一张 → 左右方向键翻完整个文件夹」的轻快手感，或是拍完几百张 RAW 回来要快速挑片：<a href="/">Flipic Lens</a> 按住 <kbd>0</kbd> 能在鼠标处瞬间放大到 100% 看焦点，<kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> 免费查看直方图、过曝死黑、焦点峰值和相机对焦框，按 <kbd>1</kbd>–<kbd>5</kbd> 打的星写进标准 XMP（RAW 写同名 <code>.xmp</code>，不改原图），直接被 Lightroom 和 Capture One 读取。安装包约 {SIZE}，外接机械硬盘与 ExFAT 存储卡也有本机 SSD 缓存提速。</p>
<h2>试试用方向键挑片</h2>
{paging_demo("zh")}
<p>在 Flipic Lens 里按 <kbd>1</kbd> 到 <kbd>5</kbd> 打星，底部缩略图会显示星级。把选中的 RAW 交给修图师时，可以只带 RAW 和同名 .xmp。<a href="/guides/mac-raw-jpg-culling-export-compare/">查看 RAW 与 JPG 分开导出步骤</a>。</p>
<h2>两款软件可以打开同一个文件夹吗？</h2>
<p>两款都是轻量级、不建封闭图库的开源软件，直接读取访达文件夹。不少 Mac 用户会把 Flipic Lens 设为双击照片的默认看图软件，平时浏览素材瀑布流时再打开 FlowVision。</p>
<p>FlowVision 项目地址：<a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> 与 <a href="https://flowvision.app/">flowvision.app</a>。更多同类软件见 <a href="/guides/mac-image-viewer-recommend/">Mac 看图软件推荐（2026）</a> 与 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ("FlowVision 和 Flipic Lens 哪个更好用？",
           "偏爱瀑布流或网格一次浏览图片和视频，或者系统是 macOS 11，选 FlowVision；习惯双击单张用方向键快速翻页、查 100% 焦点/直方图/对焦框、给 RAW 打 XMP 星级同步到 Lightroom，选 Flipic Lens。"),
          ("FlowVision 在 macOS 上免费开源吗？",
           "是的，FlowVision 是基于 GPL-3.0 协议的免费开源 macOS 原生应用；Flipic Lens 核心版同样基于 MIT 协议免费开源。"),
          ("两款软件能同时用来看同一个照片文件夹吗？",
           "可以。两款软件都不会把照片导入私有图库，直接读取访达文件夹，互不干扰。"),
          ("Flipic Lens 有类似 FlowVision 的网格视图吗？",
           "Flipic Lens 免费版提供单图视图和可自由横滑的底部缩略图栏；如果需要整套文件夹的宫格浏览与多图对比，可以使用可选的 Pro 工作台。"),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-29")


guide("zh", "/guides/mac-view-raw/", "Mac 怎么打开 RAW 照片，给 CR3、ARW、NEF 打星和分类导出",
      "Mac 快速看 RAW",
      "在 Mac 上双击 RAW 就能用方向键一张张看，按 0 看焦点，按 1–5 打星。也写清 CR3、NEF、ARW 等格式和 RAW+JPG 同名文件的处理。",
      "RAW 也能双击后一张张翻，看焦点、打星，同名 JPG 一起处理",
      f"""<p>把 RAW 文件拷到 Mac 上，用 Flipic Lens 打开所在文件夹，双击任意一张，按 <kbd>←</kbd> <kbd>→</kbd> 就能一张张翻。不用先导入，也不建图库，CR3、NEF、ARW、RAF、DNG 这些常见相机 RAW 都能直接打开。</p>
<p>看到要确认焦点的，把鼠标移到眼睛上按住 <kbd>0</kbd>，就在那里放大到 100%，松手回到整张。想看拍摄参数按 <kbd>I</kbd>，右上角会列出相机、镜头、快门、光圈、ISO 和拍摄时间。</p>
<p>翻页时先出现一张略糊的预览，停下来马上变清晰；按住方向键一直翻也能跟上。不用先导入，所以也没有导入进度条。</p>
<figure>{shot('zoom.webp', 'Flipic Lens 在鼠标处放大到 100% 检查焦点')}<figcaption>按住 0 在鼠标处放大到 100%，松手回到整张。</figcaption></figure>
<h2>先把整个文件夹翻一遍</h2>
<p>打开文件夹后，底部缩略图栏就是整个文件夹。按 <kbd>→</kbd> 看下一张，按 <kbd>←</kbd> 回上一张；排序可以按文件名、拍摄时间、修改时间或文件大小，连拍多的时候按拍摄时间会更顺。</p>
<p>只想快速扫一遍时，按 <kbd>空格</kbd> 让窗口贴合照片比例，再按一次回到原窗口。竖拍的照片会得到一个竖长的窗口，扫起来更顺。</p>
<p>拿不准两张哪张更清楚，按 <kbd>C</kbd> 并排看两张，放大和拖动会同步；四张一起看按 <kbd>⇧C</kbd>。这些都不需要先导入，也不建图库。</p>
<h2>RAW 和 JPG 同名的一对怎么处理</h2>
<p>免费版分别显示同名 RAW 和 JPG，给其中一张打星，另一张也会同步。删除时要留意同名搭档，清理模式里一对只算一张。</p>
<h2>只导出选中的 RAW 或者 JPG</h2>
<p>单张看图时，右键选「复制到文件夹…」就能复制原文件。照片保留原画质和文件名，重名时加编号。需要转换格式或调整画质时，选「导出为…」。</p>
<p>要复制按星级筛选出的整批照片，按 <kbd>⇧⌘E</kbd> 打开「导出到文件夹」，在「导出范围」中选「当前筛选结果」，再选「复制」。在「文件类型」里选「只要 RAW」，勾选需要的 CR3、ARW 或 NEF，保留「带上 .xmp」可以一起交付评分和标签。没有所选格式的照片会跳过。想要相机直出的 JPG 就选「只要 JPG」。<a href="/guides/mac-raw-jpg-culling-export-compare/">查看混合机型挑片和导出步骤</a>。</p>
<p>如果不想在列表里看到两张，Pro 可以把同名的 JPG 和 RAW 合并成一张显示，按 <kbd>V</kbd> 切换看哪个版本。这是 Pro 功能；只是看 RAW、打星、挑片的话，免费版够用。</p>
<h2>星级写在旁边，不改 RAW</h2>
<p>RAW 的星级写在旁边同名的 <code>.xmp</code> 文件里，RAW 本身不改。JPEG、HEIC、TIFF 的评分写进文件元数据，不重新压缩。给 RAW 打星以后，Lightroom Classic 和 Capture One 读取 XMP 时能拿到这些星级，具体做法见 <a href="/guides/star-rating-lightroom/">Mac 照片打星，Lightroom 能认吗</a>。</p>
<h2>常见格式和打开方式</h2>
<p>Flipic Lens 支持 ARW、CR2、CR3、NEF、RAF、DNG 等常见相机 RAW，也支持 JPEG、PNG、HEIC、WebP、TIFF、AVIF 等普通图片。系统能解码的其他格式一般也能打开。</p>
<p>想双击同类 RAW 就用 Flipic Lens 打开，可以在访达选一张按 <kbd>⌘I</kbd>，展开「打开方式」，选择 Flipic Lens 后点「全部更改」。</p>
<p>如果你还在挑 Mac 上的看图软件，可以先看 <a href="/guides/mac-image-viewer-recommend/">Mac 看图软件推荐</a>；要一次处理几百张活动照片，流程见 <a href="/guides/cull-event-photos/">活动照片几百张，怎么在 Mac 上快速挑片</a>。</p>""",
      faq=[
          ('Mac 上双击 RAW 用什么打开？',
           '把 Flipic Lens 设为默认看图软件后，双击 RAW 就会用它打开；也可以在访达里右键 RAW，按住 ⌥ 选「始终以此方式打开」› Flipic Lens。'),
          ('RAW 和 JPG 同名会显示两张吗？',
           '免费版显示两张，星级同步，导出可以按文件类型选择。Pro 可以把它们合并成一张显示，按 V 切换。'),
          ('看 RAW 会改原文件吗？',
           '只看不会改。打星时 RAW 的评分写在旁边同名的 .xmp 文件里，RAW 本身不动；JPEG、HEIC、TIFF 只改元数据，不重新压缩。'),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-07")

guide("zh", "/guides/star-rating-lightroom/", "Mac 照片打星，Lightroom 能认吗",
      "打星，Lightroom 能认吗",
      "用 Flipic Lens 按 1–5 打星，评分写成 XMP；Lightroom Classic、Capture One 都能读。JPEG 不重压，RAW 写同名 .xmp。",
      "Flipic Lens 打的星写成 XMP，Lightroom Classic 和 Capture One 怎么读",
      f"""<p>能。Flipic Lens 里按 <kbd>1</kbd> 到 <kbd>5</kbd> 给照片打星，评分按 XMP 标准写入。Lightroom Classic 和 Capture One 都支持星级评分，也都能读 XMP 里的元数据，所以你在 Flipic Lens 里挑一遍，回到后期软件不用重新打。</p>
<h2>在 Flipic Lens 里怎么打星</h2>
<p>打开照片所在的文件夹，双击任意一张，按 <kbd>1</kbd> 到 <kbd>5</kbd> 就是一到五星；右键菜单「评分」里可以改成「未评分」。评过分的照片会在窗口底部正中显示星级。要标记「这张要留」，按 <kbd>P</kbd>，标记存成访达标签，不改照片文件。</p>
<p>打完一轮，按 <kbd>⇧P</kbd> 只看标记过的照片，或者用「显示 › 只看星级」只看几星以上。按 <kbd>⇧⌘E</kbd>，在「导出范围」中选「当前筛选结果」，就能一次复制或移动筛出的照片。</p>
<p>标记和星级是两套东西：星级表示这张有多好，<kbd>P</kbd> 表示这张要留。可以只打星不标记，也可以只标记不打星；两个都做，后面筛选会更灵活。</p>
<figure>{shot('settings.webp', 'Flipic Lens 设置里的评分快捷键')}<figcaption>评分快捷键也能在设置里改。</figcaption></figure>
<h2>星级具体存在哪里</h2>
<p>JPEG、HEIC、TIFF 的评分写进文件本身的元数据，只改信息，不重新压缩。索尼、佳能、尼康等专有 RAW 格式的评分写在旁边同名的 <code>.xmp</code> 文件里，RAW 文件一个字节都不改。同名的 RAW 和 JPG 会一起打分。</p>
<p>这也是为什么换软件不用重打：XMP 是通用的元数据格式，Lightroom Classic 的评分和版权、关键词等信息都用 XMP 保存；Capture One 也能读嵌入的 XMP 和同名的 .XMP sidecar 文件。</p>
<p>移动、导出照片时，同名的 <code>.xmp</code> 会跟着 RAW 一起走，不会把评分留在原来的文件夹。用 <kbd>⇧⌘E</kbd> 导出时也一样。</p>
<h2>Lightroom 和 Capture One 怎么读</h2>
<p>Lightroom Classic 自己就有 1 到 5 星评分，也支持把元数据写进 XMP 或同名的 sidecar 文件。把 Flipic Lens 生成的 <code>.xmp</code> 和 RAW 放在同一个文件夹、保持同名，Lightroom Classic 读 sidecar 时就能拿到评分。</p>
<p>Capture One 在「图像 › 元数据」里可以设置 XMP sidecar 的同步方式。选 Load 会从 sidecar 读入，选 Full Sync 会双向同步；只要 .XMP 文件和 RAW 同名，星级就在里面。</p>
<p>如果一次要挑几百张，建议先按星级过一轮，再用 <kbd>⇧P</kbd> 或星级筛选缩小范围。不要一边挑一边改文件名，先把要留的选出来，导出或交给后期时再整理。</p>
<h2>挑完交给后期</h2>
<p>在 Flipic Lens 设置里选好 Lightroom 或 Capture One，看到要修的照片按 <kbd>⌘E</kbd> 就用它打开；同名的 RAW 也在时，打开的是 RAW。想先看 RAW 怎么快速翻，见 <a href="/guides/mac-view-raw/">Mac 上怎么快速看 RAW 照片</a>；想先把废片清掉，见 <a href="/guides/cull-event-photos/">活动照片几百张，怎么在 Mac 上快速挑片</a>。还在选看图软件的话，可以先看 <a href="/guides/mac-image-viewer-recommend/">Mac 看图软件推荐</a>。</p>""",
      faq=[
          ('打星会改 RAW 原文件吗？',
           '不会。RAW 的评分写在旁边同名的 .xmp 文件里，RAW 本身不改；JPEG、HEIC、TIFF 只改文件里的元数据，不重新压缩。'),
          ('Lightroom 和 Capture One 都能读吗？',
           'Lightroom Classic 和 Capture One 都支持星级和 XMP 元数据；把同名 .xmp 与 RAW 放在一起，打开或导入时就能读到。'),
          ('打星要买 Pro 吗？',
           '不用。打星、按星级筛选、标记、导出都是免费的，Pro 只加批量整理等额外功能。'),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-07")

guide("zh", "/guides/burst-closed-eyes-cleanup/", "连拍、闭眼、拍糊的照片，Mac 上先挑再删",
      "连拍、闭眼、拍糊怎么清理",
      "连拍、闭眼、拍糊的照片不用一张张翻。Flipic Lens 清理模式先在 Mac 本机分好组并推荐保留，删之前还能过一眼，删错了也能撤销。",
      "先让清理模式分好连拍、闭眼、拍糊，再决定删哪些",
      f"""<p>一场活动拍几百张，最花时间的往往不是修图，是从里面挑出能用的几十张。用 Flipic Lens 打开整个文件夹，按 <kbd>⇧⌘K</kbd> 进入清理模式，它先在 Mac 本机把照片过一遍，再让你决定删哪些。</p>
<p>它不是只有活动才用得上。婚礼、聚会、孩子运动会，一次拍几百张的场合都适合；如果照片本来就不多，手动翻页更直接。</p>
<h2>它会把照片分成四类</h2>
<p>清理模式分成相似连拍、内容完全相同的文件、闭眼、模糊或虚焦四类。连拍组里会推荐保留最清楚、没人闭眼的那张，其余默认勾上；闭眼的照片会框出是哪张脸，方便你放大确认。</p>
<p>检测用的是 macOS 自带的 Vision 框架，清晰度、人脸和闭眼都在你自己的 Mac 上算，照片不会上传。它只负责分组和推荐，不替你删。</p>
<figure>{shot('cleanup.webp', 'Flipic Lens 清理模式按相似连拍分组并推荐保留', 1440, 967)}<figcaption>每组标出推荐保留的那张，删之前可以逐个取消。</figcaption></figure>
<h2>删之前过一眼</h2>
<p>自动判断会有误判，尤其是连拍里表情差别很小的时候。点缩略图上的勾可以取消或重新选中，按 <kbd>空格</kbd> 能放大检查。确认以后按「移到废纸篓」，照片会先进废纸篓，不会立刻消失。</p>
<p>删错了按 <kbd>⌘Z</kbd> 可以放回来。同名的 RAW 和 JPG 会当成一张照片处理，不会只删掉一半。</p>
<p>清理模式只做第一轮分组，最后留哪张还是得自己看。把明显的废片去掉以后，剩下的照片再按方向键一张张过，按星级和标记挑，会轻松一些。</p>
<p>检测结果放在 <code>~/Library/Caches/Flipic</code>，删掉也不影响照片；清理模式的检测结果不会写进照片文件夹。重要拍摄还是先备份，再批量删。</p>
<h2>删完再打星，交给后期</h2>
<p>剩下的照片按 <kbd>→</kbd> 一张张翻，按 <kbd>1</kbd> 到 <kbd>5</kbd> 打星，按 <kbd>P</kbd> 标记要留的。挑完按 <kbd>⇧P</kbd> 只看标记过的，或者按星级筛选，再按 <kbd>⇧⌘E</kbd>，选择「当前筛选结果」一起导出。打星和 Lightroom 的关系见 <a href="/guides/star-rating-lightroom/">Mac 照片打星，Lightroom 能认吗</a>。</p>
<p>清理模式是免费的，不需要 Pro。整个挑片流程可以看 <a href="/guides/cull-event-photos/">活动照片几百张，怎么在 Mac 上快速挑片</a>；RAW 和 JPG 同名时怎么处理，见 <a href="/guides/mac-view-raw/">Mac 上怎么快速看 RAW 照片</a>。还在选软件的话，见 <a href="/guides/mac-image-viewer-recommend/">Mac 看图软件推荐</a>。</p>""",
      faq=[
          ('清理模式收费吗？',
           '免费，不需要 Pro。'),
          ('删掉的照片能找回来吗？',
           '会先进废纸篓，按 ⌘Z 可以放回刚删的照片。'),
          ('RAW 和 JPG 会被分开删吗？',
           '不会。同名的 RAW 和 JPG 算一张，一起处理。'),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-07")

guide("en", "/en/guides/photo-mechanic-alternative-mac/", "Photo Mechanic alternative for Mac: a free culling viewer",
      "Photo Mechanic alternative",
      "Photo Mechanic is a mature paid pro tool with far more features. Flipic Lens is a free, open-source Mac viewer for quick paging, focus checks, stars and marks.",
      "A lighter, free option for paging, focus, stars and marks",
      f"""<p>Photo Mechanic is a mature, paid professional photo browser from Camera Bits. It is built for high-volume ingest, browsing, culling, metadata and upload workflows, and it does far more than <a href="/en/">Flipic Lens</a>. If you mainly need to open a folder, page through photos, check focus, rate and mark, Flipic Lens is a free, open-source alternative for that narrower job.</p>
<h2>What Photo Mechanic is built for</h2>
<p>Photo Mechanic is a full workflow tool. Its own tour highlights copying cards and culling while the files are still being ingested, a contact sheet for browsing, keywords and IPTC metadata, batch copy/delete/rename, side-by-side comparison, and export or upload to galleries and services. It also has a Plus version with an image database for cataloging files across drives.</p>
<p>That breadth is the point. If you shoot for clients and need ingest, metadata, captions and delivery in one place, Photo Mechanic is the more complete tool. It is also paid software, with a free trial; check Camera Bits for current licensing.</p>
<h2>What Flipic Lens covers</h2>
<p>Flipic Lens starts from a folder, not a catalog. Copy the card yourself, double-click any photo, and press <kbd>←</kbd> <kbd>→</kbd> to move through the folder. There is no import step and no library to maintain. That is a smaller promise than Photo Mechanic makes, and it is deliberate.</p>
<p>For culling, the useful keys are all there. Press <kbd>0</kbd> to zoom to 100% at the pointer and check focus. Press <kbd>1</kbd> to <kbd>5</kbd> to rate, <kbd>P</kbd> to mark keepers. Press <kbd>C</kbd> for two photos side by side or <kbd>⇧C</kbd> for four, with zoom and pan synced. Cleanup Mode groups similar bursts, exact duplicates, closed eyes and blurry shots on your Mac before you decide what to delete. Viewing, ratings, marks, side-by-side comparison and Cleanup Mode are free.</p>
<figure>{shot('filmstrip.webp', 'Flipic Lens thumbnail strip and arrow-key paging')}<figcaption>Flipic Lens: open one photo, then page through the folder.</figcaption></figure>
<h2>Where the two differ</h2>
<p>Photo Mechanic is stronger when the job includes ingest automation, detailed metadata, keywording and delivery. Flipic Lens is stronger when you want to open a folder quickly—even 50,000–170,000 photos on an exFAT external drive—and judge one frame at a time without a catalog. Starting in 1.0.83–1.0.86, Flipic Lens also adds per-format selective RAW/JPG export (pick CR3, ARW or JPG individually with optional <code>.xmp</code> sidecars), a live batch export progress bar with Cancel, Workbench file-type and date-range (<kbd>⇧D</kbd>) filters, 6–9 color tags including the numeric keypad, chronological <kbd>⌘Z</kbd> Undo / <kbd>⇧⌘Z</kbd> Redo, and an optional setting to stop repeated star keys from clearing a rating. It shows the IPTC headline and caption stored in a file and can translate the caption, but it does not edit metadata. Flipic Lens is Mac-only, MIT-licensed and about {SIZE}; it needs macOS 12 or later.</p>
<p>Photo Mechanic is not the only heavier option, and Flipic Lens is not trying to replace it. If you already use Photo Mechanic for card ingest, IPTC stationery and FTP delivery, keep it. Use Flipic Lens when you want a fast, free, catalog-free cull on Mac—see our deeper comparisons for <a href="/en/guides/cull-large-photo-folders-exfat-mac/">100,000+ photos on exFAT drives</a> and <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">multi-camera RAW+JPG selective export</a>.</p>
<h2>Can you use both?</h2>
<p>Yes. You can keep a full workflow app for ingest and metadata, then open the folder in a lighter viewer for a quick pass. Flipic Lens does not import, copy or catalog your files, and opening a folder does not move anything. Unless you rotate or crop a photo, the only photo data it writes is the rating you set, as standard XMP; marks are stored as Finder tags. Other apps can read the ratings. If you later decide you need the wider workflow, you can go back without a migration.</p>
<p>For the broader field, see <a href="/en/guides/open-source-image-viewers-mac/">open-source image viewers for Mac</a>. For a culling routine that starts with rejects, see <a href="/en/guides/cull-photos-on-mac/">how to cull hundreds of event photos on a Mac</a>. The full comparison is at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Is Flipic Lens a drop-in replacement for Photo Mechanic?',
           'No. Photo Mechanic covers ingest, metadata, keywording and delivery; Flipic Lens is a smaller viewer for paging, focus, ratings, marks and culling. If you need the full workflow, keep Photo Mechanic.'),
          ('Is Flipic Lens free?',
           'Yes, free and open source (MIT). An optional paid Pro adds batch tools; viewing, ratings, marks, side-by-side comparison and Cleanup Mode are free.'),
          ('Does Flipic Lens import or catalog photos?',
           'No. It reads the folder you open and does not build a library or copy the files.'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-07")

guide("en", "/en/guides/view-raw-files-mac/", "How to Open RAW Files on Mac (CR3, NEF, ARW and DNG)",
      "View RAW files on Mac",
      "View a folder of camera RAW files on a Mac with the arrow keys, check focus at 100%, rate with 1–5 and handle same-name RAW+JPG pairs in one place.",
      "Open a folder of RAW files, page with the arrows and check focus",
      f"""<p>In Finder, right-click a RAW photo and choose <strong>Open With › Flipic Lens</strong>. Press <kbd>→</kbd> to see the next photo in the folder. You can view Canon CR3 and CR2, Sony ARW, Nikon NEF, Fujifilm RAF and DNG files without importing a catalog. Preview availability depends on the camera file and its embedded preview.</p>
<h2>Quick Look or a folder viewer</h2>
<p>Quick Look is a quick way to glance at a few files: select them in Finder, press <kbd>Space</kbd>, and use the arrow keys to browse the selection. It is useful when you already know which files you want. The limit is that you are browsing a selection, not the whole folder.</p>
<p>A folder viewer fits when you want to start at one photo and keep going. Flipic Lens reads the folder as it is, so the next photo is whatever comes next in the folder, not the next item you happened to select (the Preview and Quick Look routes are in <a href="/en/guides/mac-preview-next-image/">how to go to the next photo on a Mac</a>). You can sort by name, date taken, date modified or file size.</p>
<h2>Check focus before you rate</h2>
<p>Point at the eyes or another detail and hold <kbd>0</kbd> to zoom to 100% there. Let go to fit the photo. Press <kbd>I</kbd> for the camera, lens, shutter speed, aperture, ISO and date taken. When two frames look close, press <kbd>C</kbd> to compare two side by side, or <kbd>⇧C</kbd> for four.</p>
<p>If you shoot bursts, comparing two frames saves going back and forth between them and trying to remember the last. The compare view keeps the same zoom and position, which is exactly what you need for eyes and expressions.</p>
<p>Then rate with <kbd>1</kbd> to <kbd>5</kbd> and mark keepers with <kbd>P</kbd>. Ratings are written as standard XMP: into the file for JPEG, HEIC and TIFF, and into a same-name <code>.xmp</code> sidecar for proprietary RAW. The RAW file itself is not changed.</p>
<figure>{shot('zoom.webp', 'Flipic Lens zooming to 100% at the pointer to check focus')}<figcaption>Hold 0 to check focus; let go to fit.</figcaption></figure>
<h2>A simple RAW routine</h2>
<ol><li>Copy the card to a folder. Do not rename anything yet.</li><li>Open the folder in <a href="/en/">Flipic Lens</a> and page from the first frame, pressing <kbd>0</kbd> on anything that looks soft.</li><li>Rate the keepers with <kbd>1</kbd> to <kbd>5</kbd>, mark the ones you want to edit with <kbd>P</kbd>, then deal with the rejects.</li></ol>
<h2>RAW and JPG with the same name</h2>
<p>The free viewer lists a same-name RAW and JPG separately. Ratings apply to the pair. Pro can show one thumbnail for the pair and <kbd>V</kbd> switches versions.</p>
<h2>How to export only the RAW files you rated</h2>
<p>For one original, right-click the photo and choose <strong>Copy to Folder</strong>. Flipic keeps the file unchanged and adds a number only if the name is taken. To change format or quality, choose <strong>Export As</strong>.</p>
<p>For a batch, filter by stars and press <kbd>⇧⌘E</kbd> for <strong>Export to Folder</strong>. Set <strong>Export scope</strong> to <strong>Current filter results</strong> and choose <strong>Copy</strong>. Under <strong>File types</strong>, choose <strong>RAW only</strong>, select the extensions you need and leave <strong>Include .xmp</strong> checked to include sidecars. A photo with no matching RAW is skipped. Choose <strong>JPG only</strong> to send existing JPEGs. For more details see <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">selective RAW and JPG export</a>.</p>
<p>To review a burst, see <a href="/en/guides/compare-photos-side-by-side-mac/">how to compare photos side by side</a>. To change the default app for one RAW format, select one file in Finder, press <kbd>⌘I</kbd>, choose Flipic Lens under Open with, then click Change All.</p>
<p>If you are choosing a viewer, the wider list is in <a href="/en/guides/open-source-image-viewers-mac/">open-source image viewers for Mac</a>. If you are culling a whole shoot, the event workflow is in <a href="/en/guides/cull-photos-on-mac/">how to cull hundreds of event photos on a Mac</a>.</p>""",
      faq=[
          ('Does viewing a RAW change the file?',
           'No. Viewing only reads it. Ratings on proprietary RAW go into a same-name .xmp sidecar; the RAW itself is not changed.'),
          ('Can I see RAW and JPG as one photo?',
           'The free version shows them as two but treats them as a pair when rating, deleting, moving and exporting. Pro can merge the pair and switch with V.'),
          ('Which RAW formats does Flipic Lens open?',
           'Common camera RAW including ARW, CR2, CR3, NEF, RAF and DNG. Other formats macOS can decode generally open too.'),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-07")

guide("en", "/en/guides/compare-photos-side-by-side-mac/", "How to compare similar photos side by side on Mac",
      "Compare photos side by side",
      "Compare two or four similar shots side by side on a Mac, with zoom and pan synced, to check focus and expressions before you pick a keeper.",
      "Two or four frames at once, with zoom and pan synced",
      f"""{shot("compare-focus-en.webp", "Two frames of the same swan side by side in Flipic Lens, zoomed to the same spot: the left one is sharp, the right one is out of focus", 1600, 1075, eager=True)}
<p>To compare photos side by side on a Mac, press <kbd>C</kbd> in <a href="/en/">Flipic Lens</a>: two frames sit next to each other at the same zoom, so the one that missed focus is obvious, like the right-hand frame above.</p>
<p>Open the folder in Flipic Lens, find the first frame you want to compare and press <kbd>C</kbd>. That puts two photos side by side. Press <kbd>⇧C</kbd> to compare four at once. Zooming and dragging move every pane together by default, so you are looking at the same spot in each frame.</p>
<h2>Two or four?</h2>
<p>Two works well when you are deciding between the last two frames of a burst: one may have the sharper eye, the other a stronger expression. Four is useful earlier, when you have a short run of similar shots and want to see the whole run before narrowing down.</p>
<p>A useful habit is to compare first, then rate. If you rate one frame before looking at its neighbour, you may keep the first one out of habit rather than because you compared it.</p>
<p>The compare view is for judging, not for editing. It does not merge files or create a new copy. You are still looking at the originals in the folder, and you can rate or delete from the same window.</p>
<h2>How to check focus across frames</h2>
<p>Press <kbd>0</kbd> to zoom to 100% at the pointer. Because the panes stay in sync, the same area stays in view when you move between them. If one pane needs a small adjustment without moving the others, hold <kbd>⌥</kbd> while you drag it. Press <kbd>⇧L</kbd> to turn syncing off, and press it again to turn it back on.</p>
<p>Use <kbd>←</kbd> <kbd>→</kbd> to move through the folder and load another pair or set. When you have a keeper, press <kbd>1</kbd> to <kbd>5</kbd> to rate it or <kbd>P</kbd> to mark it. Press <kbd>⌘⌫</kbd> to move a reject to the Trash.</p>
<h2>A simple compare routine</h2>
<ol><li>Open the folder and find the first frame of a short run.</li><li>Press <kbd>C</kbd> for two or <kbd>⇧C</kbd> for four, then press <kbd>0</kbd> to check the eyes.</li><li>Rate the keeper, page on with <kbd>→</kbd>, and repeat for the next run.</li></ol>
<h2>When side by side helps most</h2>
<p>It helps with bursts where the difference is a blink, a slight turn of the head, or focus that lands on the ear instead of the eye. Looking at one photo at a time makes those differences hard to hold in memory; two panes at the same zoom make them easier to see.</p>
<p>It also helps with a sequence of group photos, where you want the frame where everyone looks awake and nobody is half-turned. Four panes are enough for most short sequences; longer runs are easier to handle by paging and rating first.</p>
<p>Side-by-side comparison is free, along with viewing, ratings, marks, filtering, export and Cleanup Mode. If you want the culling routine around it, see <a href="/en/guides/cull-photos-on-mac/">how to cull hundreds of event photos on a Mac</a>. For the RAW workflow, see <a href="/en/guides/view-raw-files-mac/">how to quickly view RAW files on a Mac</a>, and for the wider field, see <a href="/en/guides/open-source-image-viewers-mac/">open-source image viewers for Mac</a>.</p>""",
      faq=[
          ('Is side-by-side comparison free?',
           'Yes, along with viewing, ratings, marks, filtering, export and Cleanup Mode.'),
          ('Can I compare more than two photos?',
           'Press C for two photos or Shift-C for four.'),
          ('Why did only one pane move?',
           'Hold Option (⌥) to nudge one pane on its own; Shift-L turns syncing off and on.'),
      ], title_suffix=False, updated="2026-11-18", published="2026-11-07")



guide("en", "/en/guides/adobe-bridge-alternative-mac/", "Adobe Bridge vs Flipic Lens: which one for culling?",
      "Bridge vs Flipic Lens",
      "Adobe Bridge is a free asset browser with deep metadata and batch tools. Flipic Lens is a small Mac culler that opens a folder and pages with the arrow keys.",
      "Bridge for metadata and batch work, Flipic Lens for a quick folder cull",
      f"""<p>Choose Adobe Bridge if you want a free asset browser with deep metadata editing, keywords, collections and batch tools inside the Adobe ecosystem. Choose <a href="/en/">Flipic Lens</a> if you want to open a folder, page through photos with the arrow keys, check focus and rate them without a catalog. You can use both: Bridge for metadata and batch work, Flipic Lens for a quick culling pass.</p>
<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Price model</td><td>Free</td><td>Free; optional one-time Pro</td></tr><tr><td>Import or library</td><td>Folder browser; optional Photo Downloader; no catalog required</td><td>No import, no catalog; reads the folder</td></tr><tr><td>RAW</td><td>Opens RAW in Adobe Camera Raw from Bridge</td><td>Opens camera RAW; 0 zooms to 100% at the pointer</td></tr><tr><td>Star ratings</td><td>Star ratings in XMP metadata</td><td>1 to 5 stars as standard XMP; RAW uses a same-name .xmp sidecar</td></tr><tr><td>Side-by-side compare</td><td>Grid and preview; synced two-up not listed on its site</td><td>C for two, Shift-C for four, zoom synced</td></tr><tr><td>Closed eyes / blur / bursts</td><td>Not listed on its official site</td><td>Yes: Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac</td></tr><tr><td>Platform</td><td>macOS and Windows</td><td>macOS 12 or later</td></tr><tr><td>Open source</td><td>No</td><td>Yes, MIT</td></tr></tbody></table>
<h2>Where Adobe Bridge is stronger</h2>
<ul><li><strong>Metadata and asset management.</strong> Bridge edits metadata, adds keywords, labels and ratings, and finds files with filters, collections and metadata search.</li><li><strong>Adobe Camera Raw.</strong> Bridge opens RAW files in Camera Raw and sits next to Photoshop and the rest of Creative Cloud.</li><li><strong>Batch work.</strong> Batch rename and batch export, plus PDF contact sheets and publishing to Adobe Stock or Portfolio.</li></ul>
<h2>Where Flipic Lens fits</h2>
<ul><li><strong>No import step.</strong> Open the folder, double-click a photo and press the arrow keys. There is no catalog to create or maintain.</li><li><strong>Focus and comparison.</strong> Press 0 to zoom to 100% at the pointer; press C for two photos or Shift-C for four, with zoom and pan synced.</li><li><strong>Ratings and marks in the file.</strong> 1 to 5 stars are written as standard XMP, with a same-name .xmp sidecar for proprietary RAW. P marks are Finder tags.</li></ul>
<p><strong>Cleanup Mode.</strong> Free on-device grouping of similar bursts, duplicates, closed eyes and blurry shots. Nothing is deleted until you choose Move to Trash.<br><strong>Small, local &amp; large-drive ready.</strong> About {SIZE}, MIT-licensed on Mac; opens 50,000-photo exFAT folders in under a second and 170,000-photo Workbench folders in ~2 s, with per-format RAW/JPG selective export, live export progress + Cancel, and chronological <kbd>⌘Z</kbd> Undo / <kbd>⇧⌘Z</kbd> Redo. Pro is a one-time purchase with a 7-day trial adding the Workbench project grid and file-type filters.</p>
<h2>Using them together</h2>
<p>Use Bridge when the job is metadata, keywords, Adobe Camera Raw or batch delivery. Use Flipic Lens when you want to open the same folder—especially on a large external drive—and cull without importing. Flipic Lens writes standard XMP ratings and color labels, and re-reads stars edited in Bridge automatically. See also <a href="/en/guides/cull-large-photo-folders-exfat-mac/">100,000+ photos on exFAT drives compared</a> and <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">multi-camera RAW+JPG selective export</a>.</p>
<p>See the full comparison at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Is Adobe Bridge free?',
           'Yes. Adobe offers Bridge as a free download, separate from the paid Creative Cloud apps.'),
          ('Do I need Photoshop to use Bridge?',
           'No. Bridge is a standalone file browser and asset manager; it integrates with Adobe apps when you use them.'),
          ('Can both Bridge and Flipic Lens rate photos?',
           'Yes. Both can apply star ratings and color labels; Flipic Lens writes standard XMP and automatically picks up star changes made in Bridge.'),
          ('Which should I use for culling?',
           'Use Bridge if metadata, keywords and Adobe batch work are part of the same pass. Use Flipic Lens if you want a fast folder view, arrow-key paging, exFAT external-drive speed and a first cull without a catalog.'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("en", "/en/guides/fastrawviewer-alternative-mac/", "FastRawViewer vs Flipic Lens: which RAW tool fits?",
      "FastRawViewer vs Flipic Lens",
      "FastRawViewer reads RAW data for histograms, exposure and focus peaking. Flipic Lens is a free folder viewer for paging, ratings and culling.",
      "RAW-data checks in FastRawViewer, quick culling in Flipic Lens",
      f"""<p>Choose FastRawViewer if you need to judge the sensor-level RAW data before demosaic: a true RAW histogram, raw highlight headroom, Shadow Boost and exposure compensation checks. Choose <a href="/en/">Flipic Lens</a> if you want a free, lighter Mac folder culler with display-referred histogram (<kbd>H</kbd>), clipping (<kbd>J</kbd>), focus peaking (<kbd>K</kbd>), camera AF point (<kbd>A</kbd>), synced side-by-side compare, XMP ratings &amp; color labels, Cleanup Mode and external drive SSD caching. They can sit in the same workflow: FastRawViewer for raw-headroom checks, Flipic Lens for the broader selection.</p>
<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Price model</td><td>Paid license</td><td>Free; optional one-time Pro</td></tr><tr><td>Import or library</td><td>No catalog; browse folders directly</td><td>No import, no catalog; reads the folder</td></tr><tr><td>RAW &amp; inspection</td><td>Decodes sensor RAW data; true RAW histogram, Shadow Boost, per-channel view, focus peaking</td><td>Opens camera RAW; 0 zooms to 100%; display RGB histogram (H), clipping (J), focus peaking (K), camera AF point (A)</td></tr><tr><td>Ratings &amp; labels</td><td>Ratings and labels in XMP sidecars</td><td>1–5 stars &amp; color labels as standard XMP; RAW uses same-name .xmp sidecars</td></tr><tr><td>Side-by-side compare</td><td>Grid and single-file view; synced two-up not listed on its site</td><td>C for two, Shift-C for four, zoom synced</td></tr><tr><td>Closed eyes / blur / bursts</td><td>Not listed on its official site</td><td>Yes: Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac</td></tr><tr><td>Platform</td><td>macOS and Windows</td><td>macOS 12 or later</td></tr><tr><td>Open source</td><td>No</td><td>Yes, MIT</td></tr></tbody></table>
<h2>Where FastRawViewer is stronger</h2>
<ul><li><strong>Sensor-level RAW data, not an embedded preview.</strong> It renders the RAW directly and computes a true RAW-data histogram and statistics before tone mapping.</li><li><strong>Exposure recovery tools.</strong> Shadow Boost, per-channel view and exposure compensation help you judge how many stops a RAW converter can still pull back.</li><li><strong>Cross-platform RAW+JPEG workflow.</strong> Runs on both macOS and Windows without a catalog.</li></ul>
<h2>Where Flipic Lens fits</h2>
<ul><li><strong>Simple paging &amp; everyday inspection.</strong> Double-click one photo and use the arrow keys; press <kbd>H</kbd> for RGB histogram, <kbd>J</kbd> for clipping, <kbd>K</kbd> for focus peaking, <kbd>A</kbd> for camera AF point, and <kbd>0</kbd> to zoom to 100% at the pointer.</li><li><strong>Synced comparison &amp; external drive cache.</strong> C and Shift-C compare two or four frames with synced zoom and pan; external hard drive previews cache to your Mac’s internal SSD.</li><li><strong>Ratings &amp; color labels in standard XMP.</strong> 1 to 5 stars and color labels write standard XMP (sidecar for proprietary RAW); P marks are Finder tags.</li></ul>
<p><strong>Cleanup Mode.</strong> Free on-device grouping of bursts, duplicates, closed eyes and blur, with you deciding what to delete.<br><strong>Small, local &amp; multi-camera ready.</strong> About {SIZE}, MIT-licensed on Mac; includes selective per-format RAW/JPG export (CR3, ARW, JPG + optional <code>.xmp</code>), live export progress bar with Cancel, 6–9 numpad color labels, chronological <kbd>⌘Z</kbd> Undo / <kbd>⇧⌘Z</kbd> Redo, and 50,000-photo exFAT speed (&lt;1 s). Pro is a one-time purchase with a 7-day trial adding the Workbench grid, file-type filters, custom .cube 3D LUTs and client filename list matching.</p>
<h2>Using them together</h2>
<p>Open a shoot in FastRawViewer when you need a true pre-demosaic RAW histogram to check whether clipped highlights can still be recovered. Use Flipic Lens for the broader culling pass: page, check focus, rate, color-label, filter by camera RAW format and export keepers with a progress bar. See <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">multi-camera RAW+JPG culling &amp; selective export compared</a>.</p>
<p>See the full comparison at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Is FastRawViewer free?',
           'No. It is a paid license with a fully functional 30-day trial; check LibRaw for current licensing.'),
          ('How is Flipic Lens’s histogram different from FastRawViewer’s?',
           'FastRawViewer computes a sensor-level RAW-data histogram before tone mapping so you can judge true highlight recovery headroom. Flipic Lens computes a fast display-referred RGB & luma histogram (H) plus clipping zebras (J), focus peaking (K) and camera AF point (A) on the rendered image.'),
          ('Can I use FastRawViewer and Flipic Lens together?',
           'Yes. Use FastRawViewer for RAW-data exposure checks and Flipic Lens for paging, ratings, marks, selective RAW/JPG export and Cleanup Mode.'),
          ('Do both write XMP ratings and labels?',
           'Yes. Both write standard XMP ratings and color labels, using same-name .xmp sidecars for proprietary RAW.'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("en", "/en/guides/xnview-mp-alternative-mac/", "XnView MP vs Flipic Lens: which viewer fits?",
      "XnView MP vs Flipic Lens",
      "XnView MP brings a long format list, batch tools and an optional catalog on Mac, Windows and Linux. Flipic Lens is a Mac culler for folders and XMP ratings.",
      "XnView MP for formats and batch, Flipic Lens for a quick cull",
      f"""<p>Choose XnView MP if you need a cross-platform viewer and organizer with a very long format list, batch conversion, rename tools and an optional catalog. Choose <a href="/en/">Flipic Lens</a> if you mainly want to open a folder, page with the arrow keys, check focus and rate a shoot without a catalog. You can keep XnView MP for conversion and organizing, and use Flipic Lens for the first cull.</p>
<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Price model</td><td>Free for private, educational, public and non-profit use; paid license for commercial use</td><td>Free; optional one-time Pro</td></tr><tr><td>Import or library</td><td>Folder browser; optional catalog</td><td>No import, no catalog; reads the folder</td></tr><tr><td>RAW</td><td>Views camera RAW; not a RAW development module</td><td>Opens camera RAW; 0 zooms to 100% at the pointer</td></tr><tr><td>Star ratings</td><td>XMP sidecars, ratings exchanged with Lightroom and Bridge</td><td>1 to 5 stars as standard XMP; RAW uses a same-name .xmp sidecar</td></tr><tr><td>Side-by-side compare</td><td>Image Compare up to 4 images</td><td>C for two, Shift-C for four, zoom synced</td></tr><tr><td>Closed eyes / blur / bursts</td><td>Not listed on its official site</td><td>Yes: Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac</td></tr><tr><td>Platform</td><td>macOS, Windows and Linux</td><td>macOS 12 or later</td></tr><tr><td>Open source</td><td>No</td><td>Yes, MIT</td></tr></tbody></table>
<h2>Where XnView MP is stronger</h2>
<ul><li><strong>Format breadth.</strong> It opens a long list of image and camera RAW formats, plus PDF, DICOM and more.</li><li><strong>Batch tools.</strong> Batch convert, batch rename and a batch processing module shared with XnConvert.</li><li><strong>Cross-platform and catalog.</strong> macOS, Windows and Linux, with an optional SQLite catalog for searching ratings, labels, keywords and metadata.</li></ul>
<p><strong>Image Compare.</strong> Compare up to four images in one view.</p>
<h2>Where Flipic Lens fits</h2>
<ul><li><strong>No catalog to manage.</strong> Open the folder and start paging; no import and no library.</li><li><strong>Focus and comparison.</strong> 0 zooms to 100% at the pointer; C and Shift-C compare two or four photos with synced zoom and pan.</li><li><strong>Ratings in standard XMP.</strong> 1 to 5 stars, with a same-name .xmp sidecar for proprietary RAW; P marks are Finder tags.</li></ul>
<p><strong>Cleanup Mode.</strong> Free on-device grouping of similar bursts, duplicates, closed eyes and blur, with you deciding what goes.<br><strong>Small, free and local.</strong> About {SIZE}, MIT-licensed on Mac. Pro is a one-time purchase with a 7-day trial and adds the Workbench grid.</p>
<h2>Using them together</h2>
<p>Use XnView MP for format conversion, batch rename, catalog searches and cross-platform work. Use Flipic Lens when you want to sit in one folder and cull. Both can write XMP ratings, so choose one app for the rating pass if you want to keep the sidecars simple.</p>
<p>See the full comparison at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Is XnView MP free?',
           'It is free for private, educational, public and non-profit use. Commercial use in a company requires a paid license.'),
          ('Does XnView MP open more formats than Flipic Lens?',
           'Yes. XnView MP has a very broad format list, including PDF, DICOM and many camera RAW formats.'),
          ('Do I need the XnView catalog?',
           'No. You can browse folders without it; the catalog is optional and adds search across a large collection.'),
          ('Can I use XnView MP and Flipic Lens together?',
           'Yes. Use XnView MP for conversion and organizing, and Flipic Lens for a quick folder cull.'),
      ], title_suffix=False, updated="2026-11-08", published="2026-11-08")

guide("en", "/en/guides/apolloone-alternative/", "ApolloOne vs Flipic Lens: two Mac photo viewers",
      "ApolloOne vs Flipic Lens",
      "ApolloOne offers metadata editing, stacks, split view, HDR and quick edits without importing. Flipic Lens is a free, open-source Mac culler with Cleanup Mode.",
      "ApolloOne for metadata and edits, Flipic Lens for the first cull",
      f"""<p>Choose ApolloOne if you want a Mac-native viewer with full metadata editing, IPTC keywords, split-view comparison, stacks, HDR and quick edits, all without importing. Choose <a href="/en/">Flipic Lens</a> if you want a smaller, free, open-source app focused on paging, focus checks, ratings and Cleanup Mode. You can use ApolloOne for metadata and edits, and Flipic Lens for the first cull.</p>
<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Price model</td><td>Free edition; paid Max Edition with subscription or perpetual license</td><td>Free; optional one-time Pro</td></tr><tr><td>Import or library</td><td>No import; reads folders</td><td>No import, no catalog; reads the folder</td></tr><tr><td>RAW</td><td>RawBridge engine; RAW, HEIF, TIFF and more</td><td>Opens camera RAW; 0 zooms to 100% at the pointer</td></tr><tr><td>Star ratings</td><td>Star ratings, color labels and Finder tags written as XMP</td><td>1 to 5 stars as standard XMP; RAW uses a same-name .xmp sidecar</td></tr><tr><td>Side-by-side compare</td><td>Split-view comparison</td><td>C for two, Shift-C for four, zoom synced</td></tr><tr><td>Closed eyes / blur / bursts</td><td>Auto-Stack and Focus Score; closed-eye detection not listed on its site</td><td>Yes: Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac</td></tr><tr><td>Platform</td><td>macOS</td><td>macOS 12 or later</td></tr><tr><td>Open source</td><td>No</td><td>Yes, MIT</td></tr></tbody></table>
<h2>Where ApolloOne is stronger</h2>
<ul><li><strong>Metadata and keywords.</strong> Full EXIF and IPTC editing, hierarchical keywords and code replacements written as XMP.</li><li><strong>More viewing tools.</strong> Tabs and windows, split-view comparison, HDR display and export, video playback and non-destructive Quick Edit.</li><li><strong>Burst organization.</strong> Stacks and Auto-Stack collapse a burst into one thumbnail, while Focus Score helps compare sharpness.</li></ul>
<p><strong>Batch work.</strong> Batch rename and conversion are built in.</p>
<h2>Where Flipic Lens fits</h2>
<ul><li><strong>Simple and open source.</strong> About {SIZE}, MIT-licensed on Mac with no import and no catalog.</li><li><strong>Culling without setup.</strong> Double-click a photo, arrow through the folder, press 0 to check focus, C or Shift-C to compare, 1 to 5 to rate and P to mark.</li><li><strong>Ratings and marks in standard places.</strong> Stars are standard XMP with a same-name .xmp sidecar for proprietary RAW; P marks are Finder tags.</li></ul>
<p><strong>Cleanup Mode.</strong> Free on-device grouping of bursts, duplicates, closed eyes and blur, with you deciding what to delete.<br><strong>Pro when needed.</strong> The Workbench adds a project grid, zoom to the eyes, content and text search, and more, as a one-time purchase with a 7-day trial.</p>
<h2>Using them together</h2>
<p>Use ApolloOne when you need IPTC editing, keywords, HDR or a quick non-destructive edit. Use Flipic Lens when the job is to open a folder and make a first selection. Flipic Lens shows the IPTC caption stored in a file and can crop and straighten, but it does not edit metadata or adjust color. Both write ratings as XMP, so decide which app owns the rating pass if keeping sidecars tidy matters to you.</p>
<p>See the full comparison at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Is ApolloOne free?',
           'There is a free edition. The Max Edition is a paid upgrade with a 14-day trial; subscriptions and perpetual licenses are offered.'),
          ('Does ApolloOne import photos?',
           'No. Its own description says it works without importing a single file.'),
          ('Which app finds closed eyes?',
           "Flipic Lens's Cleanup Mode groups closed eyes, blur, bursts and duplicates on your Mac. ApolloOne documents stacks and Focus Score, not closed-eye detection."),
          ('Can I use both?',
           'Yes. ApolloOne for metadata, HDR and quick edits; Flipic Lens for a quick, catalog-free cull.'),
      ], title_suffix=False, updated="2026-11-14", published="2026-11-08")

guide("en", "/en/guides/cull-before-lightroom/", "Cull before Lightroom: why add another app?",
      "Cull before Lightroom",
      "Already use Lightroom Classic? A first cull in Flipic Lens avoids importing rejects, keeps ratings in XMP and sends only the keepers into the catalog.",
      "Skip the import of rejects; rate first, import keepers",
      f"""<p>If you already use Lightroom Classic, you can import everything and cull there. But import builds a catalog record for every photo, including the ones you will reject. Culling first in <a href="/en/">Flipic Lens</a> lets you open the folder, rate and mark, then import only the keepers. Lightroom Classic also has Assisted Culling, which sorts photos by eye and subject sharpness, open eyes and exposure; it is a good option if you are happy to cull inside the catalog. Use Flipic Lens for the first pass when you would rather not catalog the rejects, and Lightroom Classic for editing and the catalog.</p>
<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Price model</td><td>Subscription</td><td>Free; optional one-time Pro</td></tr><tr><td>Import or library</td><td>Requires import into a catalog</td><td>No import, no catalog; reads the folder</td></tr><tr><td>RAW</td><td>RAW processing through Camera Raw</td><td>Opens camera RAW; 0 zooms to 100% at the pointer</td></tr><tr><td>Star ratings</td><td>Catalog metadata, written to XMP or sidecars</td><td>1 to 5 stars as standard XMP; RAW uses a same-name .xmp sidecar</td></tr><tr><td>Side-by-side compare</td><td>Compare view for two; Survey view for more</td><td>C for two, Shift-C for four, zoom synced</td></tr><tr><td>Closed eyes / blur / bursts</td><td>Assisted Culling scores subject and eye sharpness, eyes open and exposure, in the Library module and the Import window (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Yes: Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac</td></tr><tr><td>Platform</td><td>macOS and Windows</td><td>macOS 12 or later</td></tr><tr><td>Open source</td><td>No</td><td>Yes, MIT</td></tr></tbody></table>
<h2>Where Lightroom Classic is stronger</h2>
<ul><li><strong>Editing and RAW processing.</strong> Develop controls, local adjustments, presets, masks and the rest of the Lightroom toolset.</li><li><strong>The catalog.</strong> Collections, keywords, smart collections, history and search across a long-term library.</li><li><strong>Output.</strong> Prints, books, slideshows, web galleries and export presets.</li></ul>
<p><strong>Compare and survey.</strong> Compare view for two photos and Survey view for a larger set.</p>
<h2>Where Flipic Lens fits before Lightroom</h2>
<ul><li><strong>No import for the rejects.</strong> Open the folder and page with the arrow keys; there is no catalog entry to remove later.</li><li><strong>Focus and compare.</strong> 0 zooms to 100% at the pointer; C and Shift-C compare two or four frames with synced zoom and pan.</li><li><strong>Ratings that Lightroom can read.</strong> 1 to 5 stars are standard XMP, with a same-name .xmp sidecar for proprietary RAW. Lightroom Classic reads XMP metadata and sidecars.</li></ul>
<p><strong>Cleanup Mode &amp; large-drive speed.</strong> Free on-device grouping of bursts, duplicates, closed eyes and blur (very large folders ask before scanning so you can inspect just the filtered subset); opens 50,000-photo exFAT folders in under a second and 170,000-photo Workbench folders in ~2 s.<br><strong>Pro if you need a project grid.</strong> The Workbench adds a per-shoot grid, file-type + rating filters, remembered star counts (auto-refreshing changes made in Lightroom), per-format RAW/JPG selective export, and 6–9 color labels, as a one-time purchase with a 7-day trial.</p>
<h2>A simple cull-first flow</h2>
<p>Copy the card to a folder (internal or external exFAT drive). Open it in Flipic Lens, filter by date range (<kbd>⇧D</kbd>) or camera format if needed, check focus, rate (with chronological <kbd>⌘Z</kbd> Undo and optional repeat-key protection), and color-label. Export just the keepers—RAW only, JPG only or both with <code>.xmp</code>—with a live progress bar, then import only those keepers into Lightroom Classic. See also <a href="/en/guides/cull-large-photo-folders-exfat-mac/">100,000+ photos on exFAT drives compared</a> and <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">multi-camera RAW+JPG selective export</a>.</p>
<p>See the full comparison at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ('Do I have to import every photo into Lightroom before culling?',
           'No. You can cull in Flipic Lens first—even on a 100,000-photo exFAT drive—and export or import only the keepers into Lightroom Classic.'),
          ('Will Lightroom Classic read Flipic Lens ratings?',
           'Yes. Flipic Lens writes star ratings and color labels as standard XMP, and Lightroom Classic reads XMP metadata and same-name sidecar files. Re-rating in Lightroom is also picked up automatically by Flipic Lens.'),
          ('Does this work for JPEG and HEIC too?',
           'Yes. Flipic Lens writes ratings into JPEG, HEIC and TIFF metadata, and uses a sidecar for proprietary RAW.'),
          ('Can I still edit the keepers in Lightroom?',
           'Yes. Import the keepers, or set Lightroom as the editor in Flipic Lens and press Cmd-E on the current photo.'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("zh", "/guides/adobe-bridge-mac/", "Bridge 和 Flipic Lens 怎么选",
      "Bridge 和 Flipic Lens 怎么选",
      "Adobe Bridge 是免费的素材浏览器，元数据和批处理很完整；Flipic Lens 是不用导入、打开文件夹就用方向键翻的 Mac 挑片工具。这篇写清各自适合谁。",
      "Bridge 管元数据和批处理，Flipic Lens 做第一轮挑片",
      f"""<p>选 Bridge，如果你要的是免费的素材浏览器、完整的元数据和关键词、收藏夹和批处理，而且工作流在 Adobe 里。选 Flipic Lens，如果你想打开文件夹就用方向键翻、看焦点、打星，不建图库。两个可以一起用：Bridge 管元数据和批量，Flipic Lens 做第一轮挑片。</p>
<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>价格模式</td><td>免费</td><td>免费；可选一次买断的 Pro</td></tr><tr><td>要不要导入或建库</td><td>文件夹浏览；可选 Photo Downloader；不需要建库</td><td>不导入、不建库，直接读文件夹</td></tr><tr><td>看 RAW</td><td>从 Bridge 用 Adobe Camera Raw 打开</td><td>直接打开相机 RAW；按 0 看 100% 焦点</td></tr><tr><td>星级存在哪</td><td>星级写进 XMP 元数据</td><td>1 到 5 星写标准 XMP；RAW 写同名 .xmp</td></tr><tr><td>并排比较</td><td>网格和预览；官网未列出同步对比</td><td>C 两张、⇧C 四张，缩放同步</td></tr><tr><td>闭眼 / 模糊 / 连拍</td><td>官网未列出</td><td>有：清理模式在本机分连拍、重复、闭眼、模糊</td></tr><tr><td>平台</td><td>macOS 和 Windows</td><td>macOS 12 或更新</td></tr><tr><td>开源</td><td>否</td><td>是，MIT</td></tr></tbody></table>
<h2>Bridge 更强的地方</h2>
<ul><li><strong>元数据和素材管理。</strong> 改元数据、加关键词、标签和星级，用筛选、收藏夹和元数据搜索找文件。</li><li><strong>Adobe Camera Raw。</strong> 从 Bridge 把 RAW 交给 Camera Raw，和 Photoshop、Creative Cloud 连在一起。</li><li><strong>批处理。</strong> 批量重命名、批量导出、PDF 联系表，也能发 Adobe Stock 或 Portfolio。</li></ul>
<h2>Flipic Lens 更适合的地方</h2>
<ul><li><strong>不用导入。</strong> 打开文件夹，双击一张，方向键就翻；没有图库要建，也没有导入步骤。</li><li><strong>看焦点和并排比较。</strong> 按 0 在鼠标处放大到 100%；按 C 两张、⇧C 四张，缩放和拖动同步。</li><li><strong>星级和标记落在文件里。</strong> 1 到 5 星写标准 XMP，专有 RAW 写同名 .xmp；P 标记是访达标签。</li></ul>
<p><strong>清理模式与大盘提速。</strong> 免费，在本机分相似连拍、重复、闭眼和模糊（大文件夹先问再查）；exFAT 外接盘 5 万张不到 1 秒出图，17 万张工作台约 2 秒打开，并支持按格式勾选 RAW/JPG 导出、实时进度条取消与时间线 <kbd>⌘Z</kbd> 撤销。<br><strong>小、免费、不用账号。</strong> 约 {SIZE}，MIT 开源。Pro 一次买断，下载后可以先试用 7 天，工作台多项目宫格、文件类型筛选与记住星级计数。</p>
<h2>一起用</h2>
<p>要写关键词、改元数据、跑 Camera Raw 或做批量交付，用 Bridge。要在同一个文件夹（尤其是外接硬盘大文件夹）里先挑一遍，用 Flipic Lens。Flipic Lens 写的是标准 XMP 星级和颜色标签，在 Bridge 里改过的星级也会自动重新读取。延伸对比见 <a href="/guides/mac-large-photo-folder-exfat-compare/">Mac 外接硬盘十几万张照片挑片软件对比</a> 与 <a href="/guides/mac-raw-jpg-culling-export-compare/">多机位 RAW+JPG 挑片与分格式导出对比</a>。</p>
<p>完整对比见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ('Adobe Bridge 免费吗？',
           '免费。Adobe 提供 Bridge 的免费下载，和付费的 Creative Cloud 应用是分开的。'),
          ('用 Bridge 一定要装 Photoshop 吗？',
           '不用。Bridge 本身是独立的文件浏览器和素材管理工具，装了 Adobe 应用时会和它们配合。'),
          ('Bridge 和 Flipic Lens 都能打星吗？',
           '都能。Flipic Lens 把星级和颜色标签写成标准 XMP，且在 Bridge 里改过的星级重开后会自动同步。'),
          ('挑片用哪个？',
           '要同时改元数据、关键词、跑 Adobe 批处理，用 Bridge；想在外接盘或大文件夹里快速翻一遍、看焦点、打星并按格式导出，用 Flipic Lens。'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("zh", "/guides/photo-mechanic-mac/", "Photo Mechanic 的 Mac 替代",
      "Photo Mechanic 的 Mac 替代",
      "Photo Mechanic 是成熟的付费专业工具，强在拷卡、IPTC、关键词和交付；Flipic Lens 是不导入、用方向键翻页挑片的免费 Mac 软件。",
      "Photo Mechanic 管拷卡和交付，Flipic Lens 管快速挑片",
      f"""<p>Photo Mechanic 适合要把拷卡、浏览、挑片、IPTC、关键词和交付放在一条流程里的人；它成熟，覆盖的流程更长。Flipic Lens 适合只想打开一个文件夹，用方向键翻、看焦点、打星、标记的人。两个可以一起用，也可以只留一个。</p>
<table><thead><tr><th></th><th>Photo Mechanic</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>价格模式</td><td>付费；订阅或永久授权</td><td>免费；可选一次买断的 Pro</td></tr><tr><td>要不要导入或建库</td><td>按文件夹浏览；可选拷卡；Plus 版带图库</td><td>不导入、不建库，直接读文件夹</td></tr><tr><td>看 RAW</td><td>可以预览 RAW，再交给后期软件</td><td>直接打开相机 RAW；按 0 看 100% 焦点</td></tr><tr><td>星级存在哪</td><td>写在 XMP / IPTC 元数据里</td><td>1 到 5 星写标准 XMP；RAW 写同名 .xmp</td></tr><tr><td>并排比较</td><td>支持并排比较</td><td>C 两张、⇧C 四张，缩放同步</td></tr><tr><td>闭眼 / 模糊 / 连拍</td><td>官网未列出</td><td>有：清理模式在本机分连拍、重复、闭眼、模糊</td></tr><tr><td>平台</td><td>macOS 和 Windows</td><td>macOS 12 或更新</td></tr><tr><td>开源</td><td>否</td><td>是，MIT</td></tr></tbody></table>
<h2>Photo Mechanic 更强的地方</h2>
<ul><li><strong>拷卡和导入。</strong> 从多张卡拷照片，边拷边看缩略图，边挑边打标签。</li><li><strong>元数据和 IPTC。</strong> 标题、版权、关键词、Code Replacements，批量改元数据。</li><li><strong>完整的交付流程。</strong> 批量重命名、联系表、并排比较，直接发邮件或传到图库服务。</li></ul>
<p><strong>Plus 版的图库。</strong> 需要跨硬盘管理大量照片时，Plus 版多了图像数据库。</p>
<h2>Flipic Lens 更适合的地方</h2>
<ul><li><strong>打开就能挑。</strong> 不导入，不建图库，双击一张就按方向键翻。</li><li><strong>看焦点和比较。</strong> 按 0 在鼠标处放大到 100%；C 两张、⇧C 四张，缩放同步。</li><li><strong>星级和标记。</strong> 1 到 5 星写标准 XMP，专有 RAW 写同名 .xmp；P 标记存成访达标签。</li></ul>
<p><strong>清理模式与最新挑片能力（1.0.83–1.0.86）。</strong> 免费在本机分连拍、重复、闭眼和模糊；支持 exFAT 外接盘 5 万张不到 1 秒出图、工作台 17 万张约 2 秒打开、多机位按 CR3/ARW/JPG 格式勾选导出（可选带 <code>.xmp</code>）与实时进度条取消、<kbd>⇧D</kbd> 按日期范围筛选、6–9（含数字小键盘）标色、统一时间线 <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> 撤销重做以及可关闭的「同星级键防误清零」。<br><strong>小、免费、不用账号。</strong> 约 {SIZE}，MIT 开源。Pro 一次买断，带 7 天试用，工作台有项目宫格与文件类型筛选。</p>
<h2>一起用</h2>
<p>要拷卡、写 IPTC、批量改关键词、直接交付，用 Photo Mechanic。照片已经在硬盘上、只想先挑一遍并按格式导出给后期，就用 Flipic Lens。Flipic Lens 能显示文件里写的 IPTC 标题和说明，说明还能翻译，但它不编辑元数据。专题横评见 <a href="/guides/mac-large-photo-folder-exfat-compare/">外接硬盘十几万张照片对比</a> 与 <a href="/guides/mac-raw-jpg-culling-export-compare/">多机位 RAW+JPG 挑片导出对比</a>。</p>
<p>完整对比见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ('Photo Mechanic 有免费版吗？',
           '没有免费版，提供试用；授权可以订阅，也可以买永久授权，具体看 Camera Bits 官网。'),
          ('Photo Mechanic 能做的，Flipic Lens 都能做吗？',
           '不能。拷卡、写 IPTC、关键词、Code Replacements 和交付是 Photo Mechanic 的强项；Flipic Lens 专注打开文件夹、大盘极速翻页、看焦点、打星标色、按格式导出和清理这一段。'),
          ('两个都用会不会重复打星？',
           '可以只用一边打星。两边的评分都写 XMP，但固定一个软件负责评分，sidecar 更可控。'),
          ('只挑 RAW 用哪个？',
           '要拷卡和写 IPTC 用 Photo Mechanic；只想打开文件夹快速挑片并按 CR3/ARW/JPG 分格式导出，用 Flipic Lens。'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("zh", "/guides/xnview-mp-mac/", "XnView MP 和 Flipic Lens 怎么选",
      "XnView MP 和 Flipic Lens 怎么选",
      "XnView MP 强在格式多、批处理、可选图库和跨平台；Flipic Lens 强在不用导入、打开文件夹就用方向键挑片。如果你只需要挑片，Flipic Lens 可以只做后半段。",
      "XnView MP 管格式和批量，Flipic Lens 管挑片",
      f"""<p>XnView MP 适合需要超长格式列表、批量转换、批量重命名、可选图库和跨平台的人。Flipic Lens 适合只想在 Mac 上打开一个文件夹，用方向键翻、看焦点、打星、做第一轮清理的人。两个不冲突：XnView MP 管格式和批量，Flipic Lens 管挑片。</p>
<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>价格模式</td><td>个人、教育、公共和非营利免费；公司商用要付费授权</td><td>免费；可选一次买断的 Pro</td></tr><tr><td>要不要导入或建库</td><td>文件夹浏览；可选图库</td><td>不导入、不建库，直接读文件夹</td></tr><tr><td>看 RAW</td><td>能看相机 RAW，但不是 RAW 开发软件</td><td>直接打开相机 RAW；按 0 看 100% 焦点</td></tr><tr><td>星级存在哪</td><td>XMP sidecar，和 Lightroom、Bridge 交换星级</td><td>1 到 5 星写标准 XMP；RAW 写同名 .xmp</td></tr><tr><td>并排比较</td><td>Image Compare 最多四张</td><td>C 两张、⇧C 四张，缩放同步</td></tr><tr><td>闭眼 / 模糊 / 连拍</td><td>官网未列出</td><td>有：清理模式在本机分连拍、重复、闭眼、模糊</td></tr><tr><td>平台</td><td>macOS、Windows、Linux</td><td>macOS 12 或更新</td></tr><tr><td>开源</td><td>否</td><td>是，MIT</td></tr></tbody></table>
<h2>XnView MP 更强的地方</h2>
<ul><li><strong>格式多。</strong> 常见图片、相机 RAW、PDF、DICOM 等都在列表里。</li><li><strong>批量处理。</strong> 批量转换、批量重命名，和 XnConvert 共用一套批处理。</li><li><strong>跨平台和图库。</strong> macOS、Windows、Linux 都能用，可选 SQLite 图库，按星级、标签、关键词搜索。</li></ul>
<p><strong>四张比较。</strong> Image Compare 最多同时看四张。</p>
<h2>Flipic Lens 更适合的地方</h2>
<ul><li><strong>不用图库。</strong> 打开文件夹就翻，不导入，不建库。</li><li><strong>看焦点和比较。</strong> 0 在鼠标处放大到 100%；C 两张、⇧C 四张，缩放和拖动同步。</li><li><strong>星级写标准 XMP。</strong> 1 到 5 星，专有 RAW 写同名 .xmp；P 标记是访达标签。</li></ul>
<p><strong>清理模式。</strong> 免费，在本机分连拍、重复、闭眼、模糊，删哪些由你决定。<br><strong>小、免费、不用账号。</strong> 约 {SIZE}，MIT 开源。Pro 一次买断，带 7 天试用和工作台宫格。</p>
<h2>一起用</h2>
<p>要转格式、批量改名、跨平台看图或在图库里搜，用 XnView MP。要在一个文件夹里先挑一遍，用 Flipic Lens。两边都能写 XMP 星级，固定一个软件打星会更省心。</p>
<p>完整对比见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ('XnView MP 免费吗？',
           '个人、教育、公共和非营利用途免费；公司商用需要付费授权，具体看 XnView 官网。'),
          ('XnView MP 支持多少种格式？',
           '官方说支持大量常见图片和相机 RAW，还包括 PDF、DICOM 等；具体列表以官网为准。'),
          ('XnView MP 需要建图库吗？',
           '不需要。图库是可选的，不建也能按文件夹浏览。'),
          ('挑片用哪个？',
           '要格式转换、批量改名、跨平台和图库搜索，用 XnView MP；只想打开文件夹翻一遍、打星和清理，用 Flipic Lens。'),
      ], title_suffix=False, updated="2026-11-08", published="2026-11-08")

guide("zh", "/guides/fastrawviewer-mac/", "FastRawViewer 和 Flipic Lens",
      "FastRawViewer 和 Flipic Lens 怎么选",
      "FastRawViewer 看 RAW 本身的数据和曝光，Flipic Lens 负责打开文件夹、用方向键翻页、打星和第一轮清理。这篇写清各自适合谁，以及怎么一起用。",
      "FastRawViewer 看 RAW 数据，Flipic Lens 做挑片",
      f"""<p>FastRawViewer 适合要看传感器级 RAW 原始数据的人：去马赛克前的真 RAW 直方图、原始高光余量、暗部提亮与曝光补偿判断。Flipic Lens 适合想在 Mac 上免费打开文件夹就用方向键挑片的人，内置显示级直方图（<kbd>H</kbd>）、过曝/暗部斑马纹（<kbd>J</kbd>）、焦点峰值（<kbd>K</kbd>）、相机对焦框（<kbd>A</kbd>）、并排对比、XMP 星级与颜色标签、清理模式及外接硬盘 SSD 缓存。两个可以一起用：FastRawViewer 看 RAW 原始宽容度，Flipic Lens 做快速挑片。</p>
<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>价格模式</td><td>付费授权</td><td>免费；可选一次买断的 Pro</td></tr><tr><td>要不要导入或建库</td><td>不建图库；直接浏览文件夹</td><td>不导入、不建库，直接读文件夹</td></tr><tr><td>RAW 与质检</td><td>直接解传感器 RAW 数据；真 RAW 直方图、Shadow Boost、分通道、峰值对焦</td><td>直接打开相机 RAW；0 看 100% 焦点；显示级 RGB 直方图 (H)、过曝警示 (J)、焦点峰值 (K)、对焦框 (A)</td></tr><tr><td>星级与颜色标签</td><td>星级和标签写 XMP sidecar</td><td>1–5 星与颜色标签写标准 XMP；RAW 写同名 .xmp</td></tr><tr><td>并排比较</td><td>网格和单张；官网未列出同步对比</td><td>C 两张、⇧C 四张，缩放同步</td></tr><tr><td>闭眼 / 模糊 / 连拍</td><td>官网未列出</td><td>有：清理模式在本机分连拍、重复、闭眼、模糊</td></tr><tr><td>平台</td><td>macOS 和 Windows</td><td>macOS 12 或更新</td></tr><tr><td>开源</td><td>否</td><td>是，MIT</td></tr></tbody></table>
<h2>FastRawViewer 更强的地方</h2>
<ul><li><strong>看的是去马赛克前的 RAW 原始数据。</strong> 给出真 RAW 直方图、RAW 统计和原始高光溢出，判断高光还能不能拉回来比显示直方图更直接。</li><li><strong>曝光宽容度工具。</strong> Shadow Boost、分通道查看、曝光补偿预览，帮你判断后期宽容度。</li><li><strong>跨平台。</strong> macOS 和 Windows 都能用，不建图库。</li></ul>
<h2>Flipic Lens 更适合的地方</h2>
<ul><li><strong>打开就翻 + 常用质检免费。</strong> 双击一张方向键翻完文件夹，按 <kbd>H</kbd> 看 RGB 直方图、<kbd>J</kbd> 看过曝死黑、<kbd>K</kbd> 看焦点峰值、<kbd>A</kbd> 看相机对焦框、<kbd>0</kbd> 鼠标处放大 100%。</li><li><strong>同步对比与外接盘加速。</strong> C 两张、⇧C 四张缩放同步；外接硬盘预览自动缓存到本机 SSD。</li><li><strong>星级和颜色标签写标准 XMP。</strong> 1–5 星与颜色标签和 Lightroom / Capture One 互通；P 标记是访达标签。</li></ul>
<p><strong>清理模式与多机位导出。</strong> 免费在本机分连拍、重复、闭眼和模糊；支持按 CR3/ARW/JPG 勾选导出（可选带 <code>.xmp</code>）与实时进度条取消、6–9（含小键盘）标色、统一时间线 <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> 撤销重做以及 exFAT 外接盘 5 万张不到 1 秒出图。<br><strong>小、免费、不用账号。</strong> 约 {SIZE}，MIT 开源。Pro 一次买断，带 7 天试用，增加工作台、文件类型筛选、自定义 .cube 3D LUT 和按客户文件名清单挑图。</p>
<h2>一起用</h2>
<p>需要判断 RAW 传感器高光还能拉回几档时用 FastRawViewer；日常快速翻片、看焦点与对焦框、打星标色、多机位按格式导出和清理连拍废片用 Flipic Lens。详见 <a href="/guides/mac-raw-jpg-culling-export-compare/">多机位 RAW+JPG 挑片与分格式导出对比</a>。</p>
<p>完整对比见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ('FastRawViewer 免费吗？',
           '不是免费软件，是付费授权，提供完整功能的试用；具体授权方式看 LibRaw 官网。'),
          ('Flipic Lens 的直方图和 FastRawViewer 的有什么区别？',
           'FastRawViewer 算的是去马赛克前的传感器级 RAW 直方图，专门判断高光还能拉回多少档；Flipic Lens 提供的是显示级 RGB/亮度直方图（H）、过曝/死黑警示（J）、焦点峰值（K）和相机对焦框（A），主打挑片顺手、全部免费。'),
          ('FastRawViewer 和 Flipic Lens 能一起用吗？',
           '能。FastRawViewer 看 RAW 原始曝光余量，Flipic Lens 翻页、打星、按格式导出和清理。'),
          ('两边都写 XMP 星级和颜色标签吗？',
           '都写。两边都支持标准 XMP 评分与颜色标签（专有 RAW 写同名 .xmp）。'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("en", "/en/compare/", "Compare Mac photo viewers and culling tools",
      "Compare Mac photo tools",
      "Compare Flipic Lens, Preview, Photos, Bridge, Photo Mechanic, FastRawViewer, XnView MP, ApolloOne, FlowVision and Lightroom Classic by price model and main use.",
      "A map of Mac viewers, cullers and catalog tools",
      f"""<p>There is no single app that is the right fit for every Mac photo workflow. This table is a map: use it to pick by the job you have, then follow the link to the full comparison. Flipic Lens is the one for opening a folder and culling with the arrow keys; the other tools are stronger when the job includes a catalog, metadata, RAW data or a delivery workflow.</p>
<table><thead><tr><th>Tool</th><th>Price model</th><th>Import or library</th><th>Best for</th></tr></thead><tbody><tr><td><a href="/en/">Flipic Lens</a></td><td>Free; optional one-time Pro</td><td>No import; reads the folder</td><td>A quick, catalog-free cull with arrows, XMP stars, marks and Cleanup Mode.</td></tr><tr><td><a href="/en/guides/mac-preview-next-image/">Preview</a></td><td>Included with macOS</td><td>No library; opens files</td><td>Reading and annotating a few images or PDFs, not paging a folder.</td></tr><tr><td><a href="https://support.apple.com/guide/photos/welcome/mac">Photos</a></td><td>Included with macOS</td><td>Imports into a library</td><td>A personal photo library across Apple devices, not a culling tool.</td></tr><tr><td><a href="/en/guides/adobe-bridge-alternative-mac/">Adobe Bridge</a></td><td>Free</td><td>Folder browser; optional Photo Downloader</td><td>Metadata, keywords, Camera Raw and Adobe batch work.</td></tr><tr><td><a href="/en/guides/photo-mechanic-alternative-mac/">Photo Mechanic</a></td><td>Paid license; subscription or perpetual</td><td>Folder-based; optional ingest; Plus adds a catalog</td><td>High-volume ingest, IPTC, keywording and delivery.</td></tr><tr><td><a href="/en/guides/fastrawviewer-alternative-mac/">FastRawViewer</a></td><td>Paid license</td><td>No catalog; browse folders</td><td>RAW-data histogram, exposure checks and focus peaking.</td></tr><tr><td><a href="/en/guides/xnview-mp-alternative-mac/">XnView MP</a></td><td>Free for personal and non-commercial use; paid commercial license</td><td>Folder browser; optional catalog</td><td>A very long format list, batch tools and cross-platform work.</td></tr><tr><td><a href="/en/guides/apolloone-alternative/">ApolloOne</a></td><td>Free edition; paid Max Edition</td><td>No import; reads folders</td><td>Mac-native metadata, HDR, stacks, split view and quick edits.</td></tr><tr><td><a href="/en/guides/flowvision-alternative/">FlowVision</a></td><td>Free, open source (GPL-3.0)</td><td>Folder browser</td><td>Waterfall or grid browsing of photos and video.</td></tr><tr><td><a href="/en/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>Subscription</td><td>Requires import into a catalog</td><td>Editing, RAW processing and long-term catalog management.</td></tr></tbody></table>
<h2>A quick way to choose</h2>
<ul><li><strong>Just open a folder and cull:</strong> Flipic Lens, with no import and XMP ratings. Preview can open a file but does not browse a folder on its own.</li><li><strong>Metadata, keywords or Adobe batch work:</strong> Adobe Bridge.</li><li><strong>High-volume ingest, IPTC and delivery:</strong> Photo Mechanic.</li></ul>
<p><strong>RAW histogram, exposure and focus peaking:</strong> FastRawViewer.<br><strong>Many formats, batch conversion or Linux:</strong> XnView MP.<br><strong>Mac-native metadata, HDR, stacks and quick edits:</strong> ApolloOne.<br><strong>Waterfall or grid browsing with video:</strong> FlowVision.<br><strong>Editing and a long-term catalog:</strong> Lightroom Classic.</p>
<h2>What Flipic Lens covers (updated for 1.0.87)</h2>
<p>Flipic Lens reads the folder you open without importing: double-click any photo and page with the arrow keys. Hold 0 to zoom to 100% at the pointer, press C or Shift-C to compare two or four frames with synced zoom, H/J/K/A for histogram, clipping, focus peaking and camera AF point, 1 to 5 to rate (with an optional setting to prevent repeat presses from clearing stars), 6 to 9 (including the numeric keypad) for color labels, P to mark, Shift-D for instant date-range filtering, and chronological ⌘Z Undo / ⇧⌘Z Redo across ratings, labels, marks, rotations and Trash. Export to Folder lets you pick individual RAW/JPG formats (such as CR3, ARW or JPG + optional .xmp) with a live progress bar and Cancel. On exFAT/NTFS external drives, 50,000-photo folders list in under a second and 170,000-photo Workbench folders open in ~2 seconds, backed by a 500 MB local SSD preview cache. Cleanup Mode groups bursts, duplicates, closed eyes and blur on your Mac. The app is about {SIZE}, MIT-licensed and keeps photos on your Mac. Pro is a one-time purchase with a 7-day trial adding the Workbench grid, file-type + rating filters, remembered star counts, zoom to the eyes, content/text search, client filename list matching and custom .cube 3D LUTs.</p>
<p>Deep-dive scenario comparisons: <a href="/en/guides/cull-large-photo-folders-exfat-mac/">100,000+ photos &amp; exFAT external drives compared</a> · <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-camera RAW+JPG culling &amp; selective export compared</a> · <a href="/en/guides/mac-photo-viewer-benchmark/">Reproducible speed &amp; memory benchmarks</a>.</p>
<h2>What this table does not cover</h2>
<p>Price amounts, camera compatibility and plugin ecosystems change. The table only compares the pricing model and the main job each app is built for; check the vendor page before you buy. For the detailed rows, open the individual comparison pages linked above.</p>
<p>For the full open-source list, see <a href="/en/guides/open-source-image-viewers-mac/">open-source image viewers for Mac</a>.</p>""",
      faq=[
          ('Which app should I use to cull a folder on a Mac?',
           'Start with Flipic Lens if you want to open the folder, page with the arrow keys, check focus and rate without importing. Use Bridge, Photo Mechanic or Lightroom Classic when the same pass also needs metadata, ingest or a catalog.'),
          ('Do I have to import into Lightroom before culling?',
           'No. You can cull in Flipic Lens first and import only the keepers into Lightroom Classic; the XMP ratings travel with the files.'),
          ('Which of these apps has a grid?',
           "Flipic Lens's Pro Workbench has a project grid; Bridge, XnView MP, ApolloOne and FlowVision also offer grid or thumbnail views. The free Flipic Lens still has a thumbnail strip."),
          ('Are prices shown here?',
           'No. The table shows only the pricing model. Check each vendor for current amounts and licensing.'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

guide("zh", "/compare/", "Mac 看图与挑片软件对比",
      "Mac 看图与挑片软件对比",
      "十款 Mac 看图、挑片和目录工具放在一张表里，按价格模式、导入方式、RAW 和用途对比，包括 Flipic Lens、Bridge 和 Lightroom Classic。",
      "一张表看清 Mac 看图、挑片和目录工具",
      f"""<p>没有一个软件适合所有 Mac 照片流程。这张表按「你要做的事」来分：先看哪一列像你，再点进对应的对比页。Flipic Lens 负责打开文件夹、用方向键挑片；需要目录、元数据、RAW 数据或交付流程时，别的工具更合适。</p>
<table><thead><tr><th>软件</th><th>价格模式</th><th>要不要导入或建库</th><th>适合谁</th></tr></thead><tbody><tr><td><a href="/">Flipic Lens</a></td><td>免费；可选一次买断的 Pro</td><td>不导入，直接读文件夹</td><td>打开文件夹，用方向键翻页、看焦点、打星、标记和清理。</td></tr><tr><td><a href="/guides/mac-next-image/">预览</a></td><td>macOS 自带</td><td>不建库，直接打开文件</td><td>看几张图片或 PDF、做标注，不是翻整个文件夹的挑片工具。</td></tr><tr><td><a href="https://support.apple.com/zh-cn/guide/photos/welcome/mac">照片</a></td><td>macOS 自带</td><td>导入照片图库</td><td>在 Apple 设备之间管理个人照片图库，不是挑片工具。</td></tr><tr><td><a href="/guides/adobe-bridge-mac/">Adobe Bridge</a></td><td>免费</td><td>文件夹浏览；可选 Photo Downloader</td><td>元数据、关键词、Camera Raw 和 Adobe 批处理。</td></tr><tr><td><a href="/guides/photo-mechanic-mac/">Photo Mechanic</a></td><td>付费；订阅或永久授权</td><td>按文件夹；可选拷卡；Plus 带图库</td><td>大量拷卡、IPTC、关键词和交付。</td></tr><tr><td><a href="/guides/fastrawviewer-mac/">FastRawViewer</a></td><td>付费授权</td><td>不建图库，直接浏览文件夹</td><td>RAW 直方图、曝光检查、峰值对焦。</td></tr><tr><td><a href="/guides/xnview-mp-mac/">XnView MP</a></td><td>个人和非商用免费；商用付费授权</td><td>文件夹浏览；可选图库</td><td>格式多、批处理、跨平台。</td></tr><tr><td><a href="/en/guides/apolloone-alternative/">ApolloOne</a></td><td>免费版；付费 Max 版</td><td>不导入，直接读文件夹</td><td>Mac 原生元数据、HDR、堆栈、分屏比较和快速编辑。</td></tr><tr><td><a href="/guides/flowvision-mac/">FlowVision</a></td><td>免费，开源（GPL-3.0）</td><td>文件夹浏览</td><td>瀑布流或网格浏览照片和视频。</td></tr><tr><td><a href="/en/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>订阅</td><td>需要导入目录</td><td>修图、RAW 处理和长期目录管理。</td></tr></tbody></table>
<h2>怎么快速选</h2>
<ul><li><strong>只想打开文件夹挑一遍：</strong> Flipic Lens，不导入，星级写 XMP。预览能打开文件，但不适合翻整个文件夹。</li><li><strong>元数据、关键词或 Adobe 批处理：</strong> Adobe Bridge。</li><li><strong>大量拷卡、IPTC 和交付：</strong> Photo Mechanic。</li></ul>
<p><strong>RAW 直方图、曝光和峰值对焦：</strong> FastRawViewer。<br><strong>格式多、批量转换或 Linux：</strong> XnView MP。<br><strong>Mac 原生元数据、HDR、堆栈和快速编辑：</strong> ApolloOne。<br><strong>瀑布流或网格浏览，还要看视频：</strong> FlowVision。<br><strong>修图和长期目录管理：</strong> Lightroom Classic。</p>
<h2>Flipic Lens 覆盖什么（已更新至 1.0.87）</h2>
<p>Flipic Lens 直接读你打开的文件夹，双击一张就用方向键翻。按住 0 在鼠标处放大到 100%，C 两张、⇧C 四张缩放同步；H/J/K/A 看直方图、过曝死黑、焦点峰值与相机对焦框；1–5 打星（支持设置关闭重复按键清零）、6–9（含数字小键盘）标色写标准 XMP（专有 RAW 写同名 .xmp），P 标记是访达标签；⇧D 按日期范围秒筛，统一时间线 ⌘Z / ⇧⌘Z 撤销重做。导出到文件夹支持按 CR3/ARW/JPG 分格式勾选（可选附带 .xmp）并带实时进度条与中途取消。exFAT/NTFS 外接盘 5 万张不到 1 秒出图，工作台 17 万张约 2 秒打开，配合 500 MB 本机 SSD 缓存。清理模式在本机分连拍、重复、闭眼和模糊。安装包约 {SIZE}，MIT 开源，不用账号。Pro 一次买断，带 7 天试用，增加工作台宫格、文件类型组合筛选、记住星级计数、放大到眼睛、按内容和文字搜索、按客户文件名清单挑图和自定义 .cube 3D LUT。</p>
<p>专题场景对比：<a href="/guides/mac-large-photo-folder-exfat-compare/">外接硬盘十几万张照片挑片软件对比</a> · <a href="/guides/mac-raw-jpg-culling-export-compare/">多机位 RAW+JPG 挑片与分格式导出对比</a> · <a href="/guides/mac-photo-viewer-benchmark/">实测性能与内存占用</a>。</p>
<h2>这张表不覆盖什么</h2>
<p>具体价格、相机兼容性和插件生态会变。表里只写价格模式和主要用途，买之前看各家官网。每一行的详细对比，点上面对应链接。</p>
<p>开源看图清单见 <a href="/guides/mac-image-viewer-recommend/">Mac 看图软件推荐</a>。</p>""",
      faq=[
          ('Mac 上只想挑一个文件夹，用哪个？',
           '先用 Flipic Lens：打开文件夹，方向键翻，0 看焦点，1 到 5 打星，不用导入。要同时写元数据、拷卡或进目录，再考虑 Bridge、Photo Mechanic 或 Lightroom Classic。'),
          ('一定要先导入 Lightroom 才能挑片吗？',
           '不用。可以先在 Flipic Lens 里挑，再把留下的导入 Lightroom Classic；XMP 星级会跟着文件走。'),
          ('这些软件里有宫格吗？',
           'Flipic Lens 的 Pro 工作台有项目宫格；Bridge、XnView MP、ApolloOne 和 FlowVision 也有网格或缩略图视图。免费版 Flipic Lens 也有底部缩略图栏。'),
          ('表里有价格吗？',
           '没有。这里只写价格模式，具体金额和授权方式看各家官网。'),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-08")

IPTC_SPEC = "https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html"
IPTC_STD = "https://iptc.org/standards/photo-metadata/iptc-standard/"

guide("en", "/en/guides/read-iptc-caption-mac/", "How to read an IPTC caption on a Mac",
      "Read an IPTC caption on Mac",
      "A photo's caption is stored in the file as the IPTC Description field. How to look for it in Preview's Inspector, read it in Flipic Lens and translate it.",
      "Where the caption is stored, and how to read and translate it",
      f"""<p>A caption written for a photo is stored inside the image file, in a metadata field that the IPTC Photo Metadata Standard calls Description. On a Mac you can look for it in Preview's Inspector, or open the photo in Flipic Lens and press <kbd>I</kbd>, which shows the caption at the top of the photo info panel.</p>
<h2>Where the caption is stored</h2>
<p>The IPTC specification defines Description as "A textual description, including captions, of the image" and labels the field Caption/Description. In XMP it is saved as <code>dc:description</code>; in the older IIM format it is <code>2:120 Caption/Abstract</code> (<a href="{IPTC_SPEC}#description">IPTC Photo Metadata Standard 2025.1, Description</a>).</p>
<p>Headline is a separate field next to it, defined as "A brief synopsis of the caption", and the specification adds that Headline is not the same as Title (<a href="{IPTC_SPEC}#headline">Headline</a>). Both belong to IPTC Core, one of the two schemas in the standard; the other is IPTC Extension (<a href="{IPTC_STD}">IPTC Photo Metadata Standard</a>).</p>
<h2>Look for it in Preview</h2>
<p>Apple's Preview guide describes the Inspector window as the place to view information about an image "such as file size, the author name, and the image resolution". Open the photo in Preview and click the Info button in the toolbar. Among the Inspector's tools, More Info is described as "View information about an image in different formats, and about where a photo was taken", and the Keywords inspector shows the keywords assigned to the image (<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">View information about PDFs and images in Preview</a>).</p>
<p>Apple's page does not list the individual fields, so look through More Info for the description in your own file.</p>
<h2>Read it in Flipic Lens</h2>
<ol><li>Open the photo in Flipic Lens. The arrow keys page through the rest of the folder.</li><li>Press <kbd>I</kbd> to open the photo info panel. The headline (IPTC Headline) and caption (IPTC Description) written into the file are at the top, followed by the creator, credit, copyright, place and keywords.</li><li>Press <kbd>⇧I</kbd>, or use the control at the top right of the panel, to switch from Essentials to All.</li></ol>
<p>All is split into six groups: Description, Credit &amp; Rights, Capture, Image, Location and File. It includes the color model, orientation, resolution and a wire service's transmission reference. Text in the panel can be selected and copied, and a link inside a caption can be clicked. All of this is in the free version.</p>
<h2>Translate a caption</h2>
<p>When the caption is in a different language from the interface, a Translate button appears under it. The translation is shown below the original, and the original stays in place.</p>
<p>Flipic Lens uses the translation built into macOS. It runs on your Mac and the text is not sent to any server. The first time you translate from a language, macOS asks to download that language. Caption translation needs macOS 15 or later.</p>
<p>To translate every caption without clicking, turn on Settings › Viewing › Translate photo captions automatically. It is off by default.</p>
<h2>Reading, not editing</h2>
<p><a href="/en/">Flipic Lens</a> reads IPTC data and does not edit it or any other metadata. To write a caption, change a copyright notice or add keywords, use a tool that writes IPTC: a metadata editor, an asset browser with metadata tools, or an ingest and delivery app. The <a href="/en/compare/">comparison of Mac photo viewers and culling tools</a> lists which apps cover that work.</p>""",
      howto=["Open the photo in Flipic Lens", "Press I to open the photo info panel; the headline and caption stored in the file are at the top",
             "Press ⇧I to switch the panel between Essentials and All", "If the caption is in another language, click Translate under it (macOS 15 or later)"],
      faq=[
          ("Where is a photo's caption stored?",
           "In the file's metadata, in the IPTC Description field, labelled Caption/Description. It is saved as dc:description in XMP and as 2:120 Caption/Abstract in the older IIM format."),
          ("How do I view photo description metadata on a Mac?",
           "In Preview, open the photo and click the Info button in the toolbar to open the Inspector, then look through More Info. In Flipic Lens, press I; the caption stored in the file is at the top of the photo info panel."),
          ("Can Flipic Lens edit the caption?",
           "No. It reads IPTC data and does not edit it. Use a tool that writes IPTC metadata to change a caption."),
          ("Is the caption sent to a server when it is translated?",
           "No. Translation uses the one built into macOS and runs on your Mac. The first time you translate from a language, macOS asks to download that language. It needs macOS 15 or later."),
          ("Is reading captions a Pro feature?",
           "No. The photo info panel, IPTC captions and caption translation are in the free version."),
      ], title_suffix=False, updated="2026-11-14", published="2026-11-14")

guide("zh", "/guides/read-iptc-caption-mac/", "Mac 上怎么看照片里的说明（IPTC 图说）",
      "Mac 看照片说明和 IPTC",
      "照片的说明写在文件的 IPTC Description 字段里。这篇讲在 Mac 上怎么查看 IPTC：用「预览」的检查器找，或者在 Flipic Lens 里按 I 看，外文说明还能翻译。",
      "照片图说存在哪里，在 Mac 上怎么看、怎么翻译",
      f"""<p>照片的说明（也有人叫图说）可以直接写在照片文件里，跟着文件走。在 Mac 上可以打开系统自带的「预览」，到检查器里找；也可以用 Flipic Lens 打开，按 <kbd>I</kbd>，说明就显示在照片信息的最上面。</p>
<h2>说明存在文件的哪里</h2>
<p>IPTC 照片元数据标准里有一个字段叫 Description，界面上的名字是 Caption/Description。规范给它的定义是“A textual description, including captions, of the image”，就是对这张照片的文字描述，图说也写在这里。它在 XMP 里存成 <code>dc:description</code>，在老的 IIM 格式里是 <code>2:120 Caption/Abstract</code>（<a href="{IPTC_SPEC}#description">IPTC 照片元数据标准 2025.1，Description</a>）。</p>
<p>旁边还有一个 Headline 字段，定义是“A brief synopsis of the caption”，相当于说明的一句话概要，规范里还写明它和 Title 不一样（<a href="{IPTC_SPEC}#headline">Headline</a>）。这两个字段都属于 IPTC Core，标准的另一部分叫 IPTC Extension（<a href="{IPTC_STD}">IPTC Photo Metadata Standard</a>）。</p>
<h2>在「预览」里找</h2>
<p>按 Apple 的使用手册，用「预览」打开照片，点工具栏里的简介按钮（英文页面叫 Info button），会出来检查器窗口，里面能看文件大小、作者姓名、图像分辨率这类信息。检查器里的「更多信息」用来查看不同格式图像的信息和照片的大致拍摄地点，「关键词检查器」看分配给图像的关键词（<a href="https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac">在 Mac 上的「预览」中查看 PDF 和图像的相关信息</a>）。</p>
<p>Apple 这一页没有逐个列出字段，照片里的说明要自己到「更多信息」里找一下。</p>
<h2>在 Flipic Lens 里看</h2>
<ol><li>用 Flipic Lens 打开照片，按方向键可以翻到同一个文件夹的其他照片。</li><li>按 <kbd>I</kbd> 打开照片信息面板。文件里写的标题（IPTC Headline）和说明（IPTC Description）显示在面板最上面，下面是作者、署名、版权、地名和关键词。</li><li>想看全部字段，按 <kbd>⇧I</kbd> 或者点面板右上角，从「常用」切到「全部」。</li></ol>
<p>「全部」分成六组：说明、署名与版权、拍摄、图像、地点、文件，色彩模型、方向、分辨率、通讯社的传输编号这些都在里面。面板上的文字可以选中复制，说明里带网址的话可以直接点开。这些都是免费功能。</p>
<h2>说明是外文的话</h2>
<p>说明的语言和界面语言不一样时，说明下面会出现「翻译」按钮。点一下，译文显示在原文下方，原文一直留着。</p>
<p>翻译用的是 macOS 自带的翻译，在本机完成，文字不会发到任何服务器。第一次翻某种语言时，系统会提示下载语言包。这个功能需要 macOS 15 或更新。</p>
<p>想让每张照片的说明都自动翻译，可以在「设置 › 看图」里打开「自动翻译照片说明」，默认是关的。</p>
<h2>Flipic Lens 只读这些信息</h2>
<p>Flipic Lens 只读 IPTC，不编辑它，其他元数据也不改。要写说明、改版权或者加关键词，得用能写 IPTC 的软件，比如元数据编辑软件、带元数据功能的素材浏览器，或者拷卡交付类的软件。哪些软件做这些事，<a href="/compare/">Mac 看图与挑片软件对比</a> 里有一张表。</p>""",
      howto=["用 Flipic Lens 打开照片", "按 I 打开照片信息面板，文件里写的标题和说明显示在最上面",
             "按 ⇧I 在「常用」和「全部」之间切换", "说明是外文时，点说明下面的「翻译」（需要 macOS 15 或更新）"],
      faq=[
          ("照片的图说存在哪里？",
           "存在照片文件的元数据里，字段是 IPTC Description（界面名 Caption/Description）。XMP 里存成 dc:description，老的 IIM 格式里是 2:120 Caption/Abstract。"),
          ("Mac 上怎么查看 IPTC？",
           "用「预览」打开照片，点工具栏里的简介按钮打开检查器，到「更多信息」里找。用 Flipic Lens 的话按 I，文件里写的标题和说明显示在照片信息面板最上面，按 ⇧I 切到「全部」能看到所有字段。"),
          ("Flipic Lens 能改照片说明吗？",
           "不能。Flipic Lens 只读 IPTC，不编辑。要改说明，得用能写 IPTC 元数据的软件。"),
          ("翻译的时候，说明会被传到网上吗？",
           "不会。翻译用的是 macOS 自带的翻译，在本机完成。第一次翻某种语言时系统会提示下载语言包，需要 macOS 15 或更新。"),
          ("看照片说明要买 Pro 吗？",
           "不用。照片信息面板、IPTC 说明和说明翻译都是免费功能。"),
      ], title_suffix=False, updated="2026-11-14", published="2026-11-14")

guide("zh", "/guides/external-drive-slow-photos-mac/", "Mac 外接硬盘打开照片和 RAW 很慢？原因与提速办法",
      "外接硬盘看图慢怎么解决",
      "为什么外接机械硬盘或移动硬盘在 Mac 上打开照片和 RAW 特别慢？从休眠、NTFS 驱动、Spotlight 索引到 Flipic Lens 本机 SSD 缓存的实操提速办法。",
      "排查外接硬盘看图卡顿的硬件、系统与缓存方案",
      f"""<p>把几百 GB 照片放在外接移动硬盘上，在 Mac 上双击开图往往要转圈好几秒，换别的看图软件也同样慢。这通常不是某一个软件的 Bug，而是外接盘硬件特性、文件系统驱动和看图解码方式叠加的结果。</p>
<h2>为什么外接硬盘在所有软件里都慢？</h2>
<ul>
<li><strong>机械硬盘休眠唤醒与低随机 IOPS：</strong>USB 机械硬盘闲置几分钟会停转，再次唤醒要等 3–8 秒；而且机械盘随机读只有约 80–150 IOPS（Mac 内置 SSD 在十万级），只要看图软件同时开多线程读缩略图、查扩展属性，磁头来回寻道就会卡顿。</li>
<li><strong>文件系统与第三方 NTFS 驱动：</strong>Windows 常用的 NTFS 盘在 macOS 上依赖第三方 FUSE/内核驱动，每次 <code>stat()</code> 和打开文件开销成倍放大；exFAT 上查访达扩展属性还会触发成百上千次隐藏的 <code>._*</code>（AppleDouble）文件寻道。</li>
<li><strong>刚插盘时 Spotlight（<code>mds_stores</code>）抢带宽：</strong>硬盘刚挂载后 macOS 会在后台扫描建索引，把本来有限的 USB 带宽占满。</li>
<li><strong>全量 RAW 解码：</strong>许多看图软件没有取内嵌预览，直接通过 USB 读完整张 50–100 MB RAW 再解马赛克，单张耗时很容易拉到 5–10 秒。</li>
</ul>
<h2>Flipic Lens 针对外接硬盘与大文件夹做了哪些优化（截至 1.0.84）？</h2>
<p><a href="/">Flipic Lens</a> 在 1.0.59–1.0.84 连续迭代了一套面向外接机械硬盘、exFAT/NTFS 移动盘与网络盘的冷读取和大文件夹加速链路（免费版看图窗口与 Pro 工作台共用）：</p>
<ol>
<li><strong>跳过 exFAT / NTFS 上的平方级文件系统寻道（1.0.77–1.0.84）：</strong>在 exFAT、FAT、NTFS 与网络卷上避开系统逐文件按路径查找（<code>.skipsHiddenFiles</code>、逐文件 <code>statfs</code> 与 <code>faccessat</code>），5 万张照片的目录枚举在看图窗口与工作台均从两分多钟降到不到 1 秒；双击十几万张文件夹里的单张图时，首图 0.2–0.3 秒上屏，其余列表后台接上。</li>
<li><strong>本机 SSD 持久化预览缓存（500 MB LRU）与星级记忆：</strong>外接盘的屏幕级预览图（最高 2560px）与缩略图（含工作台宫格/胶片条）缓存在 Mac 内置 SSD（<code>~/Library/Caches</code>），上限 500 MB、自动淘汰最久未访问；1.0.84 起工作台还会记住已读星级，重开同一文件夹秒显 1–5 星数量（被 Lightroom / Bridge 改过的照片自动重读）。放大到 100% 仍回源读原图。</li>
<li><strong>POSIX 顺序大块读盘 + RAW 前 4 MB 预览快扫 + 零数据兜底：</strong>读相机 RAW 先扫前 4 MB 提取相机内嵌预览；按卷收窄为单通道顺序读，当前照片永远插队优先；1.0.80 起针对较新 macOS 上偶发缓存读回全 0 的外接盘自动切换 <code>F_NOCACHE</code> 重读，避免无故黑屏。</li>
<li><strong>大文件夹先问再查（1.0.82）：</strong>外接盘超过 3,000 张（内置盘超过 10,000 张）时，进工作台不会一上来抢占磁盘跑闭眼/模糊/连拍和文字索引，而是先问一句——可以只查你用星级或日期（<kbd>⇧D</kbd>）筛出来的那一批。</li>
</ol>
<h2>系统侧还能顺手做的 3 件事</h2>
<ul>
<li><strong>纯 Mac 工作盘优先格成 APFS：</strong>如果这块移动 SSD 只接 Mac，APFS 的目录遍历与元数据速度远高于 exFAT 和 NTFS。</li>
<li><strong>跨系统优先 exFAT，少用老旧 NTFS 驱动：</strong>必须兼顾 Windows 和 Mac 时，exFAT 是系统原生支持，比第三方 NTFS 驱动稳定且少一层转发开销。</li>
<li><strong>把归档机械盘排除出 Spotlight：</strong>在「系统设置 › 聚焦 › 搜索隐私」里加入不常搜的归档硬盘，避免每次插盘都被 <code>mds_stores</code> 占满 IO。</li>
</ul>
<p>多软件横向对比见 <a href="/guides/mac-large-photo-folder-exfat-compare/">Mac 外接硬盘十几万张照片挑片软件对比</a>；本机与大文件夹实测数据见 <a href="/guides/mac-photo-viewer-benchmark/">Flipic Lens 实测性能与内存占用</a>；RAW 看图流程见 <a href="/guides/mac-view-raw/">Mac 上怎么快速看 RAW 照片</a>。</p>""",
      howto=["将 Flipic Lens 更新到 1.0.84 或更新版本，确认「设置 › 看图 › 外接盘加速」已开启（默认开启）",
             "打开外接硬盘上的照片文件夹（即便是 5 万–17 万张）：首图与目录列表会跳过低效逐文件查询快速出图，预览自动缓存到 Mac 内置 SSD",
             "再次打开该文件夹或拔盘重插同一块硬盘时，翻页直接命中本机 SSD 缓存、工作台秒显已读星级，按住 0 放大到 100% 才读原图",
             "如外接盘是归档机械盘，可在 macOS「系统设置 › 聚焦 › 搜索隐私」中排除该盘以减少后台抢占"],
      faq=[
          ("外接硬盘缓存会占满 Mac 硬盘吗？",
           "不会。缓存放在系统标准 Caches 目录，默认上限 500 MB，超过后按最久未访问自动清理回 400 MB，也可以在「设置 › 看图 › 外接盘加速」里看实时占用并一键清空。"),
          ("拔掉硬盘重插以后缓存还有效吗？",
           "有效。缓存按「卷唯一标识 + 相对路径 + 文件大小 + 修改时间」做键，重插甚至挂载路径变化都能命中；如果原图被后期软件改过，缓存会自动失效并重新生成。"),
          ("命中本机 SSD 缓存后，放大看焦点会糊吗？",
           "不会。本机缓存用于窗口适应浏览（最高 2560px）；当你按住 0 或捏合放大到 100% 时，Flipic Lens 仍会按需读取外接盘上的全分辨率原图。"),
          ("这个外接盘加速功能收费吗？",
           "免费，直接包含在开源核心版里，官网版与 Mac App Store 版都可用。"),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-22")

guide("en", "/en/guides/fast-photo-viewer-external-hard-drive-mac/", "Photos Slow on External Drive on Mac? 4 Fixes + SSD Cache",
      "Fast viewing on external drives",
      "External hard drive photos opening slowly on Mac? Fix HDD spin-up, exFAT lookup lag, and slow RAW loading with a free Mac viewer using a local SSD cache.",
      "Causes of slow external-drive photo browsing and how local SSD caching helps",
      f"""<p>If double-clicking a photo on an external USB hard drive takes several seconds in every Mac viewer you try, the slowdown is rarely just one app. It is usually the combination of mechanical drive physics, file-system overhead, background indexing and full RAW decoding over USB.</p>
<h2>Why every viewer feels slow on an external drive</h2>
<ul>
<li><strong>HDD spin-up and low random IOPS:</strong> A portable spinning drive parks its heads after a few minutes of idle time (3–8 seconds to wake up) and only delivers around 80–150 random IOPS compared to 100,000+ on a Mac’s internal SSD. Multi-threaded thumbnail and metadata reads cause constant head thrashing.</li>
<li><strong>File system &amp; third-party NTFS drivers:</strong> NTFS drives mounted via third-party drivers on macOS add heavy per-syscall overhead. On exFAT, querying Finder extended attributes triggers thousands of seeks for hidden <code>._*</code> AppleDouble sidecar files.</li>
<li><strong>Spotlight (<code>mds_stores</code>) indexing on mount:</strong> Right after plugging a drive in, macOS often scans it in the background, saturating USB bandwidth.</li>
<li><strong>Full RAW demosaic over USB:</strong> Reading an entire 50–100 MB RAW file across USB just to fit a photo on screen can easily take 5–10 seconds per frame.</li>
</ul>
<h2>How Flipic Lens speeds up external drives &amp; large folders (through 1.0.84)</h2>
<p>Across 1.0.59–1.0.84, <a href="/en/">Flipic Lens</a> built a free external-drive and large-folder pipeline for USB HDDs, exFAT/NTFS drives, SD cards and network shares (shared by both the Viewer and Pro Workbench):</p>
<ol>
<li><strong>Eliminates quadratic per-file lookups on exFAT / NTFS (1.0.77–1.0.84):</strong> Avoids macOS per-path checks (<code>.skipsHiddenFiles</code>, per-file <code>statfs</code> and <code>faccessat</code>) that degrade linearly per entry on exFAT/NTFS. Listing a 50,000-photo folder on exFAT dropped from over two minutes to under a second in both the Viewer and Workbench; double-clicking one photo inside a 150,000-photo folder shows it in 0.2–0.3 s while the rest of the folder loads in the background.</li>
<li><strong>Persistent local SSD preview cache (500 MB LRU) &amp; remembered star ratings:</strong> Screen-sized previews (up to 2560px) and thumbnails cache on your Mac’s internal SSD under <code>~/Library/Caches</code> (500 MB cap, oldest-first eviction). Since 1.0.84, the Workbench also remembers read star ratings so 1–5★ counts appear right away on reopen—while automatically re-reading any file edited in Lightroom or Bridge. 100% zoom always reads the original.</li>
<li><strong>POSIX sequential reads + 4 MB RAW prefix scan + zero-read fallback:</strong> Extracts embedded camera previews from the first 4 MB of RAW files, serializes I/O per slow volume so the active frame always goes first, and automatically retries with <code>F_NOCACHE</code> if a newer macOS release returns zero-filled cached data from an exFAT drive (1.0.80).</li>
<li><strong>Ask before scanning huge folders (1.0.82):</strong> Above 3,000 photos on external drives (10,000 internal), the Workbench and <kbd>⌘F</kbd> ask before running closed-eye/blur/burst or OCR scans—letting you scan only the photos narrowed down by star rating or date range (<kbd>⇧D</kbd>).</li>
</ol>
<h2>Three system-side checks worth doing</h2>
<ul>
<li><strong>Use APFS for Mac-only work drives:</strong> Directory enumeration and metadata lookups are dramatically faster on APFS than exFAT or NTFS.</li>
<li><strong>Prefer exFAT over third-party NTFS drivers for Mac+Windows drives:</strong> exFAT is native to both systems and avoids FUSE bridge overhead.</li>
<li><strong>Exclude archive HDDs from Spotlight:</strong> Add rarely searched archive drives under System Settings › Spotlight › Search Privacy so <code>mds_stores</code> does not fight your viewer right after mount.</li>
</ul>
<p>See how tools compare on massive drives in <a href="/en/guides/cull-large-photo-folders-exfat-mac/">Best Mac Photo Viewer for 100,000+ Photos &amp; exFAT Drives</a>, or check <a href="/en/guides/mac-photo-viewer-benchmark/">reproducible speed &amp; memory benchmarks</a> and <a href="/en/guides/view-raw-files-mac/">viewing RAW files on Mac</a>.</p>""",
      howto=["Update to Flipic Lens 1.0.84 or later and confirm Settings › Viewing › External drives cache is on (enabled by default)",
             "Open a folder on your external drive (even 50,000–170,000 photos): Flipic Lens lists without per-file seeks, shows the first photo using 4 MB RAW prefix scan, and caches previews to your Mac’s SSD",
             "Reopen the folder or reconnect the drive later to browse from local SSD cache with instant remembered Workbench star counts; hold 0 to inspect 100% from the original",
             "Optionally exclude large archive spinning drives in macOS System Settings › Spotlight › Search Privacy"],
      faq=[
          ("Will the external-drive cache fill up my Mac’s SSD?",
           "No. It lives in macOS’s standard Caches folder with a 500 MB cap, automatically evicting the least recently used previews down to 400 MB. You can check current usage or click Clear Cache anytime in Settings › Viewing."),
          ("Does the cache still work after ejecting and reconnecting the drive?",
           "Yes. Keys use the volume UUID (or name + capacity on FAT/exFAT), relative path, file size and modification timestamp, so reconnecting still hits—and any photo edited externally refreshes automatically."),
          ("Does caching affect 100% zoom sharpness?",
           "No. Cached previews (up to 2560px) are used for fit-to-window browsing; holding 0 or zooming to 100% still decodes the full-resolution original from the drive."),
          ("Is external-drive caching a Pro feature?",
           "No, it is free and included in both the website version and the Mac App Store version."),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-22")

guide("zh", "/guides/mac-photo-viewer-benchmark/", "Flipic Lens 实测性能与内存占用（可自行复现）",
      "实测性能与内存数据",
      "Flipic Lens 1.0.59 在 50 张 2400 万像素 JPEG 下的真实翻页延迟、主线程卡顿、内存占用与安装包体积，附完整复现命令。",
      "真实 --bench 翻页耗时、内存峰值与自行复现命令",
      f"""<p>看图软件说「快」和「轻量」很容易空口无凭。Flipic Lens 内置了诊断参数 <code>--bench</code>，可以在你自己的 Mac 和真实照片文件夹上直接测出首图耗时、连续翻页延迟、1:1 放大卡顿和内存峰值。</p>
<h2>1.0.59 实测数据（2026-11-22）</h2>
<p><strong>测试环境：</strong>Apple M5 Pro · 64 GB 内存 · macOS 26.3.1 · Flipic Lens 1.0.59（arm64 + x86_64 通用版）<br>
<strong>测试素材：</strong>内置 SSD 上 50 张 6000×4000（2400 万像素）JPEG 照片</p>
<table><thead><tr><th>指标</th><th>实测值</th><th>说明</th></tr></thead><tbody>
<tr><td>安装包体积（DMG）</td><td>约 {SIZE}</td><td>通用二进制（Apple 芯片 + Intel）+ 14 种语言</td></tr>
<tr><td>首图打开（<code>firstOpen</code>）</td><td>50 ms</td><td>打开文件夹到第一张清晰图上屏</td></tr>
<tr><td>连按方向键翻页（40 步）</td><td>p50 = 1 ms · max = 2 ms</td><td>40/40 步均出图，空白帧 <code>blankSamples = 0</code></td></tr>
<tr><td>常规慢翻（<code>slowNav</code>）</td><td>p50 = 2 ms · max = 4 ms</td><td>后台单队列顺序预取命中</td></tr>
<tr><td>1:1 全分辨率放大卡顿</td><td>17 ms（主线程停顿）</td><td>后台解码画入 IOSurface 直接交给显卡，原图 6000px</td></tr>
<tr><td>内存占用（物理足迹）</td><td>打开 167 MB → 翻页 245–302 MB → 1:1 放大峰值 579 MB</td><td>缓存上限按本机物理内存比例封顶（8 GB / 16 GB 机器会自动更低）</td></tr>
</tbody></table>
<h2>超大文件夹与 exFAT 外接盘实测（1.0.76–1.0.84，2026-12）</h2>
<table><thead><tr><th>场景</th><th>优化前</th><th>优化后（1.0.84+）</th><th>原因与做法</th></tr></thead><tbody>
<tr><td>exFAT 磁盘映像 4.8–5 万张照片列目录（看图 + 工作台）</td><td>约 155 秒（2 分多钟）</td><td><strong>&lt; 1 秒（约 0.34 秒）</strong></td><td>避开 exFAT 上逐文件按路径查找的平方级开销</td></tr>
<tr><td>15 万张照片文件夹双击打开单张</td><td>约 11 秒（内置盘）</td><td><strong>0.2–0.3 秒首图上屏</strong></td><td>主线程先出当前照片，完整目录在后台接上</td></tr>
<tr><td>Pro 工作台打开 17 万张照片文件夹</td><td>约 10 秒</td><td><strong>约 2 秒出图</strong></td><td>异步构建列表 + 超过阈值先问再查闭眼/模糊/文字</td></tr>
<tr><td>4 TB USB 机械硬盘（exFAT）冷读 &amp; 重开</td><td>首开 20 秒 / RAW 重读 17 文件</td><td><strong>首开 14 秒 / 重读 1 文件</strong></td><td>PNG/PSD/RAW 预览全部落盘到 500 MB 本机 SSD 缓存</td></tr>
<tr><td>重开工作台显示星级统计</td><td>需重新逐张扫描</td><td><strong>立刻显示</strong></td><td>记住已读星级，仅在文件改动后重读（兼容 Lightroom / Bridge 改星）</td></tr>
</tbody></table>
<h2>如实说明边界</h2>
<ul>
<li>以上为内置 SSD 上 2400 万像素合成 JPEG 的基线读数；不同相机 RAW（如 4500–6000 万像素 ARW/RAF/CR3）、老款 Intel Mac 或外接 USB 机械硬盘耗时一定不同。</li>
<li>在 8 GB / 16 GB 内存 Mac 上，预览与全图缓存天花板会按物理内存比例自动缩窄（预览上限 <code>mem/48</code>、全图上限 <code>mem/24</code>），并在收到系统内存压力信号时优先淘汰远离当前页的缓存，不把机器拖死。</li>
<li>外接机械硬盘首次翻图受限于 USB 带宽与硬盘寻道，建议配合 <a href="/guides/external-drive-slow-photos-mac/">外接盘本机 SSD 缓存</a>（1.0.59 起默认开启）。</li>
</ul>
<h2>在你自己的照片文件夹上复现</h2>
<p>装好 Flipic Lens 后，在终端运行这一行（把末尾路径换成你自己的照片文件夹）：</p>
<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/你的照片文件夹</code></pre>
<p>程序会自动走完打开、40 步快速连翻、慢翻和 1:1 放大，并在终端打印 <code>BENCH</code> 汇总行后退出，不会修改任何照片。</p>
<p>完整版本变化见 <a href="/changelog/">更新记录</a>；超大文件夹对比见 <a href="/guides/mac-large-photo-folder-exfat-compare/">外接硬盘十几万张照片挑片软件对比</a>；软件选型对比见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ("为什么不放和竞争对手的跑分对比图？",
           "不同软件的缓存预热、缩略图数据库、RAW 解码精度（内嵌预览 vs 全量解马赛克）差异很大，实验室里单方面对比别家很容易失真。Flipic Lens 只公开自己可一键复现的 --bench 数据与测试条件，欢迎用你自己的真实拍摄文件夹直接对比体感。"),
          ("8 GB 内存的 MacBook Air 跑得动吗？",
           "跑得动。Flipic Lens 的预览与全图内存缓存按本机物理内存比例自动封顶（8 GB Mac 上预览上限约 170 MB），且全图只在放大到 100% 时才按需解码，只保留当前与上一张。"),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-22")

guide("en", "/en/guides/mac-photo-viewer-benchmark/", "Flipic Lens speed & memory benchmark (reproducible on your Mac)",
      "Speed & memory benchmark",
      "Real, reproducible --bench measurements for Flipic Lens 1.0.59 on 50×24 MP JPEGs: open latency, rapid arrow-key paging, 1:1 zoom stall, memory footprint and exact CLI command.",
      "Reproducible --bench paging latency, memory footprint and exact command",
      f"""<p>Speed claims are easy to write and hard to verify. Flipic Lens ships with a built-in <code>--bench</code> flag so you can measure open latency, rapid arrow-key paging, 1:1 zoom stalls and memory footprint on your own Mac and your own shoot folder.</p>
<h2>1.0.59 baseline measurement (2026-11-22)</h2>
<p><strong>Hardware:</strong> Apple M5 Pro · 64 GB RAM · macOS 26.3.1 · Flipic Lens 1.0.59 (universal arm64 + x86_64)<br>
<strong>Dataset:</strong> 50 distinct 6000×4000 (24 MP) JPEGs on internal SSD</p>
<table><thead><tr><th>Metric</th><th>Measured</th><th>Notes</th></tr></thead><tbody>
<tr><td>Installer size (DMG)</td><td>About {SIZE}</td><td>Universal binary (Apple silicon + Intel) + 14 languages</td></tr>
<tr><td>First photo open (<code>firstOpen</code>)</td><td>50 ms</td><td>Folder open to sharp first frame on screen</td></tr>
<tr><td>Rapid arrow-key hold (40 steps)</td><td>p50 = 1 ms · max = 2 ms</td><td>40/40 sharp steps, <code>blankSamples = 0</code></td></tr>
<tr><td>Deliberate paging (<code>slowNav</code>)</td><td>p50 = 2 ms · max = 4 ms</td><td>Single-lane background prefetch hit</td></tr>
<tr><td>1:1 full-res zoom stall</td><td>17 ms main-thread max</td><td>Decoded off-thread into IOSurface (6000px backing)</td></tr>
<tr><td>Physical memory footprint</td><td>167 MB open → 245–302 MB paging → 579 MB peak at 1:1</td><td>Cache caps scale with machine RAM (lower on 8 GB / 16 GB Macs)</td></tr>
</tbody></table>
<h2>Large-folder &amp; exFAT external-drive measurements (1.0.76–1.0.84, Dec 2026)</h2>
<table><thead><tr><th>Scenario</th><th>Before</th><th>1.0.84+</th><th>What changed</th></tr></thead><tbody>
<tr><td>48,000–50,000 photos on exFAT volume (Viewer + Workbench)</td><td>~155 s (&gt;2 min)</td><td><strong>&lt;1 s (~0.34 s)</strong></td><td>Eliminated quadratic per-file path lookups on exFAT / NTFS</td></tr>
<tr><td>Double-click one photo in a 150,000-photo folder</td><td>~11 s (internal SSD)</td><td><strong>0.2–0.3 s first frame</strong></td><td>First photo opens immediately; full folder joins in background</td></tr>
<tr><td>Pro Workbench opening 170,000 photos</td><td>~10 s</td><td><strong>~2 s to first photos</strong></td><td>Async folder listing + ask before blink/blur/OCR scan</td></tr>
<tr><td>4 TB USB spinning HDD (exFAT) cold read &amp; reopen</td><td>20 s cold / 17 RAW reads</td><td><strong>14 s cold / 1 read</strong></td><td>PNG, PSD &amp; RAW previews cached in 500 MB local SSD LRU</td></tr>
<tr><td>Reopening Workbench star counts</td><td>Full folder re-read</td><td><strong>Instant</strong></td><td>Remembers read star ratings; re-reads files modified in Lightroom/Bridge</td></tr>
</tbody></table>
<h2>Honest boundaries</h2>
<ul>
<li>These numbers are a baseline on internal SSD with 24 MP synthetic JPEGs. Large 45–60 MP camera RAWs (ARW/RAF/CR3), older Intel Macs and USB spinning drives will measure differently.</li>
<li>On 8 GB and 16 GB Macs, preview and full-image caches automatically cap as a fraction of physical RAM (<code>mem/48</code> preview, <code>mem/24</code> full) and shed distant frames under macOS memory pressure.</li>
<li>For external USB drives and SD cards, see <a href="/en/guides/fast-photo-viewer-external-hard-drive-mac/">how Flipic Lens accelerates external drives with a 500 MB local SSD cache</a>.</li>
</ul>
<h2>Reproduce it on your own photos</h2>
<p>After installing Flipic Lens, run this command in Terminal (point the path at any folder of your own photos):</p>
<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>
<p>It opens the folder, runs 40 rapid steps, slow paging and a 1:1 zoom, prints the <code>BENCH</code> summary and exits without modifying any file.</p>
<p>See what changed recently in the <a href="/en/changelog/">Changelog</a>, compare tools on massive drives at <a href="/en/guides/cull-large-photo-folders-exfat-mac/">100,000+ photos &amp; exFAT drives compared</a>, or view all tools at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ("Why not publish side-by-side benchmark bars against competitors?",
           "Viewers differ widely in thumbnail databases, warm caches and whether they show an embedded preview or full RAW demosaic, making vendor-run competitor charts easy to skew. We publish only reproducible --bench numbers with exact conditions so you can test on your own folder."),
          ("Does it run well on an 8 GB MacBook Air?",
           "Yes. Preview and full-image caches scale down automatically with system memory (about 170 MB preview cap on an 8 GB Mac), and full-resolution originals are decoded only when zoomed in and kept to two frames."),
      ], title_suffix=False, updated="2026-12-13", published="2026-11-22")

guide("zh", "/guides/exif-photo-frame-mac/", "Mac 给照片加 EXIF 参数边框（白边、机身镜头与快门光圈水印）",
      "Mac 加 EXIF 参数边框",
      "在 Mac 上免费给照片加白边、黑边或模糊背景并自动排版 EXIF 相机型号、镜头、焦距、光圈、快门与 ISO，支持单张预览另存和整组批量导出。",
      "一键加白边并自动排版机身、镜头、光圈快门与 ISO，免费支持批量",
      f"""<p>发小红书、朋友圈、Instagram 或做摄影作品集时，很多摄影师习惯给照片加一圈干净的白边或黑边，在底边标出机身、镜头、焦距、光圈、快门和 ISO。在手机上做要来回传图、压缩画质，用 Photoshop 套模板又太慢。在 Mac 上用 <a href="/">Flipic Lens</a>，看图时按一下 <kbd>⇧B</kbd> 就能实时预览并出图，而且完全免费。</p>
<figure>{shot('exif-frame.webp', 'Flipic Lens EXIF 参数相框：圣托里尼照片配上白色留白边框，底边自动排版 SONY ILCE-7M4、FE 35mm F1.4 GM 与拍摄参数')}<figcaption>按 ⇧B 打开加边框条，勾选「拍摄参数」后实时看到排版与导出像素尺寸。</figcaption></figure>
<h2>会自动读取并排版哪些 EXIF 参数？</h2>
<p>勾选「拍摄参数」后，Flipic Lens 直接从照片文件头读取原始 EXIF，不需要手工打字：</p>
<ul>
<li><strong>左侧：</strong>相机型号（例如 <code>SONY ILCE-7M4</code>、<code>Canon EOS R5</code>、<code>NIKON Z 8</code>、<code>FUJIFILM X-T5</code>）与镜头型号（例如 <code>FE 35mm F1.4 GM</code>）。</li>
<li><strong>右侧：</strong>焦距、光圈、快门速度、ISO（例如 <code>35mm · ƒ/8 · 1/2000s · ISO 100</code>）与拍摄日期。</li>
<li><strong>字色自适应：</strong>白底和浅色自选底用深灰/黑字，黑底和深色背景自动切换浅字，不需要手动调对比度。</li>
</ul>
<h2>支持哪些边框比例与背景？</h2>
<ul>
<li><strong>比例：</strong>原比例（等宽留白）、<code>4:5</code>（小红书/Instagram 竖图常用）、<code>1:1</code>、<code>3:4</code>、<code>16:9</code>、<code>9:16</code> 或自定义比例/像素。</li>
<li><strong>背景：</strong>纯白、纯黑、原图高斯模糊背景（竖屏发横图很实用）、或任意自定义颜色。</li>
<li><strong>输出尺寸：</strong>支持保留原尺寸，或直接限定长边（如 2048px / 1440px）另存副本，<strong>原图和 RAW 永远不会被覆盖</strong>。</li>
</ul>
<h2>怎么一次给整组照片批量加 EXIF 参数相框？</h2>
<ol>
<li>单张快速出图：在 Flipic Lens 看图窗口按 <kbd>⇧B</kbd>，挑好比例、底色、边宽并勾选「拍摄参数」，按 <kbd>回车</kbd> 另存一份；下次按 <kbd>⇧B</kbd> 会记住上次的样式。</li>
<li>整组批量出图：先用 <kbd>1–5</kbd> 打星或 <kbd>P</kbd> 标记筛出要发的照片，按 <kbd>⇧⌘C</kbd> 打开「批量转换格式」（或在 <kbd>⌘S</kbd> 导出里）开启边框与拍摄参数，一次输出到指定文件夹。</li>
<li>经常发同一套规格（比如「小红书 4:5 白边 + 长边 2048 + 去 GPS」）的话，在 <a href="/pro/">Pro 导出预设</a> 里存成一条预设，以后按 <kbd>⌥⌘1</kbd> 一步出图。</li>
</ol>
<p>如果想在发样片给客户时顺便加平铺防盗水印或 <code>{{index}}</code> 序号，也可以配合 Flipic Lens 免费的导出水印功能一起使用。看图质检流程见 <a href="/guides/check-focus-histogram-zebra-mac/">Mac 挑片怎么看对焦框、直方图与过曝警示</a>。</p>""",
      howto=["在 Mac 上用 Flipic Lens 打开需要加边框的照片（支持 JPEG、HEIC、PNG 与常见相机 RAW）",
             "按 ⇧B 打开底部「加边框」控制条，勾选「拍摄参数」",
             "选择边框比例（如原比例等宽、4:5 或 1:1）、底色（白、黑、模糊背景或自选）与输出长边尺寸",
             "按回车直接另存为带参数边框的新副本，或在 ⇧⌘C 批量转换中对整个文件夹一键套用"],
      faq=[
          ("给照片加 EXIF 参数边框会改动原图或压缩 RAW 吗？",
           "不会。加边框始终另存为新文件（文件名自动带「-边框」后缀），原 JPEG 和相机 RAW 一个字节都不会改。"),
          ("如果照片之前被微信压过、没有 EXIF 怎么办？",
           "没有拍摄参数时底边不会出现乱码或空白占位，照常生成干净的纯色或模糊留白边框。"),
          ("导出的带边框照片还能去掉 GPS 定位或机身序列号吗？",
           "可以。通过 ⌘S 导出或 ⇧⌘C 批量转换加边框时，可以单独勾选抹掉位置信息和相机/镜头序列号，发到网上更安心。"),
          ("EXIF 参数相框需要买 Pro 吗？",
           "不需要，单张 ⇧B、⌘S 导出和 ⇧⌘C 批量加 EXIF 参数相框全部免费。只有一键保存成多套快捷键导出预设（⌥⌘1–⌥⌘9）属于 Pro。"),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("en", "/en/guides/exif-photo-frame-mac/", "Add an EXIF Photo Frame on Mac (Camera, Lens & Settings Border)",
      "EXIF photo frame on Mac",
      "Add a clean white, black or blurred border with automatic camera, lens, focal length, aperture, shutter speed and ISO EXIF caption on Mac—free, single or batch.",
      "Frame photos with automatic camera, lens and exposure EXIF on Mac",
      f"""<p>When sharing photos on Instagram, portfolios or print proofs, adding a clean white or black border with camera, lens and exposure details along the bottom is a classic touch. Doing it on a phone means AirDropping files back and forth and losing quality; building templates in Photoshop takes too long. In <a href="/en/">Flipic Lens</a> on Mac, press <kbd>⇧B</kbd> while viewing any photo to frame it live and export—completely free.</p>
<figure>{shot('exif-frame-en.webp', 'Flipic Lens EXIF photo frame on a Santorini photo inside a white border showing SONY ILCE-7M4, FE 35mm F1.4 GM, and 35mm f/8 1/2000s ISO 100')}<figcaption>Press ⇧B to open the live border bar, tick Photo info, and see exact export pixel dimensions before saving.</figcaption></figure>
<h2>What EXIF metadata is typeset automatically?</h2>
<p>With Photo info checked, Flipic Lens reads the file header directly—no manual typing:</p>
<ul>
<li><strong>Bottom left:</strong> Camera body (such as <code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>) and lens model (such as <code>FE 35mm F1.4 GM</code>).</li>
<li><strong>Bottom right:</strong> Focal length, aperture, shutter speed, ISO (<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) and date taken.</li>
<li><strong>Automatic contrast:</strong> Dark type on white or light custom borders, light type on black or dark backgrounds.</li>
</ul>
<h2>Supported aspect ratios &amp; backgrounds</h2>
<ul>
<li><strong>Aspect ratios:</strong> Original ratio (even margins), <code>4:5</code> (Instagram portrait), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code>, or any custom ratio/pixel size.</li>
<li><strong>Backgrounds:</strong> White, black, blurred photo fill (great for landscape shots inside a vertical 4:5 frame), or any custom color.</li>
<li><strong>Safe copies:</strong> Keep full resolution or cap the long edge (e.g., 2048px or 1440px). <strong>Originals and RAW files are never overwritten.</strong></li>
</ul>
<h2>Single-shot and batch EXIF framing</h2>
<ol>
<li><strong>Single photo:</strong> Press <kbd>⇧B</kbd> in the viewer, choose ratio, color, margin width and tick Photo info, then press <kbd>Return</kbd> to save a copy. Your last settings are remembered next time.</li>
<li><strong>Whole shoot in one pass:</strong> Filter your keepers with <kbd>1–5</kbd> stars or <kbd>P</kbd>, open Export (<kbd>⌘S</kbd>) or Batch Convert (<kbd>⇧⌘C</kbd>), turn on Border + Photo info, and export to a clean subfolder.</li>
<li><strong>One-key delivery preset:</strong> If you always export the same Instagram spec (e.g. 4:5 white EXIF frame + 2048px + strip GPS), save it as a <a href="/en/pro/">Pro Export Preset</a> and fire it anytime with <kbd>⌥⌘1</kbd>.</li>
</ol>
<p>Before framing your keepers, see how to verify sharpness and exposure in <a href="/en/guides/check-focus-histogram-zebra-mac/">Check focus peaking, AF point, histogram &amp; clipping on Mac</a>.</p>""",
      howto=["Open any photo (JPEG, HEIC, PNG or camera RAW) in Flipic Lens on Mac",
             "Press ⇧B to open the Border bar and check Photo info",
             "Pick an aspect ratio (Original even border, 4:5, 1:1, etc.), background fill (White, Black, Blurred or Custom) and output size",
             "Press Return to save a framed copy, or apply the same EXIF frame to a whole folder in Batch Convert (⇧⌘C)"],
      faq=[
          ("Does adding an EXIF frame modify my original photo or RAW file?",
           "Never. Flipic Lens always writes a new copy (with a border suffix) and leaves your original JPEG or RAW untouched."),
          ("What if a photo has no EXIF metadata?",
           "Flipic Lens skips empty metadata gracefully and renders a clean solid or blurred border without broken placeholders."),
          ("Can I strip GPS location and camera serial numbers when exporting framed photos?",
           "Yes. In Export (⌘S) and Batch Convert (⇧⌘C) you can strip GPS coordinates and camera/lens serial numbers independently while keeping your camera/exposure caption."),
          ("Is the EXIF photo frame free?",
           "Yes. Single framing (⇧B), Export (⌘S) and Batch Convert (⇧⌘C) EXIF frames are all free. Only multi-step saved Export Presets (⌥⌘1–⌥⌘9) are Pro."),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("zh", "/guides/check-focus-histogram-zebra-mac/", "Mac 挑片怎么看对焦框、直方图、焦点峰值与过曝警示",
      "挑片看对焦框与直方图",
      "在 Mac 上不导入 Lightroom 也能看实时 RGB 直方图（H）、过曝红/暗部蓝斑马纹（J）、焦点峰值（K）与索尼/富士相机对焦框（A），免费快速完成技术挑片。",
      "H/J/K/A 四键单图质检：直方图、过曝斑马纹、焦点峰值与相机对焦框",
      f"""<p>拍完几百张 RAW 回到 Mac 上，如果只看缩略图或整张全图，很容易把轻微跑焦、高光死白拉不回来的废片误留进精修文件夹；可为了查这几项专门导入 Lightroom，又得先等半天建预览。在 <a href="/">Flipic Lens</a> 里，打开文件夹直接按 <kbd>H</kbd>、<kbd>J</kbd>、<kbd>K</kbd>、<kbd>A</kbd> 就能在看图窗口里做完一整套摄影技术质检，而且四项全部免费。</p>
<figure>{shot('inspect-suite.webp', 'Flipic Lens 单图摄影质检：左下角 RGB 直方图显示死黑与过曝占比，高光红斜纹、青绿焦点峰值与绿色相机对焦框同屏叠加')}<figcaption>单图窗口同时开启直方图（H）、过曝警示（J）、焦点峰值（K）与相机对焦框（A），顶部可一键改排序或进工作台。</figcaption></figure>
<h2>四个快捷键对应什么质检需求？</h2>
<table><thead><tr><th>快捷键</th><th>工具</th><th>挑片时怎么用</th></tr></thead><tbody>
<tr><td><kbd>H</kbd></td><td>实时 RGB / 亮度直方图</td><td>叠加在角落，底部直接标出死黑占比（<code>S %</code>）和过曝占比（<code>H %</code>），不用猜屏幕亮度是否骗了眼睛。</td></tr>
<tr><td><kbd>J</kbd></td><td>高光 / 暗部斑马纹警示</td><td>高光溢出区域用红色斜纹标出、死黑区域用蓝色斜纹标出，逆光婚纱、雪景、天空云层有没有「死白」一眼看穿。</td></tr>
<tr><td><kbd>K</kbd></td><td>焦点峰值（Focus Peaking）</td><td>用青绿色高亮画面里锐度最高的边缘轮廓，配合连拍快速扫过几十张，立刻看出焦平面落在睫毛、耳朵还是背景墙上。</td></tr>
<tr><td><kbd>A</kbd></td><td>相机原始对焦框（AF Point）</td><td>在画面上画出拍摄瞬间相机锁定的对焦区域，方便复盘到底是对焦偏了还是手抖糊了。</td></tr>
</tbody></table>
<h2>相机对焦框（A）支持哪些品牌与元数据？</h2>
<p>Flipic Lens 会按顺序解析标准与主流相机私有对焦元数据，并且当你按 <kbd>R</kbd> / <kbd>L</kbd> 旋转 90° 后，对焦框、斑马纹和焦点峰值都会自动跟着旋转对齐：</p>
<ul>
<li>标准 EXIF <code>SubjectArea</code>（如 iPhone、部分无反与标准导出文件）</li>
<li>XMP <code>mwg-rs:Regions</code>（区域焦点/主体区域元数据）</li>
<li>Sony MakerNotes（<code>0x2027</code> 对焦位置标签）</li>
<li>Fujifilm MakerNotes（<code>0x1023</code> 对焦像素坐标标签）</li>
</ul>
<h2>配合 100% 放大与多图对比，挑片效率翻倍</h2>
<ul>
<li><strong>按住 <kbd>0</kbd>：</strong>鼠标指在绿色对焦框或人物眼睛上按住 <kbd>0</kbd>，原地放大到 100% 原分辨率看细节，松手瞬间回到全图。</li>
<li><strong><kbd>C</kbd> / <kbd>⇧C</kbd> 并排对比：</strong>连拍两三张拿不准，直接并排同步缩放比较同一块细节；如果需要一次同屏比 5–9 张连拍，可以在 <a href="/pro/">Pro 工作台</a> 里框选最多 9 张自适应铺满对比，右侧独立照片信息栏和直方图会实时跟着当前白框焦点走。</li>
<li><strong><kbd>⇅</kbd> 快捷排序 + 滚轮翻图：</strong>看图右上角随时切按拍摄时间或文件名排序，鼠标移到底部缩略图栏直接滚轮就能翻片。</li>
</ul>
<p>如果是整场活动几百张人像，还可以先按 <kbd>⇧⌘K</kbd> 用 <a href="/guides/burst-closed-eyes-cleanup/">清理模式把闭眼和糊片筛出来</a>，再用 H/J/K/A 精检留下的候选片。</p>""",
      howto=["用 Flipic Lens 双击打开照片文件夹里的任意一张（RAW 或 JPG 均可）",
             "按 H 显示实时 RGB/亮度直方图与死黑/过曝百分比，按 J 开启红蓝过曝暗部斑马纹",
             "按 K 开启青绿焦点峰值检查合焦平面，按 A 叠加相机原始对焦框",
             "将鼠标移至对焦位置按住 0 放大至 100% 复核细节，满意后按 1–5 打星（Lightroom 与 Capture One 直接识别）"],
      faq=[
          ("看直方图、焦点峰值、过曝警示和相机对焦框要付费吗？",
           "不用，H / J / K / A 四项单图质检工具全部免费，包含在开源核心版里。"),
          ("相机 RAW 文件也能显示直方图、焦点峰值和对焦框吗？",
           "可以。直方图、斑马纹和焦点峰值基于当前显示的图像实时计算，对焦框直接读取 RAW 文件头里的 EXIF / MakerNotes（如索尼 ARW、富士 RAF），不修改原文件。"),
          ("为什么有些照片按 A 没有显示对焦框？",
           "部分相机在手动对焦、特定连拍模式或经过剥离 MakerNotes 的后期导出后，文件里不再保留对焦框坐标，此时不会误画假框；可配合 K 焦点峰值和按住 0 放大 100% 检查清晰度。"),
          ("开启这些质检叠加层会不会拖慢翻页？",
           "不会。计算在后台线程完成，切到下一张时立刻取消上一张的旧任务，连按方向键翻页依然跟手。"),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("en", "/en/guides/check-focus-histogram-zebra-mac/", "Check Focus Peaking, Camera AF Point, Histogram & Clipping on Mac",
      "Histogram, peaking & AF point",
      "Check live RGB histogram (H), highlight/shadow clipping zebras (J), focus peaking (K) and camera AF focus point (A) on Mac before importing into Lightroom—free.",
      "Inspect exposure and focus with H/J/K/A before importing to Lightroom",
      f"""<p>Checking a shoot on thumbnails alone lets slightly front-focused frames and unrecoverable blown highlights slip straight into your editing catalog. Importing everything into Lightroom just to verify exposure and sharpness wastes time. With <a href="/en/">Flipic Lens</a>, press <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd> or <kbd>A</kbd> right inside the folder viewer to run a complete technical check—all four overlays are free.</p>
<figure>{shot('inspect-suite-en.webp', 'Flipic Lens single-viewer inspection suite with RGB histogram, red highlight zebras, cyan focus peaking and green camera AF point box')}<figcaption>Live RGB histogram (H), highlight clipping zebras (J), cyan focus peaking (K) and camera AF reticle (A) running directly on a folder of photos.</figcaption></figure>
<h2>Four single-key inspection overlays</h2>
<table><thead><tr><th>Key</th><th>Overlay</th><th>How it helps while culling</th></tr></thead><tbody>
<tr><td><kbd>H</kbd></td><td>Live RGB &amp; luminance histogram</td><td>Shows RGB + luma curves along with exact shadow (<code>S %</code>) and highlight (<code>H %</code>) clipping percentages so bright displays never fool your exposure check.</td></tr>
<tr><td><kbd>J</kbd></td><td>Highlight &amp; shadow clipping zebras</td><td>Paints clipped highlights in red diagonal stripes and crushed shadows in blue—spot blown wedding dresses, skies or snow instantly.</td></tr>
<tr><td><kbd>K</kbd></td><td>Focus peaking</td><td>Highlights the sharpest high-contrast edges in cyan so you can see immediately across a burst whether focus landed on the eye, ear or background.</td></tr>
<tr><td><kbd>A</kbd></td><td>Camera AF point reticle</td><td>Overlays the autofocus box recorded by the camera at capture so you can separate missed AF from motion blur.</td></tr>
</tbody></table>
<h2>Supported AF point metadata</h2>
<p>Flipic Lens reads both standard and camera-specific AF metadata and keeps every overlay aligned when you rotate photos 90°:</p>
<ul>
<li>Standard EXIF <code>SubjectArea</code></li>
<li>XMP <code>mwg-rs:Regions</code></li>
<li>Sony MakerNotes (<code>0x2027</code> focus position)</li>
<li>Fujifilm MakerNotes (<code>0x1023</code> focus pixel coordinates)</li>
</ul>
<h2>Pair with 100% peek and multi-photo compare</h2>
<ul>
<li><strong>Hold <kbd>0</kbd>:</strong> Point right at the green AF box or subject’s eye and hold <kbd>0</kbd> to zoom to 100% at the pointer; release to snap back to fit.</li>
<li><strong><kbd>C</kbd> / <kbd>⇧C</kbd> side-by-side compare:</strong> Put 2 or 4 frames side by side with synced zoom and pan. For heavier bursts, <a href="/en/pro/">Pro Workbench</a> compares up to 9 photos at once with a live Photo Info card and RGB histogram following the active frame.</li>
<li><strong>Quick sort (<kbd>⇅</kbd>) &amp; filmstrip wheel paging:</strong> Switch sort order right from the top-right bar and roll the mouse wheel over the bottom filmstrip to page smoothly.</li>
</ul>
<p>See also <a href="/en/guides/view-raw-files-mac/">how to quickly view RAW files on a Mac</a> and <a href="/en/guides/compare-photos-side-by-side-mac/">how to compare similar photos side by side</a>.</p>""",
      howto=["Double-click any RAW or JPEG in your shoot folder to open it in Flipic Lens",
             "Press H for the live RGB/luminance histogram and J for red/blue highlight and shadow clipping zebras",
             "Press K for cyan focus peaking and A to overlay the camera’s recorded AF focus box",
             "Point at the subject and hold 0 to verify 100% sharpness, then rate keepers 1–5 (written as Lightroom-compatible XMP)"],
      faq=[
          ("Are histogram, focus peaking, clipping warnings and AF point free?",
           "Yes. All four single-viewer overlays (H, J, K, A) are completely free and part of the open-source core."),
          ("Do they work on camera RAW files?",
           "Yes. Histogram, zebras and peaking compute live from the viewed image, and the AF reticle reads EXIF and Sony/Fujifilm MakerNotes straight from the RAW header without touching the file."),
          ("Why does pressing A show no AF box on some photos?",
           "Manual focus shots, certain camera models or exported images whose MakerNotes were stripped don’t store AF coordinates. Flipic Lens omits the box instead of guessing; use focus peaking (K) and hold 0 at 100% instead."),
          ("Do these overlays slow down rapid arrow-key paging?",
           "No. Overlay computation runs asynchronously off the main thread and cancels stale frames immediately when you keep paging."),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("zh", "/guides/match-client-photo-list-mac/", "客户发来一堆照片编号，Mac 怎么一键挑出对应 RAW 原图？",
      "按客户编号清单挑 RAW 原图",
      "婚礼、人像和商业摄影交付最常遇到客户从微信或邮件发来一串照片编号。用 Flipic Lens「按文件名清单挑图」，整段粘贴自动跨扩展名匹配同名 RAW 原图并一键导出。",
      "微信/邮件粘贴客户选片编号，自动跨扩展名匹配同名 RAW 原图导出",
      f"""<p>拍完婚礼、棚拍或商业活动，发给客户的是带水印压缩 JPG 样片，客户在微信里回过来一段文字：「精修选这几张：DSC04218、4252，还有 4317.jpg 和 IMG_0899，一共 45 张」。如果打开访达或者 Lightroom 一个编号一个编号搜，不仅枯燥，还非常容易漏选或选错同名 JPG 而不是 RAW。</p>
<h2>为什么手动搜编号特别容易踩坑？</h2>
<ul>
<li><strong>客户发来的格式五花八门：</strong>有的写全名 <code>DSC04218.JPG</code>，有的只写数字后四位 <code>4252</code>，中间夹杂中文说明、逗号、顿号或换行。</li>
<li><strong>扩展名对不上：</strong>客户看的是 <code>.jpg</code> 样片，但你精修要提取的是文件夹里的 <code>.ARW</code> / <code>.CR3</code> / <code>.NEF</code> / <code>.RAF</code> 原图，直接按完整文件名搜索根本搜不到 RAW。</li>
<li><strong>RAW + JPG 同名成对：</strong>既要不漏掉 RAW，又不想导出重复张数，还得检查客户有没有手打错一个数字导致某张没匹配上。</li>
</ul>
<h2>用 Flipic Lens 一键按文件名清单挑出原图</h2>
<p>在 <a href="/pro/">Flipic Lens Pro</a>（下载即带 7 天完整试用）里，整个流程只要十几秒：</p>
<ol>
<li>用 Flipic Lens 打开存放 RAW 原图的拍摄文件夹（或在工作台选中这场拍摄项目）。</li>
<li>点顶部菜单「照片 › 按文件名清单挑图…」。</li>
<li>把客户发来的整段微信聊天记录、Excel 列或邮件内容<strong>直接粘贴进去</strong>——不需要先手工删掉中文、逗号或 <code>.jpg</code> 后缀，Flipic Lens 会自动提取里面的文件名与编号。</li>
<li>点匹配后，软件自动忽略扩展名差异（把 <code>DSC04218.jpg</code> 精准对应到 <code>DSC04218.ARW</code>，也支持仅用末尾数字如 <code>4252</code> 匹配，并兼容 RAW+JPG 合并对），并清清楚楚列出「命中多少张」以及「哪几个编号没找到」方便立刻核对。</li>
<li>一键「只看命中照片」复查，然后直接「全部标记（P）」、按 <kbd>⇧⌘E</kbd> 选择「当前筛选结果」拷贝到精修文件夹，或按 <kbd>⌘E</kbd> 整批送进 Lightroom / Capture One 开始精修。</li>
</ol>
<h2>发样片前的小技巧：让客户选图零出错</h2>
<ul>
<li>发压缩样片前，可以在 Flipic Lens 的免费导出水印里保留原文件名，或者勾选 <code>{{index}}</code> 自动序号，方便客户按编号回复。</li>
<li>如果是多机位婚礼拍摄，建议先把所有机位用 <a href="/guides/exif-batch-rename-photos-mac/">EXIF 模板批量重命名</a> 统一成「拍摄时间 + 序号」，彻底避免两台机身撞文件名（例如同时出现 <code>DSC01234</code>）。</li>
</ul>
<p>如果是你自己先初筛几百张活动照，见 <a href="/guides/cull-event-photos/">Mac 上怎么挑活动照片</a>；批量挑片工具详见 <a href="/pro/">Flipic Lens Pro 介绍</a>。</p>""",
      howto=["在 Flipic Lens 中打开存放 RAW 原图的拍摄文件夹",
             "打开菜单「照片 › 按文件名清单挑图…」",
             "将客户从微信、飞书或邮件发来的整段照片编号直接粘贴进输入框，无需清理逗号或 .jpg 后缀",
             "确认匹配数量与未命中提示，筛选命中照片并标记（P）、导出（⇧⌘E → 当前筛选结果）或批量送进 Lightroom / Capture One（⌘E）"],
      faq=[
          ("客户只发了后四位数字（比如 4218、4252），没有前缀 DSC 能匹配吗？",
           "能。文件名清单匹配支持完整文件名、去掉扩展名的词干以及末尾编号匹配，同时会标出没匹配到或一拖多的条目供核对。"),
          ("客户清单里写的是 .jpg，能挑出文件夹里的 .ARW / .CR3 / .NEF / .RAF 吗？",
           "可以，这就是核心设计场景：匹配会自动跨扩展名对应到同名 RAW 原图，开启 RAW+JPG 合并显示时也不会算重。"),
          ("按客户文件名清单挑图是免费功能还是 Pro 功能？",
           "属于 Flipic Lens Pro（官网限时价 ¥68 一次买断），但每次下载安装包都自带 7 天完整免费试用，刚好有单子要交片可以直接先试。"),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-23")

guide("en", "/en/guides/match-client-photo-list-mac/", "Match Photos from a Client’s Filename List on Mac (JPG to RAW)",
      "Match client photo list",
      "Paste a client’s filename list or photo numbers from chat on Mac to instantly match and export original RAW files (.ARW, .CR3, .NEF, .RAF) in one click.",
      "Paste client filenames from chat or email to extract matching RAWs",
      f"""<p>Every wedding, portrait and commercial photographer knows this message: you deliver watermarked JPG proofs, and the client replies in email or chat with “Please retouch DSC04218, 4252, 4317.jpg and IMG_0899 (45 total).” Hunting down dozens of files one by one in Finder or Lightroom is tedious, slow and prone to missed frames.</p>
<h2>Why manual filename searching breaks down</h2>
<ul>
<li><strong>Messy client formatting:</strong> Clients mix full names (<code>DSC04218.JPG</code>), trailing digits (<code>4252</code>), commas, bullet points and comments in one paragraph.</li>
<li><strong>Extension mismatch:</strong> Clients read <code>.jpg</code> proofs, while you need the matching <code>.ARW</code>, <code>.CR3</code>, <code>.NEF</code> or <code>.RAF</code> originals for retouching.</li>
<li><strong>Typo risk:</strong> If a client mistypes one digit, manual searches rarely give you a clear unmatched list at the end.</li>
</ul>
<h2>Match and extract RAWs in seconds with Flipic Lens</h2>
<p>In <a href="/en/pro/">Flipic Lens Pro</a> (every download includes a full 7-day trial), the workflow takes seconds:</p>
<ol>
<li>Open your shoot’s RAW folder in Flipic Lens (or pick the shoot project in Workbench).</li>
<li>Choose <strong>Photo › Match from Filename List…</strong>.</li>
<li>Paste the client’s entire email or chat block straight into the box—no need to strip commentary, commas or <code>.jpg</code> extensions.</li>
<li>Flipic Lens automatically matches across extensions (<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>), handles trailing numbers and RAW+JPG pairs, and clearly lists both matched files and any unmatched typos.</li>
<li>Click to filter down to the matched keepers, mark them all (<kbd>P</kbd>), copy the RAWs to a retouch folder (<kbd>⇧⌘E</kbd> → Current filter results), or open the whole batch directly in Lightroom or Capture One (<kbd>⌘E</kbd>).</li>
</ol>
<h2>Two workflow tips before sending proofs</h2>
<ul>
<li>When exporting proof JPGs with Flipic Lens’s free export watermark, keep original filenames or add the <code>{{index}}</code> sequence token so clients can reference exact frames unambiguously.</li>
<li>For multi-camera weddings, run <a href="/en/guides/exif-batch-rename-photos-mac/">EXIF template batch rename</a> first so two bodies never produce colliding numbers like <code>DSC01234</code>.</li>
</ul>
<p>For first-pass culling before sending proofs, see <a href="/en/guides/cull-photos-on-mac/">how to cull hundreds of event photos on a Mac</a>.</p>""",
      howto=["Open your shoot folder containing the original RAW files in Flipic Lens",
             "Select Photo › Match from Filename List… from the menu bar",
             "Paste the client’s raw text list from email, WhatsApp or Slack without cleaning punctuation or .jpg extensions",
             "Review matched vs unmatched items, filter to the matches, then copy out (⇧⌘E → Current filter results) or open the batch in Lightroom / Capture One (⌘E)"],
      faq=[
          ("Does it work if the client only sends the last four digits like 4218 instead of DSC04218.ARW?",
           "Yes. Flipic Lens matches full filenames, stems without extensions, and trailing sequence digits, flagging any unmatched or ambiguous entries clearly."),
          ("Will a list of .jpg filenames match my .ARW, .CR3, .NEF or .RAF RAW files?",
           "Yes—cross-extension matching is built in, and merged RAW+JPG pairs are handled cleanly without duplicates."),
          ("Is Match from Filename List free or Pro?",
           "It is part of Flipic Lens Pro ($12.99 one-time), and every download includes a full 7-day trial so you can test it on a real client delivery first."),
      ], title_suffix=False, updated="2026-12-20", published="2026-11-23")

guide("zh", "/guides/exif-batch-rename-photos-mac/", "Mac 按拍摄日期、相机与焦距批量重命名照片（同步 .xmp）",
      "EXIF 批量重命名同步 .xmp",
      "访达自带改名读不了拍摄时间，还会把 RAW 和 .xmp、实况照片 .MOV 拆散。用 Flipic Lens 免费按 EXIF 变量模板批量重命名，支持前 3 张实时预览并同步改名附属文件。",
      "用 {date} {camera} {focal} 模板免费批量改名，同步 .xmp 与 .MOV",
      f"""<p>婚礼双机位合轨、商业活动按场次归档，或者要把相机默认的 <code>DSC01234.ARW</code> 改成「日期_机身_序号」时，macOS 访达自带的「重新命名」很快就会碰到两个硬伤：</p>
<ul>
<li><strong>读不了 EXIF 拍摄时间与器材参数：</strong>访达只能填死固定文字加序号，按文件修改时间排还常常因为复制拷盘被改乱。</li>
<li><strong>把附属文件拆散：</strong>只选照片改名时，旁边同名的 Lightroom 评分/调色文件 <code>.xmp</code>、以及 iPhone 实况照片的 <code>.MOV</code> 不会跟着改名，改完星级和实况全丢了。</li>
</ul>
<h2>用 Flipic Lens EXIF 模板免费批量重命名</h2>
<p>在 <a href="/">Flipic Lens</a> 里打开文件夹，按 <kbd>⇧⌘B</kbd>（菜单「文件 › 批量重命名…」）就能按拍摄信息一次改完，<strong>完全免费</strong>：</p>
<table><thead><tr><th>变量</th><th>含义</th><th>示例结果</th></tr></thead><tbody>
<tr><td><code>{{date}}</code></td><td>EXIF 拍摄日期（缺 EXIF 自动回落创建日期）</td><td><code>20261123</code></td></tr>
<tr><td><code>{{time}}</code></td><td>EXIF 拍摄时分秒（多机位合轨排序神器）</td><td><code>143508</code></td></tr>
<tr><td><code>{{camera}}</code></td><td>机身型号</td><td><code>ILCE-7M4</code></td></tr>
<tr><td><code>{{focal}}</code></td><td>镜头焦距</td><td><code>35mm</code></td></tr>
<tr><td><code>{{name}}</code></td><td>保留原文件名词干</td><td><code>DSC04218</code></td></tr>
<tr><td><code>{{seq}}</code></td><td>自动补零递增序号（支持起始编号）</td><td><code>001</code>、<code>002</code></td></tr>
</tbody></table>
<h2>5 套常用摄影预设 + 实时预览，不怕改坏</h2>
<ol>
<li>按 <kbd>⇧⌘B</kbd> 打开批量重命名窗口，可以直接点内置的 5 套常用摄影模板（如 <code>{{date}}_{{seq}}</code>、<code>{{date}}_{{time}}_{{seq}}</code>、<code>{{date}}_{{camera}}_{{seq}}</code>、<code>{{date}}_{{focal}}_{{seq}}</code>），也可以自由组合变量，或者只填一个纯前缀自动编号。</li>
<li>窗口下方实时列出<strong>前 3 张改名前后的完整对照</strong>，确认格式无误再点应用。</li>
<li>遇到重名会自动安全避让，绝不覆盖已有文件；同名的 <code>.xmp</code> 评分/修图附属文件和实况照片 <code>.MOV</code> 会同步改成一致的新文件名（在 <a href="/pro/">Pro</a> 中还可以自定义关联 <code>.dop</code>、<code>.pp3</code> 等更多后期附属文件）。</li>
</ol>
<p>改完名配合 <a href="/guides/star-rating-lightroom/">Lightroom 互通打星</a> 或 <a href="/guides/match-client-photo-list-mac/">按客户文件名清单挑图</a>，整套交付链路清晰不会撞号。</p>""",
      howto=["在 Flipic Lens 中打开要整理的照片文件夹，先用右上角 ⇅ 按拍摄时间或你需要的顺序排好",
             "按 ⇧⌘B 打开「批量重命名」对话框",
             "选择内置摄影模板或输入 {date}、{time}、{camera}、{focal}、{name}、{seq} 自由组合",
             "核对下方前 3 张实时预览结果后点确定，照片与同名 .xmp / .MOV 会同步改名"],
      faq=[
          ("批量重命名会自动同步 RAW 旁边的 .xmp 文件吗？",
           "会。无论免费版还是 Pro，同名的 .xmp 与实况照片 .MOV 都会跟着照片一起改名，Lightroom 和 Capture One 里的星级与调色不会断链。"),
          ("如果文件夹里混有截图或没有 EXIF 的 PNG 怎么办？",
           "缺少 EXIF 拍摄日期时自动回落文件创建日期，缺少相机或焦距标签的占位段会自动省略，不会拼出多余的下划线或空字段。"),
          ("多机位照片怎么按实际拍摄顺序统一编号？",
           "先在看图窗口右上角点 ⇅ 选「按拍摄时间」排序，再按 ⇧⌘B 用 {date}_{time}_{camera}_{seq} 模板一次改名即可。"),
          ("EXIF 模板批量重命名收费吗？",
           "完全免费，包含在 Flipic Lens 开源核心版中。"),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("en", "/en/guides/exif-batch-rename-photos-mac/", "Batch Rename Photos by EXIF Date, Camera & Focal Length on Mac",
      "EXIF batch rename on Mac",
      "Finder’s batch rename can’t read EXIF capture time or camera models and breaks .xmp and Live Photo .MOV pairs. Rename photos with {date}, {camera}, {focal} and {seq} tokens for free in Flipic Lens.",
      "Free EXIF template rename keeping .xmp and Live Photo .MOV in sync",
      f"""<p>Merging two camera bodies from a wedding, archiving commercial shoots by date, or turning generic <code>DSC01234.ARW</code> files into clean names quickly exposes two flaws in macOS Finder’s built-in Rename tool:</p>
<ul>
<li><strong>No EXIF access:</strong> Finder cannot read Date Taken, camera body or focal length, and file modification times change whenever files are copied across drives.</li>
<li><strong>Broken sidecars:</strong> Renaming RAW files in Finder leaves companion Lightroom <code>.xmp</code> sidecars and iPhone Live Photo <code>.MOV</code> clips behind, breaking ratings and edits.</li>
</ul>
<h2>Free EXIF template batch rename in Flipic Lens</h2>
<p>Open any folder in <a href="/en/">Flipic Lens</a> and press <kbd>⇧⌘B</kbd> (File › Batch Rename…)—completely free:</p>
<table><thead><tr><th>Token</th><th>Meaning</th><th>Example</th></tr></thead><tbody>
<tr><td><code>{{date}}</code></td><td>EXIF capture date (falls back to creation date)</td><td><code>20261123</code></td></tr>
<tr><td><code>{{time}}</code></td><td>EXIF capture time HHMMSS (great for multi-camera sync)</td><td><code>143508</code></td></tr>
<tr><td><code>{{camera}}</code></td><td>Camera model</td><td><code>ILCE-7M4</code></td></tr>
<tr><td><code>{{focal}}</code></td><td>Focal length</td><td><code>35mm</code></td></tr>
<tr><td><code>{{name}}</code></td><td>Original filename stem</td><td><code>DSC04218</code></td></tr>
<tr><td><code>{{seq}}</code></td><td>Zero-padded sequence number</td><td><code>001</code>, <code>002</code></td></tr>
</tbody></table>
<h2>Five presets, live preview and companion sidecar sync</h2>
<ol>
<li>Press <kbd>⇧⌘B</kbd> and pick one of five built-in photography presets (such as <code>{{date}}_{{seq}}</code>, <code>{{date}}_{{time}}_{{seq}}</code>, <code>{{date}}_{{camera}}_{{seq}}</code>) or compose your own template. Plain prefixes still auto-number just like before.</li>
<li>Check the live preview of the first 3 files before touching disk.</li>
<li>Name collisions are avoided safely, and matching <code>.xmp</code> sidecars and Live Photo <code>.MOV</code> files rename in lockstep (<a href="/en/pro/">Pro</a> also lets you link custom sidecars like <code>.dop</code> and <code>.pp3</code>).</li>
</ol>
<p>Pair with <a href="/en/guides/match-client-photo-list-mac/">matching client filename lists</a> so two cameras from the same event never collide on delivery.</p>""",
      howto=["Open your photo folder in Flipic Lens and sort by Capture Date using the top-right ⇅ sort menu",
             "Press ⇧⌘B to open Batch Rename",
             "Pick a preset or combine {date}, {time}, {camera}, {focal}, {name} and {seq} tokens",
             "Verify the live 3-file preview and confirm; companion .xmp and .MOV sidecars rename together"],
      faq=[
          ("Will batch renaming keep my Lightroom .xmp sidecars linked to my RAW files?",
           "Yes. Companion .xmp files and Live Photo .MOV clips automatically receive the exact same new base name."),
          ("What happens if a folder contains screenshots or PNGs without EXIF?",
           "Missing EXIF capture dates fall back to file creation date, and missing camera/focal tokens are omitted cleanly without ugly double separators."),
          ("Is EXIF template batch rename free?",
           "Yes, it is completely free in both the website version and the Mac App Store version."),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("zh", "/guides/cube-lut-preview-photos-mac/", "Mac 上怎么实时套用 .cube 3D LUT 与胶片滤镜看图和批量导出",
      "Mac 套用 .cube LUT 看图导出",
      "在 Mac 上不用进 Lightroom 或达芬奇，直接给 JPG 和相机 RAW 实时预览十款胶片滤镜或自定义 .cube 3D LUT，支持强度/颗粒/光晕调节与整组批量导出。",
      "⇧F 实时预览胶片色与自定义 .cube 3D LUT，不伤原图，一键批量导出",
      f"""<p>手里存了一堆富士胶片模拟、索尼 S-Log/创意风格或者达芬奇导出的 <code>.cube</code> 3D LUT，想直接套在一组静物或旅拍照片上看看成片氛围、甚至顺手导出一批直出图，过去只能先导入 Lightroom 建配置文件，或者拉进 Photoshop / 达芬奇一张张处理。在 <a href="/">Flipic Lens</a> 里按 <kbd>⇧F</kbd>，看图翻页时就能实时套色并整批导出，而且原图一个字节都不改。</p>
<figure>{shot('film.webp', 'Flipic Lens 胶片滤镜面板：十款胶片效果缩略图预览与强度、颗粒、光晕滑块')}<figcaption>按 ⇧F 打开胶片滤镜面板，每格都是当前照片的真实套色缩略图，翻到下一张效果持续保持。</figcaption></figure>
<h2>十款内置胶片滤镜 + 自定义 .cube 3D LUT</h2>
<ul>
<li><strong>免费内置 2 款：</strong>「暖调人像」和「经典黑白」直接免费使用，开箱即可调强度、颗粒与光晕。</li>
<li><strong>Pro 解锁全部 10 款 + 导入自定义 <code>.cube</code>：</strong>包含日常暖色、浓郁反转片、清冷薄荷、细腻鲜艳、电影夜色、纪实灰调、柔和黑白、粗颗粒黑白，并支持直接导入任意标准 3D <code>.cube</code> LUT 文件（17 / 33 / 64 / 65 级全部兼容，超过 64 级自动高质量重采样）。下载后自带 7 天免费试用。</li>
</ul>
<h2>高效翻片预览与批量套色导出</h2>
<ol>
<li>看图时按 <kbd>⇧F</kbd> 打开面板，点缩略图切换胶片或点「导入 .cube…」加载自己的 LUT，下面拖滑块调强度（颗粒与光晕也可独立调节）。</li>
<li>继续按 <kbd>←</kbd> <kbd>→</kbd> 翻看整组照片：选中的滤镜/LUT 会一路保持；按住 <kbd>\\</kbd> 随时对比原图，按 <kbd>G</kbd> 快速开关，按 <kbd>,</kbd> / <kbd>.</kbd> 切换上一款或下一款。</li>
<li>想保留成片时：单张直接点「另存一份…」（完整保留 EXIF、图说与 GPS），整批导出在 <kbd>⌘S</kbd> 导出、<kbd>⇧⌘C</kbd> 批量转换或 <a href="/pro/">Pro 导出预设（⌥⌘1–⌥⌘9）</a> 里勾选对应胶片/LUT，一次全部输出。</li>
</ol>
<p>导出时还可以叠加 <a href="/guides/exif-photo-frame-mac/">EXIF 参数相框（⇧B）</a> 与水印，一步完成发图前的所有处理。</p>""",
      howto=["用 Flipic Lens 打开照片文件夹，按 ⇧F 打开胶片滤镜面板",
             "点击内置胶片缩略图，或点击导入自己的 17/33/64/65 级 .cube 3D LUT 文件",
             "调节强度、颗粒和光晕滑块，按 ← → 翻看整组照片实时效果（按住 \\ 对比原图）",
             "点击「另存一份…」保存单张，或在 ⇧⌘C 批量转换与导出预设中对整组照片批量套用导出"],
      faq=[
          ("导入的 .cube 3D LUT 支持哪些尺寸？会改坏原图吗？",
           "支持标准 3D .cube 文件（常见的 17、33、64、65 级均可，超过 64 级自动重采样到 Metal/CoreImage 64 级上限）。预览完全非破坏性，原图和 RAW 永远不会被修改。"),
          ("视频、GIF 动图和 HDR 照片会套用滤镜吗？",
           "不会，Flipic Lens 会自动跳过视频、动图与 HDR 照片，避免色彩空间映射失真。"),
          ("哪些胶片滤镜免费，哪些需要 Pro？",
           "「暖调人像」和「经典黑白」永久免费；其余八款胶片滤镜和导入自定义 .cube 3D LUT 属于 Pro（一次买断，下载安装包自带 7 天完整试用）。"),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("en", "/en/guides/cube-lut-preview-photos-mac/", "Preview & Batch Export Photos with .cube 3D LUTs on Mac",
      "Preview .cube LUTs on Mac",
      "Preview built-in film looks or your own 17/33/64/65-point .cube 3D LUTs live while paging through JPGs and RAWs on Mac, with non-destructive Strength/Grain sliders and batch export.",
      "Apply film looks or custom .cube 3D LUTs live on Mac without touching originals",
      f"""<p>If you collect Fujifilm film recipes, Sony Look LUTs or DaVinci Resolve <code>.cube</code> files and want to preview how they look across a folder of stills—or batch-export a graded set—you usually have to wrap them into Lightroom profiles or load them into Photoshop one by one. In <a href="/en/">Flipic Lens</a>, press <kbd>⇧F</kbd> to preview film looks and custom <code>.cube</code> 3D LUTs live as you page through a shoot, without touching your originals.</p>
<figure>{shot('film-en.webp', 'Flipic Lens Film Looks panel showing live photo swatches with Strength, Grain and Halation sliders')}<figcaption>Press ⇧F to compare swatches of the current photo; the look stays active as you page through the whole shoot.</figcaption></figure>
<h2>Ten built-in film looks + custom .cube 3D LUT import</h2>
<ul>
<li><strong>Free built-in looks:</strong> Warm Portrait and Classic B&amp;W are completely free, including Strength, Grain and Halation sliders.</li>
<li><strong>Pro unlocks all 10 looks + custom <code>.cube</code> import:</strong> Adds Everyday Warm, Rich Slide, Cool Mint, Fine Color, Cinema Night, Muted Gray, Soft B&amp;W and Coarse B&amp;W, plus importing your own 3D <code>.cube</code> LUTs (17, 33, 64 and 65-point tables supported; grids above 64 resample cleanly). Everything is unlocked during the 7-day trial.</li>
</ul>
<h2>Live shoot preview and batch export</h2>
<ol>
<li>Press <kbd>⇧F</kbd> in the viewer, pick a swatch or import your <code>.cube</code> file, and dial in Strength, Grain and Halation.</li>
<li>Page through the folder with <kbd>←</kbd> <kbd>→</kbd> while the look stays on. Hold <kbd>\\</kbd> anytime to peek at the original, press <kbd>G</kbd> to toggle on/off, and <kbd>,</kbd> / <kbd>.</kbd> to cycle looks.</li>
<li>Click Save a Copy… for a single photo (EXIF, captions and GPS stay intact), or apply any built-in look or imported <code>.cube</code> LUT across a folder via Export (<kbd>⌘S</kbd>), Batch Convert (<kbd>⇧⌘C</kbd>) or <a href="/en/pro/">Pro Export Presets (⌥⌘1–⌥⌘9)</a>.</li>
</ol>
<p>You can even combine a film look or LUT with an <a href="/en/guides/exif-photo-frame-mac/">EXIF photo frame (⇧B)</a> and watermark in a single export pass.</p>""",
      howto=["Open your shoot folder in Flipic Lens and press ⇧F to open the Film Looks panel",
             "Pick a built-in look or import a 17/33/64/65-point .cube 3D LUT file",
             "Adjust Strength, Grain and Halation and page through the shoot with ← → (hold \\ to compare with the original)",
             "Click Save a Copy… for one photo, or apply the look/LUT to a whole folder in Batch Convert (⇧⌘C) or Export Presets"],
      faq=[
          ("Which .cube 3D LUT sizes are supported, and are originals modified?",
           "Standard 3D .cube files (17, 33, 64 and 65-point cubes) work directly; grids larger than 64 resample automatically. Previewing is 100% non-destructive and never alters your JPEG or RAW originals."),
          ("Are videos, animated GIFs and HDR photos affected?",
           "No. Flipic Lens automatically skips videos, animated images and HDR photos to avoid color-space clipping."),
          ("Which film looks are free and which need Pro?",
           "Warm Portrait and Classic B&W are free forever. The other eight looks and custom .cube 3D LUT import are Pro ($12.99 one-time, with a full 7-day trial in every download)."),
      ], title_suffix=False, updated="2026-11-23", published="2026-11-23")

guide("zh", "/guides/fix-wrong-image-extension-mac/", "Mac 访达不显示 JPG 缩略图？豆包/网页图片实际是 PNG 或 WebP 一键修复",
      "Mac 访达不显示假 JPG 缩略图",
      "豆包、即梦、小红书或微信网页保存的图片经常后缀是 .jpg，但实际内容是 PNG 或 WebP，导致 Mac 访达只显示通用 JPG 图标、Photoshop 报错。用 Flipic Lens 免费一键检测并批量修复。",
      "一键检测并无损修正 PNG/WebP 伪装的 .jpg，立刻恢复 Mac 访达缩略图",
      f"""<p>用豆包、即梦、Midjourney 或者从网页保存图片到 Mac，经常遇到一整个文件夹里的 <code>.jpg</code> 在访达里<strong>全都不显示缩略图</strong>，只剩一张空白的通用 JPG 文档图标；拖进 Photoshop 还会弹出「无法完成请求，因为找到了未知或无效的 JPEG 标记类型」。</p>
<h2>为什么 Mac 访达显示不出缩略图？</h2>
<p>并不是图片坏了，而是<strong>文件后缀和实际图像格式不符</strong>——很多 AI 绘图工具或图床实际下发的是 <code>PNG</code>（文件头 <code>89 50 4E 47</code>）或 <code>WebP</code>（文件头 <code>RIFF…WEBP</code>），下载时却顺手命名成了 <code>.jpg</code>。</p>
<p>macOS 访达生成缩略图时依赖系统的 <code>QLThumbnailGenerator</code>，先按后缀 <code>.jpg</code> 调用 JPEG 解码器，读到 PNG/WebP 数据直接失败（返回 <code>QLThumbnailErrorDomain error 0</code>），于是只能退回通用 JPG 图标。无论默认看图软件是系统「预览」还是其他软件，都会出现同样的问题。</p>
<h2>用 Flipic Lens 免费一键修复（单张 + 整文件夹批量）</h2>
<p><a href="/">Flipic Lens</a> 1.0.63 起内置免费「错误图片后缀检测与修复」，只读每张图文件头前 32 字节（几百张只需几十毫秒，跳过所有相机 RAW 与视频零误报）：</p>
<ol>
<li><strong>单张打开即修：</strong>双击文件夹里任意一张「假 JPG」，Flipic Lens 正常显示画面的同时，会在顶部弹出一条轻提示（照片信息栏 <kbd>I</kbd> 与右键菜单也会同步标出），点一下「修正为 .png」即可无损改名，回到访达缩略图立刻出现。</li>
<li><strong>整文件夹批量修复：</strong>点顶部轻提示里的「修复整个文件夹…」，或在菜单栏打开「工具 › 修复错误的图片后缀…」（Pro 工作台同样可用），一次列出文件夹里所有错配文件（支持 PNG / JPEG / WebP / GIF / HEIC / AVIF / TIFF 互相检测）。</li>
<li><strong>两种修复方式按需选：</strong>
<ul>
<li><strong>修正为真实后缀（推荐，无损最快）：</strong>只改后缀（如 <code>.jpg → .png</code>），不重新压缩、不损画质，重名自动避让并保留创建时间、访达标签与同名 <code>.xmp</code> / <code>.MOV</code>。</li>
<li><strong>转为真正的 JPEG（保留 <code>.jpg</code> 文件名）：</strong>如果你要把图传给只收 JPG 的平台，可以一键重编码为标准 JPEG（质量 92%，带透明通道的 PNG 自动铺白底不变黑），保留 EXIF 与访达标签，访达缩略图同样立刻恢复。</li>
</ul></li>
</ol>
<p>另外，如果之后你需要给修复好的照片批量转格式或按 EXIF 批量改名，见 <a href="/guides/heic-to-jpg-mac/">Mac 批量转 JPG</a> 与 <a href="/guides/exif-batch-rename-photos-mac/">EXIF 模板批量重命名</a>。</p>""",
      howto=["用 Flipic Lens 打开访达里不显示缩略图的图片文件夹（或双击其中一张图片）",
             "看到顶部提示「实际为 PNG（后缀是 .jpg）」时，单张直接点「修正为 .png」",
             "整个文件夹有多张错配图时，点「修复整个文件夹…」或菜单「工具 › 修复错误的图片后缀…」",
             "选择「修正为真实后缀（无损）」或「转为真正的 JPEG（保留 .jpg）」，点开始修复后回到访达即可看到全部缩略图"],
      faq=[
          ("为什么换了默认看图软件后，这些图上显示的是该软件的 JPG 图标？",
           "访达生成缩略图失败时，会回退显示「该后缀默认打开软件」的文档图标。并不是看图软件弄坏了缩略图，只要把假后缀修正为真实格式或转为真 JPEG，缩略图就会立刻恢复。"),
          ("把 .jpg 改成 .png 会不会损失画质？",
           "完全不会。文件本来就是 PNG 编码，修正后缀只是把文件名改对，不重新压缩，一个像素都不会变。"),
          ("批量扫描会不会误改我的相机 RAW（ARW / CR3 / NEF / DNG）？",
           "不会。检测逻辑会明确跳过所有相机 RAW 和视频文件，只检查常见静图格式的文件头魔数。"),
          ("这个功能收费吗？",
           "完全免费，包含在 Flipic Lens 开源核心版里，不需要买 Pro。"),
      ], title_suffix=False, updated="2026-11-24", published="2026-11-24")

guide("en", "/en/guides/fix-wrong-image-extension-mac/", "Fix Missing JPG Thumbnails in Mac Finder (Fake .jpg Fix)",
      "Fix missing Finder JPG thumbnails",
      "JPG thumbnails missing in Mac Finder or Photoshop says invalid JPEG marker? Batch-detect and fix PNG/WebP files saved as .jpg for free with Flipic Lens.",
      "Detect and fix PNG/WebP files saved as .jpg so Mac Finder thumbnails work again",
      f"""<p>Images saved from AI generators or web downloads often end in <code>.jpg</code> even though the file inside is actually <code>PNG</code> or <code>WebP</code>. In macOS Finder, those files refuse to show image previews—displaying only a generic JPG document icon—and Photoshop fails to open them with “an unknown or invalid JPEG marker type is found.”</p>
<h2>Why macOS Finder fails to generate thumbnails</h2>
<p>Finder’s thumbnail service (<code>QLThumbnailGenerator</code>) chooses its decoder from the file extension first. When a file named <code>.jpg</code> starts with PNG (<code>89 50 4E 47</code>) or WebP (<code>RIFF…WEBP</code>) magic bytes, macOS fails with <code>QLThumbnailErrorDomain error 0</code> and falls back to the default app’s generic JPG icon.</p>
<h2>Fix one photo or an entire folder for free in Flipic Lens</h2>
<p>Starting in 1.0.63, <a href="/en/">Flipic Lens</a> includes free mismatched-extension detection and batch repair. It inspects only the first 32 header bytes (scanning hundreds of files in milliseconds while safely skipping all camera RAW and video files):</p>
<ol>
<li><strong>Fix on sight while viewing:</strong> Double-click any broken <code>.jpg</code>. Flipic Lens displays the image normally and shows a dismissible banner at the top (plus an inline card in Photo Info <kbd>I</kbd> and the right-click menu). Click <strong>Rename to .png</strong> for an instant lossless fix.</li>
<li><strong>Batch-fix a whole folder:</strong> Click <strong>Fix Folder…</strong> on the banner or choose <strong>Tools › Fix Mismatched Extensions…</strong> (also available in Workbench) to list every mismatched PNG, JPEG, WebP, GIF, HEIC, AVIF or TIFF file in the folder.</li>
<li><strong>Choose lossless rename or real JPEG:</strong>
<ul>
<li><strong>Rename to actual extension (recommended, lossless):</strong> Changes only the extension (<code>.jpg → .png</code>) with zero recompression, collision-safe naming, and synchronized <code>.xmp</code> / <code>.MOV</code> sidecars. Finder thumbnails appear immediately.</li>
<li><strong>Convert to real JPEG (keep <code>.jpg</code> filename):</strong> Re-encodes to standard JPEG (92% quality, automatically flattening transparent PNG backgrounds to white) while preserving EXIF and Finder tags.</li>
</ul></li>
</ol>
<p>Need to convert real HEIC folders to JPG too? See <a href="/en/guides/batch-convert-heic-to-jpg-mac/">how to batch convert HEIC to JPG on Mac</a>.</p>""",
      howto=["Open a folder with missing JPG thumbnails in Flipic Lens on Mac",
             "Click Rename to .png on the top banner for a single file, or choose Tools › Fix Mismatched Extensions… for the whole folder",
             "Pick Rename to actual extension (lossless) or Convert to real JPEG (keep .jpg filename)",
             "Click Fix Selected—macOS Finder immediately renders thumbnails for every repaired photo"],
      faq=[
          ("Why do the broken JPG files show my viewer app’s icon instead of a photo preview?",
           "Whenever macOS QuickLook fails to decode a thumbnail, Finder falls back to the generic document icon of whichever app is set as default for .jpg. Fixing the extension or converting to real JPEG restores previews immediately."),
          ("Does renaming .jpg to .png reduce image quality?",
           "Not at all. The pixels are already PNG—renaming only fixes the file extension with zero recompression."),
          ("Will batch scanning ever touch my camera RAW files (ARW, CR3, NEF, DNG)?",
           "No. All camera RAW formats and videos are explicitly excluded from mismatch detection."),
          ("Is Fix Mismatched Extensions free?",
           "Yes, it is completely free in the open-source core of Flipic Lens."),
      ], title_suffix=False, updated="2026-11-24", published="2026-11-24")

guide("en", "/en/guides/cull-large-photo-folders-exfat-mac/", "Best Mac Photo Viewer for 100,000+ Photos & exFAT Drives (2026 Comparison)",
      "100,000+ photos & exFAT drives compared",
      "Comparing Flipic Lens, Photo Mechanic, Adobe Bridge, FastRawViewer and Lightroom Classic when opening 50,000–170,000 photos on an exFAT or NTFS external drive on Mac.",
      "How Mac culling tools handle 50,000–170,000 photos on exFAT & external hard drives",
      f"""<p>Most Mac photo viewers feel fast on a folder of 200 JPEGs on an internal SSD. Put 50,000 to 170,000 photos into one folder on an exFAT or NTFS external drive and the picture changes completely: directory scans stall for minutes, thumbnails go black, or background indexing saturates USB bandwidth before you see the first frame.</p>
<p>This guide compares how <strong><a href="/en/">Flipic Lens</a> (1.0.84–1.0.87)</strong>, <strong>Photo Mechanic / Plus</strong>, <strong>Adobe Bridge</strong>, <strong>FastRawViewer</strong>, <strong>Lightroom Classic</strong> and <strong>macOS Finder</strong> approach massive folders and external hard drives—so you can pick the right tool for your archive or multi-day shoot.</p>
<h2>Side-by-side comparison for large folders &amp; external drives</h2>
<table><thead><tr><th>Capability</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>
<tr><td>Catalog / import required</td><td>No (direct folder)</td><td>No (Plus adds optional catalog for 1M+ photos)</td><td>No (direct folder)</td><td>No (direct folder)</td><td>Yes (catalog import required)</td></tr>
<tr><td>exFAT / NTFS large-folder listing</td><td>50,000 photos in &lt;1 s (avoids per-file path lookups); 150k first frame in 0.2–0.3 s; 170k Workbench in ~2 s</td><td>Fast embedded-preview reader; Camera Bits recommends SSDs for raw 100k folders or Plus catalogs</td><td>Folder browser; Adobe recommends local SSDs for active work over slow external drives</td><td>Direct folder &amp; embedded/RAW reader; paid license</td><td>Fast after import, but initial catalog import &amp; preview build take time</td></tr>
<tr><td>External drive preview cache</td><td>Built-in 500 MB local Mac SSD LRU cache + 4 MB RAW prefix scan + single-lane sequential I/O</td><td>Configurable Disk Cache, Sort Cache &amp; RAM Cache (avoid oversizing disk cache on startup)</td><td>Central Cache on system drive + optional Export Cache to Folder for portable drives</td><td>Configurable RAM &amp; RAW decode threads</td><td>Catalog Previews stored beside the catalog (local SSD recommended)</td></tr>
<tr><td>Reopening star counts on large folders</td><td>Workbench remembers read star counts immediately; re-reads files edited in Lightroom/Bridge</td><td>Reads XMP/IPTC metadata; Plus indexes metadata in database</td><td>Reads from Central/Folder cache and XMP</td><td>Reads XMP sidecars per folder</td><td>Instant inside catalog once imported</td></tr>
<tr><td>Date-range filter on 100k+ folders</td><td>Built-in (<kbd>⇧D</kbd>) by modified/created/added + presets (Today, 7d, 30d, This Year), instant</td><td>Sort/filter/search in contact sheet and Plus catalog</td><td>Filter panel (date created/modified, file type, rating)</td><td>Folder browsing &amp; sort; date-range filter not listed on official site</td><td>Library Filter bar by Capture Date</td></tr>
<tr><td>Background AI / text scan behavior</td><td>Asks first above 10,000 internal / 3,000 external photos; can scan filtered subset only</td><td>No built-in blink/blur AI scan listed on official site</td><td>No built-in blink/blur AI scan listed on official site</td><td>No built-in blink/blur AI scan listed on official site</td><td>Assisted Culling in Library / Import window</td></tr>
<tr><td>Pricing model</td><td>Free MIT core; optional one-time Pro ({SIZE})</td><td>Paid (subscription or perpetual)</td><td>Free</td><td>Paid license</td><td>Subscription</td></tr>
</tbody></table>
<h2>Why exFAT &amp; NTFS external drives break normal Mac viewers</h2>
<p>In late 2026 we debugged real photographer archives up to 170,000 photos on 4 TB USB exFAT drives on macOS 26 and 27. Four system-level traps turned out to be the real culprits behind multi-minute freezes and black thumbnails:</p>
<ol>
<li><strong>Quadratic directory lookups on exFAT / NTFS:</strong> Calling macOS directory enumeration with hidden-file skipping or running per-file path lookups (<code>statfs</code>, <code>faccessat</code> via <code>standardizedFileURL</code>) forces non-APFS drivers into linear filename scans on every entry—turning 50,000 files into over two minutes (or hours on 170,000 files). Flipic Lens 1.0.77–1.0.84 eliminated those per-file calls in both the Viewer and Workbench, cutting 50,000-photo exFAT listing from ~155 s to under 1 second.</li>
<li><strong>Blocking the first photo behind full-folder scanning:</strong> Opening one picture in a 150,000-photo folder used to freeze for ~11 seconds waiting for the folder list. Flipic Lens now displays the clicked photo in 0.2–0.3 s while the full folder joins in the background; the Pro Workbench opens 170,000 photos in ~2 seconds.</li>
<li><strong>Unwanted background scans on giant drives:</strong> Auto-running closed-eye, blur, burst or OCR indexing across 100,000 external-drive files will saturate any USB disk. Since 1.0.82, Flipic Lens automatically pauses above 3,000 external (10,000 internal) photos and asks whether to scan only your current filtered slice—such as photos from the last 7 days (<kbd>⇧D</kbd>) or 3+ stars—or skip scanning altogether.</li>
<li><strong>macOS cached zero-reads on some exFAT volumes:</strong> On newer macOS releases, certain external exFAT drives occasionally return all-zero bytes from the OS file cache even though the file is healthy. Flipic Lens 1.0.80 detects zero-filled reads and automatically retries with <code>F_NOCACHE</code> instead of displaying a black frame.</li>
</ol>
<h2>Where each tool wins</h2>
<ul>
<li><strong>Choose Flipic Lens</strong> if you plug in a huge exFAT/NTFS archive drive or multi-day shoot folder on a Mac, want photos on screen in under 2 seconds with zero catalog setup, want 500 MB automatic local SSD preview caching, remembered Workbench star counts and instant <kbd>⇧D</kbd> date-range filtering, and prefer free MIT software (with an optional one-time Pro upgrade).</li>
<li><strong>Choose Photo Mechanic / Photo Mechanic Plus</strong> if you ingest cards on deadline, write IPTC captions/keywords at scale, deliver straight to FTP/galleries, or need a cross-drive database indexing 1,000,000+ assets across many folders.</li>
<li><strong>Choose Adobe Bridge</strong> if you want a free browser tightly tied to Camera Raw, deep metadata/keyword templates and Creative Cloud batch automation—ideally keeping active projects on a fast SSD or exporting folder caches.</li>
<li><strong>Choose FastRawViewer</strong> if your main bottleneck is judging true pre-demosaic RAW sensor histograms and highlight recovery headroom before opening a converter.</li>
<li><strong>Choose Lightroom Classic</strong> once you are ready to develop, mask and maintain a long-term catalog; culling first in Flipic Lens keeps rejected RAWs out of the catalog while bringing standard XMP ratings along.</li>
</ul>
<p>See the exact numbers and CLI reproduction command in <a href="/en/guides/mac-photo-viewer-benchmark/">Flipic Lens speed &amp; memory benchmark</a>, read our <a href="/en/guides/fast-photo-viewer-external-hard-drive-mac/">external drive troubleshooting guide</a>, or compare multi-camera export workflows in <a href="/en/guides/multi-camera-raw-jpg-culling-export-mac/">Multi-Camera RAW+JPG Culling &amp; Selective Export on Mac</a>. Full lineup: <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ("Why does a 50,000-photo folder on an exFAT drive open so slowly on Mac?",
           "On exFAT, FAT and NTFS volumes, per-file path lookups such as statfs, faccessat or hidden-file attribute checks scale linearly per directory entry, turning tens of thousands of photos into minutes of I/O. Avoiding per-file path probes and caching previews to the Mac’s internal SSD reduces listing to under a second."),
          ("Can Flipic Lens open 170,000 photos without importing them into a catalog?",
           "Yes. Flipic Lens never imports or builds a catalog. Double-clicking one photo in a 150,000-photo folder shows it in 0.2–0.3 s while the rest loads in the background, and the Pro Workbench opens 170,000 photos in about 2 seconds."),
          ("Will Flipic Lens automatically start AI blink or OCR scanning on my 100,000-photo archive?",
           "No. Above 10,000 photos on an internal drive or 3,000 on an external drive, Flipic Lens asks before running closed-eye, blur, burst or text scans, and lets you scan only a filtered subset (for example after filtering by date range with Shift-D)."),
          ("If I edit star ratings in Lightroom or Bridge later, will Flipic Lens show stale ratings?",
           "No. Although the Workbench remembers previously read star ratings so counts appear immediately on reopen, it checks file and .xmp modification timestamps and re-reads any photo whose rating changed externally."),
      ], title_suffix=False, updated="2026-12-13", published="2026-12-13")

guide("zh", "/guides/mac-large-photo-folder-exfat-compare/", "Mac 外接硬盘十几万张照片挑片软件对比：exFAT 实测对比（2026）",
      "十几万张照片与外接盘软件对比",
      "外接 exFAT/NTFS 移动硬盘里放了 5 万到 17 万张照片，Mac 上哪款看图挑片软件不卡？实测对比 Flipic Lens 1.0.87、Photo Mechanic、Adobe Bridge、FastRawViewer 与 Lightroom Classic。",
      "5 万–17 万张照片与 exFAT 外接硬盘：主流 Mac 挑片软件横向对比",
      f"""<p>内置 SSD 上放两百张 JPG，几乎所有 Mac 看图软件都很顺滑。可一旦把 5 万到 17 万张照片塞进一块 exFAT 或 NTFS 外接硬盘，很多工具就会原形毕露：列目录卡两三分钟、窗口黑屏不出缩略图，或者一打开就在后台疯狂扫盘把 USB 带宽占满。</p>
<p>这篇针对 <strong>5 万–17 万张超大文件夹与外接硬盘</strong> 这一真实痛点，横向对比 <strong><a href="/">Flipic Lens</a>（1.0.84–1.0.87）</strong>、<strong>Photo Mechanic / Plus</strong>、<strong>Adobe Bridge</strong>、<strong>FastRawViewer</strong> 与 <strong>Lightroom Classic</strong> 的底层处理方式和适用边界。</p>
<h2>大文件夹与外接硬盘核心能力对比</h2>
<table><thead><tr><th>对比项</th><th>Flipic Lens（1.0.87）</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>
<tr><td>是否需要导入建库</td><td>否（直接读文件夹）</td><td>否（Plus 版可选跨盘数据库，支持百万级）</td><td>否（直接浏览文件夹）</td><td>否（直接浏览文件夹）</td><td>是（需先导入目录）</td></tr>
<tr><td>exFAT / NTFS 超大文件夹打开</td><td>5 万张不到 1 秒出图；15 万张双击单张 0.2–0.3 秒上屏；工作台 17 万张约 2 秒</td><td>读内嵌预览很快；官方建议 10 万级原文件夹放 SSD，或建 Plus 图库</td><td>文件夹浏览；Adobe 官方建议活跃项目放在本地高速 SSD 而非慢速外接盘</td><td>直接读文件夹与内嵌/RAW 预览；付费授权</td><td>导入后流畅，但十几万张初次导入与建预览耗时较长</td></tr>
<tr><td>外接硬盘预览缓存</td><td>内置 500 MB 本机 SSD LRU 缓存 + RAW 前 4 MB 快扫 + 单通道顺序读</td><td>可配磁盘缓存、排序缓存与内存缓存（官方提示磁盘缓存不宜过大免拖慢启动）</td><td>系统盘集中缓存，可选把缓存导出到移动盘文件夹里</td><td>可配置内存缓存与 RAW 解码线程</td><td>目录预览文件随图库存本地 SSD</td></tr>
<tr><td>重开文件夹显示星级计数</td><td>工作台记住已读星级、重开秒显；在 Lightroom / Bridge 改过星的自动重读</td><td>读 XMP/IPTC；Plus 版走数据库索引</td><td>走集中/文件夹缓存与 XMP</td><td>按文件夹读 XMP sidecar</td><td>入库后即时显示</td></tr>
<tr><td>十几万张按日期筛选</td><td>内置 <kbd>⇧D</kbd> 按修改/创建/添加日期（含今天/7天/30天/今年）瞬时出结果</td><td>联系表与 Plus 图库支持按日期排序与检索</td><td>筛选面板支持按创建/修改日期、文件类型、星级组合</td><td>支持按日期排序；官网未列出独立日期范围弹窗</td><td>图库筛选栏按拍摄日期筛选</td></tr>
<tr><td>大盘后台质检 / 文字索引策略</td><td>内置盘 &gt;1 万张、外接盘 &gt;3000 张先询问，可只查当前筛选出的子集</td><td>官网未列出内置闭眼/模糊 AI 质检</td><td>官网未列出内置闭眼/模糊 AI 质检</td><td>官网未列出内置闭眼/模糊 AI 质检</td><td>图库与导入窗口带辅助筛选（Assisted Culling）</td></tr>
<tr><td>授权模式</td><td>MIT 免费开源核心；可选一次买断 Pro（约 {SIZE}）</td><td>付费（订阅或永久授权）</td><td>免费</td><td>付费授权</td><td>订阅制</td></tr>
</tbody></table>
<h2>为什么 exFAT / NTFS 外接盘会把普通看图软件拖死？</h2>
<p>在 1.0.74–1.0.84 期间，我们根据摄影师的真实 4 TB exFAT 机械盘（17 万张照片）与系统采样定位出 4 个常见系统陷阱，并逐一解决：</p>
<ol>
<li><strong>exFAT / NTFS 上的平方级路径查盘（1.0.77–1.0.84）：</strong>在非 APFS 卷上，如果带 <code>.skipsHiddenFiles</code> 列目录，或对每个文件调 <code>statfs</code> / <code>standardizedFileURL</code>（较新 macOS 会触发逐文件 <code>faccessat</code>），文件系统每次都要线性扫描目录项——5 万张就要两分多钟，17 万张甚至堵死读图线程。Flipic Lens 去掉了所有逐文件查盘，看图窗口和工作台 5 万张 exFAT 列目录均压到 <strong>1 秒以内</strong>。</li>
<li><strong>双击一张图却要等整目录列完（1.0.76 / 1.0.82）：</strong>现在双击 15 万张大目录里的单张照片，主线程 <strong>0.2–0.3 秒</strong> 先把你点的这张画出来，完整列表后台接上；Pro 工作台打开 17 万张照片从约 10 秒缩短到 <strong>约 2 秒</strong>。</li>
<li><strong>一进大盘就被后台扫描抢光带宽（1.0.82）：</strong>外接盘超过 3,000 张（内置盘超过 10,000 张）时，Flipic Lens 不会擅自启动闭眼/模糊/连拍和 <kbd>⌘F</kbd> 文字索引，而是先弹窗询问——你可以先用 <kbd>⇧D</kbd> 日期范围或星级缩到几百张，再只查这一批。</li>
<li><strong>较新 macOS 读 exFAT 偶发返回全 0 缓存（1.0.80）：</strong>针对系统缓存读回空白数据导致照片黑屏的极端情况，自动切换 <code>F_NOCACHE</code> 直读重试，同时保留 500 MB 本机 SSD 缓存与星级记忆。</li>
</ol>
<h2>按你的真实场景怎么选</h2>
<ul>
<li><strong>选 Flipic Lens：</strong>插上装满几万到十几万张照片的 exFAT/NTFS 移动硬盘就要立刻开翻、不建库，想要本机 SSD 自动缓存、重开秒显星级、按日期秒筛和免费开源核心（需要工作台宫格再买断 Pro）。</li>
<li><strong>选 Photo Mechanic / Plus：</strong>新闻体育或大型商业交付，需要边拷卡边写 IPTC 关键词、套用模板直传图库/FTP，或跨多块硬盘建百万级 Plus 数据库。</li>
<li><strong>选 Adobe Bridge：</strong>需要免费的 Adobe 生态素材管理、深层元数据编辑与 Camera Raw 批处理（建议活跃素材放本机 SSD 或开启文件夹缓存导出）。</li>
<li><strong>选 FastRawViewer：</strong>需要看去马赛克前的真 RAW 传感器直方图与高光宽容度余量。</li>
<li><strong>选 Lightroom Classic：</strong>进入精修、蒙版与长期目录管理阶段；前期先在 Flipic Lens 挑完再把留下的连同 XMP 星级导进 Lightroom，可以大幅减轻目录负担。</li>
</ul>
<p>查看可自行复现的耗时数据：<a href="/guides/mac-photo-viewer-benchmark/">Flipic Lens 实测性能与内存占用</a>；排查外接盘卡顿见 <a href="/guides/external-drive-slow-photos-mac/">Mac 外接硬盘打开照片慢的原因与提速办法</a>；多机位导出横评见 <a href="/guides/mac-raw-jpg-culling-export-compare/">多机位 RAW+JPG 挑片与分格式导出对比</a>；完整十款软件总表见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ("为什么外接 exFAT 硬盘上 5 万张照片在 Mac 上打开特别慢？",
           "exFAT、FAT、NTFS 卷在 macOS 上按文件路径查找是线性的，只要软件对每个文件调用一次扩展属性、statfs 或路径标准化检查，5 万张就会变成平方级耗时。Flipic Lens 1.0.77–1.0.84 避开了这些逐文件查盘并配合 500 MB 本机 SSD 缓存，5 万张目录降到 1 秒内出图。"),
          ("Flipic Lens 打开十几万张照片需要导入建库吗？",
           "不需要。始终直接读取原文件夹：15 万张目录双击单张 0.2–0.3 秒先出图，Pro 工作台 17 万张约 2 秒出图。"),
          ("外接硬盘超过几万张时，工作台会不会一打开就疯狂扫盘做 AI 检查？",
           "不会。内置盘超过 1 万张、外接盘超过 3,000 张时，进入工作台和按 ⌘F 都会先询问，支持只检查你按日期（⇧D）或星级筛出来的那一小批，也可以完全不查。"),
          ("在 Lightroom 或 Bridge 里改过星级后，Flipic Lens 记住的星级会过期吗？",
           "不会。工作台会核对文件与 .xmp 的修改时间戳，外部改过星级的照片会自动重新读取，不会显示旧星级。"),
      ], title_suffix=False, updated="2026-12-13", published="2026-12-13")

guide("en", "/en/guides/multi-camera-raw-jpg-culling-export-mac/", "Multi-Camera RAW+JPG Culling & Selective Export on Mac: Tool Comparison (2026)",
      "Multi-camera RAW+JPG culling & export",
      "Comparing Flipic Lens 1.0.87, Photo Mechanic, FastRawViewer, Adobe Bridge and Lightroom Classic on multi-camera CR3/ARW filtering, selective RAW/JPG export with .xmp, color tags, progress bars and chronological Undo.",
      "Multi-camera RAW+JPG filtering, selective export, color shortcuts and safe Undo compared",
      f"""<p>A wedding, concert or commercial shoot rarely comes off a single camera body anymore. One folder often holds Canon <code>.CR3</code>, Sony <code>.ARW</code>, Fuji <code>.RAF</code> and paired <code>.JPG</code> or <code>.HEIC</code> files—and after culling you want to hand over <em>only</em> the 5-star Canon CR3 files (with their <code>.xmp</code> sidecars) to one retoucher, or export only the paired JPGs for quick client proofs, without re-encoding a single byte.</p>
<p>This review compares <strong><a href="/en/">Flipic Lens</a> (1.0.83–1.0.87)</strong> against <strong>Photo Mechanic</strong>, <strong>FastRawViewer</strong>, <strong>Adobe Bridge</strong> and <strong>Lightroom Classic</strong> across the exact culling and handoff details photographers hit every week.</p>
<h2>Feature-by-feature culling &amp; export comparison</h2>
<table><thead><tr><th>Workflow detail</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>
<tr><td>Filter by specific camera RAW format + rating</td><td>Workbench combines File Type (e.g. CR3, ARW, JPG) with stars &amp; marks</td><td>Filter/sort by extension, ratings, color classes &amp; tags</td><td>Folder view with RAW+JPEG pairing; filter by rating/label</td><td>Filter panel combines File Type, Rating &amp; Color Label (AND logic)</td><td>Library Filter (File Type / Camera + Rating / Label) after import</td></tr>
<tr><td>Selective RAW-only / JPG-only folder export (no re-encode)</td><td>Export to Folder shows only present formats with counts; pick CR3/ARW individually + toggle <code>.xmp</code>; or JPG/HEIC/PNG only</td><td>Copy/Move Photos dialog has RAW+JPEG Handling (Pair / RAW only / JPEG only) with automatic <code>.xmp</code></td><td>Copy/Move to <code>_Selected</code> / custom folder keeps RAW+JPEG pair together</td><td>Filter by type in panel, then Copy/Move selected files</td><td>Export module (Original + Settings copies RAW + <code>.xmp</code>)</td></tr>
<tr><td>Live batch export progress &amp; Cancel</td><td>Progress sheet with count, %, live filename &amp; Cancel / <kbd>Esc</kbd> across Folder Export, Split by Stars &amp; Batch Convert</td><td>Task/progress window with cancel on Copy/Move &amp; Ingest</td><td>Progress &amp; stop on batch copy/move operations</td><td>Background copy/export progress</td><td>Top-left progress bar with X cancel</td></tr>
<tr><td>Color labels &amp; numeric keypad</td><td>6–9 (Red/Yellow/Green/Blue) on main row &amp; numeric keypad, batch coloring in Viewer + Workbench, writes XMP + Finder tags</td><td>Color classes via configurable shortcuts (and numpad) written to XMP/IPTC</td><td>Color labels via customizable shortcuts written to XMP</td><td>6–9 color labels (XMP)</td><td>6–9 color labels (Catalog / XMP)</td></tr>
<tr><td>Chronological <kbd>⌘Z</kbd> Undo &amp; <kbd>⇧⌘Z</kbd> Redo</td><td>Unified timeline in Viewer &amp; Workbench across ratings, color labels, marks, rotation &amp; Trash</td><td>Undo supported across tagging, ratings and contact-sheet actions</td><td>Undo for metadata &amp; reject moves</td><td>Undo for ratings, labels and file actions</td><td>Catalog Undo/Redo history</td></tr>
<tr><td>Prevent repeat star key from clearing to 0</td><td>Optional toggle in Settings › Viewing › Rating (turn off so pressing <kbd>2</kbd> twice keeps 2★; <kbd>0</kbd> or <kbd>⌘Z</kbd> clears)</td><td>Pressing the same rating sets that rating (0 clears)</td><td>Configurable rating keys; 0 clears</td><td>Pressing 1–5 sets that star (0 clears)</td><td>Pressing 1–5 sets that star (0 clears)</td></tr>
<tr><td>Pricing model</td><td>Free MIT core; optional one-time Pro ({SIZE})</td><td>Paid (subscription or perpetual)</td><td>Paid license</td><td>Free</td><td>Subscription</td></tr>
</tbody></table>
<h2>Four practical details added in Flipic Lens 1.0.83–1.0.86</h2>
<ol>
<li><strong>Per-camera selective export without touching originals (1.0.85):</strong> In both the free Viewer and Pro Workbench, <strong>Export to Folder</strong> inspects the current selection and lists only the formats actually present along with their exact counts—for example <em>CR3 (142)</em> and <em>ARW (88)</em> under “RAW only”, or <em>JPG / HEIC / PNG</em> under “JPG only”. Matching <code>.xmp</code> sidecars with your stars and labels are included by default and can be toggled off in one click. Combine this with the new Workbench File Type filter to isolate “5★ + CR3” before exporting.</li>
<li><strong>Real-time batch progress sheet with Cancel (1.0.83):</strong> Copying hundreds of 60 MB RAWs to a client SSD no longer leaves you guessing. Export to Folder, Split by Star Rating and Batch Convert all display a live progress sheet showing completed count, percentage and current filename, with a Cancel button (or <kbd>Esc</kbd>) that finishes the in-flight file cleanly and stops. Quick 1–3 photo copies finish without flashing a dialog.</li>
<li><strong>6–9 color shortcuts + numeric keypad + unified <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd> (1.0.83 &amp; 1.0.86):</strong> Both the Viewer and Workbench now support 6 (red), 7 (yellow), 8 (green) and 9 (blue) on the top row and numeric keypad—including multi-select batch coloring with color dots on thumbnails and large previews. Every rating, color tag, mark, rotation and delete lands on one chronological Undo/Redo stack, so pressing <kbd>⌘Z</kbd> after clearing a star always restores the star instead of unexpectedly pulling an older deleted photo out of the Trash.</li>
<li><strong>Optional repeat-key star protection (1.0.83):</strong> Some photographers love tapping <kbd>2</kbd> twice to clear a rating one-handed; others accidentally zero out 2-star keepers when unifying a mixed 1★/2★ batch. Under <strong>Settings › Viewing › Rating</strong>, Flipic Lens now lets you turn off “Pressing the same star key again clears the rating”—keeping both workflows supported without forcing one habit on everyone.</li>
</ol>
<h2>How to pick the right tool</h2>
<ul>
<li><strong>Choose Flipic Lens</strong> if you shoot multi-camera RAW+JPG on Mac and want free catalog-free culling, per-format CR3/ARW/JPG export with <code>.xmp</code> and Cancelable progress, numpad 6–9 color tags, safe chronological Undo, and optional Pro Workbench grid + file-type filtering for a one-time purchase.</li>
<li><strong>Choose Photo Mechanic</strong> if you also need simultaneous multi-card Ingest, IPTC Code Replacements, structured keywords and direct FTP/gallery upload.</li>
<li><strong>Choose Adobe Bridge</strong> if you want a free Adobe-ecosystem browser with rich metadata templates, collections and direct handoff to Camera Raw.</li>
<li><strong>Choose FastRawViewer</strong> if judging pre-demosaic sensor RAW histograms and Shadow Boost recovery comes before multi-camera delivery sorting.</li>
<li><strong>Choose Lightroom Classic</strong> for full RAW development and long-term cataloging—handing off only your exported/rated keepers from Flipic Lens keeps your catalog clean.</li>
</ul>
<p>Dealing with 50,000–170,000 photos on an external drive too? Read <a href="/en/guides/cull-large-photo-folders-exfat-mac/">Best Mac Photo Viewer for 100,000+ Photos &amp; exFAT Drives</a>, or view all ten tools at <a href="/en/compare/">Mac photo viewers and culling tools compared</a>.</p>""",
      faq=[
          ("Can Flipic Lens export only Canon CR3 or only Sony ARW from a mixed folder?",
           "Yes. Starting in 1.0.85, Export to Folder detects the formats present in your selection and lets you check individual RAW formats (such as CR3 or ARW) with counts, while optionally carrying matching .xmp sidecar files."),
          ("Does Export to Folder re-encode my RAW or JPG files?",
           "No. Export to Folder copies or moves the original files bit-for-bit alongside optional .xmp sidecars, with a live progress sheet and Cancel support. Use Batch Convert or Export As when you intentionally want to resize or re-encode."),
          ("Do 6–9 color labels work with the numeric keypad and Lightroom?",
           "Yes. Since 1.0.86, both the Viewer and Workbench support keys 6–9 on the main keyboard and numeric keypad (single or batch), writing standard XMP color labels and Finder tags."),
          ("How do I stop pressing the same star key twice from resetting my rating to 0?",
           "Open Settings › Viewing › Rating and uncheck “Pressing the same star key again clears the rating.” Once off, repeating 2 keeps the photo at 2 stars; use the 0-star shortcut (customizable in Shortcuts) or ⌘Z to clear."),
      ], title_suffix=False, updated="2026-12-13", published="2026-12-13")

guide("zh", "/guides/mac-raw-jpg-culling-export-compare/", "多机位 RAW+JPG 挑片与分格式导出对比：Mac 挑片软件实测（2026）",
      "多机位 RAW+JPG 挑片导出对比",
      "婚礼、活动多机位拍摄混着 CR3、ARW、RAF 和 JPG，Mac 上哪款软件筛选、标色、撤销和按格式导出最顺手？对比 Flipic Lens 1.0.87、Photo Mechanic、FastRawViewer、Adobe Bridge 与 Lightroom Classic。",
      "多机位 CR3/ARW 筛选、分格式导出（带 .xmp）、6–9 标色与时间线撤销横评",
      f"""<p>一场婚礼、活动或旅拍，往往是佳能 <code>.CR3</code>、索尼 <code>.ARW</code>、富士 <code>.RAF</code> 再配一堆 <code>.JPG</code> 混在同一个文件夹里。挑完之后，常见需求就两个：<strong>只要挑中的某台机位 RAW（带 <code>.xmp</code>）交给后期</strong>，或者<strong>只导 JPG 给客户看初选</strong>，而且原图不能被重新压缩。</p>
<p>这篇围绕多机位挑片、分格式导出、进度可控性与防误操作细节，把 <strong><a href="/">Flipic Lens</a>（1.0.83–1.0.87）</strong> 与 <strong>Photo Mechanic</strong>、<strong>FastRawViewer</strong>、<strong>Adobe Bridge</strong>、<strong>Lightroom Classic</strong> 放在一起做一次实打实的对比。</p>
<h2>多机位挑片与导出细节横评</h2>
<table><thead><tr><th>挑片与导出环节</th><th>Flipic Lens（1.0.87）</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>
<tr><td>按相机 RAW 格式 + 星级组合筛选</td><td>工作台支持文件类型（如 CR3 / ARW / JPG）与星级、标记组合筛选</td><td>支持按扩展名、星级、颜色分类与标签筛选排序</td><td>按文件夹浏览 + RAW+JPG 配对 + 星级/标签筛选</td><td>筛选面板支持文件类型 × 星级 × 颜色标签组合（AND）</td><td>入库后在图库筛选栏按文件类型/相机 + 星级筛选</td></tr>
<tr><td>无损按格式导出（只要 RAW / 只要 JPG）</td><td>导出到文件夹自动列出当前批里存在的格式与张数：可分别勾选 CR3/ARW + 开关 <code>.xmp</code>，或只选 JPG/HEIC/PNG</td><td>Copy/Move 对话框内置 RAW+JPEG Handling（成对 / 仅 RAW / 仅 JPG），自动带 <code>.xmp</code></td><td>复制/移动到 <code>_Selected</code> 或指定文件夹默认成对处理 RAW+JPG</td><td>在面板筛出格式后再手动复制/移动</td><td>导出模块选「原图 + 设置」可连同 <code>.xmp</code> 导出</td></tr>
<tr><td>批量导出实时进度条与中途取消</td><td>导出到文件夹、按星级分文件夹、批量转换统一带实时进度条（张数/百分比/当前文件名）与取消 / <kbd>Esc</kbd></td><td>Copy/Move 与拷卡均有任务进度与取消</td><td>批量复制/移动带进度与停止</td><td>后台复制与导出进度条</td><td>左上角任务进度条支持点 × 取消</td></tr>
<tr><td>6–9 颜色标签与数字小键盘</td><td>主键盘 + 数字小键盘 6–9（红黄绿蓝），看图与工作台均支持批量标色与缩略图圆点，写 XMP + 访达标签</td><td>支持颜色分类快捷键（含小键盘），写 XMP / IPTC</td><td>可自定义颜色标签快捷键，写 XMP</td><td>支持 6–9 颜色标签（XMP）</td><td>支持 6–9 颜色标签（目录 / XMP）</td></tr>
<tr><td>统一时间线 <kbd>⌘Z</kbd> 撤销 / <kbd>⇧⌘Z</kbd> 重做</td><td>看图窗口与工作台按真实操作顺序逐步撤销/重做（评分、标色、标记、旋转、删除）</td><td>支持标签、评分与联系表操作撤销</td><td>支持元数据与移出操作撤销</td><td>支持评分、标签与文件操作撤销</td><td>目录历史记录支持撤销/重做</td></tr>
<tr><td>防止误多按同星级键把星清零</td><td>「设置 › 看图 › 评分」可自由开关「再按一次相同星级键时取消评分」，两种习惯兼得</td><td>按 1–5 设为对应星级，0 清零</td><td>可配置评分键，0 清零</td><td>按 1–5 设为对应星级，0 清零</td><td>按 1–5 设为对应星级，0 清零</td></tr>
<tr><td>价格模式</td><td>MIT 免费开源核心；可选一次买断 Pro（约 {SIZE}）</td><td>付费（订阅或永久授权）</td><td>付费授权</td><td>免费</td><td>订阅制</td></tr>
</tbody></table>
<h2>Flipic Lens 1.0.83–1.0.86 补齐的 4 个高频痛点</h2>
<ol>
<li><strong>多机位按格式精准勾选导出（1.0.85）：</strong>看图窗口与工作台的「导出到文件夹」现在只展示你这一批照片里实际存在的格式和准确张数——比如选「只要 RAW」后单独勾选 <em>CR3（142）</em> 或 <em>ARW（88）</em>，默认自动带上记录星级和颜色标签的同名 <code>.xmp</code>（也可取消勾选）；选「只要 JPG」还能单独勾选 HEIC、PNG。工作台里也能先用文件类型筛出「5 星 + CR3」再一键导出。</li>
<li><strong>全链路实时进度条 + 随时取消（1.0.83）：</strong>动辄导出几百张 60 MB RAW 时，不再干等盲猜。「导出到文件夹」「按星级分到子文件夹」「批量转换格式」全部统一弹出原生进度条，实时显示 <code>已完成 / 总数（%）</code> 与当前文件名，点「取消」或按 <kbd>Esc</kbd> 即可等当前文件收尾后安全停止；1–3 张极短导出则不闪窗。</li>
<li><strong>工作台 6–9 标色、小键盘与时间线 <kbd>⌘Z</kbd>（1.0.83 &amp; 1.0.86）：</strong>工作台和看图窗口现已全面打通主键盘和数字小键盘的 6 红、7 黄、8 绿、9 蓝（支持多选批量标色，缩略图和大图同步显示颜色圆点），并且所有评分、标色、标记、旋转和删图都走同一条时间线撤销栈——刚改错星级按 <kbd>⌘Z</kbd> 一定会回到上一步星级，再也不会误把之前删掉的照片从废纸篓放回。</li>
<li><strong>两种标星习惯共存（1.0.83）：</strong>习惯单手连按两下 <code>2</code> 取消评分的用户继续保持默认；担心混选 1 星/2 星批量改 2 星时手滑多按一下全清零的用户，在「设置 › 看图 › 评分」关掉「再按一次相同星级键时取消评分」即可，清零交给 <code>0</code> 键或 <kbd>⌘Z</kbd>。</li>
</ol>
<h2>各款软件的取舍建议</h2>
<ul>
<li><strong>选 Flipic Lens：</strong>在 Mac 上处理多机位 RAW+JPG 挑片，想要不建库、免费开源核心、按 CR3/ARW/JPG 精细勾选导出（带 <code>.xmp</code> 与进度取消）、小键盘标色与防误操作撤销，需要宫格和组合筛选再一次买断 Pro。</li>
<li><strong>选 Photo Mechanic：</strong>需要边拷多张存储卡边写 IPTC 关键词、套用文本替换模板并直传交付平台。</li>
<li><strong>选 Adobe Bridge：</strong>需要免费的 Adobe 生态浏览器，重度依赖 Camera Raw、收藏夹和元数据模板。</li>
<li><strong>选 FastRawViewer：</strong>优先看去马赛克前的传感器级 RAW 直方图与高光拉回余量。</li>
<li><strong>选 Lightroom Classic：</strong>专注调色修图与长期图库管理——前期在 Flipic Lens 挑完并按格式导出留下的片子，再连同 <code>.xmp</code> 导入 Lightroom 效率最高。</li>
</ul>
<p>如果照片还存在外接机械硬盘或十几万张的大文件夹里，接着看 <a href="/guides/mac-large-photo-folder-exfat-compare/">Mac 外接硬盘十几万张照片挑片软件对比</a>；全部十款软件总表见 <a href="/compare/">Mac 看图与挑片软件对比</a>。</p>""",
      faq=[
          ("Flipic Lens 能从混杂的文件夹里只导出佳能 CR3 或只导出索尼 ARW 吗？",
           "可以。1.0.85 起「导出到文件夹」会自动统计当前选中照片里的格式和张数，选「只要 RAW」后可以单独勾选 CR3、ARW 等格式，默认连同同名 .xmp 星级/标签文件一起复制或移动。"),
          ("「导出到文件夹」会重新压缩 RAW 或 JPG 画质吗？",
           "不会。「导出到文件夹」是原文件无损复制或移动（可选附带 .xmp），并带实时进度条和中途取消；需要改尺寸、转格式或加水印时再使用「批量转换格式」或「导出为」。"),
          ("工作台和看图窗口都支持数字小键盘 6–9 标色吗？",
           "支持。1.0.86 起主键盘与数字小键盘的 6 红、7 黄、8 绿、9 蓝在看图窗口和工作台都可用，支持多选批量标色和 ⌘Z / ⇧⌘Z 撤销重做；如自定义过这些键会优先遵循你的自定义。"),
          ("怎么关闭「再按一次相同星级键把星级清零」？",
           "打开「设置 › 看图 › 评分」，取消勾选「再按一次相同星级键时取消评分」。关闭后再按相同星级键会保持原星级不变，需要取消时按「0 星」快捷键（可在「快捷键」里自定义）或按 ⌘Z 撤销。"),
      ], title_suffix=False, updated="2026-12-13", published="2026-12-13")

guide("zh", "/guides/mac-photo-collage-grid-freeform/", "Mac 拼图软件，制作九宫格、长图和多页透明 PNG",
      "Mac 摄影拼图、长图与自由画布",
      "用 Flipic Lens 免费制作九宫格和长图。看多页导出如何统一宽度、保留模板背景，在 Pro 自由画布上单独复制或导出组合的透明 PNG，附实际文件。",
      "九宫格与长图免费拼、底图自由拼局部成组、自动存草稿",
      f"""<p>在 <a href="/">Flipic Lens</a> 打开「工具 › 拼图工作台」。选几张照片就能做常规网格或横竖长图，免费导出。拼图会在本机自动保存，关窗后从「最近在拼」继续。要换电脑或移走照片，请先留好原始素材。</p>
<p>做整册相册时，先把底图、标题放到模板页，应用到需要的页面。保存到「我的模板」后，可在下一组照片里沿用排版。想复用其中一组照片，直接看<a href="#png-export">组合与整页的透明 PNG 实例</a>。</p>
<figure>{shot('collage-studio.webp', 'Flipic Lens 拼图工作台：纸纹底图上自由排版、局部套用 2×2 四宫格、右侧统一调间距描边与对齐、底部成品盒一键复用组合', 1600, 1018)}<figcaption>底图自由拼支持局部套用 2×2 / 3×2 / 3×3、⌘G 编组与双击组内换图，右侧可实时调像素间距、描边、圆角和对齐分布。</figcaption></figure>
<h2>三种模式怎么选：模板网格、长图拼接与底图自由拼</h2>
<table><thead><tr><th>模式</th><th>适合场景</th><th>核心能力</th><th>免费 / Pro</th></tr></thead><tbody>
<tr><td>模板网格</td><td>小红书九宫格、朋友圈四宫格、横竖混排</td><td>上下/左右边距与像素间距微调、黑/白等细描边、圆角与柔和投影</td><td>免费（含常用网格与高清导出）</td></tr>
<tr><td>长图拼接</td><td>多张横幅风光接成竖向长图、电影字幕连拼</td><td>横向与竖向两种拼接方向、统一边距与间隙、可调每张照片的大小和框内构图</td><td>免费</td></tr>
<tr><td>底图自由拼</td><td>婚礼跟拍相册页、作品集封面、自由海报排版</td><td>空白处框选多图、局部套用 <code>2×2</code> / <code>3×2</code> / <code>3×3</code> / 自定义行列、<code>⌘G</code> 编组、双击进组调构图或换图、成品盒组合复用、本地底图库</td><td><a href="/pro/">Pro</a>（下载带 7 天试用）</td></tr>
</tbody></table>
<h2>在自由画布上做好一页相册排版的 4 个核心交互</h2>
<ol>
<li><strong>自由框选 + 局部套用模板：</strong>画布上已经放了一组散排照片和背景时，用鼠标在空白处拖出选框选中其中 4 张，在右侧点 <code>2×2</code>（或「1 主图 + 3 细节」等智能推荐），这 4 张自动规整成独立可编辑组合，背景和旁边其余照片留在原位不动。</li>
<li><strong>双击进入框内调构图或直接换图：</strong>双击单张照片或组合内部，框与图分离操作——滚轮缩放、拖拽构图；从底部「照片盒」拖照片到某个画框松手，直接替换原位图片，保留原有圆角、描边和位置参数。</li>
<li><strong>参考 InDesign 的编组与对齐分布：</strong>支持 <code>⌘G</code> 编组 / <code>⇧⌘G</code> 取消编组、<code>⌘A</code> 全选、<code>空格+拖动</code> 平移画布、<code>⌘0</code> 适合窗口、对齐与水平/垂直等距分布，拖动时带等间距磁吸参考线。</li>
<li><strong>成品盒复用与自动草稿保护：</strong>做好的四宫格组合可点「存入成品盒（可复用组合）」，之后拖拽回任意画布仍是完整可双击修改的组合而非死位图；所有拼图自动保存在本机草稿箱，关掉重开从「最近在拼」无缝接着改，且清空成品盒不会破坏画布上正在用的画面。</li>
</ol>
<p>如果你平时也会打印客片选片联系表或导出带相机参数边框的单图，可以搭配 <a href="/guides/exif-photo-frame-mac/">EXIF 参数相框</a> 与 <a href="/guides/mac-batch-print-photos-contact-sheet-pdf/">Mac 批量打印与 PDF 联系表</a> 一起用。</p>""",
      howto=[
          "在 Flipic Lens 看图窗口或工作台选中照片，打开「工具 › 拼图工作台」",
          "做常规九宫格或横竖长图直接选免费「模板网格」或「长图拼接」，调好间距与描边后导出",
          "需要自由排版时切到「底图自由拼」：选纸纹或挂载本地底图库，框选多张照片点 2×2 局部成组，完成后直接导出高清大图或存入成品盒复用",
      ],
      faq=[
          ("Flipic Lens 拼图工作台的免费版和 Pro 有什么区别？",
           "常规模板网格、横竖长图拼接和高清导出全部免费；Pro 解锁「底图自由拼」局部套用模板、⌘G 编组与组内二次编辑、自定义底图库、可复用组合存入成品盒与更多高级版式。下载即带 7 天全功能试用。"),
          ("关闭拼图窗口后，没导出完的排版会丢吗？",
           "不会。v1.0.94 起拼图工作台会自动把当前排版保存到本机的「最近在拼」草稿箱，下次打开直接续接所有照片位置、组合与底图设置。"),
          ("挂载自己的本地底图文件夹以后会反复弹权限授权吗？",
           "不会。挂载后的本地底图目录会记录安全作用域书签，重新打开底图库就能直接选用，默认输出保底 ≥2160px 清晰度。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-check-shutter-count-exif-copyright-proof/", "Mac 查看相机快门次数、机身镜头序列号与生成原创版权证明",
      "Mac 查快门、序列号与版权证明",
      "在 Mac 本机按 ⌘I 搜索佳能/尼康/索尼快门次数与机身镜头序列号，无需上传原图即可离线生成含连续相邻底片与 SHA-256 指纹的版权证明。",
      "⌘I 查快门次数与序列号、图钉固定常用字段、离线版权举证",
      f"""<p>买二手相机想看快门次数、两台同款机身混拍需要区分哪张是哪台拍的，或者发到小红书、抖音、公众号的作品被搬运盗图时，大多数在线 EXIF 网站要么需要把几十 MB 的原图上传到陌生服务器，要么只显示寥寥几项基础光圈快门。</p>
<p><strong><a href="/">Flipic Lens Pro</a></strong> 在 <kbd>I</kbd> 免费基础参数之外，新增了按 <kbd>⌘I</kbd> 打开的<strong>专业照片信息与器材检视器</strong>，以及一键离线生成的<strong>原创作品权属与元数据证明</strong>（下载即享 7 天完整试用）。</p>
<figure>{shot('pro-exif.webp', 'Flipic Lens 专业 EXIF 窗口：按类别查看 NIKON Z 8 机身序列号、42,857 快门次数与 NIKKOR 镜头序列号并图钉固定', 1680, 1338)}<figcaption>按 ⌘I 打开专业 EXIF 检视器：支持关键词与英文 Tag 实时搜索、按 6 大分类过滤，点击蓝色图钉即可把关键字段固定到看图信息侧栏。</figcaption></figure>
<h2>⌘I 专业 EXIF：查快门次数、序列号，并固定常用侧栏</h2>
<ul>
<li><strong>关键词 + 原生 Tag 瞬时搜索：</strong>直接搜中文或英文标签（如「快门」「序列号」「AF」「Shutter」「Serial」「ISO」），在全部关键项、器材与快门、拍摄与对焦、图像与色彩、版权与地点、厂商信息（MakerNotes）以及全部原始字段之间切换。</li>
<li><strong>把常用专业字段钉回看图侧栏：</strong>在机身序列号、快门次数、镜头序列号或对焦模式旁点一下图钉，这些字段就会自动常驻右侧信息侧栏——之后用 <kbd>←</kbd> <kbd>→</kbd> 翻看同文件夹照片时，数字和序列号跟着实时切换。</li>
</ul>
<h2>一键离线「生成版权证明…」：无需上传原图直接举证</h2>
<figure>{shot('copyright-proof.webp', 'Flipic Lens 生成原创版权证明界面：显示完整/脱敏模式切换、01 硬件原始指纹、02 同机身连续相邻底片佐证与 03 SHA-256 指纹', 1920, 1458)}<figcaption>从专业 EXIF 右上角点「生成版权证明…」，自动配对同一文件夹下同机身相邻快门底片，直接输出 PNG 长图或 PDF 举证文件。</figcaption></figure>
<p>被盗图或需要交付原创证明时，点击专业 EXIF 窗口右上角的<strong>「生成版权证明…」</strong>，全部计算在你的 Mac 本地完成，原图与序列号绝不经过第三方服务器：</p>
<ol>
<li><strong>两种使用场景一键切换：</strong>提交平台侵权投诉、公证或律师审核选<strong>「平台申诉（完整）」</strong>（保留完整机身/镜头序列号与 GPS）；发朋友圈或小红书公开挂图维权选<strong>「公开维权（脱敏）」</strong>（序列号自动中间打码并隐藏 GPS）。</li>
<li><strong>自动匹配同机身相邻未公开底片：</strong>扫描当前文件夹里同一台相机在前后秒数拍摄的连续底片（如快门 <code>#42,856</code>、本作品 <code>#42,857</code>、<code>#42,858</code>），构成最有说服力的连续底片证据链。</li>
<li><strong>原图 SHA-256 数字指纹 + 一键输出：</strong>同时记录像素尺寸、原始 EXIF 时间线与原文件 SHA-256 哈希，支持一键「复制证明图」「导出 PDF…」或「保存证明图（PNG）…」。</li>
</ol>
<p>如果是公开发图前想主动保护隐私、抹掉序列号或 GPS，Flipic Lens 导出面板也免费自带独立的<a href="/">「抹掉拍摄地点」与「抹掉相机/镜头序列号」开关</a>；平时单图看基础参数与 IPTC 图说则按 <kbd>I</kbd> 免费使用，详情见 <a href="/guides/read-iptc-caption-mac/">Mac 查看照片文字与 IPTC 说明</a>。</p>""",
      howto=[
          "在 Flipic Lens 打开原图或导出原片文件夹里的任意照片，按 ⌘I 打开「专业照片信息」",
          "在顶部搜索栏输入「快门」或「序列号」，或点击左侧「器材与快门」，点图钉将常用字段固定到右侧信息栏",
          "点击右上角「生成版权证明…」，按需要选择「平台申诉（完整）」或「公开维权（脱敏）」，勾选同机身相邻底片与 SHA-256 指纹后导出 PDF 或 PNG",
      ],
      faq=[
          ("所有照片都能读取快门次数和序列号吗？",
           "这取决于相机和后期导出是否保留了厂商 MakerNotes 元数据。未精简的相机原片（JPG 或 RAW，尤其是尼康、索尼、佳能等原始文件）通常包含完整机身/镜头序列号及快门计数；如果经过微信传输或某些平台二次压缩，原文件里的厂商标记会被剥离。"),
          ("生成原创版权证明会把原图上传到服务器吗？",
           "不会。全部 EXIF 读取、相邻底片匹配、SHA-256 计算与 PNG/PDF 排版都在你自己的 Mac 离线完成，适合放心地处理未公开原底片。"),
          ("公开维权模式会泄露相机序列号和家里地址吗？",
           "切换到「公开维权（脱敏）」后，机身和镜头序列号会自动脱敏打码（例如 608****34），并默认隐藏 GPS 拍摄坐标，既能展示真实举证时间线又避免敏感隐私外露。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-batch-print-photos-contact-sheet-pdf/", "Mac 批量打印多张照片：一页多图排版与导出 PDF 教程",
      "Mac 批量打印多张照片与存 PDF",
      "用 Flipic Lens 选中照片按 ⌘P，免费设置每页 1–16 张联系表、完整显示或铺满裁切、下方印文件名，并可直接存储为多页 PDF。",
      "⌘P 原生批量打印、每页 1–16 张联系表、存为 PDF",
      f"""<p>要把一整场活动选出来的照片印成客户选片联系表（Contact Sheet），或者在 A4/相纸上一页拼 4 张、9 张生活照直接打印，在 macOS 自带的「预览」里往往得手动调整甚至一张张存成 PDF 再拼接。</p>
<p>在 <strong><a href="/">Flipic Lens</a></strong> 中（免费版和 Pro 工作台均可用），只要选中 1 张或几十张照片直接按 <kbd>⌘P</kbd>，就会打开为照片排版定制的 macOS 原生打印面板。</p>
<figure>{shot('multi-print.webp', 'Flipic Lens 原生打印面板：每页 4 张 A4 排版、完整显示/铺满裁切切换、下方打印文件名与底部存储为 PDF 按钮', 2040, 1340)}<figcaption>选中多张照片按 ⌘P：右侧可直接选每页 1/2/4/6/9/16 张、缩放方式、页边距、自动旋转适配纸张以及照片下方打印文件名。</figcaption></figure>
<h2>批量打印与生成 PDF 联系表的详细设置</h2>
<ol>
<li><strong>在缩略图栏或工作台多选照片：</strong>看图窗口底部缩略图栏按住 <kbd>⌘</kbd> / <kbd>⇧</kbd> 点选或 <kbd>⌘A</kbd> 全选，也可以在工作台先按 5 星筛选后按 <kbd>⌘A</kbd> 全选。</li>
<li><strong>按下 <kbd>⌘P</kbd> 打开打印排版面板：</strong>选中多张照片后（1.0.91 起已做高速异步缩略图加载，大批量也不会主线程卡顿）弹出带有 Flipic Lens 专属选项的原生打印窗口。</li>
<li><strong>按需要设定联系表或拼页参数：</strong>
<ul>
<li><strong>每页张数：</strong>支持 <code>每页 1 张</code>、<code>2 张</code>、<code>4 张</code>、<code>6 张</code>、<code>9 张</code> 或 <code>16 张</code>。</li>
<li><strong>缩放方式：</strong><code>完整显示</code>（保留完整构图、不裁边）或 <code>铺满裁切</code>（撑满格位、边缘对齐更整齐）。</li>
<li><strong>页面边距与方向适配：</strong>可选标准、窄边距或无边距，并支持「自动旋转照片以适配纸张方向」，横图竖图混排也能充分利用纸面。</li>
<li><strong>在照片下方打印文件名：</strong>发给客户挑片联系表或核对底片编号时非常实用。</li>
</ul></li>
<li><strong>直接出纸或点左下角「存储为 PDF」：</strong>无需实体打印机，点窗口底部的 <code>存储为 PDF</code> 即可立刻输出高精度多页 PDF 文件。</li>
</ol>
<p>如果想在单张图外围加带相机、镜头和曝光参数的白边相框再输出或发朋友圈，可以用 <a href="/guides/exif-photo-frame-mac/">EXIF 参数相框（⇧B）</a>；需要自由画布相册排版和九宫格拼图则见 <a href="/guides/mac-photo-collage-grid-freeform/">Mac 拼图工作台指南</a>。</p>""",
      howto=[
          "在 Flipic Lens 看图底部缩略图栏或 Pro 工作台多选要打印的照片（支持 ⌘A 全选或按星级筛选后全选）",
          "按 ⌘P 打开打印面板，在 Flipic Lens 折叠项下选择每页 1/2/4/6/9/16 张、完整显示/铺满裁切与是否打印文件名",
          "检查左侧预览页数，直接点「打印」送往打印机，或点左下角「存储为 PDF」保存成联系表",
      ],
      faq=[
          ("没有连接打印机时，也能用 ⌘P 导出多图排版的 PDF 吗？",
           "可以。macOS 原生打印面板左下角自带「存储为 PDF」下拉菜单，即使没有配置实体打印机也能直接输出每页 1 到 16 张的多页 PDF 联系表。"),
          ("按 ⌘P 选择上百张 RAW 大图时会卡顿很久吗？",
           "1.0.91 起已经优化为后台并发按打印尺寸解码 + 即时显示加载提示，几十张到上百张切换每页张数和预览翻页都很跟手。"),
          ("批打功能需要付费购买 Pro 吗？",
           "不需要。在看图窗口或工作台按 ⌘P 批量打印和导出 PDF 联系表都免费包含。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-view-psd-ico-icns-webp-avif-finder-icons/", "Mac 看 PSD/ICO/ICNS/WebP/AVIF 与访达文件图标",
      "Mac 支持格式与 18 套访达文件图标",
      "支持 46+ 图片与 26 种相机 RAW 格式、动图与实况照片，绑定默认看图即享 18 套访达彩色文件图标，支持设置看图格式角标与后缀修复。",
      "46+ 格式与动图支持、彩色格式角标、18 套访达图标",
      f"""<p>设计师文件夹里经常混着 <code>.psd</code>、<code>.webp</code>、<code>.avif</code>、<code>.ico</code>、<code>.icns</code> 和常规的 JPG、PNG；摄影师卡里则有 <code>.cr3</code>、<code>.arw</code>、<code>.nef</code>、<code>.raf</code> 与成对的 JPG。在 macOS 访达或默认「预览」里翻这类杂图文件夹，经常遇到扩展名图标长得一模一样、某些图标文件或冷门格式不顺手的问题。</p>
<p><strong><a href="/">Flipic Lens</a></strong> 安装后不仅能用方向键直接翻看全部 46+ 种图片和 26 种相机 RAW 格式，还随 App 自带了一整套与软件内角标色板统一的 <strong>18 套访达文件格式图标</strong>，让你在访达和看图窗口一眼分清每种文件。</p>
<figure>{shot('format-badges.webp', 'Flipic Lens 看图窗口与底部缩略图栏启用格式彩色角标：JPG、PNG、HEIC、ARW、WEBP、TIFF、GIF、BMP、JP2、PSD、AVIF、EXR、TGA 按不同语义颜色直观区分', 2880, 1800)}<figcaption>在「设置 › 看图」按需开启格式彩色角标（默认关闭），底层颜色与 18 套访达文件图标完全一一对应。</figcaption></figure>
<h2>一张表看全：Flipic Lens 原生支持的图片、RAW 与动图格式</h2>
<table><thead><tr><th>类别</th><th>已纳入支持的扩展名</th><th>说明</th></tr></thead><tbody>
<tr><td>常见与网页现代格式</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>、<code>PNG</code>、<code>HEIC</code> / <code>HEIF</code>、<code>WebP</code>、<code>AVIF</code>、<code>JPEG XL (.jxl)</code></td><td>含 iPhone HDR 实况画面显示与 HDR 屏幕适配（JXL 需 macOS 14+）</td></tr>
<tr><td>设计、图标与专业通道格式</td><td><code>PSD</code>、<code>TIFF</code> / <code>TIF</code>、<code>ICO</code>、<code>ICNS</code>、<code>BMP</code>、<code>JP2</code>、<code>TGA</code>、<code>OpenEXR (.exr)</code>、<code>Radiance HDR (.hdr)</code></td><td>自动保留方向与透明通道；并支持任何系统可解码图片格式的扩展识别</td></tr>
<tr><td>相机 RAW 原片（26 种）</td><td><code>ARW</code>、<code>CR3</code>、<code>CR2</code>、<code>NEF</code>、<code>RAF</code>、<code>DNG</code>、<code>ORF</code>、<code>RW2</code>、<code>PEF</code>、<code>SRW</code>、<code>NRW</code>、<code>CRW</code>、<code>SR2</code>、<code>SRF</code>、<code>3FR</code>、<code>FFF</code>、<code>IIQ</code>、<code>ERF</code>、<code>RWL</code>、<code>MRW</code>、<code>KDC</code>、<code>DCR</code>、<code>MEF</code>、<code>MOS</code>、<code>GPR</code>、<code>X3F</code></td><td>支持外接盘 4 MB 内嵌预览快扫与按住 0 读取真 100% 细节；兼容全系主流单反、微单及中画幅</td></tr>
<tr><td>动图与视频伴随</td><td><code>GIF 动图</code>、<code>Live Photo 实况</code>、<code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>打开文件夹可顺手一起播，且对实况 <code>.MOV</code> 及无人机/相机伴随文件保持同步处理</td></tr>
</tbody></table>
<h2>18 套访达文件图标与可自定义格式角标</h2>
<ul>
<li><strong>设成默认看图软件，访达文件图标自动就位：</strong>在设置（<kbd>⌘,</kbd>）点「设为默认看图软件」，一次绑定全部常见图片与 RAW 后，JPG（蓝）、PNG（绿）、HEIC（紫）、RAW（琥珀）、WebP（青）、AVIF（青绿）、PSD（深蓝）、GIF（玫红）、ICO/ICNS、EXR/HDR/TGA 等 18 套高辨识度专属文件图标立刻在访达生效。</li>
<li><strong>按需开启看图角标：</strong>平时为了无干扰欣赏照片，角标默认关闭；需要对照文件格式时，打开「设置 › 看图 › 格式角标」，即可分别勾选「显示缩略图与网格 RAW 角标」与「显示大图格式彩色角标」，还能选放在左下角、右上角或右下角，以及设置 RAW 显示具体扩展名（如 <code>ARW</code> / <code>CR3</code>）还是统一写 <code>RAW</code>。</li>
<li><strong>自动抓出「披着 .jpg 外壳的 PNG / WebP」：</strong>从网页或 AI 工具保存下来的图片常挂错后缀导致 PS 报错、访达没缩略图。详见 <a href="/guides/fix-wrong-image-extension-mac/">Mac 一键检测并修复错误图片后缀教程</a>。</li>
</ul>
<p>如果你平时主要拍索尼、佳能或富士相机，想确认硬件 RAW 解码速度或 17 万张大文件夹表现，也可以继续看 <a href="/guides/mac-view-raw/">Mac 怎么打开 RAW 照片</a> 与 <a href="/guides/mac-photo-viewer-benchmark/">Flipic Lens 实测耗时与内存数据</a>。</p>""",
      howto=[
          "安装后在访达双击任意图片，或打开 Flipic Lens 设置（⌘,）› 通用，点击「设为默认看图软件」启用全部格式与 18 套访达文件图标",
          "需要按格式快速区分图片时，进入「设置 › 看图」开启大图格式彩色角标并自选角落位置",
          "遇到网页保存后缀错误打不开的 PNG/WebP，用菜单「工具 › 修复错误的图片后缀…」一键扫全目录无损修正",
      ],
      faq=[
          ("为什么安装后默认没看到图片角落的格式彩色角标？",
           "为了保持极简、无文字干扰的看图体验，格式角标和缩略图 RAW 角标默认关闭。随时在「设置 › 看图」勾选开启即可。"),
          ("Flipic Lens 能直接看多图层 PSD 和 Mac/Windows 的 ICNS、ICO 图标吗？",
           "可以。PSD、ICO、ICNS、TGA、OpenEXR (.exr)、Radiance HDR (.hdr)、WebP、AVIF 与 26 种相机 RAW 都支持直接用方向键快速浏览、放大和对比。"),
          ("macOS 12 老系统能运行并看这些格式吗？",
           "可以。Flipic Lens 兼容 macOS 12 或更新版本的 Apple 芯片与 Intel Mac（其中 JPEG XL 需要系统版本 macOS 14 或更新）。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-view-exif-photo-info/", "Mac 查看照片 EXIF 信息与元数据：拍摄参数、GPS、去隐私",
      "Mac 照片 EXIF 查看与参数对比",
      "在 Mac 离线免费查看照片 EXIF 元数据：按 I 看相机/镜头/快门/光圈/ISO/GPS 地点与拍摄时间，按 ⌘I 搜快门次数与序列号，支持一键清除 GPS 与位置隐私。",
      "按 I 免费查拍摄参数与地图、⌘I 搜序列号快门、去隐私导出",
      f"""<p>想知道一张照片是什么手机或相机拍的、拍摄时间与光圈快门是多少、在地图上哪个位置拍的，或者发图前担心泄露 GPS 与序列号——在 Mac 上打开访达「显示简介」只能看到寥寥几行基础尺寸，而在线 EXIF 网站又要把几十 MB 的原图上传到陌生服务器。</p>
<p><strong><a href="/">Flipic Lens</a></strong> 把日常查看和专业器材核验做成了两层递进的原生体验：<strong>免费版按 <kbd>I</kbd> 随时展开右侧照片信息栏</strong>，<strong>Pro 版按 <kbd>⌘I</kbd> 打开可搜索的专业 EXIF 检视器</strong>，全程在 Mac 本机离线读取，照片不会离开你的电脑。</p>
<h2>方式一：按 I 免费查看常用 EXIF、IPTC 图说与拍摄地图</h2>
<figure>{shot('exif.webp', 'Flipic Lens 右侧照片信息面板：展示相机型号、镜头、快门、光圈、ISO、拍摄时间、IPTC 说明与色域', 1440, 900)}<figcaption>按 I 在右侧贴边展开信息面板，照片自动左移不被遮挡；按 ⇧I 在「常用」与「全部」字段间一键切换。</figcaption></figure>
<ul>
<li><strong>翻页实时刷新：</strong>开着信息栏用 <kbd>←</kbd> <kbd>→</kbd> 翻看整个文件夹，每张照片的相机型号、镜头、焦距、光圈、快门、ISO、曝光补偿、分辨率、色彩配置文件与文件大小同步更新。</li>
<li><strong>IPTC 标题图说与本机翻译：</strong>文件里自带的标题、说明、版权和关键词可直接选中复制；说明语言不同时点「翻译」即可用 macOS 系统本机翻译（macOS 15+）。</li>
<li><strong>国内不偏移的拍摄地点地图：</strong>点击「显示地图」才会联网加载；中国大陆拍摄的照片自动换算坐标，红点落在真实拍摄位置，不再偏出几百米。</li>
</ul>
<h2>对比：Mac 自带「显示简介」与 Flipic Lens 查看 EXIF</h2>
<table><thead><tr><th>查看内容</th><th>访达 ⌘I / 预览</th><th>Flipic Lens 免费（I）</th><th>Flipic Lens Pro（⌘I）</th></tr></thead><tbody>
<tr><td>尺寸、格式、文件大小、拍摄时间</td><td>基础</td><td>完整且翻页联动</td><td>完整且可搜索</td></tr>
<tr><td>相机、镜头、快门、光圈、ISO、色域</td><td>预览需打开检查器</td><td>一屏直显（⇧I 切全部）</td><td>按 6 大分类浏览 + Tag 搜索</td></tr>
<tr><td>IPTC 图说、关键词与本机翻译</td><td>不支持翻译</td><td>支持复制与翻译</td><td>完整显示 + 一键复制</td></tr>
<tr><td>拍摄地点地图（国内纠偏）</td><td>无国内纠偏</td><td>点按加载，自动纠偏</td><td>保留原始坐标字段</td></tr>
<tr><td>快门次数、机身 / 镜头序列号</td><td>常不显示或难找</td><td>—</td><td>MakerNotes 实时检索 + 图钉固定侧栏</td></tr>
<tr><td>导出抹掉 GPS / 序列号隐私保护</td><td>需额外工具</td><td>支持（导出独立勾选）</td><td>支持</td></tr>
<tr><td>离线生成原创版权证明（PDF/PNG）</td><td>不支持</td><td>—</td><td>支持（含相邻底片与 SHA-256）</td></tr>
</tbody></table>
<h2>方式二：按 ⌘I 搜索快门次数、序列号并固定到侧栏（Pro）</h2>
<figure>{shot('pro-exif.webp', 'Flipic Lens 专业 EXIF 检视器：分类查看并搜索 NIKON Z 8 机身序列号、42,857 快门次数与镜头序列号', 1680, 1338)}<figcaption>按 ⌘I 打开「专业照片信息」：直接搜索「快门」「序列号」「AF」「ISO」等中英文关键词，点击图钉把常用专业字段固定到看图侧栏。</figcaption></figure>
<p>如果你平时用两台同款相机混拍，或者买二手相机想查快门次数，按 <kbd>⌘I</kbd> 就能直接检索全部原始 EXIF 与厂商 <strong>MakerNotes</strong> 字段，并把机身序列号、镜头序列号、快门次数等钉回日常信息栏。完整举证玩法见 <a href="/guides/mac-check-shutter-count-exif-copyright-proof/">Mac 查看快门次数与离线原创版权证明</a>。</p>
<figure>{shot('copyright-proof.webp', 'Flipic Lens 一键离线生成原创作品权属与元数据证明，支持平台申诉完整版与公开维权脱敏版', 1920, 1458)}<figcaption>从专业 EXIF 右上角点「生成版权证明…」，自动匹配同机身连续相邻底片并计算原图 SHA-256 指纹，直接导出 PDF 或 PNG。</figcaption></figure>
<h2>顺手把 EXIF 变成好看的相框，或发图前抹掉隐私</h2>
<figure>{shot('exif-frame.webp', 'Flipic Lens EXIF 参数相框：白边画框底部自动排版相机型号、镜头、焦距、光圈、快门与 ISO', 1440, 900)}<figcaption>按 ⇧B 一键生成带拍摄参数的极简白边/黑边/模糊背景相框，支持原比例、4:5、1:1、16:9 等社媒尺寸，全部免费。</figcaption></figure>
<ul>
<li><strong>一键加 EXIF 参数相框（免费）：</strong>按 <kbd>⇧B</kbd> 勾选「拍摄参数」，自动在底边排版相机、镜头、焦距、光圈、快门与 ISO，详情见 <a href="/guides/exif-photo-frame-mac/">Mac 添加 EXIF 参数相框教程</a>。</li>
<li><strong>发图前清除敏感信息（免费）：</strong>在 <kbd>⌘S</kbd> 导出或 <kbd>⇧⌘C</kbd> 批量转换中，可分别勾选「抹掉拍摄地点（GPS）」和「抹掉相机/镜头序列号」，保留光圈快门的同时保护个人隐私。</li>
</ul>""",
      howto=[
          "在 Flipic Lens 中双击打开任意照片（JPG、HEIC、PNG、WebP 或 26 种相机 RAW）",
          "按 I 展开右侧照片信息栏查看拍摄参数、IPTC 图说与地点地图；按 ⇧I 在常用和全部信息之间切换",
          "需要查询快门次数、机身/镜头序列号或生成版权证明时按 ⌘I 搜索并图钉固定字段（Pro，下载带 7 天试用）",
          "发图前如需保护隐私，按 ⌘S 导出时勾选抹掉 GPS 或序列号即可",
      ],
      faq=[
          ("在 Mac 上用 Flipic Lens 查看照片 EXIF 信息收费吗？",
           "基础和完整常用 EXIF 信息（按 I / ⇧I）、IPTC 图说读取与翻译、国内纠偏地点地图、EXIF 参数相框（⇧B）以及导出抹掉 GPS/序列号均完全免费。按 ⌘I 搜索厂商 MakerNotes（快门次数、序列号）、图钉自定义侧栏与生成原创版权证明属于可选 Pro 功能，下载自带 7 天完整试用。"),
          ("查看 EXIF 或生成版权证明会把照片上传到服务器吗？",
           "不会。所有 EXIF / IPTC / MakerNotes 解析与 SHA-256 哈希计算都在你的 Mac 本机离线完成；只有你主动点击「显示地图」时才会联网加载地图切片。"),
          ("为什么有的照片看不到快门次数或相机序列号？",
           "只有保留原始厂商元数据（MakerNotes）的相机直出 JPG 或 RAW 文件才包含快门计数与序列号；经过微信、社交平台或网页二次压缩的照片通常会被移除这些信息。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-merge-combine-photos-long-strip/", "Mac 怎么把多张照片拼成一张？左右拼接、竖长图与四宫格",
      "Mac 合并照片与竖向长图拼接",
      "不用上传网页也不开 PS，在 Mac 上用 Flipic Lens 免费把多张照片拼成横向对比、竖向长图或四宫格/九宫格，高清无损导出，自动保存草稿。",
      "横拼竖拼、四宫格九宫格、高清不压缩导出",
      f"""<p>想把两张照片左右合并成对比图、把几张风景接成竖向长图，或者排一张发小红书、公众号的干净四宫格，用网页拼图站往往要上传原图、导出还被压缩发糊。用 <strong><a href="/">Flipic Lens</a></strong> 内置的<strong>拼图工作台</strong>（「工具 › 拼图工作台」），直接在 Mac 本机完成，常规网格和横竖长图拼接全部免费。</p>
{collage_samples_html("zh")}
<h2>三种最常用的合图方式（均在本机高清导出）</h2>
<table><thead><tr><th>需求</th><th>推荐模式</th><th>可调细节</th><th>费用</th></tr></thead><tbody>
<tr><td>两张左右对比 / 多张横排长图</td><td>长图拼接（横向）</td><td>统一边距、像素间距、细描边与圆角</td><td>免费</td></tr>
<tr><td>聊天截图 / 组图竖向接成长图</td><td>长图拼接（竖向）</td><td>自动对齐宽度、高清无损导出、不降画质</td><td>免费</td></tr>
<tr><td>四宫格 / 九宫格 / 自由画册混排</td><td>模板网格 / 底图自由拼</td><td>纸纹底图、1 主图 + 3 细节、局部套用 2×2</td><td>网格免费；自由画布 Pro</td></tr>
</tbody></table>
<figure>{shot('collage-studio.webp', 'Flipic Lens 拼图工作台界面：左侧选底图纸纹，中间自由画布与组合，右侧调间距、描边与圆角', 1600, 1018)}<figcaption>打开「工具 › 拼图工作台」，实时看到间距、描边和圆角效果；未导出完的排版自动保存在「最近在拼」中。</figcaption></figure>
<h2>操作步骤</h2>
<ol>
<li>在看图窗口或工作台多选需要合并的照片（按住 <kbd>⌘</kbd> 点选或 <kbd>⌘A</kbd> 全选）。</li>
<li>点击菜单「工具 › 拼图工作台」。</li>
<li>做竖向/横向长图选<strong>「长图拼接」</strong>，做规整宫格选<strong>「模板网格」</strong>；想在宣纸、浅亚麻或自己挂载的底图上自由混排则切到<strong>「底图自由拼」</strong>（Pro，下载带 7 天试用）。</li>
<li>微调上下/左右边距、间隙、细黑或细白描边与圆角后，直接导出高清 JPG / PNG 大图（支持透明背景 PNG 导出）。</li>
</ol>
<p>想深入了解局部套用 2×2、<code>⌘G</code> 编组和成品盒复用，见 <a href="/guides/mac-photo-collage-grid-freeform/">Mac 拼图工作台完整指南</a>；如果是发给客户选片的打印排版，见 <a href="/guides/mac-batch-print-photos-contact-sheet-pdf/">Mac 批量打印与 PDF 联系表（⌘P）</a>。</p>""",
      howto=[
          "在 Flipic Lens 选中需要合并的多张照片",
          "打开「工具 › 拼图工作台」，选择长图拼接、模板网格或底图自由拼",
          "调整边距、间距、描边与圆角后，直接导出高清 JPG 或 PNG",
      ],
      faq=[
          ("在 Mac 上合并多张照片为一张长图需要付费吗？",
           "不需要。Flipic Lens 的常规网格（如四宫格、九宫格）以及横向、竖向长图拼接全部免费，且不限制导出分辨率。"),
          ("拼接后的图片会被压缩变模糊吗？",
           "不会。全部渲染在你的 Mac 本地完成，默认按高分辨率合成导出，也可以在导出时自选 JPG 质量或无损 PNG。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-batch-resize-compress-images/", "Mac 批量修改图片尺寸、压缩体积与转格式（免费离线）",
      "Mac 批量改尺寸、限体积与加水印",
      "不用上传网页压缩工具，在 Mac 上用 Flipic Lens 按 ⇧⌘C 免费批量限制长边像素、控制目标大小（如 1MB 以内）、转 sRGB、去 GPS 与加水印。",
      "限长边像素与目标 MB、转 sRGB、批量加水印",
      f"""<p>网站表单限制「单张不超过 1 MB」、电商或公众号要求统一宽度 1600px、或者发给客户之前要同时压体积 + 打水印 + 抹掉相机 GPS 和序列号——一张张用系统「预览」改太慢，传到在线压缩网站又担心隐私外泄。</p>
<p><strong><a href="/">Flipic Lens</a></strong> 自带免费离线的<strong>批量转换格式工具（<kbd>⇧⌘C</kbd>）</strong>，一次把整个文件夹处理完，原图完全不动。</p>
<figure>{shot('convert.webp', 'Flipic Lens 批量转换格式对话框：支持选择 JPEG/PNG/HEIC、调整质量与输出目录', 1440, 900)}<figcaption>按 ⇧⌘C 打开批量转换：统一输出到独立子文件夹，原图保留不动，支持显示实时进度与中途取消。</figcaption></figure>
<h2>一次批处理能同时做完哪些事（全部免费）</h2>
<ul>
<li><strong>限制长边像素：</strong>统一缩放到 1080 / 1600 / 2048px 或任意自定义长边尺寸。</li>
<li><strong>目标体积上限（MB）：</strong>例如限制每张不超过 <code>1.5 MB</code> 或 <code>2 MB</code>，发小红书、公众号或上传表单不用反复试质量滑块。</li>
<li><strong>格式转换与色彩统一：</strong>在 JPEG、PNG、HEIC 之间互转，并可勾选转换为 <code>sRGB</code> 避免发到网页或安卓手机偏色。</li>
<li><strong>隐私脱敏：</strong>默认保留拍摄参数，同时支持独立勾选<strong>「抹掉拍摄地点（GPS）」</strong>和<strong>「抹掉相机/镜头序列号」</strong>。</li>
<li><strong>顺手加导出水印或 EXIF 边框：</strong>可直接使用平铺文字/Logo 水印，或套用白边 EXIF 参数相框。</li>
</ul>
<figure>{shot('wm-editor.webp', 'Flipic Lens 导出水印编辑窗口：支持平铺文字或图片水印、角度与透明度实时预览', 1440, 900)}<figcaption>批处理时可直接叠加已保存的水印模板（支持 {{index}} 自动序号），原图不会被修改。</figcaption></figure>
<p>如果你只需要把 iPhone 的 HEIC 转成 JPG，也可以看 <a href="/guides/heic-to-jpg-mac/">Mac HEIC 批量转 JPG 的四种方法</a>；想给单图加带拍摄参数的白边相框，见 <a href="/guides/exif-photo-frame-mac/">Mac EXIF 参数相框教程</a>。</p>""",
      howto=[
          "在 Flipic Lens 打开需要处理的文件夹（或选中多张图片）",
          "按下 ⇧⌘C 打开「批量转换格式」，选择目标格式、长边像素或文件大小上限（MB）",
          "按需勾选转 sRGB、抹掉 GPS/序列号或叠加水印，指定输出目录后一键开始",
      ],
      faq=[
          ("批量修改尺寸和压缩会覆盖我的原图吗？",
           "不会。所有处理结果都会写入单独的输出目录或子文件夹，遇到同名文件也不会覆盖原片，且处理中途随时可按 Esc 取消。"),
          ("支持一次限制单张图片不超过 1.5MB 或 2MB 吗？",
           "支持。在导出（⌘S）和批量转换（⇧⌘C）里都可以设置目标大小上限（MB），软件会自动匹配合适质量。"),
      ], title_suffix=False)

guide("zh", "/guides/mac-copy-text-from-image-ocr/", "Mac 怎么复制图片里的文字？离线识别截图与表格（免费）",
      "Mac 离线复制图片文字与表格",
      "不用微信截图也不用上传云端，在 Mac 上用 Flipic Lens 打开图片即可直接划选复制文字；可选 13MB 离线高精度模型，表格直贴 Excel / Numbers。",
      "开图即识字、表格直贴 Excel、全程离线免费",
      f"""<p>收到一份拍照的合同、会议白板、产品海报，或者截图里有一串报错代码和表格——平时大家往往得专门传到微信里右键「提取文字」，或者开网页 OCR 工具把敏感截图上传到服务器。</p>
<p><strong><a href="/">Flipic Lens</a></strong> 把<strong>「开图即识字」</strong>直接做成默认免费能力：双击打开任意图片立刻在后台完成识别，不用等待按钮，鼠标直接拖选就能复制。</p>
<figure>{shot('browse-01.webp', 'Flipic Lens 打开照片即可直接划选复制图中文字，支持快捷键翻页浏览下一张', 1440, 900)}<figcaption>打开图片无需手动点 OCR 按钮，直接划选复制或右键「复制图中全部文字」，并会提前预识别前后相邻的图片。</figcaption></figure>
<h2>为什么它比普通截图工具更顺手</h2>
<ul>
<li><strong>零等待 + 预识别相邻照片：</strong>翻到哪一张就已经准备好文字层，同时在后台预识别上一张和下一张。</li>
<li><strong>可选 13 MB 本机高精度模型：</strong>在「设置 › 看图 › 文字」下载一次约 13 MB 的离线识别模型（Apache-2.0，PP-OCRv6 Small），截图、文档、发票与表格的准确率大幅提升（自测截图字符错误率约 0.3%），<strong>复制表格直接粘贴到 Numbers / Excel 保留单元格</strong>。</li>
<li><strong>全程本机离线，隐私零上传：</strong>身份证件、合同、内部报表、代码截图全程只在本机内存计算，断网照样用。</li>
<li><strong>还能按图片里的文字反查照片（Pro）：</strong>几百张收据、菜单和票据堆在一起？按 <kbd>⌘F</kbd> 直接搜索「发票」「会议纪要」「WiFi」，马上把含这些字的照片排在最前面。</li>
</ul>
<figure>{shot('pro-text.webp', 'Flipic Lens 按图片中的文字搜索：输入发票快速定位拍下来的增值税发票', 1440, 900)}<figcaption>免费版支持开图直接选字复制；Pro 版额外支持按图中文字全文检索整个文件夹（⌘F）。</figcaption></figure>
<p>除了文字识别，Flipic Lens 也支持直接查看照片里的 IPTC 标题图说并调用 macOS 本机翻译（macOS 15+），详见 <a href="/guides/read-iptc-caption-mac/">Mac 查看照片说明与翻译教程</a>。</p>""",
      howto=[
          "在 Flipic Lens 双击打开任何截图、文档照片或海报",
          "直接用鼠标在图上拖选文字复制，或右键选择「复制图中全部文字」",
          "如需更准的截图/表格识别，在「设置 › 看图 › 文字」下载约 13 MB 的离线模型即可",
      ],
      faq=[
          ("Flipic Lens 复制图片里的文字需要联网吗？",
           "不需要。系统识别和可选下载的 13 MB 高精度识别模型全部在 Mac 本地离线运行，图片不会上传到任何服务器。"),
          ("识别出来的表格能直接粘贴进 Excel 或 Numbers 吗？",
           "可以。启用「设置 › 看图 › 文字」中的离线高精度模型后，复制表格区域粘贴到 Numbers 或 Excel 会自动保留行列单元格结构。"),
      ], title_suffix=False)

# ---- English new SEO guides ----

guide("en", "/en/guides/mac-photo-collage-maker-grid-freeform/", "Photo Collages on Mac With Grids, Strips and Transparent PNGs",
      "Mac photo collage & freeform canvas",
      "Make a free photo grid or long strip on Mac. Export pages at one width, preserve backgrounds or save a group as transparent PNG in Pro. Open real output samples.",
      "Grids, long strips, freeform local grids & saved drafts",
      f"""<p>Open <strong>Tools › Collage Studio</strong> in <a href="/en/">Flipic Lens</a>. Arrange your picks in a standard grid or stitch them into a long strip for free. Drafts save locally under Recent Collages. Keep the source files available for future edits.</p>
<p>To repeat a title or backdrop across an album, apply a master page. Save the layout to My Templates to fill it with another set of photos. See <a href="#png-export">transparent PNG examples for a group and a whole page</a>.</p>
<figure>{shot('collage-studio-en.webp', 'Flipic Lens Collage Studio showing a paper backdrop, 2×2 local grid group, pixel spacing, border and alignment controls, and reusable Output Box entry', 1600, 1018)}<figcaption>Freeform Canvas lets you marquee-select four photos, apply a 2×2 sub-grid locally without moving other layers, group with ⌘G, adjust pixel spacing/borders and save reusable groups in the Output Box.</figcaption></figure>
<h2>Three modes for three real workflows</h2>
<table><thead><tr><th>Mode</th><th>Best for</th><th>Key capabilities</th><th>Free / Pro</th></tr></thead><tbody>
<tr><td>Template Grids</td><td>Instagram carousels, 4-up / 9-up proofs, balanced contact layouts</td><td>Exact pixel margins &amp; spacing, thin black/white borders, corner radius, soft shadow</td><td>Free (full-res export included)</td></tr>
<tr><td>Long Strip</td><td>Vertical photo essays, panoramic sequences, horizontal strips</td><td>Vertical or horizontal stitching, unified margins and gaps, per-photo sizing and crop controls</td><td>Free</td></tr>
<tr><td>Freeform Canvas</td><td>Wedding album spreads, custom background posters, mixed multi-grid pages</td><td>Marquee multi-select, local <code>2×2</code> / <code>3×2</code> / <code>3×3</code> or custom grid on a subset, <code>⌘G</code> groups, double-click crop/swap inside frames, reusable Output Box, custom local backdrop folders</td><td><a href="/en/pro/">Pro</a> (7-day trial included)</td></tr>
</tbody></table>
<h2>How the Freeform Canvas stays fast without fighting you</h2>
<ol>
<li><strong>Apply a grid to just a few photos on the canvas:</strong> Already have a custom backdrop and ten photos on the page? Drag a marquee across four of them and click <code>2×2</code> (or a smart suggestion like <em>1 Hero + 3 Details</em>). Only those four snap into an editable grid group while the backdrop and surrounding photos stay untouched.</li>
<li><strong>Double-click to pan, zoom or swap inside any frame:</strong> Frames and photo crops act independently—scroll to zoom, drag to reframe, or drop a replacement photo straight from the Photo Box while preserving border, radius and frame geometry.</li>
<li><strong>InDesign-inspired grouping, snapping &amp; distribution:</strong> Group and ungroup with <kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd>, select all with <kbd>⌘A</kbd>, pan with <kbd>Space+Drag</kbd>, reset view with <kbd>⌘0</kbd>, and align or distribute evenly with live equal-gap snapping guides.</li>
<li><strong>Reusable Output Box &amp; automatic draft saving:</strong> Save any finished spread or multi-photo group into the Output Box and drag it back later as a live editable group—not a flattened bitmap. Open drafts save automatically on your Mac between sessions, and clearing the Output Box never breaks exports using those assets.</li>
</ol>
<p>Want bordered single shots with camera and lens captions too? Try free <a href="/en/guides/exif-photo-frame-mac/">EXIF Photo Frames (⇧B)</a>, or send selected photos straight to a multi-up sheet with <a href="/en/guides/print-multiple-photos-one-page-contact-sheet-mac/">Batch Print &amp; PDF Contact Sheets (⌘P)</a>.</p>""",
      howto=[
          "Select photos in the Flipic Lens Viewer or Workbench and open Tools › Collage Studio",
          "Pick Template Grids or Long Strip for free full-resolution grids and vertical/horizontal strips",
          "Switch to Freeform Canvas (Pro / 7-day trial) to add paper or custom local backdrops, marquee-select subsets into 2×2 or 3×3 groups, and export at full print resolution",
      ],
      faq=[
          ("What is included in Collage Studio for free vs Pro?",
           "Standard template grids, horizontal and vertical long strips, pixel spacing/borders and high-resolution export are free. Pro unlocks the Freeform Canvas, local subset grids, ⌘G editable groups, custom local backdrop libraries and reusable Output Box groups—and every download starts with a 7-day free trial."),
          ("Do unfinished collages survive closing the window or quitting Flipic Lens?",
           "Yes. Since v1.0.94, Collage Studio autosaves every layout locally so you can pick up right where you left off from Recent Collages with positions, crops, groups and backdrops intact."),
          ("Can I add my own studio backdrop folder to the Background Library?",
           "Yes. Click + Add Folder or + Add Image in the Background Library tab; Flipic Lens stores a persistent bookmark so macOS never keeps re-prompting for folder permission."),
      ], title_suffix=False)

guide("en", "/en/guides/check-shutter-count-serial-copyright-proof-mac/", "Check Shutter Count, Serials & Copyright Proof on Mac (⌘I)",
      "Shutter count, serials & copyright proof",
      "Look up camera shutter count, body/lens serials & MakerNotes offline with ⌘I on Mac, and export an original SHA-256 authorship proof PDF.",
      "⌘I shutter count, serial lookup & offline copyright proof",
      f"""<p>Whether you are checking the shutter count on a used camera body, separating two identical bodies shot at the same wedding, or filing a DMCA takedown when someone reposts your photography without credit, uploading full-resolution RAW files to random websites is slow and risky.</p>
<p>In addition to the free <kbd>I</kbd> basic info panel, <strong><a href="/en/">Flipic Lens Pro</a></strong> adds a dedicated <kbd>⌘I</kbd> <strong>Pro EXIF &amp; Gear Inspector</strong> and one-click offline <strong>Original Authorship &amp; Metadata Proof</strong> generation (included in every 7-day free trial).</p>
<figure>{shot('pro-exif-en.webp', 'Flipic Lens Pro EXIF Inspector showing NIKON Z 8 body serial number, 42,857 shutter count and NIKKOR lens serial number pinned to the sidebar', 1680, 1338)}<figcaption>Press ⌘I to search every EXIF tag or value (shutter, serial, AF, ISO), filter across 6 hardware/MakerNote categories and pin essential fields back to your browsing sidebar.</figcaption></figure>
<h2>Pro EXIF Inspector (⌘I): shutter count, serials &amp; custom sidebar</h2>
<ul>
<li><strong>Instant search across MakerNotes &amp; raw tags:</strong> Filter by field name, raw English EXIF tag or value (such as <em>shutter</em>, <em>serial</em>, <em>AF</em>, or <em>ISO</em>) across Key Fields, Gear &amp; Shutter, Exposure &amp; Focus, Image &amp; Color, Copyright &amp; Location, MakerNotes and All Raw Tags.</li>
<li><strong>Pin Pro tags to your daily info sidebar:</strong> Click the pin icon beside Body Serial Number, Lens Serial Number, Shutter Count or Focus Mode. As you arrow through a shoot folder (<kbd>←</kbd> <kbd>→</kbd>), those pinned hardware metrics update live for every frame.</li>
</ul>
<h2>Export Original Authorship &amp; Copyright Proof 100% offline</h2>
<figure>{shot('copyright-proof-en.webp', 'Flipic Lens Original Authorship & Metadata Proof builder with Full vs Masked modes, hardware fingerprint, adjacent frame evidence and PDF/PNG export', 1920, 1458)}<figcaption>Click Generate Copyright Proof… in Pro EXIF to pair adjacent frames from the same camera body and export an evidence sheet as PDF or PNG without uploading a single byte.</figcaption></figure>
<p>Click <strong>Generate Copyright Proof…</strong> in the top-right corner of the Pro EXIF window to compile an evidentiary sheet directly on your Mac:</p>
<ol>
<li><strong>Full (Appeal) vs Masked (Public) modes:</strong> Use <em>Full (Appeal)</em> for official DMCA claims, platforms or legal review (full camera/lens serial numbers and GPS included); switch to <em>Masked (Public)</em> when posting publicly on social media to automatically mask middle serial digits (e.g. <code>608****34</code>) and omit GPS coordinates.</li>
<li><strong>Same-camera continuous sequence proof:</strong> Flipic Lens automatically matches unpublished adjacent frames captured on the same camera body seconds before and after the target work in the folder (for example shutter <code>#42,856</code>, target <code>#42,857</code>, and <code>#42,858</code>).</li>
<li><strong>SHA-256 original file fingerprint + instant export:</strong> Embeds exact pixel dimensions, original capture timeline and file SHA-256 hash—ready to Copy Image, Export PDF… or Save Proof (PNG)….</li>
</ol>
<p>Want to strip serial numbers or GPS <em>before</em> sharing client exports instead? Flipic Lens also offers free independent GPS and camera/lens serial-number stripping checkboxes in <kbd>⌘S</kbd> Export and Batch Convert. For reading standard IPTC headlines and captions, press <kbd>I</kbd> or see <a href="/en/guides/read-iptc-caption-mac/">How to read IPTC captions on Mac</a>.</p>""",
      howto=[
          "Open any original JPEG or camera RAW in Flipic Lens and press ⌘I to launch the Pro EXIF Inspector",
          "Search for shutter or serial (or select Gear & Shutter), then click the pin icon on fields you want docked in your info sidebar",
          "Click Generate Copyright Proof…, choose Full (Appeal) or Masked (Public), verify adjacent camera frames and SHA-256 hash, and export as PDF or PNG",
      ],
      faq=[
          ("Does every photo file contain shutter count and lens serial numbers?",
           "Only files that retain camera MakerNotes metadata—typically unstripped camera originals (JPG or RAW from Nikon, Sony, Canon, Fujifilm, etc.). Messaging apps and social platforms usually strip MakerNotes when re-compressing uploads."),
          ("Are my unpublished RAWs or serial numbers uploaded when generating copyright proof?",
           "Never. Metadata parsing, adjacent-frame matching, SHA-256 hashing and PDF/PNG rendering run 100% locally on your Mac."),
          ("Will Masked (Public) mode protect my serial number and home GPS if I post the proof online?",
           "Yes. Masked mode automatically redacts the middle of camera/lens serial numbers and omits GPS coordinates while preserving the evidence timeline and adjacent sequence proof."),
      ], title_suffix=False)

guide("en", "/en/guides/print-multiple-photos-one-page-contact-sheet-mac/", "Print Multiple Photos per Page & Save PDF on Mac (⌘P)",
      "Batch print & PDF contact sheet",
      "Select photos in Flipic Lens and press ⌘P to print 1–16 photos per page with filename captions, Fit/Fill crop & Save as PDF—completely free.",
      "⌘P 1–16 photos per page, filenames & PDF contact sheets",
      f"""<p>macOS Preview prints one photo per page cleanly, but putting 4, 9 or 16 selected photos onto a single contact sheet—complete with filenames underneath or multi-page Save as PDF—takes clunky workarounds unless you fire up Lightroom’s Print module.</p>
<p>In <strong><a href="/en/">Flipic Lens</a></strong> (free in both the main Viewer and Pro Workbench), select any batch of photos and press <kbd>⌘P</kbd> to open a native macOS print dialog purpose-built for multi-photo pages and PDF contact sheets.</p>
<figure>{shot('multi-print-en.webp', 'Flipic Lens native macOS Print sheet showing 4 photos per A4 page, Fit Entire Image / Fill & Crop toggle, filename captions and PDF export menu', 2040, 1340)}<figcaption>Press ⌘P after selecting photos to choose 1, 2, 4, 6, 9 or 16 photos per page, margins, Fit vs Fill & Crop, paper auto-rotation and filename captions—or click PDF at bottom left.</figcaption></figure>
<h2>Print a contact sheet or multi-up PDF in 4 steps</h2>
<ol>
<li><strong>Select the photos you want to print:</strong> Hold <kbd>⌘</kbd> or <kbd>⇧</kbd> in the bottom filmstrip (or press <kbd>⌘A</kbd> after filtering keepers by star rating in the Workbench).</li>
<li><strong>Press <kbd>⌘P</kbd> to open the native Print panel:</strong> Asynchronous background thumbnail rendering keeps large batches responsive right as the dialog opens.</li>
<li><strong>Customize the grid layout inside the Flipic Lens panel:</strong>
<ul>
<li><strong>Photos per Page:</strong> Pick <code>1</code>, <code>2</code>, <code>4</code>, <code>6</code>, <code>9</code> or <code>16 per page</code>.</li>
<li><strong>Scaling:</strong> Choose <code>Fit Entire Image</code> (zero cropping) or <code>Fill &amp; Crop</code> (uniform edge-aligned tiles).</li>
<li><strong>Margins &amp; orientation:</strong> Standard, narrow or borderless margins plus <em>Auto-rotate each photo to fit paper</em> for mixed portrait/landscape batches.</li>
<li><strong>Print filename below each photo:</strong> Toggle filenames on when sharing client selection sheets or filing physical proof prints.</li>
</ul></li>
<li><strong>Send to a printer or click <code>PDF</code> › <code>Save as PDF…</code>:</strong> No physical printer needs to be connected to generate clean multi-page PDF contact sheets.</li>
</ol>
<p>Need decorative single-image EXIF captions for Instagram instead? See free <a href="/en/guides/exif-photo-frame-mac/">EXIF Photo Frames (⇧B)</a>, or build custom mixed grids with <a href="/en/guides/mac-photo-collage-maker-grid-freeform/">Collage Studio</a>.</p>""",
      howto=[
          "Select one or many photos in the Flipic Lens Viewer filmstrip or Pro Workbench (supports ⌘A after filtering by stars)",
          "Press ⌘P and expand the Flipic Lens print options to choose 1–16 photos per page, Fit vs Fill & Crop, margins and filename labels",
          "Click Print for physical copies or use the bottom-left PDF menu to save a multi-page contact sheet PDF",
      ],
      faq=[
          ("Do I need a physical printer configured to export a PDF contact sheet?",
           "No. macOS provides a built-in PDF › Save as PDF… button at the bottom left of the ⌘P Print dialog even with no printer connected."),
          ("Will pressing ⌘P on dozens of large camera RAW files freeze the app?",
           "Since v1.0.91, print previews load asynchronously at exact print sizing with a non-blocking loading indicator so large selections open smoothly."),
          ("Is batch printing a paid Pro feature?",
           "No. Multi-photo printing (1–16 per page), filename labels and PDF contact sheet export via ⌘P are completely free."),
      ], title_suffix=False)

guide("en", "/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/", "Mac Viewer for PSD, ICO, WebP, AVIF & RAW + Finder Icons",
      "46+ image formats & Finder icons",
      "Open 46+ image & 26 RAW formats on macOS 12+ (PSD, ICO, ICNS, WebP, AVIF, JXL, GIF), with 18 color-coded Finder icons & optional badges.",
      "46+ formats, optional color format pills & 18 Finder icons",
      f"""<p>A typical designer or photographer folder on Mac mixes <code>.psd</code> mockups, <code>.webp</code> and <code>.avif</code> web exports, Windows <code>.ico</code> or macOS <code>.icns</code> app icons, animated GIFs, Live Photos and camera RAWs. In Finder or macOS Preview, generic icons look identical and switching formats mid-folder can feel disjointed.</p>
<p><strong><a href="/en/">Flipic Lens</a></strong> lets you double-click any file and arrow through <strong>46+ image and camera RAW formats</strong>—and ships with <strong>18 custom color-coded Finder document icons</strong> matched directly to an optional corner format badge inside the app.</p>
<figure>{shot('format-badges-en.webp', 'Flipic Lens showing color-coded corner format badges across JPG, PNG, HEIC, ARW, WEBP, TIFF, GIF, BMP, JP2, PSD, AVIF, EXR and TGA thumbnails', 2880, 1800)}<figcaption>Turn on Format Badges in Settings › Viewing when you need instant visual distinction across formats; colors match all 18 custom Finder file icons.</figcaption></figure>
<h2>Complete list of supported formats on macOS 12+</h2>
<table><thead><tr><th>Category</th><th>Built-in extensions</th><th>Notes</th></tr></thead><tbody>
<tr><td>Everyday &amp; modern web formats</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>, <code>PNG</code>, <code>HEIC</code> / <code>HEIF</code>, <code>WebP</code>, <code>AVIF</code>, <code>JPEG XL (.jxl)</code></td><td>True HDR playback for iPhone HDR photos (JPEG XL requires macOS 14+)</td></tr>
<tr><td>Design, icon &amp; VFX formats</td><td><code>PSD</code>, <code>TIFF</code> / <code>TIF</code>, <code>ICO</code>, <code>ICNS</code>, <code>BMP</code>, <code>JP2</code>, <code>TGA</code>, <code>OpenEXR (.exr)</code>, <code>Radiance HDR (.hdr)</code></td><td>Preserves orientation and transparency; plus fallback UTType decoding for other system-readable image types</td></tr>
<tr><td>26 Camera RAW formats</td><td><code>ARW</code>, <code>CR3</code>, <code>CR2</code>, <code>NEF</code>, <code>RAF</code>, <code>DNG</code>, <code>ORF</code>, <code>RW2</code>, <code>PEF</code>, <code>SRW</code>, <code>NRW</code>, <code>CRW</code>, <code>SR2</code>, <code>SRF</code>, <code>3FR</code>, <code>FFF</code>, <code>IIQ</code>, <code>ERF</code>, <code>RWL</code>, <code>MRW</code>, <code>KDC</code>, <code>DCR</code>, <code>MEF</code>, <code>MOS</code>, <code>GPR</code>, <code>X3F</code></td><td>Fast 4 MB embedded-preview scan on external drives + full-resolution zoom on hold-0</td></tr>
<tr><td>Animation &amp; companion video</td><td><code>Animated GIF</code>, <code>Live Photos</code>, <code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>Includes synced rename/move/delete for Live Photo <code>.MOV</code> and DJI / GoPro / Sony video sidecars</td></tr>
</tbody></table>
<h2>18 Finder document icons &amp; customizable format corner pills</h2>
<ul>
<li><strong>One-click Finder icon suite:</strong> Open Settings (<kbd>⌘,</kbd>) › General and click <em>Make Default Viewer</em>. Finder automatically applies 18 distinct color-coded document icons across JPG, PNG, HEIC, RAW, WebP, AVIF, JXL, GIF, PSD, TIFF, BMP, JP2, ICO, ICNS, TGA, EXR, HDR and generic images.</li>
<li><strong>Clean by default, visible when you want it:</strong> Corner format badges are off by default so photos stay distraction-free. Open <em>Settings › Viewing</em> anytime to enable filmstrip/grid RAW badges or large viewer color pills (Bottom Left, Top Right or Bottom Right), and choose exact RAW extension labels (<code>CR3</code>, <code>ARW</code>) or generic <code>RAW</code>.</li>
<li><strong>Fix mislabeled <code>.jpg</code> files in one click:</strong> Saved a WebP or PNG as <code>.jpg</code>? Flipic Lens detects header mismatches automatically—read <a href="/en/guides/fix-wrong-image-extension-mac/">How to fix wrong image file extensions on Mac</a>.</li>
</ul>
<p>Shooting camera RAW on an older Mac or external drive? Check <a href="/en/guides/view-raw-files-mac/">How to open RAW files on Mac</a> and <a href="/en/guides/fast-photo-viewer-external-hard-drive-mac/">Fast photo viewer for external hard drives</a>.</p>""",
      howto=[
          "Open Flipic Lens Settings (⌘,) › General and click Make Default Viewer to register all formats and apply 18 color-coded Finder icons",
          "Optional: open Settings › Viewing › Format badge to show corner color pills in the viewer and pick corner placement or RAW extension display",
          "Press ← → to browse mixed folders containing PSD, ICO, ICNS, WebP, AVIF, GIF and 26 camera RAW formats seamlessly",
      ],
      faq=[
          ("Why don’t I see colored corner format badges right after installing?",
           "Format corner badges and thumbnail RAW badges default to Off to keep photo viewing uncluttered. You can turn either one on anytime under Settings › Viewing."),
          ("Can Flipic Lens preview Windows .ico, Apple .icns and Photoshop .psd files without Photoshop?",
           "Yes. Double-clicking any ICO, ICNS, PSD, TGA, OpenEXR, Radiance HDR, WebP or AVIF file opens it immediately and lets you arrow through the rest of the folder."),
          ("Does it still work on macOS 12 Monterey and Intel Macs?",
           "Yes. Flipic Lens is a universal Apple silicon + Intel app supporting macOS 12 and later (only JPEG XL decoding requires macOS 14 or newer)."),
      ], title_suffix=False)

guide("en", "/en/guides/view-exif-data-photo-info-mac/", "EXIF Viewer for Mac: Check Metadata, GPS & Strip Info",
      "View photo EXIF data on Mac",
      "Free offline EXIF metadata viewer for Mac: press I for camera, lens, ISO, date, GPS map & IPTC; ⌘I for shutter count & serials; strip GPS on export.",
      "Press I for EXIF & map, ⌘I for serials/shutter, strip GPS on export",
      f"""<p>Checking what camera and lens took a photo, reading its capture date and GPS location, verifying shutter count, or making sure you don’t leak sensitive metadata before sharing online shouldn’t require uploading 40 MB originals to random websites.</p>
<p><strong><a href="/en/">Flipic Lens</a></strong> gives Mac users a fast, completely offline two-tier EXIF viewer: <strong>press <kbd>I</kbd> (free)</strong> for a clean docked info sidebar that updates as you arrow through a folder, or <strong>press <kbd>⌘I</kbd> (Pro)</strong> to search every raw tag, serial number and MakerNote—everything runs locally on your Mac.</p>
<h2>1. Free EXIF, IPTC &amp; GPS viewer (press I)</h2>
<figure>{shot('exif.webp', 'Flipic Lens photo info sidebar displaying camera model, lens, shutter speed, aperture, ISO, date taken, IPTC caption and color profile', 1440, 900)}<figcaption>Press I to dock Photo Info beside your image without blocking it; press ⇧I to toggle between Essentials and All fields.</figcaption></figure>
<ul>
<li><strong>Updates live as you browse:</strong> Keep the panel open while pressing <kbd>←</kbd> <kbd>→</kbd> to compare shutter speed, aperture, ISO, focal length, resolution, color space and file size across every shot in the folder.</li>
<li><strong>Read &amp; translate IPTC captions:</strong> Headline, description, creator, copyright and keywords sit right at the top for copying—with on-device translation on macOS 15+.</li>
<li><strong>On-demand GPS map:</strong> Photos with location tags show a small map that only loads when you click <em>Show Map</em>, keeping browsing private and instant (with automatic coordinate correction in mainland China).</li>
</ul>
<h2>Finder Get Info vs Preview vs Flipic Lens</h2>
<table><thead><tr><th>Metadata task</th><th>Finder / Preview</th><th>Flipic Lens Free (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>
<tr><td>Dimensions, format, file size, date</td><td>Basic</td><td>Full, live on paging</td><td>Full &amp; searchable</td></tr>
<tr><td>Camera, lens, exposure, ISO, color profile</td><td>Preview Inspector</td><td>One-screen sidebar (⇧I for All)</td><td>6 categories + raw tag search</td></tr>
<tr><td>IPTC caption, keywords &amp; translate</td><td>No translation</td><td>Copy + on-device translate</td><td>Full view + copy</td></tr>
<tr><td>Shutter count &amp; body/lens serials</td><td>Usually hidden</td><td>—</td><td>MakerNotes search + pin to sidebar</td></tr>
<tr><td>Strip GPS / serials on export</td><td>Extra steps</td><td>One-click checkboxes (⌘S)</td><td>Included</td></tr>
<tr><td>Offline copyright proof (PDF / PNG)</td><td>Not supported</td><td>—</td><td>Adjacent frames + SHA-256 hash</td></tr>
</tbody></table>
<h2>2. Search shutter count &amp; serial numbers offline (⌘I, Pro)</h2>
<figure>{shot('pro-exif-en.webp', 'Flipic Lens Pro EXIF Inspector showing NIKON Z 8 body serial number, 42,857 shutter count and lens serial number pinned to the sidebar', 1680, 1338)}<figcaption>Press ⌘I to search any field or raw English EXIF tag (shutter, serial, AF, ISO) and click the pin icon to keep key hardware specs visible in your daily sidebar.</figcaption></figure>
<p>Shooting with two identical camera bodies or buying a used lens/body? Open the <strong>Pro EXIF Inspector (<kbd>⌘I</kbd>)</strong> to search MakerNotes directly and pin fields like Body Serial Number, Lens Serial Number and Shutter Count back to your everyday sidebar. See more in our <a href="/en/guides/check-shutter-count-serial-copyright-proof-mac/">shutter count &amp; copyright proof guide</a>.</p>
<figure>{shot('copyright-proof-en.webp', 'Flipic Lens Original Authorship & Metadata Proof builder with Full vs Masked modes, adjacent frame evidence and SHA-256 hash', 1920, 1458)}<figcaption>Generate an offline Original Authorship &amp; Metadata Proof PDF or PNG straight from ⌘I—with Full (Appeal) and Masked (Public) privacy modes.</figcaption></figure>
<h2>3. Turn EXIF into clean borders—or strip it before sharing</h2>
<figure>{shot('exif-frame-en.webp', 'Flipic Lens EXIF photo frame on a Santorini image with camera model, lens, focal length, aperture, shutter speed and ISO along the bottom border', 1440, 900)}<figcaption>Press ⇧B to frame any photo with automatic camera, lens and exposure captions for portfolios and social posts—completely free.</figcaption></figure>
<ul>
<li><strong>Free EXIF Photo Frames (<kbd>⇧B</kbd>):</strong> Automatically typeset body, lens, focal length, aperture, shutter and ISO on clean white, black or blurred borders. Learn more in <a href="/en/guides/exif-photo-frame-mac/">How to add an EXIF photo frame on Mac</a>.</li>
<li><strong>Strip GPS &amp; serial numbers before posting (free):</strong> Under <kbd>⌘S</kbd> Export or <kbd>⇧⌘C</kbd> Batch Convert, independently strip GPS location or camera/lens serial numbers while keeping the rest of your shooting info intact.</li>
</ul>""",
      howto=[
          "Open any JPEG, HEIC, PNG, WebP or camera RAW file in Flipic Lens",
          "Press I to inspect camera, lens, exposure, IPTC caption and GPS map; press ⇧I for Essentials vs All fields",
          "Press ⌘I (Pro / 7-day trial) to search shutter count, body/lens serial numbers and MakerNotes, pin fields to the sidebar, or export a copyright proof PDF",
          "Press ⌘S and check Strip GPS or Strip Serial Numbers when sharing copies publicly",
      ],
      faq=[
          ("Is viewing photo EXIF data free in Flipic Lens?",
           "Yes. The docked Photo Info panel (I / ⇧I), IPTC reading & translation, on-demand GPS map, EXIF Photo Frames (⇧B) and GPS/serial stripping on export are completely free. The searchable ⌘I Pro EXIF Inspector (shutter count, serials, pinning) and offline Copyright Proof PDF are included in the 7-day trial and optional Pro upgrade."),
          ("Does Flipic Lens upload my photos to read EXIF metadata?",
           "Never. All EXIF, IPTC, MakerNotes and SHA-256 calculations run 100% locally on your Mac. The optional map loads only after you click Show Map."),
          ("Why do some images lack shutter count or lens serial numbers?",
           "Only unstripped camera originals (JPG or RAW) retain vendor MakerNotes containing shutter counts and serial numbers. Social networks and messaging apps usually strip those tags on upload."),
      ], title_suffix=False)

guide("en", "/en/guides/combine-photos-side-by-side-vertical-mac/", "Combine Photos Side by Side, Vertical Strip & Grid on Mac",
      "Combine photos & long strips on Mac",
      "Merge two or more photos side by side, stitch a vertical long strip, or make clean 2×2 / 9-up grids free offline on Mac with Flipic Lens Collage Studio.",
      "Side-by-side, vertical strips, 2×2 grids & crisp export",
      f"""<p>Putting two photos side by side for a before/after, stitching several landscape shots into a vertical strip, or laying out a clean 4-up grid shouldn’t mean uploading private images to ad-heavy web tools or opening Photoshop.</p>
<p><strong><a href="/en/">Flipic Lens</a></strong> includes <strong>Collage Studio</strong> (Tools › Collage Studio)—standard grids and horizontal or vertical long-strip stitching are completely free, rendered locally at full print quality.</p>
{collage_samples_html("en")}
<h2>Three ways to combine photos offline on Mac</h2>
<table><thead><tr><th>Layout goal</th><th>Mode</th><th>Controls</th><th>Free / Pro</th></tr></thead><tbody>
<tr><td>Side-by-side / horizontal triptych</td><td>Long Strip (Horizontal)</td><td>Margins, pixel spacing, hairline borders &amp; radius</td><td>Free</td></tr>
<tr><td>Vertical photo strip / scrolling story</td><td>Long Strip (Vertical)</td><td>Auto width alignment, full-resolution export</td><td>Free</td></tr>
<tr><td>2×2 / 9-up grid or editorial album spread</td><td>Template Grids / Freeform</td><td>Paper textures, 1 hero + 3 details, local 2×2 groups</td><td>Grids Free · Freeform Pro</td></tr>
</tbody></table>
<figure>{shot('collage-studio-en.webp', 'Flipic Lens Collage Studio interface with paper backdrop, editable 2×2 group, spacing, border and radius controls', 1600, 1018)}<figcaption>Everything renders live in Tools › Collage Studio; open layouts autosave locally under Recent Collages.</figcaption></figure>
<h2>How to combine photos in 3 steps</h2>
<ol>
<li>Select the photos you want to merge inside the Flipic Lens Viewer or Workbench (hold <kbd>⌘</kbd> or press <kbd>⌘A</kbd>).</li>
<li>Choose <strong>Tools › Collage Studio</strong>.</li>
<li>Pick <strong>Long Strip</strong> for vertical/horizontal merges, <strong>Template Grids</strong> for 4-up or 9-up grids, or <strong>Freeform Canvas</strong> (Pro / 7-day trial) to mix local sub-grids on paper or custom backdrops, then export as crisp JPG or transparent PNG.</li>
</ol>
<p>See the full feature breakdown in our <a href="/en/guides/mac-photo-collage-maker-grid-freeform/">Mac Photo Collage Studio guide</a>, or print multi-up proof sheets with <a href="/en/guides/print-multiple-photos-one-page-contact-sheet-mac/">Batch Print &amp; PDF Contact Sheets (⌘P)</a>.</p>""",
      howto=[
          "Select two or more photos in Flipic Lens",
          "Open Tools › Collage Studio and pick Long Strip, Template Grids, or Freeform Canvas",
          "Tune spacing, borders and corner radius, then export full-resolution JPG or PNG",
      ],
      faq=[
          ("Is combining photos into a long strip or grid free on Mac?",
           "Yes. Template grids and both horizontal and vertical long strips in Flipic Lens are completely free with no watermark or resolution cap."),
          ("Does Collage Studio upload my photos to a server?",
           "No. Every layout and export runs 100% locally on your Mac."),
      ], title_suffix=False)

guide("en", "/en/guides/batch-resize-compress-images-mac/", "Batch Resize, Compress & Convert Images on Mac (Free, Offline)",
      "Batch resize & compress images",
      "Resize by long edge, target a max file size (MB), convert HEIC/PNG/JPG to sRGB, add watermarks & strip GPS offline on Mac with ⇧⌘C in Flipic Lens.",
      "Long-edge resize, MB cap, sRGB, watermarks & GPS stripping",
      f"""<p>Web forms capped at 1–2 MB, clients asking for 1600 px sRGB copies, or batches that need watermarks plus GPS removal before publishing—doing that one by one in Preview wastes time, and online compressors mean uploading private files.</p>
<p>Press <kbd>⇧⌘C</kbd> in <strong><a href="/en/">Flipic Lens</a></strong> to open the free offline <strong>Batch Convert &amp; Resize</strong> dialog and process an entire folder without touching your originals.</p>
<figure>{shot('convert.webp', 'Flipic Lens Batch Convert dialog showing format selector, quality slider and output folder options', 1440, 900)}<figcaption>⇧⌘C writes resized and converted copies to a separate folder with live progress and Cancel/Esc support.</figcaption></figure>
<h2>What one offline batch pass can do (Free)</h2>
<ul>
<li><strong>Resize by long edge:</strong> Cap widths/heights at 1080, 1600, 2048 px or any custom pixel limit.</li>
<li><strong>Target max file size (MB):</strong> Keep every exported photo under a specific MB threshold automatically.</li>
<li><strong>Convert formats &amp; sRGB:</strong> Convert between JPEG, PNG and HEIC with optional sRGB conversion for consistent web colors.</li>
<li><strong>Privacy stripping:</strong> Independently strip GPS coordinates and camera/lens serial numbers while retaining exposure info.</li>
<li><strong>Watermarks &amp; EXIF borders:</strong> Apply saved text/logo watermarks (with <code>{{index}}</code> numbering) or clean EXIF frames across the whole batch.</li>
</ul>
<figure>{shot('wm-editor-en.webp', 'Flipic Lens watermark editor showing tiled text watermark preview with angle and opacity sliders', 1440, 900)}<figcaption>Apply reusable text or logo watermarks across any batch without altering originals.</figcaption></figure>
<p>Only converting iPhone photos? See <a href="/en/guides/batch-convert-heic-to-jpg-mac/">4 ways to batch convert HEIC to JPG on Mac</a>, or add shooting captions with <a href="/en/guides/exif-photo-frame-mac/">EXIF Photo Frames (⇧B)</a>.</p>""",
      howto=[
          "Open your folder in Flipic Lens (or select a subset of images)",
          "Press ⇧⌘C to open Batch Convert, pick JPEG/PNG/HEIC, long-edge pixels or max MB size",
          "Optionally enable sRGB, GPS/serial stripping or a watermark, choose an output folder and start",
      ],
      faq=[
          ("Does batch resizing overwrite my original photos?",
           "Never. Flipic Lens always saves results to a separate destination folder or subfolder, never overwrites same-name originals, and supports Cancel/Esc mid-batch."),
          ("Can I compress photos to stay under 1.5 MB or 2 MB each?",
           "Yes. Both Export (⌘S) and Batch Convert (⇧⌘C) support setting a target file size cap in MB."),
      ], title_suffix=False)

guide("en", "/en/guides/copy-text-from-image-mac-offline/", "Copy Text from Any Image on Mac Offline (Free OCR & Tables)",
      "Copy text from images offline (Mac)",
      "Copy text straight from screenshots, documents & photos on Mac without uploading. Free instant OCR in Flipic Lens plus optional 13 MB table model.",
      "Instant offline OCR on open, Excel-ready tables, zero uploads",
      f"""<p>Grabbing text from a screenshot, receipt, poster or printed table shouldn’t require uploading sensitive documents to an online OCR site. <strong><a href="/en/">Flipic Lens</a></strong> runs offline text recognition the moment any image opens—completely free, with zero waiting.</p>
<figure>{shot('browse-01.webp', 'Flipic Lens image viewer ready for instant offline text selection while browsing a folder', 1440, 900)}<figcaption>Open any photo or screenshot and drag-select text immediately, or right-click › Copy All Text in Image.</figcaption></figure>
<h2>Why Flipic Lens OCR feels effortless</h2>
<ul>
<li><strong>Instant on open + pre-scans neighbors:</strong> As you arrow through a folder, the previous and next photos are already recognized in the background.</li>
<li><strong>Optional ~13 MB on-device accuracy model:</strong> Download once in <em>Settings › Viewing › Text</em> (PP-OCRv6 Small, Apache-2.0) for dramatically cleaner screenshot, document and receipt text—and <strong>paste tables directly into Excel or Numbers with intact cells</strong>.</li>
<li><strong>100% private &amp; offline:</strong> Your contracts, IDs and code screenshots never leave your Mac.</li>
<li><strong>Search across a whole folder by text (Pro):</strong> Press <kbd>⌘F</kbd> and type words like “invoice” or “WiFi” to filter every photo containing that text.</li>
</ul>
<figure>{shot('pro-text-en.webp', 'Flipic Lens text search filtering a folder for the word invoice', 1440, 900)}<figcaption>Copying text inside any open photo is free; Pro adds full-folder text search with ⌘F.</figcaption></figure>
<p>Looking to read embedded metadata captions instead? See <a href="/en/guides/read-iptc-caption-mac/">How to read IPTC captions on Mac</a>.</p>""",
      howto=[
          "Open any screenshot, document photo or image in Flipic Lens",
          "Drag-select text directly on the image or right-click › Copy All Text in Image",
          "Optional: download the ~13 MB on-device model under Settings › Viewing › Text for higher accuracy and spreadsheet-ready table pasting",
      ],
      faq=[
          ("Is copying text from images free and offline in Flipic Lens?",
           "Yes. Built-in text recognition and the optional ~13 MB high-accuracy model both run completely offline on your Mac for free—nothing is ever uploaded."),
          ("Can I paste recognized tables directly into Excel or Numbers?",
           "Yes. After downloading the optional ~13 MB model in Settings › Viewing › Text, copied tables keep their rows and columns when pasted into Excel or Numbers."),
      ], title_suffix=False)

# ---------------------------------------------------------------- 渲染

WAITLIST = {
    "zh": {
        "h": "想要 Windows 版吗",
        "p": "现在只有 Mac 版，Windows 版还没有，也不一定会做。想用的话留个邮箱，人够多我们就做。做出来只发一封邮件告诉你，邮箱不会用在别的地方。",
        "label": "邮箱", "ph": "你的邮箱", "btn": "留下邮箱", "link": "用 Windows？",
        "sending": "提交中", "ok": "记下了，做出来会告诉你。",
        "invalid": "这个邮箱看起来不对，检查一下再试。",
        "error": "没提交成功，过一会儿再试一次。",
        "busy": "今天提交的人太多了，明天再试一次。",
        "nojs": "提交需要开启 JavaScript。",
    },
    "en": {
        "h": "Want a Windows version?",
        "p": "Flipic Lens only runs on Mac for now. There is no Windows version yet, and no promise of one. If you would use it, leave your email. If enough people ask, we will build it, and we will send you one email when it is ready. We use the address for nothing else.",
        "label": "Email", "ph": "Your email", "btn": "Notify me", "link": "On Windows?",
        "sending": "Sending", "ok": "Got it. We will tell you if it gets made.",
        "invalid": "That email address doesn\u2019t look right. Please check it and try again.",
        "error": "That didn\u2019t go through. Please try again in a moment.",
        "busy": "Too many sign-ups today. Please try again tomorrow.",
        "nojs": "You need JavaScript turned on to submit this.",
    },
}


def waitlist_block(lang):
    w = WAITLIST[lang]
    msgs = {k: w[k] for k in ("sending", "ok", "invalid", "error", "busy")}
    return f"""<section class="wrap waitlist" id="windows">
  <h2>{w['h']}</h2>
  <p>{w['p']}</p>
  <form class="wl-form" data-lang="{lang}" data-msg="{esc(json.dumps(msgs, ensure_ascii=False))}" novalidate hidden>
    <label class="sr" for="wl-email">{w['label']}</label>
    <input id="wl-email" type="email" name="email" inputmode="email" autocomplete="email" maxlength="254" placeholder="{w['ph']}" required>
    <div class="wl-hp" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
    <button class="btn" type="submit">{w['btn']}</button>
  </form>
  <p class="wl-status" role="status" aria-live="polite"></p>
  <noscript><p class="wl-status">{w['nojs']}</p></noscript>
</section>
"""


HOME_PRO = {
    "zh": ("免费版够用吗", "够用。上面说的看图、质检、打星、参数相框和批量工具都是免费的，以后也会一直免费。如果你经常一次要挑几百上千张照片，可以看看 Pro：里面有 5 视图多项目工作台（含 2–9 图同屏对比与独立照片信息栏）、放大到眼睛、按客户文件名清单挑图、自定义 .cube 3D LUT、另外八款胶片滤镜和导出预设，一次买断。平时看看照片的话用不上，不用买。", "/pro/", "看看 Pro 有什么"),
    "en": ("Is the free version enough?", "Yes. Everything above—viewing, inspection overlays, ratings, EXIF frames and batch tools—is free and will stay free. If you regularly cull hundreds or thousands of photos per shoot, take a look at Pro: it adds the 5-view Workbench (with 2–9 multi-photo compare and a docked Photo Info card), zoom to eyes, matching from a client’s filename list, custom .cube 3D LUTs, the other eight film looks and export presets for a one-time price.", "/en/pro/", "See what Pro adds"),
}


# 用户原话：只放真实说过的话，可以截短，不改意思；署名用对方同意的称呼。
# 没有某种语言的真实评价时这个语言的首页不出这一段，不把别的语言翻译过来充数。
VOICES = {
    "zh": {
        "title": "用的人怎么说",
        "note": "",
        "items": [
            ("也跟作者反馈了些功能想法，两三天就更新出来了，真的牛皮！……作为摄影师或者设计师，这可能是目前来说，能找到的最好用且免费的看图软件了。", "小红书用户的推荐笔记"),
            ("我感觉这个软件已经很接近完美了，感觉没有什么特别需要太改进的地方", "摄影师"),
            ("你这个软件是我用过最牛逼的", "新闻工作者"),
            ("我17万张打开了 居然不卡 牛逼", "外接硬盘里存了 17 万张照片的用户"),
            ("就是功能强化版的win上的picasa那个配套的看图器", "小红书用户"),
            ("非常精简好用，除了转向和裁切，滚轮可以缩放图片，软件装好才11.5兆。", "小红书用户的推荐笔记"),
        ],
    },
    # 英文页是中文原话的译文，页面上写明是翻译，并链回中文原文
    "en": {
        "title": "What people using it say",
        "note": 'Translated from Chinese. The original wording is on the <a href="/#voices" hreflang="zh-CN">Chinese page</a>.',
        "items": [
            ("I sent the author a few feature ideas and they shipped two or three days later. Seriously impressive! … For a photographer or designer, this may be the best free photo viewer you can find right now.", "From a recommendation post on Xiaohongshu (RedNote)"),
            ("I feel this app is already very close to perfect. I can’t think of anything that really needs improving.", "Photographer"),
            ("Your app is the most badass one I’ve ever used.", "Journalist"),
            ("I opened 170,000 photos and it didn’t even lag. Insane.", "A user with 170,000 photos on an external drive"),
            ("It’s basically a beefed-up version of the viewer that came with Picasa on Windows.", "Xiaohongshu (RedNote) user"),
            ("Very lean and easy to use. Besides rotating and cropping, the scroll wheel zooms the photo, and the whole app is only 11.5 MB installed.", "From a recommendation post on Xiaohongshu (RedNote)"),
        ],
    },
}


def voices_block(lang):
    v = VOICES.get(lang)
    if not v or not v["items"]:
        return ""
    # 条数是单数时第一条横跨两列，免得最后一行空半边
    lead = len(v["items"]) % 2 == 1 and len(v["items"]) > 1
    cls = ' class="lead"'
    items = "".join(f'<li{cls if lead and i == 0 else ""}><blockquote><p>{esc(q)}</p></blockquote><span>{esc(who)}</span></li>'
                    for i, (q, who) in enumerate(v["items"]))
    solo = " solo" if len(v["items"]) == 1 else ""
    note = f'<p class="voices-note">{v["note"]}</p>' if v.get("note") else ""
    return f'<section class="wrap voices{solo}" id="voices"><h2>{v["title"]}</h2><ul>{items}</ul>{note}</section>\n'


def studio_feature_list(lang):
    st = STUDIO.get(lang) or STUDIO["en"]
    ep = EXPORT_PNG.get(lang) or EXPORT_PNG["en"]
    grids, canvas, exif = st["rows"]
    return [grids, ep[0], f"Pro · {canvas} · {exif}"]


def studio_sections(lang):
    """Two real app screenshots, using the site's regular alternating feature layout."""
    suffix = ".webp" if lang in ("zh", "zh-hant") else "-en.webp"
    st = STUDIO.get(lang) or STUDIO["en"]
    ep = EXPORT_PNG.get(lang) or EXPORT_PNG["en"]
    sections = []
    for key, slug, flip in (("collage", "collage-studio", ""), ("exif", "pro-exif", " flip")):
        title, intro, detail, alt = st[key]
        if key == "collage":
            guide_url = ALT_MAP[COLLAGE_GUIDES][lang]
            detail += f' <a href="{guide_url}#png-export">{esc(ep[0])} →</a>'
        image = slug + suffix
        sections.append(f"""<section class="feature{flip}" id="{slug}">
  <div class="copytext"><h2>{esc(title)}</h2><p>{intro}</p><p>{detail}</p></div>
  {shot(image, alt, *shot_size(image))}
</section>
""")
        if key == "collage":
            sections.append(collage_samples_html(lang))
    return "".join(sections)


def render_home(lang):
    h = HOME[lang]
    t = T[lang]
    path = t["home"]
    media_lang = t.get("media_lang", lang)
    mp4_url = f"{MEDIA}flipic-lens-promo-{media_lang}.mp4"
    poster_url = f"{MEDIA}flipic-lens-promo-{media_lang}-poster.webp"
    video_name = t.get("video_name") or ("Flipic Lens 42 秒产品宣传片（Mac 看图、挑片、24 款滤镜与拼图工作台）" if lang == "zh" else "Flipic Lens 42s Product Film (Mac Photo Viewer, RAW Culling, 24 Film Looks & Collage)")
    video_desc = t.get("video_desc") or (
        "42 秒实机演示：解决 Mac 预览不能方向键翻图痛点，秒开 26 种相机 RAW 与外接硬盘，婚礼旅拍按住 0 查 100% 焦点与 XMP 标星、Pro 工作台多图对比与闭眼清理、24 款胶片风格滤镜（免费 8 款 + 黑柔/暗角）、本地拼图工作台与 EXIF 相框。"
        if lang == "zh" else
        "42-second real-UI overview: arrow-key through 26 camera RAW formats on external drives, hold 0 for 100% focus & XMP stars, Pro Workbench multi-compare & AI blink check, 24 Film & Style Looks (8 free + Black Mist), local Collage Studio, EXIF frames & offline OCR."
    )
    schema = [org_schema(), website_schema(lang), app_schema(lang, h["desc"]),
              faq_schema(h["faq"] + (h["wm_faq"] if SHOW_WATERMARK else []), lang),
              {"@context": "https://schema.org", "@type": "VideoObject", "name": video_name, "description": video_desc,
               "thumbnailUrl": f"{BASE}{poster_url}", "contentUrl": f"{BASE}{mp4_url}",
               "uploadDate": f"{UPDATED}T00:00:00+08:00", "duration": "PT42S", "inLanguage": t["lang"]}]
    out = head(lang, path, h["title"], h["desc"], schema) + header(lang, path)
    tab_reel = t.get("tab_reel") or ("▶ 42 秒功能宣传片" if lang == "zh" else "▶ 42s Product Film")
    tab_deck = t.get("tab_deck") or ("← → 键盘试翻（8 张）" if lang == "zh" else "← → Try Arrow Keys (8 photos)")
    reel_meta = t.get("reel_meta") or (
        "42 秒实机功能演示：方向键秒翻 26 种 RAW、婚礼旅拍挑片与 H/J/K/A 质检、Pro 工作台多图对比、24 款滤镜（免费 8 款）与本地拼图工作台（右下角可开轻触按键音效）。"
        if lang == "zh" else
        "42s real-UI overview: instant arrow-key RAW browsing, focus & XMP culling, Pro Workbench multi-compare, 24 film looks (8 free) & local Collage Studio (unmute for subtle key clicks)."
    )
    stage_label = t.get("stage_label") or ("产品演示" if lang == "zh" else "Product demo")
    kicker_txt = h["eyebrow"] if "flipic lens" in h["eyebrow"].lower() else f"Flipic Lens · {h['eyebrow']}"
    out += f"""<main id="main">
<section class="wrap hero">
  <h1 class="rise"><span class="h1-kicker">{kicker_txt}</span> <span class="h1-main">{h['h1']}</span></h1>
  <p class="lede rise">{h['lede']}</p>
  <div class="rise">{download_block(lang, brew=True, win=SHOW_WINDOWS_WAITLIST)}</div>
</section>
<section class="wrap stage" aria-label="{esc(stage_label)}">
  <div class="stage-tabs" role="tablist">
    <button type="button" class="stage-tab on" role="tab" aria-selected="true" data-stage="reel">{tab_reel}</button>
    <button type="button" class="stage-tab" role="tab" aria-selected="false" data-stage="deck">{tab_deck}</button>
  </div>
  <div class="stage-panel" data-panel="reel">
    <div class="reel-frame">
      <video class="reel-video" autoplay muted loop playsinline controls preload="metadata" poster="{poster_url}" width="1600" height="900" aria-label="{esc(video_name)}">
        <source src="{mp4_url}" type="video/mp4">
      </video>
    </div>
    <p class="reel-meta">{reel_meta}</p>
  </div>
  <div class="stage-panel" data-panel="deck" hidden>
    {paging_demo(lang)}
  </div>
</section>
<div class="wrap" id="features">
"""
    feats = list(h["features"]) + [h["film_feature"]] + ([h["wm_feature"]] if SHOW_WATERMARK else [])
    for i, (img, alt, h2, body) in enumerate(feats):
        if i == 2:
            out += studio_sections(lang)
        dims = shot_size(img)
        out += f"""<section class="feature{' flip' if i % 2 else ''}">
  <div class="copytext"><h2>{h2}</h2>{body}</div>
  {shot(img, alt, *dims)}
</section>
"""
    cta_href = f"{t['home']}features/"
    cta_lead, cta_btn = home_features_cta(lang)
    out += f'<div class="features-cta-bar"><p>{cta_lead}</p><a class="btn" href="{cta_href}">{esc(cta_btn)}</a></div>\n'
    out += "</div>\n"
    out += voices_block(lang)
    more = "".join(f"<li><b>{esc(a)}</b>{esc(b)}</li>" for a, b in h["more"])
    out += f'<section class="wrap more"><h2>{h["more_title"]}</h2><ul>{more}</ul></section>\n'
    vs_rows = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class=\"yes\">{esc(c)}</td></tr>" for a, b, c in h["vs"])
    keys_rows = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in h["keys"])
    hd = h["vs_head"]
    out += f"""<section class="wrap tables"><div class="cols">
  <div><h2>{h['vs_title']}</h2><table><thead><tr><th>{hd[0]}</th><th>{hd[1]}</th><th>{hd[2]}</th></tr></thead><tbody>{vs_rows}</tbody></table></div>
  <div><h2>{h['keys_title']}</h2><table><tbody>{keys_rows}</tbody></table></div>
</div></section>
"""
    pro = HOME_PRO[lang]
    out += f'<section class="wrap pro-note"><h2>{pro[0]}</h2><p>{pro[1]}</p><p><a href="{pro[2]}">{pro[3]}</a></p></section>\n'
    guides_hub_path = t.get("guides_hub_path", "/guides/" if lang == "zh" else "/en/guides/")
    listed_guides = [g for g in GUIDES[lang] if not g.get("unlisted")]
    all_guides_link = t.get("all_guides_link", f"查看全部 {len(listed_guides)} 篇指南 →" if lang == "zh" else f"Browse all {len(listed_guides)} guides →")
    items = "".join(f'<li><a href="{g["path"]}"><b>{esc(g["title"])}</b><span>{esc(g["summary"])}</span></a></li>' for g in listed_guides)
    out += f'<section class="wrap guides" id="guides"><h2>{h["guides_title"]}</h2><ol>{items}</ol><p style="margin-top:1.25rem"><a href="{guides_hub_path}">{esc(all_guides_link)}</a></p></section>\n'
    faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in h["faq"] + (h["wm_faq"] if SHOW_WATERMARK else []))
    out += f'<section class="wrap faq" id="faq"><h2>{t["faq"]}</h2>{faqs}</section>\n'
    out += f'<section class="wrap end"><h2>{h["end"]}</h2>{download_block(lang)}</section>\n'
    if SHOW_WINDOWS_WAITLIST:
        out += waitlist_block(lang)
    out += "</main>\n"
    return out + footer(lang)


def render_guide(lang, g):
    t = T[lang]
    guides_hub = t.get("guides_hub_path", "/guides/" if lang == "zh" else "/en/guides/")
    extra = ""
    if g["path"] == ALT_MAP[COLLAGE_GUIDES][lang]:
        extra = collage_samples_html(lang) + (png_guide(lang) if lang in EXPORT_PNG else "")
    if g.get("paging_demo"):
        extra += paging_demo(lang)
    schema = [crumbs_schema(lang, g["title"], g["path"]),
              {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
               "inLanguage": t["lang"], "datePublished": g["published"], "dateModified": g["updated"], "image": og_image_url(lang),
               "mainEntityOfPage": f"{BASE}{g['path']}",
               "author": {"@type": "Organization", "@id": f"{BASE}/#organization", "name": "Flipic Lens", "url": f"{BASE}/"},
               "publisher": {"@type": "Organization", "@id": f"{BASE}/#organization", "name": "Flipic Lens", "url": f"{BASE}/",
                             "logo": {"@type": "ImageObject", "url": f"{BASE}/icon-256.png"}}}]
    if g["howto"]:
        schema.append({"@context": "https://schema.org", "@type": "HowTo", "name": g["title"], "inLanguage": t["lang"],
                       "tool": [{"@type": "HowToTool", "name": "Flipic Lens"}],
                       "step": [{"@type": "HowToStep", "position": i + 1, "text": s} for i, s in enumerate(g["howto"])]})
    if g["faq"]:
        schema.append(faq_schema(g["faq"], lang))
    suffix = ""
    if g["title_suffix"]:
        suffix = " | Flipic Lens"
    page_title = g["title"] + suffix
    out = head(lang, g["path"], page_title, g["desc"], schema, og_type="article") + header(lang, g["path"])
    related = "".join(f'<a href="{o["path"]}">{esc(o["title"])}</a>' for o in GUIDES[lang] if o is not g and not o.get("unlisted"))
    faq_html = ""
    if g["faq"]:
        faq_items = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in g["faq"])
        faq_html = f'<section class="faq"><h2>{t["faq"]}</h2>{faq_items}</section>\n'
    updated_line = t.get("updated_prefix", "更新于 " if lang == "zh" else "Updated ") + g["updated"]
    out += f"""<main id="main" class="narrow article">
<p class="crumbs"><a href="{t['home']}">{t['crumbs_home']}</a> › <a href="{guides_hub}">{t['crumbs_guides']}</a></p>
<h1>{esc(g['title'])}</h1>
<p class="updated">{updated_line}</p>
<div class="prose">{g['body']}{extra}</div>
{faq_html}<div class="cta"><p>{t['cta']}</p>{download_block(lang)}</div>
<nav class="related" aria-label="{t['related']}"><h2>{t['related']}</h2>{related}</nav>
</main>
"""
    return out + footer(lang)


GUIDES_HUB = {
    "zh": {
        "title": "Mac 看图、RAW 挑片与摄影工具对比指南",
        "desc": "Flipic Lens 完整使用指南与 Mac 看图软件实测对比：外接硬盘 17 万张挑片、多机位 RAW+JPG 导出、Photo Mechanic / Bridge / FastRawViewer 对比与摄影质检。",
        "h1": "Mac 看图与挑片指南",
        "lede": "面向 Mac 摄影师的实测指南、软件横评与提速方法：从「预览」不能方向键翻图，到外接 exFAT 硬盘十几万张照片挑片与多机位 RAW 交付。",
        "categories": [
            ("看图提速、全格式与外接硬盘", ["mac-next-image", "mac-view-exif-photo-info", "mac-view-raw", "mac-view-psd-ico-icns-webp-avif-finder-icons", "external-drive-slow-photos-mac", "mac-large-photo-folder-exfat-compare", "mac-photo-viewer-benchmark", "windows-image-viewer-for-mac"]),
            ("Mac 看图与挑片软件横评", ["compare", "lightroom-culling-mac-alternative", "faststone-acdsee-mac-alternative", "apolloone-mac", "photo-mechanic-mac", "fastrawviewer-mac", "adobe-bridge-mac", "xnview-mp-mac", "flowvision-mac", "honeyview-mac-alternative", "mac-image-viewer-recommend", "mac-collage-software-compare", "canva-meitu-collage-mac-alternative", "ps-indesign-wedding-album-collage-mac"]),
            ("RAW 挑片、拼图、举证与导出", ["cull-event-photos", "mac-raw-jpg-culling-export-compare", "star-rating-lightroom", "burst-closed-eyes-cleanup", "check-focus-histogram-zebra-mac", "mac-photo-collage-grid-freeform", "mac-merge-combine-photos-long-strip", "mac-batch-resize-compress-images", "mac-copy-text-from-image-ocr", "mac-check-shutter-count-exif-copyright-proof", "mac-batch-print-photos-contact-sheet-pdf", "heic-to-jpg-mac", "exif-photo-frame-mac", "exif-batch-rename-photos-mac", "cube-lut-preview-photos-mac", "match-client-photo-list-mac", "read-iptc-caption-mac", "fix-wrong-image-extension-mac"]),
        ],
    },
    "en": {
        "title": "Mac Photo Viewer & RAW Culling Guides",
        "desc": "Hands-on guides and honest tool comparisons for Mac photographers: arrow-key browsing, 170k exFAT external drives, multi-camera RAW+JPG culling, and Lightroom-ready XMP ratings.",
        "h1": "Mac Photo Viewing & Culling Guides",
        "lede": "Practical workflows, reproducible benchmarks, and honest comparisons for photographers moving between Finder, Preview, Lightroom Classic, Photo Mechanic, FastRawViewer, and Adobe Bridge.",
        "categories": [
            ("Fast Browsing, All Formats & External Drives", ["mac-preview-next-image", "view-exif-data-photo-info-mac", "view-raw-files-mac", "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons", "fast-photo-viewer-external-hard-drive-mac", "cull-large-photo-folders-exfat-mac", "mac-photo-viewer-benchmark", "irfanview-for-mac", "mac-photo-viewer-like-windows"]),
            ("Mac Photo Viewer Comparisons", ["compare", "lightroom-culling-alternative-mac", "faststone-acdsee-alternative-mac", "photo-mechanic-alternative-mac", "fastrawviewer-alternative-mac", "adobe-bridge-alternative-mac", "xnview-mp-alternative-mac", "apolloone-alternative", "flowvision-alternative", "honeyview-bandiview-alternative-mac", "open-source-image-viewers-mac", "turbocollage-collageit-alternative-mac", "canva-vs-local-collage-maker-mac", "photoshop-indesign-photo-collage-alternative-mac"]),
            ("RAW Culling, Collage, EXIF & Print", ["cull-photos-on-mac", "cull-before-lightroom", "multi-camera-raw-jpg-culling-export-mac", "check-focus-histogram-zebra-mac", "compare-photos-side-by-side-mac", "mac-photo-collage-maker-grid-freeform", "combine-photos-side-by-side-vertical-mac", "batch-resize-compress-images-mac", "copy-text-from-image-mac-offline", "check-shutter-count-serial-copyright-proof-mac", "print-multiple-photos-one-page-contact-sheet-mac", "batch-convert-heic-to-jpg-mac", "exif-photo-frame-mac", "exif-batch-rename-photos-mac", "cube-lut-preview-photos-mac", "match-client-photo-list-mac", "read-iptc-caption-mac", "fix-wrong-image-extension-mac"]),
        ],
    },
}

CHANGELOG = {}


def render_guides_hub(lang):
    t = T[lang]
    hub = GUIDES_HUB[lang]
    path = t.get("guides_hub_path", "/guides/" if lang == "zh" else "/en/guides/")
    by_slug = {}
    for g in GUIDES[lang]:
        if g.get("unlisted"):
            continue
        slug = g["path"].strip("/").split("/")[-1]
        by_slug[slug] = g
    used = set()
    sections = []
    item_list = []
    pos = 1
    for cat_title, slugs in hub["categories"]:
        lis = []
        for s in slugs:
            g = by_slug.get(s)
            if not g or g["path"] in used:
                continue
            used.add(g["path"])
            lis.append(f'<li><a href="{g["path"]}"><b>{esc(g["title"])}</b><span>{esc(g["summary"])}</span></a></li>')
            item_list.append({"@type": "ListItem", "position": pos, "name": g["title"], "url": f"{BASE}{g['path']}"})
            pos += 1
        if lis:
            sections.append(f'<section class="wrap guides" style="padding-block:2.25rem"><h2>{esc(cat_title)}</h2><ol>{"".join(lis)}</ol></section>')
    # Append any remaining guides not explicitly listed in categories
    rem = [g for g in GUIDES[lang] if not g.get("unlisted") and g["path"] not in used]
    if rem:
        lis = "".join(f'<li><a href="{g["path"]}"><b>{esc(g["title"])}</b><span>{esc(g["summary"])}</span></a></li>' for g in rem)
        for g in rem:
            item_list.append({"@type": "ListItem", "position": pos, "name": g["title"], "url": f"{BASE}{g['path']}"})
            pos += 1
        sections.append(f'<section class="wrap guides" style="padding-block:2.25rem"><h2>{esc(t["related"])}</h2><ol>{lis}</ol></section>')
    schema = [
        crumbs_schema(lang, t["crumbs_guides"], path, parent_guides=False),
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": hub["title"], "description": hub["desc"],
         "url": f"{BASE}{path}", "inLanguage": t["lang"],
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(item_list), "itemListElement": item_list}},
    ]
    out = head(lang, path, hub["title"] + " | Flipic Lens", hub["desc"], schema) + header(lang, path)
    out += f"""<main id="main">
<section class="wrap article" style="padding-bottom:1.5rem">
  <p class="crumbs"><a href="{t['home']}">{t['crumbs_home']}</a> › {esc(t['crumbs_guides'])}</p>
  <h1>{esc(hub['h1'])}</h1>
  <p class="lede">{esc(hub['lede'])}</p>
</section>
{"".join(sections)}
<section class="wrap" style="padding-block:2.5rem"><div class="cta"><p>{t['cta']}</p>{download_block(lang)}</div></section>
</main>
"""
    return out + footer(lang)


# ---------------------------------------------------------------- Pro 页

PRO = {
    "zh": {
        "path": "/pro/",
        "title": "Flipic Lens Pro：Mac 挑片批量工具",
        "desc": "Flipic Lens 免费版已经够大多数人用。Pro 加了工作台、放大到眼睛、语义/OCR 搜图、底图自由拼图与形状模板、⌘I 专业 EXIF 和离线原创版权证明，一次买断，下载就有 7 天试用。",
        "eyebrow": "给经常挑片、拼图与交付的摄影师",
        "h1": "Flipic Lens Pro",
        "lede": "给一次要挑几百上千张照片、做底图拼图模板，或者需要查机身序列号与导出版权证明的人多准备的几样东西。一次买断，下载 Flipic Lens 就能先试用 7 天。",
        "try": "下载，先试用 7 天",
        "hero_alt": "Flipic Lens Pro 工作台：左侧可折叠拍摄项目列表，中间胶片条视图配实时星级计数与 ⇅ 快捷排序，右侧一屏照片信息卡片显示 RGB 直方图、相机镜头、曝光参数与地点地图",
        "honest_title": "先说一句：大多数人用免费版就够了",
        "honest": [
            "看图、RAW 秒开、直方图与对焦框质检、EXIF 参数相框、打星、标记、按星级筛选、导出到文件夹、并排对比、清理相似和模糊的照片，这些都是免费的，代码也开源，以后不会改成要付费。",
            "Pro 是给经常一次处理几百上千张照片的人准备的。平时只是看看照片、偶尔挑几张的话，用不到它，不用买。卖 Pro 的收入用来继续维护 Flipic Lens，免费版也会一直更新。",
        ],
        "skip_title": "这些情况用不到 Pro",
        "skip": ["只是想双击图片，用方向键看完一个文件夹", "偶尔给照片打星、标记几张，再导出到一个文件夹", "清理手机里导出来的重复、模糊照片"],
        "workbench": {
            "h": "工作台：5 种视图 + 一屏照片信息栏",
            "body": [
                "另开一个窗口管一场一场的拍摄（菜单「窗口 › 工作台」，快捷键 <kbd>⌥⌘B</kbd>）。左侧每个拍摄文件夹是一个项目，可置顶、分组、标颜色、改状态（待挑 / 挑片中 / 已交付），按 <kbd>⌃⌘S</kbd> 随时折叠腾出整块屏幕。",
                "提供宫格、宫格 + 大图、胶片条（<kbd>T</kbd> 切换，底部或左右侧边自由停靠）、单张和 2–9 图多图对比 5 种视图。顶部一排实时统计 1★–5★ 数量角标，支持单击多选叠加（如同时选 1★+2★ 导出）、按「≤N★（含星级）」筛选，以及彩色圆点颜色标签多选筛选；右上角 <kbd>⇅</kbd> 支持按文件名、拍摄时间、星级等排序，点 <kbd>ⓘ</kbd> 或按 <kbd>I</kbd> 在最右侧贴边展开完整照片信息卡片（直方图、全参数、IPTC 翻译与地图一屏看完，窄屏自动切浮层）。支持全视图 <kbd>⌘A</kbd> 全选与批量导出为（<kbd>⌘S</kbd>）、调整尺寸、加水印与导出预设。",
                "还能按已标记、闭眼、模糊、连拍一键筛选：点「闭眼」，闭着眼的照片就单独列出来并框出人脸。",
            ],
            "img": "pro-closed-eyes.webp",
            "alt": "工作台按「闭眼」筛选，只剩 4 张，每张闭眼的脸上有橙色框",
        },
        "compare": {
            "h": "2–9 张多图同屏对比，信息栏随焦点联动",
            "body": "在工作台宫格或胶片条里选中 2 到 9 张相似连拍，一键进入自适应多图同屏对比（5 张自动上 3 下 2 铺满，不留黑空）。所有画面同步缩放、同步平移，按 <kbd>E</kbd> 一起放大到眼睛，用 <kbd>Tab</kbd> 或方向键切焦点格打星和标记，最右侧的照片信息栏与直方图实时跟着当前白框焦点切换。",
            "img": "pro-compare.webp",
            "alt": "Flipic Lens Pro 工作台 5 图同屏对比：上 3 下 2 铺满显示五张圣托里尼照片，当前白框焦点格与最右侧照片信息卡片同步显示直方图与拍摄参数",
        },
        "eyes": {
            "h": "放大到眼睛",
            "body": "按 <kbd>E</kbd> 一下放大到人物的两眼中间，往下翻页停在同一个位置，盯着眼睛看哪张对上了焦。",
            "shots": [("pro-eyes-fit.webp", "适应窗口的新娘照片", "整张看"), ("pro-eyes-zoom.webp", "按 E 以后放大到新娘的眼睛", "按 E 以后")],
        },
        "search": {
            "h": "按内容找照片",
            "body": [
                "按 <kbd>⌘F</kbd> 输入「猫」「海边」「夜景」，当前文件夹里拍到这些的照片就挑出来，底下的缩略图栏只剩找到的那几张。",
                "在设置里下载一次约 141 MB 的中文识别模型后，还能搜「布偶猫」这样的细分品种，或者一句话「海边奔跑的狗」。都在本机识别，照片不上传。",
            ],
            "img": "pro-search.webp",
            "alt": "搜「布偶猫」，在一个混着猫、狗、美食的文件夹里找到 10 张布偶猫",
        },
        "text": {
            "h": "按照片里的字找",
            "body": ["搜「发票」「会议纪要」「WiFi 密码」，图上有这几个字的照片排在最前面，简体繁体互通。拍过的菜单、通知、票据，不用一张张翻。"],
            "img": "pro-text.webp",
            "alt": "搜「发票」，找到一张拍下来的增值税发票",
        },
        "ba": {
            "h": "修图前后对比",
            "body": "原片和修过的那张叠在一起，按住 <kbd>\\</kbd> 看修图前，松开看修图后。也可以拖一条分割线左右对照，或者调修图后那张的透明度。Flipic Lens 会按文件名找到对应的两张，比如 IMG_1234.RAF 和 IMG_1234-编辑.jpg，或者导出文件夹里同名的那张。",
            "img": "pro-before-after.webp",
            "alt": "修图前后对比的分割视图：左边是原片，右边是调亮、调冷以后的版本",
        },
        "film": {
            "h": "十款胶片滤镜 + 自定义 .cube 3D LUT",
            "body": [
                "胶片滤镜面板里十款内置效果，「暖调人像」和「经典黑白」免费，另外八款是 Pro：日常暖色、浓郁反转片、清冷薄荷、细腻鲜艳、电影夜色、纪实灰调、柔和黑白、粗颗粒黑白。同时支持导入自己的 3D <code>.cube</code> LUT（索尼、富士、达芬奇、Adobe 导出的 17/33/64/65 级都支持，超过 64 级自动重采样）。下载后的 7 天试用里全部可用。",
                "按 <kbd>⇧F</kbd> 打开面板，强度、颗粒、光晕三个滑块可调，翻页时效果一直保持，原图不会被改。另存一份、⌘S 导出、批量转换和导出预设里都能直接套用内置胶片或已导入的 .cube LUT。",
            ],
            "img": "film.webp",
            "alt": "胶片滤镜面板：十款效果的缩略图，下面是强度、颗粒、光晕滑块",
        },
        "small_title": "还有这些",
        "small": [
            ("按客户文件名清单挑图", "客户从微信、飞书或邮件发来一串选片编号（哪怕夹杂文字或只写后四位），在「照片 › 按文件名清单挑图…」里整段粘贴，自动匹配文件夹里的原图（支持 .JPG 跨扩展名对应 .ARW/RAW 与 RAW+JPG 成对匹配），一键只看命中、全部标记或导出原图。"),
            ("导出预设", "把常用的导出方式存成预设，一步导出一批照片，快捷键是 ⌥⌘1 到 ⌥⌘9。预设除了格式、质量、尺寸上限和文件名模板，还能带上一款胶片/LUT、EXIF 参数相框{wm}。"),
            ("JPG 和 RAW 合并显示", "相机同时存 JPG 和 RAW 的话，同名的两个文件只显示成一张，张数不会翻倍，按 V 切换看哪一张。打星、标记、导出、删除都当成一张处理。"),
            ("按星级分到子文件夹", "打完星以后，可以把整个文件夹的照片按星级复制或移动到「5 星」「4 星」这样的子文件夹里。"),
            ("常用文件夹", "最多设 9 个常用文件夹，看图时按 ⌥1 到 ⌥9 就把当前照片复制或移动过去。"),
            ("删除没挑中的照片", "标记或打星挑完以后，可以把其余的照片一次移到废纸篓，删错了能马上放回来。"),
            ("一次在后期软件里打开多张", "把筛出来的照片一次在 Lightroom、Photoshop 或 Capture One 里打开，有 RAW 的打开 RAW。"),
            ("自定义同名文件", "复制、移动、删除照片时，同名的 xmp、dop、pp3 这类附属文件，或者 JPG 和 RAW，可以设置成跟着一起处理。"),
            ("原生批量打印与联系表 PDF（免费）", "选中多张照片按 ⌘P，免费设置每页 1 到 16 张、完整显示或铺满裁切、下方打印文件名，并可直接存储为多页 PDF。"),
        ],
        "buy": "购买 Pro",
        "price_note": "一次买断，之后的更新都能用。付款后马上拿到激活码，不用注册账号。激活码只限本人使用，最多激活你自己的 2 台 Mac。",
        "trial": "下载 Flipic Lens 就带 7 天试用，到期后免费功能照常可用。",
        "free_title": "免费和 Pro",
        "free_head": ("功能", "免费", "Pro"),
        "free_rows": [("看图、RAW 秒开、外接盘 SSD 缓存、HDR、幻灯片", "有", "有"),
                      ("直方图 (H)、过曝警示 (J)、焦点峰值 (K)、对焦框 (A)", "有", "有"),
                      ("评星、颜色标签（XMP + 访达）、标记、筛选", "有", "有"),
                      ("导出到文件夹、EXIF 参数相框、并排对比、清理模式", "有", "有"),
                      ("批量转格式、EXIF 模板批量重命名、水印与去序列号", "有", "有"),
                      ("工作台（5 视图、2–9 图对比、独立照片信息栏）", "", "有"), ("放大到眼睛", "", "有"), ("按内容、按照片里的字找照片", "", "有"),
                      ("按客户文件名清单挑图", "", "有"), ("修图前后对比", "", "有"), ("JPG 和 RAW 合并显示", "", "有"),
                      ("按星级分到子文件夹", "", "有"), ("常用文件夹 ⌥1–⌥9", "", "有"), ("删除没挑中的照片", "", "有"),
                      ("批量送进后期软件", "", "有"), ("自定义同名关联", "", "有"),
                      ("胶片滤镜：暖调人像、经典黑白", "有", "有"), ("胶片滤镜：另外八款 + 自定义 .cube 3D LUT", "", "有"), ("导出预设", "", "有"), ("生成原创版权证明（序列号/快门 + 相邻底片 + SHA-256 PDF）", "", "有")],
        "faq": [
            ("激活码怎么用？", "付款成功的页面上有激活码和「在 Flipic Lens 中激活」按钮，点一下就激活了。也可以复制激活码，粘贴到 Flipic Lens「设置 › Pro」里。"),
            ("要联网验证吗？", "第一次激活需要联网，把激活码绑定到这台 Mac，只发订单号和设备号的哈希。之后离线也能用，每隔一段时间联网核对一次；长时间（60 天）没联上网，联网一次就恢复。"),
            ("能装在几台 Mac 上？", "一个激活码只限购买者本人使用，最多激活你自己的 2 台 Mac。换电脑时，先在旧 Mac 的「设置 › Pro」里停用，空出名额；旧 Mac 坏了没法操作的，在 App 里「关于 › 反馈建议」告诉我们解绑。"),
            ("激活码丢了怎么办？", "在 <a href=\"https://pay.flipic.app/recover?lang=zh\">找回激活码</a> 页面输入付款邮箱和卡号后四位就能找回。"),
            ("我是在 Mac App Store 下载的，能用这里的激活码吗？", "不能。<a href=\"" + APP_STORE_URL + "\">Mac App Store 版</a>的 Pro 在 App 里通过 Apple 购买（按月、按年订阅或一次买断），和官网的激活码是分开的，两边不能互通。想用激活码，请从本站下载官网版。"),
            ("Flipic Lens 还是开源的吗？", "是。看图和挑片的核心功能继续开源（MIT），Pro 功能的代码不在公开仓库里。"),
        ],
    },
    "en": {
        "path": "/en/pro/",
        "title": "Flipic Lens Pro: batch tools for heavy culling",
        "desc": "The free Flipic Lens is enough for most people. Pro adds the Shoot Workbench, zoom to the eyes, local photo/OCR search, Freeform Collage shapes & reusable templates, ⌘I Pro EXIF and offline copyright proof PDFs. One-time purchase, 7-day trial.",
        "eyebrow": "For photographers who cull, lay out & deliver",
        "h1": "Flipic Lens Pro",
        "lede": "Extra tools for people who cull hundreds or thousands of photos, build freeform collage templates, or need serial-number EXIF and offline copyright proof. One-time purchase, 7-day trial in every download.",
        "try": "Download and try it for 7 days",
        "hero_alt": "Flipic Lens Pro Workbench: collapsible shoot project sidebar on the left, Filmstrip view with live star counts and ⇅ quick sort in the middle, and a one-screen Photo Info card on the right with RGB histogram, camera/lens EXIF and map",
        "honest_title": "First, most people will be fine with the free version",
        "honest": [
            "Viewing, quick RAW previews, histogram/peaking/AF inspection, EXIF photo frames, ratings, marks, filtering by rating, export to a folder, side-by-side comparison and cleaning up similar or blurry photos are all free, the code is open source, and none of it will become paid.",
            "Pro is for people who often go through hundreds or thousands of photos at a time. If you mostly look at photos and pick a few now and then, you won’t use it, so there’s no need to buy it. Pro sales pay for keeping Flipic Lens going, and the free version keeps getting updates too.",
        ],
        "skip_title": "You won’t need Pro if you",
        "skip": ["just want to double-click a photo and page through the folder", "rate or mark a few photos now and then and export them to a folder", "clean up duplicate or blurry photos from your phone"],
        "workbench": {
            "h": "Workbench: 5 views &amp; a one-screen Photo Info card",
            "body": [
                "A dedicated window for managing your shoots (Window › Workbench, or <kbd>⌥⌘B</kbd>). Each shoot folder on the left is a project you can pin, group, color-label and track as To cull, Culling or Delivered—collapse the sidebar anytime with <kbd>⌃⌘S</kbd>.",
                "Switch across five views: Grid, Grid + Preview, Filmstrip (<kbd>T</kbd>, with free horizontal wheel and trackpad scrolling along the bottom strip), Single and 2–9 photo Compare. Live per-star counters (★1–★5) let you filter exact ratings in one click, <kbd>⇅</kbd> changes sort order on the fly, and <kbd>ⓘ</kbd> or <kbd>I</kbd> docks a full Photo Info card on the right (RGB histogram, camera/lens EXIF, IPTC + translation and map in one screen, floating automatically on narrow windows). Includes <kbd>⌘A</kbd> Select All and batch Export As (<kbd>⌘S</kbd>), Resize, Watermark and Export Presets.",
                "Filter by Marked, Blinks, Blurry or Bursts in one click: Blinks isolates every shot with closed eyes and outlines the flagged face.",
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Workbench filtered to Blinks: four photos left, each closed-eye face outlined in orange",
        },
        "compare": {
            "h": "Compare 2 to 9 photos side by side",
            "body": "Select 2 to 9 frames from a burst in the Workbench to compare them in an adaptive full-bleed grid (5 photos fill 3 on top and 2 below with zero wasted space). Zoom, pan and press <kbd>E</kbd> to zoom to the eyes across all panes in sync, move focus with <kbd>Tab</kbd> or arrow keys to rate and mark, and watch the right Photo Info card and RGB histogram follow the active frame live.",
            "img": "pro-compare-en.webp",
            "alt": "Flipic Lens Pro Workbench comparing five Santorini photos side by side (three on top, two full-width below) with the docked Photo Info card synced to the active white-bordered frame",
        },
        "eyes": {
            "h": "Zoom to the eyes",
            "body": "Press <kbd>E</kbd> to zoom straight to the space between a subject’s eyes. Paging keeps the same spot, so you can check focus across a burst.",
            "shots": [("pro-eyes-fit.webp", "A bride, fitted to the window", "Whole photo"), ("pro-eyes-zoom.webp", "After pressing E, zoomed to the bride’s eyes", "After pressing E")],
        },
        "search": {
            "h": "Find photos by what’s in them",
            "body": [
                "Press <kbd>⌘F</kbd> and type “cat”, “beach” or “night” to pick out matching photos in the folder. The thumbnail strip shows only what was found.",
                "After a one-time 141 MB download in Settings you can also search for specific breeds or whole phrases (best in Chinese). Recognition runs on your Mac; nothing is uploaded.",
            ],
            "img": "pro-search-en.webp",
            "alt": "Searching for cat in a folder of cats, dogs and food; only the cats are left in the strip",
        },
        "text": {
            "h": "Find photos by the text in them",
            "body": ["Search for “invoice”, “meeting notes” or “WiFi password” and photos with those words on them come first. Menus, notices and receipts you took a picture of, without paging through them all."],
            "img": "pro-text-en.webp",
            "alt": "Searching for invoice finds a photo of a printed invoice",
        },
        "ba": {
            "h": "Before & after",
            "body": "The original and the edited version sit on top of each other. Hold <kbd>\\</kbd> to see the original and let go to see the edit. You can also drag a split line to compare side by side, or change the edit’s opacity. Flipic Lens finds the pair by file name, such as IMG_1234.RAF and IMG_1234-Edit.jpg, or a file with the same name in an export folder.",
            "img": "pro-before-after-en.webp",
            "alt": "Before and after split view: the original on the left, a brighter, cooler edit on the right",
        },
        "film": {
            "h": "All ten film looks + custom .cube 3D LUTs",
            "body": [
                "Of the ten built-in looks in the Film Looks panel, Warm Portrait and Classic B&amp;W are free. The other eight are Pro: Everyday Warm, Rich Slide, Cool Mint, Fine Color, Cinema Night, Muted Gray, Soft B&amp;W and Coarse B&amp;W. Pro also imports your own 3D <code>.cube</code> LUTs (17/33/64/65-point files from Sony, Fujifilm, DaVinci Resolve or Adobe; grids above 64 are automatically resampled). Everything works during the 7-day trial.",
                "Press <kbd>⇧F</kbd> to open the panel. Strength, Grain and Halation are adjustable, the look stays on as you page, and your originals are never changed. Save a Copy, Export (⌘S), Batch Convert and export presets all support both built-in looks and imported .cube LUTs.",
            ],
            "img": "film-en.webp",
            "alt": "Film Looks panel: ten swatches of the current photo above Strength, Grain and Halation sliders",
        },
        "small_title": "And also",
        "small": [
            ("Match from a client’s filename list", "Paste a client’s messy list of photo names or trailing numbers from chat or email (Photo › Match from Filename List…) to match across extensions (.JPG → .ARW/RAW) and RAW+JPG pairs, then filter, mark all or export originals."),
            ("Export presets", "Save the ways you usually export and deliver a batch in one step; the shortcuts are ⌥⌘1 to ⌥⌘9. Besides format, quality, size limits and a file name template, a preset can carry a film/LUT, EXIF frame{wm}."),
            ("Show JPG and RAW as one photo", "If your camera saves both JPG and RAW, each pair shows up as one photo, so the count doesn’t double. Press V to switch between them. Rating, marking, exporting and deleting treat the pair as one."),
            ("Sort into folders by rating", "After rating, copy or move the photos in a folder into subfolders like “5 stars” and “4 stars”."),
            ("Favorite folders", "Set up to nine folders, then press ⌥1 to ⌥9 while viewing to copy or move the current photo there."),
            ("Delete the photos you didn’t pick", "After marking or rating, move all the others to the Trash at once, and put them back right away if you made a mistake."),
            ("Open several photos in your editor", "Open the photos you filtered in Lightroom, Photoshop or Capture One at once, using the RAW file when there is one."),
            ("Same-name files", "Choose which files with the same name go along when you copy, move or delete a photo, such as xmp, dop and pp3 sidecars, or JPG and RAW."),
            ("Batch Print & PDF Contact Sheets (Free)", "Select multiple photos and press ⌘P to lay out 1–16 photos per page with Fit/Fill, filename captions and direct Save as PDF."),
        ],
        "buy": "Buy Pro",
        "price_note": "One-time purchase with future updates included. You get your key right after paying. No account. The key is for your own use on up to 2 of your own Macs.",
        "trial": "Every download includes a 7-day trial; after it ends, the free features keep working.",
        "free_title": "Free and Pro",
        "free_head": ("Feature", "Free", "Pro"),
        "free_rows": [("Viewing, instant RAW, external drive SSD cache, HDR, slideshow", "Yes", "Yes"),
                      ("Histogram (H), clipping (J), focus peaking (K), AF point (A)", "Yes", "Yes"),
                      ("Ratings, color labels (XMP + Finder), marks, filtering", "Yes", "Yes"),
                      ("Export to folder, EXIF photo frame, side-by-side, Cleanup Mode", "Yes", "Yes"),
                      ("Batch convert, EXIF template rename, watermarks & serial stripping", "Yes", "Yes"),
                      ("Workbench (5 views, 2–9 compare, Photo Info card)", "", "Yes"), ("Zoom to the eyes", "", "Yes"), ("Find photos by content or text", "", "Yes"),
                      ("Match from a client’s filename list", "", "Yes"), ("Before & after", "", "Yes"), ("Merge JPG and RAW", "", "Yes"),
                      ("Sort into folders by rating", "", "Yes"), ("Favorite folders ⌥1–⌥9", "", "Yes"), ("Delete what you didn’t pick", "", "Yes"),
                      ("Send a batch to your editor", "", "Yes"), ("Custom linked files", "", "Yes"),
                      ("Film looks: Warm Portrait, Classic B&W", "Yes", "Yes"), ("Film looks: other eight + custom .cube 3D LUTs", "", "Yes"), ("Export presets", "", "Yes"), ("Original Copyright Proof (Serial/Shutter + Adjacent Frames PDF)", "", "Yes")],
        "faq": [
            ("How do I activate?", "The payment confirmation page shows your key and an Activate in Flipic Lens button. Or copy the key and paste it into Flipic Lens › Settings › Pro."),
            ("Does it need to go online?", "The first activation goes online to bind the key to this Mac, sending only hashes of the order number and device ID. After that it works offline and checks in now and then; if it has been offline for a long time (60 days), going online once restores it."),
            ("How many Macs?", "A key is for the buyer’s own use and can be activated on up to 2 of your own Macs. When you switch Macs, deactivate it on the old one in Settings › Pro to free the slot. If the old Mac is broken, let us know via About › Send Feedback in the app and we’ll release it."),
            ("I lost my key", "Use <a href=\"https://pay.flipic.app/recover?lang=en\">Recover Key</a> with your payment email and the last four digits of your card."),
            ("I got Flipic Lens from the Mac App Store. Can I use a key from here?", "No. In the <a href=\"" + APP_STORE_URL + "\">Mac App Store version</a>, Pro is bought through Apple inside the app (monthly, yearly or one-time) and is separate from flipic.app license keys; the two don’t carry over. To use a key, download the website version from this site."),
            ("Is Flipic Lens still open source?", "Yes. The core viewer and culling features stay open source (MIT). Pro code isn’t in the public repository."),
        ],
    },
}


def shot_size(name):
    """读 webp 文件头里的宽高，Pro 页的截图不用手写尺寸"""
    b = (DOCS / "shots" / name).read_bytes()[:30]
    kind = b[12:16]
    if kind == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if kind == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if kind == b"VP8L":
        v = int.from_bytes(b[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    raise ValueError(name)


def pro_shot(name, alt, eager=False):
    return shot(name, alt, *shot_size(name), eager=eager)


def render_pro(lang):
    t = T[lang]
    p = PRO[lang]
    path = p["path"]
    price = PRO_PRICE[lang]
    value, currency = PRO_VALUE[lang]
    pro_app_schema = {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": "Flipic Lens Pro", "operatingSystem": "macOS 12+",
        "applicationCategory": "MultimediaApplication", "softwareVersion": VERSION,
        "url": f"{BASE}{path}", "inLanguage": t["lang"], "image": og_image_url(lang),
        "description": p["desc"],
        "isPartOf": {"@id": f"{BASE}/#software"},
        "publisher": {"@id": f"{BASE}/#organization"},
        "offers": {"@type": "Offer", "price": str(value), "priceCurrency": currency,
                   "availability": "https://schema.org/InStock", "url": PRO_BUY_URL},
    }
    schema = [crumbs_schema(lang, "Pro", path, parent_guides=False), pro_app_schema, faq_schema(p["faq"], lang)]
    out = head(lang, path, p["title"], p["desc"], schema) + header(lang, path)
    buy_btn = f'<a class="btn" href="{PRO_BUY_URL}" data-value="{value}" data-currency="{currency}">{p["buy"]}{" · " + esc(PRO_PRICE_NOTE.get(lang, "") + price) if price else ""}</a>'
    try_btn = f'<a class="btn line" href="/download/Flipic.dmg" download>{DOWNLOAD_ICON}{p["try"]}</a>'
    paras = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    wb, cmp_sec, ey, se, tx, ba, fl = p["workbench"], p["compare"], p["eyes"], p["search"], p["text"], p["ba"], p["film"]
    hero_img = "pro-workbench.webp" if lang == "zh" else "pro-workbench-en.webp"
    skip = "".join(f"<li>{esc(x)}</li>" for x in p["skip"])
    pair = "".join(f"<figure>{pro_shot(img, alt)}<figcaption>{esc(cap)}</figcaption></figure>" for img, alt, cap in ey["shots"])
    wm_tail = t.get("wm_tail", "和一个水印" if lang == "zh" else " and a watermark") if SHOW_WATERMARK else ""
    small = "".join(f"<li><h3>{esc(h)}</h3><p>{esc(b.replace('{wm}', wm_tail))}</p></li>" for h, b in p["small"])
    hd = p["free_head"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="yes">{esc(c)}</td></tr>' for a, b, c in p["free_rows"])
    grids, canvas, exif = (STUDIO.get(lang) or STUDIO["en"])["rows"]
    yes = esc(p["free_rows"][0][2])
    for anchor, label, free in (("collage-studio", grids, yes), ("collage-studio", canvas, ""), ("pro-exif", exif, "")):
        rows += (f'<tr><td><a href="{t["home"]}#{anchor}">{esc(label)}</a></td>'
                 f'<td>{free}</td><td class="yes">{yes}</td></tr>')
    faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in p["faq"])
    price_tag = f'<p class="pro-price">{esc(price)}</p>' if price else ""
    out += f"""<main id="main" class="pro">
<section class="wrap pro-hero">
  <p class="crumbs"><a href="{t['home']}">{t['crumbs_home']}</a> › Pro</p>
  <p class="eyebrow rise">{p['eyebrow']}</p>
  <h1 class="rise">{p['h1']}</h1>
  <p class="lede rise">{p['lede']}</p>
  <div class="get rise">{buy_btn}{try_btn}</div>
  <p class="alt pro-note-line">{p['price_note']}</p>
  <figure class="pro-hero-shot">{pro_shot(hero_img, p['hero_alt'], eager=True)}</figure>
</section>
<section class="wrap pro-honest">
  <div><h2>{p['honest_title']}</h2>{paras(map(esc, p['honest']))}</div>
  <aside><h3>{p['skip_title']}</h3><ul>{skip}</ul></aside>
</section>
<div class="wrap">
<section class="feature">
  <div class="copytext"><h2>{wb['h']}</h2>{paras(wb['body'])}</div>
  {pro_shot(wb['img'], wb['alt'])}
</section>
<section class="pro-wide">
  <div class="pro-split"><h2>{cmp_sec['h']}</h2><p>{cmp_sec['body']}</p></div>
  {pro_shot(cmp_sec['img'], cmp_sec['alt'])}
</section>
<section class="pro-pair">
  <div class="pro-split"><h2>{ey['h']}</h2><p>{ey['body']}</p></div>
  <div class="pair">{pair}</div>
</section>
<section class="feature flip">
  <div class="copytext"><h2>{se['h']}</h2>{paras(se['body'])}</div>
  {pro_shot(se['img'], se['alt'])}
</section>
<section class="feature pro-text">
  <div class="copytext"><h2>{tx['h']}</h2>{paras(tx['body'])}</div>
  {pro_shot(tx['img'], tx['alt'])}
</section>
<section class="pro-wide">
  <div class="pro-split"><h2>{ba['h']}</h2><p>{ba['body']}</p></div>
  {pro_shot(ba['img'], ba['alt'])}
</section>
<section class="feature flip">
  <div class="copytext"><h2>{fl['h']}</h2>{paras(fl['body'])}</div>
  {pro_shot(fl['img'], fl['alt'])}
</section>
{render_pro_studio_blocks(lang, pro_shot)}</div>
<section class="wrap pro-small"><h2>{p['small_title']}</h2><ul>{small}</ul></section>
<section class="wrap pro-buy-row">
  <div><h2>{p['free_title']}</h2><table><thead><tr><th>{hd[0]}</th><th>{hd[1]}</th><th>{hd[2]}</th></tr></thead><tbody>{rows}</tbody></table></div>
  <aside class="pro-card">
    <p class="pro-price">{esc(price)}</p>
    <p>{p['price_note']}</p>
    <div class="get">{buy_btn}</div>
    <p class="alt">{p['trial']}</p>
  </aside>
</section>
<section class="wrap faq"><h2>{t['faq']}</h2>{faqs}</section>
</main>
"""
    return out + footer(lang)


STRIPE_PRIVACY = "https://stripe.com/privacy"
APPLE_PRIVACY = "https://www.apple.com/legal/privacy/"
APPLE_EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
APPLE_REFUND = "https://reportaproblem.apple.com/"


def legal_pages(lang):
    """隐私政策和用户协议。只写软件、付款服务和网站实际做的事；改了代码里的联网或存储行为要同步改这里"""
    op = esc(LEGAL["operator"][lang])
    store = esc(STORE_NAME)
    if lang == "zh":
        both = "Flipic Lens"
        store_full = f"Mac App Store 上的 Flipic Lens（原名 {store}）" if store else "Mac App Store 上的 Flipic Lens"
        store_short = "Mac App Store 版"
    else:
        both = "Flipic Lens"
        store_full = f"Flipic Lens on the Mac App Store (formerly {store})" if store else "Flipic Lens on the Mac App Store"
        store_short = "The Mac App Store version"
    mail = esc(LEGAL["email"])
    m = f'<a href="mailto:{mail}">{mail}</a>'
    days = LEGAL["refund_days"]
    eff = LEGAL["effective"]
    wl_zh = """<h2>Windows 版候补名单</h2>
<p>如果你在首页的「想要 Windows 版吗」一栏留下邮箱，我们会保存你的邮箱地址、当时页面的语言、你所在的国家（由 Cloudflare 判断，只到国家）和提交日期，不保存 IP 地址。这些只用来在 Windows 版发布时给你发一封邮件，也用来估计有多少人想要，不会用于别的用途，也不会提供给第三方。数据存放在本站的 Cloudflare 数据库里。想从名单里删掉，发邮件到 {m}，写上你留的邮箱就行。</p>
""".replace("{m}", m) if SHOW_WINDOWS_WAITLIST else ""
    wl_en = """<h2>Windows version waitlist</h2>
<p>If you leave your email in the “Want a Windows version?” box on the home page, we store your email address, the language of the page you were on, your country (worked out by Cloudflare, country level only) and the date. We don’t store your IP address. We use this only to send you one email if a Windows version is released, and to gauge how many people want one. It isn’t used for anything else or given to anyone else, and it lives in this site’s Cloudflare database. To be removed from the list, email {m} with the address you left.</p>
""".replace("{m}", m) if SHOW_WINDOWS_WAITLIST else ""
    if lang == "zh":
        privacy = ("/privacy/", "隐私政策", f"{both} 的隐私政策：照片只在你的 Mac 上处理，不收集个人信息；购买 Pro 时付款信息由 Stripe 或 Apple 处理。", f"""
<p class="lede">生效日期：{eff}</p>
<div class="prose">
<p>这份政策适用于 Flipic Lens（从 flipic.app 和 GitHub 下载的版本）、{store_full}、flipic.app 网站和 pay.flipic.app 付款服务。运营者是{op}。</p>
<h2>软件本身</h2>
<p>照片只在你的 Mac 上读取和显示，不会上传到任何地方。软件不需要账号，没有广告，不会自动上报崩溃，不收集设备信息，也不统计你用了哪些功能。</p>
<p>你给照片打的星级写进照片的 XMP 信息，相机 RAW 写在同名的 .xmp 文件里；挑片标记是访达标签；设置保存在这台 Mac 上。这些都留在你自己的电脑上。</p>
<p>Flipic Lens 默认每天自动检查一次更新，可以在设置里关掉，也可以点「检查更新」手动检查。检查时向 flipic.app 请求一个写着最新版本号的文件，请求里带软件版本号、安装了多久（不到 7 天、7 到 29 天、30 天或以上，三档之一）和 Pro 是否已激活；手动检查时多带一个「手动」标记。请求里没有任何标识，没有确切的安装日期或天数，也不保存 cookie。服务器只按日期、国家、软件版本、时长档位和 Pro 标记累加次数，同时累加这个文件和官网安装包被请求的次数，不保存 IP 地址。你点「立即更新」时，安装包从 GitHub 下载。</p>
<p>另外几种情况会联网，都由你主动触发：在设置里下载「更准的中文识别」模型时，从 GitHub 下载；在「关于 Flipic Lens」里发送反馈时，发送你写的内容、你留的邮箱（可以不填）和 App、系统版本，存在 pay.flipic.app 的反馈记录里，用来回复你和改进软件，不含照片和文件；为了让开发者及时看到，你写的内容和 App、系统版本会通过推送通知服务 Bark 发到开发者的手机上，邮箱不会；为了防止刷屏，同时保存一个加盐处理过的 IP 哈希，不保存 IP 本身；软件意外退出后，下次打开时会问你要不要把崩溃报告发给开发者，点「发送」才会发出，可以先看到完整内容，也可以在设置里关掉这个询问。报告里是崩在哪里、软件和系统版本、Mac 型号，发出前会去掉用户名、文件名和路径，不含照片；它存在 pay.flipic.app，同样只保存加盐的 IP 哈希，新报告的摘要（崩溃位置和版本）会通过 Bark 推送到开发者手机。信息面板里的位置地图默认不加载，你点「显示地图」（或在设置里打开自动显示）后，才会像在系统「地图」App 里查看一个地点那样，向 Apple 地图请求照片所在区域的地图；没有位置信息的照片不会请求。</p>
<p>{store_short}有些不同：它不检查更新，更新由 App Store 负责；没有崩溃报告，也没有激活码，不会连接激活服务器。它只在这几种情况联网：上面说的发送反馈、显示位置地图、下载识别模型，以及在 App 里购买 Pro 时和 App Store 通信。</p>
<h2>购买 Pro</h2>
<p>在官网购买时，付款由 Stripe 处理，银行卡等支付信息由 Stripe 收集，我们看不到完整卡号。付款完成后，pay.flipic.app 从 Stripe 读取这笔订单的邮箱和订单号，生成激活码。激活码里包含邮箱和订单号，在你的 Mac 上离线验证。订单记录保存在我们的 Stripe 账户里，用来帮你找回激活码、处理退款和记账。激活时，Flipic Lens 把激活码发给 pay.flipic.app 验证，服务器只记下订单号的哈希和这台 Mac 设备号的哈希（不存邮箱和电脑名），用来把激活码限制在 2 台 Mac 上，之后每隔一段时间核对一次；IP 地址只用来限制请求频率，不保存。付款成功页会把这笔订单的金额和 Stripe 订单编号报给 Google Analytics，用来统计购买次数，不含邮箱。Stripe 如何处理信息见 <a href="{STRIPE_PRIVACY}">Stripe 隐私政策</a>。</p>
<p>找回激活码时，你填写的邮箱和卡号后四位（或收据号）只用来在 Stripe 里查找订单，不会保存。为了防止有人反复试探，找回页面按 IP 地址限制每分钟的请求次数，IP 地址不保存。</p>
<p>在 App Store 版里购买 Pro（订阅或买断）时，付款、续订和账户都由 Apple 处理，我们收不到你的姓名、邮箱或支付信息，App 只从 App Store 得知这台 Mac 上的 Pro 是否有效。见 <a href="{APPLE_PRIVACY}">Apple 隐私政策</a>。</p>
<h2>网站</h2>
<p>flipic.app 托管在 Cloudflare 上。Cloudflare 为了安全和正常运行会记录访问日志（比如 IP 地址和浏览器类型）。</p>
<p>网站用 Google Analytics 4 统计访问量，以及点了下载、购买、GitHub 这些按钮的次数，用来了解大家从哪里来、哪些内容有用。Google Analytics 会在浏览器里存 cookie，记录页面、来源、大致地区和设备类型，不记录完整 IP，也不知道你是谁；我们关闭了广告和个性化相关的功能。来自欧洲经济区、英国和瑞士的访问不写统计 cookie。网站没有广告和第三方字体。Google 如何处理这些数据见 <a href="https://policies.google.com/privacy">Google 隐私政策</a>。软件本身不包含任何统计。</p>
{wl_zh}<h2>查询和删除</h2>
<p>如果你想知道我们保存了哪些和你的订单有关的信息，或者希望删除，请发邮件到 {m}。按照财务和税务法规必须保留的付款记录除外。</p>
<h2>政策变化</h2>
<p>软件或服务处理信息的方式有变化时，我们会更新这一页并修改生效日期。</p>
</div>""")
        terms = ("/terms/", "用户协议", f"{both} 的使用条款：免费功能、Pro 一次买断、退款方式和免责说明。", f"""
<p class="lede">生效日期：{eff}</p>
<div class="prose">
<p>这份协议适用于 Flipic Lens（从 flipic.app 和 GitHub 下载的版本）和 {store_full}，由{op}提供。使用软件即表示你同意这份协议。</p>
<h2>免费使用</h2>
<p>Flipic Lens 的源代码以 <a href="https://opensource.org/license/mit">MIT 协议</a>在 <a href="{GITHUB}">GitHub</a> 开源。看图、评星、标记、筛选、导出、清理这些功能免费使用，不需要注册。</p>
<h2>Pro</h2>
<p>官网的 Pro 是一次性购买，不是订阅。买过以后，之后发布的更新里的 Pro 功能都可以用。Pro 只供购买者本人使用，一个激活码最多激活购买者自己的 2 台 Mac，激活时绑定设备，超过 2 台无法激活。</p>
<p>官网购买得到的激活码请不要公开分享。被公开传播的激活码，以及已经退款或拒付的订单对应的激活码，会被作废。</p>
<h2>退款</h2>
<p>在官网购买 Pro 后 {days} 天内，发邮件到 {m} 并附上付款邮箱，我们会全额退款，不需要说明理由。退款后对应的激活码作废。</p>
<p>在 App Store 购买的，退款按 Apple 的规定办理，请到 <a href="{APPLE_REFUND}">reportaproblem.apple.com</a> 申请。</p>
<h2>App Store 版</h2>
<p>{store_full}免费下载，免费功能和官网版相同。Pro 在 App 里购买，可以选按月或按年的自动续期订阅，也可以一次买断。订阅到期前 24 小时内会自动续费，可以随时在 App Store 的账户设置里取消，取消后用到当期结束。App Store 版和官网版的 Pro 分开购买，不能互通。App Store 版同时适用 <a href="{APPLE_EULA}">Apple 标准最终用户许可协议</a>，两者不一致的地方，以 Apple 的协议为准。</p>
<h2>责任</h2>
<p>软件按现状提供。删除、移动、批量整理照片会改动你的文件；删除的照片会先移到废纸篓。处理重要照片前请先备份。在法律允许的范围内，我们不对使用软件造成的数据丢失或其他间接损失承担责任。</p>
<h2>联系和变更</h2>
<p>有问题请发邮件到 {m}。协议有变化时，我们会更新这一页并修改生效日期。</p>
</div>""")
    else:
        privacy = ("/en/privacy/", "Privacy Policy", f"Privacy policy for {both}: photos stay on your Mac and no personal data is collected; Pro payments are handled by Stripe or Apple.", f"""
<p class="lede">Effective {eff}</p>
<div class="prose">
<p>This policy covers Flipic Lens (the version downloaded from flipic.app and GitHub), {store_full}, the flipic.app website and the pay.flipic.app payment service. They are run by {op}.</p>
<h2>The app</h2>
<p>Your photos are read and shown only on your Mac and are never uploaded. The app has no account, no ads and no automatic crash reporting, doesn’t collect device information and doesn’t track which features you use.</p>
<p>Star ratings are written into each photo’s XMP data, or into a matching .xmp file for camera RAW; marks are Finder tags; settings are stored on your Mac. All of this stays on your computer.</p>
<p>Flipic Lens checks for updates automatically once a day by default; you can turn this off in Settings, or click Check for Updates yourself. Each check requests a small file from flipic.app that contains the latest version number. The request carries the app’s version number, how long ago the app was installed as one of three ranges (under 7 days, 7–29 days, 30 days or more) and whether Pro is activated, plus a flag when you started the check yourself. It carries no identifier, no exact install date or day count, and stores no cookies. The server only adds to counters by date, country, app version, install-age range and Pro flag, and counts how many times this file and the installer on the website are requested; it does not keep IP addresses. When you click Update Now, the installer is downloaded from GitHub.</p>
<p>A few other things connect, and only when you trigger them: downloading the more accurate recognition model in Settings fetches it from GitHub; sending feedback from About Flipic Lens sends what you wrote, the email you leave (optional) and the app and macOS versions, stored in pay.flipic.app’s feedback records so we can reply and improve the app. No photos or files are sent. So that the developer sees it promptly, what you wrote and the app and macOS versions are also sent to the developer’s phone through the Bark push notification service; your email is not. To stop spam we also keep a salted hash of the IP address, not the address itself. After an unexpected quit, the app asks on the next launch whether to send a crash report to the developer. Nothing is sent unless you click Send, you can read the full text first, and you can turn the question off in Settings. The report says where the app crashed, the app and macOS versions and the Mac model; user names, file names and paths are removed before sending and no photos are included. It is stored at pay.flipic.app with the same salted IP hash, and a short summary (crash location and versions) is pushed to the developer’s phone through Bark. The location map in the info panel does not load by default. Only after you click Show Map, or turn on showing it automatically in Settings, does the app request the map of the area where the photo was taken from Apple Maps, the same as looking up a place in the Maps app. Photos without a location never make that request.</p>
<p>{store_short} differs in a few ways. It doesn’t check for updates; the App Store handles them. It has no crash reports and no license keys, so it never contacts the activation server. It connects only for the things described above that you trigger (sending feedback, showing the location map, downloading the recognition model) and to talk to the App Store when you buy Pro in the app.</p>
<h2>Buying Pro</h2>
<p>On flipic.app, payment is handled by Stripe. Stripe collects your card details; we never see the full card number. After you pay, pay.flipic.app reads the order’s email address and order ID from Stripe and generates your license key. The key contains the email and order ID and is checked offline on your Mac. Order records stay in our Stripe account and are used to recover keys, handle refunds and keep accounts. On activation, Flipic Lens sends the key to pay.flipic.app for verification; the server stores only a hash of the order ID and a hash of this Mac’s device ID (no email or computer name), to limit each key to 2 Macs, and the app checks in again from time to time; the IP address is used only for rate limiting and is not stored. The payment confirmation page reports the order amount and Stripe order ID to Google Analytics to count purchases, without your email. See the <a href="{STRIPE_PRIVACY}">Stripe Privacy Policy</a>.</p>
<p>When you recover a key, the email and last four card digits (or receipt number) you enter are used only to look up the order in Stripe and are not stored. To stop repeated guessing, the recovery page limits requests per minute by IP address; the address is not stored.</p>
<p>When you buy Pro in the App Store version (subscription or one-time), Apple handles payment, renewals and your account. We don’t receive your name, email or payment details; the app only learns from the App Store whether Pro is active. See the <a href="{APPLE_PRIVACY}">Apple Privacy Policy</a>.</p>
<h2>The website</h2>
<p>flipic.app is hosted on Cloudflare. Cloudflare keeps access logs (such as IP address and browser type) for security and operation.</p>
<p>The website uses Google Analytics 4 to count visits and clicks on buttons such as download, buy and GitHub, so we can see where visitors come from and which pages help. Google Analytics stores cookies in your browser and records pages, referrers, approximate region and device type; it doesn’t record your full IP address or who you are, and we keep its advertising and personalization features off. Visits from the European Economic Area, the UK and Switzerland don’t get analytics cookies. The site has no ads and no third-party fonts. See the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. The app itself contains no analytics.</p>
{wl_en}<h2>Questions and deletion</h2>
<p>To find out what we hold about your order, or to ask us to delete it, email {m}. Payment records we must keep for tax and accounting law are excepted.</p>
<h2>Changes</h2>
<p>If the way the app or services handle information changes, we’ll update this page and its effective date.</p>
</div>""")
        terms = ("/en/terms/", "Terms of Use", f"Terms of use for {both}: free features, the one-time Pro purchase, refunds and disclaimers.", f"""
<p class="lede">Effective {eff}</p>
<div class="prose">
<p>These terms cover Flipic Lens (the version downloaded from flipic.app and GitHub) and {store_full}, provided by {op}. By using the app you agree to them.</p>
<h2>Free use</h2>
<p>Flipic Lens’s source code is available under the <a href="https://opensource.org/license/mit">MIT License</a> on <a href="{GITHUB}">GitHub</a>. Viewing, ratings, marks, filtering, export and Cleanup Mode are free and need no account.</p>
<h2>Pro</h2>
<p>Pro bought on flipic.app is a one-time purchase, not a subscription. Once bought, the Pro features in later updates are included. Pro is for the buyer’s own use only: one key can be activated on up to 2 of the buyer’s own Macs. Activation binds the key to the Mac, and a third Mac can’t be activated.</p>
<p>Please don’t share a license key from flipic.app publicly. Keys that are shared publicly, and keys for orders that were refunded or disputed, are revoked.</p>
<h2>Refunds</h2>
<p>Within {days} days of buying Pro on flipic.app, email {m} with the address you paid with and we’ll refund you in full, no reason needed. The key is revoked after the refund.</p>
<p>For App Store purchases, refunds follow Apple’s rules; request one at <a href="{APPLE_REFUND}">reportaproblem.apple.com</a>.</p>
<h2>App Store version</h2>
<p>{store_full} is a free download with the same free features as the website version. Pro is bought in the app as a monthly or yearly auto-renewing subscription, or as a one-time purchase. Subscriptions renew automatically within 24 hours before the end of each period unless cancelled; you can cancel any time in your App Store account settings and keep Pro until the period ends. Pro bought on the App Store and Pro bought on flipic.app are separate and don’t carry over. The App Store version is also subject to the <a href="{APPLE_EULA}">Apple Standard EULA</a>; where the two differ, Apple’s agreement applies.</p>
<h2>Liability</h2>
<p>The app is provided as is. Deleting, moving and batch-sorting photos changes your files; deleted photos go to the Trash first. Back up important photos before working on them. To the extent the law allows, we aren’t liable for data loss or other indirect damage from using the app.</p>
<h2>Contact and changes</h2>
<p>Questions go to {m}. If these terms change, we’ll update this page and its effective date.</p>
</div>""")
    return [privacy, terms]


def render_legal(lang, page):
    path, title, desc, body = page
    schema = [
        crumbs_schema(lang, title, path, parent_guides=False),
        {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc,
         "url": f"{BASE}{path}", "inLanguage": T[lang]["lang"]},
    ]
    out = head(lang, path, title + (" | Flipic Lens"), desc, schema) + header(lang, path)
    return out + f'<main id="main" class="narrow article">\n<p class="crumbs"><a href="{T[lang]["home"]}">{T[lang]["crumbs_home"]}</a> › {esc(title)}</p>\n<h1>{title}</h1>{body}\n</main>\n' + footer(lang)


def render_changelog(lang):
    is_zh = lang == "zh"
    path = "/changelog/" if is_zh else "/en/changelog/"
    title = "更新记录" if is_zh else "Changelog"
    desc = ("查看 Flipic Lens 更新记录，了解拼图工作台、专业 EXIF、打印等新功能，下载 Mac 最新版或历史版本安装包。" if is_zh
            else "Read about Collage Studio, Pro EXIF, printing and other changes to Flipic Lens. Download current and previous Mac versions.")
    entries_zh = [
        ("1.3.0", "2026-12-27", [
            "全工作台 24 款胶片与风格滤镜系统 + 光学滤镜：内置滤镜由 10 款扩充至 24 款（分为人像 / 胶片 / 复古 / 电影 / 黑白 5 大分类，免费版由 2 款大幅扩充至 8 款覆盖全分类），新增 GPU 实时「黑柔（Black Mist）」与「暗角（Vignette）」滑块；看图器、图片工作台（宫格+大图、单张、胶片条、多图对比）与拼图工作台（支持整页统一滤镜、应用到全部页面及单张独立覆盖/保持原图）全面打通。",
            "拼图工作台自定义画布像素尺寸：支持在顶栏与右侧「画布」面板自由输入宽 × 高像素（300–12,000 px，支持敲数字/Tab/拖动微调），提供「⇄ 互换宽高」、A4 / A3 / 跨页 2:1 / 横幅一键预设与「将当前尺寸应用到全部页面」（可撤销），标尺、参考线、磁吸对齐、导出与模板全链路同步。",
            "拼图工作台内置「大缩略图选片器」：点击「+ 导入照片…」直接打开可缩放的大缩略图选片弹窗（100–280 pt 实时调节缩略图大小、快捷切文件夹、空格/双击高清预览、「已在盒中」角标与全选），彻底告别系统打开面板缩略图过小的困扰，同时保留「用系统访达打开…」入口。",
            "拼图照片调色与高效操作升级：右侧外观面板在不透明度下方新增照片「亮度」滑块（-100% 至 +100%，实时 GPU 曝光调节）；自由画布支持按住 Option（⌥）点击或拖动照片/组合直接原地复制一份；彻底重构画布底色与形状颜色模块，系统取色盘实时联动画布与 #HEX 并内置一键原生屏幕吸管，松手合并单步撤销。",
            "拼图局部排版按最新拖动顺序智能吸附 + 两图一键互换：在自由画布手动拖动调整顺序（包括将靠后照片拖到前排插队、5 张等非整除张数切换 3×2 / 2×3，或点击「整页重排」）时，严格按最新视觉顺序吸附排布，不再弹回旧的导入顺序；选中两张照片支持右侧与右键一键「⇄ 互换两图位置」。",
            "全界面细节打磨：修正拼图画布蓝底提示胶囊与多处药丸标签文字垂直偏上的视觉瑕疵；全局新增截断文本自动悬停提示，任意窄按钮或标签文字出现省略号时，鼠标移上去自动浮现完整功能名称。",
        ]),
        ("1.2.2", "2026-12-27", [
            "拼图工作台多页排版连贯性升级：参考线默认「所有页面共用」（任意页拖拉、移动、删除或撤销，整本画册所有页面同步生效与磁吸对齐；右侧「标尺与辅助线」面板可随时切回「仅当前页」）。",
            "拼图照片盒支持跨页「已使用」标记与一键「只看未用」：已放入任意页面的照片在切换页面后仍会清晰标出已使用，开启「只看未用」即可快速过滤，避免多页画册重复放图；同尺寸页面之间切换时自动保持当前画布缩放倍率与视野位置。",
            "Pro 工作台星级与颜色标签筛选增强：顶部 1★–5★ 计数胶囊支持单击多选叠加（如同时选中 1★ + 2★ 一键导出）；星级下拉菜单新增「★★ / ★★★ / ★★★★ 及以下（含星级）」（排除未评分并显示实时张数），并与胶囊高亮同步联动。",
            "Pro 工作台筛选栏新增彩色圆点颜色标签多选筛选（仅当前项目存在颜色标签时自动出现，平时零占位），可与星级、标记、文件类型自由叠加。",
            "全局新增「按星级排序」（高星在前，看图器与工作台通用）；单图看图器「只看星级」菜单同步补齐「≤ N★（含星级）」「仅 ★N」与「未评分」。",
        ]),
        ("1.2.1", "2026-12-25", [
            "拼图工作台文字与形状体验升级：字号/字间距/行距/段落间距/描边等数值支持按住左右拖拽调参，字号与行距提供快捷下拉档位；鼠标划过字体列表时左侧画布文字即时预览，不污染撤销栈；矩形等形状支持独立调节填充透明度与一键设为透明填充。",
            "拼图工作台多页操作与跨页粘贴增强：左侧页面栏支持 ⌘/Ctrl 多选与 Shift 连选、按 Delete 直接删除、⌘C/Ctrl+C 与 ⌘V/Ctrl+V 直接复制粘贴页面；跨页复制文本/照片/形状到另一页时，首次粘贴 100% 保持原位置零错位。",
            "拼图工作台新增像素标尺与可拖拽参考线（默认关闭，顶栏标尺图标、右侧「标尺与辅助线」面板及 ⌘R 可随时开关并记住偏好）：支持从顶部/左侧标尺拖出参考线并自动磁吸对齐，拖回标尺即可删除，预览和导出自动隐藏；另提供「拖动磁吸对齐」独立开关。",
            "优化 ⌘W 关闭窗口行为：默认按一次 ⌘W 即直接关闭当前窗口并继续留在后台，设置 › 通用 新增「按 ⌘W 时」二选一（直接关闭窗口 / 先回到开始页），不再停在空白页必须鼠标点关闭。",
            "常驻后台时每 24 小时自动检查一次更新，更新横幅与检查更新弹窗直接展示本次更新摘要。",
        ]),
        ("1.2.0", "2026-12-24", [
            "拼图工作台新增 8 种矢量形状工具（矩形、椭圆、拱门、胶囊、菱形、六边形、星形、直线）及一键「空心细线框」：支持独立调节不透明度、填充开关与颜色、描边/线条粗细与虚线、圆角、柔和投影；空心框自动穿透内部空白，不挡住下层照片选中。",
            "拖入照片即变异形相框：把任意照片从照片盒拖进闭合形状（或点击「填入照片…」）即可按该形状裁剪照片，原有框内构图、框外缩放、描边与投影全部无缝继承；已有照片也能在右侧「相框形状」一键切换或还原为空白形状。",
            "海报文字全面升级 + 4 套字组预设：新增 B / I / U / AA（全大写）快捷样式、行距（0.8×–2.5×）、字形柔和投影、字形描边、文字底框（颜色 / 透明度 / 圆角）；新增「杂志标题」「日期角标」「相机参数条（自动读取照片 EXIF）」「拱形抬头」4 套一键海报字组预设。",
            "「存为模板 / 导出 .flipiclayout」全面适配形状与海报文字：纯装饰形状、空心框与文字原样保留，异形照片自动转换为带编号的拱门/圆形等异形虚线占位框，复用模板点「按顺序填入」即可自动异形裁剪。",
        ]),
        ("1.1.5", "2026-12-24", [
            "拼图工作台照片盒的停靠切换按钮加上明确文字标签（「左侧竖排」/「放到底部」），切到左侧后支持拖动右边缘自由加宽（108–360pt），缩略图同步高清放大，拉宽后自动展开完整「照片盒 / 成品盒」计数标签，并支持 ↑ / ↓ 翻选与空格预览。",
            "修复拼图工作台左侧照片盒与预览/工作台侧边缩略图栏的竖向滚动问题：滚轮/触控板滚动、自定义细滚动条拖动方向及卡片正序排列均已修正。",
            "优化拼图工作台顶栏蓝色「导出整页…」按钮对称内边距，以及右侧「联动调整」外边距/内间距/全部按钮排版；补齐 14 种语言最新界面文案。",
        ]),
        ("1.1.4", "2026-12-24", [
            "修复专业 EXIF（⌘I）取消钉选字段后，照片信息侧栏「全部」视图仍显示该字段的问题。自定义侧栏后，「常用」与「全部」会同步隐藏已取消的字段（如机身序列号、镜头序列号等）。",
            "拼图工作台右侧「裁剪与填充」新增「框外缩放」滑杆（10%–150%），直接拖动即可围绕相框中心等比缩放照片框。",
            "拼图工作台照片盒与成品盒支持底部 / 左侧竖向停靠切换（点击照片盒上的停靠按钮），偏好会自动记住；左侧竖排时显示「图 / 品」短标签与单列纵向缩略图。",
        ]),
        ("1.1.3", "2026-12-23", [
            "缩略图栏支持停靠在底部、左侧或右侧（设置 › 缩略图）：预览模式与图片工作台均支持竖向侧边缩略图栏，滚动条自动贴合内侧边缘，并随信息面板自动让位。",
            "侧边停靠时，方向键 ↑ / ↓ 自动支持上一张 / 下一张翻页，同时保留 ← / → 翻页习惯；切回底部时 ↑ / ↓ 恢复缩放。",
            "新增 Option（Alt）+ 左键拖动：在预览模式与图片工作台以图片中心点连续放大或缩小；在拼图工作台空白画布拖动则以画布中心点缩放。",
        ]),
        ("1.1.2", "2026-12-23", [
            "照片信息面板（「常用」与「全部」）恢复经典顺序：优先展示相机、镜头、拍摄参数（快门 / 光圈 / ISO / 焦距）与曝光信息，署名与版权信息移至后面，不再挤占首屏。",
            "专业 EXIF（⌘I）自定义侧边栏的「默认精简」预设严格对齐旧版核心 16 项字段（相机、镜头、拍摄参数、曝光/测光/闪光/白平衡、时间、尺寸、格式、色深、色彩描述、地点、软件、文件）。",
            "新增 Fujifilm RAF 内嵌 JPEG 元数据兜底：旧版 macOS（12 / 13）系统 CoreRAW 不支持 GFX100 II 等新机型或有损压缩 RAF 时，仍可正常读取完整的相机、镜头、拍摄参数及序列号/快门信息。",
        ]),
        ("1.1.1", "2026-12-20", [
            "在看图窗口和工作台按 ⇧⌘E 打开「导出到文件夹」，默认只处理当前照片。多选时默认处理选中的照片。要导出整批，可以在「导出范围」里选「当前筛选结果」或「整个文件夹」。",
            "右键点大图或底部缩略图，可直接复制或移动原文件到最近用过的 5 个目标文件夹。保留原画质和文件名，遇到重名自动加编号。需要转换格式或调整画质时，仍可使用「导出为」。",
            "移动多张照片前，会先显示张数和目标文件夹，确认后才会移动。",
        ]),
        ("1.1.0", "2026-12-20", [
            "「打开」窗口的提示会跟随 Flipic 的语言设置。在韩语、英语等界面中，选择照片或文件夹时不再出现简体中文提示。",
            "看图和工作台的幻灯片提示会根据可用宽度换行。拖窄工作台时，仍能看清每张照片的播放时间和停止快捷键。",
            "修复从右到左布局下看图窗口可能反复变宽、打开文件面板时闪退的问题。工作台的侧栏按钮和照片信息栏也会跟随布局方向。",
            "补齐多种语言的启动页、文件类型和精修提示。非中文界面遇到未翻译的通用提示时会优先显示英文。",
        ]),
        ("1.0.100", "2026-12-20", [
            "多页拼图导出时可以统一宽度或高度。横竖页混排时，每页都保持原比例，分别保存为一个文件。",
            "多页 PNG 可以按页自动处理背景、全部保留背景或全部透明。自动模式只去掉默认白底，保留特意选的白色、纸纹和模板页底图。",
            "用同名新照片覆盖原片后，关闭拼图窗口再打开，预览和导出都会使用新照片。",
            "取消导出、保存失败或使用自定义尺寸时，复制与拖出图片的清晰度设置保持不变。成功使用预设倍率导出后才会记住新倍率。",
            "关闭拼图窗口会释放画布预览，内存紧张时也会回收预览缓存。",
        ]),
        ("1.0.99", "2026-12-19", [
            "修复：拼图工作台里照片较多时，画布上的照片会轮流变成灰块又恢复，看起来像在闪。画布上正在显示的照片现在会一直保留，不再被照片盒等其他地方的加载挤掉。",
        ]),
        ("1.0.98", "2026-12-19", [
            "改进：拼图里误删也能找回。照片盒删掉照片或清空、成品盒删除或清空，都可以按 ⌘Z 撤销，删除后弹出的提示里也有「撤销」按钮。",
            "改进：删除的草稿和模板先进「最近删除」，保留 30 天，可以恢复，也可以立即彻底删除。",
            "改进：用模板新建、「用这个排版新建」、导入模板、「更新为当前拼图」都能撤销，撤销后回到原来的拼图，所有页面、照片盒和顺序都原样恢复。",
        ]),
        ("1.0.97", "2026-12-19", [
            "新增：拼图支持多页面。一个项目里可以建很多页，每页单独编辑，可以复制、拖动排序、改名，还能切到全部页面一起看。导出时可以选当前页、选中的页或全部页面，每页存成一个文件。",
            "新增：模板页。把底图、logo、标题放在模板页里，右键应用到选中的页或全部页面；改一次模板页，所有用到它的页面一起更新。某一页要单独改模板里的元素，按住 ⌥⌘ 点它或右键「在此页解除锁定」，随时可以恢复。",
            "新增：我的模板。做好的拼图（或最近在拼里的任一份）可以存成模板，照片变成带编号的空相框，排版、文字、底图都保留。下次用模板新建，选好照片点「按顺序填入」就自动放好，可选横竖匹配。模板能导出成文件备份或发给同事，文件里不含客户照片。最近在拼里也能右键「创建副本」或「用这个排版新建」。",
            "新增：文字支持字间距、竖排、弧形排列；可以直接输入色号，最近用过的颜色和常用色会保存下来；在画布上双击就能直接改字，长文字不再自动换行；同一个文本框里可以给某一行或几个字单独设字体、字号和颜色。",
            "新增：照片和文字可以旋转到任意角度，有向左、向右 90° 和水平、垂直翻转，选中后拖动上方的旋转手柄也能转，按住 Shift 每次 15°。",
            "改进：组合可以嵌套，拆开大组合后会回到原来的小组合；双击进入组合后先选中里面的小组合。拖动时按住 Shift 只能水平或垂直移动。组合的每格比例和单张一样多。",
            "改进：照片盒可以按文件名、拍摄时间、加入顺序排序，可以往上拉大，按空格看大图。复制 PNG 可以选 1×、2×、3×。",
            "新增：预览成品（⇧⌘P），只显示最终导出的效果；画布外的背景可以右键换成深灰、灰、浅灰或白色。",
            "新增：「应用模板页…」窗口，可以把模板页应用到所有页、奇数页、偶数页或指定页码（比如 1-3, 5），可选替换现有、清除或迁移已解除锁定的内容、把页面尺寸调成和模板页一致。字体菜单最上面显示最近用过的字体，字体名用字体本身显示。",
            "修复：在拼图里按住空格拖动画面时切到别处，之后点画布一直只能拖动画面、选不中东西的问题。",
        ]),
        ("1.0.96", "2026-12-18", [
            "改进：拼图导出前可以选「选区」或「整张画布」，保存窗口里能看到预览和实际尺寸，透明的地方显示棋盘格。选中照片时，顶部按钮直接写明「复制选区」「导出选区」。",
            "改进：拼图导出 PNG 时，默认白底会变透明；特意选的纸纹、喜庆底图和底图库照片默认保留，不会被去掉。",
            "改进：拼图里拖动或拉大照片时，会自动对齐旁边照片的边，接近一样大时吸成一样大，还能对上画面里已有的间距，并实时显示像素间距。方向键一次移动 1 像素，按住 Shift 一次 10 像素。",
            "新增：多选照片后可以一键左右上下对齐、横向纵向等距分布、设成一样宽或一样高，右键菜单和快捷键也能用。",
            "改进：拼图右侧面板跟着选中的内容变化。选中照片后可以直接输入位置和宽高；所有数值单击就能输入，可以按上下键微调，也能在数字上左右拖动。间距调整马上生效。",
        ]),
        ("1.0.95", "2026-12-18", [
            "基础看图窗口底部的缩略图现在可以显示星级。打星、清除或撤销评分时，缩略图会一起更新。",
            "拼图照片盒支持滚轮横向浏览。点选照片后，可用左右方向键切换。模板网格可联动调整内间距、外边距或全部边距，双击数值可精确输入。长图支持逐张调整大小，双击照片可缩放和平移画面。",
            "底图自由拼支持右键锁定、解锁、置顶和置底。框选会跳过锁定的图层。拖动照片或拉动边框时可吸附画布四边。要把一张照片当底图，右键选择「铺满画布并置底」。文字可在右侧直接修改，使用本机字体实时预览。",
            "新增 14 款程序绘制的底图，包括 6 款福字、喜字和双喜主题。可取消已用底图、从底图库移除单张或卸载目录，保留磁盘原图。",
            "成品盒现在保存在这台 Mac 上，重启后仍可使用，超过 40 张也会保留最早的成品。升级时会尝试找回旧缓存中仍可读取的图片。要继续编辑组合，请保留原素材。",
        ]),
        ("1.0.94", "2026-12-17", [
            "新增「最近在拼」。拼图会自动保存到这台 Mac。下次从开始页或「文件 › 最近在拼」点开缩略图旁的「继续编辑」，就能接着调整照片、文字、布局、底图和裁剪。",
            "点草稿旁的「…」可以重命名、复制或删除草稿。想试另一种排版时，先复制一份。删除草稿会保留原照片和已导出的图片。",
            "如果应用意外退出，下次启动时点「恢复」即可回到上次自动保存的进度。请保留原照片和底图，使用外接盘时请先连接原磁盘。",
        ]),
        ("1.0.93", "2026-12-17", [
            "修复首次打开「底图库」时可能闪退的问题。导入多张底图后可以翻页查找。",
            "工作台选好照片后，点击「拼图」就能带入所选照片。打开时先显示窗口，RAW 预览在后台加载。长图可以滚动浏览，照片盒支持连续和间隔多选。",
            "在底图自由拼（Pro）中，按住 Option 拖动外框手柄，从中心等比缩放照片或组合。按住 Shift 或 Ctrl 可自由拉伸。还可以把选中的照片排成一行或一列，批量调整比例、还原构图。",
            "右键复制网页图片，再用 ⌘V 或 Ctrl+V 粘贴到拼图。自由拼还可以添加可编辑文字、调整透明度、切换黑白和收藏常用底色。",
            "导出时可以快速跳转到源文件夹、同级文件夹、子文件夹或上次导出的位置。",
        ]),
        ("1.0.92", "2026-12-17", [
            "从「工具」菜单打开「拼图工作台」，或在工作台和缩略图栏右键选中的照片。用模板排出网格，也可以横向或纵向拼成长图。长边超过 24,000 像素时会等比缩小。",
            "底图自由拼（Pro）支持局部排版。框选几张照片，一键排成四宫格、六宫格、九宫格，或自定行列。底图和其他照片留在原位，边距、间距、圆角和描边按导出像素设置。",
            "用 ⌘G 编组，双击进组替换单张照片，按 Esc 退出。选中的组合可以存入成品盒，再拖回画布继续编辑。支持对齐、等距分布和吸附，按住空格拖动画布。",
            "缩略图上的 RAW 和 R+J 角标移到左上角，避开星级。默认隐藏，可在「设置 › 看图 › 格式角标」中开启。",
        ]),
        ("1.0.91", "2026-12-17", [
            "按 ⌘P 后立即显示准备提示，首屏打印预览在后台并行加载。正式打印和存储 PDF 保持 300 DPI 输出。",
        ]),
        ("1.0.90", "2026-12-17", [
            "支持 macOS 12 Monterey。需要较新系统的实况文本、翻译和语义搜索等功能会按系统版本启用。",
            "在看图窗口或工作台选好照片，按 ⌘P 打印或存为 PDF。每页可排 1、2、4、6、9 或 16 张，支持铺满裁切、调整边距、自动旋转和标注文件名。",
            "按 ⌘I 打开专业 EXIF 检查器（Pro），搜索相机和镜头信息，把常用字段固定到侧边栏。可读取部分尼康、富士、松下和佳能照片中的机身序列号、快门次数等厂商信息，具体取决于机型和文件。",
            "Pro 可在本机生成原创版权证明，附带原图 SHA-256 摘要和相邻拍摄画面。可复制或导出 PNG、PDF，公开版会隐藏 GPS 并遮挡序列号。",
        ]),
        ("1.0.89", "2026-12-16", [
            "访达按格式分色文件图标与 App 内格式彩色角标扩充至全套 18 种格式：新增 ICNS、ICO、BMP、AVIF、JXL、JP2、TGA、EXR（OpenEXR）、HDR（Radiance HDR）独立图标与专属语义配色，覆盖 Flipic Lens 支持的全部常见与小众图像格式。",
            "修复：精简 Info.plist 与「设为默认看图软件」中的相机 RAW 关联清单，移除易与音频预置/字幕/插件文件撞后缀的泛父类 public.camera-raw-image 及 .srf / .raw / .fff / .erf / .dcr 等早期老格式，保留全部现代主流相机 RAW（ARW / CR3 / CR2 / NEF / RAF / DNG / RW2 / ORF / PEF / RWL / 3FR / IIQ / SRW），彻底避免误伤非图片文件图标（软件内浏览文件夹仍照常支持打开老 RAW）。",
        ]),
        ("1.0.88", "2026-12-16", [
            "新增「设置 › 看图 › 格式角标」可选开关（默认关闭）：开启后，看图大图角落、底部胶片条以及工作台缩略图会按格式显示固定语义底色的彩色角标（蓝 JPG、绿 PNG、紫 HEIC、琥珀 RAW、青 WebP、靛蓝 PSD、粉 GIF、灰 TIFF、红视频），并支持自定义角标位置（左下 / 右上 / 右下，自动避让已标记、颜色标签和胶片滤镜标）以及选择 RAW 显示具体后缀（ARW / CR3）或统一显示 RAW。",
            "新增 macOS 访达（Finder）按格式分色的 9 套原生文档图标（JPG / PNG / HEIC / RAW / WebP / PSD / GIF / TIFF / 通用图片）：将 Flipic Lens 设为默认看图软件后，隐私文件夹关闭「显示图标预览」（⌘J）或切到列表视图时，每种格式自动展示对应的彩色底部色带文件图标，一眼分辨格式且不暴露照片内容。",
        ]),
        ("1.0.87", "2026-12-14", [
            "看图窗口顶部文件名胶囊现在居中常驻并显示 RAW / RAW+JPG 标识（合并显示 JPG 和 RAW 时自动拼出 + CR3 / + ARW 等搭档格式，点标识即可原地切换，也可在「设置 › 看图 › 文件名与格式」改回悬停或隐藏）；底部缩略图条左下角同步显示 RAW / R+J 角标。",
            "把底部悬浮工具条与顶部快捷按钮（工作台、胶片滤镜、排序、照片信息等）解耦：将工具条设为「不显示」时不再隐藏顶部按钮；新开窗口会先轻亮 2.5 秒提示按钮位置，也可在「设置 › 看图」开启「顶部快捷按钮常驻显示」。",
            "工作台顶栏新增对称的「看图 ↗」一键切换按钮（窗口菜单在工作台下同步显示为「切换到看图窗口」），宫格缩略图、胶片条与大图栏全面补齐 RAW / R+J 标识；进入单张大图模式时自动收起筛选栏并显示「< 宫格」返回按钮，在「设置 › 鼠标与触控板」还可开启单张大图再次双击返回宫格视图。",
        ]),
        ("1.0.86", "2026-12-13", [
            "修复了工作台按数字键 6、7、8、9 没有反应的问题。选中照片后，按 6 标红、7 标黄、8 标绿、9 标蓝。再按同一个键可以取消该颜色。",
            "工作台支持一次给多张照片标色，也可以右键选择颜色。缩略图和大图上都会显示颜色圆点。按 ⌘Z 撤销，按 ⇧⌘Z 重做。",
            "工作台和看图窗口都支持用数字小键盘的 6–9 标色。如果你为这些键设置了其他操作，会优先使用你的设置。",
        ]),
        ("1.0.85", "2026-12-13", [
            "看图窗口和工作台的「导出到文件夹」现在可以按格式勾选文件。多机位拍摄后，选「只要 RAW」就能分别勾选佳能 CR3、索尼 ARW 等格式。列表只显示这批照片里有的格式和各自的张数。",
            "导出 RAW 时，默认带上记录星级和标签的同名 .xmp 文件，可以取消勾选。选「只要 JPG」时，也能单独勾选 HEIC、PNG 等其他静态图片格式。",
            "工作台新增文件类型筛选，可以和星级、标记一起用。比如只看打了五星的 CR3 照片。",
        ]),
        ("1.0.84", "2026-12-13", [
            "修复：工作台打开外接硬盘（exFAT、NTFS 等格式）上照片很多的文件夹时，长时间停在「正在读取」。5 万张从两分多钟缩短到不到 1 秒出照片。",
            "改进：工作台会记住读过的星级，再次打开同一个文件夹时，一星、二星等数量马上就能显示，不用再等几分钟。在 Lightroom、Bridge 里改过星级的照片会重新读取，不会显示旧星级。",
            "修复：在工作台里点「帮助 › 导出诊断信息」没有反应。",
        ]),
        ("1.0.83", "2026-12-12", [
            "修复：⌘Z 撤销现在按操作顺序逐步回退，不再跳过刚做的评分、标记、标签或旋转而直接恢复之前删掉的照片。看图窗口和工作台都已统一支持按顺序 ⌘Z 撤销与 ⇧⌘Z 重做，「编辑」菜单会提示下一步撤销的操作。",
            "新增：批量导出到文件夹、按星级分到子文件夹以及批量转换格式时显示实时进度条，展示当前进度、百分比与正在处理的文件名，并支持随时点「取消」或按 Esc 中途停止。",
            "新增：「设置 › 看图 › 评分」中增加「再按一次相同星级键时取消评分」开关（默认开启，保留原有习惯）。关闭后，误多按一下当前星级键不会把星级清零，批量给混合星级的照片统一标星后也不会误清；需要取消时按「0 星」快捷键或 ⌘Z 撤销。",
        ]),
        ("1.0.82", "2026-12-11", [
            "改进：照片很多的文件夹（本机硬盘上超过 1 万张，外接盘上超过 3000 张），进工作台不再一上来就检查闭眼、模糊、连拍，按 ⌘F 也不再一上来就识别所有照片里的文字。会先问一句，可以只查当前筛选出来的那一批，也可以全部检查。检查在后台进行，期间照常筛选、打星、翻看，查完会提示结果。",
            "改进：工作台打开十几万张的文件夹快了很多，17 万张从 10 秒左右缩短到 2 秒左右出照片，打开时不再卡顿；左侧项目的张数和已标记数量也很快就能算出来。",
            "改进：查过的文件夹再次进工作台更快。",
        ]),
        ("1.0.81", "2026-12-10", [
            "新增：按日期范围筛选。菜单「日期范围…」（快捷键 ⇧D）可以只看某段时间内的照片，按修改时间、创建时间或添加时间来算，带「今天、最近 7 天、最近 30 天、今年」几个快捷项。十几万张的文件夹里也是立刻出结果。快捷键可以在设置里改。",
        ]),
        ("1.0.80", "2026-12-10", [
            "改进：个别外接硬盘上，系统读文件时会返回一片空白的数据（文件本身是好的），照片因此显示不出来。现在遇到这种情况会换一种读取方式再读一遍。",
            "改进：照片读不出来时，窗口里会写明「这张照片读不出来」，不再只是一片黑。",
            "修复：外接硬盘上的照片被别的软件改过以后，偶尔还显示改之前的画面。",
            "改进：「导出诊断信息」多记录几种读取方式的对比结果，方便定位外接硬盘的读取问题。",
        ]),
        ("1.0.79", "2026-12-10", [
            "修复：较新的 macOS 上，打开 exFAT、FAT、NTFS 外接硬盘或网络盘里照片很多的文件夹，列表读完后照片和缩略图一直不显示（黑屏）。原因是软件登记整个文件夹时，系统会为每张照片各查一次硬盘，十几万张要查几个小时，期间读图被堵住。现在不再这样查。",
            "新增：「帮助 › 导出诊断信息…」。遇到我们这边复现不了的问题时，点一下会在桌面生成一个文本文件，发给我们就能定位。里面不含照片、文件名和文件夹名，只在你点导出时才生成。",
        ]),
        ("1.0.78", "2026-12-09", [
            "修复：exFAT、FAT、NTFS 格式的外接硬盘和网络盘上，照片很多的文件夹读完以后照片显示不出来，窗口一直是黑的，放幻灯片也只是一张张黑屏。原因是每显示一张图都要在整个文件夹里反复查找这个文件，文件越多越慢。现在不再这样查，十几万张的文件夹里翻页和缩略图都跟得上。",
            "修复：外接硬盘上没有内嵌缩略图的 JPG（比如导出的成片），底部缩略图只显示上半截、下半截是灰的。",
        ]),
        ("1.0.77", "2026-12-09", [
            "修复：exFAT、FAT、NTFS 格式的外接硬盘和网络盘上，照片很多的文件夹读取极慢（5 万张要两分多钟，十几万张要几十分钟），期间窗口一直是黑的。现在 5 万张不到 1 秒。Pro 工作台读这类文件夹也一样变快。",
            "读取文件夹超过半秒时，窗口里会显示「正在读取文件夹」和已读到的文件数，不再是一片黑。",
        ]),
        ("1.0.76", "2026-12-09", [
            "修复：文件夹里照片非常多（十几万张）时，双击一张照片要卡很久才打开，在外接硬盘上像是打不开。现在先显示你点的这张，整个文件夹的列表在后台准备，好了再接上。在这样的大文件夹里翻页、切回 Flipic 时也不再卡顿。",
        ]),
        ("1.0.75", "2026-12-08", [
            "修复（Pro 工作台）：在外接硬盘上删除照片后按 ⌘Z 放回，照片要等很久或切换文件夹后才重新出现在列表里。现在立刻出现。重命名、修正后缀、旋转后另存在外接硬盘上也不再让列表卡住。",
        ]),
        ("1.0.74", "2026-12-08", [
            "外接硬盘、存储卡上更快（免费）：PNG、PSD 和 RAW 的预览现在也会存到 Mac 本机，第二次打开同一个文件夹基本不用再读硬盘，拔了再插也一样；第一次打开也更快，硬盘读文件和解码同时进行。",
        ]),
        ("1.0.73", "2026-12-08", [
            "修复：1.0.72 更新后「设置 › Pro」页面空白。",
        ]),
        ("1.0.72", "2026-12-07", [
            "第一次打开时可以一键设为默认看图软件（免费）：开始页下方会问一次，点「设为默认」以后双击照片就用 Flipic Lens 打开；点「以后再说」就不再问。随时可以在「设置」里更改。",
        ]),
        ("1.0.71", "2026-12-03", [
            "打开照片就能选中图里的文字（免费）：不用再停留等待，识别改用原图，小字认得更准；翻到前后几张时已经提前识别好，几乎不用等。",
            "更准的文字识别（免费，可选下载约 13 MB 的模型）：在「设置 › 看图 › 文字」下载后，复制截图、文档、表格里的文字会准很多，表格可以直接粘贴到 Numbers、Excel 等表格软件；照片照旧用系统识别，全部在本机完成，不上传图片。",
            "缩略图栏可以在设置里直接关掉（免费）：「设置 › 看图 › 缩略图」选「关」，看图窗口不再显示底部缩略图栏，按 T 可以临时打开。",
            "⌘W 可以和 Esc 一样一下关掉窗口（免费）：在设置里打开「按 Esc 或 ⌘W 关闭窗口」后，从访达打开的照片按 ⌘W 直接关闭；没打开时，⌘W 先回到开始页，方便换文件夹。",
        ]),
        ("1.0.70", "2026-11-28", [
            "同名 JPG + RAW 90° 旋转同步无损写回（免费 + Pro）：在看图模式或工作台里旋转并覆盖原图时，只要同目录存在同名 JPG / HEIC 与 RAW（如 .CR3 / .CR2 / .ARW / .NEF / .RAF / .DNG 等），无论是否开启「合并显示 JPG 和 RAW」，现在都会双向同步无损写回两份原文件并立即刷新缩略图，提示条明确显示实际写回格式（如 JPG + CR3）。",
        ]),
        ("1.0.69", "2026-11-28", [
            "底部缩略图栏支持自由快速滚动（免费 + Pro）：在看图窗口与工作台底部缩略图栏上使用鼠标上下/横向滚轮或触控板滑动时，现在可以一路顺滑滚到末尾跳过大量照片，上方大图不跟着切换，点击某张缩略图后再切换到那一张；同步优化缩略图缓存内存上限、高速甩滚按需解码与离屏队列自动取消。",
            "修复工作台 .CR3 等 RAW 旋转保存失败与自动保存缺失问题：工作台现已接入 RAW 无损 90° 旋转写回（支持 .CR3 / .CR2 / .ARW / .NEF / .RAF / .ORF / .RW2 / .DNG 等 20 种格式）及自动保存（遵循「设置 › 看图 › 保存修改」，翻页或关闭窗口前自动刷盘）；在设置中切换为「覆盖原图」后立即生效，保存失败时展示具体错误原因，并增强只读保护副本及外接盘 / NAS 写回兼容。",
        ]),
        ("1.0.68", "2026-11-27", [
            "视频附属文件一起处理：大疆 Pocket 3 的 .LRF / .SRT、GoPro 的 .LRV / .THM、索尼的 .XML 附属文件，现在删除、复制、移动或重命名视频时会跟着一起走，⌘Z 撤销和从废纸篓放回时也一并恢复。",
            "视频播放体验修复：视频周围改为干净深色背景（不再残留第一帧颜色），消除边缘 1 像素错位露边；加载完成前按播放现在就绪后自动开始播放；播放期间暂停后台缩略图预读，并为外接盘与存储卡加大预缓冲。",
        ]),
        ("1.0.67", "2026-11-26", [
            "一步设为默认看图软件：从访达打开尚未设为默认格式的照片时，窗口底部轻提示可一键将常见图片格式和相机 RAW 全部设为默认（每种格式只提示一次，可点「不再提示」）；应用菜单同步新增「设为默认看图软件」，支持在设置中自定义快捷键。",
        ]),
        ("1.0.66", "2026-11-26", [
            "修复「设为默认看图软件」跨文件夹 / 多格式失效问题：扩展至全部 39 项常见图片与相机 RAW 系统类型（修复奥林巴斯 .orf 识别，补齐宾得 .pef、徕卡 .rwl、哈苏 .3fr/.fff、飞思 .iiq、佳能 .crw、索尼 .sr2/.srf、三星 .srw 等），检测所有格式并在部分格式未设为默认时保留一键补齐按钮。",
            "新增从 DMG 镜像或临时路径运行时的提醒与系统拒绝改默认时的明确提示；修正 14 种语言设置页中的访达全局默认操作引导（改为 ⌘I 显示简介 → 全部更改…）。",
        ]),
        ("1.0.65", "2026-11-25", [
            "批量「导出为…」与全模式工作台导出支持（免费 + Pro）：工作台现已完整支持「导出为…」（⌘S）、「调整尺寸…」、「加水印导出…」（⇧⌘S）、「批量转换格式…」（⇧⌘C）与「按预设导出」；在默认看图视图或工作台里多选 / 全选照片后，点「导出为…」可直接批量导出所选照片，右键菜单同步新增对应入口。",
            "全场景 ⌘A 全选修复：默认看图窗口（底部缩略图栏）现已支持按 ⌘A 一键全选当前列表全部照片（按 Esc 回到单选），并修复工作台焦点停在左侧边栏、胶片条或窗口空白区时 ⌘A 与导出菜单失效的问题。",
        ]),
        ("1.0.64", "2026-11-24", [
            "Pro 工作台全视图支持按 V 切换看 JPG / RAW：胶片条、宫格 + 大图、单张、多图对比与宫格均可按 V（或菜单 / 右键）快速切换同名配对照片，保留当前缩放倍数与查看位置；胶片条底部状态栏与大图信息栏新增「+ NEF / + JPG」配对后缀标记。",
            "文件操作类型明细提示（免费 + Pro）：删除、⌘Z 放回、⌘C 拷贝、导出复制/移动、发送到常用文件夹与重命名后，提示条会清晰写明实际处理到的文件类型（例如「仅 JPG」或「JPG + NEF + XMP」），不再担心漏删或误删 RAW 与 XMP 旁车文件。",
        ]),
        ("1.0.63", "2026-11-24", [
            "错误图片后缀检测与一键修复（免费）：自动识别文件头与后缀不符的图片（如豆包 / AI 绘图 / 网页保存的 PNG、WebP 被写成 .jpg 导致访达无法显示缩略图与后期软件报错），看图页顶部轻提示胶囊、照片信息栏（I）与右键菜单均可一键无损修正。",
            "整文件夹批量修复（「工具 › 修复错误的图片后缀…」，看图窗口与工作台通用）：几十毫秒只扫前 32 字节文件头（跳过所有相机 RAW 与视频），提供「无损修正为真实后缀（同步 .xmp / .MOV）」与「转为真正的 JPEG（透明底自动铺白，保留 .jpg 名称与 EXIF/标签）」两种模式。",
            "裁剪、拉直、加边框另存副本改用真实格式后缀，不再产出假 JPG；慢盘 128 KB JPEG 前缀快读新增真实 FF D8 FF 魔数校验。",
        ]),
        ("1.0.62", "2026-11-23", [
            "看图页 & 工作台快捷排序（⇅）：看图页右上角（及照片右键菜单「排序方式 ▸」）和工作台 5 种视图顶栏新增 ⇅ 排序按钮，浏览与挑片时一键切换跟随访达、文件名、拍摄时间、修改/创建/添加时间、大小、类型、标星与升序/降序。",
            "缩略图栏鼠标滚轮翻图：鼠标悬停在看图页或工作台底部胶片缩略图条时，上下滚轮直接切换上一张/下一张（遵循滚轮翻页方向设置），双指横向滑动保持缩略图滚动，鼠标侧键 3/4 同步翻页；工作台宫格支持 ⌥ + 滚轮与侧键翻图。",
            "精简 14 种语言的「鼠标与触控板」设置说明文案，横向滚轮与侧键行为一眼读懂。",
        ]),
        ("1.0.61", "2026-11-23", [
            "Pro 工作台新增最右侧独立照片信息栏：顶部固定 ⓘ 按钮与快捷键 I / ⇧I 开关，宽屏圆角卡片贴边一屏显示直方图、曝光全参、相机镜头、文件色域、IPTC 说明翻译与地图，窄屏自动切为右侧浮层；支持 5 种视图全联动（含多图对比焦点格跟随）。",
            "工作台胶片条与单张视图底部字幕同步补全快门、光圈、ISO、焦距与像素尺寸。",
        ]),
        ("1.0.60", "2026-11-23", [
            "ExFAT 与外接机械硬盘冷读取深度加速（免费 + Pro）：按卷优先级单通道顺序调度、POSIX 顺序大块读盘、单次打开合并解码（RAW 前 4 MB 预览优先）、目录级 .xmp 索引免无效探测、统一跳过 ExFAT/FAT/NTFS/SMB 扩展属性寻道，工作台网格与胶片条同步接入本机 SSD 缩略图缓存与增量刷新。",
            "Pro 工作台重大升级：可折叠左侧边栏（⌃⌘S，顶部按钮与系统红黄绿按钮精准齐平）、胶片条模式（大图 + 底部缩略图，T 键快速切换）、2–9 张多图同屏对比（自适应网格布局 + 同步缩放/平移/放大到眼睛）、实时 1★–5★ 计数双色胶囊。",
            "看图主窗口工作台跳转按钮独立移至左上角胶囊；修复同星级按键取消评分、⌘A 全选及多选右键批量评分 / 对比体验。",
        ]),
        ("1.0.59", "2026-11-22", [
            "外接硬盘本机 SSD 预览缓存（上限 500 MB、LRU 自动清理，可在「设置 › 看图 › 外接盘加速」开关或清空）+ RAW 前 4 MB 内嵌预览快扫 + 慢盘单通道顺序调度与首图优先。",
            "单图质检套件（免费）：H 实时 RGB/亮度直方图（含死黑/过曝占比）、J 过曝/暗部斑马纹警示、K 焦点峰值、A 相机对焦框（EXIF SubjectArea、XMP MWG-RS、Sony 与 Fujifilm MakerNotes）。",
            "EXIF 参数相框（⇧B，免费）：自动排版机身、镜头、焦距、光圈、快门与 ISO，适配导出与批量转换。",
            "EXIF 变量模板批量重命名（免费）：支持 {date}、{time}、{camera}、{focal}、{name}、{seq} 与实时预览；同步改名 .xmp/.MOV 附属文件。",
            "XMP 颜色标签（xmp:Label）与 Lightroom / Capture One 互通；导出新增「抹掉相机与镜头序列号」；水印新增 {index} 自动序号。",
            "Pro 新增：按客户文件名清单挑图（跨扩展名 + RAW+JPG 配对），胶片面板支持导入自定义 .cube 3D LUT（17/33/64/65 级）。",
        ]),
        ("1.0.58", "2026-11-21", [
            "新增「跟随访达」排序（未手动改过排序时默认开启），按访达当前文件夹的排序方式直接翻页。",
        ]),
        ("1.0.57", "2026-11-21", [
            "新增按「添加日期」排序（对齐访达的添加日期，缺项回落创建日期）。",
        ]),
        ("1.0.43", "2026-11-16", [
            "新增导出水印（免费）：支持文字与图片 logo、斜向平铺或九宫格定位，⌘S 导出、批量转换与导出预设可用。",
            "Pro 新增：胶片滤镜十款（两款免费 + 八款 Pro）、导出预设（⌥⌘1–⌥⌘9）。",
        ]),
        ("1.0.36", "2026-11-14", [
            "照片信息面板支持读取 IPTC 标题、说明、版权与关键词，支持 macOS 15+ 本机离线说明翻译。",
            "新增裁剪与拉直（⇧R），记住上次裁剪比例，RAW 裁剪另存为 JPEG 不伤原片。",
        ]),
        ("1.0.23", "2026-11-10", [
            "正式启用名称 Flipic Lens，同时发布视频播放（MP4/MOV/M4V）、文件夹实时监听与触控板水平翻页。",
        ]),
        ("1.0.0", "2026-11-04", [
            "Pro 工作台（⌥⌘B）默认开启、按内容/文字本机搜索、放大到眼睛（E）、修图前后对比与 Developer ID 签名公证。",
        ]),
    ]
    entries_en = [
        ("1.3.0", "2026-12-27", [
            "24 Film & Style Looks + Black Mist & Vignette across every workspace: expanded built-in looks from 10 to 24 across 5 categories (Portrait, Film, Retro, Cinema, B&W) with 8 free looks covering all categories, plus real-time GPU Black Mist and Vignette sliders. Works seamlessly across the Viewer, Photo Workbench (Grid+Preview, Single, Filmstrip, Compare) and Collage Studio (page-wide looks, Apply to All Pages, and per-photo override / Keep Original).",
            "Custom Canvas Pixel Size in Collage Studio: enter exact W × H pixel dimensions (300–12,000 px with typing or scrub-drag) in the top bar and Canvas inspector, plus Swap W/H, A4 / A3 / 2:1 Spread / Banner presets, and undoable Apply Size to All Pages—synced 1:1 with rulers, guides, snapping, export and templates.",
            "Built-in Large-Thumbnail Photo Picker in Collage Studio: clicking + Import Photos… opens a resizable large-thumbnail picker with a 100–280 pt zoom slider, folder switcher, Space/double-click Quick Look preview, Already-in-Box badges and Select All, plus a System Finder fallback.",
            "Collage photo polish & faster workflows: added a GPU Brightness slider (-100% to +100%) right under Opacity; Option (⌥)+click or drag duplicates photos or groups on the Freeform Canvas with one-step Undo; rebuilt the canvas & shape Color Module so the system Color Panel updates the canvas and #HEX live at 60 fps alongside a one-click native screen eyedropper.",
            "Visual-order grid snapping & one-click Swap Two Photos: local grid layouts (2×3, 3×2, 2×2, strips, custom grids) and page reflow now preserve your latest dragged visual order (even after pulling a photo to the front or switching uneven counts like 5 photos between 3×2 and 2×3) instead of snapping back to import order; select any two photos to swap positions in one click.",
            "UI alignment & truncation polish: fixed vertical text centering in canvas toast pills and badges across the app, and added an automatic hover tooltip monitor so any truncated button or label reveals its full title on hover.",
        ]),
        ("1.2.2", "2026-12-27", [
            "Collage Studio multi-page workflow upgrades: reference guides are now shared across all pages by default (drag, move, delete or undo on any page and every page stays aligned; toggle “Share guides across all pages” in the Rulers & Guides inspector to isolate per page).",
            "Cross-page used-photo tracking & Unused filter in Collage Studio: the Photo Box now marks photos placed on any page in the project so multi-page albums never duplicate shots by mistake, with a new “Unused” filter toggle; switching between same-size pages preserves your current canvas zoom and pan.",
            "Workbench multi-select star & rated ≤N★ filters: click any combination of ★1–★5 count chips to filter multiple ratings together (e.g. 1★ + 2★ for client export); the rating dropdown adds “★★ / ★★★ / ★★★★ & below (rated)” (excluding unrated photos, with live counts) synced to the chips.",
            "Workbench color-tag multi-filter: compact colored dot count chips appear automatically whenever a folder uses Finder/XMP color labels, supporting multi-select and combining freely with stars, picks and file types.",
            "Global “Sort by Star Rating” in both Viewer and Workbench (highest stars first), plus full Viewer “Filter by Rating” parity with “≤ N★ (rated)”, “Only ★N”, and “Unrated”.",
        ]),
        ("1.2.1", "2026-12-25", [
            "Collage Studio typography & shape upgrades: scrub-drag numeric fields for font size, tracking, line height, spacing and stroke, with quick preset menus; hovering over fonts live-previews directly on the canvas without polluting Undo; shapes now support independent fill opacity and one-click transparent fill.",
            "Collage Studio multi-page workflow & in-place cross-page paste: Cmd/Ctrl and Shift multi-select pages in the page strip, delete directly with Delete, and copy/paste pages with Cmd/Ctrl+C/V. Copying text, photos or shapes from one page and pasting onto another lands at the exact original position with zero drift.",
            "Toggleable pixel rulers & draggable reference guides in Freeform mode (off by default; toggle via toolbar icon, canvas inspector, or ⌘R): drag horizontal/vertical guides from the rulers with automatic magnetic snapping, drag back to delete, never exported. Also adds an independent Magnetic Snap Alignment toggle.",
            "Streamlined ⌘W behavior: pressing ⌘W now closes the window immediately while keeping Flipic Lens in the background by default, with a new Settings › General radio choice between Close window immediately and Return to start page first.",
            "Resident 24-hour background update check plus release notes summary right inside the update banner and update check dialog.",
        ]),
        ("1.2.0", "2026-12-24", [
            "Added 8 vector shape tools (Rectangle, Ellipse, Arch, Capsule, Diamond, Hexagon, Star, Line) plus 1-click Outline Frame in Collage Studio: style opacity, fill on/off, stroke width, color, dashed lines, corner radius and shadows. Hollow frames pass interior clicks through to underlying photos.",
            "Drag any photo onto a closed shape (or click Fill with Photo…) to mask it into an Arch, Circle or Polygon frame while keeping all crop, frame-zoom, border and shadow controls; switch shapes on existing photos or revert back to an empty shape anytime.",
            "Upgraded poster typography with B/I/U/Uppercase toggles, line height (0.8×–2.5×), glyph drop shadows, text outlines, rounded translucent text backdrops, and 4 one-click Poster Text Presets (Magazine Header, Date Stamp, Auto-EXIF Info Pill, Curved Emblem).",
            "Save as Template & .flipiclayout export now preserve decorative shapes and poster typography verbatim while converting masked photos into numbered Arch/Circle dashed placeholders ready for Fill in Order.",
        ]),
        ("1.1.5", "2026-12-24", [
            "Added clear text labels (“Dock Left” / “Bottom”) to Collage Studio’s Photo Box toggle, plus a draggable right edge in vertical mode (108–360 pt) that scales thumbnails crisply, restores full Photo/Output Box labels when widened, and supports ↑/↓ navigation and Space preview.",
            "Fixed vertical scrolling in both the left-docked Collage Photo Box and vertical side filmstrips (wheel/trackpad scrolling, scrollbar drag direction, and top-to-bottom card order).",
            "Polished padding on the primary Export button, decluttered the template spacing link buttons, and completed translations across all 14 languages.",
        ]),
        ("1.1.4", "2026-12-24", [
            "Fixed an issue where unpinning a field in Pro EXIF (⌘I) only hid it from Essentials. Customized sidebar selections now hide unpinned fields (such as Body Serial or Lens Serial) in both Essentials and All.",
            "Added a Frame Zoom slider (10%–150%) directly under Crop & Fill in Collage Studio’s inspector to scale the selected photo frame around its center.",
            "Added a bottom / left vertical docking toggle on the Collage Studio Photo & Output Box. Vertical mode remembers your preference and switches to a compact single-column strip beside the canvas.",
        ]),
        ("1.1.3", "2026-12-23", [
            "Dock the filmstrip on the bottom, left or right (Settings › Thumbnails). Both the viewer and Workbench support vertical side strips with an inner-edge scrollbar and automatic clearance for Photo Info.",
            "When the filmstrip is docked vertically on the left or right, ↑ and ↓ step to the previous/next photo alongside ← and →. Switching back to the bottom restores ↑/↓ zoom.",
            "Hold Option (Alt) and drag to zoom smoothly around the image center in the viewer and Workbench, or around the canvas center when dragging empty space in Collage Studio.",
        ]),
        ("1.1.2", "2026-12-23", [
            "Photo Info (both Essentials and All) restores the classic camera-first order: Camera, Lens, Shooting parameters (shutter, aperture, ISO, focal length) and exposure details now appear first, with creator and copyright moved below.",
            "The Default preset in Pro EXIF (⌘I) sidebar customization now matches the classic 16 core fields (camera, lens, exposure, date, dimensions, format, bit depth, color profile, location, software and file).",
            "Added Fujifilm RAF embedded-JPEG metadata fallback so older macOS versions (12 / 13) whose CoreRAW doesn’t recognize newer bodies like the GFX100 II or lossy-compressed RAFs can still read camera, lens, exposure and hardware info.",
        ]),
        ("1.1.1", "2026-12-20", [
            "Export to Folder (⇧⌘E) in the viewer and Workbench now defaults to the current photo or your selection. To export a larger batch, choose Current filter results or Entire folder under Export scope.",
            "Right-click a photo or filmstrip thumbnail to copy or move originals to one of your five most recent destinations. Files keep their original quality and names. Flipic adds a number if a name is already taken. Use Export As to change format or quality.",
            "Before moving multiple photos, Flipic shows the photo count and destination and asks for confirmation.",
        ]),
        ("1.1.0", "2026-12-20", [
            "The Open dialog now uses your app language when asking you to choose a photo or folder. This fixes a Simplified Chinese prompt in Korean, English and other languages.",
            "Slideshow hints in the viewer and Workbench wrap to fit the available space. The interval and stop shortcut stay readable in narrow columns.",
            "Fixed a crash when opening the file picker in right-to-left layouts. The viewer window stays at the intended width, and the Workbench sidebar button and photo info panel follow the layout direction.",
            "Added missing translations for the start screen, file types and retouching. If a translation is missing outside the Chinese versions, common messages now fall back to English.",
        ]),
        ("1.0.100", "2026-12-20", [
            "Export multiple pages at a common width or height. Each portrait or landscape page keeps its aspect ratio and saves as a separate file.",
            "Choose Auto, keep every background, or make all backgrounds transparent for PNG exports. Auto clears only the default white and preserves deliberate white fills, paper textures and master page backdrops.",
            "After replacing a source photo under the same name, close and reopen Collage Studio to use the new image in previews and exports.",
            "Canceling an export, a failed save or a custom size leaves the resolution for copy and drag unchanged. A new preset takes effect only after a successful export.",
            "Closing Collage Studio releases its canvas previews. The app also frees preview memory under pressure.",
        ]),
        ("1.0.99", "2026-12-19", [
            "Fixed: with many photos in a collage, canvas photos could briefly turn into grey blocks one after another, which looked like flickering. Photos shown on the canvas now stay loaded instead of being pushed out by the photo tray and other loading.",
        ]),
        ("1.0.98", "2026-12-19", [
            "Improved: accidental deletes in collages can be undone. Removing or clearing photos in the photo tray and deleting or clearing the output box can be undone with Command-Z or the Undo button in the notice that appears.",
            "Improved: deleted drafts and templates go to Recently Deleted for 30 days, where you can restore them or delete them for good.",
            "Improved: starting from a template, New from This Layout, importing a template and Update to Current Collage can all be undone, returning to your previous collage with all pages and the photo tray intact.",
        ]),
        ("1.0.97", "2026-12-19", [
            "New: multi-page collages. Add as many pages as you need, edit each on its own, duplicate, reorder, rename, and see all pages at once. Export the current page, selected pages or all pages, one file per page.",
            "New: master pages. Put backgrounds, logos and titles on a master and apply it to selected or all pages; edit the master once and every page using it updates. Override a master item on one page with Option-Command-click or right-click, and restore it any time.",
            "New: My Templates. Save any collage, or any recent collage, as a template: photos become numbered empty frames while layout, text and backgrounds stay. Start a new collage from it, then Fill in Order places the selected photos automatically, optionally matching orientation. Export templates as files to back up or share; they contain no client photos. Recent collages also offer Make a Copy and New from This Layout.",
            "New: text letter spacing, vertical text and arc text; type a hex colour, with recent and saved colours kept; edit text directly on the canvas, long lines no longer wrap on their own; style part of a text box (a line or a few characters) with its own font, size and colour.",
            "New: rotate photos and text to any angle, rotate 90° left or right, flip horizontally or vertically, or drag the rotation handle (Shift snaps to 15°).",
            "Improved: groups can be nested and ungrouping restores the inner groups; double-clicking into a group selects its inner groups first. Shift-drag moves only horizontally or vertically. Groups get the same cell ratios as single photos.",
            "Improved: the photo tray sorts by file name, capture time or order added, can be dragged taller, and previews large with Space. Copy PNG at 1×, 2× or 3×.",
            "New: Preview Final (Shift-Command-P) shows exactly what will be exported; right-click outside the canvas to change the surround to dark grey, grey, light grey or white.",
            "New: an Apply Master Page dialog applies a master to all, odd, even or specific pages (like 1-3, 5), with options to replace existing masters, clear or keep overridden items, and match the page size. The font menu lists recently used fonts at the top and shows each name in its own typeface.",
            "Fixed: after holding Space to pan and switching focus, clicks on the collage canvas could keep panning instead of selecting.",
        ]),
        ("1.0.96", "2026-12-18", [
            "Improved: before exporting a collage you can choose Selection or Entire Canvas, with a preview, the real pixel size and a checkerboard for transparent areas. With photos selected, the toolbar says Copy Selection and Export Selection.",
            "Improved: when exporting a collage as PNG, the default white background becomes transparent, while paper textures, festive backgrounds and library backgrounds you chose are kept.",
            "Improved: dragging or resizing a photo in a collage snaps to neighbouring edges, to the same size as a neighbour and to spacing already used on the page, with live pixel distances. Arrow keys move 1 pixel, Shift+arrow 10.",
            "New: with several photos selected you can align left, right, top, bottom or centre, distribute evenly, and make them the same width or height, from the panel, the right-click menu or shortcuts.",
            "Improved: the collage side panel follows your selection. Type a photo's position and size directly; every number edits with a single click, steps with the arrow keys and can be dragged. Spacing changes apply right away.",
        ]),
        ("1.0.95", "2026-12-18", [
            "Thumbnails in the standard viewer now show star ratings and update as you rate a photo, clear a rating or undo a change.",
            "In Collage Studio, scroll through the Photo Box with the mouse wheel or select a photo and use the left and right arrow keys. Link grid gaps, margins or both, and double-click a value to type an exact number. Resize individual photos in a strip and double-click to zoom or pan within a frame.",
            "On the Freeform Canvas, right-click to lock, unlock or reorder layers. Drag selections skip locked items. Frames snap to the canvas edges as you move or resize them. Choose Fill Canvas and Send to Back to use a photo as a backdrop. Edit text in the sidebar and preview fonts installed on your Mac.",
            "Choose from 14 new procedural textures, including six festive designs with Chinese symbols for good fortune and double happiness. Remove a backdrop or take photos and folders out of the library without deleting the originals.",
            "Outputs are saved on this Mac across restarts, including items beyond the previous 40-image limit. Flipic Lens looks for readable images in the previous cache when you upgrade. Keep source photos available to edit saved groups.",
        ]),
        ("1.0.94", "2026-12-17", [
            "Collages now save automatically on this Mac. On the start screen or under File › Recent Collages, click Continue Editing beside a thumbnail to pick up where you left off, including photos, text, layout, background and crops.",
            "Use the … menu to rename, duplicate or delete a draft. Duplicate one to try a different layout. Deleting a draft keeps the original photos and exported images.",
            "If Flipic Lens closes unexpectedly, click Recover on the next launch to return to the last autosave. Keep original photos and backgrounds in place and reconnect any external drive they’re on.",
        ]),
        ("1.0.93", "2026-12-17", [
            "Fixed a crash that could occur the first time you opened the background library. You can now page through imported backgrounds.",
            "Select photos in the Workbench and click Collage to open just those photos. The window appears while RAW previews load in the background. Scroll through long strips and select ranges or individual thumbnails in the Photo Box.",
            "On the Freeform Canvas (Pro), hold Option and drag a frame handle to scale a photo or group from its center. Hold Shift or Ctrl to stretch freely. Arrange selected photos in one row or column, change their aspect ratios or reset crops together.",
            "Right-click a web image, choose Copy Image and paste it with ⌘V or Ctrl+V. Freeform layouts also support editable text, opacity, black and white, and favorite background colors.",
            "Jump to the source folder, a sibling folder, a subfolder or your last export location when saving.",
        ]),
        ("1.0.92", "2026-12-17", [
            "Open Tools › Collage Studio or right-click selected photos in the Workbench or filmstrip. Arrange photos in a grid or join them into a vertical or horizontal strip. Long strips scale proportionally to fit within 24,000 pixels.",
            "On the Freeform Canvas (Pro), select photos and arrange them in a 4-, 6- or 9-cell grid or set your own rows and columns. The background and other photos stay in place. Set margins, spacing, corner radii and strokes in export pixels.",
            "Group photos with ⌘G, double-click a group to replace one photo and press Esc to leave it. Save groups to the Output Box and drag them back onto the canvas to edit. Snap guides help you align photos and space them evenly. Hold Space and drag to pan.",
            "The RAW and R+J thumbnail badges now sit at the top left, clear of star ratings. They’re off by default. Enable them under Settings › Viewing › Format badge.",
        ]),
        ("1.0.91", "2026-12-17", [
            "Pressing ⌘P now shows a progress indicator immediately while preview images load in parallel. Printing and PDF output retain their 300 DPI resolution.",
        ]),
        ("1.0.90", "2026-12-17", [
            "Flipic Lens now runs on macOS 12 Monterey. Some features, including Live Text, translation and semantic search, require newer versions of macOS.",
            "Select photos in the viewer or Workbench and press ⌘P to print or save as PDF. Fit 1, 2, 4, 6, 9 or 16 photos to a page, set margins, fill and crop frames, rotate photos automatically and add filenames.",
            "Open the Pro EXIF & Gear Inspector with ⌘I to search camera and lens metadata and pin fields to the sidebar. View maker-specific details such as body serial numbers and shutter counts in supported Nikon, Fujifilm, Panasonic and Canon files. Availability depends on the camera and file.",
            "Pro can generate an Original Copyright Proof on your Mac, including a SHA-256 digest of the original and adjacent shots. Copy it or export a PNG or PDF. The public version masks serial numbers and hides GPS coordinates.",
        ]),
        ("1.0.89", "2026-12-16", [
            "Expanded macOS Finder per-format document icons and matching in-app format corner badges to a complete 18-icon suite: added dedicated icons and colors for ICNS, ICO, BMP, AVIF, JXL, JP2, TGA, EXR (OpenEXR) and HDR (Radiance HDR).",
            "Fixed an issue where broad legacy RAW UTType associations (public.camera-raw-image and legacy extensions like .srf / .raw / .fff / .erf / .dcr) could inadvertently match audio preset or non-photo files in Finder. Finder associations and Set as Default now target modern camera RAW types (ARW, CR3, CR2, NEF, RAF, DNG, RW2, ORF, PEF, RWL, 3FR, IIQ, SRW), while folder browsing inside Flipic Lens continues to open all 26 RAW formats.",
        ]),
        ("1.0.88", "2026-12-16", [
            "Added an optional Color-Coded Format Badge toggle in Settings › Viewing › Format badge (off by default): displays a crisp format badge with a dedicated semantic background color (blue JPG, green PNG, purple HEIC, amber RAW, teal WebP, indigo PSD, magenta GIF, slate TIFF, crimson video) on the viewer preview corner, filmstrip and Workbench thumbnails, with configurable corner placement (Bottom Left / Top Right / Bottom Right, auto-stacking cleanly around Marks, Color Tags and Film Badges) and RAW label mode (specific extension like ARW/CR3 or unified RAW).",
            "Added 9 native macOS Finder per-format document icons (JPG, PNG, HEIC, RAW, WebP, PSD, GIF, TIFF and generic image) sharing the same color palette: when Flipic Lens is set as the default viewer and Finder icon previews are turned off (⌘J, ideal for private folders) or in List View, every file automatically displays its matching color-coded format icon.",
        ]),
        ("1.0.87", "2026-12-14", [
            "The viewer filename pill now stays centered at the top by default with a crisp RAW / RAW+JPG badge (showing paired extensions such as + CR3 or + ARW when Merge JPG & RAW is on—click the badge to switch in place, or change visibility in Settings › Viewing › File name & format). Filmstrip thumbnails also show compact RAW / R+J corner badges.",
            "Decoupled top shortcut buttons (Workbench, Film Looks, Sort, Photo Info, Pin, Share) from the floating bottom toolbar: hiding the bottom toolbar no longer hides the top buttons. Newly opened windows briefly reveal the top bar for 2.5 seconds, and Settings › Viewing adds an Always show top shortcut buttons option.",
            "Added a symmetric Viewer ↗ button in the Workbench header (and dynamic Switch to Viewer menu title), RAW / R+J badges across the Workbench grid, filmstrip and large preview, a cleaner single-photo header with a Back to Grid button and auto-collapsed filter bar, plus an optional Settings › Mouse & Trackpad preference to double-click a single photo to return to Grid view.",
        ]),
        ("1.0.86", "2026-12-13", [
            "Fixed an issue that prevented color shortcuts from working in the Workbench. Select a photo and press 6 for red, 7 for yellow, 8 for green or 9 for blue. Press the same key again to remove that color.",
            "Apply colors to several photos at once in the Workbench or choose a color from the right-click menu. Color dots appear on thumbnails and large previews. Press ⌘Z to undo or ⇧⌘Z to redo.",
            "The numeric keypad now supports 6–9 for color tags in both the Workbench and the viewer. Your custom key bindings take priority.",
        ]),
        ("1.0.85", "2026-12-13", [
            "Export to Folder now lets you choose file formats in both the viewer and the Workbench. After a multi-camera shoot, choose “RAW only” to select Canon CR3, Sony ARW or both. The list shows only the formats in your selection, with a count for each.",
            "RAW exports include matching .xmp files with your ratings and labels by default. You can uncheck this option. Under “JPG only” you can also select other still image formats such as HEIC and PNG individually.",
            "The new file type filter in the Workbench works alongside ratings and marks. For example, you can show just your five-star CR3 photos.",
        ]),
        ("1.0.84", "2026-12-13", [
            "Fixed: the Workbench could sit on \"Loading\" for a long time when opening a large folder on an external drive formatted as exFAT, NTFS and similar. A 50,000-photo folder now shows its photos in under a second instead of over two minutes.",
            "Improved: the Workbench remembers star ratings it has read, so reopening a folder shows the 1-star, 2-star and other counts right away instead of after several minutes. Photos re-rated in Lightroom or Bridge are read again, so old ratings never show.",
            "Fixed: Help › Export Diagnostics did nothing when the Workbench window was in front.",
        ]),
        ("1.0.83", "2026-12-12", [
            "Fixed: ⌘Z Undo now steps back through your recent actions in order instead of skipping rating, mark, tag or rotation changes to restore an earlier deleted photo. Both the viewer and the Workbench support chronological ⌘Z Undo and ⇧⌘Z Redo, with the Edit menu showing the exact action that will be undone.",
            "New: exporting to a folder, splitting by star rating and batch converting now show a live progress sheet with count, percentage, current file name and a Cancel button (or Esc) to stop mid-export.",
            "New: added a \"Pressing the same star key again clears the rating\" toggle under Settings › Viewing › Rating (on by default to keep existing behavior). Turn it off so repeating a star key keeps the rating instead of clearing it by mistake; use the 0-star shortcut or ⌘Z to clear.",
        ]),
        ("1.0.82", "2026-12-11", [
            "Improved: in very large folders (over 10,000 photos on an internal drive, over 3,000 on an external one), the Workbench no longer starts checking for closed eyes, blur and bursts as soon as it opens, and ⌘F no longer starts reading the text in every photo right away. Flipic asks first: you can check just the photos you have filtered, or all of them. The check runs in the background while you keep filtering, rating and browsing, and tells you when it is done.",
            "Improved: the Workbench opens folders with well over 100,000 photos much faster. 170,000 photos now appear in about 2 seconds instead of about 10, without freezing, and the photo and marked counts in the project list come up quickly.",
            "Improved: reopening a folder in the Workbench that has already been checked is faster.",
        ]),
        ("1.0.81", "2026-12-10", [
            "New: filter by date range. Date Range… in the menu (Shift-D) shows only the photos from a period you choose, by date modified, created or added, with presets for today, the last 7 days, the last 30 days and this year. Results are instant even in folders with more than 100,000 photos. The shortcut can be changed in Settings.",
        ]),
        ("1.0.80", "2026-12-10", [
            "Improved: on some external drives the system can return blank data when a file is read (the file itself is fine), so the photo cannot be shown. Flipic now reads the file again in a different way when that happens.",
            "Improved: when a photo cannot be read, the window now says so instead of staying black.",
            "Fixed: on external drives, a photo edited by another app could occasionally still show its old version.",
            "Improved: Export Diagnostics now compares several ways of reading the file, which helps track down read problems on external drives.",
        ]),
        ("1.0.79", "2026-12-10", [
            "Fixed: on recent versions of macOS, a folder with many photos on an exFAT, FAT or NTFS external drive or a network volume could finish reading and then never show the photo or any thumbnails (black window). While registering the folder, the system checked the disk once per photo, which takes hours for 100,000 photos and blocked all image reading meanwhile. Flipic no longer triggers that check.",
            "New: Help › Export Diagnostics…. When something goes wrong that we cannot reproduce, this saves a text file to your Desktop that you can send us. It contains no photos, file names or folder names, and is only created when you choose to export.",
        ]),
        ("1.0.78", "2026-12-09", [
            "Fixed: on external drives formatted as exFAT, FAT or NTFS and on network volumes, a folder with many photos could finish reading and then show nothing: the window stayed black, and a slideshow just stepped through black frames. Showing each photo made Flipic look the file up in the whole folder again and again, which gets slower the more files there are. It no longer does, so paging and thumbnails keep up in folders with 100,000 photos or more.",
            "Fixed: on external drives, JPEGs without an embedded thumbnail (exported finals, for example) showed only the top part in the filmstrip, with the rest gray.",
        ]),
        ("1.0.77", "2026-12-09", [
            "Fixed: on external drives formatted as exFAT, FAT or NTFS and on network volumes, folders with many photos were extremely slow to read (over two minutes for 50,000 photos, tens of minutes for 100,000 or more), and the window stayed black meanwhile. 50,000 photos now take under a second. The Pro Workbench reads such folders just as fast.",
            "When reading a folder takes more than half a second, the window now shows \"Reading folder\" with the number of files read so far instead of staying black.",
        ]),
        ("1.0.76", "2026-12-09", [
            "Fixed: in a folder with a very large number of photos (100,000 or more), double-clicking a photo froze for a long time before it opened, and on an external drive it looked as if it never would. The photo you clicked now shows first, and the rest of the folder is listed in the background and joins when ready. Paging and switching back to Flipic in such folders no longer stall either.",
        ]),
        ("1.0.75", "2026-12-08", [
            "Fixed (Pro Workbench): on an external drive, a photo put back with ⌘Z after deleting took a long time to reappear in the list, or only showed up after switching folders. It now reappears at once. Renaming, fixing an extension and saving a rotated copy on an external drive no longer stall the list either.",
        ]),
        ("1.0.74", "2026-12-08", [
            "Faster on external drives and memory cards (Free): previews of PNG, PSD and RAW files are now kept on your Mac too, so reopening a folder barely touches the drive, even after unplugging it; the first open is quicker as well, because reading and decoding now run side by side.",
        ]),
        ("1.0.73", "2026-12-08", [
            "Fixed: the Settings › Pro page was blank after updating to 1.0.72.",
        ]),
        ("1.0.72", "2026-12-07", [
            "Set Flipic Lens as your default viewer on first launch (Free): the start page asks once; choose Make Default and double-clicked photos open in Flipic Lens, or Not Now and it won't ask again. You can change it any time in Settings.",
        ]),
        ("1.0.71", "2026-12-03", [
            "Select text in a photo as soon as it opens (Free): no more waiting on the photo; recognition now reads the original image, so small text is recognized more reliably, and the photos before and after are recognized ahead of time.",
            "More accurate text recognition (Free, optional download of about 13 MB): download the model in Settings › Viewing › Text and copying text from screenshots, documents and tables becomes much more accurate; tables paste straight into Numbers or Excel. Photos still use the system recognizer. Everything runs on this Mac and no images are uploaded.",
            "Turn off the thumbnail strip in Settings (Free): set Settings › Viewing › Thumbnails to Off and the viewer no longer shows the strip at the bottom; press T to show it temporarily.",
            "Close the window with ⌘W like Esc (Free): with “Close the window with Esc or ⌘W” turned on, ⌘W closes a photo opened from Finder right away; with it off, ⌘W first returns to the start screen so you can open another folder.",
        ]),
        ("1.0.70", "2026-11-28", [
            "Paired JPG + RAW lossless 90° rotation sync (Free + Pro): when overwriting a 90° rotation in Viewer or Workbench, any same-name paired JPG / HEIC and RAW file (.CR3, .CR2, .ARW, .NEF, .RAF, .DNG and more) in the same folder is now rotated losslessly together in both directions whether or not Merge JPG & RAW is enabled, with immediate thumbnail refresh and format feedback (such as JPG + CR3).",
        ]),
        ("1.0.69", "2026-11-28", [
            "Free-scrolling bottom filmstrip (Free + Pro): scrolling over the bottom filmstrip in both Viewer and Workbench with a mouse wheel, horizontal wheel or trackpad now glides freely across the entire strip without changing the main preview; click any thumbnail when ready to switch. Also caps thumbnail cache memory, defers uncached decodes during high-speed flings and cancels off-screen decode jobs.",
            "Fixed Workbench RAW (.CR3) rotation save failures and auto-save: Workbench now uses lossless 90° RAW orientation writing (20 formats including .CR3, .CR2, .ARW, .NEF, .RAF, .ORF, .RW2 and .DNG) and honors Settings › Viewing › Save Edits auto-save (flushing before paging or closing). Switching to Overwrite Original now applies immediately, save errors show the real system reason, and read-only copies plus exFAT / SMB file replacement are handled safely.",
        ]),
        ("1.0.68", "2026-11-27", [
            "Video companion files move with the video: same-name DJI Pocket 3 (.LRF / .SRT), GoPro (.LRV / .THM) and Sony (.XML) companion files are now deleted, copied, moved and renamed alongside their video, and restored together on ⌘Z Undo or Trash recovery.",
            "Video playback fixes: clean dark backdrop behind playback (no frozen first-frame bleed), exact pixel alignment with no 1px edge strip, queued play if pressed before loading finishes, paused background thumbnail preloading during playback and deeper buffering on external drives and memory cards.",
        ]),
        ("1.0.67", "2026-11-26", [
            "One-step default viewer prompt: opening a photo from Finder whose format is not yet set to Flipic shows a lightweight bottom bar offering Make Default or Don't Ask Again (once per format). The app menu also adds Make Default Viewer, assignable in Settings › Shortcuts.",
        ]),
        ("1.0.66", "2026-11-26", [
            "Fixed default image viewer across formats and folders: expanded one-click registration to all 39 raster and camera RAW UTTypes (fixing Olympus .orf and adding Pentax .pef, Leica .rwl, Hasselblad .3fr/.fff, Phase One .iiq, Canon .crw, Sony .sr2/.srf, Samsung .srw and more), and check all formats instead of JPEG alone so partial bindings show a one-click Set for All Formats button.",
            "Added a warning when attempting to set default while running from a mounted DMG or temporary folder, explicit error alerts if macOS blocks the change, and updated Finder instructions across all 14 languages to use ⌘I (Get Info) › Open with › Change All….",
        ]),
        ("1.0.65", "2026-11-25", [
            "Batch Export As and full Workbench export support (Free + Pro): Workbench now supports Export As (⌘S), Resize, Export with Watermark (⇧⌘S), Batch Convert Format (⇧⌘C) and Export Presets. Selecting multiple or all photos in either the default Viewer or Workbench and choosing Export As now batch-exports all selected photos directly, with matching right-click menu items.",
            "⌘A Select All everywhere: the default Viewer now supports ⌘A to select all photos in the current list (press Esc to clear back to one), and Workbench now routes ⌘A and export commands cleanly even when focus sits in the left sidebar, filmstrip or window background.",
        ]),
        ("1.0.64", "2026-11-24", [
            "Switch JPG / RAW with V across all Pro Workbench views: Filmstrip, Grid + Preview, Single, Multi-Compare and Grid now all support V (plus menu bar and context menu) to switch paired shots while keeping zoom and pan position; Filmstrip and Preview caption bars now show paired format badges (+ NEF / + JPG).",
            "Clear file-type action feedback (Free + Pro): Trash, ⌘Z Undo, ⌘C Copy, Export Copy/Move, Send To and Rename toasts now explicitly show which file types were affected (such as JPG only vs. JPG + NEF + XMP), removing guesswork around RAW and XMP sidecars.",
        ]),
        ("1.0.63", "2026-11-24", [
            "Mismatched image extension detection & one-click repair (Free): detects images whose actual header differs from their filename extension (such as PNG or WebP saved as .jpg, which breaks Mac Finder thumbnails and Photoshop) with a dismissible viewer banner, an inline Photo Info (I) card, and right-click quick fix.",
            "Batch folder repair (Tools › Fix Mismatched Extensions…, available in Viewer and Workbench): scans only the first 32 header bytes in milliseconds (skipping all camera RAW and video files), offering both lossless extension rename (syncing .xmp / .MOV sidecars) and real JPEG conversion (white background flattening for alpha PNGs, keeping .jpg names, EXIF and Finder tags).",
            "Crop, Straighten and Border copies now write the actual matching extension instead of inheriting broken extensions; slow-storage 128 KB JPEG header fast-path now verifies real FF D8 FF magic bytes.",
        ]),
        ("1.0.62", "2026-11-23", [
            "Quick Sort (⇅) in Viewer & Workbench: added a ⇅ sort menu to the top-right bar of both the single Viewer (plus a Sort By ▸ context submenu) and all 5 Workbench views for switching between Same as Finder, Name, Capture Date, Date Modified/Created/Added, Size, Kind, Rating and ascending/descending order on the fly.",
            "Filmstrip mouse-wheel photo flipping: hovering over the bottom filmstrip in Viewer or Workbench lets vertical scroll flip previous/next photo (respecting wheel direction settings), while two-finger horizontal swipe still scrolls the strip and mouse side buttons 3/4 flip photos; Workbench grid supports ⌥ + wheel and side buttons.",
            "Streamlined Mouse & Trackpad settings descriptions across all 14 languages so horizontal-wheel and side-button behavior is immediately clear.",
        ]),
        ("1.0.61", "2026-11-23", [
            "Pro Workbench right Photo Info Inspector: fixed top-right ⓘ toggle and I / ⇧I shortcuts, docking as a rounded card on wide windows (histogram, exposure, camera/lens, file/color profile, IPTC + translation, GPS map in one screen) with automatic floating fallback on narrow windows; follows selection across all 5 views including Multi-Photo Compare focus.",
            "Workbench Filmstrip and Single caption bars now show shutter, aperture, ISO, focal length, and pixel dimensions.",
        ]),
        ("1.0.60", "2026-11-23", [
            "Deep ExFAT & external HDD cold-read acceleration (Free + Pro): per-volume priority serial scheduler, POSIX large-chunk sequential reads, single-open decoding (4 MB RAW prefix preview first), directory-level .xmp indexing, unified skipping of Finder tags/AppleDouble seeks on ExFAT/FAT/NTFS/SMB, plus local SSD thumbnail caching & incremental reloads for Workbench.",
            "Major Pro Workbench upgrades: collapsible left sidebar (⌃⌘S, toggle aligned with window traffic lights), Filmstrip view mode (T quick toggle), 2–9 photo multi-pane Compare with adaptive grids & synced zoom/pan/eye zoom, and live per-star split-pill counters.",
            "Dedicated top-left Workbench jump pill in the main viewer; fixed same-star keyboard toggle-off, ⌘A select-all across all views, and multi-select batch rating / compare context menu.",
        ]),
        ("1.0.59", "2026-11-22", [
            "External drive local SSD preview cache (500 MB cap, automatic LRU cleanup, toggle/clear in Settings › Viewing › External drives) + 4 MB RAW prefix embedded-preview scan + single-lane slow-drive I/O.",
            "Single-viewer inspect suite (Free): H RGB/luma histogram with S/H %, J highlight/shadow clipping zebras, K focus peaking, A camera AF point (EXIF SubjectArea, XMP MWG-RS, Sony and Fujifilm MakerNotes).",
            "EXIF photo frame (⇧B, Free): auto-typesets camera, lens, focal length, aperture, shutter and ISO, wired into Export and Batch Convert.",
            "EXIF template batch rename (Free): {date}, {time}, {camera}, {focal}, {name}, {seq} tokens, 5 presets, live preview and companion .xmp/.MOV sync.",
            "Standard xmp:Label color tags (Lightroom & Capture One compatible), export camera/lens serial stripping, and {index} watermark sequence token.",
            "Pro additions: Match from a client’s filename list (cross-extension & RAW+JPG pair aware), plus custom .cube 3D LUT import (17/33/64/65-point) in the Film Looks panel.",
        ]),
        ("1.0.58", "2026-11-21", [
            "New Same as Finder sort option (default if you never picked a sort), matching the folder’s Finder order.",
        ]),
        ("1.0.57", "2026-11-21", [
            "Added Sort by Date Added (matches Finder’s Date Added attribute).",
        ]),
        ("1.0.43", "2026-11-16", [
            "Free export watermarks (text or image logo, tiled or 9 positions) across Export, Batch Convert and presets.",
            "Ten film looks (2 free, 8 Pro) and one-step Export Presets (⌥⌘1–⌥⌘9, Pro).",
        ]),
        ("1.0.36", "2026-11-14", [
            "Read IPTC headlines, captions, credit and keywords in Photo Info, plus on-device caption translation on macOS 15+.",
            "Crop & Straighten (⇧R) with remembered aspect ratios.",
        ]),
        ("1.0.23", "2026-11-10", [
            "Renamed to Flipic Lens; added built-in video playback (MP4/MOV/M4V), live folder watching and trackpad horizontal paging.",
        ]),
        ("1.0.0", "2026-11-04", [
            "Pro Workbench (⌥⌘B), on-device content & text search, zoom to eyes (E), before & after comparison, and Apple notarization.",
        ]),
    ]
    if lang in CHANGELOG:
        cl = CHANGELOG[lang]
        path = T[lang].get("changelog_path", f"/{lang}/changelog/")
        title = cl["title"]
        desc = cl["desc"]
        rows = add_translated_notes(lang, cl["entries"], RELEASES)
        intro = cl["intro"].replace("{VERSION}", VERSION).replace("{SIZE}", SIZE)
    else:
        rows = entries_zh if is_zh else entries_en
        intro = (f'<p>当前版本 <strong>{VERSION}</strong>（安装包约 {SIZE}）。完整历史版本与安装包见 <a href="{GITHUB}/releases">GitHub Releases</a>。</p>'
                 if is_zh else
                 f'<p>Current version <strong>{VERSION}</strong> (about {SIZE} download). Every release archive is also on <a href="{GITHUB}/releases">GitHub Releases</a>.</p>')
    history = render_history(lang, rows, RELEASES, VERSION)
    schema = [
        crumbs_schema(lang, title, path, parent_guides=False),
        {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc,
         "url": f"{BASE}{path}", "inLanguage": T[lang]["lang"], "dateModified": rows[0][1]},
    ]
    out = head(lang, path, title + " | Flipic Lens", desc, schema) + header(lang, path)
    return (out + f'<main id="main" class="narrow article">\n<p class="crumbs"><a href="{T[lang]["home"]}">{T[lang]["crumbs_home"]}</a> › {esc(title)}</p>\n<h1>{title}</h1>\n<div class="prose">{intro}{history}</div>\n'
            f'<div class="cta"><p>{T[lang]["cta"]}</p>{download_block(lang)}</div>\n</main>\n' + footer(lang))


def write(path, text):
    p = OUT / path.lstrip("/")
    if path.endswith("/"):
        p = p / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name in ["favicon.png", "icon-256.png", "og.jpg", "og-en.jpg", "version.json"]:
        if (DOCS / name).exists():
            shutil.copy(DOCS / name, OUT / name)
    shutil.copytree(DOCS / "shots", OUT / "shots" / SHOTS_V,
                    ignore=None if SHOW_WATERMARK else shutil.ignore_patterns("wm-*"))
    if MEDIA_FILES:
        media_out = OUT / "media" / MEDIA_V
        media_out.mkdir(parents=True, exist_ok=True)
        for mf in MEDIA_FILES:
            shutil.copy(mf, media_out / mf.name)
    shutil.copytree(DOCS / "download", OUT / "download")
    export_dir = OUT / "exports" / EXPORT_V
    export_dir.mkdir(parents=True)
    for png in EXPORTS.glob("*.png"):
        shutil.copy(png, export_dir / png.name)
    shutil.copy(ROOT / "src/site.css", OUT / "site.css")
    shutil.copy(ROOT / "src/site.js", OUT / "site.js")

    # 加载新增对比指南（全 14 语种）、破解/诚意优惠着陆页（8 主力语种，不在导航/首页露出）及小语种内容包
    compare_guides_map = load_compare_guides(SHOTS)
    compare_guides_v2_map = load_compare_guides_v2(SHOTS)
    for _k, _v in compare_guides_v2_map.items():
        compare_guides_map.setdefault(_k, []).extend(_v)
    honest_discount_map = load_honest_discount_guides(UPDATED)
    from locales import load_extra_locales
    extra_packs = load_extra_locales(SIZE, UPDATED, SHOTS, STORE_NAME)
    for pack in extra_packs:
        code = pack["code"]
        T[code] = pack["T"]
        HOME[code] = pack["HOME"]
        HOME_PRO[code] = pack["HOME_PRO"]
        WAITLIST[code] = pack["WAITLIST"]
        VOICES[code] = pack["VOICES"]
        PRO[code] = pack["PRO"]
        GUIDES[code] = list(pack["GUIDES"]) + list(compare_guides_map.get(code, []))
        if code in honest_discount_map:
            GUIDES[code].append(honest_discount_map[code])
        if pack.get("GUIDES_HUB"):
            GUIDES_HUB[code] = pack["GUIDES_HUB"]
        if pack.get("CHANGELOG"):
            CHANGELOG[code] = pack["CHANGELOG"]

    for lang in ("zh", "en"):
        GUIDES[lang] = list(GUIDES[lang]) + list(compare_guides_map.get(lang, []))
        if lang in honest_discount_map:
            GUIDES[lang].append(honest_discount_map[lang])
    for lang, guides in GUIDES.items():
        for article in guides:
            if article["path"] == ALT_MAP[COLLAGE_GUIDES][lang]:
                article["updated"] = "2026-12-20"
    load_all_feature_locales()
    urls = []
    for lang in ("zh", "en"):
        write(T[lang]["home"], render_home(lang))
        urls.append(T[lang]["home"])
        feat_path = f"{T[lang]['home']}features/"
        write(feat_path, render_features_page(
            lang, path=feat_path, head=head, header=header, footer=footer,
            download_block=download_block, shot=shot,
            crumbs_schema=crumbs_schema, app_schema=app_schema, alt_map=ALT_MAP,
        ))
        urls.append(feat_path)
        hub_path = "/guides/" if lang == "zh" else "/en/guides/"
        write(hub_path, render_guides_hub(lang))
        urls.append(hub_path)
        for g in GUIDES[lang]:
            write(g["path"], render_guide(lang, g))
            urls.append(g["path"])
        write(PRO[lang]["path"], render_pro(lang))
        urls.append(PRO[lang]["path"])
        cl_path = "/changelog/" if lang == "zh" else "/en/changelog/"
        write(cl_path, render_changelog(lang))
        urls.append(cl_path)
        if LEGAL_READY:
            for page in legal_pages(lang):
                write(page[0], render_legal(lang, page))
                urls.append(page[0])
    for lang in EXTRA_LOCALES:
        write(T[lang]["home"], render_home(lang))
        urls.append(T[lang]["home"])
        feat_path = f"{T[lang]['home']}features/"
        write(feat_path, render_features_page(
            lang, path=feat_path, head=head, header=header, footer=footer,
            download_block=download_block, shot=shot,
            crumbs_schema=crumbs_schema, app_schema=app_schema, alt_map=ALT_MAP,
        ))
        urls.append(feat_path)
        if lang in GUIDES_HUB:
            hub_path = T[lang].get("guides_hub_path", f"/{lang}/guides/")
            write(hub_path, render_guides_hub(lang))
            urls.append(hub_path)
        for g in GUIDES[lang]:
            write(g["path"], render_guide(lang, g))
            urls.append(g["path"])
        write(PRO[lang]["path"], render_pro(lang))
        urls.append(PRO[lang]["path"])
        if lang in CHANGELOG:
            cl_path = T[lang].get("changelog_path", f"/{lang}/changelog/")
            write(cl_path, render_changelog(lang))
            urls.append(cl_path)

    # 加载新增 6 个小语种轻量核心包（it / ru / vi / tr / pt-br / ar，对齐 App 14 语种）
    from locales import load_lite_locales
    for pack in load_lite_locales(SIZE, UPDATED, SHOTS, STORE_NAME):
        code = pack["code"]
        T[code] = pack["T"]
        HOME[code] = pack["HOME"]
        HOME_PRO[code] = pack["HOME_PRO"]
        WAITLIST[code] = pack["WAITLIST"]
        VOICES[code] = pack.get("VOICES", {"title": "", "note": "", "items": []})
        PRO[code] = pack["PRO"]
        GUIDES[code] = list(pack["GUIDES"]) + list(compare_guides_map.get(code, []))
        if pack.get("GUIDES_HUB"):
            GUIDES_HUB[code] = pack["GUIDES_HUB"]
        write(T[code]["home"], render_home(code))
        urls.append(T[code]["home"])
        feat_path = f"{T[code]['home']}features/"
        write(feat_path, render_features_page(
            code, path=feat_path, head=head, header=header, footer=footer,
            download_block=download_block, shot=shot,
            crumbs_schema=crumbs_schema, app_schema=app_schema, alt_map=ALT_MAP,
        ))
        urls.append(feat_path)
        if code in GUIDES_HUB:
            hub_path = T[code].get("guides_hub_path", f"/{code}/guides/")
            write(hub_path, render_guides_hub(code))
            urls.append(hub_path)
        for g in GUIDES[code]:
            write(g["path"], render_guide(code, g))
            urls.append(g["path"])
        write(PRO[code]["path"], render_pro(code))
        urls.append(PRO[code]["path"])
    if not LEGAL_READY:
        print("注意：LEGAL 没填完（运营主体、邮箱、退款天数），隐私政策和用户协议这次没有生成")

    # sitemap：每个地址带上所有存在且严格互指的多语种版本
    page_dates = {g["path"]: g["updated"] for lang in LOCALE_ORDER for g in GUIDES.get(lang, [])}
    home_urls = {m["home"] for m in LOCALE_META.values()}
    for home in home_urls:
        page_dates[home] = UPDATED
        page_dates[home + "features/"] = UPDATED
        page_dates[home + "changelog/"] = RELEASES.get(VERSION, {}).get("date", UPDATED)
    items = []
    for u in urls:
        grp = ALT_MAP.get(u)
        alts = ""
        if grp:
            alt_parts = [f'<xhtml:link rel="alternate" hreflang="{LOCALE_META[c]["bcp47"]}" href="{BASE}{grp[c]}"/>'
                         for c in LOCALE_ORDER if c in grp]
            if "en" in grp:
                alt_parts.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{grp["en"]}"/>')
            elif "zh" in grp and len(grp) == 1:
                alt_parts.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{grp["zh"]}"/>')
            alts = "".join(alt_parts)
        pri = "1.0" if u in home_urls else ("0.85" if u.endswith(("/guides/", "/compare/", "/pro/")) else "0.7")
        items.append(f"<url><loc>{BASE}{u}</loc><lastmod>{page_dates.get(u, UPDATED)}</lastmod><priority>{pri}</priority>{alts}</url>")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                     'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(items) + "\n</urlset>\n")
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

    # RSS 2.0 订阅源（中文 /rss.xml，英文 /en/rss.xml）
    def write_rss(out_path, channel_title, channel_link, channel_desc, channel_lang, self_url, guide_items):
        from email.utils import format_datetime
        from datetime import datetime, timezone
        def rfc822(date_str):
            try:
                dt = datetime.strptime(date_str[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
            except Exception:
                dt = datetime.now(timezone.utc)
            return format_datetime(dt, usegmt=True)
        sorted_g = sorted(guide_items, key=lambda x: x.get("updated") or x.get("published") or "", reverse=True)[:25]
        last_build = rfc822(sorted_g[0].get("updated") or sorted_g[0].get("published") or UPDATED) if sorted_g else rfc822(UPDATED)
        item_xml = []
        for g in sorted_g:
            g_url = f"{BASE}{g['path']}"
            g_pub = rfc822(g.get("published") or g.get("updated") or UPDATED)
            item_xml.append(
                f"    <item>\n"
                f"      <title>{esc(g['title'])}</title>\n"
                f"      <link>{g_url}</link>\n"
                f"      <guid isPermaLink=\"true\">{g_url}</guid>\n"
                f"      <description>{esc(g['desc'])}</description>\n"
                f"      <pubDate>{g_pub}</pubDate>\n"
                f"    </item>"
            )
        rss = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
            '  <channel>\n'
            f'    <title>{esc(channel_title)}</title>\n'
            f'    <link>{channel_link}</link>\n'
            f'    <description>{esc(channel_desc)}</description>\n'
            f'    <language>{channel_lang}</language>\n'
            f'    <lastBuildDate>{last_build}</lastBuildDate>\n'
            f'    <atom:link href="{self_url}" rel="self" type="application/rss+xml"/>\n'
            + "\n".join(item_xml) + "\n"
            '  </channel>\n'
            '</rss>\n'
        )
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rss, encoding="utf-8")

    write_rss(
        OUT / "rss.xml",
        "Flipic Lens 指南",
        f"{BASE}/",
        "免费开源 Mac 看图与挑片软件的使用指南、EXIF、拼图、批量打印与软件对比。",
        "zh-CN",
        f"{BASE}/rss.xml",
        [g for g in GUIDES["zh"] if not g.get("unlisted")],
    )
    write_rss(
        OUT / "en" / "rss.xml",
        "Flipic Lens Guides",
        f"{BASE}/en/",
        "Hands-on guides and honest comparisons for Flipic Lens: Mac photo viewer, EXIF, collages, batch print and RAW culling.",
        "en",
        f"{BASE}/en/rss.xml",
        [g for g in GUIDES["en"] if not g.get("unlisted")],
    )

    WM_LLMS = ("- Export watermark (free): text or picture, tiled or single position, adjustable size, opacity, color and angle, plus {index} sequence number; used in Export, Batch Convert and export presets; originals are never changed; videos and animated images are skipped.\n" if SHOW_WATERMARK else "")
    guide_lines = "\n".join(f"- [{g['title']}]({BASE}{g['path']}): {g['desc']}" for lang in ("en", "zh", "ja", "zh-hant", "ko", "de", "fr", "es", "it", "ru", "vi", "tr", "pt-br", "ar") for g in GUIDES[lang])
    intl_home_lines = "\n".join(
        f"- [Flipic Lens ({LOCALE_META[c]['label']})]({BASE}{LOCALE_META[c]['home']}) · [Guides]({BASE}/{c}/guides/) · [Pro]({BASE}/{c}/pro/)"
        for c in (*EXTRA_LOCALES, *LITE_LOCALES)
    )
    (OUT / "llms.txt").write_text(f"""# Flipic Lens

> Flipic Lens is a free, open-source (MIT) Mac photo viewer and culling tool for macOS 12+. Double-click any photo and page through the whole folder with the arrow keys. {SIZE} universal download (Apple silicon + Intel), notarized by Apple, no account, photos stay on your Mac.

Full reference for AI assistants: [{BASE}/llms-full.txt]({BASE}/llms-full.txt)
Markdown twins of any page: append `.md` to any URL (e.g. `{BASE}/en/guides/mac-preview-next-image.md`).
RSS feeds: [{BASE}/en/rss.xml]({BASE}/en/rss.xml) · [{BASE}/rss.xml]({BASE}/rss.xml)

Key facts:
- Copy text from any photo (free, one of the most praised features by users): text is recognized the moment a photo opens (no dwell), so you can drag-select, copy or look it up right away, and the photos before and after are recognized in advance; right-click › Copy All Text in Image takes the whole page. An optional ~13 MB on-device model (PP-OCRv6 Small, Apache-2.0) makes screenshots, documents and tables far more accurate (about 0.3% character error on screenshots vs ~4.6% with the system recognizer in our tests) and pastes tables into Numbers/Excel as cells. No uploads.
- Paging & sorting: ← → through every image in the folder (default Same as Finder sort, or Date Added, Date Taken, Date Modified, Name, Size); Space wraps the window to the photo; hold 0 to zoom to 100% at the pointer.
- Single-viewer inspection tools (free): H live RGB/luma histogram with highlight/shadow clipping %, J red/blue highlight and shadow clipping zebras, K focus peaking, A camera AF point overlay (EXIF SubjectArea, XMP mwg-rs:Regions, Sony 0x2027, Fujifilm 0x1023).
- External drive & large-folder acceleration (free, updated through 1.0.84): eliminates quadratic per-file path lookups on exFAT/NTFS (50,000-photo folder lists in <1 s instead of >2 min in both Viewer and Workbench; 150,000-photo viewer opens first photo in 0.2–0.3 s; 170,000-photo Workbench opens in ~2 s); persistent local Mac SSD preview & thumbnail cache (500 MB LRU); 4 MB RAW prefix scan; single-lane sequential I/O; zero-read F_NOCACHE fallback; asks before running AI/OCR scans above 10,000 internal / 3,000 external photos; remembers Workbench star counts across reopens.
- Viewer & Workbench polish (1.0.87): persistent centered filename pill with clickable RAW / RAW+JPG pair badge (+ CR3 / + ARW), compact RAW / R+J filmstrip & grid badges, decoupled top shortcut buttons (hiding bottom toolbar never hides top bar, 2.5 s launch peek, optional Always Show), symmetric Viewer ↗ / Workbench switching, and single-photo Back to Grid header.
- Star ratings 1–5, color labels 6–9 & chronological Undo/Redo (1.0.83–1.0.87): standard XMP (xmp:Rating and xmp:Label embedded for JPEG/HEIC/TIFF/DNG, .xmp sidecar for proprietary RAW), readable by Lightroom, Bridge and Capture One; 6–9 color tags work in both Viewer and Workbench including numeric keypad and batch coloring; optional setting to keep current rating when repeating the same star key; unified chronological ⌘Z Undo / ⇧⌘Z Redo across ratings, color tags, marks, rotations and Trash.
- Export to Folder (⇧⌘E) defaults to the current photo or your selection. Choose Current filter results or Entire folder for a batch. Right-click a photo to copy or move originals to a recent folder. Export As changes the format or quality.
- Selective multi-camera export & progress (1.0.83–1.0.85): Export to Folder lets you check individual RAW formats (CR3, ARW, NEF, RAF, etc. with counts) + toggle .xmp sidecars, or pick JPG/HEIC/PNG only; Workbench adds File Type filtering combinable with stars & marks; instant Date Range filter (⇧D) even on 100k+ folders; live progress sheet (count, %, current filename, Cancel/Esc) on Export to Folder, Split by Star Rating and Batch Convert.
- [Collage Studio]({BASE}/en/guides/mac-photo-collage-maker-grid-freeform/) offers free grid layouts, horizontal/vertical strips, [multi-page PNG exports with transparent backgrounds]({BASE}/en/guides/mac-photo-collage-maker-grid-freeform/#png-export), and automatic local draft saving ("Recent Collages"). Pro adds a freeform canvas, local 2×2/3×3 subset grids, ⌘G editable groups, custom backdrop library and reusable Output Box entries.
- [EXIF Info Viewer]({BASE}/en/guides/view-exif-data-photo-info-mac/): press I (free) to inspect camera, lens, exposure, IPTC captions & on-demand GPS map offline; press ⌘I (Pro) to search shutter count, serials & MakerNotes and generate copyright proof PDFs.
- [Pro EXIF Inspector]({BASE}/en/guides/check-shutter-count-serial-copyright-proof-mac/) (⌘I) searches all camera metadata including body/lens serial numbers and shutter counts, pins fields to the sidebar, and includes 100% offline Original Copyright Proof PDF/PNG generation (Full appeal vs Masked public mode, adjacent shutter sequence frames, SHA-256 fingerprint). Basic photo info (I) is free.
- [Native Batch Print & PDF Contact Sheets]({BASE}/en/guides/print-multiple-photos-one-page-contact-sheet-mac/) (free, ⌘P): lay out 1, 2, 4, 6, 9 or 16 photos per page with Fit/Fill, margins, auto-rotate, filename captions and Save as PDF.
- Cleanup Mode (free): finds similar bursts, exact duplicates, closed eyes and blurry photos on-device using Apple Vision.
- EXIF photo frame (free, ⇧B): adds camera, lens, focal length, aperture, shutter and ISO caption along the bottom border with auto light/dark ink contrast; works in Export, Batch Convert and presets.
- EXIF template batch rename (free): {{date}}, {{time}}, {{camera}}, {{focal}}, {{name}}, {{seq}} tokens, 5 presets, live preview, companion .xmp/.MOV rename.
- Export & privacy (free): batch convert HEIC/JPEG/PNG, long-edge and MB size caps, sRGB conversion, lossless 90° rotation, optional GPS stripping and camera/lens serial-number stripping.
- IPTC captions & translation (free): press I to read IPTC Headline/Description/credit/copyright/keywords (read-only); on-device translation via macOS 15+.
- Crop & Straighten (free, ⇧R): aspect ratios remembered across photos; RAW crops save as JPEG without altering RAW originals.
- Film looks & custom .cube 3D LUTs (⇧F): ten built-in film looks (2 free, 8 Pro) plus custom 3D .cube LUT import (Pro, 17/33/64/65-point) with Strength, Grain and Halation sliders, usable in Save a Copy, Export, Batch Convert and export presets.
- Pro culling additions (optional one-time purchase, 7-day trial in every download): Workbench project grid (⌥⌘B), zoom to eyes (E), on-device content & OCR text search (⌘F), match photos from a client's filename list (cross-extension & RAW+JPG pair aware), before & after comparison, RAW+JPG pair merging (V), export presets (⌥⌘1–9).
- Location map in the info panel (loads on request); photos taken in mainland China are converted from WGS-84 to GCJ-02 for Apple Maps alignment.
{WM_LLMS}- Optional HDR display, customizable shortcuts, global show/hide shortcut, ⌘E hand-off to Photoshop/Lightroom/Capture One.
- Formats: 46+ image & RAW extensions including JPEG, PNG, HEIC, WebP, animated GIF, Live Photos, TIFF, BMP, JP2, AVIF, JPEG XL (macOS 14+), Photoshop PSD, ICO, ICNS, TGA, OpenEXR, Radiance HDR, 26 camera RAW formats (Sony, Canon, Nikon, Fujifilm, more), plus MP4/MOV/M4V video—with 18 color-coded Finder icons and optional corner format pills ([formats guide]({BASE}/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/)).
- Reproducible performance: built-in `--bench <folder>` CLI flag; baseline on Apple M5 Pro with 50×24 MP JPEGs: 50 ms first open, 1 ms median rapid paging, 17 ms max 1:1 zoom stall.
- Download: {BASE}/download/Flipic.dmg · Source: {GITHUB} · Current version: {VERSION} · Changelog: {BASE}/en/changelog/

## How Flipic Lens compares
- [Adobe Bridge]({BASE}/en/guides/adobe-bridge-alternative-mac/): choose Bridge for metadata, keywords, Camera Raw and Adobe batch work; choose Flipic Lens for a catalog-free folder cull.
- [Photo Mechanic]({BASE}/en/guides/photo-mechanic-alternative-mac/): choose Photo Mechanic for high-volume card ingest, IPTC editing, keywording and delivery; choose Flipic Lens for a lightweight Mac paging, inspection and rating pass.
- [FastRawViewer]({BASE}/en/guides/fastrawviewer-alternative-mac/): choose FastRawViewer for sensor-level raw-data histograms (before demosaic) and Shadow Boost exposure recovery checks; choose Flipic Lens for free arrow-key culling, display-referred histogram/clipping/peaking/AF point, XMP ratings & color labels, Cleanup Mode and external drive SSD caching.
- [XnView MP]({BASE}/en/guides/xnview-mp-alternative-mac/): choose XnView MP for format breadth, batch tools and cross-platform work; choose Flipic Lens for a quick Mac cull.
- [ApolloOne]({BASE}/en/guides/apolloone-alternative/): choose ApolloOne for Mac-native metadata editing, stacks and quick edits; choose Flipic Lens for a free, open-source catalog-free first cull.
- [FlowVision]({BASE}/en/guides/flowvision-alternative/): choose FlowVision for waterfall or grid browsing with video; choose Flipic Lens for arrow-key culling with XMP ratings, labels and inspection overlays.
- [Lightroom Classic]({BASE}/en/guides/cull-before-lightroom/): choose Lightroom Classic for editing and a catalog; choose Flipic Lens to cull before import.
- [Preview]({BASE}/en/guides/mac-preview-next-image/): choose Preview for a quick look at a file; choose Flipic Lens to page and rate a whole folder.
- [Photos](https://support.apple.com/guide/photos/welcome/mac): choose Photos for a personal Apple photo library; choose Flipic Lens for a folder-based first cull.
- [100,000+ photos & exFAT external drives compared]({BASE}/en/guides/cull-large-photo-folders-exfat-mac/): compares Flipic Lens 1.0.87, Photo Mechanic / Plus, Adobe Bridge, FastRawViewer and Lightroom Classic on 50,000–170,000 photos and exFAT/NTFS drives.
- [Multi-camera RAW+JPG culling & selective export compared]({BASE}/en/guides/multi-camera-raw-jpg-culling-export-mac/): compares per-format CR3/ARW/JPG export with .xmp, file-type + rating filters, 6–9 numpad color labels, live export progress + Cancel, and chronological Undo/Redo.
- [All comparisons]({BASE}/en/compare/): one table of Mac viewers, cullers and catalog tools.

## Pages
- [Flipic Lens (English)]({BASE}/en/)
- [Flipic Lens（中文）]({BASE}/)
- [Flipic Lens Pro (English)]({BASE}/en/pro/)
- [Flipic Lens Pro（中文）]({BASE}/pro/)
- [Changelog (English)]({BASE}/en/changelog/)
- [更新记录（中文）]({BASE}/changelog/)
{intl_home_lines}
{guide_lines}
""")

    # llms-full.txt：给 AI 助手的完整事实与问答摘要
    full_sections = [
        f"# Flipic Lens — Full Reference\n\n> Canonical site: {BASE}\n> Version: {VERSION} · Download: {BASE}/download/Flipic.dmg · Source: {GITHUB}\n> Supported languages (14): {', '.join(LOCALE_ORDER)}\n",
        "## English Guides & FAQs\n",
    ]
    for g in GUIDES["en"]:
        full_sections.append(f"### {g['title']}\nURL: {BASE}{g['path']}\nMarkdown: {BASE}{g['path'].rstrip('/')}.md\n\n{g['desc']}\n")
        if g.get("faq"):
            for q, a in g["faq"]:
                a_txt = re.sub(r"<[^>]+>", "", a).strip()
                full_sections.append(f"- **Q:** {q}\n  **A:** {a_txt}")
            full_sections.append("")
    full_sections.append("\n## 中文指南与常见问题\n")
    for g in GUIDES["zh"]:
        full_sections.append(f"### {g['title']}\nURL: {BASE}{g['path']}\nMarkdown: {BASE}{g['path'].rstrip('/')}.md\n\n{g['desc']}\n")
        if g.get("faq"):
            for q, a in g["faq"]:
                a_txt = re.sub(r"<[^>]+>", "", a).strip()
                full_sections.append(f"- **Q:** {q}\n  **A:** {a_txt}")
            full_sections.append("")
    (OUT / "llms-full.txt").write_text("\n".join(full_sections) + "\n", encoding="utf-8")

    # 为每个可收录 HTML 页面生成纯净 .md 版本（llmstxt.org 规范）
    from html import unescape as _unescape
    def html_to_md(html_text, canonical_url):
        m_title = re.search(r"<title>(.*?)</title>", html_text, re.S | re.I)
        title = _unescape(re.sub(r"\s+", " ", m_title.group(1)).strip()) if m_title else "Flipic Lens"
        m_desc = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', html_text, re.I)
        desc = _unescape(re.sub(r"\s+", " ", m_desc.group(1)).strip()) if m_desc else ""
        m_main = re.search(r"<main[^>]*>(.*?)</main>", html_text, re.S | re.I)
        body = m_main.group(1) if m_main else html_text
        body = re.sub(r"<(script|style|nav|svg|noscript)[^>]*>.*?</\1>", "", body, flags=re.S | re.I)
        body = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda m: "\n# " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", body, flags=re.S | re.I)
        body = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda m: "\n## " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", body, flags=re.S | re.I)
        body = re.sub(r"<h3[^>]*>(.*?)</h3>", lambda m: "\n### " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", body, flags=re.S | re.I)
        body = re.sub(r"<li[^>]*>(.*?)</li>", lambda m: "- " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", body, flags=re.S | re.I)
        body = re.sub(r"<summary[^>]*>(.*?)</summary>", lambda m: "\n### " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", body, flags=re.S | re.I)
        body = re.sub(r"</?(p|div|section|article|tr|br|details)[^>]*>", "\n", body, flags=re.I)
        body = re.sub(r"<[^>]+>", " ", body)
        body = _unescape(body)
        lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in body.splitlines()]
        clean = "\n".join(ln for ln in lines if ln)
        parts = [f"# {title}"]
        if desc:
            parts.append(f"> {desc}")
        if clean:
            parts.append(clean)
        parts.append(f"Canonical: {canonical_url}")
        return "\n\n".join(parts) + "\n"

    md_count = 0
    for u in urls:
        if u == "/":
            src_html = OUT / "index.html"
            dst_md = OUT / "index.md"
        elif u.endswith("/"):
            src_html = OUT / u.lstrip("/") / "index.html"
            dst_md = OUT / (u.strip("/") + ".md")
        else:
            continue
        if src_html.is_file():
            dst_md.parent.mkdir(parents=True, exist_ok=True)
            dst_md.write_text(html_to_md(src_html.read_text(encoding="utf-8", errors="ignore"), f"{BASE}{u}"), encoding="utf-8")
            md_count += 1
    print(f"generated {md_count} markdown pages + rss.xml + en/rss.xml + llms-full.txt")

    (OUT / "_headers").write_text("""/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: interest-cohort=()
  Content-Security-Policy-Report-Only: default-src 'self'; img-src 'self' data: https:; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; connect-src 'self' https://www.google-analytics.com https://region1.google-analytics.com https://pay.flipic.app; frame-ancestors 'self'
/shots/*
  Cache-Control: public, max-age=2592000, immutable
/media/*
  Cache-Control: public, max-age=2592000, immutable
/site.css
  Cache-Control: public, max-age=31536000, immutable
/site.js
  Cache-Control: public, max-age=31536000, immutable
/version.json
  Cache-Control: public, max-age=300
  Access-Control-Allow-Origin: *
/download/*
  Cache-Control: public, max-age=300
  Content-Type: application/x-apple-diskimage
""")
    # 旧的 GitHub Pages 路径结构（/macphoto/...）和常用短地址
    (OUT / "_redirects").write_text("""/download /download/Flipic.dmg 302
/dmg /download/Flipic.dmg 302
/download/PixDeck.dmg /download/Flipic.dmg 301
/macphoto/ / 301
/macphoto/en/ /en/ 301
/macphoto/download/* /download/:splat 301
/feed.xml /rss.xml 301
/atom.xml /rss.xml 301
/en/feed.xml /en/rss.xml 301
/zh / 301
/zh/ / 301
/jp /ja/ 301
/jp/ /ja/ 301
/zh-tw /zh-hant/ 301
/zh-tw/ /zh-hant/ 301
/zh-hk /zh-hant/ 301
/zh-hk/ /zh-hant/ 301
/kr /ko/ 301
/kr/ /ko/ 301
""")
    all_homes_404 = " · ".join(f'<a href="{LOCALE_META[c]["home"]}" hreflang="{LOCALE_META[c]["bcp47"]}">{LOCALE_META[c]["label"]}</a>' for c in LOCALE_ORDER)
    (OUT / "404.html").write_text(head("en", "/404", "Page Not Found | Flipic Lens", "This page does not exist.", []).replace(
        '<link rel="canonical" href="https://flipic.app/404">\n', '<meta name="robots" content="noindex">\n')
        + header("en", "/en/") + '<main id="main" class="narrow article"><h1>404 · Page Not Found / 页面不存在</h1><p class="prose">'
        f'Choose your language to return to Flipic Lens: {all_homes_404}.</p></main>\n' + footer("en"))
    print("built", len(urls), "pages ->", OUT)


if __name__ == "__main__":
    main()
