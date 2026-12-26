"""Multi-image feature guide pages across all 14 locales (/<lang>/features/)."""
import html

# Stable gallery definitions per module: (img_zh, img_en, w, h, kind)
MODULE_GALLERIES = {
    "viewing": [
        ("filmstrip.webp", "filmstrip.webp", 1440, 900, "wide"),
        ("format-badges.webp", "format-badges-en.webp", 1440, 900, "wide"),
    ],
    "inspection": [
        ("zoom.webp", "zoom.webp", 1440, 900, "wide"),
        ("inspect-suite.webp", "inspect-suite-en.webp", 1440, 900, "wide"),
    ],
    "collage": [
        ("collage-poster-shapes.webp", "collage-poster-shapes.webp", 1600, 992, "wide"),
        ("collage-poster-mask.webp", "collage-poster-mask.webp", 1600, 992, "wide"),
        ("collage-poster-text.webp", "collage-poster-text.webp", 1600, 992, "wide"),
        ("collage-tray-left.webp", "collage-tray-left.webp", 1600, 997, "wide"),
        ("collage-poster-template.webp", "collage-poster-template.webp", 1080, 1440, "portrait"),
        ("collage-poster-export.webp", "collage-poster-export.webp", 1080, 1440, "portrait"),
    ],
    "exif": [
        ("exif.webp", "exif.webp", 1440, 900, "wide"),
        ("pro-exif.webp", "pro-exif-en.webp", 1440, 900, "wide"),
        ("copyright-proof.webp", "copyright-proof-en.webp", 1440, 900, "wide"),
    ],
    "culling": [
        ("settings.webp", "settings-en.webp", 1440, 900, "wide"),
        ("cleanup.webp", "cleanup-en.webp", 1440, 900, "wide"),
        ("pro-workbench.webp", "pro-workbench-en.webp", 1440, 900, "wide"),
        ("pro-compare.webp", "pro-compare-en.webp", 1440, 900, "wide"),
        ("pro-eyes-zoom.webp", "pro-eyes-zoom.webp", 1440, 900, "wide"),
    ],
    "batch": [
        ("pro-text.webp", "pro-text-en.webp", 1440, 900, "wide"),
        ("pro-search.webp", "pro-search-en.webp", 1440, 900, "wide"),
        ("convert.webp", "convert.webp", 1440, 900, "wide"),
    ],
    "output": [
        ("exif-frame.webp", "exif-frame-en.webp", 1440, 900, "wide"),
        ("film.webp", "film-en.webp", 1440, 900, "wide"),
        ("wm-editor.webp", "wm-editor-en.webp", 1440, 900, "wide"),
        ("multi-print.webp", "multi-print-en.webp", 1440, 900, "wide"),
    ],
}

# Related guide slugs (using English canonical paths so ALT_MAP resolves each locale automatically)
MODULE_GUIDE_KEYS = {
    "viewing": [
        "/en/guides/mac-preview-next-image/",
        "/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
        "/en/guides/fast-photo-viewer-external-hard-drive-mac/",
    ],
    "inspection": [
        "/en/guides/check-focus-histogram-zebra-mac/",
        "/en/guides/view-raw-files-mac/",
    ],
    "collage": [
        "/en/guides/mac-photo-collage-maker-grid-freeform/",
        "/en/guides/combine-photos-side-by-side-vertical-mac/",
    ],
    "exif": [
        "/en/guides/view-exif-data-photo-info-mac/",
        "/en/guides/check-shutter-count-serial-copyright-proof-mac/",
        "/en/guides/read-iptc-caption-mac/",
    ],
    "culling": [
        "/en/guides/cull-photos-on-mac/",
        "/en/guides/match-client-photo-list-mac/",
        "/en/pro/",
    ],
    "batch": [
        "/en/guides/copy-text-from-image-mac-offline/",
        "/en/guides/fix-wrong-image-extension-mac/",
        "/en/guides/exif-batch-rename-photos-mac/",
        "/en/guides/batch-convert-heic-to-jpg-mac/",
    ],
    "output": [
        "/en/guides/exif-photo-frame-mac/",
        "/en/guides/cube-lut-preview-photos-mac/",
        "/en/guides/print-multiple-photos-one-page-contact-sheet-mac/",
    ],
}


def _esc(s):
    return html.escape(s, quote=True)


