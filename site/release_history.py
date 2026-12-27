"""Build the public release list from a checked-in snapshot, without a GitHub call."""

import html
import json
from pathlib import Path

# Buttons, archive headings and help text in the same languages as the site.
# The archive includes the current installer as well as historical DMGs.
COPY = {
    "zh": ("历史版本下载", "版本", "发布日期", "下载", "最新版",
           "旧版安装包由 GitHub 提供。点击版本号可查看该版本的发行说明。"),
    "en": ("Previous versions", "Version", "Release date", "Download", "Latest",
           "Older installers are hosted on GitHub. Select a version number to read its release notes."),
    "zh-hant": ("歷史版本下載", "版本", "發佈日期", "下載", "最新版",
                "舊版安裝程式由 GitHub 提供。點選版本號碼即可查看該版本的發行說明。"),
    "ja": ("過去のバージョン", "バージョン", "公開日", "ダウンロード", "最新版",
           "旧版のインストーラは GitHub からダウンロードできます。バージョン番号を選ぶとリリースノートが開きます。"),
    "ko": ("이전 버전 다운로드", "버전", "출시일", "다운로드", "최신",
           "이전 버전 설치 파일은 GitHub에서 제공합니다. 버전 번호를 선택하면 릴리스 노트를 볼 수 있습니다."),
    "de": ("Frühere Versionen", "Version", "Veröffentlicht", "Download", "Aktuell",
           "Ältere Installationsdateien liegen auf GitHub. Ein Klick auf die Versionsnummer öffnet die Versionshinweise."),
    "fr": ("Anciennes versions", "Version", "Date de sortie", "Télécharger", "Dernière",
           "Les anciennes versions sont hébergées sur GitHub. Cliquez sur un numéro de version pour lire les notes de version."),
    "es": ("Versiones anteriores", "Versión", "Fecha", "Descargar", "Última",
           "GitHub aloja los instaladores anteriores. Selecciona un número de versión para leer sus notas."),
}

