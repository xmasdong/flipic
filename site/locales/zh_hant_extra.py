"""Extra localized guides, hub, and changelog for Traditional Chinese (Taiwan / Hong Kong)."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    t_patch = {
        "lang_aria": "切換語言",
        "guides_hub_path": "/zh-hant/guides/",
        "changelog_path": "/zh-hant/changelog/",
        "all_guides_link": "查看全部 34 篇指南 →",
    }

    guides_hub = {
        "title": "Mac 看圖軟體與 RAW 挑片指南總覽",
        "desc": "完整彙整 34 篇 Mac 看圖軟體、相機 RAW 挑片、外接硬碟加速、速度實測與各大挑片工具評比指南，協助攝影師建立免建庫的高速選片流程。",
        "h1": "Mac 看圖與 RAW 挑片指南",
        "lede": (
            "從解決 macOS「預覽程式」無法按方向鍵看下一張開始，涵蓋相機 RAW 檢視、"
            "exFAT 外接硬碟大資料夾加速、各家挑片軟體實測比較，到連拍挑片、峰值對焦與批次轉檔實戰流程。"
        ),
        "categories": [
            (
                "看圖入門、RAW 與外接硬碟加速",
                [
                    "mac-preview-next-image",
                    "mac-photo-viewer-like-windows",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons",
                    "fix-wrong-image-extension-mac",
                    "fast-photo-viewer-external-hard-drive-mac",
                    "cull-large-photo-folders-exfat-mac",
                    "mac-photo-viewer-benchmark",
                    "irfanview-for-mac",
                ],
            ),
            (
                "Mac 看圖與挑片軟體橫向評比",
                [
                    "compare",
                    "photo-mechanic-alternative-mac",
                    "fastrawviewer-alternative-mac",
                    "adobe-bridge-alternative-mac",
                    "xnview-mp-alternative-mac",
                    "apolloone-alternative",
                    "flowvision-alternative",
                    "open-source-image-viewers-mac",
                ],
            ),
            (
                "挑片工作流程、檢視工具與轉檔技巧",
                [
                    "cull-photos-on-mac",
                    "cull-before-lightroom",
                    "multi-camera-raw-jpg-culling-export-mac",
                    "check-focus-histogram-zebra-mac",
                    "compare-photos-side-by-side-mac",
                    "match-client-photo-list-mac",
                    "exif-batch-rename-photos-mac",
                    "exif-photo-frame-mac",
                    "cube-lut-preview-photos-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "copy-text-from-image-mac-offline",
                    "check-shutter-count-serial-copyright-proof-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                    "batch-convert-heic-to-jpg-mac",
                    "read-iptc-caption-mac",
                ],
            ),
        ],
    }

    changelog = {
        "title": "版本更新紀錄",
        "desc": "Flipic Lens macOS 版最新版本更新紀錄：看圖介面改進、多機位 RAW+JPG 指定格式匯出、exFAT 外接硬碟大資料夾加速與工作台效能提升。",
        "intro": (
            "<p>目前最新版本為 <strong>{VERSION}</strong>（安裝檔約 "
            + SIZE
            + '）。完整歷史版本與安裝檔請見 <a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a>。</p>'
        ),
        "entries": [
            (
                "1.0.87",
                "2026-12-14",
                [
                    "看圖視窗的檔名膠囊預設維持置中於頂部，並搭配清晰的 RAW／RAW+JPG 徽章（開啟「合併顯示 JPG 與 RAW」時會顯示配對副檔名，例如 + CR3 或 + ARW；點一下徽章即可原地切換，也可在「設定 › 檢視 › 檔名與格式」調整顯示方式）。底部縮圖底片條亦同步加入精巧的 RAW／R+J 角落徽章。",
                    "將頂部快捷按鈕（工作台、底片色調、排序、照片資訊、置頂、分享）與底部懸浮工具列分離：隱藏底部工具列時，頂部按鈕不再跟著消失。新開啟的視窗會先短暫顯示頂部列 2.5 秒，並於「設定 › 檢視」新增「一律顯示頂部快捷按鈕」選項。",
                    "工作台頂部列新增對稱的「看圖 ↗」按鈕（並動態更新「切換至看圖視窗」選單名稱），於工作台格狀檢視、底片條與大圖預覽全面加入 RAW／R+J 徽章；單張檢視頂部列更精簡，新增「返回格狀檢視」按鈕與自動收合篩選列，並於「設定 › 滑鼠與軌跡板」新增選用項目，支援點兩下單張照片直接回到格狀檢視。",
                ],
            ),
            (
                "1.0.86",
                "2026-12-13",
                [
                    "修正工作台無法使用色彩標籤快速鍵的問題。選取照片後按 6 標記紅色、7 黃色、8 綠色、9 藍色；再按一次同一個按鍵即可移除該色彩標籤。",
                    "支援在工作台同時替多張照片批次套用色彩標籤，或從右鍵選單指定顏色；縮圖與大圖預覽皆會顯示色彩圓點，並支援按 ⌘Z 還原、⇧⌘Z 重做。",
                    "右側數字鍵盤現已同時支援於工作台與看圖視窗使用 6–9 色彩標籤，並優先套用你自訂的快速鍵設定。",
                ],
            ),
            (
                "1.0.85",
                "2026-12-13",
                [
                    "「匯出到資料夾」現於看圖視窗與工作台全面支援自選檔案格式。多機位拍攝後選擇「僅 RAW」即可單獨勾選 Canon CR3、Sony ARW 或同時勾選；清單只會列出目前選取範圍內實際存在的格式與精確張數。",
                    "匯出 RAW 時預設自動連同紀錄星等與色彩標籤的同名 .xmp 附屬檔一併複製（可取消勾選）；選擇「僅 JPG」時也可單獨勾選 HEIC、PNG 等其他靜態影像格式。",
                    "工作台新增「檔案類型」篩選器，可與星等評分和保留標記自由組合——例如一鍵只顯示 5 星的 CR3 照片。",
                ],
            ),
            (
                "1.0.84",
                "2026-12-13",
                [
                    "修正：在 exFAT、NTFS 等外接硬碟開啟大型資料夾時，工作台曾會長時間停在「載入中」。現在 5 萬張照片的資料夾不到 1 秒即可顯示畫面，不再需要等上超過 2 分鐘。",
                    "改善：工作台會記憶已讀取過的星等評分，重開資料夾時立即顯示 1 星、2 星等各星等張數，無須等待數分鐘重讀；若照片已在 Lightroom 或 Adobe Bridge 重新評星，則會自動重新讀取，絕不顯示舊資料。",
                    "修正：當工作台視窗位於最前景時，點擊「輔助說明 › 匯出診斷資訊」沒有反應的問題。",
                ],
            ),
            (
                "1.0.83",
                "2026-12-12",
                [
                    "修正：⌘Z 還原現在會嚴格依照操作時間順序逐步退回，不再跳過星等、保留標記、色彩標籤或旋轉等變更而意外拉回先前刪除的照片。看圖視窗與工作台全面支援時間軸 ⌘Z 還原與 ⇧⌘Z 重做，「編輯」選單也會明確顯示即將還原的項目名稱。",
                    "新增：「匯出到資料夾」、依星等分裝資料夾與批次轉檔全面顯示即時進度視窗，清楚呈現張數、百分比、目前處理檔名與「取消」按鈕（或按 Esc）隨時中止匯出。",
                    "新增：「設定 › 檢視 › 評分」加入「再次按下相同星等鍵時清除評分」開關（預設開啟以維持既有操作習慣）。關閉後連按同一顆星等鍵將維持原評分、不怕誤清，需要清除時改用 0 星快速鍵或 ⌘Z。",
                ],
            ),
            (
                "1.0.82",
                "2026-12-11",
                [
                    "改善：開啟超大型資料夾（內接硬碟超過 10,000 張、外接硬碟超過 3,000 張）時，工作台不再一開就自動掃描閉眼、模糊與連拍，按 ⌘F 也不會立刻對全部照片執行文字辨識。Flipic Lens 會先詢問你：可以只掃描已篩選出的子集，或掃描全部照片；掃描在背景進行，完全不影響你繼續篩選、評星與看圖，完成後再通知你。",
                    "改善：工作台開啟超過 10 萬張照片的大型資料夾速度大幅躍進——17 萬張照片從約 10 秒縮短至約 2 秒顯示且不卡頓，專案清單中的總張數與已標記數也能迅速呈現。",
                    "改善：在工作台重新開啟已掃描過的資料夾速度更快。",
                ],
            ),
            (
                "1.0.81",
                "2026-12-10",
                [
                    "新增：依日期區間篩選。透過選單「日期區間…」（快速鍵 ⇧D）可依修改日期、建立日期或加入日期篩選指定時段的照片，並內建「今天」、「最近 7 天」、「最近 30 天」與「今年」快速預設；即使面對超過 10 萬張照片的資料夾也能瞬間出結果，快速鍵可於設定中自訂。",
                ],
            ),
        ],
    }

    extra_guides = [
        # 1. mac-preview-next-image
        {
            "path": "/zh-hant/guides/mac-preview-next-image/",
            "short": "Mac 瀏覽照片怎麼看下一張",
            "title": "Mac 照片怎麼看下一張？預覽程式與方向鍵操作",
            "title_suffix": False,
            "desc": "Mac 預覽程式點兩下只開一張？在 Finder 一次選取多張照片，點側邊欄縮圖後按上下鍵。也能用空白鍵快速查看，或只開一張就瀏覽整個資料夾。",
            "summary": "在預覽程式切換照片，或用方向鍵瀏覽整個資料夾",
            "published": "2026-11-01",
            "updated": "2026-12-20",
            "paging_demo": True,
            "body": (
                "<p><strong>在「預覽程式」顯示縮圖，點選側邊欄的一張照片，按 <kbd>↓</kbd> 看下一張，按 <kbd>↑</kbd> 回上一張。</strong>如果側邊欄只有一張，表示視窗內只開了一個檔案。</p>"
                "<h2>如何在同一個視窗開啟多張照片</h2>"
                "<ol><li>回到 Finder，按住 ⌘ 點選要看的照片。若資料夾裡全是圖片，可按 ⌘A 全選。</li>"
                "<li>按右鍵，選擇用「預覽程式」打開。點一下側邊欄縮圖，就能用上下方向鍵瀏覽。</li>"
                '<li>若每張照片都開成獨立視窗，請在「預覽程式 › 設定 › 影像」選擇在同一視窗打開成組檔案，再重新開啟照片。參閱 <a href="https://support.apple.com/zh-tw/guide/preview/prvw1085/mac">Apple 說明</a>。</li></ol>'
                "<h2>用 Finder 快速查看</h2>"
                "<p>選取多張圖片後按空白鍵，按 <kbd>←</kbd> 或 <kbd>→</kbd> 瀏覽選取的照片。再按空白鍵就能回到 Finder。</p>"
                "<h2>只開一張就用方向鍵瀏覽整個資料夾</h2>"
                '<p>在 Finder 按右鍵，選擇用 <a href="/zh-hant/">Flipic Lens</a> 打開一張照片。按 <kbd>→</kbd> 看下一張，按 <kbd>←</kbd> 回上一張。在 Mac 上按住 <kbd>0</kbd> 能以 100% 查看焦點，按 1 到 5 評分後，底部縮圖也會顯示星等。</p>'
                "<p>在下方用方向鍵或按鈕試著切換照片。</p>"
            ),
            "howto": [],
            "faq": [
                ("方向鍵只會移動大圖怎麼辦？", "先按一下縮圖，讓焦點回到側邊欄，再按上下鍵切換照片。"),
                ("Mac 看照片一定要先全選嗎？", "預覽程式可只開啟你選取的幾張。用 Flipic Lens 開啟一張就可以瀏覽同一資料夾中的其他照片。"),
            ],
        },
        # 2. cull-before-lightroom
        {
            "path": "/zh-hant/guides/cull-before-lightroom/",
            "short": "匯入 Lightroom 前先挑片",
            "title": "匯入 Lightroom 前先挑片：為什麼攝影師要多裝一款挑片軟體？",
            "title_suffix": True,
            "desc": "已經在用 Lightroom Classic 了嗎？先在 Flipic Lens 完成第一輪挑片，不用把廢片匯入編目，星等直接以標準 XMP 寫入，只把保留片送進 Lightroom 後製。",
            "summary": "別再把廢片全部匯入編目：先快速評星挑片，只匯入值得修圖的保留片",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                '<p>如果你平常就在用 Lightroom Classic，當然可以把整張記憶卡全部匯入後再慢慢挑片。但匯入動作會幫每一張照片建立編目紀錄與預覽檔——就連那些你等一下就要刪掉的閉眼、手震廢片也不例外。先用 <a href="/zh-hant/">Flipic Lens</a> 完成第一輪選片，就能直接開啟資料夾評星與標記，最後只把保留片匯入 Lightroom。Lightroom Classic 本身也提供「輔助挑片（Assisted Culling）」，能依主體與眼部清晰度、睜眼與曝光替照片評分，如果你習慣全部留在編目裡操作，那確實很方便；但只要你不想把大量廢片塞進編目，用 Flipic Lens 跑第一輪初選、再進 Lightroom Classic 修圖與歸檔，整體流程會輕快許多。</p>\n'
                "<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>收費模式</td><td>訂閱制</td><td>免費開源；可選一次買斷 Pro</td></tr>"
                "<tr><td>匯入與編目</td><td>必須先匯入編目（Catalog）</td><td>免匯入、無須建立編目，直接讀取資料夾</td></tr>"
                "<tr><td>RAW 處理</td><td>透過 Adobe Camera Raw 完整後製解碼</td><td>直接開啟各家相機 RAW；按住 0 在游標處放大至 100%</td></tr>"
                "<tr><td>星等評分</td><td>存於編目中繼資料，可寫入 XMP 或附屬檔</td><td>1–5 星寫入標準 XMP；專有 RAW 使用同名 .xmp 附屬檔</td></tr>"
                "<tr><td>並排比對</td><td>比較檢視（兩張）；篩選檢視（多張）</td><td>按 C 兩張、按 ⇧C 四張，縮放與拖曳同步連動</td></tr>"
                '<tr><td>閉眼／模糊／連拍偵測</td><td>圖庫模組與匯入視窗內建輔助挑片，依眼部與主體清晰度、睜眼與曝光評分（<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>）</td><td>有：清理模式在 Mac 本機自動分組連拍、重複、閉眼與模糊照片</td></tr>'
                "<tr><td>支援平台</td><td>macOS 與 Windows</td><td>macOS 12 或更新版本</td></tr>"
                "<tr><td>開源授權</td><td>否</td><td>是（MIT 授權）</td></tr>"
                "</tbody></table>\n"
                "<h2>Lightroom Classic 更強的地方</h2>\n"
                "<ul>"
                "<li><strong>完整修圖與 RAW 後製。</strong>編輯相片面板、局部遮色片、風格預設集與完整的 Camera Raw 調色工具鏈。</li>"
                "<li><strong>長期編目與資產檢索。</strong>收藏集、關鍵字、智慧型收藏集、編修歷程與跨年份大量圖庫搜尋。</li>"
                "<li><strong>多元輸出功能。</strong>相片列印、相簿書、幻燈片、網路相簿與可自訂的批次匯出預設。</li>"
                "</ul>\n"
                "<p><strong>比較與篩選檢視。</strong>內建雙張「比較檢視」與多張「篩選檢視」，適合在編目內反覆推敲。</p>\n"
                "<h2>在匯入 Lightroom 之前，Flipic Lens 最適合扮演的角色</h2>\n"
                "<ul>"
                "<li><strong>不必為廢片建編目。</strong>直接開啟資料夾用方向鍵翻看，淘汰的照片從頭到尾不會進編目，事後也不必再清理。</li>"
                "<li><strong>對焦檢查與同步比對。</strong>按住 <kbd>0</kbd> 在滑鼠游標處瞬間放大至 100%；按 <kbd>C</kbd> 或 <kbd>⇧C</kbd> 並排比對兩張或四張連拍，縮放與拖曳完全同步。</li>"
                "<li><strong>Lightroom 直接讀得到的星等評分。</strong>1 到 5 星皆寫入標準 XMP，專有相機 RAW 則寫入同名 <code>.xmp</code> 附屬檔，匯入 Lightroom Classic 時原封不動自動帶入。</li>"
                "</ul>\n"
                "<p><strong>本機清理模式與大型外接硬碟高速引擎。</strong>免費在 Mac 本機分組相似連拍、重複、閉眼與模糊（面對超大型資料夾會先詢問，讓你只掃描已篩選的子集）；5 萬張 exFAT 外接硬碟資料夾不到 1 秒開啟，17 萬張工作台資料夾約 2 秒呈現。<br>"
                "<strong>需要專案格狀總覽時再加購 Pro。</strong>一次買斷（含 7 天免費試用）的 Pro 工作台提供跨專案格狀檢視、檔案類型 + 星等複合篩選、記憶星等計數（自動感應你在 Lightroom 中修改的星等）、指定 RAW／JPG 格式無損匯出，以及 6–9 色彩標籤。</p>\n"
                "<h2>一套輕快的「先挑片、再匯入」流程</h2>\n"
                '<p>拍完收工後先把記憶卡複製到內接或 exFAT 外接硬碟資料夾。用 Flipic Lens 開啟資料夾，必要時先按 <kbd>⇧D</kbd> 依日期區間或依相機格式縮小範圍，檢查對焦、評星（具備時間軸 <kbd>⌘Z</kbd> 還原與選用防連按誤清保護）並標上色彩標籤。最後透過「匯出到資料夾」附帶即時進度條，只複製保留片——可自由選擇僅 RAW、僅 JPG 或兩者連同 <code>.xmp</code>——再將這批精選保留片匯入 Lightroom Classic。延伸閱讀：<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟軟體評比</a>與<a href="/zh-hant/guides/multi-camera-raw-jpg-culling-export-mac/">多機位 RAW+JPG 挑片與指定格式匯出評比</a>。</p>\n'
                '<p>完整十款軟體對照請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "挑片之前一定要先把每張照片都匯入 Lightroom 嗎？",
                    "不用。你可以先在 Flipic Lens 完成第一輪挑片——即使放在 10 萬張照片的 exFAT 外接硬碟裡也一樣流暢——最後只把保留片匯出或匯入 Lightroom Classic。",
                ),
                (
                    "Lightroom Classic 讀得到 Flipic Lens 給的星等評分嗎？",
                    "讀得到。Flipic Lens 會將星等評分與色彩標籤寫入標準 XMP，專有相機 RAW 則寫入同名 .xmp 附屬檔，Lightroom Classic 原生支援讀取；之後如果你在 Lightroom 裡修改星等，Flipic Lens 也會自動更新顯示。",
                ),
                (
                    "這套做法對 JPEG 與 HEIC 照片也適用嗎？",
                    "適用。Flipic Lens 會將星等評分直接寫入 JPEG、HEIC 與 TIFF 的檔案中繼資料中，專有相機 RAW 則另外寫入同名 .xmp 附屬檔。",
                ),
                (
                    "挑完之後還是可以照常在 Lightroom 修圖嗎？",
                    "當然可以。你可以只把保留片匯入 Lightroom，或在 Flipic Lens 設定裡將預設修圖軟體設為 Lightroom，瀏覽到喜歡的照片時直接按 ⌘E 開啟。",
                ),
            ],
        },
        # 3. cull-photos-on-mac
        {
            "path": "/zh-hant/guides/cull-photos-on-mac/",
            "short": "Mac 活動照片挑片教學",
            "title": "Mac 活動照片快速挑片教學：幾百張連拍怎麼 10 分鐘挑完？",
            "title_suffix": True,
            "desc": "專為 Mac 攝影師整理的免建庫快速挑片流程：先用本機清理模式自動抓出連拍、閉眼與模糊照，再按 1–5 鍵評星，最後把保留片一鍵送進 Lightroom 或 Photoshop 修圖。",
            "summary": "先清掉明顯廢片、再快速評星選片，最後把保留片交給修圖軟體",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                '<p>拍完一場活動或婚禮，最花時間的往往不是調色，而是從幾百張甚至上千張連拍裡找出那 50 張真正能交件的好照片。這套工作流程只要打開免費的 <a href="/zh-hant/">Flipic Lens</a> 就能一次完成，完全不必先匯入建立編目。</p>\n'
                "<h2>1. 讓軟體先幫你挑出明顯廢片</h2>\n"
                "<p>用 Flipic Lens 開啟照片資料夾，按下 <kbd>⇧⌘K</kbd> 啟動「清理模式」。軟體會在你的 Mac 本機掃描資料夾裡每一張照片，自動將相似連拍、完全重複、閉眼與模糊失焦的照片分門別類，並在每組連拍中優先建議最銳利且沒有眨眼的那一張。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="Flipic Lens 清理模式自動分組相似連拍並建議最佳保留片" width="1440" height="967" loading="lazy" decoding="async"><figcaption>系統偵測到閉眼的臉部會以方框標示，按空白鍵即可即時放大確認。</figcaption></figure>\n'
                "<p>在你親手按下「移至垃圾桶」之前，任何檔案都不會被刪除，就算誤刪按 <kbd>⌘Z</kbd> 也能立刻還原。自動偵測難免有判斷誤差，刪除前建議還是快速目視確認一遍。</p>\n"
                "<h2>2. 用方向鍵翻頁並評星</h2>\n"
                '<p>清掉明顯廢片後，按 <kbd>→</kbd> 逐張翻看剩餘照片，順手用 <kbd>1</kbd>–<kbd>5</kbd> 給予星等評分（如果習慣的 Mac 預覽程式按方向鍵停在第一張不動，可參考<a href="/zh-hant/guides/mac-preview-next-image/">Mac 預覽程式看下一張照片的 3 種解法</a>）。把滑鼠游標移到人物臉部按住 <kbd>0</kbd>，馬上放大至 100% 確認有沒有移焦；也可以開啟投影片自動播放，看到不錯的畫面點一下暫停並評星，再點一下繼續播放。</p>\n'
                "<p>所有星等評分都採用業界標準 XMP 格式：JPEG 與 HEIC 直接寫入檔案中繼資料，專有相機 RAW 則建立同名 <code>.xmp</code> 附屬檔，絕不改動 RAW 原始檔本體。</p>\n"
                "<h2>3. 將保留片交給修圖軟體</h2>\n"
                "<p>先在設定裡選好慣用的修圖軟體（Lightroom、Photoshop 或 Capture One），看到想精修的照片按下 <kbd>⌘E</kbd> 就能直接開啟；若同目錄下有成對的 JPG 與 RAW，會優先把 RAW 送進修圖軟體。匯入 Lightroom 時，你剛打好的星等評分會自動帶入，立刻就能用星等篩選開修。</p>\n"
                '<p>遇到極為接近的連拍不知選哪張？延伸閱讀：<a href="/zh-hant/guides/compare-photos-side-by-side-mac/">如何在 Mac 上並排比對相似照片</a>。</p>'
            ),
            "howto": [
                "用 Flipic Lens 開啟照片資料夾，按 ⇧⌘K 啟動清理模式",
                "檢視系統分組出的連拍、閉眼與模糊照，確認後將廢片移至垃圾桶",
                "按方向鍵瀏覽剩餘照片，並以數字鍵 1–5 給予星等評分",
                "在保留片上按 ⌘E 直接送進 Lightroom 或 Photoshop 修圖",
            ],
            "faq": [
                (
                    "清理模式偵測閉眼與模糊時，會把照片上傳到雲端嗎？",
                    "不會。清理模式完全在你的 Mac 本機離線運算，照片不會上傳至任何伺服器，也不必連網就能使用。",
                ),
                (
                    "用 1–5 鍵評星時，會更動到相機 RAW 原始檔嗎？",
                    "不會。對 ARW、CR3、NEF、RAF 等專有相機 RAW，Flipic Lens 只會在旁邊寫入同名 .xmp 附屬檔，RAW 原始檔案本體完全不會被改動。",
                ),
                (
                    "如果一場活動拍了上萬張照片且放在外接硬碟，能用這套流程挑片嗎？",
                    "可以。Flipic Lens 支援外接硬碟 500 MB 本機 SSD 預覽快取，而且外接硬碟超過 3,000 張時會先詢問是否掃描，你可以先用日期區間（⇧D）或星等縮小範圍後再挑片。",
                ),
            ],
        },
        # 4. fast-photo-viewer-external-hard-drive-mac
        {
            "path": "/zh-hant/guides/fast-photo-viewer-external-hard-drive-mac/",
            "short": "外接硬碟快速看圖",
            "title": "Mac 開外接硬碟照片為什麼特別慢？原因解析與本機 SSD 快取加速指南",
            "title_suffix": True,
            "desc": "解析 Mac 讀取外接硬碟照片與相機 RAW 緩慢的四大主因（傳統硬碟喚醒、NTFS 驅動、Spotlight 索引、整檔 RAW 解碼），以及 Flipic Lens 透過 500 MB 本機 SSD 快取加速的實作原理。",
            "summary": "外接硬碟看圖卡頓的系統成因，以及本機 SSD 預覽快取如何有效加速",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>如果你在 Mac 上點兩下 USB 外接硬碟裡的照片，不管換哪一套看圖軟體都要等好幾秒才出圖，通常問題並不只出在軟體本身，而是傳統硬碟物理特性、檔案系統開銷、系統背景索引，加上透過 USB 傳輸並完整解碼 RAW 檔疊加出來的結果。</p>\n"
                "<h2>為什麼每款看圖軟體在外接硬碟上都特別慢？</h2>\n"
                "<ul>\n"
                "<li><strong>傳統硬碟（HDD）喚醒延遲與極低隨機 IOPS：</strong>外接傳統行動硬碟閒置幾分鐘後就會自動休眠停轉，再次喚醒起轉動輒耗時 3–8 秒；而且隨機 IOPS 只有約 80–150，遠低於 Mac 內建 SSD 的 100,000+。只要軟體開多執行緒同時亂序讀取縮圖與中繼資料，磁頭就會來回劇烈尋道卡死。</li>\n"
                "<li><strong>檔案系統與第三方 NTFS 驅動負擔：</strong>在 macOS 上透過第三方驅動程式掛載 NTFS 外接硬碟，每一次系統呼叫都會產生額外效能損耗；在 exFAT 磁碟上查詢 Finder 延伸屬性，更會針對隱藏的 <code>._*</code> AppleDouble 附屬檔觸發成千上萬次額外尋道。</li>\n"
                "<li><strong>接上硬碟瞬間的 Spotlight（<code>mds_stores</code>）背景索引：</strong>外接硬碟剛插上 Mac 時，macOS 經常立刻在背景掃描整顆磁碟建立索引，把 USB 頻寬吃個精光。</li>\n"
                "<li><strong>透過 USB 完整解碼超大 RAW 檔：</strong>如果為了把畫面縮放到符合螢幕尺寸，就得透過 USB 把整份 50–100 MB 的相機 RAW 讀進來做完整解馬賽克，翻一張卡 5–10 秒完全不意外。</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens 如何加速外接硬碟與大型資料夾（更新至 1.0.84）</h2>\n"
                '<p>從 1.0.59 到 1.0.84，<a href="/zh-hant/">Flipic Lens</a> 針對 USB 傳統硬碟、exFAT／NTFS 外接碟、SD 記憶卡與網路芳鄰打造了一套免費的外接硬碟高速引擎（看圖視窗與 Pro 工作台全面共用）：</p>\n'
                "<ol>\n"
                "<li><strong>拔除 exFAT／NTFS 上的平方級逐檔查詢（1.0.77–1.0.84）：</strong>避開在 exFAT／NTFS 上會隨檔案數線性惡化的 macOS 逐檔檢查（<code>.skipsHiddenFiles</code>、逐檔 <code>statfs</code> 與 <code>faccessat</code>）。5 萬張照片的 exFAT 資料夾在看圖視窗與工作台從超過 2 分鐘縮短到不到 1 秒列出；在 15 萬張資料夾裡點兩下單張照片，0.2–0.3 秒就能先出圖，其餘清單於背景無縫補齊。</li>\n"
                "<li><strong>常駐本機 SSD 預覽快取（500 MB LRU）與記憶星等：</strong>符合螢幕解析度（最高 2560px）的預覽圖與縮圖會自動快取在 Mac 內建 SSD 的 <code>~/Library/Caches</code>（上限 500 MB，自動淘汰最久未用項目）。從 1.0.84 起，工作台還會記憶已讀過的星等評分，重開資料夾立刻顯示 1–5★ 張數，同時自動重讀在 Lightroom 或 Bridge 修改過的檔案。需要 100% 放大檢查細節時，依然會直接讀取原始檔案。</li>\n"
                "<li><strong>POSIX 循序讀取 + RAW 前 4 MB 檔頭快掃 + 全零讀取補救：</strong>優先從 RAW 檔頭前 4 MB 提取相機內嵌預覽，針對慢速磁碟採用單通道循序排程、確保目前觀看那張絕對優先；若新版 macOS 從 exFAT 磁碟快取回傳全零資料，也會自動改用 <code>F_NOCACHE</code> 重讀（1.0.80）。</li>\n"
                "<li><strong>超大型資料夾掃描前先詢問（1.0.82）：</strong>外接硬碟超過 3,000 張（內接硬碟超過 10,000 張）時，工作台與 <kbd>⌘F</kbd> 不會擅自啟動閉眼／模糊／連拍或 OCR 掃描，而是先問你是否只掃描用星等或日期區間（<kbd>⇧D</kbd>）篩出來的子集。</li>\n"
                "</ol>\n"
                "<h2>三個值得順手檢查的 macOS 系統設定</h2>\n"
                "<ul>\n"
                "<li><strong>只在 Mac 使用的工作硬碟，優先格式化為 APFS：</strong>APFS 的目錄列舉與中繼資料查詢速度遠勝 exFAT 與 NTFS。</li>\n"
                "<li><strong>需要 Mac 與 Windows 跨系統共用時，優先選 exFAT 而非第三方 NTFS 驅動：</strong>兩大系統都原生支援 exFAT，能避開 FUSE 橋接層的額外開銷。</li>\n"
                "<li><strong>把長期封存用的傳統硬碟排除在 Spotlight 索引之外：</strong>前往「系統設定 › Spotlight › 搜尋隱私權」將較少搜尋的備份硬碟加入排除清單，避免插上硬碟時 <code>mds_stores</code> 跟看圖軟體搶頻寬。</li>\n"
                "</ul>\n"
                '<p>想看各大挑片軟體面對超大硬碟的表現，請見<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟 Mac 軟體評比</a>，或檢視<a href="/zh-hant/guides/mac-photo-viewer-benchmark/">可重現的速度與記憶體基準測試</a>與<a href="/zh-hant/guides/view-raw-files-mac/">在 Mac 上快速檢視 RAW 檔指南</a>。</p>'
            ),
            "howto": [
                "更新至 Flipic Lens 1.0.84 或更新版本，確認「設定 › 檢視 › 外接硬碟快取」已開啟（預設開啟）",
                "開啟外接硬碟上的照片資料夾（即使達 5 萬至 17 萬張）：Flipic Lens 會跳過逐檔尋道，以 RAW 前 4 MB 快掃秒出首圖，並將預覽快取至 Mac 內建 SSD",
                "之後重開資料夾或重新接上硬碟，直接命中本機 SSD 快取並即時呈現記憶的工作台星等計數；按住 0 依然讀取原檔檢查 100% 銳利度",
                "可視需要到 macOS「系統設定 › Spotlight › 搜尋隱私權」排除大型傳統封存硬碟",
            ],
            "faq": [
                (
                    "外接硬碟預覽快取會把我的 Mac 內建 SSD 塞滿嗎？",
                    "不會。快取存放在 macOS 標準 Caches 資料夾中且嚴格限制 500 MB 上限，達標時會自動從最久未使用的項目清理回 400 MB；你也能隨時在「設定 › 檢視」查看目前用量或一鍵清除快取。",
                ),
                (
                    "把外接硬碟退出拔掉、改天再重新接上，快取還有效嗎？",
                    "有效。快取索引鍵結合了磁碟區 UUID（FAT／exFAT 則為名稱加容量）、相對路徑、檔案大小與修改時間戳記，重接硬碟依然會命中；若有照片被其他軟體修改過，也會自動重新產生最新預覽。",
                ),
                (
                    "開啟預覽快取會影響 100% 放大檢查對焦的清晰度嗎？",
                    "不會。快取預覽圖（最高 2560px）只用於符合視窗瀏覽；只要你按住 0 鍵或放大到 100%，軟體仍會從硬碟讀取並解碼全解析度原始檔案。",
                ),
                (
                    "外接硬碟 SSD 預覽快取是 Pro 付費功能嗎？",
                    "不是。這項功能完全免費，官網下載版與 Mac App Store 版本皆直接內建。",
                ),
            ],
        },
        # 5. mac-photo-viewer-benchmark
        {
            "path": "/zh-hant/guides/mac-photo-viewer-benchmark/",
            "short": "速度與記憶體基準測試",
            "title": "Flipic Lens 速度與記憶體實測基準（可在你的 Mac 親自重現）",
            "title_suffix": True,
            "desc": "公開可重現的 Flipic Lens --bench 實測數據：50 張 2400 萬畫素 JPEG 開啟延遲、高速方向鍵翻頁、1:1 放大卡頓、記憶體用量、exFAT 外接硬碟大資料夾實測與完整終端機測試指令。",
            "summary": "可自行重現的 --bench 翻頁延遲、記憶體用量實測與終端機指令",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>口號式的「極速看圖」很容易寫，卻很難查證。Flipic Lens 直接內建 <code>--bench</code> 命令列參數，讓你可以拿自己的 Mac 與自己平常拍攝的照片資料夾，親自實測開圖延遲、按住方向鍵高速連翻、1:1 放大卡頓與實體記憶體佔用。</p>\n"
                "<h2>1.0.59 基準實測數據（2026-11-22）</h2>\n"
                "<p><strong>測試硬體：</strong>Apple M5 Pro · 64 GB 記憶體 · macOS 26.3.1 · Flipic Lens 1.0.59（arm64 + x86_64 通用執行檔）<br>\n"
                "<strong>測試資料集：</strong>位於內建 SSD 的 50 張不同內容 6000×4000（24 MP）JPEG 照片</p>\n"
                "<table><thead><tr><th>測試項目</th><th>實測結果</th><th>說明</th></tr></thead><tbody>\n"
                f"<tr><td>安裝檔大小（DMG）</td><td>約 {SIZE}</td><td>Apple 晶片與 Intel 通用執行檔 + 14 種介面語言</td></tr>\n"
                "<tr><td>首張照片開啟延遲（<code>firstOpen</code>）</td><td>50 ms</td><td>從開啟資料夾到第一張清晰畫面繪製上螢幕</td></tr>\n"
                "<tr><td>按住方向鍵高速連翻（40 步）</td><td>p50 = 1 ms · 最大 = 2 ms</td><td>40/40 步皆清晰無模糊，<code>blankSamples = 0</code></td></tr>\n"
                "<tr><td>一般節奏翻頁（<code>slowNav</code>）</td><td>p50 = 2 ms · 最大 = 4 ms</td><td>單通道背景預載完整命中</td></tr>\n"
                "<tr><td>1:1 全解析度放大主執行緒停頓</td><td>主執行緒最大 17 ms</td><td>於背景執行緒解碼至 IOSurface（6000px 緩衝）</td></tr>\n"
                "<tr><td>實體記憶體佔用</td><td>開圖 167 MB → 翻頁 245–302 MB → 1:1 峰值 579 MB</td><td>快取上限依電腦總記憶體動態縮放（8 GB／16 GB Mac 會更低）</td></tr>\n"
                "</tbody></table>\n"
                "<h2>大型資料夾與 exFAT 外接硬碟實測（1.0.76–1.0.84，2026 年 12 月）</h2>\n"
                "<table><thead><tr><th>實測情境</th><th>最佳化前</th><th>1.0.84+ 實測</th><th>關鍵改進</th></tr></thead><tbody>\n"
                "<tr><td>exFAT 外接磁碟 48,000–50,000 張照片（看圖視窗 + 工作台）</td><td>約 155 秒（超過 2 分鐘）</td><td><strong>不到 1 秒（約 0.34 秒）</strong></td><td>移除 exFAT／NTFS 上平方級的逐檔路徑查詢</td></tr>\n"
                "<tr><td>在 150,000 張照片的資料夾裡點兩下單張照片</td><td>約 11 秒（內建 SSD）</td><td><strong>首張 0.2–0.3 秒顯示</strong></td><td>點擊的那張立刻亮出，完整清單於背景無縫補齊</td></tr>\n"
                "<tr><td>Pro 工作台開啟 170,000 張照片</td><td>約 10 秒</td><td><strong>約 2 秒顯示首批照片</strong></td><td>非同步資料夾列表 + 掃描閉眼／模糊／OCR 前先詢問</td></tr>\n"
                "<tr><td>4 TB USB 傳統硬碟（exFAT）冷讀取與重新開啟</td><td>冷讀 20 秒／17 次 RAW 讀取</td><td><strong>冷讀 14 秒／1 次讀取</strong></td><td>PNG、PSD 與 RAW 預覽統一快取至 500 MB 本機 SSD LRU</td></tr>\n"
                "<tr><td>重開工作台顯示各星等張數</td><td>重新讀取整個資料夾</td><td><strong>立即顯示</strong></td><td>記憶已讀取的星等；僅重讀 Lightroom／Bridge 修改過的檔案</td></tr>\n"
                "</tbody></table>\n"
                "<h2>誠實說明測試邊界</h2>\n"
                "<ul>\n"
                "<li>以上基準數據是在內建 SSD 上測試 2400 萬畫素合成 JPEG 所得。若換成 4500–6000 萬畫素的相機 RAW 檔（ARW／RAF／CR3）、較舊的 Intel Mac 或外接傳統硬碟，實測數字自然會有所不同。</li>\n"
                "<li>在 8 GB 與 16 GB 記憶體的 Mac 上，預覽圖與全尺寸影像快取會自動依系統實體記憶體比例縮減（預覽約 <code>mem/48</code>、全圖約 <code>mem/24</code>），並在 macOS 發出記憶體壓力通知時主動釋放較遠的照片。</li>\n"
                '<li>針對外接 USB 硬碟與 SD 記憶卡的詳細機制，請見<a href="/zh-hant/guides/fast-photo-viewer-external-hard-drive-mac/">Flipic Lens 如何用 500 MB 本機 SSD 快取加速外接硬碟</a>。</li>\n'
                "</ul>\n"
                "<h2>用你自己的照片資料夾親自重現測試</h2>\n"
                "<p>安裝好 Flipic Lens 後，打開「終端機」執行以下指令（將路徑換成你自己的任一個照片資料夾）：</p>\n"
                '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>\n'
                "<p>程式會自動開啟該資料夾，依序執行 40 步高速連翻、慢速翻頁與 1:1 放大，在終端機印出 <code>BENCH</code> 彙總報表後自動結束，全程不會修改任何檔案。</p>\n"
                '<p>查看近期所有最佳化紀錄請見<a href="/zh-hant/changelog/">版本更新紀錄</a>；想看大型硬碟跨軟體比較請見<a href="/zh-hant/guides/cull-large-photo-folders-exfat-mac/">10 萬張以上照片與 exFAT 外接硬碟軟體評比</a>；十款工具總表請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "為什麼不放一張跟其他競品並排的跑分長條圖？",
                    "各家看圖軟體在縮圖資料庫、快取暖機狀態，以及顯示內嵌預覽還是完整解碼 RAW 上差異極大，廠商自己跑的競品長條圖非常容易失真。我們只公開附帶明確環境條件、能用 --bench 親自驗證的數據，讓你拿自己的資料夾實測最準。",
                ),
                (
                    "在 8 GB 記憶體的 MacBook Air 上跑起來順嗎？",
                    "很順。預覽與全尺寸影像快取會依系統總記憶體自動縮放（8 GB 機型預覽快取上限約 170 MB），全解析度原檔只在你放大時才解碼，且最多僅常駐兩張。",
                ),
            ],
        },
        # 6. open-source-image-viewers-mac
        {
            "path": "/zh-hant/guides/open-source-image-viewers-mac/",
            "short": "Mac 開源看圖軟體推薦",
            "title": "2026 Mac 免費開源看圖軟體推薦：7 款方向鍵翻圖評比",
            "title_suffix": False,
            "desc": "macOS 預覽程式點兩下不能翻資料夾？實測 2026 年 7 款仍在維護的 Mac 免費開源看圖軟體（Flipic Lens、PicView、FlowVision、qView 等）評比。",
            "summary": "7 款持續維護的 Mac 開源看圖工具各自強項，以及 2 款建議跳過的舊專案",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>macOS 內建的「預覽程式」只會在你同時開啟的多個檔案之間切換，所以點兩下單張照片後沒辦法翻看資料夾裡的其他圖片。以下清單整理了能解決這個痛點、且全部採開源授權的 Mac 看圖軟體。所有資訊皆於 2026 年 11 月核對各專案官網、GitHub Releases 與授權條款；最新釋出版本請以各專案頁面為準。</p>\n"
                "<h2>精選 7 款持續維護的開源看圖軟體</h2>\n"
                "<table><thead><tr><th>看圖軟體</th><th>開源授權</th><th>最適合誰</th></tr></thead><tbody>\n"
                "<tr><td>Flipic Lens</td><td>MIT</td><td>追求 Windows 看圖手感的純 Mac 使用者：方向鍵翻完整夾、按住 0 在游標處放大至 100%、評星、標記與攝影挑片</td></tr>\n"
                "<tr><td>PicView</td><td>GPL-3.0</td><td>同時使用 Mac 與 Windows 的人；支援大量影像格式（含相機 RAW），可用 <code>brew install picview</code> 安裝</td></tr>\n"
                '<tr><td><a href="/zh-hant/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>偏好用瀑布流格狀檢視瀏覽資料夾與影片的人；原生 Swift 開發</td></tr>\n'
                "<tr><td>qView</td><td>GPL-3.0</td><td>追求極簡主義：畫面上幾乎只有圖片和標題列，單純用方向鍵翻圖</td></tr>\n"
                "<tr><td>nomacs</td><td>GPL-3.0</td><td>原本就在 Windows 或 Linux 用習慣的人；功能豐富，透過 LibRaw 支援 RAW</td></tr>\n"
                "<tr><td>Oculante</td><td>MIT（部分 GPL）</td><td>看重啟動與翻頁速度並需要輕量修圖功能；以 Rust 編寫</td></tr>\n"
                "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>老牌 Windows 使用者；Mac 版剛脫離測試階段，需 macOS 14 與 Apple 晶片，Pro 功能採付費制</td></tr>\n"
                "</tbody></table>\n"
                "<h2>2 款建議跳過的舊專案</h2>\n"
                "<p>Phew 只能開啟 FLIF 格式，且作者已宣告停止維護。Sequential 的維護分支自 2024 年 9 月後也未再推出新版本。</p>\n"
                "<h2>如果「開源」不是必要條件</h2>\n"
                "<p>XnView MP 對個人與教育用途免費，支援超過 500 種格式，批次轉檔與中繼資料工具相當完整。FastRawViewer（兩台電腦授權 $23.99）直接算圖解碼 RAW 原始資料並附上真實直方圖與峰值對焦，是純 RAW 檢驗專家。Lyn（$29.99）則是介面細緻、支援 HDR 與 RAW 的付費圖片瀏覽器。</p>\n"
                "<h2>怎麼選最適合自己？</h2>\n"
                "<ul>"
                '<li>只想點兩下一張照片就用方向鍵翻完整個資料夾：<a href="/zh-hant/">Flipic Lens</a>、qView 或 PicView，其中 Flipic Lens 的操作手感最接近 IrfanView 或 Honeyview。</li>'
                "<li>工作幾乎都在檢驗 RAW 曝光與對焦細節：FastRawViewer。</li>"
                "<li>想要一套大而全、兼顧管理與批次轉檔的工具：XnView MP。</li>"
                '<li>喜歡一口氣看整面瀑布流格狀縮圖：<a href="/zh-hant/guides/flowvision-alternative/">FlowVision</a>。</li>'
                "</ul>\n"
                "<p>利益揭露：Flipic Lens 由本站團隊開發。看圖、評星、標記、篩選與匯出等核心功能皆免費且採 MIT 開源授權；另有選購的付費 Pro 版提供進階批次與工作台工具，一般日常看圖並不需要購買。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens 底部縮圖底片條與方向鍵翻頁介面" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens：點兩下任一張照片，就能用方向鍵流暢翻完整個資料夾。</figcaption></figure>\n'
                '<p>如果你正在 Photo Mechanic 與輕量看圖軟體之間猶豫，請參考<a href="/zh-hant/guides/photo-mechanic-alternative-mac/">Photo Mechanic 的 Mac 免費替代方案</a>；專注 RAW 看圖流程請見<a href="/zh-hant/guides/view-raw-files-mac/">如何在 Mac 上快速檢視相機 RAW 檔</a>；十款工具完整總覽請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "這幾款 Mac 開源看圖軟體裡，哪一款手感最接近 Windows 看圖或 IrfanView？",
                    "Flipic Lens 與 PicView 最接近 Windows 看圖習慣。Flipic Lens 專為 macOS 原生打造，支援點兩下開圖、方向鍵翻整夾、滑鼠滾輪縮放、按住 0 於游標處 100% 檢查細節，所有快速鍵皆可自訂。",
                ),
                (
                    "想直接翻看 Sony ARW、Canon CR3、Nikon NEF 等相機 RAW，推薦哪幾款？",
                    "Flipic Lens、PicView、FlowVision 與 nomacs 都支援常見相機 RAW 格式；其中 Flipic Lens 還額外內建標準 XMP 星等評分、免費直方圖／過曝／峰值對焦／對焦框疊層，以及外接硬碟 SSD 預覽快取。",
                ),
                (
                    "這些開源看圖軟體會強迫把照片匯入圖庫或複製一份佔硬碟空間嗎？",
                    "不會。這 7 款開源軟體皆直接讀取你的 Finder 資料夾，完全免匯入、無須建立專有圖庫，也不會動到你原本的資料夾結構。",
                ),
            ],
        },
        # 7. xnview-mp-alternative-mac
        {
            "path": "/zh-hant/guides/xnview-mp-alternative-mac/",
            "short": "XnView MP vs Flipic Lens",
            "title": "XnView MP 與 Flipic Lens 比較：Mac 看圖挑片該選哪一款？",
            "title_suffix": True,
            "desc": "XnView MP 支援超多冷門格式、批次轉檔與跨平台選用圖庫；Flipic Lens 則是專注 Mac 資料夾方向鍵翻圖、對焦檢查與 XMP 星等評分的免費開源挑片工具。",
            "summary": "格式支援與批次轉檔交給 XnView MP，日常快速挑片交給 Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                '<p>如果你需要一款跨平台的圖片瀏覽與管理工具，擁有極為龐大的冷門格式清單、批次轉檔、批次重新命名與選用圖庫資料庫，請選 XnView MP。如果你主要只是想打開資料夾、用方向鍵順手翻頁、檢查對焦並幫整場照片快速評星而不碰任何圖庫，請選 <a href="/zh-hant/">Flipic Lens</a>。你也可以兩套並存：用 XnView MP 處理轉檔與歸檔，用 Flipic Lens 完成第一輪高速挑片。</p>\n'
                "<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>收費模式</td><td>個人、教育、公部門與非營利免費；商業使用需付費授權</td><td>免費開源；可選一次買斷 Pro</td></tr>"
                "<tr><td>匯入與圖庫</td><td>資料夾瀏覽；選用 SQLite 圖庫</td><td>免匯入、無須建立圖庫，直接讀取資料夾</td></tr>"
                "<tr><td>RAW 支援</td><td>可瀏覽相機 RAW；非 RAW 顯像修圖模組</td><td>直接開啟相機 RAW；按住 0 在游標處放大至 100%</td></tr>"
                "<tr><td>星等評分</td><td>XMP 附屬檔，星等可與 Lightroom、Bridge 互通</td><td>1–5 星寫入標準 XMP；專有 RAW 使用同名 .xmp 附屬檔</td></tr>"
                "<tr><td>並排比對</td><td>影像比對（Image Compare）最多 4 張</td><td>按 C 兩張、按 ⇧C 四張，縮放與拖曳同步連動</td></tr>"
                "<tr><td>閉眼／模糊／連拍偵測</td><td>官網未列出</td><td>有：清理模式在 Mac 本機自動分組連拍、重複、閉眼與模糊</td></tr>"
                "<tr><td>支援平台</td><td>macOS、Windows 與 Linux</td><td>macOS 12 或更新版本</td></tr>"
                "<tr><td>開源授權</td><td>否</td><td>是（MIT 授權）</td></tr>"
                "</tbody></table>\n"
                "<h2>XnView MP 更強的地方</h2>\n"
                "<ul>"
                "<li><strong>格式覆蓋極廣。</strong>支援海量常見與專業影像、相機 RAW，甚至包含 PDF、DICOM 醫療影像等格式。</li>"
                "<li><strong>強大的批次處理。</strong>內建批次轉檔、批次重新命名，以及與 XnConvert 共用的批次處理模組。</li>"
                "<li><strong>跨平台與選用圖庫。</strong>橫跨 macOS、Windows 與 Linux，並可選用 SQLite 圖庫檢索星等、色彩標籤、關鍵字與中繼資料。</li>"
                "</ul>\n"
                "<p><strong>影像比對功能。</strong>可在單一檢視中最多同時比對四張影像。</p>\n"
                "<h2>Flipic Lens 適合的場景</h2>\n"
                "<ul>"
                "<li><strong>零圖庫負擔。</strong>打開資料夾直接開翻，沒有匯入流程也沒有資料庫要維護。</li>"
                "<li><strong>為對焦與連拍比對而生。</strong>按住 <kbd>0</kbd> 在游標處放大至 100%；按 <kbd>C</kbd> 或 <kbd>⇧C</kbd> 並排比對兩張或四張照片，縮放與平移同步連動。</li>"
                "<li><strong>標準 XMP 星等評分。</strong>1 到 5 星寫入標準 XMP，專有相機 RAW 使用同名 <code>.xmp</code> 附屬檔；<kbd>P</kbd> 鍵保留標記同步存為 Finder 標籤。</li>"
                "</ul>\n"
                f"<p><strong>本機清理模式。</strong>免費在 Mac 本機自動分組相似連拍、重複、閉眼與模糊照片，刪與留全權由你把關。<br>"
                f"<strong>輕巧、免費且本機執行。</strong>安裝檔約 {SIZE}、MIT 開源授權專為 Mac 打造。選購一次買斷（含 7 天免費試用）的 Pro 另增工作台格狀檢視。</p>\n"
                "<h2>兩套搭配使用</h2>\n"
                "<p>把格式轉換、批次改名、跨資料夾圖庫搜尋與跨平台作業交給 XnView MP；需要專注在單一資料夾裡高速挑片時就開 Flipic Lens。由於兩款都能寫入 XMP 星等，建議固定在同一套軟體完成評星步驟，讓 <code>.xmp</code> 附屬檔保持整齊單純。</p>\n"
                '<p>完整十款工具比較請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "XnView MP 是免費的嗎？",
                    "對個人、教育、公部門與非營利組織免費；若用於公司行號商業用途，則需要購買商業授權。",
                ),
                (
                    "XnView MP 支援的檔案格式比 Flipic Lens 多嗎？",
                    "是的。XnView MP 的格式支援清單非常龐大，除了大量相機 RAW 之外，還涵蓋 PDF、DICOM 等多種特殊格式。",
                ),
                (
                    "使用 XnView MP 一定要啟用它的圖庫功能嗎？",
                    "不用。你完全可以直接瀏覽資料夾；圖庫屬於選用功能，主要用來在龐大照片收藏裡快速搜尋。",
                ),
                (
                    "我可以同時安裝並搭配使用 XnView MP 與 Flipic Lens 嗎？",
                    "可以。轉檔、改名與跨平台整理交給 XnView MP，純粹的單夾高速挑片交給 Flipic Lens。",
                ),
            ],
        },
        # 8. apolloone-alternative
        {
            "path": "/zh-hant/guides/apolloone-alternative/",
            "short": "ApolloOne vs Flipic Lens",
            "title": "ApolloOne 與 Flipic Lens 比較：兩款 Mac 原生看圖挑片軟體怎麼選？",
            "title_suffix": True,
            "desc": "ApolloOne 提供完整中繼資料編輯、堆疊、分割檢視、HDR 與快速編修且免匯入；Flipic Lens 則是小巧免費開源、內建本機清理模式的 Mac 挑片軟體。",
            "summary": "中繼資料編輯與快速修圖交給 ApolloOne，第一輪高速挑片交給 Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                '<p>如果你想要一款 Mac 原生看圖軟體，免匯入就能編輯完整中繼資料與 IPTC 關鍵字，並提供分割檢視比對、照片堆疊、HDR 顯示與快速編修，請選 ApolloOne。如果你偏好更小巧、免費且開源的軟體，專注於方向鍵翻頁、對焦檢查、評星與本機清理模式，請選 <a href="/zh-hant/">Flipic Lens</a>。兩套也能順暢分工：用 ApolloOne 處理中繼資料與快速修圖，用 Flipic Lens 完成第一輪初選。</p>\n'
                "<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>收費模式</td><td>免費版；付費 Max 版提供訂閱或買斷授權</td><td>免費開源；可選一次買斷 Pro</td></tr>"
                "<tr><td>匯入與圖庫</td><td>免匯入，直接讀取資料夾</td><td>免匯入、無須建立圖庫，直接讀取資料夾</td></tr>"
                "<tr><td>RAW 支援</td><td>RawBridge 引擎；支援 RAW、HEIF、TIFF 等格式</td><td>直接開啟相機 RAW；按住 0 在游標處放大至 100%</td></tr>"
                "<tr><td>星等評分</td><td>星等、色彩標籤與 Finder 標籤皆寫入 XMP</td><td>1–5 星寫入標準 XMP；專有 RAW 使用同名 .xmp 附屬檔</td></tr>"
                "<tr><td>並排比對</td><td>分割檢視比對（Split-view）</td><td>按 C 兩張、按 ⇧C 四張，縮放與拖曳同步連動</td></tr>"
                "<tr><td>閉眼／模糊／連拍偵測</td><td>自動堆疊（Auto-Stack）與對焦評分（Focus Score）；官網未列出閉眼偵測</td><td>有：清理模式在 Mac 本機自動分組連拍、重複、閉眼與模糊</td></tr>"
                "<tr><td>支援平台</td><td>macOS</td><td>macOS 12 或更新版本</td></tr>"
                "<tr><td>開源授權</td><td>否</td><td>是（MIT 授權）</td></tr>"
                "</tbody></table>\n"
                "<h2>ApolloOne 更強的地方</h2>\n"
                "<ul>"
                "<li><strong>中繼資料與關鍵字編寫。</strong>支援完整 EXIF 與 IPTC 編輯、階層式關鍵字與代碼替換，並以標準 XMP 儲存。</li>"
                "<li><strong>更豐富的檢視與編修工具。</strong>分頁與多視窗、分割檢視比對、HDR 顯示與匯出、影片播放，以及非破壞性快速編修（Quick Edit）。</li>"
                "<li><strong>連拍整理工具。</strong>堆疊與自動堆疊能將整組連拍收合成一張縮圖，對焦評分則協助判別清晰度。</li>"
                "</ul>\n"
                "<p><strong>批次作業。</strong>內建批次重新命名與批次轉檔工具。</p>\n"
                "<h2>Flipic Lens 適合的場景</h2>\n"
                "<ul>"
                f"<li><strong>極簡輕量且開源。</strong>安裝檔僅約 {SIZE}，採 MIT 開源授權，免匯入、不建圖庫。</li>"
                "<li><strong>免設定立刻開挑。</strong>點兩下照片、方向鍵翻整夾，按住 <kbd>0</kbd> 檢查對焦、按 <kbd>C</kbd> 或 <kbd>⇧C</kbd> 並排比對、按 <kbd>1</kbd>–<kbd>5</kbd> 評星、按 <kbd>P</kbd> 標記保留。</li>"
                "<li><strong>星等與標記放在標準位置。</strong>星等以標準 XMP 儲存（專有 RAW 使用同名 <code>.xmp</code> 附屬檔），<kbd>P</kbd> 鍵標記寫入 Finder 標籤。</li>"
                "</ul>\n"
                "<p><strong>本機清理模式。</strong>免費在 Mac 本機自動分組連拍、重複、閉眼與模糊，最後由你決定去留。<br>"
                "<strong>需要時再選購 Pro。</strong>一次買斷（含 7 天試用）的工作台新增專案格狀檢視、一鍵放大至雙眼、畫面內容與文字本機搜尋等進階工具。</p>\n"
                "<h2>兩套搭配使用</h2>\n"
                "<p>需要編寫 IPTC 中繼資料、整理關鍵字、處理 HDR 或做非破壞性快速編修時開 ApolloOne；純粹要打開一個資料夾完成第一輪快速挑片時用 Flipic Lens。Flipic Lens 可檢視檔案中的 IPTC 圖說並提供裁切與拉直，但不編輯中繼資料也不做色彩調整。兩款都會將星等寫入 XMP，建議由其中一套負責評星階段，讓附屬檔維持整潔。</p>\n"
                '<p>完整十款工具比較請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "ApolloOne 是免費的嗎？",
                    "它提供免費版；進階的 Max Edition 為付費升級，提供 14 天試用，並有訂閱制與買斷授權兩種方案。",
                ),
                (
                    "ApolloOne 需要先把照片匯入圖庫嗎？",
                    "不需要。依照官方說明，ApolloOne 免匯入任何檔案即可直接瀏覽資料夾。",
                ),
                (
                    "這兩款軟體哪一個能自動找出閉眼照片？",
                    "Flipic Lens 的清理模式會在 Mac 本機自動分組閉眼、模糊、連拍與重複照片；ApolloOne 官方文件列出的是連拍堆疊與對焦評分，未列出閉眼偵測功能。",
                ),
                (
                    "我可以同時使用 ApolloOne 與 Flipic Lens 嗎？",
                    "可以。用 ApolloOne 處理中繼資料、HDR 與快速編修，用 Flipic Lens 做免建庫的第一輪高速挑片。",
                ),
            ],
        },
        # 9. flowvision-alternative
        {
            "path": "/zh-hant/guides/flowvision-alternative/",
            "short": "FlowVision vs Flipic Lens",
            "title": "FlowVision 與 Flipic Lens 比較（2026）：Mac 開源看圖軟體該選哪款？",
            "title_suffix": True,
            "desc": "兩款熱門 Mac 原生 Swift 免費開源看圖軟體正面比較：瀑布流格狀瀏覽 vs 方向鍵單張 RAW 挑片、外接硬碟快取、影片播放與 macOS 版本需求完整解析。",
            "summary": "兩款免費開源的 Mac 原生 Swift 看圖軟體正面對決",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p><strong>FlowVision</strong> 與 <strong>Flipic Lens</strong> 是 macOS 上最受歡迎的兩款免費開源原生 Swift 看圖軟體，但兩者的核心思維截然不同。FlowVision 以瀑布流或格狀版面開啟整個資料夾，讓照片與影片同屏展開；Flipic Lens 則主打單張滿版檢視，讓你點兩下任一張照片就能按 <kbd>←</kbd> <kbd>→</kbd> 翻完整夾、放大 100% 檢查對焦，並用標準 XMP 星等挑選保留片。兩款並非彼此的複製品，哪一款比較好用，完全取決於你是偏好「格狀瀏覽」還是「單張逐幀挑片」。</p>\n"
                "<h2>FlowVision 與 Flipic Lens 重點規格對照</h2>\n"
                "<table><thead><tr><th>項目</th><th>FlowVision（macOS）</th><th>Flipic Lens（macOS）</th></tr></thead><tbody>\n"
                "<tr><td>價格</td><td>免費</td><td>核心免費；可選一次買斷 Pro</td></tr>\n"
                "<tr><td>開源授權</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                "<tr><td>最低系統需求</td><td>macOS 11.0+</td><td>macOS 12.0+（Apple 晶片與 Intel）</td></tr>\n"
                "<tr><td>主要檢視方式</td><td>瀑布流與格狀瀏覽器</td><td>單張看圖視窗 + 底部縮圖底片條（Pro 工作台提供格狀檢視）</td></tr>\n"
                "<tr><td>相機 RAW 支援</td><td>支援</td><td>支援（20+ 種 RAW 格式 + 成對 JPG／RAW 無損 90° 旋轉）</td></tr>\n"
                "<tr><td>影片播放</td><td>直接整合於同一個格狀檢視中</td><td>依資料夾順序於看圖視窗內直接播放 MP4／MOV／M4V</td></tr>\n"
                "<tr><td>挑片與 XMP 星等</td><td>檔案管理、標籤與評分</td><td>1–5 XMP 星等與 6–9 色彩標籤（Lightroom／Capture One 可讀）、本機清理模式</td></tr>\n"
                "<tr><td>對焦與曝光檢查</td><td>基本檢視與縮放</td><td>免費按住 <kbd>0</kbd> 放大至 100%、<kbd>H</kbd> 直方圖、<kbd>J</kbd> 過曝警示、<kbd>K</kbd> 峰值對焦、<kbd>A</kbd> 相機對焦框</td></tr>\n"
                "<tr><td>外接硬碟／記憶卡快取</td><td>標準資料夾讀取</td><td>內建 500 MB Mac 本機 SSD 預覽快取 + 傳統硬碟循序讀取</td></tr>\n"
                "<tr><td>最適合情境</td><td>瀏覽設計參考素材庫與圖影混合資料夾</td><td>拍完收工免匯入、用方向鍵高速挑 RAW</td></tr>\n"
                "</tbody></table>\n"
                "<h2>FlowVision 的強項與限制</h2>\n"
                "<p>當你習慣以「整個資料夾的視覺總覽」來找圖時，FlowVision 表現非常亮眼。它最具代表性的瀑布流排版能把不同長寬比的圖片自然並排呈現而不硬性裁切，極適合拿來逛下載資料夾、設計靈感素材庫以及圖片加影片的混合歸檔。瀏覽過程中還能直接搬移、複製、重新命名、加標籤與跨資料夾跳轉。它以原生 Swift 編寫，採 GPL-3.0 授權，並支援 macOS 11.0 或更新版本。</p>\n"
                "<p>相對地，FlowVision 在單張攝影挑片上會略顯繁重：如果你的目標是拍完照後點兩下 RAW 檔，用方向鍵一路掃過 500 張連拍、確認眼神準焦、檢查直方圖與對焦框，再把 XMP 星等直接交給 Lightroom 或 Capture One，一款專職挑片的看圖軟體能省下許多操作阻力。</p>\n"
                "<h2>Flipic Lens 的強項與限制</h2>\n"
                f'<p><a href="/zh-hant/">Flipic Lens</a> 從完全相反的工作流程出發：單張照片填滿整個視窗，下方配上可自由捲動的縮圖底片條。在 Finder 點兩下任一張照片就能用 <kbd>←</kbd> <kbd>→</kbd> 翻完整夾；按住 <kbd>0</kbd> 在游標處檢視 100% 銳利度，按 <kbd>H</kbd>／<kbd>J</kbd>／<kbd>K</kbd>／<kbd>A</kbd> 叫出即時 RGB 直方圖、過曝警示、峰值對焦與相機對焦框，按 <kbd>1</kbd>–<kbd>5</kbd> 寫入標準 XMP 星等（專有 RAW 使用非破壞性 <code>.xmp</code> 附屬檔）。免費的「清理模式」能在 Mac 本機分組連拍、重複、閉眼與模糊，內建 500 MB 本機 SSD 快取則能大幅加速外接硬碟與 exFAT SD 記憶卡。Flipic Lens 採 MIT 授權（安裝檔約 {SIZE}，需 macOS 12+）。</p>\n'
                "<p>Flipic Lens 免費版刻意收斂的地方在於：如果你最主要的需求是用免費瀑布流格狀總覽來整理大量參考素材或複雜的資料夾樹狀管理，FlowVision 一打開就能免費滿足（Flipic Lens 則是將多資料夾專案格狀檢視放在選購的 Pro 工作台裡）。</p>\n"
                "<h2>FlowVision 與 Flipic Lens 該怎麼選？</h2>\n"
                "<ul>"
                "<li><strong>選 FlowVision：</strong>如果你想要免費的瀑布流或格狀排版，一口氣掃描整夾圖片與影片，或是你的 Mac 停留在 macOS 11／12。</li>"
                "<li><strong>選 Flipic Lens：</strong>如果你想要點兩下就能像 Windows 一樣用方向鍵翻整夾、在外接硬碟高速挑 RAW、與 Lightroom／Capture One 同步 XMP 星等，並免費使用峰值對焦、直方圖與對焦框疊層。</li>"
                "<li><strong>兩款都裝最省事：</strong>兩套都是免費、輕量、開源且無圖庫綁定的 Mac 原生軟體，許多使用者會用 FlowVision 瀏覽素材格狀牆，同時把 Flipic Lens 設為點兩下開圖的預設看圖軟體。</li>"
                "</ul>\n"
                "<h2>FlowVision 專案資訊與相關連結</h2>\n"
                '<p>FlowVision 維護於 <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> 與 <a href="https://flowvision.app/">flowvision.app</a>（GPL-3.0 授權、macOS 11.0+，支援相機 RAW 與影片）。更多 Mac 軟體選型請見<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>與<a href="/zh-hant/guides/open-source-image-viewers-mac/">Mac 免費開源看圖軟體推薦</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "在 macOS 上，FlowVision 跟 Flipic Lens 哪一個比較好？",
                    "如果你習慣用瀑布流或格狀版面同時瀏覽大量照片與影片（或系統為 macOS 11／12），FlowVision 較合適；如果你偏好點兩下開單張、用方向鍵翻頁、檢查 100% 對焦／直方圖／對焦框、在外接硬碟挑 RAW 並同步 XMP 星等給 Lightroom 或 Capture One，Flipic Lens 會更順手。",
                ),
                (
                    "FlowVision 和 Flipic Lens 都是免費開源的 Mac 軟體嗎？",
                    "是的。FlowVision 採 GPL-3.0 免費開源授權；Flipic Lens 的核心看圖與挑片工具則採 MIT 免費開源授權。",
                ),
                (
                    "FlowVision 在 macOS 上支援相機 RAW 與影片播放嗎？",
                    "支援。FlowVision 可直接在資料夾瀏覽器中開啟相機 RAW 與播放影片。Flipic Lens 同樣支援 20+ 種相機 RAW 與同夾播放 MP4／MOV 影片，並額外提供成對 JPG+RAW 無損 90° 旋轉與外接硬碟 SSD 預覽快取。",
                ),
                (
                    "想要像 FlowVision 一樣開源、但改走方向鍵單張挑片的 Mac 替代軟體有嗎？",
                    "Flipic Lens 就是最貼近的開源替代選擇：點兩下任一張照片、用 ← → 翻完整夾、按住 0 放大至 100% 檢查對焦，並以 1–5 鍵寫入標準 XMP 星等。",
                ),
                (
                    "FlowVision 和 Flipic Lens 可以共用同一個照片資料夾嗎？",
                    "完全可以。兩套軟體都不會把照片鎖進專有資料庫，而是直接讀取你原本的 Finder 資料夾。",
                ),
            ],
        },
        # 10. read-iptc-caption-mac
        {
            "path": "/zh-hant/guides/read-iptc-caption-mac/",
            "short": "在 Mac 讀取 IPTC 圖說",
            "title": "如何在 Mac 讀取與翻譯照片的 IPTC 圖說（Description）中繼資料？",
            "title_suffix": True,
            "desc": "照片圖說儲存在檔案的 IPTC Description 欄位中。本文說明如何在 Mac 預覽程式的檢閱器尋找圖說，或用免費的 Flipic Lens 按 I 一鍵檢視並離線翻譯外文圖說。",
            "summary": "照片圖說儲存在哪個欄位，以及如何在 Mac 快速查看與本機離線翻譯",
            "published": "2026-11-14",
            "updated": UPDATED,
            "body": (
                "<p>寫給照片的文字圖說，會直接保存在影像檔案內部——位於 IPTC 照片中繼資料標準所稱的 <strong>Description</strong> 欄位中。在 Mac 上，你可以打開「預覽程式」的檢閱器去翻找，或者直接用 Flipic Lens 開啟照片按下 <kbd>I</kbd>，照片資訊面板的最上方就會立刻把圖說完整呈現出來。</p>\n"
                "<h2>照片圖說究竟儲存在哪裡？</h2>\n"
                '<p>IPTC 規範將 Description 定義為「影像的文字說明，包含圖說（caption）」，並標示為 Caption/Description。在 XMP 中它對應 <code>dc:description</code>，在較舊的 IIM 格式中則對應 <code>2:120 Caption/Abstract</code>（參見 <a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">IPTC Photo Metadata Standard 2025.1, Description</a>）。</p>\n'
                '<p>緊鄰在旁的是 Headline（標題摘要），規範定義為「圖說的簡短概要」，並特別強調 Headline 並不等同於 Title（<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">Headline</a>）。這兩個欄位皆屬於 IPTC Core——IPTC 標準的兩大架構之一，另一架構為 IPTC Extension（<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo Metadata Standard</a>）。</p>\n'
                "<h2>在 macOS「預覽程式」裡尋找圖說</h2>\n"
                '<p>依據 Apple 的預覽程式說明文件，檢閱器視窗可用來檢視影像的各項資訊，「例如檔案大小、作者名稱與影像解析度」。用預覽程式打開照片後，點擊工具列的「資訊（i）」按鈕；檢閱器內的「更多資訊」分頁可用來檢視不同格式的影像中繼資料與拍攝資訊，「關鍵字」分頁則列出指派給圖片的關鍵字（<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">在預覽程式中檢視 PDF 和影像的相關資訊</a>）。</p>\n'
                "<p>由於 Apple 官方說明並未逐一列出各欄位位置，你通常得在「更多資訊」的不同分頁裡自行尋找圖說內容。</p>\n"
                "<h2>用 Flipic Lens 一鍵讀取 IPTC 圖說</h2>\n"
                "<ol>"
                "<li>在 Flipic Lens 開啟照片，並隨時可用方向鍵翻看同資料夾的其他照片。</li>"
                "<li>按下 <kbd>I</kbd> 打開照片資訊面板。檔案中紀錄的標題（IPTC Headline）與圖說（IPTC Description）會直接顯示在最上方，下方依序為作者、署名、版權、地點與關鍵字。</li>"
                "<li>按下 <kbd>⇧I</kbd>（或點面板右上角切換鍵），即可在「精簡」與「全部」之間切換。</li>"
                "</ol>\n"
                "<p>「全部」檢視分為六大區塊：說明、署名與版權、拍攝、影像、地點與檔案，包含色彩模式、方向、解析度以及通訊社發稿參考編號（Transmission Reference）。面板中的文字皆可直接選取複製，圖說內的網址也能直接點擊開啟。上述功能全部包含在免費版中。</p>\n"
                "<h2>本機離線翻譯外文圖說</h2>\n"
                "<p>當照片圖說的語言與你的介面語言不同時，圖說下方會自動出現「翻譯」按鈕；點一下就會在原文下方顯示譯文，同時保留原文方便對照。</p>\n"
                "<p>Flipic Lens 呼叫的是 macOS 系統內建的翻譯框架，全程在你的 Mac 本機執行，文字絕不會上傳至任何伺服器。首次翻譯某個語言時，macOS 會詢問是否下載該語言離線包。圖說翻譯功能需要 macOS 15 或更新版本。</p>\n"
                "<p>如果你希望每翻一張外文照片都自動翻好而不必逐張點擊，可以到「設定 › 檢視 › 自動翻譯照片圖說」開啟（預設關閉）。</p>\n"
                "<h2>專注讀取，不改動中繼資料</h2>\n"
                '<p><a href="/zh-hant/">Flipic Lens</a> 僅讀取 IPTC 中繼資料，不會修改圖說或其他欄位。若需要撰寫圖說、更改版權宣告或批次加入關鍵字，請使用支援寫入 IPTC 的專用中繼資料編輯器、素材管理瀏覽器或專業匯入交稿軟體；各工具支援範圍可參考<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 中開啟照片",
                "按 I 開啟照片資訊面板，檔案裡的標題（Headline）與圖說（Description）會直接顯示在最上方",
                "按 ⇧I 在「精簡」與「全部」六大中繼資料分組之間切換",
                "若圖說為其他語言，點擊圖說下方的「翻譯」即可在本機離線翻譯（需 macOS 15 或更新版本）",
            ],
            "faq": [
                (
                    "照片的圖說文字是儲存在檔案裡的哪個欄位？",
                    "儲存在檔案中繼資料的 IPTC Description（標示為 Caption/Description）欄位中；在 XMP 格式下是 dc:description，在舊版 IIM 格式下則是 2:120 Caption/Abstract。",
                ),
                (
                    "在 Mac 上怎麼檢視照片的說明（Description）中繼資料？",
                    "在預覽程式裡開啟照片、點選工具列的「資訊」鈕開啟檢閱器，再到「更多資訊」中尋找；或者直接用 Flipic Lens 開圖並按 I，圖說就會直接顯示在資訊面板最上方。",
                ),
                (
                    "Flipic Lens 可以編輯或修改照片的 IPTC 圖說嗎？",
                    "不行。Flipic Lens 只負責讀取 IPTC 資料而不做編輯；若要改寫圖說或關鍵字，請搭配支援 IPTC 寫入的工具（如 Photo Mechanic、Adobe Bridge 或 ApolloOne）。",
                ),
                (
                    "翻譯照片圖說時，文字會被傳送到網路伺服器嗎？",
                    "不會。翻譯功能使用 macOS 內建的本機翻譯引擎，全程離線在你的 Mac 上運算；首次翻譯特定語言時系統會提示下載該語言套件，此功能需 macOS 15 或更新版本。",
                ),
                (
                    "查看與翻譯 IPTC 圖說是 Pro 付費功能嗎？",
                    "不是。照片資訊面板、IPTC 圖說檢視與本機離線翻譯全都包含在免費版裡。",
                ),
            ],
        },
        # 11. view-raw-files-mac
        {
            "path": "/zh-hant/guides/view-raw-files-mac/",
            "short": "在 Mac 快速看 RAW 檔",
            "title": "如何在 Mac 上快速檢視相機 RAW 檔？免匯入方向鍵翻頁與對焦檢查教學",
            "title_suffix": True,
            "desc": "在 Mac 上直接用方向鍵翻看整夾 ARW、CR2、CR3、NEF、RAF 與 DNG 相機 RAW 檔，按住 0 放大至 100% 檢查對焦、1–5 鍵寫入 XMP 星等，並輕鬆處理同名 RAW+JPG 配對。",
            "summary": "直接打開 RAW 資料夾、方向鍵翻頁、100% 檢查對焦與 RAW+JPG 成對管理",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>把相機記憶卡裡的 RAW 檔複製到 Mac 資料夾後，用 Flipic Lens 打開該資料夾、點兩下任一張照片，就能立刻按 <kbd>←</kbd> <kbd>→</kbd> 翻看整夾照片。完全免匯入、無須建立編目。Flipic Lens 支援各大品牌常見相機 RAW 格式，包含 ARW、CR2、CR3、NEF、RAF 與 DNG。</p>\n"
                "<h2>「快速查看」還是「資料夾看圖軟體」？</h2>\n"
                "<p>macOS 內建的「快速查看（Quick Look）」適合隨手瞄幾張檔案：在 Finder 選取幾個檔案、按 <kbd>空白鍵</kbd>，再用方向鍵在選取範圍內切換。當你早就知道要看哪幾張時很好用，但它的限制是只能看「已選取的檔案」，而非整個資料夾。</p>\n"
                "<p>此外，快速查看是暫時性的——一旦關掉視窗，剛剛的選取狀態就沒了。專用的資料夾看圖軟體會幫你保留目前進度，中間去泡杯咖啡回來還能接著同一張繼續往下看。</p>\n"
                '<p>如果你想從第一張開始順著整個資料夾一路看下去，資料夾看圖軟體會順手得多。Flipic Lens 直接讀取資料夾原始內容，下一張永遠是資料夾裡的下一張，而不是你不小心漏選後的結果（關於預覽程式與快速查看的操作細節，請見<a href="/zh-hant/guides/mac-preview-next-image/">Mac 預覽程式看下一張照片的 3 種解法</a>）。你也能隨時依檔名、拍攝日期、修改日期或檔案大小重新排序。</p>\n'
                "<h2>評星之前，先確認有沒有準焦</h2>\n"
                "<p>把滑鼠游標指向人物眼睛或任何細節部位，按住 <kbd>0</kbd> 就能在游標處立刻放大至 100%；放開按鍵隨即退回整張預覽。按 <kbd>I</kbd> 檢視機身、鏡頭、快門、光圈、ISO 與拍攝日期。遇到兩張連拍難分軒輊時，按 <kbd>C</kbd> 兩張並排比對，或按 <kbd>⇧C</kbd> 四張並列。</p>\n"
                "<p>拍連拍時，並排比對能省去前後反覆切換、靠記憶猜哪一張比較銳利的痛苦。比對視窗的縮放倍率與平移位置會同步連動，檢查眼神與表情變化特別清楚。</p>\n"
                "<p>確認過關就按 <kbd>1</kbd> 到 <kbd>5</kbd> 給予星等，按 <kbd>P</kbd> 標記保留。星等評分以標準 XMP 儲存：JPEG、HEIC 與 TIFF 直接寫入檔案本身，專有相機 RAW 則建立同名 <code>.xmp</code> 附屬檔，不會改寫 RAW 原始檔任何一個位元組。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens 按住 0 在滑鼠游標處放大至 100% 檢查對焦" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按住 0 鍵在游標處放大至 100% 檢查對焦；放開即回到整張預覽。</figcaption></figure>\n'
                "<h2>一套順手的 RAW 檢視與初選步驟</h2>\n"
                "<ol>"
                "<li>先把記憶卡檔案完整複製到硬碟資料夾，先別急著改檔名。</li>"
                '<li>用 <a href="/zh-hant/">Flipic Lens</a> 打開資料夾從頭開始翻頁，看到疑似沒準焦的畫面就按住 <kbd>0</kbd> 確認。</li>'
                "<li>用 <kbd>1</kbd>–<kbd>5</kbd> 幫保留片評星、按 <kbd>P</kbd> 標記要修的照片，最後統一處理淘汰的廢片。</li>"
                "</ol>\n"
                "<h2>同名 RAW 與 JPG 成對檔案怎麼處理？</h2>\n"
                "<p>如果你的相機設為 RAW+JPG 雙格式儲存，Flipic Lens 免費版會把它們顯示為兩張照片，但在評星、刪除、移動或匯出時依然自動視為同一組配對，清理模式也會將它們算作同一張畫面。若升級 Pro 版，還可開啟「合併顯示 JPG 與 RAW」將配對合為單張檢視，隨時按 <kbd>V</kbd> 原地切換看 RAW 或看 JPG。</p>\n"
                '<p>想更深入挑連拍，請參考<a href="/zh-hant/guides/compare-photos-side-by-side-mac/">如何在 Mac 上並排比對相似照片</a>。想把 Flipic Lens 設為預設看圖軟體，只要按 <kbd>⌘,</kbd> 打開設定並點擊「設為預設看圖軟體」，常見圖片與相機 RAW 一次全部設妥。</p>\n'
                '<p>還在挑選合適的軟體？延伸閱讀<a href="/zh-hant/guides/open-source-image-viewers-mac/">Mac 免費開源看圖軟體推薦</a>；如果要整理一整場活動照片，可參考<a href="/zh-hant/guides/cull-photos-on-mac/">Mac 活動照片快速挑片教學</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "用 Flipic Lens 看相機 RAW 檔會改寫原始檔案嗎？",
                    "不會。瀏覽照片時只做唯讀讀取；就算給予星等評分，對專有相機 RAW 也只會寫入同名 .xmp 附屬檔，RAW 原始檔本體完全不受影響。",
                ),
                (
                    "可以把同名 RAW 和 JPG 合併顯示成一張照片嗎？",
                    "免費版會分開顯示兩張，但評星、刪除、移動與匯出時仍會成對同步處理；Pro 版可將同名 RAW+JPG 合併為單張顯示，並隨時按 V 鍵切換檢視。",
                ),
                (
                    "Flipic Lens 支援開啟哪些相機 RAW 格式？",
                    "支援所有主流相機 RAW，包含 Sony ARW、Canon CR2／CR3、Nikon NEF、Fujifilm RAF 與 DNG 等；凡是 macOS 系統支援解碼的 RAW 格式通常也都能直接開啟。",
                ),
            ],
        },
        # 12. irfanview-for-mac
        {
            "path": "/zh-hant/guides/irfanview-for-mac/",
            "short": "IrfanView Mac 替代方案",
            "title": "IrfanView 有 Mac 版嗎？從 Windows 跳槽 Mac 的 3 款免費看圖替代軟體",
            "title_suffix": True,
            "desc": "IrfanView 與 Honeyview 皆僅支援 Windows，並沒有官方 Mac 版。如果你剛換 Mac、懷念點兩下方向鍵翻圖與滑鼠滾輪縮放，推薦試試 Flipic Lens、XnView MP 或 qView。",
            "summary": "IrfanView 與 Honeyview 沒有官方 Mac 版，依操作手感挑選最適合的原生替代品",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>IrfanView、Honeyview 與 Windows 內建相片檢視器的操作直覺如出一轍：點兩下開一張圖、按方向鍵換下一張、轉動滑鼠滾輪縮放。但 macOS 的「預覽程式」偏偏不是這樣運作，這往往是剛從 Windows 換到 Mac 的人第一個最不習慣的地方。</p>\n"
                "<h2>IrfanView 有官方 Mac 版嗎？</h2>\n"
                "<p>沒有。IrfanView 官方僅支援 Windows，Bandisoft 推出的 Honeyview 同樣只有 Windows 版。網路上任何標榜「IrfanView for Mac」的下載頁，不是掛羊頭賣狗肉的其他軟體，就是用 Wine 打包的 Windows 版本，下載非官方安裝檔時務必提高警覺。</p>\n"
                "<h2>3 款真正原生支援 macOS 的免費替代軟體</h2>\n"
                f'<p><strong><a href="/zh-hant/">Flipic Lens</a>：</strong>免費開源，安裝檔僅約 {SIZE}。點兩下任一張照片就能按 <kbd>←</kbd> <kbd>→</kbd> 翻完整個資料夾；預設就能用滑鼠滾輪縮放；按住 <kbd>0</kbd> 在游標處放大至 100%。所有快速鍵都能自訂，如果你有裝 Mos 反轉滑鼠滾輪方向，也能在設定裡把縮放方向調成自己順手的樣子。</p>\n'
                "<p><strong>XnView MP：</strong>功能完整的跨平台看圖與管理軟體，個人使用免費；擅長大量格式轉換與中繼資料整理，但介面元素較多。</p>\n"
                "<p><strong>qView：</strong>極簡風格的開源看圖器，畫面上幾乎只有照片本身，刻意維持極少功能以換取純粹體驗。</p>\n"
                "<h2>從 Windows 換到 Mac 要適應的三個細節</h2>\n"
                "<ul>"
                "<li><strong>設定預設看圖軟體：</strong>在 Flipic Lens 的「設定」裡點一下「設為預設看圖軟體」，就能一次取代預覽程式。</li>"
                "<li><strong>刪除照片的按鍵：</strong>macOS 上要把照片移至垃圾桶得按 <kbd>⌘⌫</kbd>，單按 Delete 鍵並不會刪檔。</li>"
                "<li><strong>滑鼠滾輪方向：</strong>macOS 預設採用與 Windows 相反的「自然捲動」，可在「系統設定」調整，或搭配免費工具 Mos 只反轉外接滑鼠滾輪、保留軌跡板原本手勢。</li>"
                "</ul>\n"
                '<p>想了解為什麼 macOS 預覽程式不能直接按方向鍵換圖與完整解決步驟，請見<a href="/zh-hant/guides/mac-preview-next-image/">Mac 預覽程式怎麼看下一張照片？方向鍵沒反應的 3 種解法</a>，或查看<a href="/zh-hant/compare/">Mac 看圖與挑片軟體比較總覽</a>。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens 按住 0 在滑鼠游標處放大至 100% 檢查細節" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按住 0 鍵在滑鼠游標處放大至 100%；放開立即回到符合視窗大小。</figcaption></figure>'
            ),
            "howto": [],
            "faq": [
                (
                    "網路上搜尋到的「IrfanView for Mac」下載連結可以安心安裝嗎？",
                    "不建議。IrfanView 官方從未推出 macOS 原生版本，非官方網站提供的「Mac 版」多半是透過 Wine 封裝或夾帶不相干程式的安裝檔，建議改用原生支援 macOS 且已通過 Apple 公證的開源軟體如 Flipic Lens。",
                ),
                (
                    "在 Mac 上怎麼像 Windows 看圖軟體一樣用滑鼠滾輪直接縮放照片？",
                    "macOS 預覽程式與快速查看都不支援單純轉動滾輪直接縮放。安裝 Flipic Lens 後，預設就能在滑鼠游標位置直接以滾輪流暢縮放，也能在設定裡切換成「滾輪翻頁」或反轉縮放方向。",
                ),
                (
                    "為什麼在 Mac 上看照片時，單按鍵盤的 Delete 鍵刪不掉照片？",
                    "這是 macOS 的系統慣例：刪除檔案必須按 ⌘⌫（Command + Delete）才會將照片移至垃圾桶，避免誤觸。在 Flipic Lens 裡同樣沿用 ⌘⌫ 刪檔，且支援按 ⌘Z 立刻還原，也允許在設定裡自訂成其他快速鍵。",
                ),
            ],
        },
        # 13. batch-convert-heic-to-jpg-mac
        {
            "path": "/zh-hant/guides/batch-convert-heic-to-jpg-mac/",
            "short": "Mac 批次把 HEIC 轉 JPG",
            "title": "Mac 怎麼把 HEIC 批次轉成 JPG？4 種免費方法一次整理（含大量轉檔）",
            "title_suffix": True,
            "desc": "iPhone 拍的 HEIC 照片傳到 Windows 或網頁表單打不開？教你 4 種免費的 Mac 批次轉檔方法：Finder 快速動作、預覽程式匯出、終端機 sips 指令，以及 Flipic Lens 整夾一鍵轉檔。",
            "summary": "Finder 快速動作、預覽程式匯出、sips 終端機指令，或用 Flipic Lens 整夾批次轉檔",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>iPhone 預設會把照片存成 HEIC 格式：檔案體積小、畫質又好，但傳給 Windows 電腦、上傳部分網頁表單或較舊的辦公軟體時常常打不開。其實在 Mac 上不必花錢買轉檔軟體就能批次轉成 JPG，四種免費方法的差別只在於一次能處理多少張，以及要點幾下滑鼠。</p>\n"
                "<h2>1. Finder 內建：「轉換影像」快速動作</h2>\n"
                "<ol>"
                "<li>在 Finder 選取要轉檔的 HEIC 檔案。</li>"
                "<li>按右鍵（或 Control + 點一下），選擇「快速動作 › 轉換影像」。</li>"
                "<li>格式選「JPEG」、影像大小選「實際大小」，再點「轉換為 JPEG」。</li>"
                "</ol>\n"
                "<p>轉好的 JPG 會直接出現在原檔旁邊。從 macOS 12 起即原生內建，處理幾十張照片最順手。</p>\n"
                "<h2>2. 用「預覽程式」批次匯出</h2>\n"
                "<p>把多張 HEIC 一起在預覽程式裡打開，於左側縮圖側邊欄按 <kbd>⌘A</kbd> 全選，接著點選「檔案 › 輸出所選影像…」，在底部點擊「選項」並將格式設為 JPEG 後匯出。</p>\n"
                "<h2>3. 終端機一行 <code>sips</code> 指令</h2>\n"
                '<pre><code>mkdir -p jpg &amp;&amp; for f in *.HEIC *.heic; do [ -e "$f" ] &amp;&amp; sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                "<p>在終端機切到照片所在資料夾後貼上執行。所有轉好的檔案會整齊輸出到新建的 <code>jpg</code> 子資料夾，一次轉幾千張也沒問題。</p>\n"
                "<h2>4. Flipic Lens：整夾視覺化批次轉檔</h2>\n"
                "<ol>"
                '<li>用 <a href="/zh-hant/">Flipic Lens</a> 開啟照片資料夾。</li>'
                "<li>點選選單「工具 › 批次轉換格式…」，或直接按快速鍵 <kbd>⇧⌘C</kbd>。</li>"
                "<li>格式選擇 JPEG、依需求調整畫質滑桿並按下開始，全程附帶即時進度條與取消按鈕。</li>"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Flipic Lens 批次轉換格式視窗，支援轉為 JPEG、PNG 與 HEIC" width="1440" height="900" loading="lazy" decoding="async"><figcaption>轉檔結果會自動存進子資料夾，原始 HEIC 檔案完全不受影響。</figcaption></figure>'
            ),
            "howto": [
                "用 Flipic Lens 開啟裝有 HEIC 照片的資料夾",
                "選擇「工具 › 批次轉換格式…」（或按快速鍵 ⇧⌘C）",
                "將輸出格式選為 JPEG、設定品質後點擊開始轉檔",
            ],
            "faq": [
                (
                    "批次把 HEIC 轉成 JPG 時，原本的 HEIC 檔案會被覆蓋或刪掉嗎？",
                    "不會。這四種方法都不會刪除原本的 HEIC 檔案；其中終端機 sips 指令與 Flipic Lens 還會把轉好的 JPG 獨立放進子資料夾，不會跟原檔混在一起。",
                ),
                (
                    "如果資料夾裡有上千張 iPhone HEIC 照片，哪一種方法最穩最快？",
                    "不熟悉命令列的話，建議用 Flipic Lens 的「批次轉換格式」（⇧⌘C），可自訂品質並查看即時進度條與隨時取消；習慣使用終端機的人則可用內建的 sips 迴圈指令一次跑完。",
                ),
                (
                    "用 Flipic Lens 批次轉成 JPG 時，可以順便移除定位或隱私資訊嗎？",
                    "可以。Flipic Lens 在匯出與批次轉檔時支援移除隱私中繼資料（包含 GPS 座標與相機／鏡頭序號），方便將照片安心上傳至網路或傳送給客戶。",
                ),
            ],
        },
        # 14. check-focus-histogram-zebra-mac
        {
            "path": "/zh-hant/guides/check-focus-histogram-zebra-mac/",
            "short": "直方圖、峰值對焦與對焦框",
            "title": "Mac 挑片必備：免費檢查峰值對焦、相機對焦框、直方圖與過曝警示",
            "title_suffix": True,
            "desc": "不必先把全部照片匯入 Lightroom！用免費的 Flipic Lens 在 Mac 資料夾裡直接按 H 看即時 RGB 直方圖、J 看過曝／暗部斑馬紋、K 看峰值對焦、A 顯示相機對焦框。",
            "summary": "匯入 Lightroom 之前，用 H／J／K／A 四個單鍵疊層完成曝光與對焦檢查",
            "published": "2026-11-23",
            "updated": UPDATED,
            "body": (
                '<p>只靠縮圖挑片，很容易把微微前移焦的人像、或高光完全死白救不回來的畫面誤送進修圖編目；反過來，為了確認曝光與準焦而把整張記憶卡全部匯入 Lightroom 又非常耗時。使用 <a href="/zh-hant/">Flipic Lens</a>，直接在資料夾看圖視窗按下 <kbd>H</kbd>、<kbd>J</kbd>、<kbd>K</kbd> 或 <kbd>A</kbd>，就能完成全套技術檢視——而且這四項疊層工具全部免費。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="Flipic Lens 單張檢視疊層套件：左下角即時 RGB 直方圖、紅色過曝斑馬紋、青色峰值對焦與綠色相機對焦框" width="1440" height="900" loading="lazy" decoding="async"><figcaption>直接在照片資料夾裡即時運作：RGB 直方圖（H）、過曝斑馬紋（J）、青色峰值對焦（K）與相機對焦框（A）。</figcaption></figure>\n'
                "<h2>四個單鍵檢視疊層一覽</h2>\n"
                "<table><thead><tr><th>快速鍵</th><th>檢視疊層</th><th>挑片時的實戰幫助</th></tr></thead><tbody>\n"
                "<tr><td><kbd>H</kbd></td><td>即時 RGB 與亮度直方圖</td><td>同時顯示 RGB 與亮度曲線，並標出精確的暗部死黑（<code>S %</code>）與亮部過曝（<code>H %</code>）裁切比例，避免被高亮度螢幕誤導曝光判斷。</td></tr>\n"
                "<tr><td><kbd>J</kbd></td><td>過曝與暗部斑馬紋警示</td><td>用紅色斜紋標示過曝亮部、藍色斜紋標示死黑暗部——婚紗白紗細節、天空雲彩或雪地有沒有爆掉一眼看穿。</td></tr>\n"
                "<tr><td><kbd>K</kbd></td><td>峰值對焦</td><td>以青色勾勒出畫面中最銳利的高反差邊緣，在連拍中立刻看清焦點究竟落在眼睛、耳朵還是背景上。</td></tr>\n"
                "<tr><td><kbd>A</kbd></td><td>相機對焦框</td><td>疊加相機按下快門瞬間紀錄的自動對焦框位置，幫你快速分辨失焦是因為「對焦點跑掉（移焦）」還是「手震動態模糊」。</td></tr>\n"
                "</tbody></table>\n"
                "<h2>支援的相機對焦框中繼資料</h2>\n"
                "<p>Flipic Lens 同時支援讀取業界標準與各家相機專屬的對焦點中繼資料，且在 90° 旋轉照片時所有疊層皆會自動精準對齊：</p>\n"
                "<ul>\n"
                "<li>標準 EXIF <code>SubjectArea</code></li>\n"
                "<li>XMP <code>mwg-rs:Regions</code></li>\n"
                "<li>Sony 原廠 MakerNotes（<code>0x2027</code> 對焦位置）</li>\n"
                "<li>Fujifilm 原廠 MakerNotes（<code>0x1023</code> 對焦像素座標）</li>\n"
                "</ul>\n"
                "<h2>搭配 100% 局部放大與多張並排比對</h2>\n"
                "<ul>\n"
                "<li><strong>按住 <kbd>0</kbd>：</strong>把滑鼠游標移到綠色對焦框或主體眼睛上按住 <kbd>0</kbd>，瞬間在游標處放大至 100% 確認細節；放開即彈回整張預覽。</li>\n"
                '<li><strong><kbd>C</kbd>／<kbd>⇧C</kbd> 並排比對：</strong>2 張或 4 張連拍並排檢視，縮放與拖曳完全同步。遇到更大量連拍時，<a href="/zh-hant/pro/">Pro 工作台</a>支援同屏最多 9 張同步比對，並附帶跟隨焦點切換的即時照片資訊卡與 RGB 直方圖。</li>\n'
                "<li><strong>快速排序（<kbd>⇅</kbd>）與底片條滾輪翻圖：</strong>直接在右上角工具列切換排序方式，將滑鼠停在底部縮圖底片條上滾動滾輪即可順暢瀏覽整夾。</li>\n"
                "</ul>\n"
                '<p>延伸閱讀：<a href="/zh-hant/guides/view-raw-files-mac/">如何在 Mac 上快速檢視相機 RAW 檔</a>與<a href="/zh-hant/guides/compare-photos-side-by-side-mac/">如何在 Mac 上並排比對相似照片</a>。</p>'
            ),
            "howto": [
                "在資料夾裡點兩下任一張 RAW 或 JPEG 照片，透過 Flipic Lens 開啟",
                "按 H 顯示即時 RGB／亮度直方圖，按 J 顯示紅／藍過曝與暗部斑馬紋警示",
                "按 K 開啟青色峰值對焦，按 A 疊加相機拍攝當下記錄的自動對焦框",
                "將游標對準主體按住 0 確認 100% 銳利度，再以 1–5 鍵評星（自動寫入 Lightroom 相容的標準 XMP）",
            ],
            "faq": [
                (
                    "直方圖、峰值對焦、過曝警示與相機對焦框都是免費的嗎？",
                    "是的。這四項單張檢視疊層（H、J、K、A）完全免費，皆內建在 MIT 開源核心版本中。",
                ),
                (
                    "這四項檢視疊層支援相機 RAW 檔案嗎？",
                    "支援。直方圖、斑馬紋與峰值對焦皆由目前顯示的畫面即時運算產生，相機對焦框則直接從 RAW 檔頭讀取 EXIF 與 Sony／Fujifilm MakerNotes，全程不會修改原始檔案。",
                ),
                (
                    "為什麼有些照片按了 A 卻沒有顯示相機對焦框？",
                    "手動對焦拍攝的照片、部分未公開座標格式的機身，或是經由其他軟體匯出時已被抹除 MakerNotes 的圖檔，裡面並沒有紀錄對焦點座標。Flipic Lens 找不到資料時會直接略過而不亂猜，此時改用峰值對焦（K）搭配按住 0 鍵檢查 100% 清晰度最準確。",
                ),
                (
                    "開啟這些疊層會不會拖慢按方向鍵高速翻頁的速度？",
                    "不會。所有疊層運算都在背景非同步執行，絕不卡住主執行緒；只要你繼續按方向鍵翻頁，過時畫面的計算會立刻取消。",
                ),
            ],
        },
        # 15. compare-photos-side-by-side-mac
        {
            "path": "/zh-hant/guides/compare-photos-side-by-side-mac/",
            "short": "Mac 並排比對相似照片",
            "title": "如何在 Mac 上並排比對相似照片？2 張與 4 張同步縮放挑出最準焦那張",
            "title_suffix": True,
            "desc": "連拍好幾張分不出哪張眼神最銳利？用免費的 Flipic Lens 在 Mac 上按 C 兩張並排、按 ⇧C 四張並列，縮放與拖曳完全同步，一眼揪出移焦與閉眼。",
            "summary": "同時並排檢視 2 張或 4 張連拍，縮放與拖曳位置完全同步",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="Flipic Lens 並排比對同一隻天鵝的兩張連拍，同步放大至相同位置：左圖銳利準焦，右圖明顯失焦" width="1600" height="1075" fetchpriority="high">\n'
                '<p>想在 Mac 上並排比對相似照片，在 <a href="/zh-hant/">Flipic Lens</a> 裡直接按下 <kbd>C</kbd> 就行：兩張照片會以相同倍率並排顯示，哪一張稍微失焦馬上現形——就像上圖右側那張一樣一目了然。</p>\n'
                "<p>用 Flipic Lens 開啟資料夾，找到想比較的第一張照片按下 <kbd>C</kbd> 就能兩張並排，按 <kbd>⇧C</kbd> 則可四張同時並列。預設情況下，縮放與拖曳畫面會讓每一個窗格完全同步移動，確保你的目光始終對照在每張照片的同一個位置上。</p>\n"
                "<h2>該選 2 張並排還是 4 張並列？</h2>\n"
                "<p>「2 張並排」最適合用來做最終決選：比如一組連拍最後剩下兩張，一張眼神更銳利、另一張表情更自然，放大擺在一起看最容易下決定。「4 張並列」則適合在初篩階段，一口氣把一小段連拍全部攤開，先刪掉明顯較差的那幾張。</p>\n"
                "<p>一個很實用的挑片習慣是「先比對、再評星」。如果還沒看下一張就急著先幫第一張打星等，往往只是出於慣性保留了比較早看到的那一張，而不是真正挑出整組最好的那一張。</p>\n"
                "<p>並排比對模式專注於檢視與判斷，不會合併檔案也不會多存副本。你看到的始終是資料夾裡的原始檔案，而且可以直接在比對視窗裡評星、標記或移至垃圾桶。</p>\n"
                "<h2>跨畫面同步檢查對焦的操作技巧</h2>\n"
                "<p>按下 <kbd>0</kbd> 在滑鼠游標位置放大至 100%。因為所有窗格保持同步，拖曳查看細節時每一張都會停在相同區域。如果連拍過程構圖有輕微偏移，想單獨微調其中一張而不帶動其他張，只要按住 <kbd>⌥</kbd> 再拖曳該窗格即可；按 <kbd>⇧L</kbd> 可隨時關閉或重新開啟同步連動。</p>\n"
                "<p>按 <kbd>←</kbd> <kbd>→</kbd> 就能順著資料夾載入下一組照片。決定好保留片後，按 <kbd>1</kbd>–<kbd>5</kbd> 評星或按 <kbd>P</kbd> 標記保留，淘汰的照片按 <kbd>⌘⌫</kbd> 直接移至垃圾桶。</p>\n"
                "<h2>三步驟完成連拍比對</h2>\n"
                "<ol>"
                "<li>打開資料夾，停在一段相似連拍的第一張。</li>"
                "<li>按 <kbd>C</kbd> 進入兩張並排（或按 <kbd>⇧C</kbd> 四張並列），接著按 <kbd>0</kbd> 放大檢查眼睛與細節。</li>"
                "<li>幫勝出的那張評星，按 <kbd>→</kbd> 跳到下一段連拍，重複操作直到挑完。</li>"
                "</ol>\n"
                "<h2>哪些拍攝場景最需要並排比對？</h2>\n"
                "<p>當連拍之間的差別只在一瞬間的眨眼、些微的轉頭角度，或焦點差一點點落在耳朵而不是眼睛時，單張前後切換很難靠大腦短暫記憶比出高下；把兩張以相同倍率並排在眼前，優劣立刻見分曉。</p>\n"
                "<p>拍團體大合照時也非常實用——四張並列能快速找出每個人都張開眼睛、沒有半轉頭的那一格。四格對多數短連拍已相當足夠；若遇上超長連拍，先方向鍵快翻評星縮小範圍再進並排比對會更有效率。</p>\n"
                '<p>並排比對與看圖、評星、標記、篩選、匯出及清理模式一樣完全免費。完整的活動選片流程請見<a href="/zh-hant/guides/cull-photos-on-mac/">Mac 活動照片快速挑片教學</a>；相機 RAW 看圖流程請見<a href="/zh-hant/guides/view-raw-files-mac/">如何在 Mac 上快速檢視相機 RAW 檔</a>；其他開源選項則可參考<a href="/zh-hant/guides/open-source-image-viewers-mac/">Mac 免費開源看圖軟體推薦</a>。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "並排比對照片是免費功能嗎？",
                    "是的。2 張與 4 張同步並排比對，連同看圖、評星、標記、篩選、匯出與本機清理模式皆完全免費。",
                ),
                (
                    "最多可以同時並排比對幾張照片？",
                    "在免費看圖視窗裡，按 C 可並排比對 2 張、按 ⇧C 可並列比對 4 張（升級 Pro 工作台後更支援同屏最多 9 張同步比對）。",
                ),
                (
                    "為什麼拖曳時只有其中一個窗格在動、其他張沒跟著動？",
                    "按住 Option（⌥）拖曳會只微調單一窗格的位置；另外按 ⇧L 可以切換開啟或關閉多窗格同步連動。",
                ),
            ],
        },
        # 16. mac-photo-collage-maker-grid-freeform
        {
            "path": "/zh-hant/guides/mac-photo-collage-maker-grid-freeform/",
            "short": "Mac 攝影拼圖拼貼與自由畫布",
            "title": "Mac 拼圖拼貼軟體：九宮格、長圖拼接與自由畫布排版",
            "title_suffix": False,
            "desc": "在 Mac 離線製作高畫質九宮格、長圖拼接與自由畫布拼圖排版！支援框選局部套用 2×2／3×3、保留原底圖與自動存草稿，免費版即可匯出大圖。",
            "summary": "一般網格與長圖免費拼圖拼貼、自由畫布局部成組與自動儲存草稿",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>多數手機 App 或線上拼圖網站只提供固定死板的版型，上傳幾張數十 MB 的相機大圖就會被壓縮到畫質模糊，想在同一張背景畫布上混排多組照片更是無從下手；若為了一套婚禮紀錄或作品集排版打開重型設計軟體，步驟又太繁瑣。</p>\n"
                '<p><strong><a href="/zh-hant/">Flipic Lens</a></strong> 內建的<strong>拼貼工作室</strong>（「工具 › 拼貼工作室」，並支援從「最近在拼」隨時續接草稿）將常用九宮格拼圖、長圖拼接與專業畫冊拼貼排版分成清楚的路線，全程在本機離線完成、直接匯出高清大圖。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}collage-studio.webp" alt="Flipic Lens 拼貼工作室：紙紋底圖上自由排版、局部套用 2×2 四宮格、右側統一調整間距邊框與對齊、底部輸出箱一鍵重複使用群組" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>自由畫布支援局部套用 2×2 / 3×2 / 3×3、⌘G 群組與雙擊框內換圖，右側可即時調整像素間距、邊框、圓角與對齊分佈。</figcaption></figure>\n'
                "<h2>三種拼圖模式怎麼選：一般網格、長圖拼接與自由畫布</h2>\n"
                "<table><thead><tr><th>模式</th><th>適用情境</th><th>核心功能</th><th>免費 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>一般網格</td><td>IG / Threads / Dcard 九宮格、作品集拼圖、四宮格組圖</td><td>上下／左右邊距與像素間距微調、黑／白等細邊框、圓角與柔和陰影</td><td>免費（含常用網格與高畫質匯出）</td></tr>\n"
                "<tr><td>長圖拼接</td><td>多張橫幅風景接成直向長圖、電影台詞截圖連拼</td><td>橫向與直向兩種拼接方向、統一邊距與間隙、不降解析度直接輸出</td><td>免費</td></tr>\n"
                '<tr><td>自由畫布</td><td>婚禮紀錄相冊頁、攝影作品集封面、自由海報排版</td><td>空白處框選多圖、局部套用 <code>2×2</code>／<code>3×2</code>／<code>3×3</code> 或自訂行列、<code>⌘G</code> 群組、雙擊框內調構圖或換圖、輸出箱群組重複使用、本地底圖庫書籤</td><td><a href="/zh-hant/pro/">Pro</a>（下載即享 7 天完整試用）</td></tr>\n'
                "</tbody></table>\n"
                "<h2>在自由畫布做好一頁相冊排版的 4 個核心操作</h2>\n"
                "<ol>\n"
                "<li><strong>自由框選 + 局部套用版型：</strong>畫布上已經放了背景底圖和十幾張相片時，用滑鼠從空白處拖曳框選其中 4 張，在右側點選 <code>2×2</code>（或 <code>3×2</code>／<code>3×3</code> 等版型），只有這 4 張會自動規整成獨立可編輯群組，背景與旁邊其餘相片留在原地不動。</li>\n"
                "<li><strong>雙擊進入框內調構圖或直接換圖：</strong>雙擊單張相片或群組內部，畫框與相片裁切各自獨立運作——滾輪縮放、拖曳微調構圖；從底部「相片箱」拖曳相片到某個畫框放開，即可原地替換圖片，同時保留原有的圓角、邊框與位置參數。</li>\n"
                "<li><strong>比照 InDesign 的群組與對齊分佈：</strong>支援 <kbd>⌘G</kbd> 群組／<kbd>⇧⌘G</kbd> 解散群組、<kbd>⌘A</kbd> 全選、<kbd>空白鍵+拖曳</kbd> 平移畫布、<kbd>⌘0</kbd> 符合視窗，以及對齊與水平／垂直等距分佈，拖曳時自動出現等間距磁吸參考線。</li>\n"
                "<li><strong>輸出箱重複使用與自動草稿保護：</strong>做好的四宮格群組可點選存入「輸出箱」，之後拖曳回任何畫布依然是可以雙擊微調的可編輯群組，而非壓扁的點陣圖；自 v1.0.94 起所有拼貼草稿皆會自動儲存在本機，關閉重開從「最近在拼」無縫接續編輯，清空輸出箱也不會影響畫布上正在使用的素材。</li>\n"
                "</ol>\n"
                '<p>如果平時還需要印出客戶挑片聯絡表，可搭配免費的 <a href="/zh-hant/guides/print-multiple-photos-one-page-contact-sheet-mac/">Mac 一頁多圖列印與 PDF 聯絡表（⌘P）</a> 一起使用。</p>'
            ),
            "howto": [
                "在 Flipic Lens 看圖視窗或工作台選取相片，開啟「工具 › 拼貼工作室」",
                "製作 IG / Threads / Dcard 九宮格拼圖或橫向／直向長圖，直接選擇免費「一般網格」或「長圖拼接」，調好間距與邊框後匯出",
                "需要自由拼貼排版時切換至「自由畫布」：選擇紙紋或掛載本地底圖庫書籤，框選多張相片套用 2×2／3×2／3×3 局部成組，完成後匯出高畫質大圖或存入輸出箱重複使用",
            ],
            "faq": [
                (
                    "Flipic Lens 拼圖／拼貼工作室的免費版和 Pro 有什麼差別？",
                    "一般網格、橫向／直向長圖拼接與高解析度匯出完全免費；Pro 解鎖「自由畫布」局部套用版型、⌘G 群組與框內二次編輯、本地底圖庫書籤與可重複使用的輸出箱群組，且每次下載皆附帶 7 天全功能試用。",
                ),
                (
                    "關閉拼貼視窗後，還沒匯出完成的排版會不見嗎？",
                    "不會。自 v1.0.94 起拼貼工作室會自動將目前的排版儲存在本機「最近在拼」草稿箱，下次開啟即可完整接續所有相片位置、群組與底圖設定。",
                ),
                (
                    "掛載自己的本地底圖資料夾後，每次開啟都會反覆跳出權限視窗嗎？",
                    "不會。掛載後的本地底圖庫資料夾會記錄安全作用域書籤，重新開啟底圖庫就能直接取用，不需重複授權。",
                ),
            ],
        },
        # 17. check-shutter-count-serial-copyright-proof-mac
        {
            "path": "/zh-hant/guides/check-shutter-count-serial-copyright-proof-mac/",
            "short": "Mac 查快門數、序號與版權證明",
            "title": "Mac 查相機快門數、鏡頭序號與離線原創版權證明",
            "title_suffix": False,
            "desc": "免上傳原圖！在 Mac 離線按 ⌘I 查詢相機快門數（快門次數）、機身與鏡頭序號並釘選側邊欄，還能產出含連續底片與 SHA-256 的原創版權證明。",
            "summary": "⌘I 專業 EXIF 搜尋快門數／快門次數與側邊欄釘選、100% 離線原創版權證明產生器",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>買賣二手相機想確認快門數（快門次數）、雙機混拍婚禮需要分辨哪張由哪台機身拍攝，或是作品被社群帳號搬運盜圖時，大多數線上 EXIF 網站不是要求你把數十 MB 的未壓縮原圖上傳到外部伺服器，就是只顯示寥寥幾項基本光圈與快門數據。</p>\n"
                '<p><strong><a href="/zh-hant/">Flipic Lens Pro</a></strong> 在免費按 <kbd>I</kbd> 檢視基本參數與 IPTC 圖說之外，加入了按 <kbd>⌘I</kbd> 開啟的<strong>專業 EXIF 檢視器</strong>，以及 100% 離線運作的<strong>「產生原創版權證明」</strong>功能（下載即享 7 天完整試用）。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}pro-exif.webp" alt="Flipic Lens 專業 EXIF 檢視器：依分類檢視 NIKON Z 8 機身序號、42,857 快門數與 NIKKOR 鏡頭序號並以圖釘固定至側邊欄" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>按 ⌘I 開啟專業 EXIF 檢視器：支援搜尋關鍵字與原始 Tag、切換 6 大分類，點擊圖釘即可將快門次數與序號固定到看圖資訊側邊欄。</figcaption></figure>\n'
                "<h2>⌘I 專業 EXIF 檢視器：查快門數／快門次數、序號並固定到資訊側邊欄</h2>\n"
                "<ul>\n"
                "<li><strong>即時搜尋 + 6 大分類檢視：</strong>直接搜尋中英文關鍵字或原始標籤（如「快門」「序號」「AF」「ISO」「Shutter」「Serial」），在 6 大分類與全部原始欄位（含廠商 MakerNotes）之間快速篩選。</li>\n"
                "<li><strong>把常用欄位釘選至看圖資訊側邊欄：</strong>在機身序號、快門數（快門次數）、鏡頭序號或對焦模式旁點擊圖釘，這些欄位就會常駐在右側資訊側邊欄——之後用 <kbd>←</kbd> <kbd>→</kbd> 翻看整個資料夾時，每張相片的快門數與序號都會即時更新。</li>\n"
                "</ul>\n"
                "<h2>100% 離線「產生原創版權證明」：平台申訴與公開維權雙模式</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}copyright-proof.webp" alt="Flipic Lens 產生原創版權證明介面：顯示平台申訴完整版與公開維權脫敏切換、硬體原始指紋、同機身連續相鄰底片佐證與 SHA-256 原圖指紋" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>在專業 EXIF 右上角點擊「產生原創版權證明…」，自動比對同資料夾內同機身連續相鄰底片，離線匯出 PDF、PNG 或直接複製證明圖。</figcaption></figure>\n'
                "<p>遇上 IG / Threads / Dcard 盜圖侵權或需要交付原創佐證時，點擊專業 EXIF 視窗右上角的<strong>「產生原創版權證明…」</strong>，所有運算皆在你的 Mac 本機離線完成，原圖與序號絕不外傳：</p>\n"
                "<ol>\n"
                "<li><strong>平台申訴完整版 vs 公開維權模式：</strong>提交平台版權申訴、公證或法務審查時選擇<strong>「平台申訴（完整）」</strong>（保留完整機身／鏡頭序號與 GPS）；在 IG、Threads 或 Dcard 公開貼文維權時切換為<strong>「公開維權（自動遮蔽）」</strong>，系統會自動遮蔽序號中段（如 <code>608****34</code>）並隱藏 GPS 座標。</li>\n"
                "<li><strong>同機身連續相鄰底片佐證：</strong>自動掃描同一資料夾中由同一台相機在前後秒數拍下的未公開連續底片（例如快門 <code>#42,856</code>、作品本身 <code>#42,857</code>、<code>#42,858</code>），建立極具說服力的拍攝時間軸證據鏈。</li>\n"
                "<li><strong>SHA-256 原圖指紋與一鍵輸出：</strong>同步記錄像素尺寸、原始 EXIF 時間軸與原檔案 SHA-256 雜湊指紋，支援一鍵「複製證明圖」、「匯出 PDF…」或「儲存證明圖（PNG）…」。</li>\n"
                "</ol>\n"
                '<p>若只是平時瀏覽基本曝光參數與新聞 IPTC 圖說，直接按 <kbd>I</kbd> 即可免費使用，詳細說明請見 <a href="/zh-hant/guides/read-iptc-caption-mac/">Mac 讀取照片 IPTC 圖說與關鍵字指南</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 開啟原始 JPG 或相機 RAW 檔，按 ⌘I 開啟專業 EXIF 檢視器",
                "搜尋快門數（快門次數）、機身序號、鏡頭序號、AF 或 ISO（或依 6 大分類篩選），並點擊圖釘將常用欄位固定至資訊側邊欄",
                "點擊右上角「產生原創版權證明…」，依用途選擇「平台申訴完整版」或「公開維權（自動遮蔽序號與 GPS）」，確認同機身連續相鄰底片與 SHA-256 指紋後匯出 PDF、PNG 或複製證明圖",
            ],
            "faq": [
                (
                    "所有照片都讀得出快門數（快門次數）與機身／鏡頭序號嗎？",
                    "這取決於原始檔案是否保留了相機廠商的 MakerNotes 中繼資料。未經社群通訊軟體壓縮的相機原檔（JPG 或 RAW）通常完整記錄快門數與序號；經由通訊軟體傳送或部分平台壓縮後的圖片，廠商欄位往往已被移除。",
                ),
                (
                    "產生原創版權證明時，會把未公開的原圖或序號上傳到網路嗎？",
                    "完全不會。所有 EXIF 解析、同機身連續相鄰底片比對、SHA-256 原圖指紋計算與 PDF／PNG 輸出都在你的 Mac 本機 100% 離線執行。",
                ),
                (
                    "在社群公開貼出維權證明圖會不會外洩相機序號或拍攝地點？",
                    "不會。只要切換至「公開維權」模式，系統就會自動遮蔽機身與鏡頭序號中段並隱藏 GPS 座標，兼顧舉證力與個人隱私安全。",
                ),
            ],
        },
        # 18. print-multiple-photos-one-page-contact-sheet-mac
        {
            "path": "/zh-hant/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "short": "Mac 一頁多圖列印與聯絡表",
            "title": "Mac 批次列印多張照片：一頁多圖排版與存 PDF 聯絡表",
            "title_suffix": False,
            "desc": "在 Mac 免費按 ⌘P 進行一頁多圖列印！支援每頁 1、2、4、6、9、16 張排版、完整顯示或填滿裁切、印出檔名，並直接儲存為多頁 PDF 聯絡表。",
            "summary": "免費原生 ⌘P 一頁多圖列印與聯絡表，支援每頁 1–16 張與儲存為 PDF",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>想把活動挑出來的照片印成客戶選片聯絡表（聯繫表／Contact Sheet），或在單張紙上一次進行一頁多圖列印（例如一頁排 4 張、9 張生活照送印），使用 macOS 內建「預覽程式」往往很難快速排好格線、加上檔名並整批儲存成多頁 PDF。</p>\n"
                '<p>在 <strong><a href="/zh-hant/">Flipic Lens</a></strong> 中（免費看圖視窗與 Pro 工作台皆可使用），只要選取 1 張或上百張相片並按下 <kbd>⌘P</kbd>，就會開啟專為一頁多圖列印與相片聯絡表打造的 macOS 原生批次列印面板。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}multi-print.webp" alt="Flipic Lens 原生一頁多圖列印面板：每頁 4 張 A4 聯絡表排版、完整顯示與填滿裁切切換、相片下方列印檔名以及左下角儲存為 PDF 選單" width="2040" height="1340" loading="lazy" decoding="async"><figcaption>選取多張照片後按 ⌘P：右側可設定每頁 1/2/4/6/9/16 張、縮放方式、邊距、自動旋轉適配紙張與相片下方列印檔名，左下角可直接儲存為 PDF 聯絡表。</figcaption></figure>\n'
                "<h2>用 ⌘P 完成一頁多圖列印或產生 PDF 聯絡表的 4 個步驟</h2>\n"
                "<ol>\n"
                "<li><strong>在底部縮圖列或工作台多選相片：</strong>按住 <kbd>⌘</kbd>／<kbd>⇧</kbd> 點選，或先依星等篩選保留片再按 <kbd>⌘A</kbd> 全選。</li>\n"
                "<li><strong>按 <kbd>⌘P</kbd> 開啟原生列印面板：</strong>大量選圖時採背景非同步載入與按列印尺寸解碼，開啟面板與切換頁數依舊流暢不卡頓。</li>\n"
                "<li><strong>在 Flipic Lens 面板設定一頁多圖與聯絡表排版：</strong>\n"
                "<ul>\n"
                "<li><strong>每頁張數：</strong>可選每頁 <code>1</code>、<code>2</code>、<code>4</code>、<code>6</code>、<code>9</code> 或 <code>16</code> 張。</li>\n"
                "<li><strong>縮放方式：</strong>可切換<code>完整顯示</code>（保留整張構圖不裁切）或<code>填滿裁切</code>（整齊填滿每一格版面）。</li>\n"
                "<li><strong>邊距與方向適配：</strong>支援調整頁面邊距，並可勾選「自動旋轉照片以適配紙張方向」，橫直混排也能妥善利用紙面空間。</li>\n"
                "<li><strong>相片下方列印檔名：</strong>勾選後會在每張縮圖下方自動印出檔名，方便客戶對照挑片編號或實體建檔留存。</li>\n"
                "</ul></li>\n"
                "<li><strong>直接列印或點擊左下角「儲存為 PDF」：</strong>就算身邊沒有接印表機，也能直接透過面板左下角輸出乾淨的多頁 PDF 聯絡表。</li>\n"
                "</ol>\n"
                '<p>挑片流程可搭配 <a href="/zh-hant/guides/cull-photos-on-mac/">Mac 活動照片快速挑片教學</a>；如果需要製作 IG / Threads 九宮格拼圖、長圖或自由畫布相冊頁，請見 <a href="/zh-hant/guides/mac-photo-collage-maker-grid-freeform/">Mac 拼圖拼貼工作室指南</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 底部縮圖底片條或工作台多選相片（可搭配星等篩選與 ⌘A 全選）",
                "按 ⌘P 開啟原生列印面板，設定一頁多圖張數（每頁 1、2、4、6、9 或 16 張）、完整顯示或填滿裁切、邊距、自動旋轉與是否列印檔名",
                "檢查預覽頁數後直接列印，或點左下角 PDF 選單「儲存為 PDF」輸出多頁聯絡表",
            ],
            "faq": [
                (
                    "電腦沒有連接實體印表機，也能用 ⌘P 匯出一頁多圖的 PDF 聯絡表嗎？",
                    "可以。macOS 原生列印視窗左下角內建「PDF › 儲存為 PDF…」，即使未設定任何印表機，也能直接產生每頁 1 至 16 張的多頁 PDF 聯絡表。",
                ),
                (
                    "一次選取幾十張或上百張 RAW 大圖按 ⌘P 會卡住嗎？",
                    "不會。Flipic Lens 在背景非同步載入與依列印尺寸解碼縮圖，切換每頁張數與翻閱列印預覽時都能保持流暢回應。",
                ),
                (
                    "一頁多圖列印與輸出 PDF 聯絡表需要購買 Pro 版嗎？",
                    "不需要。在看圖視窗與工作台按 ⌘P 批次列印（1–16 張／頁）、顯示檔名與儲存為 PDF 聯絡表皆完全免費。",
                ),
            ],
        },
        # 19. mac-image-viewer-psd-ico-icns-webp-avif-finder-icons
        {
            "path": "/zh-hant/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
            "short": "46+ 支援格式與 18 套 Finder 圖示",
            "title": "Mac 看 PSD/ICO/WebP/AVIF、Finder圖示",
            "title_suffix": False,
            "desc": "方向鍵連翻 PSD、ICO、ICNS、WebP、AVIF、JXL、EXR 與 26 種 RAW！免費支援 46+ 格式，設為預設即套用 18 套 Finder 彩色圖示。",
            "summary": "46+ 影像與 RAW 格式、18 套 Finder 彩色圖示、可選開啟格式彩色角標",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>設計師與攝影師的 Mac 資料夾裡，經常同時混放 <code>.psd</code> 設計稿、<code>.webp</code> 與 <code>.avif</code> 網頁圖、Windows <code>.ico</code> 或 macOS <code>.icns</code> 圖示檔、動態 GIF、原況照片，以及成對的相機 RAW 與 JPG。在 Finder 裡檔案圖示長得幾乎一樣，用系統預設工具開冷門或專業格式也常受限。</p>\n"
                '<p><strong><a href="/zh-hant/">Flipic Lens</a></strong> 原生支援 <strong>46+ 種影像與相機 RAW 格式</strong>及常見伴隨影片，只要點兩下任一張就能用方向鍵連貫翻完整個資料夾；設為預設看圖軟體後，還會自動套用 <strong>18 套高辨識度的 Finder 彩色文件圖示</strong>，並與 App 內可選開啟的格式彩色角標色系完全對應。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}format-badges.webp" alt="Flipic Lens 看圖視窗與縮圖底片條顯示格式彩色角標：JPG、PNG、HEIC、ARW、WEBP、TIFF、GIF、BMP、JP2、PSD、AVIF、EXR 與 TGA 依顏色清楚區分" width="2880" height="1800" loading="lazy" decoding="async"><figcaption>於「設定 › 看圖」可自由開啟格式彩色角標（預設關閉），色系與 18 套 Finder 彩色文件圖示一一對應。</figcaption></figure>\n'
                "<h2>Flipic Lens 支援的 46+ 種格式一覽</h2>\n"
                "<table><thead><tr><th>分類</th><th>支援副檔名</th><th>說明</th></tr></thead><tbody>\n"
                "<tr><td>日常與現代網頁格式</td><td><code>JPG</code>／<code>JPEG</code>／<code>JPE</code>、<code>PNG</code>、<code>HEIC</code>／<code>HEIF</code>、<code>WebP</code>、<code>AVIF</code>、<code>JPEG XL (.jxl)</code></td><td>支援 iPhone HDR 實況顯示與 HDR 螢幕對應（JXL 需 macOS 14 或以上版本）</td></tr>\n"
                "<tr><td>設計、圖示與專業格式</td><td><code>PSD</code>、<code>TIFF</code>／<code>TIF</code>、<code>ICO</code>、<code>ICNS</code>、<code>BMP</code>、<code>JP2</code>、<code>TGA</code>、<code>OpenEXR (.exr)</code>、<code>Radiance HDR (.hdr)</code></td><td>保留透明背景與正確方向，可與其他照片混在同資料夾直接連翻</td></tr>\n"
                "<tr><td>26 種相機 RAW 原檔</td><td><code>ARW</code>、<code>CR3</code>、<code>CR2</code>、<code>NEF</code>、<code>RAF</code>、<code>DNG</code>、<code>ORF</code>、<code>RW2</code>、<code>PEF</code>、<code>SRW</code>、<code>NRW</code>、<code>CRW</code>、<code>SR2</code>、<code>SRF</code>、<code>3FR</code>、<code>FFF</code>、<code>IIQ</code>、<code>ERF</code>、<code>RWL</code>、<code>MRW</code>、<code>KDC</code>、<code>DCR</code>、<code>MEF</code>、<code>MOS</code>、<code>GPR</code>、<code>X3F</code></td><td>支援外接硬碟 4 MB 內嵌預覽極速掃描，以及按住 <kbd>0</kbd> 讀取 100% 細節</td></tr>\n"
                "<tr><td>動態影像與伴隨影片</td><td><code>動態 GIF</code>、<code>原況照片（Live Photo）</code>、<code>MP4</code>／<code>MOV</code>／<code>M4V</code></td><td>開啟資料夾即可順暢播放，並對原況 <code>.MOV</code> 及相機／空拍機伴隨檔同步處理</td></tr>\n"
                "</tbody></table>\n"
                "<h2>18 套 Finder 彩色文件圖示與可選格式彩色角標</h2>\n"
                "<ul>\n"
                "<li><strong>設為預設看圖軟體，18 套 Finder 圖示自動生效：</strong>開啟設定（<kbd>⌘,</kbd>）› 一般，點擊「設為預設看圖軟體」，Finder 就會替 JPG、PNG、HEIC、RAW、WebP、AVIF、JXL、PSD、TIFF、GIF、ICO、ICNS、BMP、JP2、TGA、EXR、HDR 等格式套上 18 套不同配色的專屬文件圖示，不用看副檔名就能一眼分辨。</li>\n"
                "<li><strong>看圖格式彩色角標（預設關閉，按需開啟）：</strong>為了保持極簡純淨的賞圖畫面，角標預設關閉。需要即時區分檔案格式時，前往「設定 › 看圖」開啟格式彩色角標，還能自訂角標位置（左下角、右上角或右下角）以及 RAW 的顯示方式（顯示具體副檔名如 <code>ARW</code>／<code>CR3</code>，或統一顯示為 <code>RAW</code>）。</li>\n"
                "<li><strong>完整相容 macOS 12+ Apple 晶片與 Intel Mac：</strong>原生 Universal App 架構，Apple Silicon（M1–M4）與 Intel 機型皆可流暢執行（僅 JPEG XL 解碼需 macOS 14 或更新系統）。</li>\n"
                "</ul>\n"
                '<p>若遇到 Finder 把假 JPG 圖片顯示成空白文件圖示、完全不出縮圖，請看 <a href="/zh-hant/guides/fix-wrong-image-extension-mac/">Mac 修復錯誤圖片副檔名教學</a>；想進一步了解相機 RAW 解碼表現與外接硬碟速度，歡迎延伸閱讀 <a href="/zh-hant/guides/view-raw-files-mac/">如何在 Mac 上快速檢視相機 RAW 檔</a> 與 <a href="/zh-hant/guides/mac-photo-viewer-benchmark/">Mac 看圖軟體速度與記憶體實測</a>。</p>'
            ),
            "howto": [
                "打開 Flipic Lens 設定（⌘,）› 一般，點擊「設為預設看圖軟體」，在 Finder 一次啟用 46+ 格式關聯與 18 套彩色文件圖示",
                "需要快速辨識混雜格式時，開啟「設定 › 看圖」勾選顯示格式彩色角標，並依習慣選擇角落位置與 RAW 顯示方式",
                "直接在 Finder 點兩下 PSD、ICO、ICNS、WebP、AVIF 或相機 RAW 檔，即可用方向鍵翻閱整夾並播放動態 GIF、原況照片與 MP4/MOV/M4V",
            ],
            "faq": [
                (
                    "為什麼安裝 Flipic Lens 後，看圖角落預設沒有顯示格式彩色角標？",
                    "為了提供無文字干擾的極簡看圖介面，格式彩色角標預設為關閉。只要打開「設定 › 看圖」即可隨時勾選開啟，並可自選角落位置與 RAW 顯示方式。",
                ),
                (
                    "不用開啟 Photoshop，就能直接用 Flipic Lens 看 PSD、ICO、ICNS 和 EXR 嗎？",
                    "可以。Flipic Lens 原生支援 PSD、ICO、ICNS、WebP、AVIF、TIFF、BMP、JP2、TGA、OpenEXR (.exr)、Radiance HDR (.hdr)、動態 GIF 與 26 種相機 RAW，點兩下就能直接用方向鍵快速翻閱。",
                ),
                (
                    "舊款 Intel Mac 或 macOS 12 Monterey 系統相容嗎？",
                    "相容。Flipic Lens 支援 macOS 12 及以上版本的 Apple 晶片與 Intel Mac；僅 JPEG XL (.jxl) 格式受系統解碼器限制，需 macOS 14 或更新版本。",
                ),
            ],
        },
        # 20. exif-photo-frame-mac
        {
            "path": "/zh-hant/guides/exif-photo-frame-mac/",
            "short": "Mac EXIF 參數相框",
            "title": "Mac 免費照片加 EXIF 邊框：自動印上相機鏡頭參數",
            "title_suffix": False,
            "desc": "在 Mac 按 ⇧B 免費為照片加上白底、黑底或背景模糊 EXIF 參數相框！自動排版相機、鏡頭、焦段、光圈、快門與 ISO，支援單張儲存或批次套用。",
            "summary": "一個快速鍵免費套用 EXIF 相機、鏡頭與曝光參數邊框，支援單張與批次匯出",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>發佈攝影作品到 IG、Threads、Dcard，或整理作品集與印製小樣時，幫照片加上一圈簡潔的白邊或黑邊，並在底部排上相機型號、鏡頭與曝光參數，是極具質感的呈現方式。用手機 App 得把相機照片 AirDrop 來回傳送還會壓縮畫質，打開 Photoshop 套範本又太花時間。在 Mac 版 <a href=\"/zh-hant/\">Flipic Lens</a> 看圖時按下 <kbd>⇧B</kbd>，就能即時預覽邊框並直接匯出，而且完全免費。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame.webp" alt="Flipic Lens EXIF 參數相框：聖托里尼照片配上白色留白邊框，底邊自動排版 SONY ILCE-7M4、FE 35mm F1.4 GM 與 35mm f/8 1/2000s ISO 100 拍攝參數" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按 ⇧B 開啟即時邊框工具列，勾選「照片資訊」即可在儲存前確認排版與精確的匯出像素尺寸。</figcaption></figure>\n'
                "<h2>自動讀取並排版哪些 EXIF 拍攝資訊？</h2>\n"
                "<p>勾選「照片資訊」後，Flipic Lens 會直接讀取圖片標頭中的拍攝數據，完全不必手動輸入：</p>\n"
                "<ul>\n"
                "<li><strong>左下角：</strong>相機機身型號（如 <code>SONY ILCE-7M4</code>、<code>Canon EOS R5</code>、<code>NIKON Z 8</code>、<code>FUJIFILM X-T5</code>）與鏡頭名稱（如 <code>FE 35mm F1.4 GM</code>）。</li>\n"
                "<li><strong>右下角：</strong>焦段、光圈、快門速度、ISO（<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>）與拍攝日期。</li>\n"
                "<li><strong>自動文字對比：</strong>白色或淺色自訂邊框會自動搭配深色字體，黑色或深色背景則自動切換為淺色字體。</li>\n"
                "</ul>\n"
                "<h2>支援的比例預設與邊框背景</h2>\n"
                "<ul>\n"
                "<li><strong>輸出比例：</strong>原比例（四邊均勻留白）、<code>4:5</code>（IG 直式發文最佳比例）、<code>1:1</code>、<code>3:4</code>、<code>16:9</code>、<code>9:16</code>，或自訂任意長寬比與像素尺寸。</li>\n"
                "<li><strong>背景樣式：</strong>純白、純黑、原圖模糊背景填滿（把橫幅風景放進 <code>4:5</code> 直式相框特別好看），或任意自訂顏色。</li>\n"
                "<li><strong>不傷原檔的安全副本：</strong>可保留完整原始解析度，或限制長邊像素（例如 2048px 或 1440px）。<strong>原始 JPG 與相機 RAW 檔永遠不會被覆蓋。</strong></li>\n"
                "</ul>\n"
                "<h2>單張快速加框與整批匯出</h2>\n"
                "<ol>\n"
                "<li><strong>單張即刻存檔：</strong>看圖時按 <kbd>⇧B</kbd>，選好比例、底色、邊距寬度並勾選「照片資訊」，按 <kbd>Return</kbd> 立刻另存帶邊框副本；下次開啟會自動記住你上次的設定。</li>\n"
                "<li><strong>整場活動一次套用：</strong>先用 <kbd>1–5</kbd> 星等或 <kbd>P</kbd> 篩出保留片，打開匯出（<kbd>⌘S</kbd>）或批次轉檔（<kbd>⇧⌘C</kbd>），開啟邊框與照片資訊，一次匯出至指定子資料夾。</li>\n"
                '<li><strong>一鍵交片預設組：</strong>如果平時固定發同一套 IG 規格（例如 4:5 白底 EXIF 相框 + 2048px + 移除 GPS），可存成 <a href="/zh-hant/pro/">Pro 匯出預設組</a>，之後按 <kbd>⌥⌘1</kbd> 一秒跑完。</li>\n'
                "</ol>\n"
                '<p>加框發表前，建議先參考 <a href="/zh-hant/guides/check-focus-histogram-zebra-mac/">Mac 挑片看對焦框、直方圖、峰值對焦與過曝警示</a>，確認留下的每張照片都銳利準焦。</p>'
            ),
            "howto": [
                "在 Mac 版 Flipic Lens 開啟任一張照片（JPEG、HEIC、PNG 或相機 RAW）",
                "按 ⇧B 開啟邊框工具列並勾選「照片資訊」",
                "選擇比例（原比例均勻留白、4:5、1:1 等）、背景填滿（白、黑、模糊或自訂顏色）與輸出尺寸",
                "按 Return 儲存單張帶框副本，或在批次轉檔（⇧⌘C）中替整個資料夾套用相同的 EXIF 參數相框",
            ],
            "faq": [
                (
                    "幫照片加上 EXIF 邊框會改動到原始照片或 RAW 檔嗎？",
                    "絕對不會。Flipic Lens 一律另存一份帶邊框的新副本，你的原始 JPEG 或相機 RAW 檔完全不會被修改。",
                ),
                (
                    "如果圖片沒有 EXIF 資訊（例如修圖後被清掉參數的檔案）會怎麼顯示？",
                    "Flipic Lens 會自動略過空白欄位，呈現乾淨的純色或模糊背景邊框，不會出現難看的空白佔位符號。",
                ),
                (
                    "匯出帶 EXIF 邊框的照片時，可以同時移除 GPS 定位或相機序號嗎？",
                    "可以。透過 ⌘S 匯出或 ⇧⌘C 批次轉檔加上邊框時，可以獨立勾選抹除 GPS 座標與相機／鏡頭序號，只保留公開顯示的參數版面，發圖到社群更安心。",
                ),
                (
                    "EXIF 參數相框需要付費購買 Pro 嗎？",
                    "不需要。單張 ⇧B 加框、⌘S 匯出與 ⇧⌘C 批次套用 EXIF 相框全部免費；只有把步驟存成快捷鍵匯出預設組（⌥⌘1–⌥⌘9）屬於 Pro 功能。",
                ),
            ],
        },
        # 21. match-client-photo-list-mac
        {
            "path": "/zh-hant/guides/match-client-photo-list-mac/",
            "short": "Mac 依客戶檔名清單挑圖",
            "title": "Mac 依客戶檔名清單挑圖：貼上清單秒配對 RAW 檔",
            "title_suffix": False,
            "desc": "直接從 LINE、WhatsApp 或 Email 貼上客戶傳來的雜亂檔名或末四碼清單，一鍵跨副檔名配對並匯出 .ARW、.CR3、.NEF、.RAF 等 RAW 原檔。",
            "summary": "直接貼上聊天軟體或信件裡的客戶選片清單，秒配對並抽取出對應 RAW 原檔",
            "published": UPDATED,
            "updated": "2026-12-20",
            "body": (
                "<p>接婚禮、人像或商業案的攝影師一定遇過這個場景：先把帶浮水印的 JPG 小樣傳給客戶，客戶過幾天在 LINE、WhatsApp 或 Email 回覆一長串文字：「老師我要修 DSC04218、4252、4317.jpg 還有 IMG_0899（共 45 張）」。要在 Finder 或 Lightroom 裡一張一張手動搜尋挑出對應的 RAW 檔，不只耗時還極容易漏掉一兩張。</p>\n"
                "<h2>為什麼手動搜尋檔名既慢又容易出錯？</h2>\n"
                "<ul>\n"
                "<li><strong>客戶格式五花八門：</strong>同一段訊息裡常混雜完整檔名（<code>DSC04218.JPG</code>）、只打末四碼（<code>4252</code>）、頓號逗號、項目符號和備註文字。</li>\n"
                "<li><strong>副檔名對不上：</strong>客戶看的是 <code>.jpg</code> 樣片，但你進修圖軟體需要抽出來的是同名 <code>.ARW</code>、<code>.CR3</code>、<code>.NEF</code> 或 <code>.RAF</code> 原始檔。</li>\n"
                "<li><strong>打錯數字難核對：</strong>只要客戶少打或打錯一個數字，人工逐筆搜尋很難在最後清楚對出「哪幾筆沒找到」。</li>\n"
                "</ul>\n"
                "<h2>用 Flipic Lens 幾秒鐘配對並抽出全部 RAW 原檔</h2>\n"
                '<p>在 <a href="/zh-hant/pro/">Flipic Lens Pro</a>（一次買斷 $12.99，每次下載均含 7 天完整試用）裡，整個流程只要幾秒鐘：</p>\n'
                "<ol>\n"
                "<li>在 Flipic Lens 開啟這場拍攝的 RAW 資料夾（或在工作台點開專案）。</li>\n"
                "<li>從選單列選擇<strong>「照片 › 依檔名清單挑圖…」</strong>。</li>\n"
                "<li>直接把客戶整段 LINE、WhatsApp 訊息或 Email 貼進輸入框——完全不用自己刪逗號、備註或 <code>.jpg</code> 副檔名。</li>\n"
                "<li>Flipic Lens 會自動跨副檔名配對（<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>）、識別末幾碼編號與合併顯示的 RAW+JPG 成對檔案，並清楚列出「已配對」與「未找到或重名」清單。</li>\n"
                "<li>一鍵篩選出所有命中照片後，可全選標記保留（<kbd>P</kbd>）、將 RAW 複製到待修圖資料夾（<kbd>⇧⌘E</kbd> → 目前篩選結果），或直接整批送進 Lightroom／Capture One 開啟（<kbd>⌘E</kbd>）。</li>\n"
                "</ol>\n"
                "<h2>發送挑片樣圖前的兩個實用小撇步</h2>\n"
                "<ul>\n"
                "<li>使用 Flipic Lens 免費匯出浮水印樣片時，建議保留原始檔名，或在文字浮水印加入自動遞增編號 <code>{index}</code>，讓客戶回報選片編號更精準。</li>\n"
                '<li>如果是雙機位以上拍攝的婚禮案件，交片前先跑一次 <a href="/zh-hant/guides/exif-batch-rename-photos-mac/">EXIF 範本批次重新命名</a>，避免兩台相機都出現 <code>DSC01234</code> 造成檔名衝突。</li>\n'
                "</ul>\n"
                '<p>初篩挑片流程可參考 <a href="/zh-hant/guides/cull-photos-on-mac/">Mac 活動照片快速挑片教學</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 開啟存放原始 RAW 檔的拍攝資料夾",
                "點擊選單列「照片 › 依檔名清單挑圖…」",
                "直接貼上客戶從 LINE、WhatsApp 或 Email 傳來的原始文字清單，無須手動刪除標點符號或 .jpg 副檔名",
                "確認已配對與未配對項目並套用篩選，接著按 ⇧⌘E 選擇「目前篩選結果」複製 RAW 到精修資料夾，或按 ⌘E 直接送進 Lightroom / Capture One",
            ],
            "faq": [
                (
                    "客戶只傳了末四碼像 4218，沒有寫前面的 DSC0，這樣也配對得到嗎？",
                    "可以。檔名清單配對支援完整檔名、不含副檔名的主檔名以及末尾數字編號比對，並會清楚標出找不到或同時對應到多張的項目方便核對。",
                ),
                (
                    "客戶清單裡寫的是 .jpg，能挑出資料夾裡的 .ARW / .CR3 / .NEF / .RAF 原檔嗎？",
                    "可以，這正是核心使用情境：系統會自動跨副檔名對應到同名 RAW 原圖，開啟 RAW+JPG 合併顯示時也不會重複計算。",
                ),
                (
                    "依客戶檔名清單挑圖是免費功能還是 Pro 功能？",
                    "屬於 Flipic Lens Pro（一次買斷 $12.99），每次下載安裝檔皆自帶 7 天完整免費試用，剛好有案子要交片時可直接先試用。",
                ),
            ],
        },
        # 22. exif-batch-rename-photos-mac
        {
            "path": "/zh-hant/guides/exif-batch-rename-photos-mac/",
            "short": "Mac EXIF 批次改名同步 .xmp",
            "title": "Mac 依 EXIF 拍攝日期與相機批次改名，同步 .xmp",
            "title_suffix": False,
            "desc": "Finder 改名讀不到拍攝日期還會拆散 .xmp 與 .MOV？按 ⇧⌘B 免費套用 {date}、{camera}、{focal} 範本改名並同步附屬檔。",
            "summary": "免費按 {date} {camera} {focal} 範本批次重新命名照片，自動同步 .xmp 與原況 .MOV",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>婚禮雙機位時間軸合軌、商業拍攝依場次歸檔，或是要把相機預設的 <code>DSC01234.ARW</code> 統一改成「日期_機身_序號」時，macOS Finder 內建的「重新命名」很快會遇到兩個棘手限制：</p>\n"
                "<ul>\n"
                "<li><strong>讀不到 EXIF 拍攝時間與器材資訊：</strong>Finder 只能填固定前綴加流水號，依檔案修改日期排序也常因拷貝移動磁碟而被改亂。</li>\n"
                "<li><strong>拆散附屬檔案：</strong>在 Finder 只選照片改名時，旁邊同名的 Lightroom 評分／調色檔 <code>.xmp</code>，以及 iPhone 原況照片的 <code>.MOV</code> 短片不會一起改名，改完星等與動態瞬間斷鏈。</li>\n"
                "</ul>\n"
                "<h2>用 Flipic Lens 免費依 EXIF 範本批次重新命名</h2>\n"
                '<p>在 <a href="/zh-hant/">Flipic Lens</a> 開啟任何資料夾，按下 <kbd>⇧⌘B</kbd>（檔案 › 批次重新命名…）即可使用，完全免費：</p>\n'
                "<table><thead><tr><th>變數標記</th><th>代表意義</th><th>輸出範例</th></tr></thead><tbody>\n"
                "<tr><td><code>{date}</code></td><td>EXIF 拍攝日期（缺漏時自動改用檔案建立日期）</td><td><code>20261123</code></td></tr>\n"
                "<tr><td><code>{time}</code></td><td>EXIF 拍攝時間 HHMMSS（雙機位合軌最實用）</td><td><code>143508</code></td></tr>\n"
                "<tr><td><code>{camera}</code></td><td>相機機身型號</td><td><code>ILCE-7M4</code></td></tr>\n"
                "<tr><td><code>{focal}</code></td><td>鏡頭焦段</td><td><code>35mm</code></td></tr>\n"
                "<tr><td><code>{name}</code></td><td>原始主檔名（不含副檔名）</td><td><code>DSC04218</code></td></tr>\n"
                "<tr><td><code>{seq}</code></td><td>自動補零流水序號</td><td><code>001</code>, <code>002</code></td></tr>\n"
                "</tbody></table>\n"
                "<h2>5 組內建範本、即時預覽與同步附屬檔</h2>\n"
                "<ol>\n"
                "<li>按 <kbd>⇧⌘B</kbd> 直接挑選 5 組攝影常用預設範本（如 <code>{date}_{seq}</code>、<code>{date}_{time}_{seq}</code>、<code>{date}_{camera}_{seq}</code>），或自由組合變數；若輸入一般固定前綴也會自動接續流水號。</li>\n"
                "<li>實際寫入磁碟前，視窗會即時列出前 3 張的新舊檔名對照預覽，確認無誤再套用。</li>\n"
                '<li>自動避開檔名重複衝突，並將同名的 <code>.xmp</code> 附屬檔與原況照片 <code>.MOV</code> 同步一起改名（<a href="/zh-hant/pro/">Pro</a> 版還支援自行關聯 <code>.dop</code>、<code>.pp3</code> 等自訂附屬檔）。</li>\n'
                "</ol>\n"
                '<p>交片前先跑一次 EXIF 改名，再搭配 <a href="/zh-hant/guides/match-client-photo-list-mac/">依客戶檔名清單挑圖</a>，多台相機拍的活動就再也不會撞名。</p>'
            ),
            "howto": [
                "在 Flipic Lens 開啟照片資料夾，先點右上角 ⇅ 排序選單切換為「拍攝日期」排序",
                "按 ⇧⌘B 開啟批次重新命名視窗",
                "選擇內建攝影範本，或自由組合 {date}、{time}、{camera}、{focal}、{name} 與 {seq} 變數",
                "檢查前 3 張即時改名預覽後確認執行，同名的 .xmp 與原況 .MOV 附屬檔會同步重新命名",
            ],
            "faq": [
                (
                    "批次重新命名後，Lightroom 的 .xmp 調色與星等檔還會跟 RAW 連在一起嗎？",
                    "會。Flipic Lens 會自動把同名的 .xmp 附屬檔與原況照片 .MOV 一起改成完全相同的新主檔名，星等與調色紀錄不會遺失。",
                ),
                (
                    "資料夾裡混有螢幕截圖或沒有 EXIF 的 PNG 時會怎麼處理？",
                    "缺少 EXIF 拍攝日期時會自動改用檔案建立日期；缺少相機或焦段標籤的變數區段會自動省略，不會拼出多餘的底線或空白欄位。",
                ),
                (
                    "EXIF 範本批次重新命名需要付費嗎？",
                    "完全免費，無論是官網開源版或 Mac App Store 版本皆免費內建。",
                ),
            ],
        },
        # 23. cube-lut-preview-photos-mac
        {
            "path": "/zh-hant/guides/cube-lut-preview-photos-mac/",
            "short": "Mac 套用 .cube LUT 看圖匯出",
            "title": "Mac 即時套用 .cube 3D LUT 與底片色調看圖及匯出",
            "title_suffix": False,
            "desc": "不必進 Lightroom 或達芬奇！按 ⇧F 在 Mac 即時為 JPG 與 RAW 預覽十款底片色調或匯入 .cube 3D LUT，支援強度顆粒調節與批次匯出。",
            "summary": "按 ⇧F 即時預覽底片色調與自訂 .cube 3D LUT，不傷原圖且可整批匯出",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>手邊存了一堆富士軟片模擬配方、Sony Look LUT 或 DaVinci Resolve 匯出的 <code>.cube</code> 3D LUT，想直接套在一整組人像或旅拍照片上試看成片氛圍、甚至順手匯出一批風格照，過去只能先匯入 Lightroom 建立描述檔，或拉進 Photoshop、DaVinci Resolve 逐張套用。在 <a href=\"/zh-hant/\">Flipic Lens</a> 看圖時按下 <kbd>⇧F</kbd>，方向鍵翻頁就能即時預覽底片色調與自訂 <code>.cube</code> LUT 並整批匯出，原始檔案一個位元組都不會被改動。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}film.webp" alt="Flipic Lens 底片色調面板：十款底片效果縮圖預覽與強度、顆粒、光暈滑桿" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按 ⇧F 開啟底片色調面板，每一格都是目前照片的即時套色縮圖，按方向鍵翻到下一張效果會持續保持。</figcaption></figure>\n'
                "<h2>十款內建底片色調 + 自訂 .cube 3D LUT 匯入</h2>\n"
                "<ul>\n"
                "<li><strong>免費內建 2 款：</strong>「暖調人像」與「經典黑白」永久免費使用，開箱即可微調強度、顆粒與光暈（Halation）。</li>\n"
                '<li><strong>Pro 解鎖全部 10 款 + 匯入自訂 <code>.cube</code>：</strong>包含日常暖色、濃郁正片、清爽薄荷、細膩鮮豔、電影夜景、低飽和紀實灰、柔和黑白與粗顆粒黑白，並支援直接匯入任意標準 3D <code>.cube</code> LUT（完整相容 17 / 33 / 64 / 65 級格點，超過 64 級自動高品質重採樣）。每次下載皆享 7 天完整免費試用。</li>\n'
                "</ul>\n"
                "<h2>流暢翻頁預覽與整批套色匯出</h2>\n"
                "<ol>\n"
                "<li>看圖時按 <kbd>⇧F</kbd> 叫出面板，點選色調縮圖或點「匯入 .cube…」載入自己的 LUT，下方拖曳滑桿微調強度、顆粒與光暈。</li>\n"
                "<li>繼續按 <kbd>←</kbd> <kbd>→</kbd> 翻閱整組照片時效果會持續套用；按住 <kbd>\\</kbd> 隨時對比原圖，按 <kbd>G</kbd> 一鍵開關效果，按 <kbd>,</kbd>／<kbd>.</kbd> 切換上一款與下一款。</li>\n"
                '<li>滿意想輸出成片時，單張直接點「另存副本…」（完整保留 EXIF、圖說與 GPS 資訊）；整批處理則可在匯出（<kbd>⌘S</kbd>）、批次轉檔（<kbd>⇧⌘C</kbd>）或 <a href="/zh-hant/pro/">Pro 匯出預設組（⌥⌘1–⌥⌘9）</a> 中勾選套用，一次全部輸出。</li>\n'
                "</ol>\n"
                '<p>匯出時還能同時疊加免費的 <a href="/zh-hant/guides/exif-photo-frame-mac/">EXIF 參數相框（⇧B）</a> 與浮水印，發圖前的所有工序一次搞定。</p>'
            ),
            "howto": [
                "用 Flipic Lens 開啟照片資料夾，按 ⇧F 開啟底片色調面板",
                "點選內建底片縮圖，或匯入自己的 17 / 33 / 64 / 65 級 .cube 3D LUT 檔案",
                "微調強度、顆粒與光暈滑桿，按 ← → 翻看整組照片即時套色效果（按住 \\ 可隨時對照原圖）",
                "點擊「另存副本…」輸出單張，或在 ⇧⌘C 批次轉檔與匯出預設組中替整批照片套用匯出",
            ],
            "faq": [
                (
                    "匯入的 .cube 3D LUT 支援哪些尺寸？會改壞原圖嗎？",
                    "支援標準 3D .cube 檔案（常見的 17、33、64、65 級皆可直接載入，超過 64 級會自動重採樣至 Metal／CoreImage 64 級上限）。預覽過程 100% 非破壞性，原始 JPEG 與相機 RAW 永遠不會被修改。",
                ),
                (
                    "影片、GIF 動圖與 HDR 照片會被套用濾鏡嗎？",
                    "不會，Flipic Lens 會自動略過影片、動態圖片與 HDR 照片，避免色彩空間對應失真。",
                ),
                (
                    "哪些底片色調免費，哪些屬於 Pro 功能？",
                    "「暖調人像」與「經典黑白」永久免費；其餘八款底片色調與匯入自訂 .cube 3D LUT 屬於 Pro（一次買斷 $12.99，下載即附 7 天完整試用）。",
                ),
            ],
        },
        # 24. fix-wrong-image-extension-mac
        {
            "path": "/zh-hant/guides/fix-wrong-image-extension-mac/",
            "short": "Mac Finder 修復錯誤圖片副檔名",
            "title": "Mac Finder 不顯示 JPG 縮圖？修復錯誤副檔名",
            "title_suffix": False,
            "desc": "存下來的 .jpg 其實是 PNG 或 WebP，導致 Finder 只顯示通用圖示？用 Flipic Lens 免費毫秒掃描，一鍵無損改名或轉真 JPEG 恢復縮圖。",
            "summary": "一鍵偵測並無損修正 PNG／WebP 偽裝的 .jpg，立刻恢復 Mac Finder 縮圖",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>從 AI 繪圖工具（如 Midjourney 等）或網頁、通訊軟體下載圖片存到 Mac 時，常會遇到整批 <code>.jpg</code> 檔案在 Finder 裡<strong>完全顯示不出縮圖</strong>，只剩空白的通用 JPG 文件圖示；拖進 Photoshop 還會跳出「無法完成請求，因為找到了未知或無效的 JPEG 標記類型」。</p>\n"
                "<h2>為什麼 Mac Finder 會顯示不出縮圖？</h2>\n"
                "<p>並不是圖片檔案壞掉了，而是<strong>副檔名和實際影像格式不符</strong>——許多 AI 產生器或圖床實際回傳的是 <code>PNG</code>（檔案頭 <code>89 50 4E 47</code>）或 <code>WebP</code>（檔案頭 <code>RIFF…WEBP</code>），下載存檔時卻順手掛上了 <code>.jpg</code> 副檔名。</p>\n"
                "<p>macOS Finder 產生縮圖時會優先依副檔名呼叫解碼器（<code>QLThumbnailGenerator</code>）：看到 <code>.jpg</code> 就交給 JPEG 解碼器，結果讀到 PNG 或 WebP 資料直接失敗（<code>QLThumbnailErrorDomain error 0</code>），只好退回顯示該副檔名預設軟體的通用文件圖示。無論預設看圖軟體是系統「預覽程式」還是其他軟體，都會遇到相同狀況。</p>\n"
                "<h2>用 Flipic Lens 免費一鍵修復（單張 + 整資料夾批次）</h2>\n"
                '<p><a href="/zh-hant/">Flipic Lens</a> 自 1.0.63 版起免費內建「修復錯誤圖片副檔名」，只讀取每張圖檔案頭前 32 位元組（幾百張只需數十毫秒，並自動跳過所有相機 RAW 與影片零誤判）：</p>\n'
                "<ol>\n"
                "<li><strong>單張開圖即刻修正：</strong>在資料夾按兩下任一張「假 JPG」，Flipic Lens 不但能正常顯示圖片畫面，還會在頂部彈出輕提示（照片資訊欄 <kbd>I</kbd> 與右鍵選單亦會同步標出），點一下「修正為 .png」即可無損改名，回到 Finder 縮圖立刻恢復。</li>\n"
                "<li><strong>整個資料夾批次修復：</strong>點擊頂部提示裡的「修復整個資料夾…」，或從選單列打開「工具 › 修復錯誤副檔名…」（Pro 工作台同樣支援），一次列出資料夾內所有格式錯配檔案（支援 PNG / JPEG / WebP / GIF / HEIC / AVIF / TIFF 互相偵測）。</li>\n"
                "<li><strong>兩種修復方式依需求選擇：</strong>\n"
                "<ul>\n"
                "<li><strong>修正為正確副檔名（建議，無損最快）：</strong>只更改副檔名（如 <code>.jpg → .png</code>），完全不重新壓縮、不損畫質，撞名時自動安全避讓，並保留檔案建立時間、Finder 標籤與同名 <code>.xmp</code>／<code>.MOV</code> 附屬檔。</li>\n"
                "<li><strong>轉存為真正的 JPEG（保留 <code>.jpg</code> 檔名）：</strong>若必須上傳到僅接受 JPG 的網站或表單，可一鍵重編碼為標準 JPEG（畫質 92%，帶透明背景的 PNG 會自動鋪白底不變黑），完整保留 EXIF 與 Finder 標籤，縮圖同樣立刻恢復。</li>\n"
                "</ul></li>\n"
                "</ol>\n"
                '<p>若還需要將 iPhone 拍的 HEIC 整批轉成 JPG，或依拍攝日期批次整理檔名，請參考 <a href="/zh-hant/guides/batch-convert-heic-to-jpg-mac/">Mac 批次轉換 HEIC 為 JPG 教學</a> 與 <a href="/zh-hant/guides/exif-batch-rename-photos-mac/">EXIF 範本批次重新命名指南</a>。</p>'
            ),
            "howto": [
                "用 Flipic Lens 開啟 Finder 裡不顯示縮圖的圖片資料夾（或直接按兩下其中一張圖片）",
                "看到頂部提示「實際為 PNG（副檔名是 .jpg）」時，單張直接點擊「修正為 .png」",
                "整個資料夾有多張錯配圖片時，點「修復整個資料夾…」或開啟選單「工具 › 修復錯誤副檔名…」",
                "選擇「修正為正確副檔名（無損）」或「轉存為真正的 JPEG（保留 .jpg）」執行修復，回到 Finder 即可看見所有縮圖",
            ],
            "faq": [
                (
                    "為什麼切換預設看圖軟體後，這些破圖顯示的是該軟體的 JPG 文件圖示？",
                    "當 macOS 快速查看（Quick Look）解碼縮圖失敗時，Finder 會退回顯示「該副檔名預設開啟軟體」的通用文件圖示。不是看圖軟體弄壞了縮圖，只要把錯誤副檔名改對或轉為真 JPEG，縮圖就會立即恢復。",
                ),
                (
                    "把 .jpg 改成 .png 會不會降低圖片畫質？",
                    "完全不會。檔案原本就是 PNG 編碼，修正副檔名只是把檔名改回正確格式，不會重新壓縮，任何一個像素都不會改變。",
                ),
                (
                    "批次掃描時會不會誤改我的相機 RAW 檔（ARW / CR3 / NEF / DNG）？",
                    "不會。偵測邏輯會明確跳過所有相機 RAW 與影片檔，只檢查常見靜態影像格式的文件頭特徵位元組。",
                ),
                (
                    "修復錯誤圖片副檔名功能需要付費嗎？",
                    "完全免費，內建於 Flipic Lens 開源核心版本，無須購買 Pro。",
                ),
            ],
        },
        # 25. view-exif-data-photo-info-mac
        {
            "path": "/zh-hant/guides/view-exif-data-photo-info-mac/",
            "short": "Mac 查看照片 EXIF 資訊",
            "title": "Mac 查看照片 EXIF 與中繼資料：參數、GPS、移除定位",
            "title_suffix": False,
            "desc": "免費離線查看 Mac 照片 EXIF 中繼資料：按 I 看相機/鏡頭/快門/光圈/ISO/GPS 地圖與拍攝時間，⌘I 搜快門數與序號，匯出可清除 GPS 隱私。",
            "summary": "Mac 免費離線看 EXIF 中繼資料、GPS 地圖、快門數與序號，匯出可清除位置隱私",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>想確認一張照片是用哪台相機與鏡頭拍攝、檢視拍攝日期與 GPS 定位、查詢快門數，或是在上傳網路前確保不會外洩敏感中繼資料，根本不需要把 40 MB 的原始檔案上傳到不明網站。</p>\n"
                '<p><strong><a href="/zh-hant/">Flipic Lens</a></strong> 為 Mac 使用者提供快速、完全離線的雙層 EXIF 檢視工具：<strong>按 <kbd>I</kbd>（免費）</strong>開啟停靠在畫面側邊的「照片資訊」欄，邊用方向鍵翻圖邊即時更新；或<strong>按 <kbd>⌘I</kbd>（Pro）</strong>搜尋每一個原始標籤、機身與鏡頭序號和 MakerNotes——所有分析 100% 在你的 Mac 本機完成。</p>\n'
                "<h2>1. 免費查看 EXIF、IPTC 與 GPS 資訊（按 I）</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="Flipic Lens 照片資訊側邊欄顯示相機機型、鏡頭、快門速度、光圈、ISO、拍攝日期、IPTC 圖說與色彩描述檔" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按 I 將「照片資訊」停靠在照片右側不遮擋畫面；按 ⇧I 可在「精簡」與「全部欄位」之間切換。</figcaption></figure>\n'
                "<ul>\n"
                "<li><strong>隨翻頁即時更新：</strong>保持資訊欄開啟，直接按 <kbd>←</kbd> <kbd>→</kbd> 就能逐張對照快門速度、光圈、ISO、焦距、解析度、色彩空間與檔案大小。</li>\n"
                "<li><strong>讀取並翻譯 IPTC 圖說：</strong>標題、描述、創作者、版權與關鍵字都會列在最上方方便複製，在 macOS 15+ 上還支援本機離線翻譯。</li>\n"
                "<li><strong>按需載入 GPS 地圖：</strong>含有位置座標的照片會顯示精簡地圖入口，只有在你按下「顯示地圖」後才會載入，兼顧隱私與開圖速度。</li>\n"
                "</ul>\n"
                "<h2>Finder「取得資訊」vs 預覽程式 vs Flipic Lens</h2>\n"
                "<table><thead><tr><th>中繼資料需求</th><th>Finder / 預覽程式</th><th>Flipic Lens 免費 (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>\n"
                "<tr><td>尺寸、格式、檔案大小、日期</td><td>基本資訊</td><td>完整，翻頁即時更新</td><td>完整且可搜尋</td></tr>\n"
                "<tr><td>相機、鏡頭、曝光、ISO、色彩描述檔</td><td>預覽程式檢閱器</td><td>單頁側欄（⇧I 切換全部）</td><td>6 大分類＋原始標籤搜尋</td></tr>\n"
                "<tr><td>IPTC 圖說、關鍵字與翻譯</td><td>不支援翻譯</td><td>可複製＋本機翻譯</td><td>完整檢視＋複製</td></tr>\n"
                "<tr><td>快門數與機身／鏡頭序號</td><td>通常隱藏</td><td>—</td><td>MakerNotes 搜尋＋釘選到側欄</td></tr>\n"
                "<tr><td>匯出時移除 GPS／序號</td><td>步驟繁瑣</td><td>一鍵勾選（⌘S）</td><td>內建支援</td></tr>\n"
                "<tr><td>離線原創舉證文件（PDF / PNG）</td><td>不支援</td><td>—</td><td>相鄰連拍＋SHA-256 雜湊</td></tr>\n"
                "</tbody></table>\n"
                "<h2>2. 離線搜尋快門數與序號（⌘I，Pro）</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif.webp" alt="Flipic Lens Pro EXIF 檢視器顯示 NIKON Z 8 機身序號、快門數與鏡頭序號，並可釘選到日常側邊欄" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>按 ⌘I 可搜尋任意欄位或英文原始 EXIF 標籤（如 shutter、serial、AF、ISO），點一下釘選圖示就能將關鍵硬體資訊固定在日常側邊欄。</figcaption></figure>\n'
                '<p>手邊有兩台相同型號的相機，或是正準備入手二手鏡頭與機身？打開 <strong>Pro EXIF 檢視器（<kbd>⌘I</kbd>）</strong>即可直接搜尋 MakerNotes，並將機身序號、鏡頭序號與快門數釘選回平時的側邊欄。更多細節請參考 <a href="/zh-hant/guides/check-shutter-count-serial-copyright-proof-mac/">Mac 查詢快門數、序號與原創舉證指南</a>。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}copyright-proof.webp" alt="Flipic Lens 原創權與中繼資料舉證匯出介面，支援完整版與公開遮罩版、相鄰畫面證據與 SHA-256 雜湊值" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>直接從 ⌘I 離線產生「原創權與中繼資料證明」PDF 或 PNG，提供「完整版（申訴用）」與「遮罩版（公開用）」兩種隱私模式。</figcaption></figure>\n'
                "<h2>3. 把 EXIF 變成質感相框，或分享前先清除隱私資訊</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame.webp" alt="Flipic Lens EXIF 參數相框在聖托里尼照片底部自動排版相機型號、鏡頭、焦距、光圈、快門與 ISO" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按 ⇧B 即可免費為照片加上自動排版的相機、鏡頭與曝光參數邊框，適合作品集與 IG／Threads 分享。</figcaption></figure>\n'
                "<ul>\n"
                '<li><strong>免費 EXIF 參數相框（<kbd>⇧B</kbd>）：</strong>自動在簡約白框、黑框或模糊背景邊框上排入機身、鏡頭、焦距、光圈、快門與 ISO。詳見 <a href="/zh-hant/guides/exif-photo-frame-mac/">Mac 製作 EXIF 參數相框教學</a>。</li>\n'
                "<li><strong>發圖前移除 GPS 與序號（免費）：</strong>在 <kbd>⌘S</kbd> 匯出或 <kbd>⇧⌘C</kbd> 批次轉檔中，可獨立勾選移除 GPS 位置或相機／鏡頭序號，同時完整保留其他拍攝參數。</li>\n"
                "</ul>"
            ),
            "howto": [
                "用 Flipic Lens 開啟任意 JPEG、HEIC、PNG、WebP 或相機 RAW 檔案",
                "按 I 查看相機、鏡頭、曝光參數、IPTC 圖說與 GPS 地圖；按 ⇧I 在精簡與全部欄位間切換",
                "按 ⌘I（Pro／7 天完整試用）搜尋快門數、機身與鏡頭序號和 MakerNotes，將欄位釘選到側欄或匯出原創舉證 PDF",
                "公開分享副本時按 ⌘S，勾選移除 GPS 或移除序號後匯出",
            ],
            "faq": [
                (
                    "在 Flipic Lens 查看照片 EXIF 資訊需要付費嗎？",
                    "不需要。停靠式照片資訊側邊欄（I / ⇧I）、IPTC 讀取與本機翻譯、按需載入的 GPS 地圖、EXIF 參數相框（⇧B）以及匯出移除 GPS／序號皆永久免費。可搜尋的 ⌘I Pro EXIF 檢視器（快門數、序號、釘選）與離線原創舉證 PDF 則包含於 7 天試用與選購 Pro 中。",
                ),
                (
                    "Flipic Lens 會上傳我的照片來讀取 EXIF 中繼資料嗎？",
                    "絕對不會。所有 EXIF、IPTC、MakerNotes 與 SHA-256 雜湊計算皆 100% 在你的 Mac 本機離線執行；GPS 地圖也只會在你點擊「顯示地圖」後才按需載入。",
                ),
                (
                    "為什麼有些照片看不到快門數或鏡頭序號？",
                    "只有未經清除中繼資料的相機原始檔（JPG 或 RAW）才會保留內含快門數與序號的原廠 MakerNotes；社群平台與通訊軟體通常會在傳輸時自動移除這些標籤。",
                ),
            ],
        },
        # 31. combine-photos-side-by-side-vertical-mac
        {
            "path": "/zh-hant/guides/combine-photos-side-by-side-vertical-mac/",
            "short": "Mac 合併照片與長圖拼接",
            "title": "Mac 合併照片怎麼拼？並排、長圖拼接與四宮格免費教學",
            "title_suffix": False,
            "desc": "在 Mac 免上傳免費合併多張照片！用 Flipic Lens 把照片左右並排、直向長圖拼接，或製作 IG／Threads 四宮格與九宮格，離線高畫質匯出。",
            "summary": "左右並排、直向長圖拼接、2×2 四宮格與九宮格離線高畫質匯出",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>想把兩張照片左右並排做前後對比、把多張橫幅風景接成直向長圖，或是排成乾淨俐落的 2×2 四宮格發 IG 與 Threads，其實完全不需要把私密照片上傳到充滿廣告的線上拼圖網站，也不必為了簡單組圖特地開啟 Photoshop。</p>\n"
                '<p><strong><a href="/zh-hant/">Flipic Lens</a></strong> 內建<strong>拼貼工作室</strong>（「工具 › 拼貼工作室」）——常用網格與橫向／直向長圖拼接完全免費，100% 在你的 Mac 本機離線算繪，直接輸出印刷級高畫質。</p>\n'
                '<div class="collage-samples">'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="宣紙底圖 · 1 主圖 + 3 細節自由畫冊排版" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>宣紙底圖 · 1 主圖 + 3 細節（自由畫布）</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="淺亞麻底圖 · 2×2 等距四宮格與細黑描邊" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>淺亞麻底圖 · 2×2 四宮格細黑描邊</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="暗房霧黑底圖 · 三聯橫排長圖拼接" width="1600" height="920" loading="lazy" decoding="async"><figcaption>暗房霧黑 · 三聯橫排長圖（免費）</figcaption></figure>'
                "</div>\n"
                "<h2>三種在 Mac 離線合併照片的方式</h2>\n"
                "<table><thead><tr><th>排版需求</th><th>使用模式</th><th>可調控制項</th><th>免費 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>左右並排／三聯橫排對比</td><td>長圖拼接（橫向）</td><td>外邊距、像素間距、細線邊框與圓角</td><td>免費</td></tr>\n"
                "<tr><td>直向長圖／連續故事圖</td><td>長圖拼接（直向）</td><td>自動等寬對齊、原解析度不壓縮輸出</td><td>免費</td></tr>\n"
                '<tr><td>2×2 四宮格／九宮格／畫冊跨頁</td><td>一般網格 / 自由畫布</td><td>紙紋底圖、1 主圖 + 3 細節、局部 2×2 群組</td><td>網格免費 · 自由畫布 <a href="/zh-hant/pro/">Pro</a></td></tr>\n'
                "</tbody></table>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio.webp" alt="Flipic Lens 拼貼工作室介面：紙紋底圖、可編輯 2×2 群組、間距邊框與圓角控制項" width="1600" height="1018" loading="lazy" decoding="async"><figcaption>所有排版皆在「工具 › 拼貼工作室」即時預覽；進行中的作品會自動儲存在本機「最近在拼」草稿箱。</figcaption></figure>\n'
                "<h2>4 個步驟完成高畫質合併與長圖拼接</h2>\n"
                "<ol>\n"
                "<li><strong>選取要合併的照片：</strong>在 Flipic Lens 看圖視窗或工作台按住 <kbd>⌘</kbd> 複選多張照片，或按 <kbd>⌘A</kbd> 全選整個資料夾。</li>\n"
                "<li><strong>開啟拼貼工作室：</strong>點選上方選單列的「<strong>工具 › 拼貼工作室</strong>」，選取的照片會自動排入底部相片箱。</li>\n"
                "<li><strong>選擇版型並微調細節：</strong>要左右並排或接直向長圖就選<strong>長圖拼接</strong>，做 IG／Threads 2×2 或九宮格就選<strong>一般網格</strong>；想在紙紋或自訂底圖上混排局部群組，可切換至<strong>自由畫布</strong>（Pro／7 天免費試用）。接著調整外邊距、像素間距、邊框與圓角。</li>\n"
                "<li><strong>高畫質離線匯出：</strong>確認即時預覽後直接匯出為高畫質 JPG 或透明背景 PNG，畫質完全不縮水，草稿也會自動存檔方便日後修改。</li>\n"
                "</ol>\n"
                '<p>想了解自由畫布的局部群組與底圖庫功能，請見 <a href="/zh-hant/guides/mac-photo-collage-maker-grid-freeform/">Mac 拼圖拼貼工作室完整指南</a>；若要列印一頁多圖聯絡表，請參考 <a href="/zh-hant/guides/print-multiple-photos-one-page-contact-sheet-mac/">Mac 一頁多圖列印與 PDF 聯絡表（⌘P）</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 看圖視窗或工作台選取兩張以上的照片",
                "開啟「工具 › 拼貼工作室」，選擇「長圖拼接」、「一般網格」或「自由畫布」",
                "微調外邊距、像素間距、細線邊框與圓角大小",
                "以高解析度離線匯出為 JPG 或透明背景 PNG",
            ],
            "faq": [
                (
                    "在 Mac 上把照片並排、接長圖或拼四宮格需要付費嗎？",
                    "不用。Flipic Lens 的一般網格（2×2、九宮格等）以及橫向／直向長圖拼接皆永久免費，沒有浮水印也不限制輸出解析度。",
                ),
                (
                    "拼貼工作室會把我的照片上傳到雲端伺服器嗎？",
                    "絕對不會。所有排版、縮放、草稿儲存與高畫質匯出皆 100% 在你的 Mac 本機離線執行。",
                ),
                (
                    "不同比例的橫圖與直圖可以接成直向長圖嗎？",
                    "可以。長圖拼接模式會自動對齊統一寬度或高度，直接輸出比例協調、沒有白邊落差的連續長圖。",
                ),
            ],
        },
        # 32. batch-resize-compress-images-mac
        {
            "path": "/zh-hant/guides/batch-resize-compress-images-mac/",
            "short": "Mac 批次縮圖與壓縮圖片",
            "title": "Mac 批次縮小圖片與壓縮：限 MB、轉檔、加浮水印",
            "title_suffix": False,
            "desc": "免上傳線上網站！用 Flipic Lens 按 ⇧⌘C 免費離線批次縮圖與壓縮，支援長邊像素、目標 MB 上限、sRGB、移除 GPS 與流水號浮水印。",
            "summary": "長邊縮圖、目標 MB 上限、sRGB 色彩轉換、移除 GPS 序號與批次浮水印",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>網頁表單限制檔案大小要在 1–2 MB 以下、客戶要求交付 1600 px 的 sRGB 縮圖，或是一批照片上架 IG／Threads 前需要同時加上浮水印並清除 GPS 座標——在「預覽程式」裡一張張手動調整太浪費時間，丟到免費線上壓縮網站又擔心私密原圖外洩。</p>\n"
                '<p>在 <strong><a href="/zh-hant/">Flipic Lens</a></strong> 中直接按下 <kbd>⇧⌘C</kbd>，即可開啟免費且完全離線的<strong>批次轉檔與縮圖</strong>視窗，一次處理整個資料夾且絕不覆蓋原始檔案。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="Flipic Lens 批次轉檔對話框，顯示輸出格式選擇、品質滑桿與目標資料夾設定" width="1440" height="900" loading="lazy" decoding="async"><figcaption>按 ⇧⌘C 會將縮圖與轉檔後的副本寫入獨立資料夾，全程顯示即時進度條並支援取消／Esc 中止。</figcaption></figure>\n'
                "<h2>一次離線批次處理就能搞定的 5 件事（免費）</h2>\n"
                "<ul>\n"
                "<li><strong>依長邊像素縮圖：</strong>統一將長邊限制在 1080、1600、2048 px 或任何自訂像素上限，自動維持原始長寬比不變形。</li>\n"
                "<li><strong>設定目標檔案大小上限（MB）：</strong>自動微調壓縮品質，讓匯出的每一張照片都能穩穩壓在指定的 MB 門檻以內。</li>\n"
                "<li><strong>格式轉換與 sRGB 色彩統一：</strong>支援 JPEG、PNG 與 HEIC 互轉，並可勾選轉換為 sRGB 色彩描述檔，避免網頁或手機瀏覽時出現色偏。</li>\n"
                "<li><strong>隱私資訊獨立清除：</strong>可分別勾選移除 GPS 定位座標或相機／鏡頭序號，同時完整保留曝光參數供作品交流參考。</li>\n"
                "<li><strong>浮水印與 EXIF 參數相框：</strong>一鍵替整批照片套用儲存好的文字或 Logo 浮水印（支援 <code>{index}</code> 自動流水編號），或是加上乾淨的 EXIF 相框。</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}wm-editor.webp" alt="Flipic Lens 浮水印編輯器顯示平鋪文字浮水印預覽與角度、不透明度滑桿" width="1440" height="900" loading="lazy" decoding="async"><figcaption>可將常用的文字或 Logo 浮水印存成範本，搭配 {{index}} 編號批次套用而不改動原圖。</figcaption></figure>\n'
                '<p>如果只是想把 iPhone 拍的 HEIC 轉成 JPG，請看 <a href="/zh-hant/guides/batch-convert-heic-to-jpg-mac/">Mac 批次轉換 HEIC 為 JPG 的 4 種方法</a>；想在照片底部自動排入相機與光圈參數，可參考 <a href="/zh-hant/guides/exif-photo-frame-mac/">Mac 製作 EXIF 參數相框（⇧B）</a>。</p>'
            ),
            "howto": [
                "用 Flipic Lens 開啟照片資料夾（或在看圖視窗／工作台選取要處理的幾張照片）",
                "按下 ⇧⌘C 開啟「批次轉檔」，選擇 JPEG／PNG／HEIC、長邊像素上限或目標 MB 檔案大小",
                "視需要勾選轉換 sRGB、移除 GPS／序號或套用浮水印（支援 {index} 編號），選擇獨立輸出資料夾後開始執行",
            ],
            "faq": [
                (
                    "批次縮圖與壓縮會覆蓋掉我原本的高畫質照片嗎？",
                    "絕對不會。Flipic Lens 一律將處理好的副本存到獨立的輸出資料夾或子資料夾，永不覆蓋同名原檔，執行中也能隨時按 Esc 取消。",
                ),
                (
                    "可以把每張照片都自動壓縮到 1.5 MB 或 2 MB 以下嗎？",
                    "可以。單張匯出（⌘S）與批次轉檔（⇧⌘C）皆支援設定目標檔案大小上限（MB），系統會自動計算最適合的壓縮品質。",
                ),
                (
                    "批次轉檔和加浮水印需要購買 Pro 版嗎？",
                    "不用。⇧⌘C 批次縮圖、限制 MB 大小、sRGB 轉換、移除 GPS／序號以及套用浮水印（含 {index} 流水號）全部永久免費且完全離線。",
                ),
            ],
        },
        # 33. copy-text-from-image-mac-offline
        {
            "path": "/zh-hant/guides/copy-text-from-image-mac-offline/",
            "short": "Mac 圖片文字辨識 OCR",
            "title": "Mac 圖片文字辨識 OCR：免費離線複製文字與表格",
            "title_suffix": False,
            "desc": "截圖、收據與海報免上傳即可複製文字！Flipic Lens 開圖即免費離線辨識，選配約 13 MB 模型可直接貼入 Excel／Numbers 表格，Pro 支援 ⌘F 搜字。",
            "summary": "開圖即免費離線 OCR 識字、選配 13 MB 模型保留表格格式與 Pro 跨圖搜字",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                '<p>想從截圖、發票收據、活動海報或紙本報表裡複製文字，真的不必把敏感文件上傳到免費的線上 OCR 網站。<strong><a href="/zh-hant/">Flipic Lens</a></strong> 在開啟任何圖片的瞬間就會在 Mac 本機完成離線文字辨識——完全免費、零等待、資料不離開電腦。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Flipic Lens 看圖視窗瀏覽資料夾並支援即時離線選取與複製圖片文字" width="1440" height="900" loading="lazy" decoding="async"><figcaption>打開任意照片或截圖即可直接拖曳反白複製文字，或在右鍵選單點選「複製圖中全部文字」。</figcaption></figure>\n'
                "<h2>為什麼用 Flipic Lens 複製圖片文字這麼順手</h2>\n"
                "<ul>\n"
                "<li><strong>開圖即識字＋背景預掃相鄰照片：</strong>當你用方向鍵翻看資料夾時，上一張與下一張照片的文字已經在背景預先辨識完成，滑鼠一拖就能反白複製。</li>\n"
                "<li><strong>選配約 13 MB 本機高精度模型：</strong>在「<em>設定 › 檢視 › 文字</em>」下載一次輕量離線模型（PP-OCRv6 Small，Apache-2.0），不僅大幅提升截圖、文件與收據的辨識準確度，<strong>複製表格後還能直接貼進 Excel 或 Numbers 並完整保留列與欄</strong>。</li>\n"
                "<li><strong>100% 離線與隱私安全：</strong>合約、證件影本、帳單與程式碼截圖全程只在你的 Mac 本機處理，絕不上傳雲端。</li>\n"
                "<li><strong>跨資料夾按文字搜尋照片（Pro）：</strong>按下 <kbd>⌘F</kbd> 輸入關鍵字（例如「發票」、「invoice」或「WiFi」），即可快速篩選出整個資料夾內所有包含該文字的照片與截圖。</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-text.webp" alt="Flipic Lens Pro 圖片文字搜尋介面正在資料夾內篩選包含關鍵字的截圖與照片" width="1440" height="900" loading="lazy" decoding="async"><figcaption>開啟單張圖片直接複製文字永久免費；Pro 版額外解鎖 ⌘F 跨資料夾圖片文字搜尋。</figcaption></figure>\n'
                '<p>如果你想讀取的是照片檔案裡內嵌的拍攝圖說與新聞中繼資料，請參考 <a href="/zh-hant/guides/read-iptc-caption-mac/">Mac 讀取照片 IPTC 圖說與關鍵字指南</a>。</p>'
            ),
            "howto": [
                "在 Flipic Lens 中開啟任意截圖、文件翻拍或海報照片",
                "直接在畫面上拖曳反白選取文字，或按右鍵選擇「複製圖中全部文字」",
                "選配：在「設定 › 檢視 › 文字」下載約 13 MB 的本機高精度模型，獲得更精準的辨識與 Excel／Numbers 表格貼上效果",
                "需要從大量截圖中找出特定關鍵字時，按 ⌘F（Pro／7 天試用）直接搜尋整個資料夾",
            ],
            "faq": [
                (
                    "在 Flipic Lens 複製圖片文字需要付費或連網嗎？",
                    "不用。內建離線文字辨識與選配的約 13 MB 高精度模型皆 100% 在你的 Mac 本機免費離線執行，完全不需連網或上傳任何圖片。",
                ),
                (
                    "辨識出來的表格可以直接貼進 Excel 或 Numbers 嗎？",
                    "可以。到「設定 › 檢視 › 文字」下載選配的約 13 MB 模型後，複製的表格內容貼入 Excel 或 Numbers 時會自動保留原本的列與欄結構。",
                ),
                (
                    "免費版與 Pro 版在文字辨識功能上有什麼差別？",
                    "開啟圖片時直接拖曳複製文字、右鍵複製全文，以及選配的 13 MB 高精度表格模型皆永久免費。Pro 版額外提供 ⌘F 跨資料夾搜尋包含特定文字的所有圖片與截圖。",
                ),
            ],
        },
        # 34. mac-photo-viewer-like-windows
        {
            "path": "/zh-hant/guides/mac-photo-viewer-like-windows/",
            "short": "像 Windows 相片檢視器的 Mac 看圖",
            "title": "Windows 相片檢視器 Mac 替代：方向鍵換張與滾輪縮放",
            "title_suffix": False,
            "desc": "剛從 Windows 換到 Mac 不習慣預覽程式？教你用免費的 Flipic Lens 實現方向鍵換下一張、滾輪縮放與 Honeyview 蜂蜜瀏覽器手感，附預設看圖設定教學。",
            "summary": "在 Mac 重現 Windows 相片檢視器與 Honeyview 蜂蜜瀏覽器操作：方向鍵換張、滾輪縮放、0 鍵 100% 檢視",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                '<p>從 Windows 換到 Mac 後，最令人崩潰的習慣落差就是：「雙擊打開一張照片，結果<strong>不能按方向鍵換下一張</strong>」、「滾輪滑一下不能直接縮放圖片」。如果你懷念 Windows 相片檢視器或 <strong>Honeyview 蜂蜜瀏覽器</strong>那種秒開、輕快的看圖節奏，原生免費的 <strong><a href="/zh-hant/">Flipic Lens</a></strong> 就是最貼近的 <strong>Windows 相片檢視器 Mac 替代</strong>方案。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="Flipic Lens 在 Mac 上提供類似 Windows 相片檢視器的方向鍵換下一張與快速瀏覽體驗" width="1440" height="900" loading="lazy" decoding="async"><figcaption>從 Finder 雙擊任一張照片即可直接用方向鍵翻看整個資料夾，完全不用事先匯入圖庫。</figcaption></figure>\n'
                "<h2>完整重現 Windows 看圖的順手快捷鍵</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>←</kbd> / <kbd>→</kbd> 方向鍵換下一張：</strong>免全選、免匯入「照片」App，打開資料夾內任一張就能秒切上一張與下一張。</li>\n"
                "<li><strong>滑鼠滾輪縮放：</strong>以游標位置為中心流暢放大與縮小圖片，同時支援觸控板雙指縮放與拖曳平移。</li>\n"
                "<li><strong>按住 <kbd>0</kbd> 檢視 100% 原寸：</strong>臨時檢查對焦與細節，鬆開按鍵立刻回到視窗最適合比例，挑片效率極高。</li>\n"
                "<li><strong><kbd>I</kbd> 顯示 EXIF 資訊：</strong>一鍵切換相機機身、鏡頭、光圈、快門、ISO 與解析度等完整拍攝參數。</li>\n"
                "<li><strong><kbd>⌘⌫</kbd> 直接丟到垃圾桶：</strong>看到手震或重複廢片當場刪除並自動跳下一張，不必切回 Finder 手動整理。</li>\n"
                "</ul>\n"
                "<h2>設定為 Mac 預設看圖軟體的步驟</h2>\n"
                "<ol>\n"
                '<li>下載並安裝 <a href="/zh-hant/">Flipic Lens</a> 到「應用程式」資料夾。</li>\n'
                "<li>在 Finder 中對任意一張圖片（如 JPEG、PNG、WebP 或 HEIC）按右鍵，選擇<strong>「取得資訊」</strong>（快捷鍵 <kbd>⌘I</kbd>）。</li>\n"
                "<li>展開<strong>「打開檔案的應用程式」</strong>，下拉選擇 <strong>Flipic Lens</strong>。</li>\n"
                "<li>點擊下方的<strong>「全部更改…」</strong>按鈕，之後只要雙擊同格式圖片就會以 Windows 相片檢視器般的方式秒開。</li>\n"
                "</ol>\n"
                "<h2>為什麼適合 Honeyview 蜂蜜瀏覽器老用戶</h2>\n"
                "<p>macOS 內建「預覽程式」設計偏向單一檔案或 PDF 檢視，並不擅長快速翻閱整個資料夾。Flipic Lens 採用原生 Swift 與 Metal 加速，免建資料庫即可流暢開啟 JPEG、PNG、WebP、AVIF、HEIC 與各式相機 RAW 檔。</p>\n"
                '<p>想了解 macOS 預覽程式無法翻頁的原因，可參考 <a href="/zh-hant/guides/mac-preview-next-image/">Mac 預覽程式按方向鍵換下一張教學</a>；'
                '若你想比較更多 Windows 經典軟體的替代方案，請閱讀 <a href="/zh-hant/guides/irfanview-for-mac/">IrfanView / Honeyview 的 Mac 免費替代看圖軟體指南</a>。</p>'
            ),
            "howto": [
                "下載並安裝 Flipic Lens 至「應用程式」資料夾",
                "在 Finder 對任意圖片按右鍵「取得資訊」（⌘I），將「打開檔案的應用程式」設為 Flipic Lens 並按「全部更改…」",
                "雙擊圖片開啟後，直接使用 ← / → 方向鍵換下一張、滑鼠滾輪縮放、按住 0 檢視 100%、按 I 查看 EXIF、按 ⌘⌫ 丟到垃圾桶",
            ],
            "faq": [
                (
                    "Mac 有像 Windows 相片檢視器一樣能按方向鍵換下一張的軟體嗎？",
                    "有。安裝免費的 Flipic Lens 並設為預設看圖軟體後，只要從 Finder 雙擊任一張照片，就能直接用 ← / → 方向鍵瀏覽整個資料夾。",
                ),
                (
                    "支援滑鼠滾輪縮放圖片嗎？",
                    "支援。你可以直接用滑鼠滾輪以游標位置為中心放大或縮小，也能按住 0 鍵暫時切換為 100% 原寸檢視，放開即還原。",
                ),
                (
                    "可以當作 Honeyview 蜂蜜瀏覽器 Mac 免費替代品嗎？",
                    "可以。方向鍵換張、滾輪縮放、按住 0 看原寸、I 顯示 EXIF 與 ⌘⌫ 丟垃圾桶等日常看圖核心功能皆永久免費且完全免建庫。",
                ),
                (
                    "看圖時看到不要的照片能直接刪除嗎？",
                    "可以。按下 ⌘⌫ 即可將目前照片移至垃圾桶，並自動切換到下一張照片，不會中斷瀏覽節奏。",
                ),
            ],
        },
    ]

    return {
        "code": "zh-hant",
        "t_patch": t_patch,
        "guides_hub": guides_hub,
        "changelog": changelog,
        "extra_guides": extra_guides,
    }