MODULES = {
    "zh": {
        "title": "Flipic Lens 功能说明｜看图、拼图、EXIF、挑片与打印",
        "desc": "Flipic Lens 各项功能的详细说明与实机截图：方向键翻看文件夹、单图焦点与过曝检查、拼图与海报排版、EXIF 器材信息与版权证明、挑片清理、离线识字与批量打印。",
        "crumb": "功能说明",
        "eyebrow": "Flipic Lens 功能说明",
        "h1": "打开即用，<br>把每项功能讲清楚",
        "lede": "Flipic Lens 最初是为了解决 Mac 上双击图片翻不了下一张的问题，后来陆续补齐了验焦、拼图排版、查看器材 EXIF、挑片清理、识字和打印。下面按日常用法把各项功能拆开写清楚，也标明了哪些免费、哪些属于 Pro。",
        "cta_title": "看图、验焦、常规拼图、识字、参数相框与打印都免费",
        "home_cta_lead": "<strong>想看看软件里还有哪些功能？</strong> 这里按用法逐项配了实机截图和快捷键说明。",
        "home_cta_btn": "查看全部功能说明",
        "modules": [
            {
                "id": "viewing",
                "badge": "免费",
                "title": "翻图、缩略图栏与格式",
                "what": "双击文件夹里任意一张图，就能用方向键把整个文件夹翻完，不用导入图库，也不挑格式。",
                "points": [
                    ("双击打开，直接翻遍整文件夹", "按 <kbd>←</kbd> <kbd>→</kbd> 连续切换，后面的照片会提前在后台解好。外接机械硬盘或 ExFAT 卡上的预览会自动缓存到 Mac 内置 SSD，再次打开接近本地速度。"),
                    ("缩略图栏可放底部、左侧或右侧", "在「设置 › 缩略图」里可以把胶片条停靠到底部、左侧或右侧。放到左右侧竖排时，<kbd>↑</kbd> <kbd>↓</kbd> 自动切换上一张和下一张，不挡画面主体。"),
                    ("两种缩放方式，支持 46+ 格式", "滚轮或捏合围着鼠标放大；按住 <kbd>⌥ Option</kbd> + 左键拖动则以图片中心平滑缩放。内置支持 JPG、PNG、HEIC、WebP、AVIF、JXL、PSD、ICO、ICNS、EXR、TGA、GIF 动图、实况照片和 26 种相机 RAW，访达里自带 18 套分色图标。"),
                ],
                "captions": [
                    "打开单图即可浏览整个文件夹，支持底部或左右侧缩略图栏和右上角 ⇅ 排序",
                    "支持 46+ 常见与小众格式及 26 种相机 RAW，开启角标后格式一目了然",
                ],
                "link_labels": [
                    "Mac 双击图片怎么翻下一张",
                    "支持的 46+ 格式与访达图标",
                    "外接硬盘看图怎么提速",
                ],
            },
            {
                "id": "inspection",
                "badge": "免费",
                "title": "查焦点、看曝光和并排对比",
                "what": "挑片时不用切去 Lightroom，在看图窗口里就能检查合焦、过曝死黑和相机原始对焦点。",
                "points": [
                    ("按住 0 在鼠标处看 100% 细节", "鼠标指到眼睛或主体上按住 <kbd>0</kbd>，画面以指针为中心跳到 100%，松手回到整张，验焦不用来回滚轮。"),
                    ("直方图、斑马纹、峰值和对焦框", "按 <kbd>H</kbd> 看实时 RGB 直方图和死黑/过曝占比；<kbd>J</kbd> 用红蓝斜纹标出过曝与暗部；<kbd>K</kbd> 标出清晰合焦边缘；<kbd>A</kbd> 叠出相机拍摄时的原始对焦框。这四项全部免费。"),
                    ("两张或四张并排比细节", "连拍里拿不准留哪张，按 <kbd>C</kbd> 两张并排、<kbd>⇧C</kbd> 四张同屏，放大和拖动四张一起走，方便对着同一个位置比清晰度。"),
                ],
                "captions": [
                    "鼠标移到主体上按住 0 键，立刻以当前位置为中心放大到 100%",
                    "单图质检：H 直方图、J 过曝/暗部警示、K 焦点峰值、A 相机原始对焦框",
                ],
                "link_labels": [
                    "挑片查对焦与过曝",
                    "Mac 直接看 26 种相机 RAW",
                ],
            },
            {
                "id": "collage",
                "badge": "网格与长图免费 · 自由画布 Pro",
                "title": "拼图与海报排版",
                "what": "从日常九宫格、长图拼接，到带底图、矢量形状、异形相框和排字的海报相册，都能在拼图工作台里做完，还能存成模板反复套用。",
                "points": [
                    ("网格、长图和底图自由拼", "常规网格和横竖长图永久免费。Pro 的自由画布支持纸纹、纯色、渐变和本地底图，框选几张即可局部排成 2×2 或 3×3，不动旁边内容。照片盒可切到左侧竖排并拖宽（108–360pt），缩略图跟着放大。"),
                    ("矢量形状，拖图进去就变成异形相框", "内置矩形、椭圆、拱门、胶囊、菱形、六边形、星形、直线和空心细线框。可以调透明度、填充、虚线和描边做装饰；把照片拖进任意闭合形状，照片就按这个形状裁剪，原来的框内构图、框外缩放和描边都能继续调。"),
                    ("海报排版文字和常用字组", "文字支持分段样式、粗斜体/下划线/全大写、字距、行距、横竖排、弧形弯曲、字形投影、描边和半透明底框。自带「杂志标题」「日期角标」「相机参数条（自动读当前照片 EXIF）」「拱形抬头」四组起点，放上去双击就能改字。"),
                    ("整页存为模板，下次换照片直接用", "做好的版式可以存进「我的模板」，也能导出成 <code>.flipiclayout</code> 文件发给别人。底图、空心框、装饰形状和文字会原样留着，拱门或圆形照片变成带编号的虚线框，下次选一批新照片点「按顺序填入」即可。"),
                ],
                "captions": [
                    "自由画布左侧的形状工具与字组起点，右侧可直接调透明度、填充、描边和虚线",
                    "把照片拖进拱门或圆形形状里自动裁剪，右侧随时切换相框形状或调框外缩放",
                    "文字编辑器支持粗斜体、全大写、行距、字形投影、描边和半透明底框",
                    "照片盒切到左侧竖排后可拖动右边缘加宽，选图看细节更直观",
                    "存为模板或导出 .flipiclayout 后，装饰框与文字保留，异形照片自动变成编号虚线框",
                    "实际导出的海报成品，与画布里看到的排版、字形和描边完全一致",
                ],
                "link_labels": [
                    "Mac 拼图工作台用法",
                    "多张照片拼长图",
                ],
            },
            {
                "id": "exif",
                "badge": "基础信息免费 · 专业版 Pro",
                "title": "照片信息、专业 EXIF 与版权证明",
                "what": "日常看快门、光圈、镜头和拍摄地点按 I 就出来；需要查机身序列号、快门次数或留一份原创举证单时，按 ⌘I 打开专业面板。",
                "points": [
                    ("按 I 查看常用参数和地点（免费）", "优先排相机、镜头、快门、光圈、ISO、焦距、拍摄时间、色域和 IPTC 图说（macOS 15+ 可离线翻译）。国内拍摄的 GPS 坐标会自动纠偏，地图点了才加载。老系统读富士 GFX100 II 等新机型 RAF 也有兜底兼容。"),
                    ("按 ⌘I 搜索全部标签并自定义侧栏（Pro）", "支持搜索 60+ 项 EXIF 与厂商 MakerNotes 字段，直接显示尼康、索尼、佳能、富士的机身序列号、镜头序列号和快门次数。点图钉即可决定侧栏「常用」和「全部」里留哪些项。"),
                    ("离线生成原创版权证明（Pro）", "遇到盗图申诉时，不用把原片传到网上：在本机汇总机身/镜头序列号、快门次数、同机身相邻连拍未公开底片和原图 SHA-256 哈希，直接导出 PDF 或 PNG。"),
                ],
                "captions": [
                    "免费 I 键侧栏：先看相机与拍摄参数，下方附 IPTC 图说和按需加载的地图",
                    "Pro ⌘I 专业 EXIF：查机身/镜头序列号与快门次数，用图钉自定侧栏显示项",
                    "本机离线导出的「原创作品权属与元数据证明」，附硬件指纹与 SHA-256",
                ],
                "link_labels": [
                    "Mac 查看照片 EXIF 信息",
                    "查快门次数与原创版权举证",
                    "查看与翻译照片 IPTC 图说",
                ],
            },
            {
                "id": "culling",
                "badge": "打星与清理免费 · 工作台 Pro",
                "title": "打星、清理模式和工作台",
                "what": "一场活动或婚礼拍下来几百上千张，先把废片删掉、好片标星，再把留下的导入 Lightroom，省得图库越积越慢。",
                "points": [
                    ("1–5 星和颜色标签，Lightroom 直接认（免费）", "按 <kbd>1</kbd>–<kbd>5</kbd> 打星、<kbd>6</kbd>–<kbd>9</kbd> 打颜色标签，写标准 XMP（JPEG/HEIC 无损写入，RAW 写同名 .xmp），Lightroom、Bridge 和 Capture One 都能直接读。删图和 90° 无损旋转时同名 RAW 和 JPG 同步走。"),
                    ("离线清理模式找闭眼和糊片（⇧⌘K，免费）", "在本机扫描整个文件夹，把相似连拍、重复文件、闭眼和拍糊的照片分好组并标出最清晰的一张。确认后才移进废纸篓，删错了 <kbd>⌘Z</kbd> 就能撤回。"),
                    ("Pro 多项目工作台与放大到眼睛（⌥⌘B）", "提供宫格、宫格+大图、胶片条、单张和 2–9 张同屏对比五种视图。按 <kbd>E</kbd> 直接放大到人眼查合焦，也能把客户发来的选片编号清单整段粘贴进去自动匹配原图。"),
                ],
                "captions": [
                    "星级和颜色标签按标准 XMP 保存，所有快捷键都可以在设置里改",
                    "免费离线清理模式（⇧⌘K）：相似连拍、重复文件、闭眼和糊片自动归组",
                    "Pro 工作台（⌥⌘B）：按项目整理文件夹，五种视图切换，右侧可随时展开照片信息",
                    "Pro 2–9 张多图同屏对比，同步缩放和平移，方便在连拍里二选一",
                    "Pro 放大到眼睛（E 键）：直接跳到人物眼部查看是否拍实",
                ],
                "link_labels": [
                    "几百张活动照片怎么挑片",
                    "按客户文件名清单批量选图",
                    "了解 Flipic Lens Pro",
                ],
            },
            {
                "id": "batch",
                "badge": "识字、修复与改名免费 · 搜图 Pro",
                "title": "复制图里的文字、搜图和批处理",
                "what": "平时看截图抄文字、整理网页存下来打不开的假 JPG、按拍摄日期批量改名或把整文件夹 HEIC 转成 JPG，不用再单独找小工具。",
                "points": [
                    ("打开照片就能拖选复制文字（免费，离线）", "图片一打开就开始在本机识别文字，直接拖选复制或右键复制整张。在设置里可选装约 13 MB 的识别模型，截图和表格更准，表格粘进 Numbers 或 Excel 会保留行列。"),
                    ("发现并修复写错的图片后缀（免费）", "不少网页或 AI 工具会把 PNG、WebP 存成 .jpg，导致访达不显缩略图或 PS 报错。Flipic Lens 打开即提示真实格式，支持整文件夹无损改回正确后缀或转标准 JPEG。"),
                    ("EXIF 改名、批量转格式和本机搜图", "支持按 <code>{date}_{camera}_{focal}_{seq}</code> 模板改名（同步改 .xmp、实况 .MOV 和大疆/索尼视频伴随文件）；批量转 JPG/PNG/HEIC 时可限长边、限 MB 并抹掉定位或序列号。Pro 还支持离线用自然语言找本地照片。"),
                ],
                "captions": [
                    "打开图片直接选字复制，安装本地模型后表格粘贴进 Excel 保留单元格",
                    "Pro 本机离线搜图：用日常词句在本地文件夹里找照片，图片不上传",
                    "批量转换格式与压缩：支持 HEIC/RAW 转 JPG、限制像素和文件大小",
                ],
                "link_labels": [
                    "离线复制图片里的文字与表格",
                    "修复 PNG/WebP 写成 .jpg 的报错",
                    "按 EXIF 拍摄信息批量重命名",
                    "整文件夹 HEIC 批量转 JPG",
                ],
            },
            {
                "id": "output",
                "badge": "相框、水印与打印免费 · 8 款胶片与 LUT Pro",
                "title": "参数相框、胶片、水印和打印",
                "what": "发图前想加白边参数、套胶片色、打样片水印，或者把几十张照片排成联系表打印存 PDF，都在导出和打印里一次做好，原图不会动。",
                "points": [
                    ("自动排版相机参数的白边相框（⇧B，免费）", "勾选「拍摄参数」后，在底边排好相机、镜头、焦距、光圈、快门、ISO 和日期；可选原比例、4:5、1:1、16:9 以及白、黑或模糊背景，单张另存和批量导出都能套。"),
                    ("十款胶片滤镜和自定义 .cube 3D LUT（⇧F）", "「暖调人像」和「经典黑白」免费，其余八款和导入自定义 .cube LUT 属于 Pro。强度、颗粒、光晕都能调，翻到下一张效果跟着走，按住 <kbd>\\</kbd> 看原片。"),
                    ("平铺水印和多图排版打印（⌘P，免费）", "支持文字或 Logo 水印，可斜铺或放九宫格，文字里带 <code>{index}</code> 自动编号方便客户选片。选中多张按 <kbd>⌘P</kbd> 可设每页 1 到 16 张、边距和文件名，直接打印或另存 PDF。"),
                ],
                "captions": [
                    "免费 EXIF 参数相框（⇧B）：底边自动排版相机型号、镜头与曝光参数",
                    "胶片与 .cube 3D LUT 面板（⇧F）：实时预览强度、颗粒和光晕",
                    "免费导出水印：支持文字或图片 Logo、平铺、九宫格和自动序号",
                    "免费批量打印（⌘P）：一页排 1 到 16 张，支持边距、文件名与另存 PDF",
                ],
                "link_labels": [
                    "给照片加 EXIF 拍摄参数白边",
                    "在 Mac 上预览与套用 .cube LUT",
                    "批量打印多张照片或存 PDF 联系表",
                ],
            },
        ],
    },
    "en": {
        "title": "Flipic Lens Features | Mac Photo Viewer, Collage, EXIF, Culling & Print",
        "desc": "What Flipic Lens does on Mac, with real screenshots: arrow-key folder browsing, free focus and clipping overlays, Collage Studio with vector shapes and templates, EXIF and copyright proof, culling, offline OCR and batch printing.",
        "crumb": "Features",
        "eyebrow": "Flipic Lens Features",
        "h1": "What it does,<br>and how it works",
        "lede": "Flipic Lens started as a fix for macOS Preview not stepping to the next photo in a folder. Over time it grew into focus checks, collage and poster layout, EXIF and copyright proof, culling, offline OCR and printing. Here is each part with real screenshots and clear free vs. Pro notes.",
        "cta_title": "Viewing, focus overlays, grids, OCR, EXIF frames and printing are free",
        "home_cta_lead": "<strong>Want a closer look at every tool?</strong> Browse the full feature walkthrough with screenshots and shortcuts.",
        "home_cta_btn": "See all features",
        "modules": [
            {
                "id": "viewing",
                "badge": "Free",
                "title": "Browsing, filmstrip & formats",
                "what": "Double-click one image in Finder and arrow through the entire folder—no catalog import and no format surprises.",
                "points": [
                    ("Open one file, browse the whole folder", "Press <kbd>←</kbd> <kbd>→</kbd> to move through everything in the directory while upcoming frames decode in the background. Previews from ExFAT cards and external HDDs cache to your Mac’s internal SSD so reopening feels local."),
                    ("Dock the filmstrip on the bottom, left or right", "Place the thumbnail strip wherever it fits your screen in Settings › Thumbnails. When docked vertically on the left or right, <kbd>↑</kbd> and <kbd>↓</kbd> step through photos too."),
                    ("Smooth zooming & 46+ formats", "Scroll or pinch to zoom under the pointer, or hold <kbd>⌥ Option</kbd> and drag to zoom smoothly around the image center. Opens JPG, PNG, HEIC, WebP, AVIF, JXL, PSD, ICO, ICNS, EXR, TGA, animated GIF, Live Photos and 26 camera RAW formats with 18 Finder icons."),
                ],
                "captions": [
                    "Open a single photo to browse the whole folder, with bottom or vertical side filmstrips and quick ⇅ sorting",
                    "46+ image formats and 26 camera RAWs, with optional format badges and 18 color-coded Finder icons",
                ],
                "link_labels": [
                    "Arrow to the next photo on Mac",
                    "46+ formats & Finder file icons",
                    "Speed up photos on external drives",
                ],
            },
            {
                "id": "inspection",
                "badge": "Free",
                "title": "Focus check, exposure & side-by-side compare",
                "what": "Check sharpness, blown highlights, crushed shadows and camera AF points right in the viewer—without opening Lightroom.",
                "points": [
                    ("Hold 0 for a 100% loupe under the pointer", "Move the cursor over an eye or fine detail and hold <kbd>0</kbd> to jump straight to 100%; release to return to fit."),
                    ("Histogram, zebras, focus peaking & AF box", "Press <kbd>H</kbd> for live RGB histograms, <kbd>J</kbd> for red/blue clipping zebras, <kbd>K</kbd> for focus peaking, and <kbd>A</kbd> for the camera’s original AF point (EXIF SubjectArea, XMP MWG-RS and Sony/Fujifilm MakerNotes). All four are free."),
                    ("2-up and 4-up synchronized compare", "Press <kbd>C</kbd> for two photos side by side or <kbd>⇧C</kbd> for four. Zoom and pan move together so you can compare sharp eyes across bursts."),
                ],
                "captions": [
                    "Hold 0 over any detail to check 100% sharpness instantly, then release to fit",
                    "Free inspection overlays: live histogram (H), clipping zebras (J), focus peaking (K) and AF box (A)",
                ],
                "link_labels": [
                    "Check focus, histograms & zebras",
                    "View 26 camera RAW formats on Mac",
                ],
            },
            {
                "id": "collage",
                "badge": "Grids & strips free · Freeform Pro",
                "title": "Collage & poster layout",
                "what": "Go from quick grids and stitched strips to magazine posters with vector shapes, photo masks, custom typography and reusable templates.",
                "points": [
                    ("Grids, strips & freeform canvas", "Standard grids and horizontal/vertical strips are free. On the Pro Freeform canvas, pick paper, solid, gradient or custom image backdrops and arrange any selection into a local 2×2 or 3×3 grid without moving the rest. Dock the Photo Box on the left and drag its edge wider (108–360 pt) for larger thumbnails."),
                    ("Vector shapes that double as photo masks", "Add rectangles, ellipses, arches, capsules, diamonds, hexagons, stars, lines and hollow outline frames. Style opacity, fill, stroke and dashes for decoration—or drop a photo into any closed shape to clip it cleanly while keeping crop, frame zoom and borders editable."),
                    ("Poster typography & starter presets", "Style text with rich runs, bold/italic/underline/uppercase toggles, tracking, line height, vertical CJK or curved arc paths, glyph shadows, outlines and rounded pill backdrops. Includes four starter presets—including an EXIF pill that reads camera settings straight from your photo."),
                    ("Save as reusable .flipiclayout templates", "Save any layout to My Templates or export a single <code>.flipiclayout</code> file. Backgrounds, decorative shapes and text stay intact, while arch or circle photos become numbered placeholders ready for Fill in Order."),
                ],
                "captions": [
                    "Shape tools and poster text presets on the left; opacity, fill, stroke and dash controls on the right",
                    "Drop a photo into an Arch or Circle shape to mask it, or switch frame shapes and frame zoom on existing photos",
                    "Text editor with B/I/U/Uppercase toggles, line height, glyph shadow, outline and rounded backdrops",
                    "Dock the Photo Box vertically on the left and drag its edge wider to see thumbnails clearly",
                    "Saved as a .flipiclayout template: decorative frames and text remain while masked photos turn into numbered placeholders",
                    "Exported poster matching the canvas layout, vector shapes and typography 1:1",
                ],
                "link_labels": [
                    "Collage Studio walkthrough",
                    "Combine photos into a long strip",
                ],
            },
            {
                "id": "exif",
                "badge": "Core info free · Pro EXIF & proof",
                "title": "Photo info, Pro EXIF & copyright proof",
                "what": "Press I for everyday camera settings and captions, or ⌘I in Pro to inspect hardware serials, shutter count and export an offline authorship proof.",
                "points": [
                    ("Camera-first Photo Info (I, free)", "Shows camera, lens, shutter, aperture, ISO, focal length, date, color profile and IPTC captions (with on-device translation on macOS 15+), plus an on-demand map. Includes RAF embedded-JPEG fallback for newer Fujifilm bodies on older macOS."),
                    ("Searchable Pro EXIF & pinned sidebar (⌘I, Pro)", "Search 60+ EXIF and MakerNotes tags including Nikon, Sony, Canon and Fujifilm body/lens serial numbers and shutter counts. Pin or unpin fields to decide what shows in both Essentials and All."),
                    ("Offline copyright & metadata proof (Pro)", "Generate a clean PDF or PNG right on your Mac with hardware serials, shutter count, adjacent unpublished shots from the same body and SHA-256 hashes—nothing leaves your computer."),
                ],
                "captions": [
                    "Free I-key Photo Info panel with camera settings first, IPTC captions and an on-demand map",
                    "Pro EXIF (⌘I): search body/lens serial numbers and shutter counts, and pin fields to your sidebar",
                    "Offline authorship proof PDF combining hardware fingerprints, adjacent frames and SHA-256 hashes",
                ],
                "link_labels": [
                    "View EXIF & photo info on Mac",
                    "Check shutter count & prove authorship",
                    "Read & translate IPTC captions",
                ],
            },
            {
                "id": "culling",
                "badge": "Ratings & cleanup free · Workbench Pro",
                "title": "Ratings, Cleanup Mode & Workbench",
                "what": "Trim a shoot down to the keepers before importing into Lightroom—ratings, color labels and RAW+JPG pairs stay in sync.",
                "points": [
                    ("Lightroom-compatible stars & color labels (free)", "Rate 1–5 with number keys and tag colors with 6–9. Saved as standard XMP (losslessly in JPEG/HEIC, sidecar .xmp for RAW) so Lightroom, Bridge and Capture One read them directly. Deletes and 90° lossless rotations keep RAW+JPG pairs together."),
                    ("Offline Cleanup Mode (⇧⌘K, free)", "Scans the folder on your Mac to group bursts, exact duplicates, blinks and blurry shots, marking the sharpest frame in each group. Nothing moves to Trash until you confirm, and <kbd>⌘Z</kbd> undoes it."),
                    ("Pro 5-view Workbench & Eye Zoom (⌥⌘B)", "Switch between Grid, Grid+Loupe, Filmstrip, Single and 2–9 Multi-Compare. Press <kbd>E</kbd> to jump straight to portrait eyes, or paste a client’s filename list to select matching originals automatically."),
                ],
                "captions": [
                    "Standard XMP stars and color labels, with every shortcut customizable in Settings",
                    "Free offline Cleanup Mode (⇧⌘K) groups bursts, duplicates, closed eyes and blurry frames",
                    "Pro Workbench (⌥⌘B) with five views, project tabs, star filters and docked Photo Info",
                    "Pro 2–9 Multi-Compare with synchronized zoom and pan across candidate shots",
                    "Pro Eye Zoom (E) jumps directly to portrait eyes to verify focus",
                ],
                "link_labels": [
                    "Cull event & wedding photos faster",
                    "Match a client’s filename list",
                    "See everything in Pro",
                ],
            },
            {
                "id": "batch",
                "badge": "OCR, repair & rename free · Search Pro",
                "title": "Copy text, local search & batch tools",
                "what": "Pull text or tables out of screenshots, fix misnamed .jpg extensions, rename by EXIF or convert folders of HEIC files without extra utilities.",
                "points": [
                    ("Select text & tables straight off any image (free, offline)", "Recognition starts the moment an image opens—drag to copy or grab the whole page from the right-click menu. An optional ~13 MB local OCR model keeps table rows and columns when pasting into Excel or Numbers."),
                    ("Spot & fix wrong image extensions (free)", "PNG and WebP files saved as .jpg break Finder thumbnails and Photoshop. Flipic Lens flags the real format immediately and fixes a whole folder losslessly."),
                    ("EXIF rename, batch convert & local search", "Rename folders with <code>{date}_{camera}_{focal}_{seq}</code> (keeping .xmp, Live .MOV and camera/drone sidecars in sync), batch convert/resize with target MB caps and optional GPS/serial removal, or search local folders in plain language with Pro."),
                ],
                "captions": [
                    "Offline text selection right on the photo, with optional high-accuracy table OCR",
                    "Pro local search finds photos by plain-language descriptions without cloud uploads",
                    "Batch convert & resize folders with long-edge limits, MB caps and metadata privacy toggles",
                ],
                "link_labels": [
                    "Copy text & tables offline",
                    "Fix misnamed PNG/WebP .jpg files",
                    "Batch rename by EXIF metadata",
                    "Batch convert HEIC to JPG",
                ],
            },
            {
                "id": "output",
                "badge": "Frames, watermarks & print free · LUTs Pro",
                "title": "EXIF frames, film looks, watermarks & print",
                "what": "Finish photos for sharing, client proofs or paper contact sheets without ever altering the original files.",
                "points": [
                    ("EXIF photo frames (⇧B, free)", "Automatically sets camera, lens, focal length, aperture, shutter, ISO and date along clean white, black or blurred borders in original, 4:5, 1:1 or 16:9 ratios—for single saves or batch exports."),
                    ("10 film looks & custom .cube 3D LUTs (⇧F)", "Two film looks are free; Pro adds the other eight plus custom .cube 3D LUT imports. Adjust strength, grain and halation, keep the look active as you arrow through a folder, and hold <kbd>\\</kbd> to check the original."),
                    ("Watermarks & multi-up printing / PDF (⌘P, free)", "Add tiled or 9-position text/logo watermarks with <code>{index}</code> numbering for client selection. Press <kbd>⌘P</kbd> with multiple photos selected to lay out 1–16 per page and print or save a multi-page PDF contact sheet."),
                ],
                "captions": [
                    "Free EXIF Photo Frames (⇧B) with automatic camera, lens and exposure labels",
                    "Film Looks & .cube 3D LUT panel (⇧F) with strength, grain and halation sliders",
                    "Free watermark editor for text or logo overlays, tiled or 9-position, with {index} numbering",
                    "Free multi-photo print & PDF contact sheets (⌘P) supporting 1–16 photos per page",
                ],
                "link_labels": [
                    "Add EXIF camera borders on Mac",
                    "Preview & apply .cube 3D LUTs",
                    "Print multiple photos per page & PDF",
                ],
            },
        ],
    },
}


