"""Dedicated multi-image feature showcase pages (/features/ and /en/features/)."""
import html


def _esc(s):
    return html.escape(s, quote=True)


MODULES = {
    "zh": {
        "path": "/features/",
        "title": "功能全景详解｜Flipic Lens Mac 看图、拼图海报、EXIF 版权举证与挑片",
        "desc": "一页看懂 Flipic Lens 全部核心功能：方向键极速看图、免费 H/J/K/A 单图质检、拼图与海报工作台（矢量形状/异形相框/模板导出）、专业 EXIF 与原创版权证明、Pro 工作台挑片、离线识字、胶片 LUT 与批量打印。",
        "eyebrow": "完整产品说明书 · 7 大模块 · 25 张实机图",
        "h1": "每个功能是干嘛的，<br>一页图文看明白",
        "lede": "Flipic Lens 不只是替代 Mac 自带「预览」的方向键看图器，也内置了摄影质检、拼图与海报排版、专业 EXIF 版权举证、离线识字与批量打印。下面按实际工作流拆解每一项功能、适用场景与快捷操作，并标明了免费与 Pro 边界。",
        "cta_title": "装上就能直接用，核心看图、质检、拼图与打印永久免费",
        "modules": [
            {
                "id": "viewing",
                "badge": "免费",
                "title": "1. 极速看图、侧边缩略图栏与 46+ 格式",
                "what": "这个功能是干嘛的：解决 macOS 自带「预览」不能直接按方向键翻看整个文件夹的问题，同时原生支持主流与小众图片格式、动图和 26 种相机 RAW。",
                "points": [
                    ("双击一张，方向键翻遍整文件夹", "不用先导入图库，双击任意一张后用 <kbd>←</kbd> <kbd>→</kbd> 连续翻页；后台预读后续大图，4800 万像素照片或外接 ExFAT 机械硬盘（SSD 预览缓存加速）也能跟手不卡。"),
                    ("缩略图栏支持底部 / 左侧 / 右侧停靠", "在「设置 › 缩略图」可把胶片缩略图栏放到屏幕底部、左侧或右侧；切到左侧/右侧竖排时，方向键 <kbd>↑</kbd> <kbd>↓</kbd> 自动变翻页，滚动条贴合内侧边缘不挡大图。"),
                    ("Option + 拖动平滑缩放 & 46+ 格式图标", "滚轮/捏合围着鼠标缩放；按住 <kbd>⌥ Option</kbd> + 左键拖动则以画面中心点无级放大缩小。支持 JPG/PNG/HEIC/WebP/AVIF/JXL/PSD/ICO/ICNS/EXR/TGA、GIF 动图、实况照片与 26 种相机 RAW，访达自带 18 套彩色文件图标。"),
                ],
                "gallery": [
                    ("filmstrip.webp", 1440, 900, "wide", "双击单图即开整文件夹，支持底部或左右侧竖排缩略图栏与 ⇅ 快捷排序"),
                    ("format-badges.webp", 1440, 900, "wide", "覆盖 46+ 格式与 26 种相机 RAW，支持格式彩色角标与 18 套 Mac 访达彩色图标"),
                ],
                "links": [
                    ("/guides/mac-next-image/", "Mac 双击打开怎么直接看下一张 →"),
                    ("/guides/mac-view-psd-ico-icns-webp-avif-finder-icons/", "46+ 支持格式与访达图标清单 →"),
                    ("/guides/external-drive-slow-photos-mac/", "外接硬盘看图提速原理 →"),
                ],
            },
            {
                "id": "inspection",
                "badge": "免费",
                "title": "2. 单图焦点质检（H / J / K / A）与并排对比",
                "what": "这个功能是干嘛的：不用打开 Lightroom 或 Capture One，在看图瞬间就能检查焦点是否拍实、高光是否死白、暗部是否死黑，以及相机原始对焦点落在哪里。",
                "points": [
                    ("按住 0 在鼠标处瞬间放大到 100%", "把鼠标移到人物眼睛或主体细节上按住 <kbd>0</kbd>，立刻以鼠标为中心跳到 100% 像素级查看，松手回整图，挑片验焦零延迟。"),
                    ("免费四件套：直方图 / 斑马纹 / 焦点峰值 / 对焦框", "按 <kbd>H</kbd> 看实时 RGB 与亮度直方图（标出死黑与过曝占比）；按 <kbd>J</kbd> 开红蓝斑马纹标出过曝与死黑区域；按 <kbd>K</kbd> 叠加青绿焦点峰值一眼看出合焦面；按 <kbd>A</kbd> 显示机身原始对焦框（兼容索尼/富士 MakerNotes、EXIF SubjectArea 与 XMP MWG-RS）。"),
                    ("2 张 / 4 张并排同步对比", "连拍里分不清留哪张？按 <kbd>C</kbd> 两张并排、<kbd>⇧C</kbd> 四张同屏，放大和拖动四张同步联动，专门对着眼睛或边缘比清晰度。"),
                ],
                "gallery": [
                    ("zoom.webp", 1440, 900, "wide", "按住 0 键在鼠标位置瞬间 100% 放大验焦，松手立即恢复整图"),
                    ("inspect-suite.webp", 1440, 900, "wide", "免费单图质检四件套：H 直方图、J 过曝/暗部斑马纹、K 焦点峰值、A 相机对焦框"),
                ],
                "links": [
                    ("/guides/check-focus-histogram-zebra-mac/", "Mac 挑片查对焦与过曝实战指南 →"),
                    ("/guides/mac-view-raw/", "Mac 快速浏览 26 种相机 RAW 指南 →"),
                ],
            },
            {
                "id": "collage",
                "badge": "网格/长图免费 · 自由画布 Pro",
                "title": "3. 拼图与海报工作台（网格、长图、异形相框、海报文字与模板复用）",
                "what": "这个功能是干嘛的：一套参考 InDesign「框图分离」思路打造的 Mac 原生拼图与杂志海报排版工作台，涵盖常规宫格、横竖长图拼接、底图自由画布、8 种矢量形状、拖图变异形相框、海报排版文字和可分享复用的 .flipiclayout 模板。",
                "points": [
                    ("三种模式 + 左侧可拉宽照片盒", "「模板网格」和「长图拼接」永久免费；「底图自由拼」支持纸纹/纯色/渐变/本地底图库。照片盒支持「左侧竖排 / 放到底部」一键切换，切到左侧可拖右边缘自由拉宽（108–360pt），缩略图同步高清放大。"),
                    ("8 种矢量形状 + 拖入照片直接变异形相框", "内置矩形、椭圆、拱门、胶囊、菱形、六边形、星形、直线和空心细线框：既能调不透明度、填充色、虚线和描边当海报装饰，也能把任意照片直接拖进闭合形状自动裁剪成拱门/圆形相框，已有照片也能一键换形状或还原为空白形状。"),
                    ("海报级文字排版 + 4 套一键字组预设", "支持分段富文本、B/I/U/全大写、字距、行距、段间距、横排/竖排、弧形弯曲文字、字形投影、字形描边和半透明文字底框；内置「杂志标题」「日期角标」「相机参数条（自动读 EXIF 填入）」「拱形抬头」四套字组预设。"),
                    ("一键存为 .flipiclayout 模板（保留异形占位框）", "做好的海报可以存进「我的模板」或导出成单文件 .flipiclayout 分享给团队：底图、装饰形状、空心框、文字全部原样保留，拱门/圆形照片自动变成带编号的异形虚线占位框，下次换一组照片点「按顺序填入」一秒出图。"),
                ],
                "gallery": [
                    ("collage-poster-shapes.webp", 1600, 992, "wide", "自由拼左侧「形状与相框」「海报字组预设」与右侧形状检查器（透明度、填充、描边、虚线、圆角）"),
                    ("collage-poster-mask.webp", 1600, 992, "wide", "拖图入框变拱门/圆形异形相框，右侧支持一键切换相框形状、框内缩放与框外缩放"),
                    ("collage-poster-text.webp", 1600, 992, "wide", "海报文字编辑器：B/I/U/AA 样式、行距、字形投影与描边、半透明胶囊底框与自动 EXIF 参数条"),
                    ("collage-tray-left.webp", 1600, 997, "wide", "照片盒切到左侧竖排并自由拉宽，缩略图同步高清放大，方便大幅竖版海报选图拖放"),
                    ("collage-poster-template.webp", 1080, 1440, "portrait", "存为模板 / 导出 .flipiclayout：装饰框、底块与文字完整保留，异形照片自动变为编号虚线占位框"),
                    ("collage-poster-export.webp", 1080, 1440, "portrait", "1:1 矢量高清导出成品，支持多页画册、透明 PNG 拖出与成品盒二次嵌套复用"),
                ],
                "links": [
                    ("/guides/mac-photo-collage-grid-freeform/", "Mac 拼图工作台与自由排版完整教程 →"),
                    ("/guides/mac-merge-combine-photos-long-strip/", "Mac 拼长图与多图合并指南 →"),
                ],
            },
            {
                "id": "exif",
                "badge": "基础免费 · 专业版 Pro",
                "title": "4. EXIF 器材信息、自定义侧栏与原创版权举证",
                "what": "这个功能是干嘛的：既满足日常查看相机/镜头/快门/拍摄地点与 IPTC 图说，也为摄影师提供深度 MakerNotes 硬件指纹（机身序列号、镜头序列号、快门次数）和维权举证报告。",
                "points": [
                    ("按 I 查经典拍摄参数与国内不偏移地图（免费）", "优先展示相机、镜头、快门、光圈、ISO、焦距、拍摄时间、色域与 IPTC 标题/图说（macOS 15+ 支持离线翻译）；中国大陆照片自动做坐标纠偏，地图点按才加载。兼容旧版 macOS 读取富士 GFX100 II 等新机身 RAF 元数据。"),
                    ("按 ⌘I 搜全部 EXIF 与图钉自定义侧栏（Pro）", "一键搜索 60+ 项 EXIF / MakerNotes 字段，直接读取尼康、索尼、佳能、富士机身与镜头序列号和快门次数；点亮或取消图钉即可完全自定义侧栏「常用」与「全部」显示哪些字段。"),
                    ("一键离线生成「原创版权证明」（Pro）", "遇到盗图申诉时，无需上传原片：自动提取机身/镜头序列号、快门计数、同机身连续相邻未公开底片佐证以及原图 SHA-256 哈希指纹，本机离线导出 PDF / PNG 版权举证单。"),
                ],
                "gallery": [
                    ("exif.webp", 1440, 900, "wide", "免费 I 键信息侧栏：经典相机优先排版、IPTC 图说与自动纠偏的拍摄地点地图"),
                    ("pro-exif.webp", 1440, 900, "wide", "Pro ⌘I 专业 EXIF 面板：搜索全部标签、机身/镜头序列号与快门次数，图钉自定义侧栏"),
                    ("copyright-proof.webp", 1440, 900, "wide", "一键离线生成「原创作品权属与元数据证明」：硬件指纹 + 相邻底片佐证 + SHA-256"),
                ],
                "links": [
                    ("/guides/mac-view-exif-photo-info/", "Mac 查看照片 EXIF 与元数据完整指南 →"),
                    ("/guides/mac-check-shutter-count-exif-copyright-proof/", "Mac 查快门次数与盗图版权举证教程 →"),
                    ("/guides/read-iptc-caption-mac/", "Mac 查看与翻译照片 IPTC 图说 →"),
                ],
            },
            {
                "id": "culling",
                "badge": "打星清理免费 · 工作台 Pro",
                "title": "5. 挑片打星（Lightroom 互通）、Pro 五视图工作台与离线 AI 清理",
                "what": "这个功能是干嘛的：把动辄几百上千张的婚礼、活动和旅拍素材在导入 Lightroom 之前就快速筛完，挑出闭眼、模糊和重复连拍，星级与颜色标签无缝对接后期软件。",
                "points": [
                    ("1–5 星与 6–9 颜色标签，标准 XMP 互通（免费）", "JPEG/HEIC 无损写元数据不重压缩，RAW 写同名 .xmp，Lightroom / Bridge / Capture One 直接认；支持同名 RAW + JPG 同步删除和同步 90° 无损旋转。"),
                    ("离线连拍清理模式（⇧⌘K，免费）", "全程在 Mac 本机运行，不上传一张图：自动把相似连拍、完全重复文件、闭眼和失焦糊片分组并推荐最清晰的一张，删错 <kbd>⌘Z</kbd> 可撤回。"),
                    ("Pro 5 视图工作台 + 2–9 图对比 + 放大到眼睛（⌥⌘B）", "提供宫格、宫格+大图、胶片条（支持左/右/底停靠）、单张与 2–9 图同屏同步缩放对比；按 <kbd>E</kbd> 一键直达人物眼睛验焦，还支持「按客户文件名清单挑图」自动跨后缀匹配 RAW。"),
                ],
                "gallery": [
                    ("settings.webp", 1440, 900, "wide", "1–5 星与 6–9 颜色标签按标准 XMP 保存，快捷键全部可自定义"),
                    ("cleanup.webp", 1440, 900, "wide", "免费离线清理模式（⇧⌘K）：自动识别相似连拍、重复文件、闭眼与糊片并推荐最佳张"),
                    ("pro-workbench.webp", 1440, 900, "wide", "Pro 多项目工作台（⌥⌘B）：5 种视图、顶部星级筛选与右侧独立照片信息卡片"),
                    ("pro-compare.webp", 1440, 900, "wide", "Pro 2–9 图同屏对比：同步缩放与平移，一眼挑出最佳表情与构图"),
                    ("pro-eyes-zoom.webp", 1440, 900, "wide", "Pro 放大到眼睛（E 键）：自动定位人眼并放大核焦，连拍选人像效率翻倍"),
                ],
                "links": [
                    ("/guides/cull-event-photos/", "几百张活动/婚礼照片高效挑片流程 →"),
                    ("/guides/match-client-photo-list-mac/", "按客户发来的编号清单批量挑图 →"),
                    ("/pro/", "查看 Pro 工作台全部能力 →"),
                ],
            },
            {
                "id": "batch",
                "badge": "识字/修复/改名免费 · 搜图 Pro",
                "title": "6. 打开即复制图中文字、本机以文搜图与批量整理工具",
                "what": "这个功能是干嘛的：把看图时高频用到的「复制截图文字/表格」「翻找旧图」「修图前批量改名转格式」「修复网页下错后缀的假 JPG」全部集成在一个轻量工具里。",
                "points": [
                    ("打开即选字、复制表格（免费，离线）", "看图瞬间自动识别文字，鼠标直接拖选复制或右键「复制图中全部文字」；在设置里可选装约 13 MB 的本机高精度 OCR 模型，截图/文档/表格粘贴进 Excel / Numbers 自动保留单元格。"),
                    ("检测并一键修复错误图片后缀（免费）", "豆包、即梦或网页保存的 PNG / WebP 经常被标成 .jpg 导致访达无缩略图或 PS 打不开。打开即提示真实格式，支持整文件夹一键无损改回正确后缀或转标准 JPEG。"),
                    ("EXIF 模板批量重命名 & 批量转格式/压缩 & 本机搜图", "支持 <code>{date}_{camera}_{focal}_{seq}</code> 模板批量改名（同步改 .xmp / .MOV / .LRF / .SRT 伴随文件）；整文件夹批量 HEIC 转 JPG / 限长边像素 / 限体积 MB；Pro 还支持离线自然语言搜图（如输入「海边日落」「白猫」直接定位）。"),
                ],
                "gallery": [
                    ("pro-text.webp", 1440, 900, "wide", "打开照片即识别文字，支持直接拖选复制与离线高精度表格 OCR"),
                    ("pro-search.webp", 1440, 900, "wide", "Pro 本机离线以文搜图：用自然语言关键词在本地文件夹里秒找目标照片"),
                    ("convert.webp", 1440, 900, "wide", "批量转格式与尺寸压缩：支持 HEIC/RAW 转 JPG/PNG、限长边、限 MB 与抹除 GPS/序列号"),
                ],
                "links": [
                    ("/guides/mac-copy-text-from-image-ocr/", "Mac 离线提取图片文字与表格指南 →"),
                    ("/guides/fix-wrong-image-extension-mac/", "修复 PNG/WebP 假 JPG 后缀报错 →"),
                    ("/guides/exif-batch-rename-photos-mac/", "按 EXIF 拍摄时间与机身批量重命名 →"),
                    ("/guides/heic-to-jpg-mac/", "Mac 批量把 HEIC 转为 JPG →"),
                ],
            },
            {
                "id": "output",
                "badge": "相框/水印/打印免费 · 8款胶片与LUT Pro",
                "title": "7. EXIF 参数相框、胶片滤镜与 .cube LUT、水印及批量打印",
                "what": "这个功能是干嘛的：覆盖发社交媒体、给客户交付样片以及输出纸质联系表的「最后一公里」——不改原图，一键生成带质感边框、胶片色调、防盗水印或一页多图排版 PDF。",
                "points": [
                    ("一键加 EXIF 拍摄参数白边相框（⇧B，免费）", "自动在底边排版相机型号、镜头、焦距、光圈、快门、ISO 与日期，支持原比例、4:5、1:1、16:9 及白/黑/模糊背景，单张另存与批量导出均可叠加。"),
                    ("10 款胶片滤镜 + 自定义 .cube 3D LUT（⇧F）", "「暖调人像」「经典黑白」永久免费，其余 8 款胶片与导入索尼/富士/达芬奇 .cube 3D LUT 为 Pro 功能；支持强度、颗粒、光晕调节，翻片时实时套用预览，按住 <kbd>\\</kbd> 对比原图。"),
                    ("文字/Logo 水印 & 多图排版打印 / 导出 PDF（⌘P，免费）", "水印支持平铺与九宫格定位及 <code>{index}</code> 自动编号（方便客户按编号回复选片）；选中多张照片按 <kbd>⌘P</kbd> 可设每页 1/2/4/6/9/16 张、边距、文件名与裁切模式，直接打印或另存多页 PDF 联系表。"),
                ],
                "gallery": [
                    ("exif-frame.webp", 1440, 900, "wide", "免费 EXIF 参数相框（⇧B）：一键排版机身、镜头与曝光参数，适配小红书/朋友圈比例"),
                    ("film.webp", 1440, 900, "wide", "胶片滤镜与 .cube 3D LUT（⇧F）：实时调节强度、颗粒、光晕并一路翻页预览"),
                    ("wm-editor.webp", 1440, 900, "wide", "免费导出水印：支持文字/Logo、斜向平铺、九宫格定位与 {index} 选片自动编号"),
                    ("multi-print.webp", 1440, 900, "wide", "免费批量打印与 PDF 联系表（⌘P）：单页 1–16 张自由排版、边距与打印文件名"),
                ],
                "links": [
                    ("/guides/exif-photo-frame-mac/", "Mac 一键加 EXIF 相机参数相框 →"),
                    ("/guides/cube-lut-preview-photos-mac/", "Mac 预览与套用 .cube 3D LUT →"),
                    ("/guides/mac-batch-print-photos-contact-sheet-pdf/", "Mac 批量打印多图与 PDF 联系表 →"),
                ],
            },
        ],
    },
    "en": {
        "path": "/en/features/",
        "title": "All Features Explained | Flipic Lens for Mac (Viewer, Collage, EXIF, Culling)",
        "desc": "Visual guide to every Flipic Lens feature on Mac: instant arrow-key browsing, free H/J/K/A focus & exposure overlays, Collage & Poster Studio (vector shapes, photo masks, templates), Pro EXIF & copyright proof, Workbench culling, offline OCR, film/LUTs and batch printing.",
        "eyebrow": "Complete Visual Tour · 7 Modules · 25 Real Screenshots",
        "h1": "Every feature explained,<br>in plain English and screenshots",
        "lede": "Flipic Lens starts as a fast, free Mac photo viewer that fixes Preview’s arrow-key problem—then grows with you into focus inspection, poster & collage layout, Pro EXIF copyright proof, offline OCR and multi-up printing. Here is what each tool actually does, how to invoke it, and what is free vs Pro.",
        "cta_title": "Free core viewer, focus overlays, grids, OCR, EXIF frames and printing",
        "modules": [
            {
                "id": "viewing",
                "badge": "Free",
                "title": "1. Instant Arrow-Key Browsing, Side Filmstrips & 46+ Formats",
                "what": "What it does: Double-click any single image in Finder and press ← → to browse the entire folder—no library import, no lagging on external drives, and full support for 46+ image & camera RAW formats.",
                "points": [
                    ("Open one photo, browse the whole folder", "Preloads upcoming full-res frames in the background so 48 MP photos keep up when holding arrow keys. Previews from ExFAT cards and external HDDs cache automatically to your internal SSD for near-local speed."),
                    ("Bottom, Left, or Right filmstrip docking", "In Settings › Thumbnails, dock the filmstrip along the bottom, left, or right edge. Vertical side strips automatically switch <kbd>↑</kbd> / <kbd>↓</kbd> to previous/next navigation while keeping <kbd>←</kbd> / <kbd>→</kbd> working."),
                    ("Option+drag center zoom & 18 Finder file icons", "Scroll or pinch to zoom under the cursor, or hold <kbd>⌥ Option</kbd> and drag to smoothly zoom around the image center. Opens JPG, PNG, HEIC, WebP, AVIF, JXL, PSD, ICO, ICNS, EXR, TGA, animated GIF, Live Photos and 26 camera RAW formats with 18 color-coded Finder icons."),
                ],
                "gallery": [
                    ("filmstrip.webp", 1440, 900, "wide", "Browse entire folders with arrow keys, quick ⇅ sort, and bottom or vertical side filmstrips"),
                    ("format-badges-en.webp", 1440, 900, "wide", "46+ formats including PSD, ICO, ICNS, AVIF, WebP and 26 camera RAWs with color-coded badges"),
                ],
                "links": [
                    ("/en/guides/mac-preview-next-image/", "Why Mac Preview won’t arrow to the next image →"),
                    ("/en/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/", "Full list of 46+ formats & Finder icons →"),
                    ("/en/guides/fast-photo-viewer-external-hard-drive-mac/", "How external drive SSD caching works →"),
                ],
            },
            {
                "id": "inspection",
                "badge": "Free",
                "title": "2. Focus Check (H / J / K / A) & Side-by-Side Compare",
                "what": "What it does: Verify critical sharpness, highlight clipping, shadow crush and camera AF points directly inside the viewer—without launching a heavy RAW editor.",
                "points": [
                    ("Hold 0 for instant 100% loupe under the cursor", "Point at an eye or detail and hold <kbd>0</kbd> to jump straight to 100% pixel sharpness centered on the cursor; release to snap back to fit."),
                    ("Free 4-in-1 inspection suite (H / J / K / A)", "Press <kbd>H</kbd> for live RGB & luminance histograms, <kbd>J</kbd> for red highlight / blue shadow zebras, <kbd>K</kbd> for focus peaking, and <kbd>A</kbd> to overlay the camera’s original AF point (EXIF SubjectArea, XMP MWG-RS, Sony/Fujifilm MakerNotes)."),
                    ("Synchronized 2-up & 4-up comparison", "Press <kbd>C</kbd> for 2-up or <kbd>⇧C</kbd> for 4-up comparison with locked pan and zoom so you can compare sharp eyes across bursts."),
                ],
                "gallery": [
                    ("zoom.webp", 1440, 900, "wide", "Hold 0 to zoom straight to 100% at the cursor position for instant sharpness verification"),
                    ("inspect-suite-en.webp", 1440, 900, "wide", "Free technical overlays: live histogram (H), clipping zebras (J), focus peaking (K) and AF box (A)"),
                ],
                "links": [
                    ("/en/guides/check-focus-histogram-zebra-mac/", "Check focus, histograms & zebras on Mac →"),
                    ("/en/guides/view-raw-files-mac/", "View 26 camera RAW formats on Mac →"),
                ],
            },
            {
                "id": "collage",
                "badge": "Grids & Strips Free · Freeform Pro",
                "title": "3. Collage & Poster Studio (Shapes, Photo Masks, Typography & Reusable Templates)",
                "what": "What it does: An InDesign-inspired Mac collage and poster studio with separated frame/photo math—combining free grids & strips with a Pro Freeform canvas featuring vector shapes, drag-photo-into-shape masks, editorial typography and reusable .flipiclayout templates.",
                "points": [
                    ("3 layout modes + resizable vertical Photo Box", "Standard Grids and Horizontal/Vertical Strips are free. Freeform Canvas adds paper/solid/gradient/custom backdrops, local sub-grids, grouping (⌘G), and a Photo Box that docks bottom or left (drag right edge 108–360 pt to enlarge thumbnails)."),
                    ("8 vector shapes & drag-to-mask photo frames", "Add rectangles, ellipses, arches, capsules, diamonds, hexagons, stars, lines and hollow outline frames. Style opacity, fill, dashed borders and shadows—or drop any photo onto a closed shape to mask it into an Arch or Circle frame immediately."),
                    ("Poster-grade typography & 4 one-click presets", "Supports rich text runs, B/I/U/Uppercase toggles, tracking, line height, vertical CJK and curved arc text, glyph drop shadows, text outlines and translucent pill backdrops. Includes Magazine Header, Date Stamp, Auto-EXIF Info Pill and Curved Emblem presets."),
                    ("Export reusable .flipiclayout templates", "Save any layout to My Templates or export a single .flipiclayout file: backgrounds, decorative shapes and typography stay intact, while masked photos become numbered Arch/Circle dashed placeholders ready for 1-click Fill in Order."),
                ],
                "gallery": [
                    ("collage-poster-shapes.webp", 1600, 992, "wide", "Vector shapes & poster presets on the left, live shape inspector on the right (opacity, fill, stroke, dash, radius)"),
                    ("collage-poster-mask.webp", 1600, 992, "wide", "Drag a photo into an Arch or Ellipse shape to mask it; switch frame shapes or adjust inner/frame zoom anytime"),
                    ("collage-poster-text.webp", 1600, 992, "wide", "Upgraded poster text editor: B/I/U/AA quick styles, line height, glyph shadow/outline, and rounded pill backdrops"),
                    ("collage-tray-left.webp", 1600, 997, "wide", "Dock the Photo Box vertically on the left and drag its right edge wider for large, crisp thumbnails"),
                    ("collage-poster-template.webp", 1080, 1440, "portrait", "Save or export as .flipiclayout: decorative frames and text stay intact while Arch/Circle photos turn into numbered placeholders"),
                    ("collage-poster-export.webp", 1080, 1440, "portrait", "1:1 vector-crisp exported poster—also supports multi-page albums, transparent PNG drag-out and reusable Output Box groups"),
                ],
                "links": [
                    ("/en/guides/mac-photo-collage-maker-grid-freeform/", "Complete Mac Collage & Poster Studio guide →"),
                    ("/en/guides/combine-photos-side-by-side-vertical-mac/", "Stitch photos side by side or vertically →"),
                ],
            },
            {
                "id": "exif",
                "badge": "Core Info Free · Pro EXIF & Proof",
                "title": "4. EXIF & Gear Inspector, Custom Sidebar & Offline Copyright Proof",
                "what": "What it does: Read everyday shooting parameters and IPTC captions with one key (I), or unlock deep MakerNotes hardware fingerprints (body/lens serials, shutter count) and offline authorship proof PDFs (⌘I).",
                "points": [
                    ("Classic camera-first Photo Info (I, free)", "Shows camera, lens, shutter, aperture, ISO, focal length, date, color profile and IPTC captions (with on-device translation on macOS 15+) plus on-demand GPS map. Includes RAF embedded-JPEG fallback for newer Fujifilm bodies on older macOS."),
                    ("Searchable Pro EXIF & custom pinned sidebar (⌘I, Pro)", "Search 60+ EXIF and MakerNotes tags including Nikon, Sony, Canon and Fujifilm body/lens serial numbers and shutter counts. Pin or unpin fields to customize both Essentials and All views in the sidebar."),
                    ("1-click offline Copyright & Metadata Proof (Pro)", "Export a clean PDF/PNG proof sheet directly on your Mac combining body/lens serials, shutter count, adjacent unpublished shots from the same body and SHA-256 file hashes—no cloud uploads."),
                ],
                "gallery": [
                    ("exif.webp", 1440, 900, "wide", "Free I-key Photo Info panel with classic camera-first layout, IPTC captions and on-demand map"),
                    ("pro-exif-en.webp", 1440, 900, "wide", "Pro EXIF Inspector (⌘I): search hardware serials and shutter counts, pin fields to your sidebar"),
                    ("copyright-proof-en.webp", 1440, 900, "wide", "Offline Original Work Ownership & Metadata Proof PDF with hardware fingerprints and SHA-256"),
                ],
                "links": [
                    ("/en/guides/view-exif-data-photo-info-mac/", "How to view EXIF & photo metadata on Mac →"),
                    ("/en/guides/check-shutter-count-serial-copyright-proof-mac/", "Check shutter count, serials & prove authorship →"),
                    ("/en/guides/read-iptc-caption-mac/", "Read & translate IPTC captions on Mac →"),
                ],
            },
            {
                "id": "culling",
                "badge": "Ratings & Cleanup Free · Workbench Pro",
                "title": "5. Lightroom XMP Culling, 5-View Pro Workbench & On-Device AI Cleanup",
                "what": "What it does: Cull hundreds or thousands of event and wedding photos before importing into Lightroom—grouping bursts, closed eyes and blurry shots completely offline.",
                "points": [
                    ("1–5★ ratings & 6–9 color labels synced via XMP (free)", "Writes standard XMP metadata (losslessly in JPEG/HEIC, sidecar .xmp for RAW) recognized by Lightroom, Bridge and Capture One. Deletes and 90° lossless rotations keep RAW+JPG pairs in sync."),
                    ("Offline Cleanup Mode (⇧⌘K, free)", "Scans your folder on-device to group burst sequences, exact duplicates, closed-eye portraits and blurry frames, recommending the sharpest pick—nothing moves to Trash until you confirm."),
                    ("Pro 5-view Workbench, 2–9 Compare & Eye Zoom (⌥⌘B)", "Switch between Grid, Grid+Loupe, Filmstrip (bottom/left/right), Single and 2–9 Multi-Compare. Press <kbd>E</kbd> to jump straight to faces/eyes, or match selections from a client’s filename list."),
                ],
                "gallery": [
                    ("settings-en.webp", 1440, 900, "wide", "Lightroom-compatible 1–5★ ratings, color labels and fully customizable keyboard shortcuts"),
                    ("cleanup-en.webp", 1440, 900, "wide", "Free on-device Cleanup Mode (⇧⌘K) groups bursts, duplicates, blinks and blurry shots"),
                    ("pro-workbench-en.webp", 1440, 900, "wide", "Pro 5-view Workbench (⌥⌘B) with project tabs, star filters and docked Photo Info"),
                    ("pro-compare-en.webp", 1440, 900, "wide", "Pro 2–9 Multi-Compare with synchronized zoom and pan across candidate shots"),
                    ("pro-eyes-zoom.webp", 1440, 900, "wide", "Pro Eye Zoom (E key) jumps straight to portrait eyes to verify critical focus"),
                ],
                "links": [
                    ("/en/guides/cull-photos-on-mac/", "Fast event & wedding photo culling workflow →"),
                    ("/en/guides/match-client-photo-list-mac/", "Match photos from a client’s filename list →"),
                    ("/en/pro/", "See everything in Flipic Lens Pro →"),
                ],
            },
            {
                "id": "batch",
                "badge": "OCR, Rename & Repair Free · Search Pro",
                "title": "6. Instant Offline OCR, Local AI Search & Batch File Tools",
                "what": "What it does: Copy text or tables directly off any photo or screenshot, search local folders in plain language, fix misnamed .jpg extensions, batch rename by EXIF, and convert/compress whole folders.",
                "points": [
                    ("Drag-select text & tables straight off any image (free, offline)", "Text recognition starts the moment a photo opens—select and copy immediately, or right-click to copy the whole page. An optional ~13 MB on-device OCR model preserves table cells when pasting into Excel or Numbers."),
                    ("Detect & fix wrong image extensions (free)", "PNG and WebP files saved from web/AI tools with a fake .jpg extension break Finder thumbnails and Photoshop. Flipic Lens flags mismatches immediately and repairs entire folders losslessly."),
                    ("EXIF batch rename, HEIC-to-JPG conversion & local search", "Rename batches with <code>{date}_{camera}_{focal}_{seq}</code> (syncing .xmp, Live .MOV and drone/camera sidecars); batch convert/resize with target MB limits and optional GPS/serial stripping; Pro adds offline natural-language photo search."),
                ],
                "gallery": [
                    ("pro-text-en.webp", 1440, 900, "wide", "Instant offline text recognition with optional high-accuracy table OCR"),
                    ("pro-search-en.webp", 1440, 900, "wide", "Pro on-device semantic search finds photos by plain-language descriptions without cloud uploads"),
                    ("convert.webp", 1440, 900, "wide", "Batch convert & compress folders to JPG/PNG/HEIC with long-edge, MB caps and privacy stripping"),
                ],
                "links": [
                    ("/en/guides/copy-text-from-image-mac-offline/", "Copy text & tables from images offline →"),
                    ("/en/guides/fix-wrong-image-extension-mac/", "Fix misnamed PNG/WebP .jpg files on Mac →"),
                    ("/en/guides/exif-batch-rename-photos-mac/", "Batch rename photos by EXIF metadata →"),
                    ("/en/guides/batch-convert-heic-to-jpg-mac/", "Batch convert HEIC to JPG on Mac →"),
                ],
            },
            {
                "id": "output",
                "badge": "Frames, Watermarks & Print Free · LUTs Pro",
                "title": "7. EXIF Photo Frames, Film & .cube LUTs, Watermarks & Batch Print",
                "what": "What it does: Handle every final delivery step without touching your originals—add gallery EXIF borders, preview film looks or .cube 3D LUTs, apply proofing watermarks, or print multi-up contact sheets.",
                "points": [
                    ("1-click EXIF Photo Frames (⇧B, free)", "Automatically typesets camera, lens, focal length, aperture, shutter, ISO and date on white, black or blurred borders in original, 4:5, 1:1 or 16:9 aspect ratios—works on single saves and batch exports."),
                    ("10 Film Looks & custom .cube 3D LUTs (⇧F)", "Two film looks are permanently free; Pro unlocks all 10 looks plus custom Sony, Fujifilm, DaVinci or Adobe .cube 3D LUT imports with intensity, grain and halation sliders and live arrow-key preview."),
                    ("Watermarks & multi-up printing / PDF contact sheets (⌘P, free)", "Stamp tiled or 9-position text/logo watermarks with <code>{index}</code> numbering for client proofing. Press <kbd>⌘P</kbd> with one or many photos selected to print 1, 2, 4, 6, 9 or 16 per page—or save directly as a multi-page PDF contact sheet."),
                ],
                "gallery": [
                    ("exif-frame-en.webp", 1440, 900, "wide", "Free EXIF Photo Frames (⇧B) with automatic camera, lens and exposure typography"),
                    ("film-en.webp", 1440, 900, "wide", "Film Looks & .cube 3D LUT panel (⇧F) with strength, grain and halation sliders"),
                    ("wm-editor-en.webp", 1440, 900, "wide", "Free watermark editor supporting text, custom logos, tiled overlays and {index} numbering"),
                    ("multi-print-en.webp", 1440, 900, "wide", "Free multi-photo print & PDF contact sheets (⌘P) with 1–16 photos per page"),
                ],
                "links": [
                    ("/en/guides/exif-photo-frame-mac/", "Add an EXIF camera parameter frame on Mac →"),
                    ("/en/guides/cube-lut-preview-photos-mac/", "Preview & apply .cube 3D LUTs on Mac →"),
                    ("/en/guides/print-multiple-photos-one-page-contact-sheet-mac/", "Print multiple photos per page & PDF contact sheets →"),
                ],
            },
        ],
    },
}