# Recent notes missing from the six locale packs. Dates come from the same
# snapshot as the installer links. Existing translated entries take priority.
RECENT = {
    "zh-hant": {
        "1.3.0": [
            "全工作台 24 款膠片與風格濾鏡升級（人像 / 膠片 / 復古 / 電影 / 黑白五大分類，免費版由 2 款擴充至 8 款），新增 GPU 即時「黑柔（Black Mist）」與「暗角」光学濾鏡；照片工作台與拼貼工作台（整頁與單張獨立濾鏡）全面打通。",
            "拼貼工作台新增自訂畫布像素尺寸（300–12,000 px、一鍵互換寬高、A4/A3/跨頁 2:1/橫幅預設與套用至全部頁面），並內建可縮放「大縮圖選片器」（100–280 pt 縮圖滑桿、空白鍵預覽與已入盒標記）。",
            "拼貼自由畫布體驗全面打磨：新增照片「亮度」調整（-100%～+100%）、按住 Option 拖曳/點擊快速複製、重構即時預覽吸管取色模組（支援系統取色盤即時連動與單步復原）。",
            "拼貼局部排版與整頁重排升級為依最新拖曳後的視覺順序排佈（插隊至前排、非整除張數切換 3×2/2×3 皆不跳序），新增兩圖一鍵「⇄ 互換位置」；修正介面膠囊垂直置中並為所有省略按鈕加上完整標題懸停提示。",
        ],
        "1.2.2": [
            "拼貼工作台多頁排版升級：參考線預設「所有頁面共用」（任一頁拖拉、移動、刪除或復原，全畫冊同步對齊；可在右側「尺規與輔助線」隨時切回單頁）。",
            "照片盒支援跨頁「已使用」標記與一鍵「只看未用」過濾，避免多頁畫冊誤放重複照片；同尺寸頁面切換時自動保持目前的畫布縮放倍率與捲動位置。",
            "Pro 工作台星級膠囊（★1–★5）支援多選疊加（如同時選出 1★+2★ 匯出），下拉選單新增「★★ / ★★★ / ★★★★ 及以下（含星級）」並同步高亮對應膠囊；新增彩色圓點顏色標籤多選篩選。",
            "全域新增「按星級排序」（高星在前）；單圖看圖器「只看星級」同步補齊「≤ N★（含星級）」「僅 ★N」與「未評分」。",
        ],
        "1.2.1": [
            "拼貼工作台新增字體懸停即時預覽、可拖曳數值調參與快捷字號/行距選單、形狀獨立填充透明度；支援側欄多選/複製/刪除頁面與跨頁原位貼上零錯位。",
            "自由拼貼新增可開關像素尺規與可拖曳參考線（⌘R）及獨立「拖曳磁吸對齊」開關；⌘W 支援在設定中選擇直接關窗常駐背景，常駐每 24 小時自動檢查更新。",
        ],
        "1.2.0": [
            "拼貼工作台新增 8 種向量形狀工具與「空心細線框」，拖入照片即可裁切為拱門、圓形等異形相框；升級海報文字樣式與 4 套字組範本，存為範本全面保留形狀與文字。",
        ],
        "1.1.1": [
            "在看圖視窗和工作台按 ⇧⌘E 開啟「匯出到資料夾」，預設只處理目前照片或選取的多張照片。要整批匯出，可在「輸出範圍」選擇「目前篩選結果」或「整個檔案夾」。",
            "在大圖或底部縮圖上按右鍵，可將原檔拷貝或移動到最近使用的 5 個目的地。原檔保留畫質和檔名，遇到同名檔案會自動加上編號。轉換格式或調整畫質可用「匯出為」。",
            "移動多張照片前，會先顯示張數和目的地，確認後才會移動。",
        ],
        "1.1.0": [
            "「打開」視窗的提示會跟隨 App 語言。補齊開始畫面、檔案類型和修圖提示的翻譯。",
            "看圖與工作台的幻燈片提示會自動換行。縮窄工作台時，仍能看清播放間隔和停止快速鍵。",
            "修正由右至左排列時，看圖視窗不斷變寬、打開檔案選擇器時可能閃退的問題。工作台側邊欄按鈕與照片資訊欄也會依方向排列。",
        ],
        "1.0.100": [
            "多頁拼貼可統一寬度或高度，橫直頁各自保持比例。輸出 PNG 可保留所有背景、全部透明，或自動只移除預設白底，保留範本背景。",
            "以同名相片取代原檔後，重開拼貼視窗即可更新預覽與輸出。取消、儲存失敗或自訂尺寸不會改變拷貝和拖移的解析度。關閉視窗或記憶體不足時會釋放預覽快取。",
        ],
        "1.0.95": [
            "看圖視窗底部的縮圖會顯示星級，評分、清除及復原時同步更新。",
            "照片盒支援滾輪與左右方向鍵。網格的內外間距可連動調整，按兩下數值即可輸入。長圖可逐張調整大小，按兩下照片可縮放或平移構圖。",
            "自由畫布加入圖層鎖定、移至最上層或最下層、邊緣吸附及一鍵填滿畫布並置底。可在側欄即時編輯文字並使用本機字體。",
            "新增 14 款底圖，包含 6 款喜慶紋理。可取消底圖或從底圖庫移除圖片與資料夾，保留原始檔案。",
            "輸出箱會在重啟後保留成品，不再自動移除第 40 張以前的作品。更新時會嘗試找回舊快取中可讀取的圖片。請保留原始素材以便編輯群組。",
        ],
        "1.0.94": [
            "新增「最近在拼」。拼貼會自動儲存在此 Mac 上。從開始頁或「檔案 › 最近在拼」按一下縮圖旁的「繼續編輯」，即可接著調整照片、文字、版面、底圖與裁切。",
            "按一下「…」即可重新命名、複製或刪除草稿。刪除草稿會保留原始照片與已輸出的圖片。",
            "若程式意外結束，下次開啟時按一下「復原」即可回到上次自動儲存的進度。請保留原始照片與底圖，並接回存放素材的外接磁碟。",
        ],
        "1.0.93": [
            "修正第一次開啟背景圖庫時可能閃退的問題。匯入多張背景圖後可翻頁瀏覽。",
            "在工作台選好照片即可開啟拼貼。RAW 預覽會在背景載入。可捲動瀏覽長圖，照片盒也支援連續與不連續多選。",
            "在自由拼貼畫布（Pro）按住 Option 拖曳控點，即可從中心等比例縮放照片或群組。按住 Shift 或 Ctrl 可自由拉伸。也能整批調整比例、重設裁切及加入可編輯文字。",
            "拷貝網頁圖片後，按 ⌘V 或 Ctrl+V 貼上。輸出時能快速切換到來源資料夾、同層資料夾、子資料夾或上次輸出的位置。",
        ],
        "1.0.92": [
            "從「工具」開啟「拼貼工作室」，用範本排版，或將多張照片橫向、直向拼成長圖。長邊超過 24,000 像素時會等比例縮小。",
            "在自由拼貼畫布（Pro）上，框選幾張照片就能套用四格、六格或九格版面，保留背景與其他照片的位置。按兩下群組即可更換單張照片，也能儲存群組供下次使用。",
            "縮圖的 RAW / R+J 標記移至左上角，預設關閉，避免遮住星等。",
        ],
        "1.0.91": ["按 ⌘P 會立即顯示準備進度，並在背景同時載入列印預覽。列印及儲存 PDF 仍使用高解析度。"],
        "1.0.90": [
            "支援 macOS 12 Monterey。按 ⌘P 可列印單張照片或將多張照片排在同一頁，也能儲存為 PDF。",
            "按 ⌘I 開啟「專業 EXIF 與器材資訊」，搜尋相機與鏡頭資料，並將常用欄位釘選到側邊欄。Pro 版可離線製作含 SHA-256 摘要的原創證明。",
        ],
        "1.0.89": ["Finder 圖像與格式標記擴充至 18 種格式，並修正部分音訊預設檔被誤判為 RAW 的問題。"],
        "1.0.88": ["可在設定中啟用彩色格式標記，並調整顯示位置。Finder 也會依照片格式顯示不同的檔案圖像。"],
    },
    "ja": {
        "1.3.0": [
            "24種のフィルム＆スタイルフィルタへ大幅拡充（ポートレート／フィルム／レトロ／シネマ／モノクロの5分類、無料版も2種→8種に拡大）。GPU処理の「ブラックミスト」と「周辺減光」を新設し、ビューア・写真ワークベンチ・コラージュ（ページ全体＆写真個別）で統一利用できます。",
            "コラージュにカスタム画布ピクセルサイズ（300–12,000 px・縦横入替・A4/A3/見開き 2:1/バナー・全ページ適用）と、100–280 pt で拡大できる大サムネイル写真ピッカー（スペースプレビュー・配置済みバッジ付き）を追加しました。",
            "コラージュ自由配置に写真の「明るさ」スライダー（-100%〜+100%）、Option ドラッグ／クリック複製、リアルタイム連動＆スポイト対応の新カラーモジュールを搭載しました。",
            "局部グリッド切替（3×2 ↔ 2×3 など）と全体再配置をドラッグ後の最新視覚順で整列するよう刷新し、2枚選択時のワンクリック「位置を入れ替え」を追加。UIバッジの中央揃えと省略ボタンのツールチップ表示も改善しました。",
        ],
        "1.2.2": [
            "コラージュの複数ページ編集を強化：ガイドラインが初期設定で「全ページ共有」になり、どのページで追加・移動・削除・取り消ししても全ページに同期します（右側パネルで単一ページ切替可）。",
            "写真ボックスの使用済みバッジが全ページ横断になり、「未使用のみ」フィルタを追加して重複配置を防止。同サイズページ間の移動では現在のズーム倍率と表示位置を維持します。",
            "Pro ワークベンチの星評価チップ（★1〜★5）が複数選択に対応し、メニューに「★★〜★★★★以下（評価済み）」を追加。カラータグの複数選択フィルタも新設しました。",
            "ビューアとワークベンチ双方に「星評価順ソート」を追加し、単体ビューアの星絞り込みにも「N★以下（評価済み）」「N★のみ」「未評価」を揃えました。",
        ],
        "1.2.1": [
            "コラージュにフォントのホバープレビュー、ドラッグ数値調整、図形の塗り透明度、複数ページ選択/複製/削除、ページ間同位置ペーストを追加。",
            "フリー配置に切替可能なピクセル定規・ガイド（⌘R）とマグネット吸着スイッチを追加。⌘W の動作設定と 24 時間常駐自動更新チェックにも対応しました。",
        ],
        "1.2.0": [
            "コラージュに 8 種類のベクター図形ツールと細線フレームを追加（写真をドラッグしてアーチや円形にトリミング可能）。ポスター文字機能と 4 種のテンプレートプリセットも刷新しました。",
        ],
        "1.1.1": [
            "ビューアとワークベンチの「フォルダに書き出す」（⇧⌘E）では、現在の写真、または複数選択した写真が初期設定の対象になります。「書き出す範囲」で「現在の絞り込み結果」や「フォルダ全体」も選べます。",
            "写真や下部のサムネイルを右クリックすると、最近使った 5 つの保存先に元のファイルをコピーまたは移動できます。画質とファイル名はそのままで、同名のファイルがある場合だけ番号が付きます。形式や画質を変えるには「書き出し」を使います。",
            "複数の写真を移動する前に、枚数と移動先を確認できます。",
        ],
        "1.1.0": [
            "「開く」ダイアログで写真やフォルダを選ぶ際の案内が、アプリの言語で表示されるようになりました。開始画面、ファイルの種類、レタッチの翻訳も補いました。",
            "スライドショーの案内が表示幅に合わせて折り返され、狭いワークスペースでも再生間隔と停止キーを確認できます。",
            "右から左に表示する言語で、ウインドウが広がり続けたり、ファイル選択時にアプリが終了したりする問題を修正しました。",
        ],
        "1.0.100": [
            "複数ページを同じ幅または高さで書き出せます。縦横比はページごとに維持されます。PNG の背景はすべて保持、すべて透明、または初期設定の白だけを透明にする自動処理から選べます。",
            "同名の写真に差し替えた後はウインドウを開き直すとプレビューと書き出しに反映されます。キャンセル、保存失敗、サイズ指定ではコピーやドラッグの倍率は変わりません。ウインドウを閉じたときやメモリ不足時にプレビューを解放します。",
        ],
        "1.0.95": [
            "ビューア下部のサムネイルに星の評価が表示され、変更や取り消しも反映されます。",
            "写真ボックスではホイールと左右キーで写真を移動できます。グリッドの余白と間隔を連動させ、数値をダブルクリックして直接入力できます。長い画像では写真ごとにサイズや構図を調整できます。",
            "自由配置でレイヤーのロックや重なり順の変更、端への吸着、写真をキャンバスいっぱいに広げて最背面に移す操作に対応しました。サイドバーからMacのフォントで文字を編集できます。",
            "福や双喜などお祝い用の6種類を含む14種類の背景を追加。元のファイルを残したまま、背景の解除やライブラリからの削除ができます。",
            "出力ボックスの作品は再起動後も残り、40枚を超えても自動で削除されません。更新時に旧キャッシュから読み取れる画像を復元します。グループの再編集には元の写真が必要です。",
        ],
        "1.0.94": [
            "コラージュはこのMacに自動保存されます。スタート画面または「ファイル › 最近のコラージュ」から、写真、文字、レイアウト、背景、トリミングを引き続き編集できます。",
            "「…」から下書きの名前変更、複製、削除ができます。削除しても元の写真や書き出した画像は残ります。",
            "アプリが予期せず終了した場合は、次回起動時に「復元」をクリックすると最後の自動保存から再開できます。元の写真と背景は移動せず、必要な外付けドライブを接続してください。",
        ],
        "1.0.93": [
            "初めて背景ライブラリを開いたときにアプリが終了することがある問題を修正しました。読み込んだ背景をページごとに閲覧できます。",
            "ワークベンチで選んだ写真だけをコラージュで開けます。RAW プレビューはバックグラウンドで読み込まれます。長い画像のスクロールと写真ボックスでの複数選択にも対応しました。",
            "自由配置（Pro）では、Option を押しながらハンドルをドラッグすると、写真やグループを中心から縦横比を保って拡大・縮小できます。Shift または Ctrl で自由に変形でき、文字も追加できます。",
            "ウェブでコピーした画像を ⌘V または Ctrl+V で貼り付けられます。書き出し時は元のフォルダ、同じ階層のフォルダ、サブフォルダ、前回の保存先に移動できます。",
        ],
        "1.0.92": [
            "「ツール」から「コラージュスタジオ」を開き、テンプレートに写真を配置したり、縦や横に連結したりできます。長辺が 24,000 px を超える場合は縦横比を保って縮小します。",
            "フリーキャンバス（Pro）では、選択した写真だけを 4・6・9 枚のグリッドに配置できます。背景やほかの写真の位置は変わりません。グループをダブルクリックして写真を差し替えたり、保存したグループを再利用したりできます。",
            "サムネイルの RAW / R+J バッジを星評価と重ならない左上に移動し、初期設定では非表示にしました。",
        ],
        "1.0.91": ["⌘P を押すとすぐに準備中の表示が出ます。プレビューはバックグラウンドで並列に読み込み、印刷と PDF 保存は高解像度のまま行えます。"],
        "1.0.90": [
            "macOS 12 Monterey に対応しました。⌘P で写真を 1 枚ずつ、または 1 ページに複数枚まとめて印刷し、PDF にも保存できます。",
            "「プロ EXIF と機材情報」（⌘I）でカメラやレンズの項目を検索し、よく見る情報をサイドバーに固定できます。Pro では SHA-256 ハッシュを含むオリジナル写真の証明書をオフラインで作成できます。",
        ],
        "1.0.89": ["Finder のアイコンとバッジが 18 形式に対応しました。一部のオーディオプリセットを RAW と誤認識する問題も修正しました。"],
        "1.0.88": ["設定で形式別のカラーバッジを有効にし、位置を変更できます。Finder にも形式別のアイコンを追加しました。"],
    },
    "ko": {
        "1.3.0": [
            "24종 필름·스타일 필터로 대폭 확장(인물·필름·레트로·시네마·흑백 5개 분류, 무료 필터 2종→8종 확대) 및 GPU '블랙 미스트'·'비네트' 광학 필터 추가. 뷰어, 사진 작업대, 콜라주(전체 페이지 및 사진별 개별 필터) 어디서나 실시간 적용됩니다.",
            "콜라주에 사용자 지정 캔버스 픽셀 크기(300–12,000 px, 가로·세로 전환, A4/A3/펼침면 2:1/배너 프리셋, 전체 페이지 적용)와 100–280 pt 확대 가능한 큰 썸네일 사진 선택기를 추가했습니다.",
            "콜라주 자유 배치에 사진 '밝기' 슬라이더(-100%~+100%), Option 드래그/클릭 복제, 실시간 미리보기 및 스포이드를 지원하는 새 색상 모듈을 도입했습니다.",
            "부분 그리드 전환(3×2 ↔ 2×3 등)과 전체 재배치가 최신 드래그 시각 순서를 그대로 유지하도록 개선하고, 2장 선택 시 원클릭 위치 바꾸기와 말줄임 버튼 자동 툴팁을 추가했습니다.",
        ],
        "1.2.2": [
            "콜라주 다중 페이지 편집 강화: 안내선이 기본으로 '모든 페이지 공유'로 동작해 어느 페이지에서 추가·이동·삭제·실행 취소해도 전체 페이지에 동기화됩니다(오른쪽 패널에서 개별 페이지 전환 가능).",
            "사진 상자의 '사용됨' 배지가 모든 페이지를 기준으로 표시되며 '미사용만' 필터를 추가해 중복 배치를 방지합니다. 같은 크기의 페이지 전환 시 현재 캔버스 확대 배율과 위치를 유지합니다.",
            "Pro 작업대 별점 칩(★1–★5) 다중 선택과 '★★~★★★★ 이하(별점 포함)' 필터, 색상 태그 다중 선택 필터를 추가했습니다.",
            "뷰어와 작업대 모두에 '별점순 정렬'을 추가하고, 기본 뷰어의 별점 필터에도 '이하(별점 포함)', '★N만', '미평가'를 지원합니다.",
        ],
        "1.2.1": [
            "콜라주 글꼴 호버 실시간 미리보기, 드래그 수치 조절, 도형 채우기 투명도, 다중 페이지 선택/복사/삭제, 페이지 간 제자리 붙여넣기를 추가했습니다.",
            "자유 배치에 픽셀 눈금자·안내선(⌘R) 및 자석 스냅 스위치를 추가하고, ⌘W 창 닫기 설정과 24시간 자동 업데이트 확인을 지원합니다.",
        ],
        "1.2.0": [
            "콜라주에 8종 벡터 도형 및 빈 테두리 프레임(사진 드래그로 아치·원형 등 모양 자르기)과 포스터 텍스트 스타일 및 4종 프리셋을 추가했습니다.",
        ],
        "1.1.1": [
            "뷰어와 작업대에서 ‘폴더로 내보내기’(⇧⌘E)를 열면 현재 사진 한 장 또는 선택한 여러 장이 기본으로 지정됩니다. 한꺼번에 내보내려면 ‘내보내기 범위’에서 ‘현재 필터 결과’ 또는 ‘전체 폴더’를 선택하세요.",
            "큰 사진이나 하단 썸네일을 오른쪽 클릭하면 최근 사용한 대상 폴더 5개 중 하나로 원본을 복사하거나 이동할 수 있습니다. 원래 화질과 파일 이름을 유지하며, 이름이 겹칠 때만 번호를 붙입니다. 형식이나 화질을 바꾸려면 ‘다른 이름으로 내보내기’를 사용하세요.",
            "사진 여러 장을 이동하기 전에 사진 수와 대상 폴더를 확인할 수 있습니다.",
        ],
        "1.1.0": [
            "이제 ‘열기’ 창에서 사진이나 폴더를 선택하라는 안내가 앱 언어로 표시됩니다. 한국어로 설정해도 중국어가 나오던 문제를 해결했습니다.",
            "슬라이드 쇼 안내가 창 너비에 맞춰 줄 바꿈됩니다. 작업 영역을 좁혀도 사진당 표시 시간과 중지 단축키를 확인할 수 있습니다.",
            "시작 화면, 파일 유형, 사진 보정 안내의 번역을 보완했습니다. 오른쪽에서 왼쪽으로 읽는 언어에서 창이 계속 넓어지거나 파일을 열 때 앱이 종료되던 문제도 해결했습니다.",
        ],
        "1.0.100": [
            "여러 페이지를 같은 너비나 높이로 내보내도 각 페이지의 비율이 유지됩니다. PNG 배경은 모두 유지하거나 모두 투명하게 만들 수 있습니다. 자동 모드에서는 기본 흰색만 제거합니다.",
            "같은 이름의 사진으로 교체한 후 창을 다시 열면 미리보기와 내보내기에 반영됩니다. 취소, 저장 실패 또는 사용자 지정 크기는 복사와 드래그 배율에 영향을 주지 않습니다. 창을 닫거나 메모리가 부족할 때 미리보기 캐시를 비웁니다.",
        ],
        "1.0.95": [
            "기본 뷰어 하단의 썸네일에 별점이 표시됩니다. 별점 변경과 삭제, 실행 취소가 바로 반영됩니다.",
            "사진 상자에서 마우스 휠과 좌우 방향키로 사진을 탐색하세요. 그리드 안팎의 여백을 함께 조절하거나 값을 이중 클릭해 직접 입력할 수 있습니다. 긴 사진에서는 각 사진의 크기와 구도를 따로 조정할 수 있습니다.",
            "자유 캔버스에서 레이어를 잠그거나 순서를 바꾸고, 사진을 캔버스 가장자리에 맞추거나 화면 가득 채워 맨 뒤로 보낼 수 있습니다. 사이드바에서 Mac에 설치된 글꼴로 텍스트를 편집하세요.",
            "복과 쌍희 등 축하 문양 6종을 포함해 배경 14종을 추가했습니다. 원본을 유지하면서 배경을 해제하거나 보관함에서 제거할 수 있습니다.",
            "앱을 다시 열어도 완성된 이미지가 유지됩니다. 40장을 넘어도 자동으로 삭제되지 않으며 업데이트 시 이전 캐시에서 읽을 수 있는 이미지를 복구합니다. 그룹을 편집하려면 원본을 보관하세요.",
        ],
        "1.0.94": [
            "콜라주가 이 Mac에 자동 저장됩니다. 시작 화면이나 파일 › 최근 콜라주에서 사진, 텍스트, 레이아웃, 배경, 자르기 설정을 이어서 편집하세요.",
            "‘…’ 메뉴에서 초안 이름을 바꾸거나 초안을 복제 또는 삭제할 수 있습니다. 삭제해도 원본과 내보낸 이미지는 유지됩니다.",
            "앱이 예기치 않게 종료되면 다음 실행 시 복구를 클릭해 마지막 자동 저장본에서 이어서 작업하세요. 원본과 배경은 원래 위치에 두고 필요한 외장 드라이브를 연결하세요.",
        ],
        "1.0.93": [
            "배경 보관함을 처음 열 때 앱이 종료될 수 있는 문제를 수정했습니다. 가져온 배경을 페이지별로 볼 수 있습니다.",
            "작업대에서 선택한 사진만 콜라주로 열 수 있습니다. RAW 미리 보기는 백그라운드에서 불러옵니다. 긴 이미지를 스크롤하고 사진 상자에서 여러 장을 선택할 수 있습니다.",
            "자유 배치 캔버스(Pro)에서 Option 키를 누른 채 핸들을 드래그하면 사진이나 그룹의 중심과 비율을 유지하며 크기를 조절합니다. Shift 또는 Ctrl 키로 자유롭게 늘릴 수 있으며 편집 가능한 텍스트도 추가할 수 있습니다.",
            "웹에서 복사한 이미지를 ⌘V 또는 Ctrl+V로 붙여넣으세요. 내보낼 때 원본 폴더, 같은 수준의 폴더, 하위 폴더 또는 이전 저장 위치로 바로 이동할 수 있습니다.",
        ],
        "1.0.92": [
            "도구 메뉴에서 콜라주 스튜디오를 열어 템플릿에 사진을 배치하거나 가로 또는 세로로 이어 붙일 수 있습니다. 긴 변이 24,000px을 넘으면 비율을 유지한 채 축소합니다.",
            "자유 배치 캔버스(Pro)에서 선택한 사진만 4칸, 6칸 또는 9칸으로 정렬할 수 있습니다. 배경과 다른 사진은 그대로 유지됩니다. 그룹을 이중 클릭하면 개별 사진을 교체할 수 있고, 그룹을 저장해 다시 쓸 수도 있습니다.",
            "별점을 가리지 않도록 축소판의 RAW / R+J 배지를 왼쪽 위로 옮기고 기본적으로 숨겼습니다.",
        ],
        "1.0.91": ["⌘P를 누르면 준비 상태가 즉시 표시됩니다. 미리보기를 백그라운드에서 동시에 불러오고 인쇄와 PDF 저장 시에는 고해상도를 유지합니다."],
        "1.0.90": [
            "macOS 12 Monterey를 지원합니다. ⌘P로 사진 한 장이나 여러 장을 한 페이지에 인쇄하고 PDF로 저장할 수 있습니다.",
            "프로 EXIF 및 장비 정보(⌘I)에서 카메라와 렌즈 정보를 검색하고 자주 보는 항목을 사이드바에 고정할 수 있습니다. Pro에서는 SHA-256 해시를 포함한 원본 증명서를 오프라인으로 만들 수 있습니다.",
        ],
        "1.0.89": ["Finder 아이콘과 형식 배지가 18가지 형식을 지원합니다. 일부 오디오 프리셋을 RAW로 잘못 인식하던 문제도 해결했습니다."],
        "1.0.88": ["설정에서 파일 형식별 색상 배지를 켜고 위치를 바꿀 수 있습니다. Finder에도 형식별 아이콘을 추가했습니다."],
    },
    "de": {
        "1.3.0": [
            "24 Film- und Stil-Looks in 5 Kategorien (kostenlos von 2 auf 8 erweitert) plus GPU-Filter „Black Mist“ und „Vignette“ – jetzt einheitlich im Bildbetrachter, im Foto-Arbeitsbereich und im Collage-Studio (pro Seite oder Einzelfoto).",
            "Collage-Studio unterstützt nun eigene Pixelmaße (300–12.000 px, Hoch/Quer-Tausch, A4/A3/2:1/Banner-Vorlagen, auf alle Seiten anwenden) sowie eine neue Großvorschau-Fotoauswahl (100–280 pt stufenlos zoombar).",
            "Neue Helligkeitssteuerung (-100 % bis +100 %), schnelles Duplizieren per Option+Klick/Ziehen sowie ein runderneuertes Farbsystem mit Live-Farbrad und nativer Bildschirm-Pipette.",
            "Raster-Schnelllayouts (z. B. 3×2 ↔ 2×3) und Seiten-Neuanordnung behalten jetzt exakt die zuletzt gezogene visuelle Reihenfolge bei; hinzu kommen 1-Klick-Tausch für zwei Fotos und automatische Tooltips für gekürzte Schaltflächen.",
        ],
        "1.2.2": [
            "Mehrseiten-Collagen verbessert: Hilfslinien gelten standardmäßig für alle Seiten (Erstellen, Verschieben, Löschen und Widerrufen synchronisieren sich sofort; im rechten Panel umschaltbar).",
            "Die „Verwendet“-Markierung in der Fotobox prüft jetzt alle Seiten des Projekts, plus neuer „Unbenutzt“-Filter gegen doppelte Fotos; beim Wechsel zwischen gleich großen Seiten bleiben Zoom und Ausschnitt erhalten.",
            "Pro-Arbeitsbereich: ★1–★5-Chips lassen sich mehrfach auswählen (z. B. 1★ + 2★ zusammen exportieren), das Menü ergänzt „★★–★★★★ & weniger (bewertet)“, und Farb-Tags unterstützen jetzt Mehrfachfilterung.",
            "Neu in Bildbetrachter und Arbeitsbereich: Sortierung nach Bewertung sowie vollständige Bewertungsfilter („≤ N★ bewertet“, „Nur ★N“, „Unbewertet“).",
        ],
        "1.2.1": [
            "Collage-Studio erhält Live-Schriftvorschau beim Überfahren, Zieh-Regler für Zahlen, unabhängige Fülltransparenz für Formen, Seiten-Mehrfachauswahl und punktgenaues Einfügen über Seiten hinweg.",
            "Zuschaltbare Pixellineale & Hilfslinien (⌘R) mit Magnet-Schalter; ⌘W-Verhalten in den Einstellungen wählbar und automatische 24-Stunden-Updateprüfung.",
        ],
        "1.2.0": [
            "8 Vektorformen und hohle Rahmen im Collage-Studio (Fotos per Drag-and-drop in Bögen, Kreise u. a. maskieren) sowie erweiterte Poster-Typografie und 4 Text-Vorlagen.",
        ],
        "1.1.1": [
            "„In Ordner exportieren“ (⇧⌘E) übernimmt in der Bildansicht und im Arbeitsbereich standardmäßig das aktuelle Foto oder die ausgewählten Fotos. Unter „Exportumfang“ kannst du auch „Aktuelle Filterergebnisse“ oder „Gesamter Ordner“ wählen.",
            "Klicke mit der rechten Maustaste auf ein Foto oder eine Miniatur im Filmstreifen, um die Originale in einen der fünf zuletzt verwendeten Zielordner zu kopieren oder zu verschieben. Bildqualität und Dateinamen bleiben erhalten. Bei Namenskonflikten fügt Flipic eine Nummer hinzu. Format und Qualität änderst du über „Exportieren unter“.",
            "Bevor Flipic mehrere Fotos verschiebt, zeigt es die Anzahl und den Zielordner an und bittet um Bestätigung.",
        ],
        "1.1.0": [
            "Der Hinweis zur Auswahl eines Fotos oder Ordners im Dialog „Öffnen“ erscheint jetzt in der App-Sprache. Übersetzungen für den Startbildschirm, Dateitypen und die Retusche wurden ergänzt.",
            "Die Hinweise zur Diashow passen sich der verfügbaren Breite an. Auch in schmalen Spalten bleiben Anzeigedauer und Tastenkürzel zum Stoppen lesbar.",
            "Bei Sprachen mit Schreibrichtung von rechts nach links verbreitert sich das Fenster nicht mehr von selbst. Ein Absturz beim Öffnen der Dateiauswahl wurde behoben.",
        ],
        "1.0.100": [
            "Mehrere Seiten lassen sich mit gleicher Breite oder Höhe im jeweiligen Seitenverhältnis exportieren. PNG kann alle Hintergründe beibehalten oder entfernen. Automatisch wird nur das voreingestellte Weiß transparent.",
            "Nach dem Ersetzen gleichnamiger Fotos aktualisiert das erneute Öffnen des Fensters Vorschau und Export. Abbruch, Speicherfehler und eigene Maße lassen den Kopier- und Ziehfaktor unverändert. Beim Schließen und bei knappem Speicher werden Vorschaubilder freigegeben.",
        ],
        "1.0.95": [
            "Die Miniaturen im Bildbetrachter zeigen jetzt Sterne an. Änderungen und rückgängig gemachte Bewertungen sind sofort sichtbar.",
            "Mit Mausrad und Pfeiltasten durch die Fotos blättern, Rasterabstände und Ränder koppeln und Werte per Doppelklick eingeben. Im Bildstreifen lassen sich Größe und Ausschnitt pro Foto anpassen.",
            "Auf der freien Leinwand lassen sich Ebenen sperren und neu anordnen. Fotos rasten an den Rändern ein und können die Leinwand im Hintergrund ausfüllen. Text und lokale Schriften lassen sich direkt in der Seitenleiste bearbeiten.",
            "14 neue Hintergründe, darunter sechs festliche Muster. Beim Entfernen aus der Bibliothek bleiben die Originaldateien erhalten.",
            "Gespeicherte Ergebnisse bleiben nach dem Neustart und über 40 Bilder hinaus erhalten. Beim Update werden lesbare Bilder aus dem alten Cache übernommen. Zum Bearbeiten von Gruppen werden die Originale benötigt.",
        ],
        "1.0.94": [
            "Collagen werden automatisch auf diesem Mac gesichert. Über den Startbildschirm oder „Ablage › Letzte Collagen“ kannst du Fotos, Text, Layout, Hintergrund und Bildausschnitte weiterbearbeiten.",
            "Über „…“ kannst du Entwürfe umbenennen, duplizieren oder löschen. Originale und exportierte Bilder bleiben beim Löschen erhalten.",
            "Nach einem unerwarteten Ende der App öffnet „Wiederherstellen“ beim nächsten Start den letzten automatisch gesicherten Stand. Lass Fotos und Hintergründe am ursprünglichen Ort und verbinde bei Bedarf das externe Laufwerk.",
        ],
        "1.0.93": [
            "Ein Absturz beim ersten Öffnen der Hintergrundbibliothek wurde behoben. Importierte Hintergründe lassen sich jetzt seitenweise durchblättern.",
            "Öffne ausgewählte Fotos aus dem Arbeitsbereich als Collage. RAW-Vorschauen laden im Hintergrund. Du kannst durch lange Bildstreifen scrollen und mehrere Fotos in der Fotobox auswählen.",
            "Auf der freien Arbeitsfläche (Pro) skalierst du Fotos oder Gruppen mit gedrückter Wahltaste von der Mitte aus. Ziehe mit Umschalt oder Strg, um den Rahmen frei zu strecken. Auch bearbeitbarer Text ist möglich.",
            "Füge kopierte Webbilder mit ⌘V oder Strg+V ein. Beim Export kannst du direkt zum Quellordner, zu Ordnern derselben Ebene, zu Unterordnern oder zum letzten Speicherort wechseln.",
        ],
        "1.0.92": [
            "Im Collage-Studio unter „Werkzeuge“ lassen sich Fotos in Vorlagen anordnen oder horizontal und vertikal verbinden. Bei mehr als 24.000 Pixeln an der langen Seite wird das Bild proportional verkleinert.",
            "Auf der freien Arbeitsfläche (Pro) lassen sich nur die ausgewählten Bilder in einem Raster mit 4, 6 oder 9 Feldern anordnen. Hintergrund und übrige Fotos bleiben an ihrem Platz. Per Doppelklick auf die Gruppe lassen sich einzelne Bilder ersetzen. Gruppen können zur Wiederverwendung gespeichert werden.",
            "Die RAW- und R+J-Symbole auf Miniaturen stehen jetzt oben links und sind standardmäßig ausgeblendet. So bleiben die Bewertungssterne frei.",
        ],
        "1.0.91": ["⌘P zeigt sofort an, dass der Druck vorbereitet wird. Die Vorschau lädt parallel im Hintergrund. Druck und PDF-Export bleiben hochauflösend."],
        "1.0.90": [
            "Flipic Lens unterstützt macOS 12 Monterey. Mit ⌘P lassen sich einzelne Fotos oder mehrere Bilder pro Seite drucken und als PDF sichern.",
            "In „Pro-EXIF & Ausrüstung“ (⌘I) können Sie Kamera- und Objektivdaten durchsuchen und Felder an die Seitenleiste anheften. Mit Pro lässt sich offline ein Urheberschaftsnachweis mit SHA-256-Prüfsumme erstellen.",
        ],
        "1.0.89": ["Finder-Symbole und Formatkennzeichnungen decken jetzt 18 Formate ab. Einige Audiopresets wurden fälschlich als RAW-Dateien erkannt. Dieser Fehler ist behoben."],
        "1.0.88": ["Farbige Formatkennzeichnungen können in den Einstellungen aktiviert und positioniert werden. Auch der Finder erhält formatspezifische Dateisymbole."],
    },
    "fr": {
        "1.3.0": [
            "24 filtres film et styles en 5 catégories (8 gratuits au lieu de 2) avec effets GPU « Black Mist » et « Vignettage », désormais disponibles partout : visionneuse, Atelier photo et Studio Collage (page entière ou photo individuelle).",
            "Studio Collage ajoute les dimensions personnalisées en pixels (300–12 000 px, inversion L/H, formats A4/A3/2:1/bannière, appliquer à toutes les pages) et un sélecteur de photos à grandes vignettes réglables (100–280 pt).",
            "Nouveau curseur de luminosité (-100 % à +100 %), duplication rapide par Option + clic/glisser et module couleur refondu avec synchronisation en direct et pipette native.",
            "Les grilles rapides (3×2 ↔ 2×3, etc.) et la réorganisation de page conservent désormais l’ordre visuel exact après vos déplacements ; ajout de l’échange en un clic de deux photos et d’infobulles automatiques sur les boutons tronqués.",
        ],
        "1.2.2": [
            "Collages multipages : les repères sont désormais partagés sur toutes les pages par défaut (ajout, déplacement, suppression et annulation synchronisés ; option désactivable dans l’inspecteur).",
            "La boîte à photos suit les images utilisées sur l’ensemble des pages avec un nouveau filtre « Non utilisées » pour éviter les doublons ; le zoom et la position du canevas sont conservés entre pages de même format.",
            "Atelier Pro : sélection multiple des pastilles ★1–★5, ajout de « ★★–★★★★ et moins (notées) » et nouveaux filtres multi-sélection par étiquettes de couleur.",
            "Tri global par note dans la visionneuse et l’Atelier, plus filtres complets dans la visionneuse (« ≤ N★ notées », « Uniquement ★N », « Non notées »).",
        ],
        "1.2.1": [
            "Aperçu des polices au survol, glissement numérique, opacité de remplissage des formes, sélection/copie/suppression multipages et collage sur place entre pages dans Studio Collage.",
            "Règles et repères déplaçables (⌘R) avec aimantation réglable ; choix du comportement de ⌘W dans les réglages et vérification automatique des mises à jour toutes les 24 h.",
        ],
        "1.2.0": [
            "8 outils de formes vectorielles et cadres fins dans Studio Collage (glissez une photo pour la masquer en arche, cercle, etc.) plus typographie d’affiche et 4 préréglages de texte.",
        ],
        "1.1.1": [
            "Dans la visionneuse et l’Atelier, « Exporter vers un dossier » (⇧⌘E) cible par défaut la photo affichée ou les photos sélectionnées. Sous « Photos à exporter », vous pouvez aussi choisir « Résultats du filtre actuel » ou « Dossier entier ».",
            "Un clic droit sur la photo ou une vignette du bandeau permet de copier ou de déplacer les originaux vers l’un des cinq derniers dossiers de destination. La qualité et les noms sont conservés. Flipic ajoute un numéro en cas de doublon. Pour modifier le format ou la qualité, utilisez « Exporter sous ».",
            "Avant de déplacer plusieurs photos, Flipic affiche leur nombre et le dossier de destination pour confirmation.",
        ],
        "1.1.0": [
            "La fenêtre « Ouvrir » indique désormais comment choisir une photo ou un dossier dans la langue de l’app. Les traductions de l’écran d’accueil, des types de fichiers et des outils de retouche ont été complétées.",
            "Les indications du diaporama passent à la ligne selon la largeur disponible. La durée par photo et le raccourci pour arrêter la lecture restent lisibles dans une colonne étroite.",
            "Dans les langues qui se lisent de droite à gauche, la fenêtre ne s’élargit plus toute seule. Un plantage à l’ouverture du sélecteur de fichiers a également été corrigé.",
        ],
        "1.0.100": [
            "Exportez plusieurs pages à largeur ou hauteur identique en conservant leurs proportions. Pour les PNG, gardez tous les fonds ou rendez-les transparents. Le mode automatique retire uniquement le blanc par défaut.",
            "Rouvrez la fenêtre pour actualiser l’aperçu et l’export après le remplacement d’une photo de même nom. Une annulation, un échec ou des dimensions personnalisées préservent l’échelle de copie et de glisser-déposer. Les aperçus sont libérés à la fermeture ou si la mémoire vient à manquer.",
        ],
        "1.0.95": [
            "Les vignettes de la visionneuse affichent les notes par étoiles et reflètent les modifications et annulations.",
            "Parcourez les photos avec la molette ou les flèches. Liez les marges et les espacements de la grille et double-cliquez sur une valeur pour la saisir. Dans une bande, réglez la taille et le cadrage de chaque photo.",
            "Sur la toile libre, verrouillez les calques, modifiez leur ordre ou alignez les photos sur les bords. Une photo peut remplir la toile à l’arrière-plan. Modifiez le texte en direct avec les polices du Mac dans la barre latérale.",
            "14 nouveaux fonds, dont six motifs de fête. Retirez un fond ou des éléments de la bibliothèque sans supprimer les originaux.",
            "Les créations enregistrées restent sur le Mac après redémarrage, même au-delà de 40 images. La mise à jour récupère les images encore lisibles dans l’ancien cache. Conservez les originaux pour modifier les groupes.",
        ],
        "1.0.94": [
            "Vos collages sont enregistrés automatiquement sur ce Mac. Depuis l’écran d’accueil ou Fichier › Collages récents, continuez à modifier les photos, le texte, la mise en page, le fond et les recadrages.",
            "Le menu « … » permet de renommer, de dupliquer ou de supprimer un brouillon. La suppression conserve les originaux et les images exportées.",
            "Si l’application se ferme inopinément, cliquez sur Récupérer au prochain lancement pour reprendre la dernière sauvegarde automatique. Gardez les photos et les fonds à leur emplacement d’origine et reconnectez le disque externe si nécessaire.",
        ],
        "1.0.93": [
            "Correction d’un plantage à la première ouverture de la bibliothèque d’arrière-plans. Les fonds importés se parcourent désormais page par page.",
            "Ouvrez en collage les photos sélectionnées dans l’espace de travail. Les aperçus RAW se chargent en arrière-plan. Faites défiler les longues bandes et sélectionnez plusieurs photos dans la boîte à photos.",
            "Sur le canevas libre (Pro), faites glisser une poignée avec Option pour redimensionner une photo ou un groupe à partir du centre. Maintenez Maj ou Ctrl pour étirer librement. Vous pouvez aussi ajouter du texte modifiable.",
            "Collez une image copiée sur le Web avec ⌘V ou Ctrl+V. À l’exportation, accédez directement au dossier source, aux dossiers de même niveau, aux sous-dossiers ou au dernier dossier utilisé.",
        ],
        "1.0.92": [
            "Dans le menu Outils, ouvrez Studio Collage pour disposer vos photos dans une grille ou les assembler en bande verticale ou horizontale. Au-delà de 24 000 pixels sur le grand côté, les proportions sont conservées lors de la réduction.",
            "Sur le canevas libre (Pro), appliquez une grille de 4, 6 ou 9 cases aux seules photos sélectionnées. Le fond et les autres images restent en place. Double-cliquez sur un groupe pour remplacer une photo, ou enregistrez le groupe pour le réutiliser.",
            "Les badges RAW et R+J des vignettes passent en haut à gauche pour dégager les étoiles de notation. Ils sont masqués par défaut.",
        ],
        "1.0.91": ["Dès que vous appuyez sur ⌘P, un message indique que l’impression se prépare. Les aperçus se chargent en parallèle et l’impression et les PDF conservent leur haute résolution."],
        "1.0.90": [
            "Flipic Lens prend en charge macOS 12 Monterey. Avec ⌘P, imprimez une ou plusieurs photos par page ou enregistrez un PDF.",
            "Dans « EXIF Pro et matériel » (⌘I), recherchez les données du boîtier et de l’objectif et épinglez les champs utiles dans la barre latérale. La version Pro permet de créer hors ligne un justificatif d’originalité avec une empreinte SHA-256.",
        ],
        "1.0.89": ["Les icônes du Finder et les badges couvrent 18 formats. Certains préréglages audio ne sont plus identifiés à tort comme des fichiers RAW."],
        "1.0.88": ["Les réglages permettent d’activer et de positionner les badges de couleur par format. Le Finder affiche aussi des icônes propres à chaque format."],
    },
    "es": {
        "1.3.0": [
            "24 estilos y filtros de película en 5 categorías (8 gratuitos en lugar de 2) más filtros ópticos GPU «Black Mist» y «Viñeta», ahora disponibles en el visor, la Mesa de trabajo y el Estudio de collage (por página o foto individual).",
            "Estudio de collage añade lienzo en píxeles personalizado (300–12 000 px, intercambio ancho/alto, A4/A3/2:1/banner y aplicar a todas las páginas) junto a un nuevo selector con miniaturas grandes ampliables (100–280 pt).",
            "Nuevo control de brillo (-100 % a +100 %), duplicado rápido con Option + clic/arrastre y módulo de color rediseñado con vista previa en vivo y cuentagotas nativo.",
            "Las cuadrículas rápidas (3×2 ↔ 2×3, etc.) y la redistribución de página respetan ahora el último orden visual arrastrado; se añade intercambio de dos fotos en un clic y descripciones emergentes automáticas en botones truncados.",
        ],
        "1.2.2": [
            "Collages multipágina mejorados: las guías se comparten por defecto en todas las páginas (crear, mover, borrar o deshacer se sincroniza al instante; ajustable en el panel derecho).",
            "La bandeja marca las fotos usadas en cualquier página del proyecto y añade el filtro «Sin usar» para evitar duplicados; al cambiar entre páginas del mismo tamaño se conserva el zoom actual.",
            "Mesa de trabajo Pro: selección múltiple en los botones ★1–★5, nuevas opciones «★★–★★★★ o menos (valoradas)» y filtros combinables por etiquetas de color.",
            "Nuevo orden por «Valoración» en el visor y la Mesa de trabajo, junto con filtros completos en el visor («≤ N★ valoradas», «Solo ★N» y «Sin valorar»).",
        ],
        "1.2.1": [
            "Vista previa de fuentes al pasar el cursor, ajuste numérico por arrastre, opacidad de relleno en formas, selección/copia/borrado multipágina y pegado exacto entre páginas.",
            "Reglas y guías arrastrables (⌘R) con ajuste magnético independiente; comportamiento de ⌘W configurable en Ajustes y comprobación automática de actualizaciones cada 24 h.",
        ],
        "1.2.0": [
            "8 herramientas de formas vectoriales y marcos finos en Estudio de collage (arrastra fotos para recortarlas en arco, círculo, etc.) más tipografía de póster y 4 ajustes rápidos de texto.",
        ],
        "1.1.1": [
            "En el visor y la Mesa de trabajo, «Exportar a carpeta» (⇧⌘E) usa por defecto la foto actual o las fotos seleccionadas. También puedes elegir «Resultados del filtro actual» o «Carpeta completa».",
            "Haz clic derecho en la foto o en una miniatura de la tira inferior para copiar o mover los originales a una de las cinco últimas carpetas de destino. Se conservan la calidad y los nombres. Si un nombre ya existe, Flipic añade un número. Para cambiar el formato o la calidad, usa «Exportar como».",
            "Antes de mover varias fotos, Flipic muestra la cantidad y la carpeta de destino y pide confirmación.",
        ],
        "1.1.0": [
            "La ventana «Abrir» ya muestra en el idioma de la aplicación cómo elegir una foto o carpeta. Se han completado las traducciones de la pantalla de inicio, los tipos de archivo y las herramientas de retoque.",
            "Los avisos de la presentación se ajustan al ancho disponible. La duración de cada foto y el atajo para detener la reproducción siguen visibles en columnas estrechas.",
            "En los idiomas que se leen de derecha a izquierda, la ventana ya no se ensancha sola. También se ha corregido un cierre inesperado al abrir el selector de archivos.",
        ],
        "1.0.100": [
            "Exporta varias páginas con el mismo ancho o alto sin alterar sus proporciones. En PNG puedes conservar todos los fondos o quitarlos. El modo automático solo elimina el blanco predeterminado.",
            "Si sustituyes una foto con el mismo nombre, vuelve a abrir la ventana para actualizar la vista previa y la exportación. Cancelar, usar un tamaño personalizado o un error al guardar no cambia la escala de copia y arrastre. Las vistas previas se liberan al cerrar la ventana o si falta memoria.",
        ],
        "1.0.95": [
            "Las miniaturas del visor muestran las estrellas y reflejan al instante los cambios de puntuación y las acciones deshechas.",
            "Recorre las fotos con la rueda o las flechas. Vincula los márgenes y espacios de la cuadrícula y haz doble clic en un valor para escribirlo. En las tiras, ajusta por separado el tamaño y el encuadre de cada foto.",
            "En el lienzo libre, bloquea capas, cambia su orden y ajusta fotos a los bordes. Puedes rellenar el lienzo con una foto y enviarla al fondo. Edita el texto en la barra lateral con las fuentes del Mac.",
            "14 fondos nuevos, entre ellos seis diseños festivos. Puedes quitar el fondo y retirar imágenes o carpetas de la biblioteca sin borrar los originales.",
            "Los resultados se conservan al reiniciar y al superar las 40 imágenes. La actualización recupera las imágenes legibles de la caché anterior. Conserva los originales para poder editar los grupos.",
        ],
        "1.0.94": [
            "Los collages se guardan automáticamente en este Mac. Desde la pantalla de inicio o Archivo › Collages recientes puedes seguir editando las fotos, el texto, la distribución, el fondo y los recortes.",
            "Usa el menú «…» para cambiar el nombre de un borrador, duplicarlo o eliminarlo. Las fotos originales y las imágenes exportadas se conservan.",
            "Si la app se cierra inesperadamente, haz clic en Recuperar al volver a abrirla para retomar el último guardado automático. Mantén las fotos y los fondos en su ubicación original y vuelve a conectar el disco externo si lo usas.",
        ],
        "1.0.93": [
            "Se corrigió un cierre inesperado al abrir la biblioteca de fondos por primera vez. Ahora puedes recorrer los fondos importados por páginas.",
            "Abre las fotos seleccionadas en el espacio de trabajo como un collage. Las vistas previas RAW se cargan en segundo plano. Puedes desplazarte por las tiras largas y seleccionar varias fotos en la bandeja.",
            "En el lienzo libre (Pro), arrastra un tirador con Opción para cambiar el tamaño de una foto o grupo desde el centro sin alterar sus proporciones. Usa Mayús o Ctrl para estirar libremente. También puedes añadir texto editable.",
            "Pega imágenes copiadas de la web con ⌘V o Ctrl+V. Al exportar, ve directamente a la carpeta de origen, a carpetas del mismo nivel, a subcarpetas o a la última ubicación utilizada.",
        ],
        "1.0.92": [
            "Abre Estudio de collage desde Herramientas para distribuir las fotos en una plantilla o unirlas en una tira vertical u horizontal. Si el lado mayor supera los 24 000 píxeles, se reduce la imagen sin cambiar sus proporciones.",
            "En el lienzo libre (Pro), aplica una cuadrícula de 4, 6 o 9 celdas solo a las fotos seleccionadas. El fondo y el resto de las fotos conservan su posición. Haz doble clic en el grupo para sustituir una foto o guarda el grupo para volver a usarlo.",
            "Los indicadores RAW y R+J de las miniaturas se han movido a la esquina superior izquierda para dejar visibles las estrellas. Están ocultos por defecto.",
        ],
        "1.0.91": ["Al pulsar ⌘P aparece de inmediato un aviso de preparación. Las vistas previas se cargan en paralelo y las impresiones y los PDF conservan la alta resolución."],
        "1.0.90": [
            "Flipic Lens ya es compatible con macOS 12 Monterey. Con ⌘P puedes imprimir una o varias fotos por página y guardar el resultado en PDF.",
            "En «EXIF Pro y equipo» (⌘I), busca datos de la cámara y del objetivo y fija los campos que usas en la barra lateral. Pro permite crear sin conexión un informe de autoría con la huella SHA-256 del original.",
        ],
        "1.0.89": ["Los iconos del Finder y los indicadores ya cubren 18 formatos. Se corrigió la identificación errónea de ciertos ajustes de audio como archivos RAW."],
        "1.0.88": ["Activa y coloca los indicadores de color por formato en Ajustes. El Finder también muestra iconos propios para cada formato."],
    },
}