def load_all_feature_locales():
    """Load translated feature data for the 12 additional locales if present."""
    from pathlib import Path
    import importlib
    d = Path(__file__).resolve().parent / "locales" / "features_i18n"
    if not d.exists():
        return
    for p in sorted(d.glob("*.py")):
        if p.name.startswith("_"):
            continue
        mod = importlib.import_module(f"locales.features_i18n.{p.stem}")
        data = getattr(mod, "DATA", None)
        if isinstance(data, dict):
            MODULES.update(data)


def home_features_cta(lang):
    d = MODULES.get(lang) or MODULES["en"]
    return d["home_cta_lead"], d["home_cta_btn"]


def render_features_page(lang, *, path, head, header, footer, download_block, shot, crumbs_schema, app_schema, alt_map):
    data = MODULES.get(lang) or MODULES["en"]
    use_zh_img = lang in ("zh", "zh-hant")
    home_href = "/" if lang == "zh" else f"/{lang}/"
    schema = [
        crumbs_schema(lang, data["crumb"], path, parent_guides=False),
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": data["title"],
            "description": data["desc"],
            "url": f"https://flipic.app{path}",
            "about": {"@id": "https://flipic.app/#software"},
            "isPartOf": {"@id": "https://flipic.app/#website"},
        },
    ]
    out = head(lang, path, data["title"], data["desc"], schema) + header(lang, path)

    toc_links = "".join(
        f'<a class="feat-pill" href="#{m["id"]}">{_esc(m["title"])}</a>'
        for m in data["modules"]
    )

    sections = []
    for m in data["modules"]:
        mid = m["id"]
        points_html = "".join(
            f'<div class="feat-point"><h3>{_esc(h)}</h3><p>{b}</p></div>'
            for h, b in m["points"]
        )
        gal_spec = MODULE_GALLERIES[mid]
        cols_cls = "cols-3" if len(gal_spec) in (3, 6) else "cols-2"
        figs = []
        for (img_zh, img_en, w, h, kind), cap in zip(gal_spec, m["captions"]):
            img = img_zh if use_zh_img else img_en
            cls = "feat-fig portrait" if kind == "portrait" else "feat-fig"
            figs.append(f'<figure class="{cls}">{shot(img, cap, w, h)}<figcaption>{_esc(cap)}</figcaption></figure>')
        gallery_html = f'<div class="feat-gallery {cols_cls}">{"".join(figs)}</div>'

        links = []
        for en_key, label in zip(MODULE_GUIDE_KEYS[mid], m["link_labels"]):
            grp = alt_map.get(en_key) or {}
            href = grp.get(lang)
            if href:
                links.append(f'<a href="{href}">{_esc(label)} →</a>')
        links_html = f'<div class="feat-links">{"".join(links)}</div>' if links else ""

        sections.append(f"""<section class="wrap feat-module" id="{mid}">
  <div class="feat-head">
    <span class="feat-badge">{_esc(m['badge'])}</span>
    <h2>{_esc(m['title'])}</h2>
    <p class="feat-what">{_esc(m['what'])}</p>
  </div>
  <div class="feat-points">{points_html}</div>
  {gallery_html}
  {links_html}
</section>
""")

    out += f"""<main id="main" class="features-page">
<section class="wrap hero features-hero">
  <p class="crumbs"><a href="{home_href}">Flipic Lens</a> › {_esc(data['crumb'])}</p>
  <p class="eyebrow rise">{_esc(data['eyebrow'])}</p>
  <h1 class="rise">{data['h1']}</h1>
  <p class="lede rise">{_esc(data['lede'])}</p>
  <nav class="feat-toc" aria-label="{_esc(data['crumb'])}">{toc_links}</nav>
</section>
{"".join(sections)}
<section class="wrap end">
  <h2>{_esc(data['cta_title'])}</h2>
  {download_block(lang, brew=True)}
</section>
</main>
"""
    return out + footer(lang)
