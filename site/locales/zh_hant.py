"""Traditional Chinese (Taiwan / Hong Kong) locale for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f"（最初上架名稱為 {STORE_NAME}）" if STORE_NAME else ""
    T = {
        "lang": "zh-Hant",
        "home": "/zh-hant/",
        "features": "功能",
        "guides": "指南",
        "faq": "常見問題",
        "other": "English",
        "download": "免費下載 Mac 版",
        "github_alt": (
            '也可以從 <a href="{gh}/releases/latest">GitHub</a> 或 '
            '<a href="{store}">Mac App Store</a> 下載'
            '（已從商店安裝？歡迎<a href="{review}">留下評分</a>）'
        ),
        "facts": [
            "免費開源",
            f"安裝檔約 {SIZE}",
            "macOS 12 或更新版本",
            "Apple 晶片與 Intel 通用",
            "已通過 Apple 公證",
            "免註冊帳號",
        ],
        "phone": "Flipic Lens 是 Mac 軟體，無法在手機上安裝。複製網址後，用 Mac 瀏覽器開啟即可下載。",
        "phone_btn": "複製網址 flipic.app",
        "phone_done": "已複製，請到 Mac 上貼上開啟",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "指南",
        "updated": f"更新於 {UPDATED}",
        "cta": "Flipic Lens 是一款免費開源的 Mac 看圖軟體：按兩下任一張照片，就能用方向鍵翻完整個資料夾。",
        "related": "更多指南",
        "footer_credit": (
            "截圖中的照片皆來自 Wikimedia Commons（CC0 授權）：聖托里尼 Aidan Meyer、Anthony Delanoix，"
            "布萊德湖 Aleš Krivec，哈爾施塔特 Fineas Anton、Martin Horák，冰島 Alexandre Godreau，"
            "優勝美地 John Salzarulo，陽朔 Manon Boyer。"
        ),
        "footer_line": "Flipic Lens {v} · MIT 開源授權 · 原名 PixDeck",
        "src": "原始碼",
        "feedback": "回報問題",
        "releases": "更新日誌",
        "privacy": "隱私權政策",
        "terms": "使用條款",
        # Extra UI keys
        "og_locale": "zh_TW",
        "skip": "跳到正文",
        "gh_label": "在 GitHub 為 Flipic Lens 加上星號",
        "brew": "也可以用 Homebrew 安裝：",
        "stage_label": "產品展示",
        "tab_reel": "▶ 42 秒功能宣傳片",
        "tab_deck": "← → 鍵盤試翻（8 張）",
        "reel_meta": (
            "42 秒實機功能展示：RAW 秒開翻頁、按住 0 檢查 100% 對焦、免費 H/J/K/A 檢視疊層、"
            "本機閉眼清理、Pro 工作台、底片色調 / LUT 與 EXIF 相框（可在播放器右下角開啟輕巧按鍵音效）。"
        ),
        "video_name": "Flipic Lens 42 秒產品宣傳片（Mac 看圖、挑片、24 款濾鏡與拼貼工作台）",
        "video_desc": (
            "42 秒實機展示：按兩下秒開 20+ 種數位相機 RAW、按住 0 檢查 100% 對焦、"
            "1–5 星寫入 Lightroom 標準 XMP、免費 H/J/K/A 單張檢視疊層、本機離線連拍閉眼清理、"
            "Pro 工作台多圖比對、底片色調／LUT 與一鍵 EXIF 相框。"
        ),
        "updated_prefix": "更新於 ",
        "wm_tail": "與浮水印",
        "media_lang": "zh-hant",
        "pro_path": "/zh-hant/pro/",
        "legal_prefix": "",
        "app_features": [
            "免匯入建庫，用方向鍵直接翻看整個資料夾的照片與相機 RAW",
            "按住 0 於滑鼠游標處放大至 100% 檢查對焦；C / ⇧C 兩張或四張同步比對",
            "1–5 星評分與色彩標籤寫入標準 XMP（與 Lightroom / Capture One 互通）",
            "免費 H 直方圖、J 過曝／暗部警示、K 峰值對焦、A 相機對焦框",
            "清理模式：本機自動分組相似連拍、完全重複、閉眼與模糊照片",
            "外接硬碟本機 SSD 預覽快取（500 MB LRU）與 RAW 4 MB 檔頭快掃",
            "EXIF 參數相框、EXIF 範本批次重新命名、批次轉檔、浮水印與匯出移除隱私資訊",
            "可選購 Pro：5 檢視模式工作台、放大至雙眼、依客戶檔名清單挑圖、自訂 .cube 3D LUT",
        ],
    }

    HOME = {
        "title": "Flipic Lens：免費 Mac 看圖｜方向鍵翻圖與 EXIF",
        "desc": "輕量免費的 Mac 看圖軟體：按兩下開圖即可用方向鍵翻完資料夾，支援 46+ 格式、按 I 查 EXIF 參數與地圖、複製圖中文字、拼圖列印，也能評星挑片。",
        "eyebrow": "輕量快速的免費 Mac 看圖軟體",
        "h1": "按兩下開圖，<br>方向鍵翻遍整個資料夾",
        "lede": (
            "Flipic Lens 是一款輕量免費的 Mac 看圖軟體。macOS 內建的「預覽程式」只能翻閱你同時選取的那幾張照片，"
            "Flipic Lens 則直接讀取整個資料夾：按兩下任一張圖就能用 → ← 方向鍵一路翻到底，支援 46+ 種影像格式與相機 RAW。"
            "按 I 立刻查看 EXIF 拍攝參數與地圖、一鍵複製圖中文字、製作拼圖與批次列印，整理完直接分享到 IG 或 Threads；"
            "若你有攝影挑片需求，也支援按住 0 檢查 100% 對焦、按 P 標記保留，並將 1–5 星評分寫入 Lightroom 標準 XMP。"
        ),
        "deck_hint": "這就是 Flipic Lens 實際的視窗介面。直接按鍵盤 <kbd>←</kbd><kbd>→</kbd> 試試翻頁",
        "deck_alt": "Flipic Lens 正在顯示資料夾中的第 {n} 張照片",
        "prev": "上一張",
        "next": "下一張",
        "features": [
            (
                "filmstrip.webp",
                "Flipic Lens 底部縮圖底片條與方向鍵翻頁介面",
                "記憶卡直接開圖翻頁，免匯入",
                "<p>在資料夾裡按兩下任一張照片，按 <kbd>→</kbd> 看下一張、按 <kbd>←</kbd> 回上一張。點一下右上角 <kbd>⇅</kbd>（或按右鍵 › 排序方式），隨時切換「同 Finder 順序」、名稱、拍攝日期、加入日期、檔案大小或星等；底部縮圖底片條可用滑鼠滾輪或軌跡板自由橫向捲動，也能用滑鼠側鍵前後翻圖。</p>"
                "<p>軟體會在背景預先載入接下來幾張照片，外接硬碟或 exFAT SD 記憶卡的預覽圖也會自動快取到 Mac 內建 SSD，下次重新開啟或插回硬碟時接近本機速度。按下 <kbd>空白鍵</kbd>，視窗就會依照片長寬比自動貼合。</p>",
            ),
            (
                "zoom.webp",
                "Flipic Lens 在滑鼠游標處放大至 100% 檢查對焦",
                "按住 0，立刻檢查對焦",
                "<p>把滑鼠游標指到人物眼睛或任何需要合焦的位置，按住 <kbd>0</kbd> 就會以游標為中心放大到 100%，有沒有準焦一眼看穿；放開即回到整張預覽。雙指捏合與滑鼠滾輪縮放同樣以游標為中心。</p>"
                "<p>連拍裡分不出哪一張更銳利？按 <kbd>C</kbd> 兩張並排比對（按 <kbd>⇧C</kbd> 四張並列）；縮放與拖曳會同步連動，直接對照同一個細節位置。</p>",
            ),
            (
                "inspect-suite-en.webp",
                "Flipic Lens 單張檢視疊層套件：左下角即時 RGB 直方圖、紅色過曝斑馬紋、青色峰值對焦、綠色相機對焦框與頂部工作台和快速排序列",
                "直方圖、過曝警示、峰值對焦與相機對焦框",
                "<p>匯入修圖軟體之前，先把技術細節檢查到位：按 <kbd>H</kbd> 開啟即時 RGB 與亮度直方圖（附暗部／亮部裁切比例），按 <kbd>J</kbd> 顯示紅色過曝與藍色暗部斑馬紋，按 <kbd>K</kbd> 開啟青色峰值對焦，按 <kbd>A</kbd> 疊加相機拍攝時的自動對焦框。</p>"
                "<p>支援讀取 EXIF SubjectArea、XMP MWG-RS，以及 Sony、Fujifilm 原廠 MakerNotes 對焦資訊，旋轉 90° 時所有疊層也會精準對齊。這四項檢視工具全部免費。</p>",
            ),
            (
                "settings-en.webp",
                "Flipic Lens 設定視窗與可自訂快速鍵介面",
                "星等評分與色彩標籤，Lightroom 直接讀得到",
                "<p>按 <kbd>1</kbd> 到 <kbd>5</kbd> 評星（預設再按一次相同數字可清除，亦可在設定中關閉以防誤觸），按 <kbd>6</kbd> 到 <kbd>9</kbd> 標記紅、黃、綠、藍色彩標籤，按 <kbd>P</kbd> 標記保留。星等與色彩標籤皆寫入標準 XMP（包含 <code>xmp:Label</code>），Lightroom、Adobe Bridge 與 Capture One 都能直接讀取；JPEG 與 HEIC 僅更新中繼資料而不重新壓縮，相機 RAW 則寫入同名的 .xmp 附屬檔。</p>"
                "<p>挑完之後，按 <kbd>⇧P</kbd> 只顯示已標記照片，或篩選出特定星等以上，再按 <kbd>⇧⌘E</kbd>，選擇「目前篩選結果」即可整批複製到另一個資料夾。所有快速鍵都能在「設定」裡自由修改。</p>",
            ),
            (
                "cleanup-en.webp",
                "Flipic Lens 清理模式自動將相似連拍分組並標示最清晰的一張",
                "連拍、閉眼與手震模糊，自動幫你找出來",
                "<p>活動收工後，按 <kbd>⇧⌘K</kbd> 進入「清理模式」。Flipic Lens 會完全在你的 Mac 本機掃描資料夾，自動將相似連拍、完全重複、人物閉眼與模糊失焦的照片分組，並在每組連拍中標出最清晰的一張作為保留建議。</p>"
                "<p>去留完全由你決定。在你點下「移至垃圾桶」之前不會刪除任何檔案，誤刪也能立刻按 <kbd>⌘Z</kbd> 還原。同名的 RAW 與 JPG 檔案會成對一起處理。</p>",
            ),
            (
                "exif.webp",
                "Flipic Lens 右側照片資訊面板，顯示相機、鏡頭與曝光參數",
                "需要時再叫出完整拍攝資訊",
                "<p>平時視窗裡只留純粹的照片。按下 <kbd>I</kbd> 即可在右側展開相機機身、鏡頭、快門、光圈、ISO、拍攝日期、IPTC 圖說與色彩描述檔；照片會順勢向左滑移，絕不遮擋畫面。按 <kbd>Esc</kbd> 即可收合。</p>"
                "<p>含有 GPS 座標的照片附帶一張小地圖，只有在你主動點擊「顯示地圖」時才會載入，並自動修正中國大陸拍攝照片的座標偏移。在 HDR 螢幕上，iPhone 拍攝的 HDR 照片也能以真實 HDR 顯示。</p>",
            ),
            (
                "exif-frame-en.webp",
                "Flipic Lens 為聖托里尼照片套用白色博物館邊框 EXIF 相框，底部自動排版 SONY ILCE-7M4、FE 35mm F1.4 GM 與 35mm f/8 1/2000s ISO 100",
                "一個快速鍵，套用 EXIF 參數相框",
                "<p>按 <kbd>⇧B</kbd> 即可為照片加上適合 Instagram、作品集或輸出預覽的質感邊框；勾選「照片資訊」後，底部會自動排版機身型號、鏡頭、焦段、光圈、快門、ISO 與日期。</p>"
                "<p>可選擇原比例均勻留白，或 4:5、1:1、16:9 等社群比例預設，搭配白底、黑底、背景模糊或自訂底色，文字對比度會自動調整。單張儲存、匯出（⌘S）、批次轉檔與 Pro 匯出預設組皆可套用，完全免費。</p>",
            ),
        ],
        "film_feature": (
            "film-en.webp",
            "Flipic Lens 底片色調面板：呈現目前照片的十款色調縮圖，以及強度、顆粒與光暈滑桿",
            "幫照片套上底片色調",
            "<p>按 <kbd>⇧F</kbd> 開啟「底片色調」面板，每個縮圖都會即時套用在目前的照片上，點一下即可切換。內建十款色調：暖調人像、日常暖色、濃郁正片、清爽薄荷、細膩鮮豔、電影夜景、低飽和紀實灰，以及三款黑白風格。</p>"
            "<p>下方提供「強度」、「顆粒」與「光暈（Halation）」三支滑桿。翻頁時色調會保持開啟，方便一口氣瀏覽整組照片的氛圍。按住 <kbd>\\</kbd> 檢視原圖，按 <kbd>G</kbd> 開關效果，按 <kbd>,</kbd> 與 <kbd>.</kbd> 切換上一款與下一款色調。</p>"
            "<p>預覽僅套用在畫面上，完全不會更動原始檔案。想保留成果時點選「另存副本…」，相機參數、圖說與地點資訊都會一併保留。匯出、批次轉檔與匯出預設組也能整批套用底片色調。影片、動態圖片與 HDR 照片會保持原樣。</p>"
            "<p>「暖調人像」與「經典黑白」永久免費；其餘八款色調與自訂 .cube 3D LUT 匯入屬於 Pro 功能，下載附帶的 7 天試用期間皆可完整體驗。</p>",
        ),
        "wm_feature": (
            "wm-editor-en.webp",
            "Flipic Lens 匯出浮水印設定視窗：在範例證件照上即時預覽斜向滿版文字浮水印",
            "為匯出的副本加上浮水印",
            "<p>需要傳送證件影本，或是給客戶搶先看毛片？匯出副本時直接疊加浮水印：可輸入文字，或使用自己的 Logo 圖檔，支援斜向滿版平鋪或九宮格單點擺放，大小、透明度、顏色與旋轉角度皆可微調。</p>"
            "<p>內建三組起手範本：「僅供驗證使用」、「校稿預覽」與「攝影師簽名」。文字浮水印支援自動遞增編號 <code>{index}</code>，方便客戶看樣挑片；也可以臨時輸入單次專用文字，不影響原本儲存的浮水印範本。</p>"
            "<p>在匯出（⌘S）、批次轉換格式，以及 Pro 匯出預設組中都能直接套用，或透過「檔案 › 匯出並加浮水印…」一步完成。原始檔案絕不會被改動，影片與動態圖片會自動略過。提醒：浮水印能提高盜用門檻，但無法百分之百防止移作他用，重要證件或資料請勿僅依賴浮水印防護。</p>",
        ),
        "more_title": "更多實用功能",
        "more": [
            (
                "直接選取並複製照片裡的文字（免費）",
                "開啟照片即自動辨識畫面中的文字：拖曳即可選取、複製或查詢，也能按右鍵 ›「複製影像中所有文字」一次取回整頁。針對截圖、掃描檔與表格，可在「設定 › 檢視 › 文字」下載約 13 MB 的選用辨識模型以大幅提升準確度，表格貼進 Numbers 或 Excel 仍會保留欄位結構。所有辨識皆於 Mac 本機完成，不上傳任何照片。",
            ),
            (
                "快速排序（⇅）與自由捲動底部底片條",
                "無論在看圖視窗右上角（或右鍵 › 排序方式）還是 Pro 工作台的全部 5 種檢視模式，都能透過 ⇅ 隨時切換「同 Finder 順序」、名稱、拍攝日期、加入日期、檔案大小或星等。底部縮圖底片條可用滑鼠滾輪或軌跡板自由橫滑瀏覽，不會打斷目前檢視的大圖（點任一縮圖才切換，或用滑鼠側鍵 3/4 翻頁）。",
            ),
            (
                "偵測並修復錯誤的圖片副檔名（免費）",
                "把 PNG 或 WebP 存成 .jpg 常會導致 Finder 縮圖破圖或 Photoshop 無法開啟。Flipic Lens 開圖時會在頂部橫幅與照片資訊中即時提醒，透過「工具 › 修復錯誤副檔名…」只需幾毫秒即可掃描整個資料夾，支援無損改回正確副檔名（同步更新 .xmp/.MOV）或轉成真正的 JPEG（透明背景自動鋪白）。",
            ),
            (
                "exFAT 與外接硬碟冷啟動深度加速",
                "針對外接傳統硬碟、exFAT SD 記憶卡與網路磁碟：採用 POSIX 循序大區塊讀取、單磁碟優先序列 I/O、僅掃描 RAW 前 4 MB 讀取內嵌預覽、零 Finder 標籤／AppleDouble 額外尋道，外加 500 MB 本機 Mac SSD 預覽與縮圖快取（可在「設定 › 檢視」開關或清除）。",
            ),
            (
                "中國大陸拍攝照片也精準對齊的地點地圖",
                "按 I 檢視照片資訊時，含 GPS 座標的照片可顯示拍攝地點。在中國大陸拍攝的照片會自動轉換為當地地圖採用的座標系，標記不再偏移幾百公尺；台灣、香港、澳門與全球其他地區無須轉換原本即準確。地圖只會在你主動要求時才載入。",
            ),
            (
                "看圖視窗四張比對、工作台 2–9 張比對與批次匯出",
                "在看圖視窗按 ⇧C 即可四張連拍同步縮放拖曳比對；Pro 工作台更支援一次選取 2 到 9 張照片進行自適應多格比對，並與右側照片資訊卡片即時連動。看圖視窗與工作台皆支援 ⌘A 全選與批次匯出為（⌘S）、調整尺寸、加浮水印與套用匯出預設組。",
            ),
            (
                "直接送進你的修圖軟體",
                "按 ⌘E 即可用 Photoshop、Lightroom 或 Capture One 開啟目前照片；若資料夾內有同名 RAW 檔，會自動開啟 RAW。",
            ),
            (
                "RAW 與 JPG 合併為一張（Pro）",
                "習慣用 RAW + JPG 雙格式拍攝？同名的兩個檔案會合併顯示為一張，按 V 鍵隨時切換檢視。評星、標記與刪除皆一次套用到成對檔案。",
            ),
            (
                "依客戶檔名清單快速挑圖（Pro）",
                "直接從 LINE、WhatsApp 或 Email 貼上客戶傳來的雜亂檔名或末四碼清單（「照片 › 依檔名清單挑圖…」），自動跨副檔名（.JPG → .ARW）與 RAW+JPG 成對配對，一鍵篩選、標記或匯出原圖。",
            ),
            (
                "匯入自訂 .cube 3D LUT（Pro）",
                "在底片色調面板（⇧F）中直接匯入來自 Sony、Fujifilm、DaVinci Resolve 或 Adobe 的 17/33/64/65 點 .cube 3D LUT，完整支援即時縮圖、強度滑桿、匯出與預設組。",
            ),
            (
                "修圖前後對照（Pro）",
                "將修完匯出的成品與原始檔疊合檢視：按住 \\ 看原圖，放開看修圖後效果。",
            ),
            (
                "依星等分裝資料夾（Pro）",
                "挑片完成後，一鍵依照星等把照片分類到各星等子資料夾，或看圖時按 ⌥1 到 ⌥9 快速複製／移動到常用資料夾。",
            ),
            (
                "視窗釘選置頂與快速分享",
                "點一下右上角圖釘即可讓視窗固定在最上層，修圖或繪圖時當作參考圖超方便。分享按鈕支援直接透過 AirDrop、訊息或郵件傳送照片。",
            ),
            (
                "幻燈片播放",
                "每張停留時間可設 1 到 10 秒，淡入淡出轉場長度可調。點擊畫面即可暫停，暫停時照常能翻頁與評星。",
            ),
            (
                "HEIC 批次轉 JPG",
                "把整個資料夾的照片一次轉成 JPEG、PNG 或 HEIC。自由指定輸出資料夾，絕不覆寫同名檔案、不更動原圖，轉檔途中隨時可取消。",
            ),
            (
                "成對 JPG + RAW 無損 90° 旋轉、裁切與水平校正",
                "90° 旋轉只改寫方向標籤，涵蓋 JPEG、HEIC 與 20 種相機 RAW（含 Canon .CR3），零重新編碼耗損。若資料夾同時存在成對的 JPG/HEIC 與 RAW，覆寫儲存 90° 旋轉會自動同步兩者。按 ⇧R 進行裁切與水平拉直（RAW 裁切另存為 JPEG，不動原 RAW）。",
            ),
            (
                "讀取檔案內嵌的 IPTC 圖說",
                "按 I 即可在照片資訊面板最上方檢視寫入檔案中的標題與圖說（IPTC），下方接著顯示作者、署名、版權、地點與關鍵字；文字皆可選取複製。按 ⇧I 切換「精簡」與「全部」資訊。Flipic Lens 僅讀取而不修改 IPTC 欄位。",
            ),
            (
                "一鍵翻譯照片圖說",
                "當圖說語言與介面語言不同時，下方會自動出現「翻譯」按鈕，將譯文顯示在原文下方。採用 macOS 內建本機翻譯引擎，資料不外傳，需 macOS 15 或更新版本。",
            ),
            (
                "EXIF 範本批次重新命名與影片附屬檔同步",
                "支援 {date}、{time}、{camera}、{focal}、{name}、{seq} 等 EXIF 變數、5 組預設範本與即時預覽（輸入純前綴也會自動流水編號）；刪除、移動、複製與重新命名時，自動同步 .xmp／.MOV 以及 DJI（.LRF/.SRT）、GoPro（.LRV/.THM）、Sony（.XML）影片附屬檔。匯出前會先顯示預估檔案大小。",
            ),
            (
                "匯出限制尺寸、移除 GPS 與機身序號",
                "匯出（⌘S）與批次轉檔可限制長邊像素、指定目標檔案大小（MB）並轉換為 sRGB 色彩空間。預設保留拍攝參數，GPS 座標與相機／鏡頭序號則可獨立勾選移除，保護隱私。",
            ),
            (
                "色彩標籤（XMP + Finder 同步寫入）",
                "按 6、7、8、9 分別標記紅、黃、綠、藍標籤，再按一次清除。同時寫入 Finder 標籤與標準 xmp:Label，Lightroom 與 Capture One 皆可讀取。",
            ),
            (
                "縮圖列右鍵快捷選單",
                "在底部縮圖列選取單張或多張照片按右鍵，即可直接送進預設修圖軟體（已設定編輯器時首項會顯示軟體名稱與張數）；也支援「打開檔案的應用程式」、評星、標籤、標記、複製、分享與移至垃圾桶。",
            ),
            (
                "裁切工具自動記憶長寬比",
                "下次開啟裁切時會延續上次完成使用的比例，在橫幅照片套用的 3:2 切到直幅照片時也會自動轉為 2:3。",
            ),
            (
                "匯出預設組（Pro）",
                "把常用的交片規格存成預設組，批次匯出一步搞定：格式、畫質、尺寸上限、目的地、檔名範本、底片色調／LUT、浮水印與 EXIF 相框通通記住，對應快速鍵 ⌥⌘1 到 ⌥⌘9。",
            ),
            (
                "多國語言介面",
                "內建 14 種介面語言，自動跟隨你的 macOS 系統設定。",
            ),
        ],
        "vs_title": "與 macOS 內建「預覽程式」的差別",
        "vs_head": ("", "預覽程式", "Flipic Lens"),
        "vs": [
            ("開一張圖後看下一張", "得回 Finder 先全選再開", "直接按 ← → 翻完整個資料夾"),
            ("在滑鼠游標處放大 100%", "沒有單一快速鍵", "按住 0"),
            ("Lightroom 讀得到的星等評分", "沒有", "按 1–5"),
            ("找出連拍、閉眼與模糊照片", "沒有", "內建清理模式"),
            ("成對處理 RAW 與 JPG", "沒有", "刪除、90° 旋轉與清理同步處理"),
            ("HEIC 批次轉 JPG", "可以，但得逐一操作匯出", "整個資料夾一次轉完"),
        ],
        "keys_title": "常用快速鍵",
        "keys": [
            ("← →", "上一張／下一張照片"),
            ("空白鍵", "視窗貼合照片比例"),
            ("0", "於游標處放大至 100%；按住即看、放開復原"),
            ("I / ⇧I", "照片資訊（精簡／全部）"),
            ("H / J / K / A", "直方圖／過曝警示／峰值對焦／相機對焦框"),
            ("⇧R / ⇧B", "裁切與拉直／EXIF 參數相框"),
            ("1–5", "1 到 5 星評分；再按一次清除（可於設定關閉）"),
            ("6–9", "紅、黃、綠、藍色彩標籤（XMP + Finder）"),
            ("C / ⇧C", "2 張或 4 張同步並排比對"),
            ("⌘E", "用外部修圖軟體開啟"),
            ("⇧⌘K", "開啟清理模式"),
            ("⇧F", "底片色調與 .cube 3D LUT"),
            ("⌘⌫", "移至垃圾桶"),
            ("⌘,", "偏好設定；所有快速鍵皆可自訂"),
        ],
        "guides_title": "深度指南與評比",
        "faq": [
            (
                "Flipic Lens 是免費的嗎？",
                '看圖、評星、標記、篩選、匯出、清理模式與兩款底片色調皆永久免費，沒有廣告、不用註冊帳號，原始碼採 MIT 授權開源於 GitHub。另有選購的 <a href="/zh-hant/pro/">Pro</a> 升級，$12.99 一次買斷，每次下載皆附帶 7 天完整試用，主要新增重度批次工作台、其餘八款底片色調與專業工具；大多數使用者用免費版就綽綽有餘。',
            ),
            (
                "Flipic Lens 跟 App Store 上的「Flipic」是同一個 App 嗎？",
                "不是。Flipic Lens 原名為 Flipic（更早之前叫 PixDeck），是一款 Mac 攝影挑片軟體；App Store 上名為「Flipic: Photo Organizer」的是另一位開發者的 iPhone App。我們在 2026 年 11 月正式更名為 Flipic Lens 以作區隔，原本的下載連結、授權碼與偏好設定皆不受影響。",
            ),
            (
                "Mac App Store 上下載得到 Flipic Lens 嗎？",
                f'可以。直接在 <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a> 搜尋 Flipic Lens{store_former}即可免費下載（台灣、香港及海外地區皆已上架，僅中國大陸區暫未提供）。新安裝均內含 7 天免費 Pro 體驗，免付款免綁卡，第 8 天自動切回永久免費版；商店內 Pro 提供月費、年費訂閱或一次買斷，由 Apple 處理結帳。注意 App Store 版與官網版分開授權：flipic.app 的授權碼無法用於 App Store 版，在 App Store 購買的 Pro 也無法轉移至官網版。',
            ),
            (
                "下載安裝安全嗎？",
                "安裝檔皆以 Apple Developer ID 簽章並通過 Apple 公證，macOS 安裝時會自動驗證。Flipic Lens 不需要帳號，你的所有照片都只留在自己的 Mac 上。",
            ),
            (
                "它可以取代 Lightroom 來挑片嗎？",
                "挑片可以，修圖不行。你可以先在 Flipic Lens 快速翻頁、檢查對焦、評星、標記並刪除廢片，之後再匯入 Lightroom 或 Capture One，星等與標籤都會自動帶入。修圖交給你原本習慣的工具就好，隨時按 ⌘E 就能直接送過去。",
            ),
            (
                "Flipic Lens 跟 Adobe Bridge、Photo Mechanic 或 Lightroom 有什麼不同？",
                'Adobe Bridge 強在素材與中繼資料管理，Photo Mechanic 專精高速讀卡匯入、IPTC 編目與交稿流程，Lightroom Classic 則是匯入型目錄與修圖核心。Flipic Lens 專注在「免建庫的第一輪高速挑片」：直接開啟資料夾翻頁、檢視對焦、評星標記與清理廢片，再把保留的照片交給修圖軟體。詳見<a href="/zh-hant/compare/">完整比較總覽</a>。',
            ),
            (
                "可以讀取照片裡儲存的圖說或 IPTC 資訊嗎？",
                '可以。按 I 即可在資訊面板最上方看到寫入檔案的標題（IPTC Headline）與圖說（IPTC Description），下方接著顯示作者、署名、版權、拍攝地點與關鍵字。文字皆可選取複製，圖說中的網址也能直接點擊，按 ⇧I 可在「精簡」與「全部」之間切換。當圖說語言與介面不同時，下方會出現「翻譯」按鈕，使用 macOS 內建本機引擎直接翻譯（不傳送至伺服器，需 macOS 15 或更新版本）。Flipic Lens 僅讀取而不編輯 IPTC。詳細步驟請參考<a href="/zh-hant/guides/read-iptc-caption-mac/">在 Mac 上讀取 IPTC 圖說指南</a>。',
            ),
            (
                "為什麼某些照片在地圖上的定位會偏移幾百公尺？",
                "中國大陸地圖採用與標準 GPS 不同的座標系，若直接把照片裡的 GPS 數值標上去，位置會偏移數百公尺。Flipic Lens 會自動為中國大陸拍攝的照片轉換座標再放上圖釘，開啟 Apple「地圖」時也會同步修正；畫面上顯示的經緯度文字仍保留照片原始數值。",
            ),
            (
                "在 Mac 上開了一張照片，要怎麼直接看下一張？",
                "用 Flipic Lens 按兩下打開資料夾裡的任一張照片，直接按右方向鍵看下一張、左方向鍵看上一張，就能順暢翻完整個資料夾。",
            ),
            (
                "怎麼把 Flipic Lens 設成 Mac 預設看圖軟體？",
                "開啟「設定」（⌘,），在「一般」分頁點選「設為預設看圖軟體」，即可一次將常見圖片格式與各家相機 RAW 關聯至 Flipic Lens。",
            ),
            (
                "可以一次用格狀檢視看很多張照片嗎？",
                "免費版提供可自由捲動的底部底片條，以及單張直方圖（H）、過曝斑馬紋（J）、峰值對焦（K）、相機對焦框（A）與快速排序（⇅）。Pro 則額外提供「工作台」（⌥⌘B）：每場拍攝獨立成一個專案、支援可收合側邊欄（⌃⌘S）、即時各星等張數統計、含底片條（T）與 2–9 張多圖比對在內的 5 種檢視模式，以及右側單一畫面完整呈現的照片資訊卡（I）；每次下載皆附 7 天試用。",
            ),
            (
                "照片放在外接硬碟裡，開啟速度會不會很慢？",
                '針對外接硬碟、SD 記憶卡與網路磁碟，Flipic Lens 會把螢幕解析度的預覽圖與縮圖快取到 Mac 內建 SSD（上限 500 MB，自動 LRU 清理，可在「設定 › 檢視 › 外接磁碟」開關或清除），讀取 RAW 時僅掃描前 4 MB 檔頭抽取內嵌預覽，並在慢速儲存裝置自動切換為單通道循序 I/O。重新開啟或再次接上硬碟時瀏覽速度接近本機，放大至 100% 則一律讀取原始檔。詳見<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟評比指南</a>。',
            ),
            (
                "支援哪些圖片與 RAW 格式？",
                "支援 JPEG、PNG、HEIC、WebP、動態 GIF、TIFF、AVIF、JPEG XL（需 macOS 14 或更新版本），以及 Sony、Canon、Nikon、Fujifilm 等主流數位相機 RAW 格式。",
            ),
            (
                "Intel 晶片的舊款 Mac 能跑嗎？",
                "可以。Flipic Lens 為 Apple 晶片與 Intel 通用版，只要系統為 macOS 12 或更新版本即可執行。",
            ),
        ],
        "wm_faq": [
            (
                "匯出照片時可以加浮水印嗎？",
                "可以，而且這項功能完全免費。在「匯出」（⌘S）或「批次轉換格式」裡挑選浮水印，或直接從「檔案 › 匯出並加浮水印…」操作。支援文字或自訂圖檔，可斜向滿版平鋪或放在九宮格任一角落，大小、透明度、顏色與角度都能微調。原檔絕不會被更動，影片與動態圖片會自動跳過。浮水印能增加盜用難度，但無法完全杜絕。",
            ),
        ],
        "end": "下載 Flipic Lens",
    }

    HOME_PRO = (
        "免費版夠用嗎？",
        "夠用。上面介紹的看圖、檢視疊層、星等評分、EXIF 相框與批次工具全部免費，以後也不會改為付費。如果你經常一場活動就要挑幾百甚至上千張照片，可以參考 Pro：一次買斷就能解鎖 5 檢視模式工作台（含 2–9 張多圖比對與右側固定照片資訊卡）、一鍵放大至雙眼、依客戶檔名清單挑圖、自訂 .cube 3D LUT、其餘八款底片色調與匯出預設組。",
        "/zh-hant/pro/",
        "看看 Pro 多了哪些功能",
    )

    WAITLIST = {
        "h": "想要 Windows 版本？",
        "p": "Flipic Lens 目前只有 Mac 版，暫時沒有 Windows 版本，也沒有開發承諾。如果你會想在 Windows 上使用，可以留下 Email；如果登記的人夠多，我們就會動手開發，並在完成時只寄一封通知信給你，不會將信箱用於其他用途。",
        "label": "電子郵件",
        "ph": "你的 Email",
        "btn": "上架時通知我",
        "link": "用 Windows 嗎？",
        "sending": "傳送中",
        "ok": "收到了！若未來推出 Windows 版會通知你。",
        "invalid": "這個 Email 格式看起來不太對，請檢查後再試一次。",
        "error": "剛剛送出失敗了，請稍後再試一次。",
        "busy": "今天登記的人數太多了，請明天再試。",
        "nojs": "需要開啟瀏覽器的 JavaScript 才能送出表單。",
    }

    VOICES = {
        "title": "使用者的真實評價",
        "note": '整理自簡體中文使用者的真實回饋，原文請見<a href="/#voices" hreflang="zh-CN">簡體中文頁面</a>。',
        "items": [
            (
                "之前跟作者回饋了幾個功能想法，兩三天就更新上線了，真的超猛！……對攝影師或設計師來說，這大概是目前找得到最好用又免費的看圖軟體了。",
                "小紅書使用者的推薦貼文",
            ),
            (
                "我覺得這款軟體已經很接近完美了，想不太到有什麼特別需要改進的地方。",
                "攝影師",
            ),
            (
                "你寫的這款軟體是我用過最強的。",
                "新聞工作者",
            ),
            (
                "我外接硬碟裡的 17 萬張照片直接打開，居然完全不卡，太誇張了。",
                "在外接硬碟存放 17 萬張照片的使用者",
            ),
            (
                "根本就是強化版的 Windows Picasa 內建看圖器。",
                "小紅書使用者",
            ),
            (
                "非常精簡好用，除了旋轉跟裁切，滑鼠滾輪就可以縮放照片，整個軟體裝好才 11.5 MB。",
                "小紅書使用者的推薦貼文",
            ),
        ],
    }

    PRO = {
        "path": "/zh-hant/pro/",
        "title": "Flipic Lens Pro：專為大量挑片打造的批次工作台",
        "desc": "多數人用免費版 Flipic Lens 就已足夠。Pro 新增多專案工作台、一鍵放大至雙眼、以畫面內容或圖片文字搜尋、修圖前後對照等功能。一次買斷 ($12.99)，每次下載皆含 7 天試用。",
        "eyebrow": "為每場大量挑片的攝影師而設",
        "h1": "Flipic Lens Pro",
        "lede": "為每次得處理幾百、上千張照片的攝影師多準備的進階工具。一次買斷 ($12.99)，下載 Flipic Lens 即可完整試用 7 天。",
        "try": "免費下載並試用 7 天",
        "hero_alt": "Flipic Lens Pro 工作台：左側可收合拍攝專案側邊欄，中間底片條檢視搭配即時星等計數與 ⇅ 快速排序，右側照片資訊卡片單一畫面顯示 RGB 直方圖、相機鏡頭 EXIF 與地點地圖",
        "honest_title": "老實說，大多數人用免費版就夠了",
        "honest": [
            "看圖、RAW 秒開預覽、直方圖／峰值對焦／相機對焦框檢視、EXIF 參數相框、星等評分、標記、星等篩選、匯出到資料夾、並排比對與連拍閉眼清理全都是免費功能，原始碼以 MIT 開源，永遠不會變成付費牆。",
            "Pro 是為經常一次整理數百到數千張照片的重度挑片者準備的。如果你平常只是看看照片、偶爾挑幾張留念，根本用不上 Pro，真的不用買。Pro 的收入用來支持 Flipic Lens 持續開發維護，免費版也會同步持續更新。",
        ],
        "skip_title": "符合以下情況就不需要買 Pro",
        "skip": [
            "只是想按兩下照片，用方向鍵翻完整個資料夾",
            "偶爾給幾張照片評星、標記，再匯出到另一個資料夾",
            "整理手機裡存下來的重複或手震模糊照片",
        ],
        "workbench": {
            "h": "工作台：5 種檢視模式與單一畫面完整照片資訊卡",
            "body": [
                "獨立的工作視窗幫你管理每一場拍攝案（選單「視窗 › 工作台」，快速鍵 <kbd>⌥⌘B</kbd>）。左側把每個拍攝資料夾當作一個專案，支援釘選、分組、色彩標示與進度狀態（待挑片／挑片中／已交片），隨時按 <kbd>⌃⌘S</kbd> 收合側邊欄騰出完整螢幕。",
                "內建 5 種檢視模式：格狀、格狀 + 大圖預覽、底片條（<kbd>T</kbd> 鍵切換，底部縮圖列支援滑鼠滾輪與軌跡板自由橫滑）、單張與 2–9 張多圖比對。頂部即時統計 ★1–★5 張數並可一鍵精準篩星，<kbd>⇅</kbd> 隨時切換排序，點 <kbd>ⓘ</kbd> 或按 <kbd>I</kbd> 即可在右側固定展開完整照片資訊卡（RGB 直方圖、相機與鏡頭 EXIF、IPTC 翻譯與地圖一眼看完，窄視窗會自動切換為浮動層）。支援 <kbd>⌘A</kbd> 全選與批次匯出為（<kbd>⌘S</kbd>）、調整尺寸、加浮水印與套用匯出預設組。",
                "還可一鍵篩選已標記、閉眼、模糊或連拍：點選「閉眼」會單獨列出所有眨眼鏡頭並用橘框標出人臉。",
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "工作台篩選「閉眼」照片：只保留 4 張，每張閉眼的人臉都以橘色框標示",
        },
        "compare": {
            "h": "2 到 9 張照片並排比對",
            "body": "在工作台一次選取 2 到 9 張連拍，立即進入自適應滿版格狀比對（例如 5 張自動排成上 3 下 2，完全不浪費螢幕空間）。所有畫面同步縮放、同步平移，按 <kbd>E</kbd> 同時放大到人物雙眼；用 <kbd>Tab</kbd> 或方向鍵切換白框焦點格直接評星與標記，右側照片資訊卡與 RGB 直方圖也會即時跟著作用中的那張切換。",
            "img": "pro-compare-en.webp",
            "alt": "Flipic Lens Pro 工作台並排比對五張聖托里尼照片（上三下二滿版排列），右側固定照片資訊卡與白框作用中照片即時同步",
        },
        "eyes": {
            "h": "一鍵放大至人物雙眼",
            "body": "按下 <kbd>E</kbd> 直接放大到人物兩眼之間。繼續翻下一張時會停在相同位置，連拍人像時盯著眼睛就能一秒判別準焦。",
            "shots": [
                ("pro-eyes-fit.webp", "符合視窗大小的新娘全身人像", "整張檢視"),
                ("pro-eyes-zoom.webp", "按下 E 後直接放大至新娘雙眼", "按下 E 之後"),
            ],
        },
        "search": {
            "h": "用畫面內容搜尋照片",
            "body": [
                "按 <kbd>⌘F</kbd> 輸入「貓」、「海邊」或「夜景」，資料夾中符合條件的照片立刻篩出，底部縮圖條只保留命中結果。",
                "在「設定」一次性下載約 141 MB 的辨識模型後，還能搜尋特定品種或整句描述（中文搜尋效果最佳）。辨識全程在 Mac 本機執行，不上傳任何照片。",
            ],
            "img": "pro-search-en.webp",
            "alt": "在混雜貓、狗與美食的資料夾中搜尋貓，縮圖條僅留下貓咪照片",
        },
        "text": {
            "h": "用照片裡的文字找圖",
            "body": [
                "輸入「發票」、「會議紀錄」或「WiFi 密碼」，畫面中含有這些文字的照片立刻排在最前面。隨手拍下的菜單、公告或收據，不必一張張慢慢翻找。",
            ],
            "img": "pro-text-en.webp",
            "alt": "搜尋發票關鍵字，立刻找到紙本發票的照片",
        },
        "ba": {
            "h": "修圖前後對照",
            "body": "把原圖與修完後的成品精準疊合。按住 <kbd>\\</kbd> 檢視原圖、放開回到修圖版；也能拖曳分割線左右對比，或調整成品透明度。Flipic Lens 會依檔名自動配對，例如 IMG_1234.RAF 與 IMG_1234-Edit.jpg，或匯出資料夾裡的同名檔案。",
            "img": "pro-before-after-en.webp",
            "alt": "修圖前後分割檢視：左側為原圖，右側為更明亮冷調的修圖版本",
        },
        "film": {
            "h": "完整十款底片色調 + 自訂 .cube 3D LUT",
            "body": [
                "底片色調面板內建的十款風格中，「暖調人像」與「經典黑白」免費提供；其餘八款歸屬 Pro：日常暖色、濃郁正片、清爽薄荷、細膩鮮豔、電影夜景、低飽和紀實灰、柔和黑白與粗顆粒黑白。Pro 同時支援匯入自訂 3D <code>.cube</code> LUT（相容 Sony、Fujifilm、DaVinci Resolve 或 Adobe 匯出的 17/33/64/65 點格式，高於 64 點會自動重採樣）。7 天試用期間全部功能皆可測試。",
                "按 <kbd>⇧F</kbd> 開啟面板即可調整強度、顆粒與光暈，翻頁時效果維持開啟且不更動原檔。「另存副本」、匯出（⌘S）、批次轉檔與匯出預設組皆支援內建底片色調與匯入的 .cube LUT。",
            ],
            "img": "film-en.webp",
            "alt": "底片色調面板：十款即時風格縮圖與下方強度、顆粒、光暈滑桿",
        },
        "small_title": "還有這些進階細節",
        "small": [
            (
                "依客戶檔名清單挑圖",
                "直接把客戶從 LINE、WhatsApp 或 Email 傳來的雜亂檔名或末幾碼清單貼進「照片 › 依檔名清單挑圖…」，自動跨副檔名（.JPG → .ARW/RAW）與 RAW+JPG 成對配對，隨即篩選、全部標記或匯出原圖。",
            ),
            (
                "匯出預設組",
                "將常用的匯出規格儲存下來，批次交片一步到位，快速鍵為 ⌥⌘1 到 ⌥⌘9。除了格式、畫質、尺寸上限與檔名範本，預設組還能一併套用底片色調／LUT、EXIF 相框{wm}。",
            ),
            (
                "JPG 與 RAW 合併為單張檢視",
                "若相機同時記錄 JPG 與 RAW，同名配對會只顯示一張，總張數不再翻倍。按 V 即可在兩者間切換；評星、標記、匯出與刪除皆同步套用於整對檔案。",
            ),
            (
                "依星等自動分類資料夾",
                "評星結束後，一次將整個資料夾的照片複製或移動到「5 星」、「4 星」等星等子資料夾中。",
            ),
            (
                "常用資料夾捷徑",
                "最多預設 9 個目的地資料夾，看圖時直接按 ⌥1 到 ⌥9 就能把目前照片複製或移過去。",
            ),
            (
                "一鍵刪除未挑中的照片",
                "完成標記或評星後，把所有未入選的照片一次移至垃圾桶；若反悔隨時可以還原放回。",
            ),
            (
                "一次將多張照片送進修圖軟體",
                "將篩選出來的多張保留照片一次在 Lightroom、Photoshop 或 Capture One 開啟，有同名 RAW 時優先開啟 RAW。",
            ),
            (
                "自訂連動同名附屬檔",
                "自訂複製、移動或刪除照片時一併跟隨的同名附屬檔，例如 .xmp、.dop、.pp3 調整檔，或是成對的 JPG 與 RAW。",
            ),
        ],
        "buy": "購買 Pro",
        "price_note": "一次買斷 ($12.99)，包含後續更新。結帳完成立即取得授權碼，免註冊帳號。授權碼限本人使用，最多可啟用於你自己的 2 台 Mac。",
        "trial": "每次下載皆附 7 天完整試用；試用期滿後所有免費功能照常使用。",
        "free_title": "免費版與 Pro 比較",
        "free_head": ("功能", "免費版", "Pro"),
        "free_rows": [
            ("看圖、RAW 秒開、外接硬碟 SSD 快取、HDR、幻燈片", "有", "有"),
            ("直方圖 (H)、過曝警示 (J)、峰值對焦 (K)、相機對焦框 (A)", "有", "有"),
            ("星等評分、色彩標籤（XMP + Finder）、標記、篩選", "有", "有"),
            ("匯出到資料夾、EXIF 參數相框、並排比對、清理模式", "有", "有"),
            ("批次轉檔、EXIF 範本重新命名、浮水印與移除序號", "有", "有"),
            ("工作台（5 檢視模式、2–9 張比對、照片資訊卡）", "", "有"),
            ("一鍵放大至人物雙眼", "", "有"),
            ("依畫面內容或圖片文字搜尋照片", "", "有"),
            ("依客戶檔名清單挑圖", "", "有"),
            ("修圖前後對照", "", "有"),
            ("合併顯示 JPG 與 RAW", "", "有"),
            ("依星等分裝至子資料夾", "", "有"),
            ("常用資料夾捷徑 ⌥1–⌥9", "", "有"),
            ("一次刪除未挑中的照片", "", "有"),
            ("批次送進修圖軟體", "", "有"),
            ("自訂連動同名附屬檔", "", "有"),
            ("底片色調：暖調人像、經典黑白", "有", "有"),
            ("底片色調：其餘八款 + 自訂 .cube 3D LUT", "", "有"),
            ("匯出預設組", "", "有"),
        ],
        "faq": [
            (
                "購買後要怎麼啟用？",
                "付款完成頁會直接顯示你的授權碼與「在 Flipic Lens 中啟用」按鈕；也可以手動複製授權碼，貼入「Flipic Lens › 設定 › Pro」。",
            ),
            (
                "啟用後需要一直連網嗎？",
                "只有首次啟用需要連線，將授權碼綁定至這台 Mac（僅傳送訂單編號與裝置 ID 的雜湊值）。之後皆可離線使用並偶爾在連網時驗證；若連續離線超過 60 天，只要連網一次即可恢復。",
            ),
            (
                "一組授權碼可以用在幾台 Mac？",
                "限購買者本人使用，最多同時啟用於自己的 2 台 Mac。換新電腦時，在舊 Mac 的「設定 › Pro」停用即可釋出名額；若舊 Mac 已損壞無法開機，透過 App 內的「關於 › 回報問題」告知我們，我們會幫你解除綁定。",
            ),
            (
                "授權碼弄丟了怎麼辦？",
                '請前往<a href="https://pay.flipic.app/recover?lang=zh">找回授權碼</a>頁面，輸入付款 Email 與信用卡末四碼即可查詢。',
            ),
            (
                "我是從 Mac App Store 下載的，可以用官網買的授權碼嗎？",
                '不行。在 <a href="https://apps.apple.com/app/id6829623097">Mac App Store 版</a>中，Pro 必須透過 Apple App 內購買（月費、年費或一次買斷），與 flipic.app 官網授權碼各自獨立、無法互通。若想使用官網授權碼，請改下載本網站提供的版本。',
            ),
            (
                "Flipic Lens 還是開源軟體嗎？",
                "是的。核心看圖與挑片功能維持 MIT 開源授權，僅 Pro 專屬程式碼不包含在公開儲存庫中。",
            ),
        ],
    }

    GUIDES = [
        {
            "path": "/zh-hant/compare/",
            "title": "Mac 看圖與挑片軟體比較總覽",
            "short": "Mac 看圖軟體比較",
            "desc": "依收費模式與核心用途，一次比較 Flipic Lens、預覽程式、照片、Adobe Bridge、Photo Mechanic、FastRawViewer、XnView MP、ApolloOne、FlowVision 與 Lightroom Classic。",
            "summary": "一張看懂 Mac 各款看圖、挑片與圖庫管理工具的定位地圖",
            "body": (
                "<p>沒有任何一款軟體適合所有 Mac 攝影工作流程。這張總表是一份定位地圖：先依你手邊的工作挑選工具，再點進對應的深度評比。Flipic Lens 專注在直接開啟資料夾、用方向鍵快速挑片；如果你的工作重度仰賴圖庫管理、深度中繼資料、感光元件 RAW 原始資料分析或即時交稿，其他專業工具會更合適。</p>\n"
                "<table><thead><tr><th>軟體</th><th>收費模式</th><th>是否需匯入建庫</th><th>最適合的用途</th></tr></thead><tbody>"
                '<tr><td><a href="/zh-hant/">Flipic Lens</a></td><td>免費開源；可選一次買斷 Pro</td><td>免匯入，直接讀資料夾</td><td>免建庫快速挑片：方向鍵翻頁、XMP 星等、標記與本機清理模式。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/mac-preview-next-image/">預覽程式（Preview）</a></td><td>macOS 內建</td><td>無圖庫，單開檔案</td><td>快速檢視與標註少量圖片或 PDF，不適合整夾翻圖。</td></tr>'
                '<tr><td><a href="https://support.apple.com/guide/photos/welcome/mac">照片（Photos）</a></td><td>macOS 內建</td><td>需匯入照片圖庫</td><td>跨 Apple 裝置管理個人生活相簿，非攝影挑片工具。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/adobe-bridge-alternative-mac/">Adobe Bridge</a></td><td>免費</td><td>資料夾瀏覽；選用 Photo Downloader</td><td>中繼資料、關鍵字、Camera Raw 與 Adobe 生態批次作業。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/photo-mechanic-alternative-mac/">Photo Mechanic</a></td><td>付費授權（訂閱或買斷）</td><td>資料夾瀏覽；選用讀卡匯入；Plus 版附圖庫</td><td>高吞吐讀卡匯入、IPTC 編目、關鍵字與新聞／商業即時交稿。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/fastrawviewer-alternative-mac/">FastRawViewer</a></td><td>付費買斷</td><td>免圖庫，直接瀏覽資料夾</td><td>真實感光元件 RAW 直方圖、曝光寬容度檢查與峰值對焦。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/xnview-mp-alternative-mac/">XnView MP</a></td><td>個人與非商業免費；商業需付費</td><td>資料夾瀏覽；選用圖庫</td><td>超廣泛檔案格式支援、批次轉換與跨平台（含 Linux）作業。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/apolloone-alternative/">ApolloOne</a></td><td>免費版；付費 Max 版</td><td>免匯入，直接讀資料夾</td><td>Mac 原生中繼資料、HDR、堆疊、分割檢視與快速編修。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/flowvision-alternative/">FlowVision</a></td><td>免費開源（GPL-3.0）</td><td>資料夾瀏覽</td><td>瀑布流或格狀方式同時瀏覽大量圖片與影片。</td></tr>'
                '<tr><td><a href="/zh-hant/guides/cull-before-lightroom/">Lightroom Classic</a></td><td>訂閱制</td><td>必須匯入編目（Catalog）</td><td>完整 RAW 後製調色與長期商業圖庫管理。</td></tr>'
                "</tbody></table>\n"
                "<h2>一眼選出適合你的工具</h2>\n"
                "<ul>"
                "<li><strong>只想直接開資料夾快速挑片：</strong>選 Flipic Lens，免匯入且星等直接寫入標準 XMP。macOS 內建的「預覽程式」雖能開單張圖，卻無法自行翻完整個資料夾。</li>"
                "<li><strong>需要編寫中繼資料、關鍵字或 Adobe 批次流程：</strong>選 Adobe Bridge。</li>"
                "<li><strong>高壓截稿讀卡匯入、IPTC 與直接交稿：</strong>選 Photo Mechanic。</li>"
                "</ul>\n"
                "<p><strong>需要真實 RAW 直方圖與曝光診斷：</strong>選 FastRawViewer。<br>"
                "<strong>需要超多冷門格式、批次轉檔或跨 Linux：</strong>選 XnView MP。<br>"
                "<strong>需要 Mac 原生中繼資料、HDR、堆疊與快速編修：</strong>選 ApolloOne。<br>"
                "<strong>偏好瀑布流或格狀瀏覽圖片加影片：</strong>選 FlowVision。<br>"
                "<strong>需要完整調色與長期編目管理：</strong>選 Lightroom Classic。</p>\n"
                "<h2>Flipic Lens 涵蓋的範圍（更新至 1.0.86）</h2>\n"
                f"<p>Flipic Lens 直接讀取你開啟的資料夾、完全免匯入：按兩下任一張照片就能用方向鍵翻頁。按住 <kbd>0</kbd> 在滑鼠游標處放大至 100%，按 <kbd>C</kbd> 或 <kbd>⇧C</kbd> 進行 2 張或 4 張同步縮放比對，按 <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> 檢視直方圖、過曝警示、峰值對焦與相機對焦框；<kbd>1</kbd> 到 <kbd>5</kbd> 評星（可在設定中關閉「連按同星等鍵清除」以防誤觸）、<kbd>6</kbd> 到 <kbd>9</kbd>（含右側數字鍵盤）標記色彩標籤、<kbd>P</kbd> 鍵標記保留、<kbd>⇧D</kbd> 即時日期區間篩選，以及涵蓋評星、標籤、標記、旋轉與垃圾桶的完整時間軸 <kbd>⌘Z</kbd> 還原／<kbd>⇧⌘Z</kbd> 重做。「匯出到資料夾」支援獨立勾選特定 RAW／JPG 格式（例如只複製 CR3、ARW 或 JPG，預設連同 .xmp 附屬檔），並附上即時進度條與取消按鈕。在 exFAT／NTFS 外接硬碟上，5 萬張照片資料夾列出清單不到 1 秒，17 萬張照片在工作台約 2 秒開啟，並搭配 500 MB 本機 SSD 預覽快取。「清理模式」在 Mac 本機自動分組連拍、重複、閉眼與模糊。整個軟體約 {SIZE}，採 MIT 開源授權且照片全程留在本機。可選購一次買斷（$12.99）的 Pro 附 7 天試用，加入 5 檢視模式工作台、檔案類型 + 星等複合篩選、記憶星等計數、一鍵放大至雙眼、畫面內容／文字搜尋、依客戶檔名清單挑圖與自訂 .cube 3D LUT。</p>\n"
                '<p>實戰情境深度比較：<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟比較</a> · '
                '<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">多機位 RAW+JPG 挑片與指定格式匯出比較</a> · '
                '<a href="/zh-hant/guides/mac-photo-viewer-benchmark/">可重現的速度與記憶體基準測試</a>。</p>\n'
                "<h2>這張比較表未涵蓋的項目</h2>\n"
                "<p>各廠商的實際售價、新相機 RAW 支援度與外掛生態系都會隨時變動。本表僅整理收費模式與各軟體的核心定位，購買前請至官方網站確認最新資訊。若想看更詳細的項目對照，請點開上方各款軟體的專文評比。</p>\n"
                '<p>想看完整的 Mac 開源看圖工具清單，可參考<a href="/zh-hant/guides/open-source-image-viewers-mac/">Mac 開源看圖軟體列表</a>。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "在 Mac 上想直接挑一個資料夾的照片，該選哪一款？",
                    "如果你只想打開資料夾、方向鍵翻頁、檢查對焦與評星而不建庫，先從 Flipic Lens 開始最順手。若同一趟流程裡就需要大量編寫 IPTC 中繼資料、高速多卡匯入或長期編目管理，再選擇 Adobe Bridge、Photo Mechanic 或 Lightroom Classic。",
                ),
                (
                    "挑片之前一定要先匯入 Lightroom 嗎？",
                    "不用。你可以先在 Flipic Lens 完成第一輪挑片，只把留下來的照片匯入 Lightroom Classic，標準 XMP 星等評分與色彩標籤會自動跟著過去。",
                ),
                (
                    "這幾款軟體裡哪些提供格狀檢視？",
                    "Flipic Lens 的 Pro 工作台提供專案格狀檢視；Adobe Bridge、XnView MP、ApolloOne 與 FlowVision 也有格狀或縮圖模式。Flipic Lens 免費版則內建可自由捲動的底部縮圖底片條。",
                ),
                (
                    "為什麼比較表裡不列出各家具體價格？",
                    "因為各廠商的訂閱方案、地區定價與促銷經常異動，表格僅標示收費模式，最新價格與授權條款請以各家官網為準。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/zh-hant/guides/cull-large-photo-folders-exfat-mac/",
            "title": "10 萬張以上照片與 exFAT 外接硬碟 Mac 看圖挑片軟體評比（2026）",
            "short": "10 萬張照片與 exFAT 硬碟評比",
            "desc": "實測並比較 Flipic Lens、Photo Mechanic、Adobe Bridge、FastRawViewer 與 Lightroom Classic 在 Mac 上開啟 exFAT／NTFS 外接硬碟 5 萬至 17 萬張照片的表現。",
            "summary": "各大 Mac 挑片工具如何應對 exFAT 外接硬碟裡的 5 萬到 17 萬張照片",
            "body": (
                "<p>在 Mac 內建 SSD 裡放 200 張 JPEG，幾乎所有看圖軟體用起來都很流暢。但只要插上一顆存了 5 萬到 17 萬張照片的 exFAT 或 NTFS 外接硬碟，情況就完全不同：光掃描資料夾就卡死好幾分鐘、縮圖整片變黑，或還沒看到第一張照片，背景索引就把 USB 頻寬吃乾抹淨。</p>\n"
                '<p>這篇指南實際比較 <strong><a href="/zh-hant/">Flipic Lens</a>（1.0.84–1.0.87）</strong>、<strong>Photo Mechanic / Plus</strong>、<strong>Adobe Bridge</strong>、<strong>FastRawViewer</strong>、<strong>Lightroom Classic</strong> 與 <strong>macOS Finder</strong> 面對超大資料夾與外接硬碟時的機制差異，幫你挑出最適合整理歸檔或跨天大案的工具。</p>\n'
                "<h2>超大資料夾與外接硬碟能力橫向比較</h2>\n"
                "<table><thead><tr><th>項目</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic / Plus</th><th>Adobe Bridge</th><th>FastRawViewer</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>是否需建庫／匯入</td><td>否（直接開啟資料夾）</td><td>否（Plus 版提供 100 萬張以上選用圖庫）</td><td>否（直接開啟資料夾）</td><td>否（直接開啟資料夾）</td><td>是（必須先匯入編目）</td></tr>\n"
                "<tr><td>exFAT／NTFS 大資料夾列表速度</td><td>5 萬張不到 1 秒（移除逐檔路徑查詢）；15 萬張首張 0.2–0.3 秒顯示；17 萬張工作台約 2 秒開啟</td><td>讀取內嵌預覽極快；官方仍建議 10 萬張級資料夾放 SSD 或搭配 Plus 圖庫</td><td>資料夾瀏覽；Adobe 官方建議現行專案放本機 SSD 而非慢速外接碟</td><td>直接讀取資料夾與內嵌／RAW 預覽；付費授權</td><td>匯入後流暢，但初次匯入編目與建立預覽相當耗時</td></tr>\n"
                "<tr><td>外接硬碟預覽快取</td><td>內建 500 MB Mac 本機 SSD LRU 快取 + 4 MB RAW 檔頭快掃 + 單通道循序 I/O</td><td>可自訂磁碟快取、排序快取與記憶體快取（避免磁碟快取設過大拖慢啟動）</td><td>系統碟集中快取 + 可選匯出快取至外接資料夾</td><td>可自訂記憶體快取與 RAW 解碼執行緒數</td><td>預覽檔存放於編目旁（官方建議放本機 SSD）</td></tr>\n"
                "<tr><td>重開大資料夾時的星等計數</td><td>工作台直接記憶已讀取的星等計數並立即顯示；在 Lightroom／Bridge 改過星等會自動重讀更新</td><td>讀取 XMP／IPTC 中繼資料；Plus 版透過資料庫建立索引</td><td>從集中快取／資料夾快取與 XMP 讀取</td><td>依資料夾讀取 XMP 附屬檔</td><td>匯入編目後立即顯示</td></tr>\n"
                "<tr><td>10 萬張以上資料夾日期篩選</td><td>內建（<kbd>⇧D</kbd>）依修改／建立／加入日期與快速區間（今天、7 天、30 天、今年），即時完成</td><td>接觸表與 Plus 圖庫皆支援排序、篩選與搜尋</td><td>篩選面板（建立／修改日期、檔案類型、星等）</td><td>資料夾瀏覽與排序；官網未列出日期區間篩選</td><td>圖庫篩選列可依拍攝日期篩選</td></tr>\n"
                "<tr><td>背景 AI／文字掃描行為</td><td>內接碟超過 10,000 張或外接碟超過 3,000 張先詢問；支援僅掃描已篩選子集</td><td>官網未列出內建閉眼／模糊 AI 掃描</td><td>官網未列出內建閉眼／模糊 AI 掃描</td><td>官網未列出內建閉眼／模糊 AI 掃描</td><td>於「圖庫／匯入」視窗提供輔助挑片</td></tr>\n"
                f"<tr><td>收費模式</td><td>免費 MIT 開源核心；可選一次買斷 Pro（{SIZE}）</td><td>付費（訂閱或買斷）</td><td>免費</td><td>付費買斷</td><td>訂閱制</td></tr>\n"
                "</tbody></table>\n"
                "<h2>為什麼 exFAT 與 NTFS 外接硬碟會讓一般 Mac 看圖軟體卡死</h2>\n"
                "<p>2026 年底我們針對攝影師真實的 4 TB USB exFAT 硬碟（單夾多達 17 萬張照片，運行於 macOS 26 與 27）做深度除錯，抓出造成數分鐘凍結與黑畫面的四個系統層級元兇：</p>\n"
                "<ol>\n"
                "<li><strong>exFAT／NTFS 上的平方級目錄查找：</strong>只要在 macOS 目錄列舉時開啟跳過隱藏檔，或對每個檔案做路徑查詢（透過 <code>standardizedFileURL</code> 觸發 <code>statfs</code>、<code>faccessat</code>），非 APFS 檔案系統驅動程式就會針對每個條目從頭線性掃描一次——5 萬個檔案立刻暴增成 2 分鐘以上（17 萬張甚至拖到幾小時）。Flipic Lens 1.0.77–1.0.84 在看圖視窗與工作台全面拔除這些逐檔查詢，讓 5 萬張 exFAT 列表耗時從約 155 秒驟降至不到 1 秒（實測 0.34 秒）。</li>\n"
                "<li><strong>等整個資料夾掃完才顯示第一張圖：</strong>以前在 15 萬張資料夾裡點開一張照片得先卡死約 11 秒等清單掃完。現在 Flipic Lens 會在 0.2–0.3 秒內先亮出你點選的那張照片，其餘清單於背景無縫補齊；Pro 工作台開啟 17 萬張資料夾也只要約 2 秒。</li>\n"
                "<li><strong>對超大型外接碟自動啟動背景掃描：</strong>如果一開資料夾就對外接硬碟裡的 10 萬張圖跑閉眼、模糊、連拍或 OCR 文字掃描，任何 USB 硬碟都會直接塞爆。從 1.0.82 起，只要外接碟超過 3,000 張（內接碟超過 10,000 張），Flipic Lens 會先跳出詢問：你可以只掃描目前篩選出的子集——例如先按 <kbd>⇧D</kbd> 抓出最近 7 天或 3 星以上照片再掃——或乾脆跳過掃描。</li>\n"
                "<li><strong>部分 exFAT 磁碟在 macOS 下出現全零快取讀取：</strong>在較新的 macOS 版本上，某些外接 exFAT 硬碟明明檔案完好，作業系統檔案快取偶爾卻回傳整段全零位元組。Flipic Lens 1.0.80 起會自動偵測全零讀取並立即改用 <code>F_NOCACHE</code> 重讀，不再讓畫面憑空變黑。</li>\n"
                "</ol>\n"
                "<h2>每款工具各自的強項</h2>\n"
                "<ul>\n"
                "<li><strong>選 Flipic Lens：</strong>當你在 Mac 上插上一顆超大 exFAT／NTFS 備份碟或跨天活動資料夾，想在 2 秒內免建庫直接看圖，擁有 500 MB 自動本機 SSD 預覽快取、工作台星等記憶與瞬間完成的 <kbd>⇧D</kbd> 日期篩選，且偏好免費 MIT 開源軟體（可選一次買斷 Pro）時。</li>\n"
                "<li><strong>選 Photo Mechanic / Photo Mechanic Plus：</strong>當你在截稿壓力下高速讀卡匯入、批次套用 IPTC 圖說與關鍵字、直傳 FTP／線上相簿，或需要跨多顆硬碟建立百萬張級資產資料庫時。</li>\n"
                "<li><strong>選 Adobe Bridge：</strong>當你需要與 Camera Raw 緊密整合的免費瀏覽器、深度中繼資料／關鍵字範本與 Creative Cloud 批次自動化——並習慣把現行專案放在高速 SSD 或匯出資料夾快取。</li>\n"
                "<li><strong>選 FastRawViewer：</strong>當你最在意在進解馬賽克之前，直接檢視感光元件真實 RAW 直方圖與亮部拉回空間時。</li>\n"
                "<li><strong>選 Lightroom Classic：</strong>當你準備進入完整調色、遮色片與長期編目管理階段時；先用 Flipic Lens 完成第一輪挑片，既能把廢片擋在編目之外，又能透過標準 XMP 完整帶入星等評分。</li>\n"
                "</ul>\n"
                '<p>想看完整實測結果與終端機 <code>--bench</code> 重現指令，請見<a href="/zh-hant/guides/mac-photo-viewer-benchmark/">Flipic Lens 速度與記憶體基準測試</a>與<a href="/zh-hant/guides/fast-photo-viewer-external-hard-drive-mac/">外接硬碟開圖緩慢排解指南</a>；若常跑多機位婚禮或活動交片，也別錯過<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">Mac 多機位 RAW+JPG 挑片與指定格式匯出評比</a>。全系列十款工具對照請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "為什麼 5 萬張照片放在 exFAT 外接硬碟上，在 Mac 開起來這麼慢？",
                    "在 exFAT、FAT 與 NTFS 磁碟上，逐檔執行的路徑查詢（如 statfs、faccessat 或檢查隱藏檔屬性）會隨目錄檔案數線性膨脹，導致數萬張照片拖慢成好幾分鐘的 I/O 等待。移除逐檔路徑探測並將預覽快取至 Mac 內建 SSD 後，列出清單即可壓縮到 1 秒以內。",
                ),
                (
                    "Flipic Lens 真的能免建庫直接打開 17 萬張照片嗎？",
                    "可以。Flipic Lens 完全不匯入也不建立圖庫。在 15 萬張照片的資料夾裡按兩下任一張圖，0.2–0.3 秒就能先看到畫面、其餘清單在背景載入；Pro 工作台開啟 17 萬張照片也只需約 2 秒。",
                ),
                (
                    "接上 10 萬張的備份硬碟時，Flipic Lens 會不會自動亂跑 AI 閉眼或 OCR 掃描？",
                    "不會。只要內接硬碟超過 10,000 張或外接硬碟超過 3,000 張，Flipic Lens 一定會先跳出詢問，讓你選擇略過，或僅針對篩選後的子集（例如用 ⇧D 篩出最近幾天）進行掃描。",
                ),
                (
                    "如果我後來在 Lightroom 或 Bridge 改了星等，Flipic Lens 會顯示過期的舊星等嗎？",
                    "不會。雖然工作台會記住先前讀過的星等讓重開時立刻顯示各星等計數，但它會核對檔案與 .xmp 的修改時間戳記，外部改動過星等的照片會自動重新讀取更新。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/",
            "title": "Mac 多機位 RAW+JPG 挑片與指定格式匯出評比（2026）",
            "short": "多機位 RAW+JPG 挑片與匯出",
            "desc": "深入比較 Flipic Lens 1.0.87、Photo Mechanic、FastRawViewer、Adobe Bridge 與 Lightroom Classic 在多機位 CR3/ARW 篩選、指定 RAW/JPG + .xmp 匯出、色彩標籤、即時進度條與時間軸還原的表現。",
            "summary": "多機位 RAW+JPG 篩選、無損指定格式匯出、數字鍵盤標色與時間軸還原實戰對比",
            "body": (
                "<p>現在跑婚禮、演唱會或商業活動，幾乎不可能只帶單一機身。同一個資料夾裡常常混著 Canon <code>.CR3</code>、Sony <code>.ARW</code>、Fujifilm <code>.RAF</code> 與成對的 <code>.JPG</code> 或 <code>.HEIC</code>——挑完片之後，你可能得把<em>只有</em> 5 星的 Canon CR3（連同 <code>.xmp</code> 附屬檔）交給修圖師，同時另存一包純 JPG 給客戶搶先看毛片，而且一個位元組都不能重新壓縮。</p>\n"
                '<p>這篇評測針對攝影師每週都會撞上的挑片與交片細節，實測比較 <strong><a href="/zh-hant/">Flipic Lens</a>（1.0.83–1.0.87）</strong>、<strong>Photo Mechanic</strong>、<strong>FastRawViewer</strong>、<strong>Adobe Bridge</strong> 與 <strong>Lightroom Classic</strong>。</p>\n'
                "<h2>挑片與交片細節逐項對照</h2>\n"
                "<table><thead><tr><th>工作流程細節</th><th>Flipic Lens (1.0.87)</th><th>Photo Mechanic</th><th>FastRawViewer</th><th>Adobe Bridge</th><th>Lightroom Classic</th></tr></thead><tbody>\n"
                "<tr><td>依特定相機 RAW 格式 + 星等複合篩選</td><td>工作台將檔案類型（如 CR3、ARW、JPG）與星等、標記自由組合篩選</td><td>依副檔名、星等、色彩分類與標籤篩選排序</td><td>資料夾檢視搭配 RAW+JPEG 成對顯示；可依星等／標籤篩選</td><td>篩選面板以 AND 條件組合檔案類型、星等與色彩標籤</td><td>匯入後於「圖庫篩選器」依檔案類型／相機 + 星等／標籤篩選</td></tr>\n"
                "<tr><td>無損指定只匯出 RAW 或只匯出 JPG</td><td>「匯出到資料夾」僅列出目前選取範圍實際存在的格式與精確張數；可單獨勾選 CR3／ARW 並開關 <code>.xmp</code>，或只選 JPG／HEIC／PNG</td><td>Copy/Move Photos 對話框提供 RAW+JPEG 處理選項（成對／僅 RAW／僅 JPEG），自動帶上 <code>.xmp</code></td><td>複製／移動至 <code>_Selected</code> 或自訂資料夾，預設保持 RAW+JPEG 成對</td><td>先在篩選面板依格式過濾，再複製／移動所選檔案</td><td>匯出模組（原檔 + 設定可複製 RAW + <code>.xmp</code>）</td></tr>\n"
                "<tr><td>即時批次匯出進度條與取消</td><td>匯出到資料夾、依星等分裝與批次轉檔皆顯示張數、百分比、目前檔名與「取消」／<kbd>Esc</kbd></td><td>Copy/Move 與 Ingest 皆具任務進度視窗與取消按鈕</td><td>批次複製／移動具備進度顯示與停止按鈕</td><td>背景複製／匯出進度顯示</td><td>左上角進度條附 X 取消鈕</td></tr>\n"
                "<tr><td>色彩標籤與右側數字鍵盤</td><td>主鍵盤與數字鍵盤皆支援 6–9（紅／黃／綠／藍），看圖視窗與工作台皆可多選批次標色，同步寫入 XMP + Finder 標籤</td><td>可自訂快速鍵（支援數字鍵盤）寫入 XMP／IPTC 色彩分類</td><td>可自訂快速鍵寫入 XMP 色彩標籤</td><td>6–9 色彩標籤（XMP）</td><td>6–9 色彩標籤（編目／XMP）</td></tr>\n"
                "<tr><td>統一時間軸 <kbd>⌘Z</kbd> 還原與 <kbd>⇧⌘Z</kbd> 重做</td><td>看圖視窗與工作台皆採單一時間軸，涵蓋星等、色彩標籤、標記、旋轉與垃圾桶</td><td>支援標籤、評星與接觸表動作還原</td><td>支援中繼資料與淘汰移動還原</td><td>支援評星、標籤與檔案操作還原</td><td>編目完整還原／重做紀錄</td></tr>\n"
                "<tr><td>防止連按同一星等鍵歸零</td><td>「設定 › 檢視 › 評分」可選關閉（關閉後連按兩次 <kbd>2</kbd> 維持 2★；改以自訂的 0 星快速鍵或 <kbd>⌘Z</kbd> 清除）</td><td>連按同一星等鍵維持該星等（其他軟體預設按 0 歸零）</td><td>可自訂評星按鍵</td><td>按 1–5 設為該星等（Bridge 內建按 0 歸零）</td><td>按 1–5 設為該星等（Lightroom 內建按 0 歸零）</td></tr>\n"
                f"<tr><td>收費模式</td><td>免費 MIT 開源核心；可選一次買斷 Pro（{SIZE}）</td><td>付費（訂閱或買斷）</td><td>付費買斷</td><td>免費</td><td>訂閱制</td></tr>\n"
                "</tbody></table>\n"
                "<h2>Flipic Lens 1.0.83–1.0.87 新增的四個實戰細節</h2>\n"
                "<ol>\n"
                "<li><strong>依機身格式精準無損匯出（1.0.85）：</strong>無論在免費看圖視窗或 Pro 工作台，「匯出到資料夾」都會先掃描你選取的照片，只列出實際存在的格式與精確張數——例如在「僅 RAW」下方列出 <em>CR3 (142)</em> 與 <em>ARW (88)</em>，或在「僅 JPG」下方列出 <em>JPG / HEIC / PNG</em>。紀錄星等與標籤的同名 <code>.xmp</code> 附屬檔預設一併帶走，也可以一鍵取消勾選。搭配工作台新增的「檔案類型」篩選器，一秒就能抓出「5★ + CR3」直接交片。</li>\n"
                "<li><strong>看得到即時進度、隨時可安全中止（1.0.83）：</strong>把幾百張每張 60 MB 的 RAW 複製到客戶 SSD 再也不用盲等。匯出到資料夾、依星等分裝資料夾與批次轉檔全都顯示即時進度條，標明已完成張數、百分比與正在處理的檔名；按下「取消」（或 <kbd>Esc</kbd>）會等手中這張寫完就乾淨停下，不留半殘檔。複製 1–3 張小量檔案時則直接秒完成，不閃跳多餘視窗。</li>\n"
                "<li><strong>6–9 色彩標籤 + 數字鍵盤 + 統一時間軸 <kbd>⌘Z</kbd> / <kbd>⇧⌘Z</kbd>（1.0.83 &amp; 1.0.86）：</strong>看圖視窗與工作台現在都支援主鍵盤與右側數字鍵盤的 6（紅）、7（黃）、8（綠）、9（藍）快速標色，包含多選批次標色，並於縮圖與大圖顯示色點。所有評星、色彩標籤、標記、旋轉與刪除都進入同一條真實時間軸：先刪 A → 幫 B 打 2★ → 誤清 B → 按 <kbd>⌘Z</kbd>，會精準把 B 還原回 2★，絕不會意外把先前刪掉的 A 從垃圾桶拉出來。</li>\n"
                "<li><strong>可選開關的防連按誤清保護（1.0.83）：</strong>有些攝影師喜歡單手連按兩次 <kbd>2</kbd> 來取消評星，也有人在把一批 1★／2★ 照片統一改成 2★ 時不小心把原本 2★ 的保留片清成 0 星。現在到<strong>「設定 › 檢視 › 評分」</strong>就能關閉「再次按下相同星等鍵時清除評分」，兩種習慣都能兼顧。</li>\n"
                "</ol>\n"
                "<h2>該怎麼挑最順手的工具</h2>\n"
                "<ul>\n"
                "<li><strong>選 Flipic Lens：</strong>當你在 Mac 上處理多機位 RAW+JPG，需要免費免建庫挑片、指定 CR3／ARW／JPG + <code>.xmp</code> 無損匯出、即時可取消進度條、數字鍵盤 6–9 標色與安心的時間軸還原，並希望以一次買斷取得 Pro 工作台與檔案類型篩選時。</li>\n"
                "<li><strong>選 Photo Mechanic：</strong>當你同時需要多卡同步讀卡匯入（Ingest）、IPTC 變數代碼替換、結構化關鍵字與直傳 FTP／線上圖庫時。</li>\n"
                "<li><strong>選 Adobe Bridge：</strong>當你想要免費的 Adobe 生態瀏覽器、豐富的中繼資料範本、收藏集與直通 Camera Raw 的工作流程時。</li>\n"
                "<li><strong>選 FastRawViewer：</strong>當你在交付整理前，最優先需要檢查解馬賽克前的感光元件真實 RAW 直方圖與暗部拉回能力時。</li>\n"
                "<li><strong>選 Lightroom Classic：</strong>當你要進入完整 RAW 調色與長期編目管理——先用 Flipic Lens 篩出並匯出保留片再匯入，能讓 Lightroom 編目永遠保持輕巧乾淨。</li>\n"
                "</ul>\n"
                '<p>同時得面對外接硬碟裡 5 萬到 17 萬張舊檔？接著看<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟 Mac 軟體評比</a>，或前往<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>一次看完十款工具。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "Flipic Lens 可以從多機位混合資料夾裡，只匯出 Canon CR3 或只匯出 Sony ARW 嗎？",
                    "可以。從 1.0.85 起，「匯出到資料夾」會自動偵測選取範圍內實際存在的格式與張數，讓你單獨勾選 CR3、ARW 等個別 RAW 格式，並可選擇是否一併複製同名 .xmp 附屬檔。",
                ),
                (
                    "「匯出到資料夾」會重新壓縮我的 RAW 或 JPG 照片嗎？",
                    "不會。「匯出到資料夾」是原封不動逐位元組複製或移動原始檔案（並附上選用的 .xmp 附屬檔），附帶即時進度條與取消功能。只有在你主動使用「批次轉換格式」或「匯出為」時才會縮放或重新編碼。",
                ),
                (
                    "6–9 色彩標籤支援右側數字鍵盤，且 Lightroom 讀得到嗎？",
                    "可以。自 1.0.86 起，看圖視窗與工作台均支援主鍵盤與數字鍵盤的 6–9 鍵（單張或批次多選皆可），並同步寫入標準 XMP 色彩標籤與 Finder 標籤。",
                ),
                (
                    "怎麼防止連按兩次同一顆星等鍵時把評分歸零？",
                    "打開「設定 › 檢視 › 評分」，取消勾選「再次按下相同星等鍵時清除評分」即可。關閉後連按兩次 2 會保持 2 星不變；真的要清除星等時，請使用可在「快速鍵」裡自訂的「0 星」快速鍵，或按 ⌘Z 還原（請注意：0 鍵本身固定是放大至 100% 檢查對焦）。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-12-13",
        },
        {
            "path": "/zh-hant/guides/photo-mechanic-alternative-mac/",
            "title": "Photo Mechanic 的 Mac 免費輕量替代方案：Flipic Lens 挑片軟體",
            "short": "Photo Mechanic 替代方案",
            "desc": "Photo Mechanic 是功能極為完整的付費專業工具；如果你只需要在 Mac 上快速翻圖、檢查對焦、評星與標記，免費開源的 Flipic Lens 是更輕巧的選擇。",
            "summary": "專注於翻頁、檢查對焦、星等與標記的輕量免費選擇",
            "body": (
                '<p>Photo Mechanic 是 Camera Bits 推出的成熟付費專業看圖與編目工具，專為高吞吐讀卡匯入、挑片、IPTC 中繼資料與即時發稿而生，功能廣度遠遠大於 <a href="/zh-hant/">Flipic Lens</a>。但如果你平常最常做的只是打開資料夾、方向鍵翻頁、檢查對焦、評星與標記保留，Flipic Lens 就是為這個精簡目標打造的免費開源替代選擇。</p>\n'
                "<h2>Photo Mechanic 的核心強項</h2>\n"
                "<p>Photo Mechanic 是一套端到端的專業交稿流程。官方主打的功能包括：記憶卡還在匯入時就能同步邊挑片（Live Ingest）、高速接觸表瀏覽、完整的關鍵字與 IPTC 中繼資料範本、批次複製／刪除／重新命名、並排比對，以及直接匯出或上傳到各大線上圖庫與新聞伺服器；進階的 Plus 版本更提供跨硬碟的影像資料庫。</p>\n"
                "<p>這種全面性正是它的價值所在。如果你接商業或新聞案，需要在同一個工具內完成讀卡、填寫圖說關鍵字與交稿上傳，Photo Mechanic 依然是更完整的專業工具。它屬於付費軟體並提供試用期，最新授權價格請以 Camera Bits 官網為準。</p>\n"
                "<h2>Flipic Lens 專注做好的事</h2>\n"
                "<p>Flipic Lens 一切從資料夾開始，不碰圖庫。把記憶卡檔案複製到硬碟後，按兩下任一張照片，直接用 <kbd>←</kbd> <kbd>→</kbd> 翻完整個資料夾。沒有匯入步驟，也沒有編目要維護——承諾的範圍比 Photo Mechanic 小得多，而這是刻意為之的設計。</p>\n"
                "<p>挑片最關鍵的按鍵一個不少：按住 <kbd>0</kbd> 在滑鼠游標處放大到 100% 檢查對焦；按 <kbd>1</kbd> 到 <kbd>5</kbd> 評星、<kbd>P</kbd> 標記保留；按 <kbd>C</kbd> 兩張並排或 <kbd>⇧C</kbd> 四張並排，縮放與拖曳完全同步。免費的「清理模式」還會在 Mac 本機自動將相似連拍、完全重複、閉眼與模糊照片分組，最後由你確認刪除。看圖、評星、標記、並排比對與清理模式全部免費。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens 底部縮圖底片條與方向鍵翻頁介面" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens：打開一張照片，就能用方向鍵翻完整個資料夾。</figcaption></figure>\n'
                "<h2>兩者最關鍵的差別</h2>\n"
                f"<p>當工作需要自動化讀卡匯入、繁複的中繼資料編寫、關鍵字結構化與遠端交稿時，Photo Mechanic 明顯勝出。當你只想立刻打開資料夾——哪怕是 exFAT 外接硬碟裡 5 萬到 17 萬張照片——免建庫逐張判斷畫面時，Flipic Lens 更輕快直接。從 1.0.83–1.0.87 起，Flipic Lens 進一步補齊了依格式精選匯出 RAW／JPG（獨立勾選 CR3、ARW 或 JPG 並決定是否帶上 <code>.xmp</code> 附屬檔）、附取消鈕的即時批次匯出進度條、工作台檔案類型與日期區間（<kbd>⇧D</kbd>）篩選、支援數字鍵盤的 6–9 色彩標籤、統一時間軸 <kbd>⌘Z</kbd> 還原／<kbd>⇧⌘Z</kbd> 重做，以及防止連按同星等鍵歸零的設定開關。它可以檢視並翻譯檔案既有的 IPTC 標題與圖說，但不提供中繼資料編輯。Flipic Lens 僅支援 macOS（13 或更新版本），採 MIT 授權開源，安裝檔僅約 {SIZE}。</p>\n"
                '<p>Flipic Lens 並不是要全面取代 Photo Mechanic。如果你已經重度依賴 Photo Mechanic 的多卡匯入、IPTC 範本與 FTP 傳檔，請安心繼續用它；如果你想在 Mac 上多準備一套免費、極速、免建庫的輕量挑片器，可以試試 Flipic Lens，並延伸閱讀<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟評比</a>以及<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">多機位 RAW+JPG 挑片與指定格式匯出評比</a>。</p>\n'
                "<h2>兩套可以搭配使用嗎？</h2>\n"
                "<p>完全可以。你可以保留專業工作流程軟體負責讀卡匯入與中繼資料編寫，平常快速翻看篩選時改用輕量的 Flipic Lens 開啟同一個資料夾。Flipic Lens 不會匯入、搬動或建立編目；只要你不做旋轉或裁切，它只會將你的星等與色彩標籤以標準 XMP 寫入（標記則存為 Finder 標籤），其他軟體全部讀得到，隨時切換完全零遷移成本。</p>\n"
                '<p>更多選擇請參考<a href="/zh-hant/guides/open-source-image-viewers-mac/">Mac 開源看圖軟體列表</a>與<a href="/zh-hant/guides/cull-photos-on-mac/">Mac 活動照片快速挑片教學</a>。十款工具完整總表請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "Flipic Lens 可以完全取代 Photo Mechanic 嗎？",
                    "不行。Photo Mechanic 涵蓋高速讀卡匯入、IPTC 中繼資料編寫、關鍵字與直接交稿；Flipic Lens 則是專注在翻頁、檢查對焦、星等評分、標記與清理的輕量軟體。若你需要完整新聞／商業交稿流程，請繼續使用 Photo Mechanic。",
                ),
                (
                    "Flipic Lens 是免費的嗎？",
                    "是的，免費且採 MIT 開源授權。可選購一次買斷的 Pro 獲得工作台與批次工具；看圖、評星、標記、並排比對與清理模式全都是免費的。",
                ),
                (
                    "Flipic Lens 會匯入或幫照片建立圖庫嗎？",
                    "不會。它直接讀取你打開的資料夾，不會建立資料庫，也不會額外複製一份照片佔空間。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-07",
        },
        {
            "path": "/zh-hant/guides/fastrawviewer-alternative-mac/",
            "title": "FastRawViewer 與 Flipic Lens 比較：哪一款 RAW 挑片工具適合你？",
            "short": "FastRawViewer vs Flipic Lens",
            "desc": "FastRawViewer 擅長直接解析感光元件 RAW 原始資料與直方圖；Flipic Lens 則是免費輕量的 Mac 資料夾挑片軟體，內建檢視疊層、星等評分與清理模式。",
            "summary": "FastRawViewer 主攻真實 RAW 原始資料檢驗，Flipic Lens 專注快速挑片",
            "body": (
                '<p>如果你的首要需求是在解馬賽克（demosaic）之前直接判斷感光元件的 RAW 原始資料——例如真實 RAW 直方圖、亮部拉回寬容度、暗部提亮（Shadow Boost）與曝光補償測試——請選 FastRawViewer。如果你想要一款免費、更輕巧的 Mac 資料夾挑片工具，具備顯示色域 RGB 直方圖（<kbd>H</kbd>）、過曝警示（<kbd>J</kbd>）、峰值對焦（<kbd>K</kbd>）、相機對焦框（<kbd>A</kbd>）、同步並排比對、XMP 星等與色彩標籤、清理模式與外接硬碟 SSD 快取，請選 <a href="/zh-hant/">Flipic Lens</a>。兩套工具甚至可以並存：FastRawViewer 檢查棘手的曝光極限，Flipic Lens 跑整場的日常挑片。</p>\n'
                "<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>收費模式</td><td>付費買斷</td><td>免費開源；可選一次買斷 Pro</td></tr>"
                "<tr><td>是否需匯入建庫</td><td>免圖庫，直接瀏覽資料夾</td><td>免匯入、免圖庫，直接讀資料夾</td></tr>"
                "<tr><td>RAW 與畫面檢視</td><td>直接解碼感光元件 RAW 原始資料；真實 RAW 直方圖、Shadow Boost、分色版檢視、峰值對焦</td><td>直接開啟各家相機 RAW；按住 0 放大至 100%；即時 RGB 直方圖 (H)、過曝警示 (J)、峰值對焦 (K)、相機對焦框 (A)</td></tr>"
                "<tr><td>星等與色彩標籤</td><td>寫入 XMP 附屬檔</td><td>1–5 星與色彩標籤寫入標準 XMP；相機 RAW 使用同名 .xmp 附屬檔</td></tr>"
                "<tr><td>並排比對</td><td>提供格狀與單張檢視；官網未列出雙張同步縮放比對</td><td>按 C 兩張、按 ⇧C 四張，縮放與拖曳完全同步</td></tr>"
                "<tr><td>閉眼／模糊／連拍偵測</td><td>官網未列出</td><td>有：免費清理模式在本機自動分組連拍、重複、閉眼與模糊</td></tr>"
                "<tr><td>支援平台</td><td>macOS 與 Windows</td><td>macOS 12 或更新版本</td></tr>"
                "<tr><td>開源授權</td><td>否</td><td>是（MIT 授權）</td></tr>"
                "</tbody></table>\n"
                "<h2>FastRawViewer 更勝一籌的地方</h2>\n"
                "<ul>"
                "<li><strong>直接分析感光元件 RAW 資料，而非內嵌預覽。</strong>它直接解碼 RAW 並在色調映射前計算真實 RAW 通道直方圖與過曝統計。</li>"
                "<li><strong>深度曝光診斷工具。</strong>Shadow Boost 暗部提亮、單色版檢視與曝光補償預估，幫你準確判斷 RAW 轉檔器還能救回幾格曝光。</li>"
                "<li><strong>跨平台 RAW+JPEG 流程。</strong>同時支援 macOS 與 Windows，同樣無須建立圖庫。</li>"
                "</ul>\n"
                "<h2>Flipic Lens 的優勢場景</h2>\n"
                "<ul>"
                "<li><strong>直覺翻頁與日常檢視疊層。</strong>按兩下任一張照片就能用方向鍵翻整夾；按 <kbd>H</kbd> 看 RGB 直方圖、<kbd>J</kbd> 看過曝與死黑警示、<kbd>K</kbd> 看峰值對焦、<kbd>A</kbd> 看相機對焦框，按住 <kbd>0</kbd> 在滑鼠游標處放大至 100%。</li>"
                "<li><strong>同步多張比對與外接硬碟快取。</strong>按 C 或 ⇧C 同步縮放拖曳比對 2 張或 4 張連拍；外接硬碟預覽圖自動快取至 Mac 內建 SSD。</li>"
                "<li><strong>標準 XMP 星等與色彩標籤。</strong>1 到 5 星與色彩標籤皆寫入標準 XMP（專有 RAW 寫入同名 .xmp 附屬檔），P 鍵保留標記同步寫為 Finder 標籤。</li>"
                "</ul>\n"
                f"<p><strong>本機清理模式。</strong>免費在本機自動分組連拍、重複、閉眼與模糊照片，刪與不刪完全由你決定。<br>"
                f"<strong>極輕量、本機執行且專為多機位準備。</strong>安裝檔約 {SIZE}、MIT 開源；內建指定格式無損 RAW／JPG 匯出（CR3、ARW、JPG + 選用 <code>.xmp</code>）、可取消的即時匯出進度條、支援數字鍵盤的 6–9 色彩標籤、統一時間軸 <kbd>⌘Z</kbd> 還原／<kbd>⇧⌘Z</kbd> 重做，以及 5 萬張 exFAT 資料夾不到 1 秒列出的高速引擎。選購一次買斷（含 7 天試用）的 Pro 另增工作台、檔案類型篩選、自訂 .cube 3D LUT 與依客戶檔名清單挑圖。</p>\n"
                "<h2>兩套搭配使用</h2>\n"
                '<p>遇到大光比風景或極限暗部，想確認亮部高光能不能在後製拉回時，用 FastRawViewer 檢視解馬賽克前的真實 RAW 直方圖；日常整場活動翻圖、檢查對焦、評星、標色、依相機 RAW 格式篩選並帶著進度條無損匯出保留片時，交給 Flipic Lens 更輕快省事。延伸閱讀<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">Mac 多機位 RAW+JPG 挑片與指定格式匯出評比</a>。</p>\n'
                '<p>完整十款工具比較請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "FastRawViewer 是免費的嗎？",
                    "不是。FastRawViewer 採付費買斷制，提供 30 天全功能試用，最新售價與授權請見 LibRaw 官網。",
                ),
                (
                    "Flipic Lens 的直方圖跟 FastRawViewer 有什麼不同？",
                    "FastRawViewer 計算的是色調映射前的感光元件 RAW 原始資料直方圖，專精於判斷高光拉回寬容度；Flipic Lens 計算的是已完成算圖顯示的即時 RGB 與亮度直方圖（H），並搭配過曝／死黑斑馬紋（J）、峰值對焦（K）與相機對焦框（A）。",
                ),
                (
                    "FastRawViewer 和 Flipic Lens 可以同時搭配使用嗎？",
                    "可以。需要精確判讀 RAW 原始曝光資料時開 FastRawViewer；日常高速翻圖、評星、標記、指定格式匯出 RAW／JPG 與清理連拍閉眼時用 Flipic Lens。",
                ),
                (
                    "兩款軟體寫入的 XMP 星等與標籤互通嗎？",
                    "互通。兩者都會將星等評分與色彩標籤寫入標準 XMP，專有相機 RAW 同樣採用同名 .xmp 附屬檔。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
        {
            "path": "/zh-hant/guides/adobe-bridge-alternative-mac/",
            "title": "Adobe Bridge 與 Flipic Lens 比較：Mac 挑片該選哪一款？",
            "short": "Bridge vs Flipic Lens",
            "desc": "Adobe Bridge 是功能強大的免費素材與中繼資料管理瀏覽器；Flipic Lens 則是小巧高速的 Mac 挑片工具，打開資料夾就能用方向鍵翻完。",
            "summary": "Bridge 專精中繼資料與 Adobe 批次流程，Flipic Lens 主打資料夾快速挑片",
            "body": (
                '<p>如果你需要一套免費的素材瀏覽器，在 Adobe 生態系內深度編輯中繼資料、關鍵字、收藏集並執行批次工作，請選 Adobe Bridge。如果你只想打開一個資料夾、用方向鍵流暢翻圖、按住一個鍵檢查對焦並快速評星而不必打開龐大的介面，請選 <a href="/zh-hant/">Flipic Lens</a>。兩款完全可以互補：Bridge 負責中繼資料與 Adobe 批次處理，Flipic Lens 負責第一輪快速挑片。</p>\n'
                "<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>收費模式</td><td>免費</td><td>免費開源；可選一次買斷 Pro</td></tr>"
                "<tr><td>是否需匯入建庫</td><td>資料夾瀏覽；選用 Photo Downloader；無須建庫</td><td>免匯入、免圖庫，直接讀資料夾</td></tr>"
                "<tr><td>RAW 支援</td><td>從 Bridge 直接透過 Adobe Camera Raw 開啟</td><td>直接秒開各家相機 RAW；按住 0 在游標處放大至 100%</td></tr>"
                "<tr><td>星等評分</td><td>寫入 XMP 中繼資料</td><td>1–5 星寫入標準 XMP；相機 RAW 寫入同名 .xmp 附屬檔</td></tr>"
                "<tr><td>並排比對</td><td>提供格狀與預覽面板；官網未列出雙張同步縮放比對</td><td>按 C 兩張、按 ⇧C 四張，縮放與拖曳完全同步</td></tr>"
                "<tr><td>閉眼／模糊／連拍偵測</td><td>官網未列出</td><td>有：免費清理模式在本機自動分組連拍、重複、閉眼與模糊</td></tr>"
                "<tr><td>支援平台</td><td>macOS 與 Windows</td><td>macOS 12 或更新版本</td></tr>"
                "<tr><td>開源授權</td><td>否</td><td>是（MIT 授權）</td></tr>"
                "</tbody></table>\n"
                "<h2>Adobe Bridge 更強的地方</h2>\n"
                "<ul>"
                "<li><strong>中繼資料與素材管理。</strong>Bridge 可深度編輯 IPTC／EXIF 中繼資料、批次套用關鍵字、標籤與星等，並透過篩選器、收藏集與中繼資料搜尋快速撈出檔案。</li>"
                "<li><strong>無縫銜接 Adobe Camera Raw。</strong>直接把 RAW 送進 Camera Raw 編修，與 Photoshop 及整個 Creative Cloud 家族緊密連動。</li>"
                "<li><strong>多元批次輸出。</strong>支援批次重新命名、批次匯出、製作 PDF 接觸表，以及直接發布到 Adobe Stock 或 Portfolio。</li>"
                "</ul>\n"
                "<h2>Flipic Lens 的順手之處</h2>\n"
                "<ul>"
                "<li><strong>零負擔秒開資料夾。</strong>按兩下任一張照片、方向鍵直接開翻，免建庫、免等繁重面板啟動。</li>"
                "<li><strong>專為對焦與連拍比對設計。</strong>按住 <kbd>0</kbd> 在滑鼠游標處放大至 100%；按 <kbd>C</kbd> 兩張或 <kbd>⇧C</kbd> 四張並排，縮放平移同步連動。</li>"
                "<li><strong>星等與標記直接寫在檔案旁。</strong>1 到 5 星寫入標準 XMP（專有 RAW 使用同名 .xmp 附屬檔），P 鍵標記寫入 Finder 標籤。</li>"
                "</ul>\n"
                f"<p><strong>免費清理模式。</strong>在 Mac 本機自動幫你把相似連拍、完全重複、閉眼與模糊照片分好組，在你按下「移至垃圾桶」前絕不刪檔。<br>"
                f"<strong>超輕量、本機運算且專治大型外接硬碟。</strong>安裝檔僅約 {SIZE}、MIT 開源授權；5 萬張 exFAT 外接碟資料夾不到 1 秒列出、17 萬張工作台約 2 秒開啟，並內建指定格式無損 RAW／JPG 匯出、附取消鈕的即時匯出進度條，以及統一時間軸 <kbd>⌘Z</kbd> 還原／<kbd>⇧⌘Z</kbd> 重做。可選購一次買斷（含 7 天試用）的 Pro 取得專案工作台與檔案類型篩選。</p>\n"
                "<h2>兩套並用最有效率</h2>\n"
                '<p>需要寫中繼資料、套關鍵字、進 Adobe Camera Raw 或做 Creative Cloud 批次交稿時開 Adobe Bridge；想快速打開同一個資料夾——尤其是外接硬碟裡的超大型資料夾——直接挑片時開 Flipic Lens。Flipic Lens 寫入標準 XMP 星等與色彩標籤，也能自動重新讀取你在 Bridge 裡修改過的星等。延伸閱讀<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟評比</a>與<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">多機位 RAW+JPG 挑片與指定格式匯出評比</a>。</p>\n'
                '<p>十款工具完整總表請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": None,
            "faq": [
                (
                    "Adobe Bridge 是免費的嗎？",
                    "是的。Adobe 將 Bridge 作為獨立免費軟體提供下載，不需要訂閱付費版 Creative Cloud 也能安裝使用。",
                ),
                (
                    "一定要有 Photoshop 才能用 Bridge 嗎？",
                    "不用。Bridge 本身就是獨立的檔案瀏覽器與素材管理工具，只是當你電腦裡有裝其他 Adobe 軟體時可以緊密整合。",
                ),
                (
                    "Bridge 和 Flipic Lens 兩邊的星等評分互通嗎？",
                    "完全互通。兩者都會讀寫標準 XMP 星等與色彩標籤，Flipic Lens 也會自動偵測並更新你在 Bridge 中修改過的星等。",
                ),
                (
                    "日常挑片應該選 Bridge 還是 Flipic Lens？",
                    "如果挑片的同時就要順手寫關鍵字、改中繼資料或走 Adobe 批次流程，選 Bridge；如果你想要啟動極快、方向鍵流暢翻圖、外接 exFAT 硬碟不卡頓的純粹第一輪挑片，選 Flipic Lens。",
                ),
            ],
            "title_suffix": True,
            "updated": UPDATED,
            "published": "2026-11-08",
        },
    ]

    return {
        "code": "zh-hant",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES": GUIDES,
    }