def load_releases():
    catalog = json.loads(Path(__file__).with_name("releases_archive.json").read_text())
    return {row["version"]: row for row in catalog}


def add_translated_notes(lang, entries, releases):
    known = {version for version, _, _ in entries}
    missing = [(version, releases[version]["date"], bullets)
               for version, bullets in RECENT.get(lang, {}).items()
               if version in releases and version not in known]
    # Newer localized notes may be present even when some older notes are missing.
    return sorted([*entries, *missing],
                  key=lambda entry: tuple(map(int, entry[0].split("."))), reverse=True)


def render_history(lang, entries, releases, current):
    archive_label, version_label, date_label, download, latest, archive_help = COPY[lang]

    def download_link(row, in_archive=False):
        ver = row["version"]
        is_current = ver == current
        url = "/download/Flipic.dmg" if is_current else html.escape(row["dmg_url"], quote=True)
        size = f'{row["size_bytes"] / 1_000_000:.1f}'
        if lang in ("fr", "de", "es"):
            size = size.replace(".", ",")
        size += " Mo" if lang == "fr" else " MB"
        css = "cl-dl latest" if is_current else "cl-dl"
        text = f"DMG · {size}" if in_archive else f"{download} DMG · {size}"
        return (f'<a class="{css}" href="{url}" aria-label="{download} Flipic Lens {ver} '
                f'(DMG, {size})">{text}</a>')

    sections = []
    for ver, date, bullets in entries:
        links = ""
        if ver in releases:
            row = releases[ver]
            release_url = html.escape(row["release_url"], quote=True)
            links = (f'<div class="cl-links">{download_link(row)}'
                     f'<a class="cl-rel" href="{release_url}" aria-label="GitHub · v{ver}">GitHub ↗</a></div>')
        items = "".join(f"<li>{html.escape(b)}</li>" for b in bullets)
        sections.append(
            f'<div class="cl-head" id="v{ver}"><h2>v{ver} '
            f'<time class="updated" datetime="{date}">{date}</time></h2>{links}</div>'
            f'<ul>{items}</ul>'
        )

    archive_rows = []
    for ver, row in releases.items():
        badge = f'<span class="cl-badge-cur">{latest}</span>' if ver == current else ""
        release_url = html.escape(row["release_url"], quote=True)
        archive_rows.append(
            f'<tr><td><a href="{release_url}">v{ver}</a>{badge}</td>'
            f'<td>{row["date"]}</td><td>{download_link(row, in_archive=True)}</td></tr>'
        )
    archive = (
        f'<details id="downloads" class="cl-archive" open>'
        f'<summary>{archive_label} ({len(releases)})</summary>'
        f'<p class="cl-archive-note">{archive_help}</p><div class="cl-archive-wrap">'
        f'<table aria-label="{archive_label}"><thead><tr><th scope="col">{version_label}</th>'
        f'<th scope="col">{date_label}</th><th scope="col">{download}</th></tr></thead>'
        f'<tbody>{"".join(archive_rows)}</tbody></table></div></details>'
    )
    return (f'<a class="cl-jump" href="#downloads">{archive_label} ↓</a>'
            + "".join(sections) + archive)
