"""Traditional Chinese (zh-hant) and Japanese (ja) editions of Wave 2 comparison guides:
- FastStone Image Viewer & ACDSee alternative for Mac (zh-hant + ja)
- Lightroom Classic culling & catalog-bloat companion / alternative (zh-hant + ja)
"""

GUIDES_ADD = {
    "zh-hant": [
        {
            "path": "/zh-hant/guides/faststone-acdsee-alternative-mac/",
            "title": "Mac 上替代 FastStone 與 ACDSee 的看圖軟體比較",
            "short": "FastStone／ACDSee Mac 替代",
            "desc": "從 Windows 轉 Mac 懷念 FastStone 或 ACDSee？實測比較 ACDSee Mac、XnView MP 與免費開源 Flipic Lens：方向鍵翻圖、26 種 RAW、100% 查對焦與買斷價格。",
            "summary": "比較 FastStone、ACDSee Photo Studio for Mac、XnView MP 與 Flipic Lens，幫你找回 Windows 時代直覺流暢的看圖與挑片節奏。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>許多從 Windows 轉到 Mac 的攝影師或老玩家，最先想念的兩套看圖工具通常是 <strong>FastStone Image Viewer</strong> 與 <strong>ACDSee</strong>：對單張照片按兩下就能用方向鍵翻遍整個資料夾、按住滑鼠立刻看 100% 對焦細節、順手瞄一眼直方圖與 EXIF，挑完直接批次轉檔或重新命名。可惜 FastStone 從未推出 macOS 版本，而 ACDSee 的 Mac 版體積偏重，價格也高出不少。</p>
<p>以下將 FastStone（僅限 Windows）、<strong>ACDSee Photo Studio for Mac</strong>、<strong>XnView MP</strong> 與原生免費的 <strong>Flipic Lens</strong> 並列，從每天最常用的看圖與挑片動作逐項比較。</p>

<h2>四款工具核心能力比較</h2>
<table>
<thead><tr><th>比較項目</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens（Mac 原生）</th></tr></thead>
<tbody>
<tr><td>macOS 原生支援</td><td>無（僅 Windows）</td><td>支援 macOS</td><td>跨平台（Qt 介面）</td><td><strong>原生 Swift／AppKit，約 17 MB 輕量秒開</strong></td></tr>
<tr><td>按兩下方向鍵翻圖</td><td>招牌強項</td><td>偏重瀏覽器／管理檢視</td><td>支援，冷啟動稍慢</td><td><strong>按兩下單張直開，← → 順暢翻遍整資料夾</strong></td></tr>
<tr><td>相機 RAW 與外接硬碟</td><td>支援常見 RAW</td><td>完整 RAW，建索引偏慢</td><td>支援格式廣泛</td><td><strong>26 種相機 RAW 免匯入直讀</strong>，外接 exFAT 硬碟 17 萬張約 2 秒出圖</td></tr>
<tr><td>100% 查對焦與畫質檢視</td><td>按住左鍵放大看細節</td><td>1:1 檢視與直方圖</td><td>基本放大與資訊面板</td><td><strong>按住 <kbd>0</kbd> 原地 100% 查對焦</strong>，免費 <kbd>H/J/K/A</kbd> 直方圖／過曝斑馬紋／峰值／相機對焦框</td></tr>
<tr><td>濾鏡、拼貼與 EXIF 相框</td><td>基本調色與縮圖索引表</td><td>完整修圖與圖庫管理</td><td>基本濾鏡與長條拼圖</td><td><strong>24 款底片風格濾鏡（8 款免費＋GPU 黑柔／暗角）</strong>＋拼貼工作室＋免費 EXIF 參數相框</td></tr>
<tr><td>授權與費用</td><td>個人免費</td><td>訂閱／付費買斷（$99+）</td><td>個人免費</td><td><strong>看圖／RAW／8 款濾鏡／標準拼貼／批次工具 MIT 開源永久免費</strong>；Pro 一次買斷 $12.99（7 天試用）</td></tr>
</tbody>
</table>

<h2>依實際使用習慣怎麼挑</h2>
<ul>
<li><strong>習慣用 ACDSee 兼做整套圖庫管理與進階修圖</strong>：ACDSee Photo Studio for Mac 功能相當完整，若你願意維護資料庫並接受較高授權費，它能接手不少原本屬於 Lightroom 的工作。</li>
<li><strong>重視跨平台一致體驗，或常開啟冷門舊圖檔</strong>：XnView MP 免費且格式涵蓋面極廣，較可惜的是 Qt 介面在 macOS 上的操作手感略生硬，翻看高畫素大圖的流暢度不如原生軟體。</li>
<li><strong>最想找回 FastStone 那種「按兩下秒開、零匯入、隨時看 100% 對焦、順手批次轉檔」的俐落手感</strong>：<strong>Flipic Lens</strong> 是目前 macOS 上最貼近這套操作習慣的原生替代方案，還把 JPG+RAW 同步無損旋轉、Lightroom 標準 XMP 星等、離線 OCR 選字與免費 EXIF 參數相框整合在同一個輕量視窗裡。</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite.webp" alt="Flipic Lens 免費畫質檢視套件：直方圖、過曝斑馬紋、對焦峰值與相機對焦框同畫面顯示" width="1600" height="992" loading="lazy"><figcaption>保有 FastStone 般的輕快節奏，並原生內建免費的 H/J/K/A 畫質檢視與 26 種相機 RAW 直讀</figcaption></figure>

<p>如果原本在 Windows 用的是 IrfanView 或 Honeyview，也可參考這兩篇比較：<a href="/zh-hant/guides/irfanview-for-mac/">Mac 替代 IrfanView 指南</a> 與 <a href="/zh-hant/guides/honeyview-bandiview-alternative-mac/">Honeyview／BandiView Mac 替代比較</a>。</p>""",
            "faq": [
                (
                    "FastStone Image Viewer 有官方 Mac 版嗎？",
                    "沒有，FastStone 目前仍僅支援 Windows。若想在 macOS 上延續同樣輕快、免建圖庫、支援 RAW 與批次轉檔的看圖節奏，可直接使用原生開發的 Flipic Lens。",
                ),
                (
                    "Flipic Lens 能像 FastStone 一樣按住就放大看 100% 對焦嗎？",
                    "可以。看圖時把游標指到眼睛或細節處，按住 0 鍵就會立即原地放大到 100%，放開馬上縮回符合視窗；也能按住 Option 搭配左鍵拖移做中心無段縮放。",
                ),
                (
                    "Flipic Lens 免費版涵蓋哪些 FastStone 常用功能？",
                    "方向鍵翻圖、26 種相機 RAW 直讀、無損旋轉與裁切、批次轉檔（HEIC／JPG／PNG）、多圖合印／PDF 索引表、EXIF 檢視與參數相框、H/J/K/A 畫質檢視、8 款底片濾鏡以及標準網格／長圖拼貼全都永久免費且 MIT 開源。",
                ),
            ],
        },
        {
            "path": "/zh-hant/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom 挑片慢、目錄肥大？搭配 Flipic Lens 實測",
            "short": "Lightroom 前置挑片比較",
            "desc": "婚禮、旅拍一次拍幾千張 RAW，全丟進 Lightroom 建預覽等到心累？比較 Lightroom Classic 與 Flipic Lens：免匯入挑片、XMP 星等互通、24 款底片濾鏡與拼貼工作室。",
            "summary": "不必放棄 Lightroom 精修調色：實測拍完先用 Flipic Lens 零匯入挑片、快出搶先看濾鏡與拼貼，省下大量等待並避免目錄越滾越大。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>只要在 Mac 上接過婚禮紀錄、活動攝影或長途旅拍，大概都遇過同樣的瓶頸：記憶卡裡兩三千張 RAW 一股腦匯入 <strong>Lightroom Classic</strong>，光是產生 1:1 預覽就得耗掉十幾分鐘；方向鍵翻圖時每張都要等一下才變清晰，半年下來 <code>.lrcat</code> 目錄加上預覽快取動輒吞掉上百 GB 的 SSD 空間。</p>
<p>其實<strong>精修調色照舊留給 Lightroom Classic，但「拍完初篩挑片、搶先看調色樣片、社群組圖拼貼」完全不需要壓在 Lightroom 上</strong>。下面實際對照兩種流程在拍完交件前的效率差距。</p>

<h2>拍完落地流程：Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>實務環節</th><th>直接全量匯入 Lightroom Classic</th><th>先用 Flipic Lens 前置挑片 → 精選送進 Lightroom</th></tr></thead>
<tbody>
<tr><td>開啟記憶卡／外接 SSD</td><td>必須先匯入目錄並建立標準或 1:1 預覽</td><td><strong>零匯入、免建圖庫</strong>，外接 exFAT 硬碟 17 萬張照片約 2 秒出圖</td></tr>
<tr><td>方向鍵翻 RAW 與查對焦</td><td>1:1 預覽未建完前，放大檢視容易短暫載入</td><td>方向鍵零延遲連翻 26 種 RAW，<strong>按住 <kbd>0</kbd> 即刻 100% 確認眼部對焦</strong></td></tr>
<tr><td>連拍閉眼與失焦初篩</td><td>需逐張手動放大比對</td><td><strong>本機離線 Apple Vision</strong> 自動歸組連拍並標出閉眼與失焦廢片</td></tr>
<tr><td>星等與顏色標籤互通</td><td>預設寫在 Lightroom 私有目錄內（需另存 XMP）</td><td><strong>即時寫入標準 <code>.xmp</code> 邊車檔與 Finder 顏色標籤</strong>，只把 3★ 以上匯入 Lightroom，星等與色標 100% 保留</td></tr>
<tr><td>多機位多星等篩選</td><td>提供完整篩選列（<code>≥</code>／<code>≤</code>／<code>=</code>）</td><td>工作台支援頂部 <code>★1–★5</code> 膠囊自由多選（如一次篩出 <code>1★+2★</code> 匯出）、已評星 <code>≤N★</code> 與顏色標籤複合篩選</td></tr>
<tr><td>搶先看樣片與拼貼交件</td><td>須切換編輯相片與列印模組，流程較重</td><td>內建 <strong>24 款底片風格濾鏡（8 款免費）＋GPU 黑柔／暗角</strong> 與<strong>拼貼工作室</strong>（自訂像素尺寸、向量形狀、多頁範本）</td></tr>
<tr><td>軟體費用</td><td>Adobe 攝影計畫按月持續訂閱</td><td>核心看圖／XMP 評星／8 款濾鏡 MIT 免費；Pro 工作台與自由拼貼一次買斷 $12.99（7 天試用）</td></tr>
</tbody>
</table>

<h2>婚禮與旅拍攝影師最省時的 3 步驟配合法</h2>
<ol>
<li><strong>第一步：在外接 SSD 上直接零匯入初篩</strong>：檔案複製完就用 Flipic Lens 開資料夾（或按 <kbd>⌥⌘B</kbd> 進工作台）。按住 <kbd>0</kbd> 查焦點、用 <kbd>1</kbd>–<kbd>5</kbd> 打星（例如 3★ 進精修、1★＋2★ 給新人初選）、<kbd>6</kbd>–<kbd>9</kbd> 上色標，並順手跑一次離線連拍閉眼清理。</li>
<li><strong>第二步：當晚快出搶先看與組圖</strong>：想在收工當晚發幾張預告給客戶，直接按 <kbd>⇧F</kbd> 套用 24 款底片濾鏡（可疊加 GPU 黑柔與暗角），或挑選幾張送進拼貼工作室套用多頁範本與 EXIF 參數相框，免開 Lightroom 就能出片。</li>
<li><strong>第三步：只把入選底片匯入 Lightroom Classic</strong>：在 Flipic Lens 篩出 3★ 以上，按 <kbd>⌘E</kbd> 或只把精選資料夾匯入 Lightroom。目錄體積立減七成以上，後續拉曲線與局部遮色片也流暢許多。</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench.webp" alt="Flipic Lens Pro 工作台：多場拍攝資料夾管理、星等與顏色標籤篩選、底部膠片條與右側完整 EXIF 資訊" width="1600" height="992" loading="lazy"><figcaption>免建圖庫就能同時整理多場拍攝，星等與色標直接寫進標準 XMP，匯入 Lightroom 自動承接</figcaption></figure>

<p>延伸閱讀：<a href="/zh-hant/guides/cull-before-lightroom/">匯入 Lightroom 前的極速挑片教學</a> 與 <a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">外接 exFAT 硬碟 17 萬張挑片實測</a>。</p>""",
            "faq": [
                (
                    "在 Flipic Lens 打的星等和顏色標籤，匯入 Lightroom Classic 會不見嗎？",
                    "不會。Flipic Lens 依照 Adobe 標準寫入 XMP（RAW 檔產生同名 .xmp 邊車檔且不改動原始 RAW，JPG／HEIC 寫入內嵌 XMP），匯入 Lightroom Classic、Bridge 或 Capture One 時會自動讀出星等與顏色標籤。",
                ),
                (
                    "先用 Flipic Lens 挑片，真的能解決 Lightroom 目錄肥大嗎？",
                    "可以。原本每次拍攝都要匯入數千張 RAW 並生成數 GB 的 1:1 預覽，改為只匯入精選後的數百張底片，能大幅壓低 .lrcat 目錄與 Previews 快取佔用的磁碟空間。",
                ),
                (
                    "單純用來幫 Lightroom 前置挑片，一定要買 Pro 嗎？",
                    "不一定。單資料夾極速看 26 種 RAW、按住 0 鍵 100% 查焦點、1–5 星與 6–9 色標寫入 XMP、H/J/K/A 畫質檢視、8 款底片濾鏡與依星等篩選匯出全都在免費開源版中；若需要多專案工作台、2–9 圖同步比對或自由畫布拼貼再考慮 $12.99 買斷的 Pro 即可。",
                ),
            ],
        },
    ],
    "ja": [
        {
            "path": "/ja/guides/faststone-acdsee-alternative-mac/",
            "title": "FastStone・ACDSee の Mac 代替ビューア比較（2026）",
            "short": "FastStone／ACDSee Mac 代替",
            "desc": "Windows から Mac へ移行し FastStone や ACDSee の軽快さを求める方へ。ACDSee Mac・XnView MP・無料オープンソース Flipic Lens を RAW・等倍確認・価格で比較。",
            "summary": "FastStone・ACDSee for Mac・XnView MP・Flipic Lens を比較。Mac でもダブルクリック＆矢印キーで軽快に写真をめくれる代替ビューア選び。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Windows から Mac へ移行した写真好きやフォトグラファーが真っ先に恋しくなるのが、<strong>FastStone Image Viewer</strong> と <strong>ACDSee</strong> です。「1 枚ダブルクリックしたら矢印キーでフォルダ全体をサクサクめくる」「長押しで 100% ピントを確認する」「そのまま一括リサイズや形式変換まで済ませる」——あの軽快さを macOS 標準のプレビューだけで再現するのはなかなか大変です。</p>
<p>FastStone は macOS 版が提供されておらず、ACDSee Photo Studio for Mac は高機能なぶん重く価格も張ります。ここでは <strong>ACDSee for Mac</strong>、<strong>XnView MP</strong>、そして Mac ネイティブ＆無料オープンソースの <strong>Flipic Lens</strong> を日常操作の視点で比較します。</p>

<h2>4 つの画像ビューア比較表</h2>
<table>
<thead><tr><th>比較ポイント</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens（Mac ネイティブ）</th></tr></thead>
<tbody>
<tr><td>macOS ネイティブ対応</td><td>非対応（Windows 専用）</td><td>対応</td><td>クロスプラットフォーム（Qt UI）</td><td><strong>ネイティブ Swift／AppKit（約 17 MB・瞬時起動）</strong></td></tr>
<tr><td>ダブルクリック＆矢印送り</td><td>代名詞の軽快さ</td><td>ブラウザ／管理画面起点</td><td>対応（初回起動はやや重め）</td><td><strong>1 枚開くだけで ← → フォルダ全体を滑らかに送れる</strong></td></tr>
<tr><td>カメラ RAW と外付け HDD</td><td>主要 RAW に対応</td><td>RAW 対応（インデックス生成あり）</td><td>対応形式が非常に広い</td><td><strong>26 種のカメラ RAW をカタログ不要で直読み</strong>、exFAT 外付け 17 万枚も約 2 秒で表示</td></tr>
<tr><td>100% ピント・画質チェック</td><td>左クリック長押しルーペ</td><td>1:1 拡大とヒストグラム</td><td>基本拡大と情報表示</td><td><strong><kbd>0</kbd> キー長押しでカーソル位置を即 100% 拡大</strong>＋無料の <kbd>H/J/K/A</kbd>（ヒストグラム／白飛びゼブラ／フォーカスピーキング／カメラ AF 枠）</td></tr>
<tr><td>フィルター・コラージュ・EXIF 枠</td><td>簡易補正とコンタクトシート</td><td>本格的な現像＋DAM 管理</td><td>基本フィルターと連結</td><td><strong>24 種のフィルムルック（8 種無料＋GPU ブラックミスト／ビネット）</strong>＋コラージュスタジオ＋無料 EXIF フォトフレーム</td></tr>
<tr><td>価格とライセンス</td><td>個人利用無料</td><td>買い切り／サブスク（$99〜）</td><td>個人利用無料</td><td><strong>閲覧・RAW・8 種フィルム・標準コラージュ・一括変換は MIT オープンソースで永久無料</strong>；Pro 買い切り $12.99（7 日間試用）</td></tr>
</tbody>
</table>

<h2>使い方に合わせた選び方</h2>
<ul>
<li><strong>ACDSee Photo Studio for Mac が合う人</strong>：単なる高速ビューアではなく、データベース型の写真管理と非破壊 RAW 現像をまとめて任せたい場合に向きます。</li>
<li><strong>XnView MP が合う人</strong>：Windows・Linux・Mac で同じツールを使いたい、あるいは古いマイナー形式の画像まで幅広く開く必要がある場合に便利です（ただし Qt 製 UI のため macOS 特有の滑らかさは控えめです）。</li>
<li><strong>FastStone の「即起動・カタログ不要・長押し等倍チェック・手軽な一括書き出し」を Mac で取り戻したい人</strong>：<strong>Flipic Lens</strong> が最も近い操作感です。JPG＋RAW の同時ロスレス回転、Lightroom 互換の XMP 星評価、オフライン OCR、無料の EXIF フレームまで 1 本の軽量ネイティブアプリで完結します。</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Flipic Lens の無料インスペクション表示：ヒストグラム、白飛びゼブラ、フォーカスピーキング、カメラ AF 測距点を同時表示" width="1600" height="992" loading="lazy"><figcaption>FastStone のように軽く開きながら、H/J/K/A の画質チェックと 26 種のカメラ RAW 直読みを無料で使えます</figcaption></figure>

<p>IrfanView や Honeyview からの乗り換えを検討している場合は、<a href="/ja/guides/irfanview-for-mac/">Mac で IrfanView の代わりになるビューア比較</a> や <a href="/ja/guides/honeyview-bandiview-alternative-mac/">Honeyview／BandiView の Mac 代替ガイド</a> もあわせてご覧ください。</p>""",
            "faq": [
                (
                    "FastStone Image Viewer に公式の Mac 版はありますか？",
                    "ありません。FastStone Image Viewer は Windows 専用です。macOS で同じようなカタログ不要のフォルダ閲覧・等倍ピント確認・RAW 表示・一括変換を求めるなら、Mac ネイティブの Flipic Lens が手軽な代替になります。",
                ),
                (
                    "Flipic Lens には FastStone のような長押し等倍ズーム機能がありますか？",
                    "はい。瞳やディテールにカーソルを合わせて 0 キーを長押しすると、その位置を中心に一瞬で 100% 拡大でき、キーを離すと元のフィット表示に戻ります。Option＋ドラッグでの滑らかな中央ズームにも対応しています。",
                ),
                (
                    "Flipic Lens は無料版のままどこまで FastStone の代わりになりますか？",
                    "矢印キーでの高速フォルダ送り、26 種のカメラ RAW 表示、H/J/K/A 画質チェック、ロスレス回転・トリミング、HEIC/JPG/PNG 一括変換、コンタクトシート印刷、EXIF フレーム、8 種のフィルムルック、標準グリッド／ストリップのコラージュまで MIT オープンソースの無料版に含まれます。",
                ),
            ],
        },
        {
            "path": "/ja/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom 読み込み重い・カタログ肥大化対策：事前セレクト比較",
            "short": "Lightroom 事前セレクト比較",
            "desc": "Lightroom の読み込みが重い、カタログ肥大化がつらい撮影後のセレクトを高速化。全量読み込みと Flipic Lens 事前セレクト（XMP 星評価連携・24 種フィルム・コラージュ）を比較。",
            "summary": "現像は Lightroom Classic のまま、撮影直後の重い読み込みとカタログ肥大化を防ぐ事前セレクト運用を実務目線で比較します。",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>ウェディングやイベント、旅行撮影のあと、数千枚の RAW をそのまま <strong>Lightroom Classic</strong> に読み込むたびに「<strong>Lightroom の読み込みが重い</strong>」「1:1 プレビュー待ちでセレクトが進まない」「気づけば <strong>Lightroom カタログが肥大化</strong>して SSD を圧迫している」と悩む Mac ユーザーは少なくありません。</p>
<p>解決策はシンプルです。<strong>繊細な現像・レタッチは Lightroom Classic に任せつつ、「最初のセレクト（選別）・速報用の色味チェック・組写真作成」だけを外の軽量ビューアへ切り出す</strong>ことで、読み込み待ちとカタログ肥大化を同時に抑えられます。</p>

<h2>撮影後フロー比較：Lightroom 全量読み込み vs Flipic Lens 事前セレクト</h2>
<table>
<thead><tr><th>作業ステップ</th><th>すべて Lightroom Classic に読み込む</th><th>Flipic Lens で事前セレクト → 厳選分だけ Lightroom へ</th></tr></thead>
<tbody>
<tr><td>SD カード／外付け SSD を開く</td><td>カタログ読み込み＋標準／1:1 プレビュー生成で待ち時間が発生</td><td><strong>読み込み不要・カタログ不要</strong>。exFAT 外付けドライブの 17 万枚フォルダも約 2 秒で表示</td></tr>
<tr><td>矢印キー送り＆ピント確認</td><td>1:1 プレビュー未生成だと拡大のたびに「読み込み中…」が出る</td><td>26 種の RAW を遅延なく矢印送り。<strong><kbd>0</kbd> 長押しで瞳の 100% ピントを即確認</strong></td></tr>
<tr><td>連写の目つぶり・ブレ仕分け</td><td>1 枚ずつ拡大して目視チェックが必要</td><td><strong>オンデバイス Apple Vision</strong> で完全オフラインのまま連写グループ化・目つぶり・ピンボケを自動検出</td></tr>
<tr><td>星評価とカラーラベル連携</td><td>カタログ内保存（XMP 書き出しは手動または別途設定）</td><td><strong>標準 <code>.xmp</code> サイドカーと Finder タグへ即時書き込み</strong>。3★ 以上だけ Lightroom に読み込んでも評価と色ラベルが 100% 引き継がれる</td></tr>
<tr><td>複数星・カラーでの絞り込み</td><td>フィルタバー（<code>≥</code>／<code>≤</code>／<code>=</code>）</td><td>ワークベンチで <strong><code>★1〜★5</code> チップを複数同時選択</strong>（例：<code>1★＋2★</code> をまとめて書き出し）、評価済み <code>≤N★</code>、カラーラベル掛け合わせに対応</td></tr>
<tr><td>当日の速報納品とコラージュ</td><td>現像＋プリントモジュールを行き来する必要あり</td><td><strong>24 種のフィルムルック（8 種無料）＋GPU ブラックミスト／ビネット</strong>とローカル完結の<strong>コラージュスタジオ</strong>を内蔵</td></tr>
<tr><td>コスト</td><td>Adobe フォトプラン（月額継続）</td><td>閲覧・XMP 星評価・8 種フィルムは MIT 無料；Pro（ワークベンチ／自由コラージュ）買い切り $12.99（7 日間試用）</td></tr>
</tbody>
</table>

<h2>Lightroom カタログを太らせない 3 ステップ運用</h2>
<ol>
<li><strong>ステップ 1：外付け SSD のまま Flipic Lens で高速セレクト</strong>：データをコピーしたらフォルダを直接開き（複数案件は <kbd>⌥⌘B</kbd> ワークベンチ）、<kbd>0</kbd> 長押しでピント確認、<kbd>1</kbd>〜<kbd>5</kbd> で星評価、<kbd>6</kbd>〜<kbd>9</kbd> でカラーラベルを付与。連写カットにはオフラインの目つぶり整理も併用します。</li>
<li><strong>ステップ 2：当日の速報カットや SNS 組写真を即出力</strong>：クライアントへの速報や SNS 予告を出したいときは、<kbd>⇧F</kbd> で 24 種のフィルムルック（ブラックミスト・ビネット調整付き）を当てたり、そのままコラージュスタジオで組写真や EXIF フレームを書き出せます。</li>
<li><strong>ステップ 3：採用カットだけを Lightroom Classic へ読み込む</strong>：3★ 以上で絞り込み、<kbd>⌘E</kbd> などで現像対象だけを Lightroom へ渡します。ボツ写真や連写の予備をカタログに入れないため、<code>.lrcat</code> 本体もプレビューキャッシュも 7 割以上軽く保てます。</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Flipic Lens Pro ワークベンチ：複数撮影フォルダ管理、星評価・カラーラベル絞り込み、フィルムストリップと右側 EXIF パネル" width="1600" height="992" loading="lazy"><figcaption>カタログを作らずに外付けドライブ上で事前セレクトし、標準 XMP のまま Lightroom へ引き継げます</figcaption></figure>

<p>他の専用セレクトツールとの違いも知りたい方は、<a href="/ja/guides/photo-mechanic-alternative-mac/">Photo Mechanic 代替比較</a> や <a href="/ja/guides/fastrawviewer-alternative-mac/">FastRawViewer 比較ガイド</a>、<a href="/ja/guides/cull-before-lightroom/">Lightroom 読み込み前のセレクト手順</a> も参考になります。</p>""",
            "faq": [
                (
                    "Flipic Lens で付けた星評価やカラーラベルは Lightroom Classic にそのまま反映されますか？",
                    "はい。RAW ファイルには元データを変更せず Adobe 準拠の同名 .xmp サイドカーファイルを生成し、JPEG／HEIC には XMP を埋め込むため、Lightroom Classic・Bridge・Capture One へ読み込むと星評価とカラーラベルが自動で引き継がれます。",
                ),
                (
                    "事前セレクトを挟むと本当に Lightroom のカタログ肥大化を防げますか？",
                    "大きな効果があります。3,000 枚すべてを読み込んで大量の 1:1 プレビューを生成する代わりに、実際に現像する 200〜400 枚の採用カットだけをカタログへ入れるため、読み込み時間の短縮と SSD 容量の節約を両立できます。",
                ),
                (
                    "Lightroom の事前セレクト用途だけなら無料版で足りますか？",
                    "はい。26 種の RAW 高速閲覧、0 キー長押し等倍確認、1〜5★ と 6〜9 カラーラベルの XMP 書き込み、H/J/K/A 画質チェック、星評価フィルタ書き出しはすべて MIT オープンソースの無料版に含まれます。複数フォルダのワークベンチ管理や 2〜9 枚同期比較、自由コラージュを使いたい場合のみ買い切り $12.99 の Pro を検討してください。",
                ),
            ],
        },
    ],
}
