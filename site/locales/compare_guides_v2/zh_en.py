"""Chinese and English editions of Wave 2 comparison guides:
- FastStone Image Viewer & ACDSee alternative for Mac (zh + en)
- Lightroom Classic culling & filter companion / alternative (zh + en)
- ApolloOne vs Flipic Lens (zh parity for existing en/6-extra apolloone-alternative)
"""

GUIDES_ADD = {
    "zh": [
        {
            "path": "/guides/faststone-acdsee-mac-alternative/",
            "title": "Mac 上替代 FastStone Image Viewer 与 ACDSee 的看图软件横评",
            "short": "FastStone / ACDSee Mac 替代",
            "desc": "从 Windows 转 Mac 怀念 FastStone Image Viewer 或 ACDSee？实测对比 ACDSee Mac、XnView MP 与免费开源的 Flipic Lens：方向键翻图、26 种 RAW、100% 对焦、批量转格式与买断价格。",
            "summary": "对比 FastStone、ACDSee Photo Studio for Mac 与 Flipic Lens，帮你找回顺手的 Windows 看图与挑片节奏。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>很多老摄影师或 Windows 老用户换到 Mac 后，最先怀念的两款工具往往是 <strong>FastStone Image Viewer</strong> 和 <strong>ACDSee</strong>：双击一张图直接方向键翻遍文件夹、滚轮缩放、顺手看直方图和 EXIF、挑完直接批量转格式或重命名。可惜 FastStone 从未推出 macOS 原生版，而 ACDSee 的 Mac 版既重又要持续订阅。</p>
<p>下面把 FastStone（仅 Windows）、<strong>ACDSee Photo Studio for Mac</strong>、<strong>XnView MP</strong> 与原生免费的 <strong>Flipic Lens</strong> 放在一起，按每天真正会用到的动作逐项对照。</p>

<h2>四款工具核心能力对比</h2>
<table>
<thead><tr><th>对比维度</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens（Mac 原生）</th></tr></thead>
<tbody>
<tr><td>macOS 原生支持</td><td>无（仅 Windows）</td><td>支持 macOS</td><td>跨平台（Qt 界面）</td><td><strong>原生 Swift / AppKit，17 MB 轻量秒开</strong></td></tr>
<tr><td>双击直接方向键翻图</td><td>核心强项</td><td>需先走浏览器/管理视图</td><td>支持，启动偏慢</td><td><strong>双击单张直开，← → 顺滑翻遍整文件夹</strong></td></tr>
<tr><td>相机 RAW 与外接硬盘</td><td>支持常见 RAW</td><td>支持 RAW，建索引偏慢</td><td>全格式覆盖广</td><td><strong>26 种相机 RAW 免导入直开</strong>，外接 exFAT 硬盘十几万张零卡顿</td></tr>
<tr><td>100% 对焦与画质质检</td><td>左键按住放大看焦点</td><td>支持 1:1 与直方图</td><td>基础放大与信息</td><td><strong>按住 <kbd>0</kbd> 原地 100% 查焦点</strong>，免费 <kbd>H/J/K/A</kbd> 直方图/斑马纹/峰值/对焦框</td></tr>
<tr><td>滤镜、拼图与 EXIF 边框</td><td>基础调色与联系表</td><td>完整修图与目录管理</td><td>基础滤镜与拼贴</td><td><strong>24 款胶片风格滤镜（8 款免费）</strong> + 拼图工作台 + 免费 EXIF 参数相框</td></tr>
<tr><td>授权与费用</td><td>个人免费</td><td>订阅 / 付费买断（$99+）</td><td>个人免费</td><td><strong>看图/RAW/8 款滤镜/标准拼图/批量工具 MIT 开源永久免费</strong>；Pro 一次买断 ¥68</td></tr>
</tbody>
</table>

<h2>按真实使用习惯怎么选</h2>
<ul>
<li><strong>习惯 ACDSee 做整套图库管理与复杂修图</strong>：ACDSee Photo Studio for Mac 确实功能全面，如果你愿意维护它的数据库并接受较高授权费，它能一站替代 Lightroom 的一部分工作。</li>
<li><strong>偏爱跨平台、需要读取冷门老旧图形格式</strong>：XnView MP 免费且格式极全，缺点是 Qt 界面在 macOS 上手感略显生硬、翻大图流畅度不如原生软件。</li>
<li><strong>想要 FastStone 那种「双击秒开、零导入、左键/快捷键看 100% 焦点、顺手批量导出」的爽快感</strong>：<strong>Flipic Lens</strong> 是目前 macOS 上最贴近这套肌肉记忆的原生替代——而且把 JPG+RAW 同步无损旋转、Lightroom 标准 XMP 星标、本地离线 OCR 选字和免费 EXIF 边框都顺手整合进去了。</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite.webp" alt="Flipic Lens 单图质检：直方图、过曝斑马纹、焦点峰值与相机对焦框同屏显示" width="1600" height="992" loading="lazy"><figcaption>像 FastStone 一样轻快，但原生自带 H/J/K/A 免费画质质检与 26 种相机 RAW 直读</figcaption></figure>

<p>如果你之前用的是 IrfanView 或 Honeyview，也可以看这两篇专项对比：<a href="/guides/windows-image-viewer-for-mac/">Mac 替代 IrfanView 指南</a> 与 <a href="/guides/honeyview-mac-alternative/">Honeyview / BandiView Mac 替代横评</a>。</p>""",
            "faq": [
                ("FastStone Image Viewer 有官方 Mac 版吗？", "没有。FastStone 长期仅支持 Windows；在 macOS 上若想获得同样轻快、免导入且支持 RAW 与批量工具的体验，可以直接用原生开发的 Flipic Lens。"),
                ("Flipic Lens 支持像 FastStone 一样按住鼠标或按键看 100% 细节吗？", "支持。看图时把鼠标指到眼睛或细节处按住 0 键即可原地放大到 100%，松手立即恢复适应窗口；也支持 Option + 左键拖动围绕中心无级缩放。"),
                ("Flipic Lens 免费版包含哪些 FastStone 常用功能？", "方向键翻图、26 种相机 RAW、无损旋转裁剪、批量转格式（HEIC/JPG/PNG）、批量多图打印/PDF、EXIF 查看与参数边框、8 款胶片滤镜和标准网格/长图拼图全部永久免费。"),
            ],
        },
        {
            "path": "/guides/lightroom-culling-mac-alternative/",
            "title": "Lightroom Classic 挑片太慢、目录越滚越大？搭配 Flipic Lens 的实测横评",
            "short": "Lightroom 挑片提速横评",
            "desc": "婚礼、旅拍一次拍几千张 RAW，直接导进 Lightroom 建预览卡到怀疑人生？对比 Lightroom Classic 与 Flipic Lens：免导入挑片、XMP 星级互通、24 款直出滤镜与本地拼图工作台。",
            "summary": "不用放弃 Lightroom 调色：看清拍完先用 Flipic Lens 极速挑片、直出样片滤镜与拼图，如何省下 80% 等待时间并防止目录肥大。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>几乎每个用 Mac 修婚礼、旅拍或活动纪实的摄影师都踩过同一个坑：刚导完两三千张 RAW，一股脑导入 <strong>Lightroom Classic</strong>，光是生成 1:1 预览就要等十几分钟；翻图时每张都转圈半秒，半年下来 <code>.lrcat</code> 目录和预览缓存轻松吃掉上百 GB 硬盘空间。</p>
<p>其实<strong>调色继续交给 Lightroom Classic，但「初筛挑片、快发样片、拼图交付」完全没必要压在 Lightroom 身上</strong>。下面实测对比两者在拍完落地那一刻的真实差异。</p>

<h2>拍完落地流程：Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>实战环节</th><th>直接全量导入 Lightroom Classic</th><th>先用 Flipic Lens（再送 Lightroom 精修）</th></tr></thead>
<tbody>
<tr><td>打开外接硬盘 / 读卡器</td><td>必须先导入目录并构建标准/1:1 预览</td><td><strong>零导入、不建目录</strong>，外接 exFAT 硬盘 17 万张照片 2 秒出图</td></tr>
<tr><td>方向键翻 RAW + 查对焦</td><td>未构建 1:1 预览时放大等待明显</td><td>方向键零延迟连翻 26 种 RAW，<strong>按住 <kbd>0</kbd> 瞬间 100% 查眼部焦点</strong></td></tr>
<tr><td>连拍闭眼与虚焦初筛</td><td>需逐张肉眼放大对比</td><td>本机离线 Apple Vision 自动归组连拍、标出闭眼与虚焦废片</td></tr>
<tr><td>星级与颜色标签互通</td><td>存在 Lightroom 私有目录中（需手动写 XMP）</td><td><strong>实时写入标准 <code>.xmp</code> 边车与访达颜色标签</strong>，筛选完只把 3★+ 导入 Lightroom，星标和颜色 100% 保留</td></tr>
<tr><td>多机位多星级筛选</td><td>支持组合筛选（<code>≥</code> / <code>≤</code> / <code>=</code>）</td><td>工作台支持顶部 <code>★1–★5</code> 胶囊自由多选（如同时筛 <code>1★+2★</code> 导出）、<code>≤N★（含星级）</code> 与颜色标签叠加</td></tr>
<tr><td>快速出样片与拼图交付</td><td>需进修改照片+打印模块，操作偏重</td><td>内置 <strong>24 款胶片风格滤镜（8 款免费）+ 黑柔/暗角</strong> 与<strong>拼图工作台</strong>（自由画布/自定义像素/多页画册）</td></tr>
<tr><td>软件费用</td><td>Adobe 摄影计划按月持续订阅</td><td>核心看图/XMP 标星/8 款滤镜永久免费；Pro 工作台与自由拼图一次买断 ¥68</td></tr>
</tbody>
</table>

<h2>婚礼与旅拍摄影师最省时的配合姿势</h2>
<ol>
<li><strong>第 1 步（Flipic Lens 极速初筛）</strong>：把相机卡拷进外接 SSD，直接用 Flipic Lens 打开文件夹（或进 <kbd>⌥⌘B</kbd> 工作台）。按住 <kbd>0</kbd> 查焦点、用 <kbd>1</kbd>–<kbd>5</kbd> 打星（例如 3★ 精修、1★+2★ 给客户初选）、用 <kbd>6</kbd>–<kbd>9</kbd> 标颜色标签，顺手跑一遍离线闭眼筛查。</li>
<li><strong>第 2 步（发样片 / 拼九宫格）</strong>：刚拍完要发朋友圈或给新人发几张预告，直接按 <kbd>⇧F</kbd> 套用 24 款胶片滤镜（含黑柔/暗角），或右键选几张送进拼图工作台，套用自定义画布和多页模板直接出图。</li>
<li><strong>第 3 步（只把入选底片送进 Lightroom）</strong>：在 Flipic Lens 里一键筛选 3★ 及以上，按 <kbd>⌘E</kbd> 或只导入精选文件夹到 Lightroom Classic。你的 Lightroom 目录体积直接瘦身 70% 以上，精修体验丝滑得多。</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench.webp" alt="Flipic Lens Pro 工作台：多项目文件夹管理、星级与颜色标签筛选、底部胶片条与右侧一屏 EXIF 信息" width="1600" height="992" loading="lazy"><figcaption>不建图库也能管多场拍摄，星级与颜色标签写进标准 XMP，导入 Lightroom 自动同步</figcaption></figure>

<p>想看更完整的 Lightroom 配合细节，可阅读 <a href="/guides/star-rating-lightroom/">如何把星标与颜色标签无损同步到 Lightroom</a> 与 <a href="/guides/mac-large-photo-folder-exfat-compare/">外接 exFAT 硬盘 17 万张挑片实测</a>。</p>""",
            "faq": [
                ("Flipic Lens 打的星标和颜色标签，导入 Lightroom Classic 会丢吗？", "不会。Flipic Lens 按 Adobe 标准写入 XMP（RAW 写入同名 .xmp 边车文件，JPG/HEIC 写入内嵌 XMP），Lightroom Classic、Bridge 与 Capture One 导入时自动识别星级与红黄绿蓝颜色标签。"),
                ("Flipic Lens 能完全取代 Lightroom Classic 吗？", "定位不同：精细局部蒙版、曲线调色、降噪与复杂 RAW 解码继续交给 Lightroom Classic；Flipic Lens 专攻 Lightroom 最笨重的「拍完初筛、外接硬盘看图、快速套滤镜出样片与本地拼图交付」。"),
                ("只用来给 Lightroom 挑片需要买 Pro 吗？", "单文件夹极速看 RAW、按住 0 查焦点、1–5 星与 6–9 颜色标签写入 XMP、H/J/K/A 质检、8 款滤镜与按星级筛选导出全在免费版里；需要多项目工作台、2–9 图同步对比与自由拼图才需要 Pro。"),
            ],
        },
        {
            "path": "/guides/apolloone-mac/",
            "title": "Mac 看图软件对比：ApolloOne vs Flipic Lens（2026 实测）",
            "short": "ApolloOne vs Flipic Lens",
            "desc": "对比两款 Mac 原生高速看图软件 ApolloOne 与 Flipic Lens：RAW 解码、对焦点显示、免费功能边界、拼图与 24 款胶片滤镜、中文体验与一次买断价格。",
            "summary": "实测对比 ApolloOne 与 Flipic Lens 在看 RAW、查对焦框、免费功能范围、拼图滤镜及价格上的差异。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>在 Mac 上找原生高速看图与 RAW 挑片工具时，<strong>ApolloOne</strong> 和 <strong>Flipic Lens</strong> 经常被拿来一起比：两者都是 macOS 原生开发，都支持直接读文件夹不建图库、显示相机对焦点、读写 Lightroom XMP 星标。</p>
<p>但真正上手用一周后，两款软件在<strong>免费版能干多少活、界面清爽度、以及看图之外的生产力工具（滤镜/拼图/中文体验）</strong>上差别很明显。</p>

<h2>ApolloOne vs Flipic Lens 核心对比</h2>
<table>
<thead><tr><th>对比维度</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead>
<tbody>
<tr><td>免费版边界</td><td>基础看图免费，很多常用功能（部分 EXIF/RAW/幻灯片/编辑等）需内购解锁</td><td><strong>核心看图、26 种 RAW、H/J/K/A 质检、8 款滤镜、标准拼图、EXIF 相框、批量转格式/打印、OCR 全部永久免费且 MIT 开源</strong></td></tr>
<tr><td>焦点检查与相机对焦框</td><td>支持显示相机 AF 对焦点与快速放大</td><td><strong>按住 <kbd>0</kbd> 原地 100% 查焦点</strong> + 免费 <kbd>H/J/K/A</kbd>（直方图、过曝斑马纹、焦点峰值、相机对焦框）</td></tr>
<tr><td>外接硬盘超大文件夹</td><td>快，依赖缩略图缓存</td><td>针对外接 exFAT 硬盘专门优化，17 万张目录 2 秒出图且记住星级缓存</td></tr>
<tr><td>胶片滤镜与 .cube LUT</td><td>无内置胶片风格滤镜与 LUT 预览</td><td><strong>内置 24 款胶片与风格滤镜（8 款免费）+ 黑柔/暗角 + 自定义 .cube 3D LUT</strong></td></tr>
<tr><td>拼图与多页画册</td><td>仅基础联系表打印</td><td>内置完整<strong>拼图工作台</strong>：网格/长图免费，Pro 支持自由画布、自定义画布像素、矢量形状与多页模板</td></tr>
<tr><td>界面与中文体验</td><td>功能按钮密集，偏传统专业工具风</td><td>极简贴合 macOS 视觉，14 国母语原生打磨（含专业 EXIF 序列号/快门与原创版权证明）</td></tr>
<tr><td>价格与分发</td><td>Mac App Store 内购 / 订阅项较多（完整版约 $29+）</td><td>官网（Apple 公证）与 App Store 双渠道，Pro <strong>一次买断 ¥68（$12.99）</strong>，7 天免绑卡试用</td></tr>
</tbody>
</table>

<h2>怎么选更合适？</h2>
<ul>
<li><strong>适合选 ApolloOne</strong>：你特别依赖相机自动人脸缩放巡检、或者已经购买了它的完整内购并习惯其传统菜单布局。</li>
<li><strong>适合选 Flipic Lens</strong>：你希望<strong>免费版就不阉割核心看图与 H/J/K/A 质检</strong>，在意界面简洁与外接硬盘速度，同时还想在一个轻量原生软件里顺手搞定 <strong>24 款胶片滤镜、拼图画册、EXIF 参数相框和本机离线闭眼筛查</strong>。</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}pro-compare.webp" alt="Flipic Lens Pro 工作台 5 图自适应同步放大对比与右侧 EXIF 信息栏" width="1600" height="992" loading="lazy"><figcaption>看图、挑片、多图同步对比、滤镜与拼图在一个原生 Mac 应用里无缝衔接</figcaption></figure>""",
            "faq": [
                ("ApolloOne 和 Flipic Lens 都支持显示相机对焦框吗？", "都支持。Flipic Lens 按 A 键即可免费叠加显示相机对焦框，同时按 H / J / K 还能切换直方图、过曝警示和焦点峰值，无需付费解锁。"),
                ("Flipic Lens 的星标能和 ApolloOne、Lightroom 互通吗？", "完全互通。三者都遵循标准 XMP 评级与颜色标签规范，在任意一款里打的星标都能直接被另外两款读取。"),
            ],
        },
    ],
    "en": [
        {
            "path": "/en/guides/faststone-acdsee-alternative-mac/",
            "title": "Best FastStone Image Viewer & ACDSee Alternative for Mac (2026)",
            "short": "FastStone & ACDSee for Mac",
            "desc": "Switching from Windows and missing FastStone Image Viewer or ACDSee? Compare ACDSee Photo Studio for Mac, XnView MP, and free open-source Flipic Lens for arrow-key browsing, RAW, 100% loupe, and batch export.",
            "summary": "Hands-on comparison of FastStone, ACDSee for Mac, XnView MP, and Flipic Lens for Windows switchers on macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Two of the most missed Windows utilities for photographers moving to macOS are <strong>FastStone Image Viewer</strong> and <strong>ACDSee</strong>. Both built loyal followings on the same simple promise: double-click one file, arrow through the whole folder, hold to inspect 100% focus, check EXIF/histogram, and batch-convert without ever importing into a database.</p>
<p>FastStone has never released a macOS version, and ACDSee Photo Studio for Mac leans heavier and pricier. Here is how they stack up against <strong>XnView MP</strong> and native, open-source <strong>Flipic Lens</strong>.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>Feature</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (Native Mac)</th></tr></thead>
<tbody>
<tr><td>macOS Native App</td><td>No (Windows only)</td><td>Yes</td><td>Cross-platform (Qt)</td><td><strong>Native Swift / AppKit (~17 MB, instant launch)</strong></td></tr>
<tr><td>Double-click &amp; Arrow Keys</td><td>Signature strength</td><td>Browser-first workflow</td><td>Supported, slower cold start</td><td><strong>Instant folder paging from one double-click</strong></td></tr>
<tr><td>Camera RAW &amp; External Drives</td><td>Good standard RAW</td><td>Full RAW, heavier indexing</td><td>Broad format list</td><td><strong>26 camera RAW formats, zero import</strong>; 170k exFAT folder opens in ~2s</td></tr>
<tr><td>100% Hold-to-Zoom Loupe</td><td>Hold left-click loupe</td><td>1:1 zoom &amp; histogram</td><td>Standard zoom toggle</td><td><strong>Hold <kbd>0</kbd> for instant 100% focus at cursor</strong> + free <kbd>H/J/K/A</kbd> histogram, zebras, peaking &amp; AF point</td></tr>
<tr><td>Filters, Collage &amp; EXIF Frames</td><td>Basic adjust &amp; contact sheet</td><td>Full editor + DAM</td><td>Basic filters &amp; strip</td><td><strong>24 Film Looks (8 free + Black Mist)</strong>, Collage Studio &amp; free EXIF photo frames</td></tr>
<tr><td>Pricing &amp; License</td><td>Free for home use</td><td>Paid / Subscription ($99+)</td><td>Free personal use</td><td><strong>MIT open-source free core</strong>; optional Pro one-time $12.99 (7-day trial)</td></tr>
</tbody>
</table>

<h2>Which Mac replacement fits your workflow?</h2>
<ul>
<li><strong>Choose ACDSee Photo Studio for Mac</strong> if you want an all-in-one digital asset manager and non-destructive RAW developer to replace Lightroom Classic.</li>
<li><strong>Choose XnView MP</strong> if you need cross-platform parity across Windows, Linux, and macOS or must open rare legacy graphics formats.</li>
<li><strong>Choose Flipic Lens</strong> if you specifically miss FastStone’s lightweight speed—double-click, arrow through RAWs, hold <kbd>0</kbd> to check focus, write standard XMP stars for Lightroom/Capture One, and batch-convert HEIC/JPG or print contact sheets with zero catalog overhead.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Flipic Lens free inspection suite: live histogram, highlight zebras, focus peaking and camera AF point" width="1600" height="992" loading="lazy"><figcaption>FastStone-style speed on macOS with free H/J/K/A inspection overlays and 26 camera RAW formats</figcaption></figure>

<p>Coming from IrfanView or Honeyview instead? Read our <a href="/en/guides/irfanview-for-mac/">IrfanView alternatives for Mac</a> and <a href="/en/guides/honeyview-bandiview-alternative-mac/">Honeyview / BandiView for Mac guide</a>.</p>""",
            "faq": [
                ("Is FastStone Image Viewer available for Mac?", "No. FastStone Image Viewer is Windows-only. Flipic Lens brings the same instant folder browsing, 100% focus loupe, RAW viewing, and batch tools natively to macOS."),
                ("Does Flipic Lens have FastStone’s hold-to-zoom focus check?", "Yes. Point at eyes or fine detail and hold the 0 key to snap to 100% zoom at your cursor; release to fit again. You can also Option-drag to zoom smoothly from the center."),
                ("Is Flipic Lens free like FastStone?", "The entire core viewer—arrow-key browsing, 26 camera RAW formats, H/J/K/A overlays, 8 film looks, standard collage grids, EXIF frames, batch convert, contact-sheet printing, and offline OCR—is permanently free and MIT open source."),
            ],
        },
        {
            "path": "/en/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom Classic Too Slow for Culling? Pairing It with Flipic Lens",
            "short": "Faster Culling Before Lightroom",
            "desc": "Tired of waiting on Lightroom Classic imports, 1:1 previews, and bloated catalogs after a wedding or travel shoot? Compare culling in Lightroom vs Flipic Lens with full XMP star & color-label sync.",
            "summary": "Keep Lightroom for editing, but stop bloating your catalog: compare culling, 24 quick film looks, and local collages in Flipic Lens.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Ask any wedding, event, or travel photographer on Mac what slows down their post-shoot workflow and the answer is almost always the same: importing 3,000 RAW files straight into <strong>Lightroom Classic</strong>, waiting for 1:1 previews to render, watching catalogs swell by tens of gigabytes, and lagging every time you hit the right arrow key.</p>
<p>You don’t need to ditch Lightroom for color grading. Simply moving <strong>first-pass culling, quick preview looks, and client collages</strong> out of Lightroom into a zero-import native viewer cuts hours off every shoot and keeps your <code>.lrcat</code> catalog lean.</p>

<h2>Post-Shoot Workflow: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>Workflow Step</th><th>Importing Everything into Lightroom Classic</th><th>Pre-Culling in Flipic Lens → Editing Keepers in Lightroom</th></tr></thead>
<tbody>
<tr><td>Opening SD card / external SSD</td><td>Must import into catalog &amp; build standard/1:1 previews</td><td><strong>Zero import, zero catalog</strong>; 170k-photo exFAT drives open in ~2 seconds</td></tr>
<tr><td>Arrow-key RAW paging &amp; focus</td><td>Brief “Loading…” lag unless 1:1 previews finished</td><td>Instant arrow-key paging across 26 RAW formats; <strong>hold <kbd>0</kbd> for instant 100% focus</strong></td></tr>
<tr><td>Spotting bursts &amp; closed eyes</td><td>Manual zoom-and-compare across frames</td><td><strong>On-device Apple Vision</strong> flags bursts, blinks, and soft frames offline</td></tr>
<tr><td>Ratings &amp; color labels</td><td>Stored inside Lightroom catalog unless written out</td><td><strong>Written directly to standard <code>.xmp</code> sidecars</strong> + Finder tags; import only your 3★+ keepers and every star/label arrives intact</td></tr>
<tr><td>Multi-star &amp; color filtering</td><td>Full filter bar (<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>Workbench adds <strong>multi-select <code>★1–★5</code> chips</strong> (e.g. export <code>1★ + 2★</code> together), rated <code>≤ N★</code> &amp; color-tag multi-filter</td></tr>
<tr><td>Quick client teasers &amp; spreads</td><td>Heavy Develop + Print modules</td><td>Built-in <strong>24 Film Looks (8 free) + Black Mist/Vignette</strong> &amp; local <strong>Collage Studio</strong> (custom pixel sizes, vector masks, reusable templates)</td></tr>
<tr><td>Cost</td><td>Monthly Adobe subscription</td><td>Core viewer + XMP stars + 8 looks free (MIT); Pro one-time $12.99</td></tr>
</tbody>
</table>

<h2>A lean 3-step wedding &amp; travel workflow</h2>
<ol>
<li><strong>Cull straight from the external SSD</strong>: Open the shoot folder in Flipic Lens (or the <kbd>⌥⌘B</kbd> Workbench), hold <kbd>0</kbd> to verify eye focus, rate with <kbd>1</kbd>–<kbd>5</kbd> and color-tag with <kbd>6</kbd>–<kbd>9</kbd>, and run offline blink cleanup on bursts.</li>
<li><strong>Deliver same-day teasers</strong>: Press <kbd>⇧F</kbd> to preview 24 film looks (with GPU Black Mist &amp; Vignette) or send favorites to Collage Studio for instant multi-page spreads and EXIF frames.</li>
<li><strong>Import only the keepers into Lightroom Classic</strong>: Filter to 3★+ and press <kbd>⌘E</kbd> (or export/import only the rated keepers). Your Lightroom catalog stays 70–85% smaller and noticeably snappier.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Flipic Lens Pro Workbench: multi-folder shoots, star & color filters, filmstrip and docked Photo Info" width="1600" height="992" loading="lazy"><figcaption>Cull shoots straight off external drives with live XMP stars &amp; color labels before Lightroom ever touches them</figcaption></figure>

<p>Need side-by-side numbers against dedicated cullers? See our <a href="/en/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens</a> and <a href="/en/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens</a> comparisons.</p>""",
            "faq": [
                ("Will Lightroom Classic read ratings and color tags made in Flipic Lens?", "Yes. Flipic Lens writes standard Adobe XMP sidecar files for RAW (leaving the RAW untouched) and embedded XMP for JPEG/HEIC, so Lightroom Classic, Bridge, and Capture One read stars and color labels automatically."),
                ("Does pre-culling in Flipic Lens stop Lightroom catalog bloat?", "Yes. Instead of importing 3,000 RAW shots and generating gigabytes of 1:1 previews for rejected bursts, you only import the 200–400 keepers you actually plan to grade."),
                ("Can I use Flipic Lens as a free Lightroom pre-culler?", "Yes. Folder RAW browsing, 0-key 100% focus zoom, 1–5★ XMP ratings, 6–9 color tags, H/J/K/A inspection overlays, and filtered export are all included in the free MIT open-source core."),
            ],
        },
    ],
}