def render_features_page(lang, *, head, header, footer, download_block, shot, crumbs_schema, app_schema):
    data = MODULES[lang]
    path = data["path"]
    crumb_label = "功能详解" if lang == "zh" else "Features"
    schema = [
        crumbs_schema(lang, crumb_label, path, parent_guides=False),
        app_schema(lang, data["desc"]),
    ]
    out = head(lang, path, data["title"], data["desc"], schema) + header(lang, path)

    toc_links = "".join(
        f'<a class="feat-pill" href="#{m["id"]}">{_esc(m["title"].split(" ", 1)[1])}</a>'
        for m in data["modules"]
    )

    sections = []
    for m in data["modules"]:
        points_html = "".join(
            f'<div class="feat-point"><h3>{_esc(h)}</h3><p>{b}</p></div>'
            for h, b in m["points"]
        )
        gal_count = len(m["gallery"])
        cols_cls = "cols-3" if gal_count in (3, 6) else "cols-2"
        figs = []
        for img, w, h, kind, cap in m["gallery"]:
            cls = "feat-fig portrait" if kind == "portrait" else "feat-fig"
            figs.append(f'<figure class="{cls}">{shot(img, cap, w, h)}<figcaption>{_esc(cap)}</figcaption></figure>')
        gallery_html = f'<div class="feat-gallery {cols_cls}">{"".join(figs)}</div>'
        links_html = "".join(f'<a href="{href}">{_esc(txt)}</a>' for href, txt in m["links"])
        sections.append(f"""<section class="wrap feat-module" id="{m['id']}">
  <div class="feat-head">
    <span class="feat-badge">{_esc(m['badge'])}</span>
    <h2>{_esc(m['title'])}</h2>
    <p class="feat-what">{_esc(m['what'])}</p>
  </div>
  <div class="feat-points">{points_html}</div>
  {gallery_html}
  <div class="feat-links">{links_html}</div>
</section>
""")

    out += f"""<main id="main" class="features-page">
<section class="wrap hero features-hero">
  <p class="eyebrow rise">{_esc(data['eyebrow'])}</p>
  <h1 class="rise">{data['h1']}</h1>
  <p class="lede rise">{_esc(data['lede'])}</p>
  <nav class="feat-toc" aria-label="{_esc(crumb_label)}">{toc_links}</nav>
</section>
{"".join(sections)}
<section class="wrap end">
  <h2>{_esc(data['cta_title'])}</h2>
  {download_block(lang, brew=True)}
</section>
</main>
"""
    return out + footer(lang)
