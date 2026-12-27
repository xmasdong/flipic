"""Extra Japanese (ja) guides, guides hub, and changelog for Flipic Lens site."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    t_patch = {
        "lang_aria": "言語を選択",
        "guides_hub_path": "/ja/guides/",
        "changelog_path": "/ja/changelog/",
        "all_guides_link": "全34本のガイドを見る →",
    }

    guides_hub = {
        "title": "Mac 写真ビューア＆RAW セレクトガイド一覧",
        "desc": (
            "Mac で写真を矢印キーでめくる方法、カメラ RAW 高速表示、外付け HDD / exFAT 大規模フォルダ対策、"
            "他社セレクトソフト比較、EXIF 枠・LUT・撮影後ワークフローまで全34本のガイドをまとめました。"
        ),
        "h1": "Mac 写真ビューア＆RAW セレクトガイド",
        "lede": (
            "「macOS プレビューで次の写真に進めない」悩みから、10万枚超の exFAT 外付けドライブ対策、"
            "Photo Mechanic・FastRawViewer・Lightroom との比較、ヒストグラムやカメラ AF 測距点を使った"
            "写真セレクト手順まで、Mac フォトグラファー向けの実用ガイドを分野別に整理しています。"
        ),
        "categories": [
            (
                "閲覧・RAW 表示・高速化",
                [
                    "mac-preview-next-image",
                    "mac-photo-viewer-like-windows",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons",
                    "fast-photo-viewer-external-hard-drive-mac",
                    "cull-large-photo-folders-exfat-mac",
                    "mac-photo-viewer-benchmark",
                    "irfanview-for-mac",
                ],
            ),
            (
                "他社ツール比較・代替ソフト",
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
                "写真セレクト＆撮影後ワークフロー",
                [
                    "cull-photos-on-mac",
                    "cull-before-lightroom",
                    "multi-camera-raw-jpg-culling-export-mac",
                    "check-focus-histogram-zebra-mac",
                    "compare-photos-side-by-side-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "copy-text-from-image-mac-offline",
                    "check-shutter-count-serial-copyright-proof-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                    "batch-convert-heic-to-jpg-mac",
                    "exif-photo-frame-mac",
                    "exif-batch-rename-photos-mac",
                    "cube-lut-preview-photos-mac",
                    "match-client-photo-list-mac",
                    "read-iptc-caption-mac",
                    "fix-wrong-image-extension-mac",
                ],
            ),
        ],
    }

    changelog = {
        "title": "更新履歴（リリースノート）",
        "desc": (
            "Flipic Lens の各バージョン更新履歴。RAW / RAW+JPG バッジ、テンキー対応 6〜9 カラーラベル、"
            "カメラ形式別書き出し、exFAT 大規模フォルダ高速化、時系列 ⌘Z 取り消し、日付範囲フィルタなどの改善内容を掲載。"
        ),
        "intro": (
            '<p>最新バージョンは <strong>{VERSION}</strong>（約 {SIZE}）。'
            '全バージョンの履歴とインストーラは '
            '<a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a> '
            'で確認できます。</p>'
        ).replace("{SIZE}", SIZE),
        "entries": [
            (
                "1.0.87",
                "2026-12-14",
                [
                    "ビューアのファイル名ピルをデフォルトで上部中央に常時表示し、視認性の高い RAW / RAW+JPG バッジを追加しました（「JPG と RAW をまとめて表示」オン時は + CR3 や + ARW などのペア拡張子も表示。バッジをクリックするとその場で切り替えられ、表示条件は「設定 › 表示 › ファイル名と形式」で変更可能）。フィルムストリップのサムネイルにもコンパクトな RAW / R+J 角バッジを表示します。",
                    "上部のショートカットボタン（ワークベンチ、フィルムルック、並べ替え、写真情報、ピン留め、共有）を下部のフローティングツールバーから分離しました。下部ツールバーを非表示にしても上部ボタンは隠れなくなります。新しく開いたウインドウでは上部バーを 2.5 秒間ほのかに表示して位置を案内し、「設定 › 表示」に「上部のショートカットボタンを常に表示」オプションを追加しました。",
                    "ワークベンチのヘッダーに対称配置の「ビューア ↗」ボタン（および動的な「ビューアウィンドウへ切り替え」メニュー項目）を追加しました。ワークベンチのグリッド・フィルムストリップ・拡大プレビュー全体で RAW / R+J バッジを表示し、単体表示ヘッダーに「グリッド」戻るボタンとフィルタバーの自動折りたたみを取り入れました。さらに「設定 › マウスとトラックパッド」に、単体表示の写真をダブルクリックしてグリッド表示へ戻る設定を追加しています。",
                ],
            ),
            (
                "1.0.86",
                "2026-12-13",
                [
                    "ワークベンチでカラーラベルのショートカットが効かなかった不具合を修正しました。写真を選択して 6 で赤、7 で黄、8 で緑、9 で青を付与でき、同じキーをもう一度押すと解除されます。",
                    "ワークベンチで複数の写真に一括でカラーラベルを付けたり、右クリックメニューから色を選んだりできるようになりました。サムネイルと拡大プレビューにカラードットが表示され、⌘Z で取り消し、⇧⌘Z でやり直しできます。",
                    "ワークベンチ・ビューアの両方でテンキーの 6〜9 によるカラーラベル付与に対応しました。カスタムのショートカット割り当てがある場合はそちらが優先されます。",
                ],
            ),
            (
                "1.0.85",
                "2026-12-13",
                [
                    "ビューア・ワークベンチ双方の「フォルダに書き出す」でファイル形式を選べるようになりました。マルチカメラ撮影後に「RAW のみ」を選べば、キヤノン CR3 やソニー ARW を個別にチェックできます。一覧には選択中の写真に含まれる形式と枚数だけが表示されます。",
                    "RAW の書き出しでは、星評価やカラーラベルが入った同名の .xmp ファイルがデフォルトで同梱されます（チェックを外して除外も可能）。「JPG のみ」の下では HEIC や PNG など他の静止画形式も個別に選択できます。",
                    "ワークベンチにファイル形式フィルタを追加しました。星評価やマークと組み合わせて「5 つ星の CR3 だけ表示」といった絞り込みができます。",
                ],
            ),
            (
                "1.0.84",
                "2026-12-13",
                [
                    "修正：exFAT や NTFS などの外付けドライブ上にある大規模フォルダをワークベンチで開いた際、「読み込み中」のまま長時間止まる問題を解消しました。5 万枚のフォルダが 2 分超から 1 秒未満で表示されるようになります。",
                    "改善：ワークベンチが一度読み込んだ星評価を記憶するようになり、フォルダを開き直した瞬間に 1 つ星・2 つ星などの枚数がすぐ表示されます。Lightroom や Bridge で評価し直された写真は自動で再読み込みされるため、古い評価が残ることはありません。",
                    "修正：ワークベンチウインドウが最前面のとき「ヘルプ › 診断情報を書き出す…」を押しても反応しない不具合を修正しました。",
                ],
            ),
            (
                "1.0.83",
                "2026-12-12",
                [
                    "修正：⌘Z 取り消しが、星評価・マーク・カラーラベル・回転の変更を飛ばして前に削除した写真を戻してしまう挙動を改め、直前の操作から時系列順に 1 つずつ戻せるようになりました。ビューア・ワークベンチ両方で時系列の ⌘Z 取り消しと ⇧⌘Z やり直しに対応し、編集メニューにも対象操作名が表示されます。",
                    "新機能：「フォルダに書き出す」「評価ごとにフォルダ分け」「形式を一括変換」に、枚数・パーセンテージ・処理中ファイル名・キャンセルボタン（または Esc）を備えたリアルタイム進捗シートを追加しました。",
                    "新機能：「設定 › 表示 › 評価」に「同じ星キーをもう一度押すと評価を解除」トグルを追加しました（従来の挙動を保つためデフォルトはオン）。オフにすると同じ星キーを誤って二度押ししても評価が消えず、解除は「0 星」ショートカットまたは ⌘Z で行えます。",
                ],
            ),
            (
                "1.0.82",
                "2026-12-11",
                [
                    "改善：超大規模フォルダ（内蔵ドライブで 10,000 枚超、外付けドライブで 3,000 枚超）では、ワークベンチを開いた直後に目つぶり・ブレ・連写の確認を自動開始せず、⌘F でも全写真の文字認識をいきなり始めなくなりました。実行前に確認ダイアログを表示し、絞り込んだ写真だけ確認するか全件確認するかを選べます。解析はバックグラウンドで進み、その間も絞り込みや評価・閲覧を続けられ、完了時に通知します。",
                    "改善：10 万枚を大きく超えるフォルダをワークベンチで開く速度を大幅に向上しました。17 万枚が約 10 秒から約 2 秒でフリーズせずに表示され、プロジェクト一覧の写真数・マーク数も素早く現れます。",
                    "改善：すでに確認済みのフォルダをワークベンチで開き直す際の速度を向上しました。",
                ],
            ),
            (
                "1.0.81",
                "2026-12-10",
                [
                    "新機能：日付範囲による絞り込みを追加しました。メニューの「日付範囲…」（⇧D）から、変更日・作成日・追加日のいずれかを基準に指定期間の写真だけを表示できます（「今日」「過去 7 日間」「過去 30 日間」「今年」のプリセット付き）。10 万枚超のフォルダでも瞬時に絞り込め、ショートカットは設定から変更可能です。",
                ],
            ),
        ],
    }

    extra_guides = [
        # 1. /ja/guides/mac-preview-next-image/
        {
            "path": "/ja/guides/mac-preview-next-image/",
            "short": "Mac プレビューで次の写真へ進む",
            "title": "Mac のプレビューで次の写真に進めない原因と対処法3選（矢印キー対応）",
            "title_suffix": True,
            "desc": (
                "Mac のプレビューで矢印キーを押しても次の写真へ進めない原因を解説。"
                "⌘A＋⌘↓、クイックルック（Space）、無料ビューア Flipic Lens の3つの解決策を紹介します。"
            ),
            "summary": "プレビューが1枚で止まる理由と、Mac / MacBook で次の写真へ進む3つの方法",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>Finder で画像を 1 枚ダブルクリックしても、macOS 標準の「プレビュー」アプリは<strong>その 1 ファイルだけ</strong>を開くため、"
                "矢印キーを押しても次の写真には切り替わりません。今すぐプレビューで次の写真へ進みたい場合は、先に Finder で写真を選択（<kbd>⌘A</kbd>）してから "
                "<kbd>⌘↓</kbd> で開いてください。Windows のように 1 枚ダブルクリックするだけでフォルダ全体を <kbd>←</kbd> <kbd>→</kbd> でめくりたいなら、"
                'フォルダ単位で閲覧できる <a href="/ja/">Flipic Lens</a> などの専用ビューアを使うのがもっとも快適です。</p>\n'
                "<table><thead><tr><th>方法</th><th>開き方</th><th>次の写真への操作</th><th>1 回のクリックでフォルダ全体を読めるか</th></tr></thead><tbody>\n"
                "<tr><td>プレビュー（1 ファイル）</td><td>写真を 1 枚ダブルクリック</td><td>不可（1 枚しか開いていない）</td><td>いいえ</td></tr>\n"
                "<tr><td>プレビュー（複数選択）</td><td>Finder で <kbd>⌘A</kbd> → <kbd>⌘↓</kbd></td><td><kbd>→</kbd> / <kbd>↓</kbd> または <kbd>Page Down</kbd></td><td>選択したファイルのみ</td></tr>\n"
                "<tr><td>クイックルック</td><td>Finder で選択して <kbd>Space</kbd></td><td><kbd>←</kbd> <kbd>→</kbd>（リスト表示では <kbd>↑</kbd> <kbd>↓</kbd>）</td><td>Finder の選択範囲のみ</td></tr>\n"
                '<tr><td><a href="/ja/">Flipic Lens</a>（無料）</td><td>任意の 1 枚をダブルクリック</td><td><kbd>←</kbd> <kbd>→</kbd> または 2 本指スワイプ</td><td>はい（フォルダ全体）</td></tr>\n'
                "</tbody></table>\n"
                "<h2>1. Mac のプレビューで次の写真へ切り替える方法</h2>\n"
                "<p>macOS 標準のプレビューは、複数の画像を 1 つのウインドウにまとめて開いたときだけ次の写真へ送れます。</p>\n"
                "<ol>"
                "<li>Finder で写真が入ったフォルダを開きます。</li>"
                "<li><kbd>⌘A</kbd> でフォルダ内の写真をすべて選択します（特定の写真だけ見たい場合は ⌘ キーを押しながらクリック）。</li>"
                "<li><kbd>⌘↓</kbd>（またはメニューの「ファイル › 開く」）を押します。選択した写真が 1 つのプレビューウインドウにサイドバー付きで読み込まれます。</li>"
                "<li><kbd>→</kbd>・<kbd>↓</kbd>・<kbd>Page Down</kbd> で次の写真、<kbd>←</kbd>・<kbd>↑</kbd>・<kbd>Page Up</kbd> で前の写真へ移動します。</li>"
                "</ol>\n"
                "<p><strong>ヒント：</strong>複数枚を開いたのに写真ごとに別ウインドウが開いてしまう場合は、"
                "<strong>「プレビュー › 設定 › イメージ」</strong>を開き、<strong>「複数のファイルを同じウインドウで開く」</strong>を選択してください。"
                "ただし、カメラの RAW ファイルを何百枚もまとめて開くと動作が重くなり、フォルダを切り替えるたびに Finder へ戻る手間も残ります。</p>\n"
                "<h2>なぜ macOS プレビューでは矢印キーで次の写真に進めないのか</h2>\n"
                "<p>Apple はプレビューを「フォルダブラウザ」ではなく、書類や画像を個別に確認・注釈付けするドキュメントビューアとして設計しています。"
                '<a href="https://support.apple.com/guide/preview/cpprvw0003/mac">Apple 公式のプレビューキーボードショートカット</a>でも、'
                "上下矢印キーはサイドバー内のサムネイル移動、<kbd>Page Down</kbd> は同じウインドウ内の次項目へ進む操作と定義されています。"
                "1 ファイルしか開いていない状態ではサイドバーに次の画像が存在しないため、矢印キーを押しても反応しないのです"
                '（<a href="https://macmost.com/use-quick-look-instead-of-preview-to-view-files.html">MacMost 解説</a>）。</p>\n'
                "<h2>2. プレビューを開かずに次の写真を見る方法（クイックルック）</h2>\n"
                "<p>macOS 標準の「クイックルック」を使えば、プレビューを起動せずに素早く確認できます。</p>\n"
                "<ol>"
                "<li>Finder で最初の写真をクリック（または <kbd>⌘A</kbd> でフォルダ内を全選択）します。</li>"
                "<li><kbd>Space</kbd> キーを押してクイックルックのウインドウを開きます。</li>"
                "<li><kbd>←</kbd> <kbd>→</kbd>（Finder のリスト表示では <kbd>↑</kbd> <kbd>↓</kbd>）でフォルダ内の次の写真へ進みます。</li>"
                "<li>もう一度 <kbd>Space</kbd> または <kbd>Esc</kbd> を押して閉じます。</li>"
                "</ol>\n"
                '<p><a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">Apple のクイックルックガイド</a>のとおり、'
                "ちょっとした確認には非常に軽快です。一方で、拡大縮小がマウスホイールではなく <kbd>⌘+</kbd> / <kbd>⌘-</kbd> 操作になり、"
                "星評価・EXIF パネル・フォルダ全体のフィルムストリップといった写真セレクト向けの機能はありません。</p>\n"
                "<h2>3. MacBook で Windows 風に次の写真へ進む方法（矢印キー＆トラックパッド）</h2>\n"
                "<p>「1 枚ダブルクリック → 矢印キーで次々めくる → スクロールやピンチで拡大 → 不要なカットを削除」という Windows フォトのような操作感を "
                'Mac / MacBook で再現したいなら、無料・オープンソース（約 '
                f'{SIZE}）の Mac ネイティブ写真ビューア <a href="/ja/">Flipic Lens</a> がその用途に特化して作られています。</p>\n'
                "<ul>"
                "<li><strong>Mac / MacBook の矢印キー送り：</strong>フォルダ内の好きな写真を 1 枚ダブルクリックするだけで、<kbd>→</kbd> で次の写真、<kbd>←</kbd> で前の写真へ移動できます。事前の <kbd>⌘A</kbd> 選択は不要です。</li>"
                "<li><strong>MacBook トラックパッド操作：</strong>2 本指で左スワイプすると次の写真、右スワイプで前の写真へ。ピンチで拡大縮小、ダブルクリックでウインドウ合わせと 100% 表示を切り替えられます。</li>"
                "<li><strong>瞬時の等倍ピント確認と削除：</strong><kbd>0</kbd> キーを長押しするとカーソル位置をそのまま 100% 等倍表示、離せば全体表示に戻ります。下部のフィルムストリップは自由にスクロールでき、<kbd>⌘⌫</kbd> でゴミ箱へ移動（<kbd>⌘Z</kbd> で取り消し）できます。</li>"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="34機種のカメラ RAW ファイルを Flipic Lens で矢印キー送りしている実機画面" width="960" height="540" loading="lazy" decoding="async">'
                "<figcaption>実機録画：34 機種のカメラ RAW ファイルを、取り込みなしで → キーのまま連続送り。</figcaption></figure>\n"
                "<h3>Flipic Lens を Mac のデフォルト写真ビューアにする手順</h3>\n"
                "<p>Flipic Lens で <strong>「設定（<kbd>⌘,</kbd>）› 一般」</strong> を開き、<strong>「デフォルトのビューアにする」</strong>をクリックすると、"
                "JPEG・HEIC・PNG・WebP・カメラ RAW をまとめて関連付けられます。特定の形式だけ変えたい場合は、Finder で写真を Control＋クリックし、"
                "<kbd>⌥</kbd> キーを押しながら <strong>「常にこのアプリケーションで開く › Flipic Lens」</strong> を選んでください。"
                "さらに設定で <strong>「Esc または ⌘W でウインドウを閉じる」</strong> をオンにしておけば、<kbd>Esc</kbd> 一発で Finder へ戻れます。</p>\n"
                '<p>Windows から乗り換えた方は、<a href="/ja/guides/irfanview-for-mac/">IrfanView / Honeyview の代わりになる Mac 無料写真ビューアガイド</a>もあわせてご覧ください。</p>'
            ),
            "howto": [
                "Finder でフォルダ内の任意の画像を 1 枚ダブルクリックして Flipic Lens で開く",
                "右矢印キー（→）を押すか、MacBook のトラックパッドで 2 本指左スワイプして次の写真へ進む",
                "0 キーを長押ししてカーソル位置を 100% 等倍でピント確認し、離して全体表示に戻る",
                "不要な写真は ⌘⌫ でゴミ箱へ移動し、確認が終わったら Esc で Finder へ戻る",
            ],
            "faq": [
                (
                    "Mac のプレビューで次の写真に進むにはどうすればいいですか？",
                    "先に Finder で ⌘A を押してフォルダ内の写真を全選択し、⌘↓ で 1 つのプレビューウインドウにまとめて開いてから →・↓・Page Down キーを押します。1 ファイルだけダブルクリックした状態では次の写真へ進めません。",
                ),
                (
                    "macOS プレビューで次の画像に切り替えるショートカットキーは？",
                    "複数画像を同じウインドウで開いている場合、→・↓・Page Down で次の画像、←・↑・Page Up で前の画像へ移動できます。1 枚しか開いていないときはどのキーを押しても切り替わりません。",
                ),
                (
                    "毎回 Finder で全選択せずに Mac で次の写真へ進む方法はありますか？",
                    "Finder で 1 枚選んで Space キーでクイックルックを開き矢印キーで送るか、Flipic Lens のようなフォルダ対応ビューアを既定のアプリに設定すれば、1 枚ダブルクリックするだけで ← → でフォルダ全体をめくれます。",
                ),
                (
                    "MacBook で次の写真に進む一番簡単な操作は？",
                    "Finder なら Space でクイックルックを開いて矢印キーを使います。Flipic Lens なら 1 枚ダブルクリック後、→ キーを押すかトラックパッドを 2 本指で左にスワイプするだけで次の写真へ進めます。",
                ),
                (
                    "プレビューで複数写真を開くと別々のウインドウが開いてしまいます。",
                    "「プレビュー › 設定 › イメージ」を開き、「複数のファイルを同じウインドウで開く」を選択してください。そのうえで Finder から複数写真を選んで ⌘↓ で開けば、矢印キーで切り替えられます。",
                ),
                (
                    "1 回ダブルクリックするだけで矢印キー送りできる無料の Mac 写真ビューアは？",
                    "Flipic Lens は無料・オープンソース（MIT ライセンス）の Mac 専用ビューアです。JPEG・HEIC・PNG・カメラ RAW のどの 1 枚をダブルクリックしても、そのまま ← → でフォルダ全体を閲覧できます。",
                ),
            ],
        },
        # 2. /ja/guides/cull-before-lightroom/
        {
            "path": "/ja/guides/cull-before-lightroom/",
            "short": "Lightroom カタログ肥大化を防ぐ",
            "title": "Lightroom カタログ肥大化を防ぐ方法｜取り込み前セレクト手順",
            "title_suffix": False,
            "desc": (
                "Lightroom Classic のカタログ肥大化は全カット取り込みが原因。"
                "先に無料の Flipic Lens で不要写真を間引き、XMP 星評価ごと採用写真だけを取り込む手順を解説。"
            ),
            "summary": "不要カットの取り込みを省き、先に星評価を付けて採用分だけ Lightroom へ渡す手順",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>すでに Lightroom Classic をお使いであれば、撮影した全カットを取り込んでからカタログ内でセレクトすることもできます。"
                "しかし取り込みを実行すると、どうせボツにするピンボケや目つぶりの写真まで 1 枚残らずカタログへ登録され、プレビュー生成にも時間がかかります。"
                '先に <a href="/ja/">Flipic Lens</a> で一次セレクトを行えば、フォルダをそのまま開いて星評価とマークを付け、'
                "<strong>残す写真だけ</strong>を Lightroom へ取り込めます。Lightroom Classic にも瞳や被写体のシャープさ・開眼・露出を評価する"
                "「アシストセレクト（Assisted Culling）」があるため、カタログ内で完結させたい場合は有力な機能です。"
                "不要写真をカタログに入れたくない一次選別は Flipic Lens、本格的な RAW 現像と長期アーカイブ管理は Lightroom Classic と役割分担すると効率が上がります。</p>\n"
                "<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>価格モデル</td><td>サブスクリプション</td><td>無料（任意で買い切り Pro）</td></tr>"
                "<tr><td>取り込み・ライブラリ</td><td>カタログへの取り込み必須</td><td>取り込み不要・カタログなし（フォルダ直読み）</td></tr>"
                "<tr><td>RAW 対応</td><td>Camera Raw による本格 RAW 現像</td><td>カメラ RAW を高速表示。0 長押しでカーソル位置を 100% 等倍確認</td></tr>"
                "<tr><td>星評価</td><td>カタログのメタデータ（XMP やサイドカーへ書き出し可）</td><td>1〜5 の星評価を標準 XMP へ保存（独自 RAW は同名 .xmp サイドカー）</td></tr>"
                "<tr><td>並べて比較</td><td>2 枚の比較表示、複数枚のセレクト表示</td><td>C で 2 枚、⇧C で 4 枚（Pro は最大 9 枚）の同期ズーム比較</td></tr>"
                '<tr><td>目つぶり・ブレ・連写検出</td><td>ライブラリ／読み込みウインドウで被写体・瞳のピント、開眼、露出を採点するアシストセレクトを搭載（<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe 公式</a>）</td><td>あり：整理モードが Mac 内で連写・重複・目つぶり・ブレを自動グループ化</td></tr>'
                "<tr><td>対応 OS</td><td>macOS / Windows</td><td>macOS 12 以降</td></tr>"
                "<tr><td>オープンソース</td><td>いいえ</td><td>はい（MIT ライセンス）</td></tr>"
                "</tbody></table>\n"
                "<h2>Lightroom Classic が圧倒的に強い領域</h2>\n"
                "<ul>"
                "<li><strong>RAW 現像とレタッチ：</strong>階調補正、部分マスク、プリセット、ノイズ除去など現像ワークフロー全般。</li>"
                "<li><strong>長期カタログ管理：</strong>コレクション、キーワード、スマートコレクション、現像履歴、数年分のライブラリ横断検索。</li>"
                "<li><strong>多彩な出力：</strong>プリント、ブック、スライドショー、Web ギャラリー、書き出しプリセット。</li>"
                "</ul>\n"
                "<p><strong>比較表示とセレクト表示：</strong>2 枚を比較する比較表示や、候補を一覧で見比べるセレクト表示も備えています。</p>\n"
                "<h2>Lightroom の前段に Flipic Lens を置くメリット</h2>\n"
                "<ul>"
                "<li><strong>ボツ写真をカタログに入れない：</strong>フォルダをそのまま開いて矢印キーでめくるため、後からカタログ項目を消す手間がありません。</li>"
                "<li><strong>等倍ピント確認と同期比較が速い：</strong><kbd>0</kbd> 長押しでカーソル位置を 100% 等倍表示。<kbd>C</kbd> / <kbd>⇧C</kbd> で 2 枚・4 枚を同期ズーム＆パンで比較できます。</li>"
                "<li><strong>Lightroom がそのまま読める標準 XMP：</strong>1〜5 の星評価と 6〜9 のカラーラベルを標準 XMP で保存（独自 RAW は同名 <code>.xmp</code> サイドカー）。Lightroom Classic が取り込み時にそのまま認識します。</li>"
                "</ul>\n"
                "<p><strong>整理モード＆大容量ドライブ対応：</strong>無料の Mac 内ローカル処理で連写・重複・目つぶり・ブレをグループ化"
                "（超大規模フォルダではスキャン前に確認が出るため、絞り込んだ一部だけを解析できます）。exFAT 上の 5 万枚フォルダを 1 秒未満、"
                "17 万枚のワークベンチを約 2 秒で開けます。<br>"
                "<strong>案件管理が欲しいときは Pro：</strong>買い切り（7 日間試用付き）の Pro ワークベンチでは、撮影ごとのプロジェクトグリッド、"
                "ファイル形式×星評価フィルタ、星数の記憶表示（Lightroom 側での変更も自動再読込）、カメラ形式別の無劣化 RAW/JPG 書き出し、"
                "テンキー対応の 6〜9 カラーラベル一括付与を活用できます。</p>\n"
                "<h2>Lightroom 前のシンプルな一次セレクト手順</h2>\n"
                "<p>SD カードから内蔵ドライブまたは外付け exFAT ドライブのフォルダへコピーし、Flipic Lens で開きます。"
                "必要に応じて日付範囲（<kbd>⇧D</kbd>）やカメラ形式で絞り込み、等倍ピント確認・星評価（時系列の <kbd>⌘Z</kbd> 取り消しや"
                "同じ星キー二度押しの誤解除防止設定に対応）・カラーラベル付けを実施します。最後に採用カットだけを「RAW のみ」「JPG のみ」または"
                "「両方（<code>.xmp</code> 同梱）」でリアルタイム進捗バー付きで書き出し、その採用フォルダだけを Lightroom Classic へ取り込みます。"
                '詳しくは <a href="/ja/guides/cull-large-photo-folders-exfat-mac/">10万枚超・exFAT 外付けドライブ比較</a> や '
                '<a href="/ja/guides/multi-camera-raw-jpg-culling-export-mac/">マルチカメラ RAW+JPG セレクト＆形式別書き出し比較</a> もご覧ください。</p>\n'
                '<p>主要 10 ツールの全体マップは <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> にまとめています。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "セレクトする前に、すべての写真を Lightroom へ取り込む必要がありますか？",
                    "いいえ。まず Flipic Lens でフォルダ（10万枚規模の exFAT 外付けドライブを含む）を直接開いて一次セレクトし、採用カットだけを書き出してから Lightroom Classic へ取り込めます。",
                ),
                (
                    "Flipic Lens で付けた星評価は Lightroom Classic で読み込めますか？",
                    "はい。Flipic Lens は星評価とカラーラベルを標準 XMP（独自 RAW は同名 .xmp サイドカー）として書き出すため、Lightroom Classic でそのまま読み込まれます。逆に Lightroom 側で評価を変更しても Flipic Lens が自動で再読み込みします。",
                ),
                (
                    "JPEG や HEIC の星評価も Lightroom に引き継げますか？",
                    "はい。JPEG・HEIC・TIFF はファイル内の XMP メタデータへ再圧縮なしで書き込み、独自カメラ RAW は同名の .xmp サイドカーに保存します。",
                ),
                (
                    "採用した写真をそのまま Lightroom で開いて編集できますか？",
                    "はい。採用分を Lightroom へ取り込むほか、Flipic Lens の設定で外部エディタに Lightroom を指定しておけば、閲覧中の写真を ⌘E で直接渡せます。",
                ),
            ],
        },
        # 3. /ja/guides/cull-photos-on-mac/
        {
            "path": "/ja/guides/cull-photos-on-mac/",
            "short": "イベント写真の高速セレクト手順",
            "title": "Mac でイベント写真数百枚を高速セレクトする手順（連写・目つぶり・ブレ整理）",
            "title_suffix": True,
            "desc": (
                "Mac で大量のイベント写真を素早く選ぶ3ステップ：整理モードで連写・目つぶり・ブレを自動仕分けし、"
                "1〜5 で星評価、採用カットだけ Lightroom や Photoshop へ渡します。"
            ),
            "summary": "明らかなボツを先に仕分け、残りを星評価して現像ソフトへ渡す実戦フロー",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>イベント撮影やスナップ撮影のあとで一番時間がかかるのは、現像ではなく「数百枚の中から使える 50 枚を見つけ出す作業」です。"
                'ここではカタログ取り込みなしで、<a href="/ja/">Flipic Lens</a> 単体で完結する高速セレクト手順を紹介します。</p>\n'
                "<h2>1. まずは明らかなボツ候補をアプリに仕分けさせる</h2>\n"
                "<p>撮影フォルダを Flipic Lens で開き、<kbd>⇧⌘K</kbd> を押して<strong>整理モード</strong>を起動します。"
                "Flipic Lens が Mac 内のローカル処理でフォルダ全体を解析し、似た連写・完全な重複・目つぶり・ブレやピンボケを自動グループ化して、"
                "連写ごとに最もシャープで目の開いた 1 枚をおすすめとして提案します。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="Flipic Lens の整理モードで似た連写をグループ化し、おすすめカットを提案している画面" width="1440" height="967" loading="lazy" decoding="async">'
                "<figcaption>目つぶり判定された顔には枠が表示され、Space キーで拡大確認できます。</figcaption></figure>\n"
                "<p>「ゴミ箱に入れる」を押すまでファイルは一切削除されず、削除後も <kbd>⌘Z</kbd> で元に戻せます。"
                "自動判定はまれに意図と異なることもあるため、削除前に目視で確認してから確定するのがおすすめです。</p>\n"
                "<h2>2. 残った写真を矢印キーでめくりながら星評価する</h2>\n"
                "<p>残ったカットを <kbd>→</kbd> でテンポよく送りながら、<kbd>1</kbd>〜<kbd>5</kbd> で星評価を付けます"
                '（macOS 標準のプレビューで矢印キーが止まってしまう場合は <a href="/ja/guides/mac-preview-next-image/">Mac プレビューで次の写真に進む方法</a> を参照してください）。'
                "人物の顔にカーソルを合わせて <kbd>0</kbd> を長押しすれば、その場で 100% 等倍ピント確認ができます。"
                "スライドショーを流し、良いカットでクリックして一時停止 → 星評価 → クリックで再開、というリズムも快適です。</p>\n"
                "<p>星評価は標準 XMP として保存されます。JPEG と HEIC はファイル内部のメタデータへ、各社独自 RAW は同名の <code>.xmp</code> サイドカーへ書き込まれるため、"
                "RAW 原画には一切手を付けません。</p>\n"
                "<h2>3. 採用カットを現像ソフトへ渡す</h2>\n"
                "<p>設定画面で外部エディタに Lightroom・Photoshop・Capture One を指定しておけば、写真を見ながら <kbd>⌘E</kbd> を押すだけでそのアプリで開けます"
                "（同名の RAW が隣にあれば RAW を優先して開きます）。Lightroom へ取り込んだ際も標準 XMP の星評価がそのまま認識されるため、"
                "取り込み直後に星数で絞り込んで現像へ入れます。</p>\n"
                '<p>連写同士の微妙なピント・表情を見比べる手順は <a href="/ja/guides/compare-photos-side-by-side-mac/">Mac で似た写真を並べて比較する方法</a> をご覧ください。</p>'
            ),
            "howto": [
                "撮影フォルダを Flipic Lens で開き、⇧⌘K で整理モードを起動する",
                "自動分類された連写・目つぶり・ブレ候補を確認し、不要なカットをゴミ箱へ移す",
                "残りの写真を矢印キーでめくり、0 長押しでピントを確認しながら 1〜5 で星評価する",
                "採用カットを ⌘E で Lightroom や Photoshop へ渡して現像を始める",
            ],
            "faq": [
                (
                    "整理モードで目つぶりやブレを検出するとき、写真はクラウドに送信されますか？",
                    "いいえ。整理モードの連写・重複・目つぶり・ブレ解析はすべて Mac 本体のローカル処理（Apple Vision）で完結し、写真が外部サーバーへアップロードされることはありません。",
                ),
                (
                    "整理モードで不要候補に選ばれた写真は勝手に消えてしまいますか？",
                    "いいえ。「ゴミ箱に入れる」ボタンを押すまでファイルは一切削除されません。ゴミ箱へ移した後も ⌘Z で即座に復元できます。",
                ),
                (
                    "同じファイル名の RAW と JPG が混在するイベントフォルダでも大丈夫ですか？",
                    "はい。同名の RAW と JPG は整理モードでは 1 枚として集計され、星評価・削除・移動・書き出しでもペア単位で揃えて処理されるため、片方だけ残る事故を防げます。",
                ),
            ],
        },
        # 4. /ja/guides/fast-photo-viewer-external-hard-drive-mac/
        {
            "path": "/ja/guides/fast-photo-viewer-external-hard-drive-mac/",
            "short": "外付け HDD / SSD での高速閲覧",
            "title": "Mac で外付け HDD・SSD の写真や RAW が遅い原因とローカル SSD キャッシュ高速化",
            "title_suffix": True,
            "desc": (
                "Mac で外付けハードディスクの写真や RAW が開くまで何秒もかかる原因（HDD スピンアップ・NTFS・Spotlight・全量 RAW デコード）と、"
                "ローカル SSD キャッシュによる高速化を解説。"
            ),
            "summary": "外付けドライブの写真閲覧が遅くなる4つの要因と、内蔵 SSD キャッシュによる解決策",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>外付け USB ハードディスク上の写真をダブルクリックしたとき、どの Mac ビューアを試しても表示まで数秒かかるなら、"
                "原因はアプリ単体ではなく「機械式 HDD の物理特性」「ファイルシステムのオーバーヘッド」「バックグラウンド索引作成」"
                "「USB 経由のフル RAW デコード」が重なっているケースが大半です。</p>\n"
                "<h2>外付けドライブでどのビューアも重くなる 4 つの理由</h2>\n"
                "<ul>\n"
                "<li><strong>HDD のスピンアップと極端に低いランダム IOPS：</strong>ポータブル HDD は数分間アイドル状態になると磁気ヘッドを退避させ（復帰に 3〜8 秒）、ランダム読み出し性能も Mac 内蔵 SSD の 100,000+ IOPS に対して約 80〜150 IOPS しかありません。マルチスレッドでサムネイルとメタデータを同時に読むとヘッドが激しく往復して極端に遅くなります。</li>\n"
                "<li><strong>ファイルシステムとサードパーティ製 NTFS ドライバ：</strong>macOS 上でサードパーティ製ドライバ経由でマウントした NTFS ドライブはシステムコール単位の負荷が大きくなります。exFAT でも Finder の拡張属性を問い合わせるだけで、隠しファイル <code>._*</code>（AppleDouble）を探すシークが何千回も発生します。</li>\n"
                "<li><strong>接続直後の Spotlight（<code>mds_stores</code>）索引作成：</strong>ドライブをつないだ直後に macOS がバックグラウンドでスキャンを始め、USB 帯域を使い切ってしまうことがあります。</li>\n"
                "<li><strong>USB 越しのフル RAW デモザイク：</strong>ウインドウに合わせて 1 枚見たいだけなのに 50〜100 MB の RAW 全体を USB から読み込んで現像すると、1 枚あたり 5〜10 秒かかることも珍しくありません。</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens の外付けドライブ＆大規模フォルダ高速化（1.0.84〜1.0.87）</h2>\n"
                '<p><a href="/ja/">Flipic Lens</a> は 1.0.59〜1.0.84（および現行 1.0.87）にかけて、USB HDD・exFAT / NTFS ドライブ・SD カード・ネットワーク共有向けの'
                "高速化パイプラインを無料コアとして実装しました（無料ビューアと Pro ワークベンチの双方で動作します）。</p>\n"
                "<ol>\n"
                "<li><strong>exFAT / NTFS での二乗オーダーのファイル探索を排除（1.0.77〜1.0.84）：</strong>exFAT / NTFS でエントリ数に比例して遅くなる macOS のファイル単位チェック（<code>.skipsHiddenFiles</code>、ファイルごとの <code>statfs</code> や <code>faccessat</code>）を回避。exFAT 上の 50,000 枚フォルダの一覧取得を 2 分超から 1 秒未満に短縮しました（ビューア・ワークベンチ共通）。150,000 枚フォルダの 1 枚をダブルクリックした場合も 0.2〜0.3 秒で即表示し、残りをバックグラウンドで合流させます。</li>\n"
                "<li><strong>永続ローカル SSD プレビューキャッシュ（500 MB LRU）＆星評価の記憶表示：</strong>画面表示用プレビュー（最大 2560px）とサムネイルを Mac 内蔵 SSD の <code>~/Library/Caches</code> に自動保存します（上限 500 MB、古い順に自動整理）。1.0.84 以降はワークベンチが既読の星評価も記憶するため、開き直した瞬間に 1〜5★ の枚数が表示され、Lightroom や Bridge で編集された写真だけは自動で再読み込みします。100% 等倍拡大時は常に元ファイルから読み込みます。</li>\n"
                "<li><strong>POSIX シーケンシャル読み出し＋RAW 先頭 4 MB スキャン＋ゼロ埋め読み出し対策：</strong>カメラ RAW の先頭 4 MB から埋め込みプレビューを素早く抽出し、低速ボリュームごとに I/O を直列化して現在表示中の 1 枚を最優先処理。新しい macOS 環境の一部 exFAT ドライブでキャッシュがゼロ埋めデータを返す現象も検知し、自動で <code>F_NOCACHE</code> 再読み込みへフォールバックします（1.0.80）。</li>\n"
                "<li><strong>超大規模フォルダでは自動スキャン前に確認（1.0.82）：</strong>外付けドライブ 3,000 枚超（内蔵 10,000 枚超）では、ワークベンチの目つぶり・ブレ・連写確認や <kbd>⌘F</kbd> 文字認識を勝手に走らせず事前に確認します。星評価や日付範囲（<kbd>⇧D</kbd>）で絞り込んだ一部だけを解析することも可能です。</li>\n"
                "</ol>\n"
                "<h2>あわせて確認したい macOS 側の 3 つの設定</h2>\n"
                "<ul>\n"
                "<li><strong>Mac 専用ドライブなら APFS でフォーマットする：</strong>ディレクトリ列挙とメタデータ参照は exFAT / NTFS より APFS が圧倒的に高速です。</li>\n"
                "<li><strong>Mac と Windows で共有するならサードパーティ NTFS より exFAT を選ぶ：</strong>両 OS がネイティブ対応する exFAT なら FUSE ブリッジのオーバーヘッドを避けられます。</li>\n"
                "<li><strong>アーカイブ用 HDD を Spotlight 対象から外す：</strong>「システム設定 › Spotlight › 検索のプライバシー」に検索頻度の低い保管用 HDD を追加しておくと、接続直後に <code>mds_stores</code> が帯域を奪うのを防げます。</li>\n"
                "</ul>\n"
                '<p>超大規模ドライブでの各社ツール比較は <a href="/ja/guides/cull-large-photo-folders-exfat-mac/">10万枚超・exFAT 外付けドライブ対応 Mac 写真ビューア比較</a>、'
                '再現可能な実測値は <a href="/ja/guides/mac-photo-viewer-benchmark/">速度・メモリベンチマーク</a>、'
                'RAW 閲覧の基本手順は <a href="/ja/guides/view-raw-files-mac/">Mac で RAW ファイルを高速表示する方法</a> をご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens 1.0.84 以降（現行 1.0.87）へ更新し、「設定 › 表示 › 外付けドライブ」のキャッシュ設定がオン（デフォルト）であることを確認する",
                "外付けドライブのフォルダ（5万〜17万枚規模でも可）を開く。ファイル単位シークなしで一覧取得し、RAW 先頭 4 MB スキャンで即表示しつつ内蔵 SSD にプレビューをキャッシュする",
                "フォルダを開き直したりドライブを再接続したりしても内蔵 SSD キャッシュと記憶済み星数で軽快に閲覧でき、0 長押しで元画像から 100% 等倍確認する",
                "必要に応じて macOS の「システム設定 › Spotlight › 検索のプライバシー」に大容量アーカイブ HDD を追加する",
            ],
            "faq": [
                (
                    "外付けドライブのキャッシュで Mac 内蔵 SSD の容量が圧迫されませんか？",
                    "いいえ。macOS 標準の Caches フォルダ内に上限 500 MB で保存され、上限に近づくと使用頻度の低いプレビューから自動で 400 MB まで削減されます。「設定 › 表示 › 外付けドライブ」で現在の使用量確認や「キャッシュを削除」もいつでも行えます。",
                ),
                (
                    "外付けドライブを一度取り外して再接続してもキャッシュは効きますか？",
                    "はい。ボリューム UUID（FAT / exFAT ではボリューム名＋容量）、相対パス、ファイルサイズ、更新日時をキーにしているため再接続してもヒットします。別アプリで編集された写真だけは自動で再読み込みされます。",
                ),
                (
                    "プレビューキャッシュを使うと 100% 等倍ピント確認の画質が落ちませんか？",
                    "落ちません。キャッシュされるプレビュー（最大 2560px）はウインドウ全体表示の高速化に使われ、0 長押しや 100% 拡大時は常にドライブ上のフル解像度原画をデコードして表示します。",
                ),
                (
                    "外付けドライブの高速キャッシュは有料 Pro 限定機能ですか？",
                    "いいえ、完全無料です。公式サイト版・Mac App Store 版のどちらの無料コアにも含まれています。",
                ),
            ],
        },
        # 5. /ja/guides/mac-photo-viewer-benchmark/
        {
            "path": "/ja/guides/mac-photo-viewer-benchmark/",
            "short": "速度・メモリ実測ベンチマーク",
            "title": "Flipic Lens の速度・メモリ実測ベンチマーク（自分の Mac で再現できる計測コマンド）",
            "title_suffix": True,
            "desc": (
                "Flipic Lens の組み込み --bench による実測データ：24MP JPEG 50枚の起動時間・連続矢印キー送り・"
                "1:1 拡大遅延・メモリ使用量、さらに exFAT 5万〜17万枚の改善結果と再現コマンドを公開。"
            ),
            "summary": "組み込み --bench によるページ送り遅延・メモリ使用量の実測値と再現コマンド",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>「爆速」「一瞬」といった謳い文句は書くのは簡単でも、検証しづらいものです。"
                "Flipic Lens には組み込みの <code>--bench</code> フラグが備わっており、初回表示のレイテンシ、矢印キー長押しの連続送り速度、"
                "1:1 等倍拡大時のメインスレッド停止時間、物理メモリ使用量を、ご自身の Mac と実際の撮影フォルダでそのまま再現計測できます。</p>\n"
                "<h2>1.0.59 ベースライン実測値（2026-11-22）</h2>\n"
                "<p><strong>計測環境：</strong>Apple M5 Pro · 64 GB RAM · macOS 26.3.1 · Flipic Lens 1.0.59（arm64 + x86_64 ユニバーサル）<br>\n"
                "<strong>データセット：</strong>内蔵 SSD 上の互いに異なる 6000×4000（24 MP）JPEG × 50 枚</p>\n"
                "<table><thead><tr><th>計測項目</th><th>実測値</th><th>補足</th></tr></thead><tbody>\n"
                "<tr><td>インストーラ容量（DMG）</td><td>約 11.9 MB</td><td>ユニバーサルバイナリ（Apple シリコン + Intel）＋ 14 言語対応</td></tr>\n"
                "<tr><td>最初の 1 枚のオープン（<code>firstOpen</code>）</td><td>50 ms</td><td>フォルダを開いて最初の 1 枚が鮮明に表示されるまで</td></tr>\n"
                "<tr><td>矢印キー長押しの高速送り（40 ステップ）</td><td>中央値 p50 = 1 ms · 最大 = 2 ms</td><td>40/40 ステップすべて鮮明表示、<code>blankSamples = 0</code></td></tr>\n"
                "<tr><td>通常テンポのページ送り（<code>slowNav</code>）</td><td>中央値 p50 = 2 ms · 最大 = 4 ms</td><td>シングルレーンのバックグラウンド先読みヒット</td></tr>\n"
                "<tr><td>1:1 等倍フル解像度拡大のメインスレッド停止</td><td>最大 17 ms</td><td>別スレッドで IOSurface（6000px バッキング）へデコード</td></tr>\n"
                "<tr><td>物理メモリフットプリント</td><td>起動時 167 MB → 送り中 245〜302 MB → 1:1 拡大ピーク 579 MB</td><td>キャッシュ上限は搭載 RAM に応じて自動スケーリング（8 GB / 16 GB Mac ではより低く抑制）</td></tr>\n"
                "</tbody></table>\n"
                "<h2>大規模フォルダ＆exFAT 外付けドライブ実測値（1.0.76〜1.0.84、2026年12月）</h2>\n"
                "<table><thead><tr><th>シナリオ</th><th>改善前</th><th>1.0.84 以降（現行 1.0.87）</th><th>主な改善内容</th></tr></thead><tbody>\n"
                "<tr><td>exFAT ボリューム上の 48,000〜50,000 枚（ビューア＋ワークベンチ）</td><td>約 155 秒（2 分超）</td><td><strong>1 秒未満（約 0.34 秒）</strong></td><td>exFAT / NTFS での二乗オーダーのファイル単位パス探索を排除</td></tr>\n"
                "<tr><td>150,000 枚フォルダ内の 1 枚をダブルクリック</td><td>約 11 秒（内蔵 SSD）</td><td><strong>最初の 1 枚 0.2〜0.3 秒</strong></td><td>クリックした 1 枚を即表示し、残りのフォルダ一覧をバックグラウンド合流</td></tr>\n"
                "<tr><td>Pro ワークベンチで 170,000 枚を開く</td><td>約 10 秒</td><td><strong>初回表示まで約 2 秒</strong></td><td>非同期フォルダ列挙＋目つぶり・ブレ・OCR スキャン前の確認ゲート</td></tr>\n"
                "<tr><td>4 TB USB 回転 HDD（exFAT）初回読込と再オープン</td><td>初回 20 秒 / RAW 17 回読込</td><td><strong>初回 14 秒 / 再オープン 1 回</strong></td><td>PNG・PSD・RAW のプレビューを 500 MB ローカル SSD LRU にキャッシュ</td></tr>\n"
                "<tr><td>ワークベンチ再オープン時の星評価カウント表示</td><td>フォルダ全件の再読込待ち</td><td><strong>瞬時</strong></td><td>既読の星評価を記憶し、Lightroom / Bridge で変更された写真のみ再読込</td></tr>\n"
                "</tbody></table>\n"
                "<h2>前提条件と正直な境界</h2>\n"
                "<ul>\n"
                "<li>ベースライン数値は内蔵 SSD 上の 24 MP 合成 JPEG による測定です。45〜60 MP クラスの高画素カメラ RAW（ARW / RAF / CR3）、旧世代の Intel Mac、回転式 USB HDD では結果が異なります。</li>\n"
                "<li>8 GB や 16 GB の Mac では、プレビューキャッシュとフル解像度キャッシュの上限が物理メモリ比で自動調整（プレビュー <code>mem/48</code>、フル画像 <code>mem/24</code>）され、macOS のメモリプレッシャーに応じて遠いフレームを解放します。</li>\n"
                '<li>外付け USB ドライブや SD カードの最適化の仕組みは <a href="/ja/guides/fast-photo-viewer-external-hard-drive-mac/">外付け HDD を 500 MB ローカル SSD キャッシュで高速化する方法</a> をご覧ください。</li>\n'
                "</ul>\n"
                "<h2>自分の写真フォルダで再現計測する</h2>\n"
                "<p>Flipic Lens をインストールしたあと、ターミナルで次のコマンドを実行してください（パスはお手元の写真フォルダに置き換えます）。</p>\n"
                '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>\n'
                "<p>対象フォルダを開いて 40 ステップの連続送り、通常送り、1:1 等倍拡大を自動実行し、<code>BENCH</code> サマリーを出力して終了します。写真ファイルは一切変更しません。</p>\n"
                '<p>最新の改善点は <a href="/ja/changelog/">更新履歴（リリースノート）</a>、超大規模ドライブでの各社比較は '
                '<a href="/ja/guides/cull-large-photo-folders-exfat-mac/">10万枚超・exFAT 外付けドライブ比較</a>、'
                '全ツールの比較表は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> から確認できます。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "他社ビューアと並べたベンチマーク棒グラフを載せないのはなぜですか？",
                    "写真ビューアごとにサムネイルデータベースの有無、ウォームキャッシュの状態、埋め込みプレビュー表示かフル RAW デモザイクかが大きく異なり、開発元主導の比較グラフは条件次第で簡単に偏るためです。代わりに誰でも自分の写真で検証できる --bench の実測値と実行コマンドを公開しています。",
                ),
                (
                    "メモリ 8 GB の MacBook Air でも快適に動きますか？",
                    "はい。プレビューおよびフル解像度のキャッシュ上限は搭載メモリに応じて自動調整され（8 GB Mac ではプレビュー上限約 170 MB）、フル解像度原画も拡大時のみデコードして最大 2 フレームに抑えられます。",
                ),
            ],
        },
        # 6. /ja/guides/open-source-image-viewers-mac/
        {
            "path": "/ja/guides/open-source-image-viewers-mac/",
            "short": "Mac 向けオープンソース画像ビューア",
            "title": "Mac 向け無料オープンソース画像ビューア7選（2026年最新比較）",
            "title_suffix": True,
            "desc": (
                "macOS プレビューではフォルダ送りできません。2026年時点で保守されている Mac 向けオープンソース画像ビューア7本を、"
                "ライセンスと向いている用途別に正直に比較しました。"
            ),
            "summary": "保守が続いている 7 つのオープンソースビューア比較と、避けたほうがよい 2 本",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>macOS 標準のプレビューは一緒に開いたファイル間しか移動できないため、1 枚ダブルクリックしただけではフォルダ内の残りの写真へ進めません。"
                "以下で紹介する 7 本はすべてその制約を解消できるオープンソースの Mac 画像ビューアです。"
                "いずれも 2026 年 11 月時点で各プロジェクト公式サイト・GitHub リリース・ライセンスを確認してまとめています（最新バージョンは各プロジェクトページをご確認ください）。</p>\n"
                "<h2>保守が続いている 7 つの選択肢</h2>\n"
                "<table><thead><tr><th>ビューア</th><th>ライセンス</th><th>向いている用途</th></tr></thead><tbody>\n"
                "<tr><td>Flipic Lens</td><td>MIT</td><td>Windows ビューア感覚を求める Mac ユーザー向け：矢印キーでフォルダ送り、0 でカーソル位置 100% 等倍確認、星評価・マーク・写真セレクト</td></tr>\n"
                "<tr><td>PicView</td><td>GPL-3.0</td><td>Mac と Windows の両方を使う人向け：カメラ RAW を含む幅広い形式に対応、<code>brew install picview</code> で導入可能</td></tr>\n"
                '<tr><td><a href="/ja/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>動画も含めてフォルダをウォーターフォール／グリッドで一覧したい人向け（ネイティブ Swift 製）</td></tr>\n'
                "<tr><td>qView</td><td>GPL-3.0</td><td>徹底的にミニマル志向の人向け：画像とタイトルバーだけ、矢印キーでめくるシンプル設計</td></tr>\n"
                "<tr><td>nomacs</td><td>GPL-3.0</td><td>Windows / Linux ですでに使っている人向け：高機能で、LibRaw 経由の RAW 表示に対応</td></tr>\n"
                "<tr><td>Oculante</td><td>MIT（一部 GPL）</td><td>軽快な動作に加えて簡易編集もしたい人向け（Rust 製）</td></tr>\n"
                "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>長年の Windows ユーザー向け：Mac 版はベータを終えたばかりで macOS 14＋Apple シリコン必須、Pro 機能は有料</td></tr>\n"
                "</tbody></table>\n"
                "<h2>いま選ぶのを避けたほうがよい 2 本</h2>\n"
                "<p><strong>Phew</strong> は FLIF ファイル専用で、作者自身によって保守終了が明言されています。"
                "また、<strong>Sequential</strong> の保守フォークも 2024 年 9 月を最後に新しいリリースが出ていません。</p>\n"
                "<h2>オープンソースにこだわらない場合の定番</h2>\n"
                "<p><strong>XnView MP</strong> は個人・教育利用なら無料で 500 種以上のフォーマットに対応し、一括変換やメタデータ機能が強力です。"
                "<strong>FastRawViewer</strong>（2 台まで $23.99）はセンサー RAW 生データ基準のヒストグラムとフォーカスピーキングを備え、"
                "RAW セレクトの専門ツールとして定番です。<strong>Lyn</strong>（$29.99）は HDR と RAW に対応した完成度の高い有料ブラウザです。</p>\n"
                "<h2>目的別の選び方</h2>\n"
                "<ul>"
                '<li>1 枚ダブルクリックして矢印キーでめくりたいだけなら：<a href="/ja/">Flipic Lens</a>、qView、または PicView。操作感は Flipic Lens が IrfanView / Honeyview に最も近い設計です。</li>'
                "<li>RAW セレクト中心でセンサー基準のヒストグラムと露出余裕を見たいなら：FastRawViewer。</li>"
                "<li>閲覧・整理・大量変換を 1 本でこなしたいなら：XnView MP。</li>"
                '<li>グリッド／ウォーターフォール一覧が好きなら：<a href="/ja/guides/flowvision-alternative/">FlowVision</a>。</li>'
                "</ul>\n"
                "<p><em>開示：Flipic Lens は本サイトの開発チームが制作しています。閲覧・星評価・マーク・絞り込み・書き出し・整理モードは無料かつ MIT ライセンスで公開しており、"
                "オプションの買い切り Pro は大量セレクト向けのワークベンチ等を追加する位置づけです。</em></p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens の下部フィルムストリップと矢印キー送り画面" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>Flipic Lens：写真を 1 枚ダブルクリックすれば、そのまま矢印キーでフォルダ全体をめくれます。</figcaption></figure>\n"
                '<p>Photo Mechanic と軽量ビューアで迷っている場合は <a href="/ja/guides/photo-mechanic-alternative-mac/">Photo Mechanic 代替ガイド</a>、'
                'RAW ワークフロー自体は <a href="/ja/guides/view-raw-files-mac/">Mac で RAW ファイルを高速表示する方法</a> をご覧ください。'
                '有料・無料を含めた全ツールの比較は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> にまとめています。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Mac で 1 枚ダブルクリックして矢印キー送りできる無料オープンソースビューアはどれですか？",
                    "Flipic Lens（MIT）、qView（GPL-3.0）、PicView（GPL-3.0）がいずれもフォルダ全体の矢印キー送りに対応しています。カメラ RAW の等倍ピント確認や XMP 星評価まで使いたい場合は Flipic Lens が便利です。",
                ),
                (
                    "オープンソースの画像ビューアは Apple シリコンやカメラ RAW に対応していますか？",
                    "Flipic Lens や FlowVision はネイティブ Swift で Apple シリコンに最適化され、主要カメラ RAW も開けます。ImageGlass の Mac 版は逆に Apple シリコン＋macOS 14 以降専用なので Intel Mac の方はご注意ください。",
                ),
                (
                    "無料オープンソースの画像ビューアは仕事（商用利用）でも使えますか？",
                    "MIT や GPL-3.0 のオープンソースアプリ（Flipic Lens・FlowVision・qView・PicView など）は、アプリとして普通に利用する範囲であれば商用・業務でも無料で使えます。一方、プロプライエタリの XnView MP は企業での商用利用に有料ライセンスが必要です。",
                ),
            ],
        },
        # 7. /ja/guides/xnview-mp-alternative-mac/
        {
            "path": "/ja/guides/xnview-mp-alternative-mac/",
            "short": "XnView MP vs Flipic Lens",
            "title": "XnView MP vs Flipic Lens：Mac 写真ビューアの選び方と使い分け",
            "title_suffix": True,
            "desc": (
                "圧倒的な対応フォーマットと一括変換・任意カタログを備える XnView MP と、"
                "カタログ不要で Mac の撮影フォルダを矢印キーで高速セレクトできる Flipic Lens を正直に比較。"
            ),
            "summary": "多形式・一括変換の XnView MP、カタログ不要で軽快セレクトの Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>Mac・Windows・Linux で共通して使え、非常に幅広いフォーマット対応、一括変換、一括リネーム、任意カタログを備えた統合ブラウザが必要なら "
                '<strong>XnView MP</strong> を選ぶのが正解です。一方、カタログなしでフォルダを開き、矢印キーでめくりながら等倍ピント確認と星評価を軽快にこなしたいなら '
                '<strong><a href="/ja/">Flipic Lens</a></strong> が向いています。形式変換や長期整理は XnView MP、撮影直後の一次セレクトは Flipic Lens と併用するのも自然です。</p>\n'
                "<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>価格モデル</td><td>個人・教育・公的・非営利利用は無料／商用利用は有料ライセンス</td><td>無料（任意で買い切り Pro）</td></tr>"
                "<tr><td>取り込み・ライブラリ</td><td>フォルダブラウザ（任意カタログ対応）</td><td>取り込み不要・カタログなし（フォルダ直読み）</td></tr>"
                "<tr><td>RAW 対応</td><td>カメラ RAW の閲覧に対応（現像モジュールではない）</td><td>カメラ RAW を高速表示。0 長押しでカーソル位置を 100% 等倍確認</td></tr>"
                "<tr><td>星評価</td><td>XMP サイドカー対応（Lightroom / Bridge と連携）</td><td>1〜5 星評価を標準 XMP へ保存（独自 RAW は同名 .xmp サイドカー）</td></tr>"
                "<tr><td>並べて比較</td><td>最大 4 枚の画像比較（Image Compare）</td><td>C で 2 枚、⇧C で 4 枚（Pro は最大 9 枚）の同期ズーム比較</td></tr>"
                "<tr><td>目つぶり・ブレ・連写検出</td><td>公式サイトに記載なし</td><td>あり：整理モードが Mac 上で連写・重複・目つぶり・ブレを自動グループ化</td></tr>"
                "<tr><td>対応 OS</td><td>macOS / Windows / Linux</td><td>macOS 12 以降</td></tr>"
                "<tr><td>オープンソース</td><td>いいえ</td><td>はい（MIT ライセンス）</td></tr>"
                "</tbody></table>\n"
                "<h2>XnView MP が明確に勝るポイント</h2>\n"
                "<ul>"
                "<li><strong>対応フォーマットの広さ：</strong>一般的な画像やカメラ RAW に加え、PDF・DICOM など非常に多くの形式を開けます。</li>"
                "<li><strong>強力なバッチ処理：</strong>一括形式変換・一括リネームに加え、XnConvert と共通の高度なバッチ処理モジュールを内蔵しています。</li>"
                "<li><strong>クロスプラットフォーム＆任意カタログ：</strong>macOS・Windows・Linux で同じ運用ができ、SQLite カタログを有効にすれば評価・ラベル・キーワード・メタデータ横断検索も行えます。</li>"
                "</ul>\n"
                "<p><strong>画像比較（Image Compare）：</strong>1 画面で最大 4 枚の画像を比較できます。</p>\n"
                "<h2>Flipic Lens がフィットするポイント</h2>\n"
                "<ul>"
                "<li><strong>管理すべきカタログがゼロ：</strong>フォルダを開いた瞬間からページ送りでき、取り込みもライブラリ保守も不要です。</li>"
                "<li><strong>等倍ピント確認と比較の速さ：</strong><kbd>0</kbd> 長押しでカーソル位置を 100% 等倍確認。<kbd>C</kbd> / <kbd>⇧C</kbd> で 2 枚・4 枚を同期ズーム＆移動で比べられます。</li>"
                "<li><strong>標準 XMP と Finder タグ：</strong>1〜5 の星評価は標準 XMP（独自 RAW は同名 <code>.xmp</code> サイドカー）、<kbd>P</kbd> の採用マークは Finder タグに保存されます。</li>"
                "</ul>\n"
                "<p><strong>整理モード：</strong>無料の Mac 内ローカル処理で似た連写・完全な重複・目つぶり・ブレをグループ化し、残す写真は自分で判断できます。<br>"
                f"<strong>軽量・無料・Mac ネイティブ：</strong>約 {SIZE} の MIT ライセンス。買い切り（7 日間試用付き）の Pro ではプロジェクト単位のワークベンチグリッドなどを追加できます。</p>\n"
                "<h2>2 本を併用するワークフロー</h2>\n"
                "<p>特殊フォーマットの変換、細かい条件の一括リネーム、カタログ横断検索、Windows / Linux との併用には XnView MP を使い、"
                "撮影フォルダに入って集中的に一次セレクトしたいときは Flipic Lens を使います。どちらも XMP の星評価を書き込めるため、"
                "サイドカーをすっきり保ちたい場合は評価作業を行うアプリをどちらかに決めておくと管理しやすくなります。</p>\n"
                '<p>主要 10 ツールの比較表は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> をご覧ください。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "XnView MP は無料で使えますか？",
                    "個人利用・教育機関・公的機関・非営利団体での利用は無料です。企業などでの商用利用には有料ライセンスが必要になります。",
                ),
                (
                    "XnView MP のほうが Flipic Lens より対応フォーマットは多いですか？",
                    "はい。XnView MP は PDF や DICOM、多数のマイナー形式やカメラ RAW を含む極めて幅広いフォーマットに対応しています。",
                ),
                (
                    "XnView MP を使うのにカタログ機能は必須ですか？",
                    "いいえ。カタログを使わずフォルダブラウザとして使うこともできます。大量コレクションを横断検索したいときだけ任意で有効にできます。",
                ),
                (
                    "XnView MP と Flipic Lens を同じ Mac で併用できますか？",
                    "はい。形式変換や整理は XnView MP、カタログ不要の素早いフォルダセレクトは Flipic Lens と用途で使い分けられます。",
                ),
            ],
        },
        # 8. /ja/guides/apolloone-alternative/
        {
            "path": "/ja/guides/apolloone-alternative/",
            "short": "ApolloOne vs Flipic Lens",
            "title": "ApolloOne vs Flipic Lens：Mac ネイティブ写真ビューア徹底比較",
            "title_suffix": True,
            "desc": (
                "取り込み不要でメタデータ編集・スタック・分割比較・HDR・簡易編集まで備える ApolloOne と、"
                "無料・オープンソースで整理モード搭載の Flipic Lens の違いを比較。"
            ),
            "summary": "メタデータ編集と簡易補正の ApolloOne、無料＆整理モードで一次セレクトの Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>取り込み不要のまま、Mac ネイティブで本格的なメタデータ編集、IPTC キーワード、分割比較、スタック、HDR 表示・書き出し、簡易編集まで"
                "1 本でこなしたいなら <strong>ApolloOne</strong> が有力です。一方、より軽量で無料・オープンソース、"
                'ページ送り・等倍ピント確認・星評価・整理モードに集中したアプリが欲しいなら <strong><a href="/ja/">Flipic Lens</a></strong> が向いています。'
                "メタデータ整備や簡易補正は ApolloOne、撮影直後の一次セレクトは Flipic Lens と使い分けることもできます。</p>\n"
                "<table><thead><tr><th></th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>価格モデル</td><td>無料版あり／有料 Max Edition（サブスクまたは買い切り）</td><td>無料（任意で買い切り Pro）</td></tr>"
                "<tr><td>取り込み・ライブラリ</td><td>取り込み不要・フォルダ直接閲覧</td><td>取り込み不要・カタログなし（フォルダ直読み）</td></tr>"
                "<tr><td>RAW 対応</td><td>RawBridge エンジンによる RAW / HEIF / TIFF 等対応</td><td>カメラ RAW を高速表示。0 長押しでカーソル位置を 100% 等倍確認</td></tr>"
                "<tr><td>星評価</td><td>星評価・カラーラベル・Finder タグを XMP へ書き込み</td><td>1〜5 星評価を標準 XMP へ保存（独自 RAW は同名 .xmp サイドカー）</td></tr>"
                "<tr><td>並べて比較</td><td>分割表示比較（Split-view）</td><td>C で 2 枚、⇧C で 4 枚（Pro は最大 9 枚）の同期ズーム比較</td></tr>"
                "<tr><td>目つぶり・ブレ・連写検出</td><td>Auto-Stack と Focus Score を搭載（目つぶり検出は公式サイト記載なし）</td><td>あり：整理モードが Mac 上で連写・重複・目つぶり・ブレを自動グループ化</td></tr>"
                "<tr><td>対応 OS</td><td>macOS</td><td>macOS 12 以降</td></tr>"
                "<tr><td>オープンソース</td><td>いいえ</td><td>はい（MIT ライセンス）</td></tr>"
                "</tbody></table>\n"
                "<h2>ApolloOne が明確に勝るポイント</h2>\n"
                "<ul>"
                "<li><strong>メタデータとキーワード編集：</strong>EXIF / IPTC のフル編集、階層キーワード、コード置換（Code Replacements）に対応し XMP として書き出せます。</li>"
                "<li><strong>多機能な閲覧・簡易補正：</strong>タブと複数ウインドウ、分割比較、HDR 表示・書き出し、動画再生、非破壊のクイック編集を備えます。</li>"
                "<li><strong>連写のスタック整理：</strong>Stacks / Auto-Stack で連写を 1 枚のサムネイルにまとめ、Focus Score でシャープさの比較を補助します。</li>"
                "</ul>\n"
                "<p><strong>バッチ処理：</strong>一括リネームと一括形式変換も内蔵しています。</p>\n"
                "<h2>Flipic Lens がフィットするポイント</h2>\n"
                "<ul>"
                f"<li><strong>シンプル＆オープンソース：</strong>約 {SIZE}、MIT ライセンスの Mac 専用アプリで、取り込みもカタログも不要です。</li>"
                "<li><strong>設定なしで即セレクト開始：</strong>1 枚ダブルクリックして矢印キーでめくり、<kbd>0</kbd> で等倍ピント確認、<kbd>C</kbd> / <kbd>⇧C</kbd> で比較、<kbd>1</kbd>〜<kbd>5</kbd> で星評価、<kbd>P</kbd> で採用マーク。</li>"
                "<li><strong>標準形式での保存：</strong>星評価は標準 XMP（独自 RAW は同名 <code>.xmp</code> サイドカー）、<kbd>P</kbd> マークは Finder タグへ保存されます。</li>"
                "</ul>\n"
                "<p><strong>整理モード：</strong>無料の Mac 内ローカル処理で連写・重複・目つぶり・ブレを自動グループ化し、削除は自分で決定できます。<br>"
                "<strong>必要な人だけの Pro：</strong>買い切り（7 日間試用付き）の Pro ワークベンチでプロジェクトグリッド、瞳ズーム、内容／文字検索などを追加できます。</p>\n"
                "<h2>2 本を併用するワークフロー</h2>\n"
                "<p>IPTC 編集、キーワード付与、HDR 書き出し、非破壊の簡易補正を行いたいときは ApolloOne を使い、"
                "フォルダを開いてまず採用・不採用を振り分けたいときは Flipic Lens を使います。Flipic Lens は IPTC キャプションの閲覧・翻訳と"
                "切り抜き・傾き補正に対応していますが、メタデータの編集や色調補正は行いません。どちらも XMP で星評価を書き込むため、"
                "サイドカーをきれいに保つなら評価を担当するアプリを 1 つに決めて運用すると安心です。</p>\n"
                '<p>主要 10 ツールの比較表は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> をご覧ください。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "ApolloOne は無料ですか？",
                    "無料版が用意されています。上位の Max Edition は 14 日間試用付きの有料アップグレードで、サブスクリプションまたは買い切りライセンスを選べます。",
                ),
                (
                    "ApolloOne も写真の取り込みは不要ですか？",
                    "はい。公式説明でも、ファイルを 1 枚も取り込まずにフォルダを直接扱えることが特徴として挙げられています。",
                ),
                (
                    "目つぶり写真の検出ができるのはどちらですか？",
                    "Flipic Lens の整理モードは Mac 内のローカル処理で目つぶり・ブレ・連写・重複をグループ化します。ApolloOne にはスタックと Focus Score はありますが、目つぶり検出は公式サイトに記載されていません。",
                ),
                (
                    "ApolloOne と Flipic Lens を両方入れて使い分けられますか？",
                    "はい。メタデータ編集や HDR・簡易補正は ApolloOne、カタログ不要の素早い一次セレクトは Flipic Lens という併用が可能です。",
                ),
            ],
        },
        # 9. /ja/guides/flowvision-alternative/
        {
            "path": "/ja/guides/flowvision-alternative/",
            "short": "FlowVision vs Flipic Lens",
            "title": "FlowVision（macOS）vs Flipic Lens：どちらを選ぶべきか徹底比較（2026）",
            "title_suffix": True,
            "desc": (
                "人気の無料オープンソース Mac 写真ビューア FlowVision と Flipic Lens を徹底比較。"
                "ウォーターフォール一覧 vs 矢印キー RAW セレクト、外付けドライブ速度、動画、対応 macOS の違いを整理。"
            ),
            "summary": "人気の無料・オープンソース Swift 製 Mac 写真ビューア 2 本の正面比較",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p><strong>FlowVision</strong> と <strong>Flipic Lens</strong> は、どちらも人気の高い無料・オープンソースのネイティブ Swift 製 macOS 写真ビューアですが、"
                "フォルダの「見方」の出発点が異なります。FlowVision はフォルダ内の写真と動画をまとめてウォーターフォールやグリッドで一覧する設計。"
                "Flipic Lens は 1 枚を大きく表示し、ダブルクリックから <kbd>←</kbd> <kbd>→</kbd> でめくり、100% 等倍でピントを確認し、"
                "標準 XMP の星評価でセレクトしていく設計です。互いのコピーではなく役割が異なるため、一覧ブラウズ重視か 1 枚ずつのセレクト重視かで選び方がはっきり分かれます。</p>\n"
                "<h2>FlowVision（macOS）vs Flipic Lens 一覧比較</h2>\n"
                "<table><thead><tr><th>項目</th><th>FlowVision（macOS）</th><th>Flipic Lens（macOS）</th></tr></thead><tbody>\n"
                "<tr><td>価格</td><td>無料</td><td>コア無料（任意で買い切り Pro）</td></tr>\n"
                "<tr><td>ライセンス</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                "<tr><td>対応 macOS</td><td>macOS 11.0 以降</td><td>macOS 12.0 以降（Apple シリコン / Intel）</td></tr>\n"
                "<tr><td>基本ビュー</td><td>ウォーターフォール＆グリッドブラウザ</td><td>1 枚ビューア＋下部フィルムストリップ（グリッドは Pro ワークベンチ）</td></tr>\n"
                "<tr><td>カメラ RAW</td><td>対応</td><td>対応（20 種以上の RAW＋ペア JPG / RAW の無劣化 90° 回転同期）</td></tr>\n"
                "<tr><td>動画再生</td><td>同じグリッド一覧の中で直接再生</td><td>フォルダ順に MP4 / MOV / M4V をインライン再生</td></tr>\n"
                "<tr><td>セレクト＆XMP 星評価</td><td>ファイル管理、タグ、レーティング</td><td>1〜5 XMP 星評価＆6〜9 カラーラベル（Lightroom / Capture One 互換）、整理モード</td></tr>\n"
                "<tr><td>ピント＆露出チェック</td><td>基本表示・ズーム</td><td>無料の <kbd>0</kbd> 長押し 100% 拡大、<kbd>H</kbd> ヒストグラム、<kbd>J</kbd> 白飛び警告、<kbd>K</kbd> ピーキング、<kbd>A</kbd> AF 測距点</td></tr>\n"
                "<tr><td>外付けドライブ／SD カードキャッシュ</td><td>標準フォルダ読み出し</td><td>500 MB の Mac 内蔵 SSD プレビューキャッシュ＋HDD シーケンシャル読込</td></tr>\n"
                "<tr><td>向いている用途</td><td>資料画像フォルダや写真・動画混在アーカイブの俯瞰ブラウズ</td><td>撮影後のカタログ不要な高速矢印キー RAW セレクト</td></tr>\n"
                "</tbody></table>\n"
                "<h2>FlowVision（macOS）の強みと限界</h2>\n"
                "<p>FlowVision が本領を発揮するのは、フォルダ全体を視覚的に見渡したい場面です。"
                "代名詞ともいえるウォーターフォール表示は縦横比の異なる画像を不自然なトリミングなしで敷き詰められるため、"
                "ダウンロードフォルダ、デザイン資料、写真と動画が混ざるアーカイブの閲覧に非常に強力です。"
                "閲覧しながらそのままファイルの移動・コピー・リネーム・タグ付け・フォルダ横断移動も行えます。"
                "ネイティブ Swift で書かれ、GPL-3.0 ライセンスで macOS 11.0 以降という広い OS 互換性を持つ点も魅力です。</p>\n"
                "<p>一方で、撮影後の 1 枚ずつの写真セレクト——RAW をダブルクリックして 500 枚を矢印キーで駆け抜け、"
                "瞳のピントやヒストグラム・AF 測距点を確認し、XMP の星評価をそのまま Lightroom や Capture One に渡す工程——では、"
                "セレクト専用に磨かれたビューアのほうが手数が少なく済みます。</p>\n"
                "<h2>Flipic Lens（macOS）の強みと限界</h2>\n"
                '<p><a href="/ja/">Flipic Lens</a> は逆のアプローチから出発しています。1 枚の写真がウインドウいっぱいに広がり、'
                "下部に自由にスクロールできるフィルムストリップを配置。Finder で 1 枚ダブルクリックすれば <kbd>←</kbd> <kbd>→</kbd> でフォルダ全体をめくれ、"
                "<kbd>0</kbd> 長押しでカーソル位置を 100% 等倍確認、<kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> でライブ RGB ヒストグラム・白飛び警告・"
                "フォーカスピーキング・カメラ AF 測距点を重ね表示、<kbd>1</kbd>〜<kbd>5</kbd> で標準 XMP の星評価（RAW は非破壊の <code>.xmp</code> サイドカー）を付けられます。"
                "整理モードが Mac 内で連写・重複・目つぶり・ブレを自動グループ化し、500 MB の内蔵 SSD キャッシュが外付け HDD や exFAT SD カードの閲覧を高速化します。"
                f"MIT ライセンス、ダウンロード約 {SIZE}、macOS 12 以降対応です。</p>\n"
                "<p>無料版で控えめな点は、資料フォルダをウォーターフォールグリッドで眺めたり、ツリー構造でファイルを大量整理したりする用途です。"
                "その用途を無料で最初から使いたいなら FlowVision が優位です（Flipic Lens の複数フォルダ管理グリッドは任意の買い切り Pro ワークベンチに含まれます）。</p>\n"
                "<h2>FlowVision vs Flipic Lens：どちらを選ぶべきか</h2>\n"
                "<ul>"
                "<li><strong>FlowVision を選ぶべき人：</strong>写真と動画が混ざったフォルダを無料のウォーターフォール／グリッド表示で一気に俯瞰したい方、または macOS 11 / 12 をお使いの方。</li>"
                "<li><strong>Flipic Lens を選ぶべき人：</strong>1 回のダブルクリックから Windows 風に矢印キー送りし、外付けドライブの RAW を高速セレクトし、Lightroom / Capture One 向けの XMP 星評価や無料のピーキング／ヒストグラム／AF 測距点を使いたい方。</li>"
                "<li><strong>両方入れておくのも有力：</strong>どちらも無料・軽量・オープンソースのネイティブ macOS アプリでカタログへの囲い込みがありません。フォルダ俯瞰には FlowVision、ダブルクリック既定ビューアと撮影セレクトには Flipic Lens という併用も快適です。</li>"
                "</ul>\n"
                "<h2>FlowVision の公式情報とリンク</h2>\n"
                '<p>FlowVision は <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> および '
                '<a href="https://flowvision.app/">flowvision.app</a> で公開されています（GPL-3.0、macOS 11.0 以降、カメラ RAW・動画対応）。'
                'macOS 向けの広い選択肢は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> や '
                '<a href="/ja/guides/open-source-image-viewers-mac/">Mac 向けオープンソース画像ビューア7選</a> もご覧ください。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "FlowVision と Flipic Lens、macOS ではどちらが優れていますか？",
                    "動画込みのフォルダをウォーターフォールやグリッドで俯瞰したい場合（または macOS 11 / 12 環境）は FlowVision が優れています。1 枚ダブルクリックから矢印キーでめくり、100% 等倍ピント・ヒストグラム・AF 測距点を確認して Lightroom / Capture One 互換の XMP 星評価を付けたい場合は Flipic Lens が向いています。",
                ),
                (
                    "FlowVision も Flipic Lens も無料・オープンソースですか？",
                    "はい。FlowVision は GPL-3.0 の無料オープンソース、Flipic Lens のコアビューアとセレクト機能も MIT ライセンスの無料オープンソースです。",
                ),
                (
                    "FlowVision は macOS でカメラ RAW と動画に対応していますか？",
                    "はい。FlowVision はカメラ RAW とフォルダ内の動画再生に対応しています。Flipic Lens も 20 種以上のカメラ RAW と MP4 / MOV のインライン再生に対応し、さらにペア JPG+RAW の無劣化 90° 回転同期と外付けドライブ用 SSD キャッシュを備えています。",
                ),
                (
                    "ウォーターフォール表示ではなく矢印キーで写真セレクトしたい場合の FlowVision 代替は？",
                    "1 枚表示＋矢印キーのセレクト重視なら Flipic Lens が最も近いオープンソースの macOS 選択肢です。1 枚ダブルクリックして ← → でめくり、0 長押しで 100% 等倍確認、1〜5 で標準 XMP の星評価を付けられます。",
                ),
                (
                    "FlowVision と Flipic Lens で同じ写真フォルダを併用できますか？",
                    "はい。どちらのアプリも独自データベースへ写真を吸い込まず、既存の Finder フォルダをそのまま読み込むため安全に併用できます。",
                ),
            ],
        },
        # 10. /ja/guides/read-iptc-caption-mac/
        {
            "path": "/ja/guides/read-iptc-caption-mac/",
            "short": "IPTC キャプションの確認と翻訳",
            "title": "Mac で写真の IPTC キャプションを確認・オフライン翻訳する方法",
            "title_suffix": True,
            "desc": (
                "写真のキャプションは IPTC Description フィールドに保存されます。"
                "Mac のプレビュー「インスペクタ」での確認方法と、Flipic Lens で I キー閲覧＆macOS 内蔵オフライン翻訳を使う手順を解説。"
            ),
            "summary": "キャプションが格納される IPTC 規格の場所と、Mac での表示・オフライン翻訳手順",
            "published": "2026-11-14",
            "updated": UPDATED,
            "body": (
                "<p>報道写真やストック写真、編集済み画像に添えられるキャプションは、画像ファイル内部のメタデータ——IPTC Photo Metadata Standard で "
                "<strong>Description</strong> と呼ばれる項目——に保存されています。Mac では標準「プレビュー」のインスペクタで探すか、"
                "Flipic Lens で写真を開いて <kbd>I</kbd> キーを押すことで、写真情報パネルの最上部にキャプションを即座に表示できます。</p>\n"
                "<h2>写真のキャプションはどこに保存されているか</h2>\n"
                "<p>IPTC 規格では <strong>Description</strong> を「画像のキャプションを含むテキストによる説明」と定義し、UI ラベルを Caption/Description としています。"
                "XMP では <code>dc:description</code>、従来の IIM 形式では <code>2:120 Caption/Abstract</code> として記録されます"
                '（<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">IPTC Photo Metadata Standard 2025.1, Description</a>）。</p>\n'
                "<p>その隣にある <strong>Headline</strong> は「キャプションの簡潔な要約」と定義されており、Title とは別項目と明記されています"
                '（<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">Headline</a>）。'
                "これらはいずれも規格の 2 つのスキーマのうち <strong>IPTC Core</strong> に属します（もう一方は IPTC Extension："
                '<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo Metadata Standard</a>）。</p>\n'
                "<h2>macOS 標準「プレビュー」で探す方法</h2>\n"
                "<p>Apple の公式ガイドでは、プレビューのインスペクタウインドウは「ファイルサイズ、作成者名、画像解像度などの情報」を確認する場所と説明されています。"
                "写真をプレビューで開き、ツールバーの情報ボタンを押してください。インスペクタ内の「詳しい情報」で各種フォーマットの情報や撮影場所を、"
                "「キーワード」タブで付与されたキーワードを確認できます"
                '（<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">プレビューで PDF やイメージの情報を表示する</a>）。</p>\n'
                "<p>ただし Apple のガイドには個別フィールド名の一覧は記載されていないため、お手元のファイルの「詳しい情報」タブ内を順に確認する必要があります。</p>\n"
                "<h2>Flipic Lens で IPTC キャプションをすぐ読む手順</h2>\n"
                "<ol>"
                "<li>Flipic Lens で写真を開きます（矢印キーで同じフォルダの残りの写真もそのまま送れます）。</li>"
                "<li><kbd>I</kbd> キーを押して写真情報パネルを開きます。ファイルに埋め込まれた見出し（IPTC Headline）とキャプション（IPTC Description）が最上部に表示され、続いて撮影者・クレジット・著作権・撮影場所・キーワードが並びます。</li>"
                "<li><kbd>⇧I</kbd> を押すか、パネル右上の切り替えボタンで「基本」と「すべて」を切り替えられます。</li>"
                "</ol>\n"
                "<p>「すべて」モードは<strong>キャプション・クレジットと著作権・撮影・画像・場所・ファイル</strong>の 6 グループに分かれており、"
                "カラーモデル、向き、解像度、通信社の Transmission Reference（送信参照番号）まで表示されます。"
                "パネル内のテキストは自由に選択・コピーでき、キャプション内のリンクもクリック可能です。これらはすべて無料版で利用できます。</p>\n"
                "<h2>外国語のキャプションをオフライン翻訳する</h2>\n"
                "<p>キャプションの言語がアプリの表示言語と異なる場合、キャプションのすぐ下に<strong>「翻訳」</strong>ボタンが現れます。"
                "クリックすると原文を残したまま、すぐ下に訳文が表示されます。</p>\n"
                "<p>翻訳には macOS 内蔵の翻訳エンジンを使用するため、処理はすべて Mac 本体内で完結し、テキストが外部サーバーへ送信されることはありません。"
                "ある言語から初めて翻訳する際だけ、macOS が言語パックのダウンロード確認を表示します。キャプション翻訳は <strong>macOS 15 以降</strong>が必要です。</p>\n"
                "<p>毎回クリックせずに自動で翻訳したい場合は、<strong>「設定 › 表示 › 写真のキャプションを自動で翻訳」</strong>をオンにしてください（デフォルトはオフです）。</p>\n"
                "<h2>閲覧専用（編集は行いません）</h2>\n"
                '<p><a href="/ja/">Flipic Lens</a> は IPTC データの閲覧専用で、キャプションや他のメタデータの書き換えは行いません。'
                "キャプションの記述、著作権表示の変更、キーワードの追加を行うには、メタデータエディタやアセット管理ブラウザ、報道・納品向けインジェストツールをご利用ください。"
                'メタデータ編集に対応したアプリの一覧は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> で確認できます。</p>'
            ),
            "howto": [
                "Flipic Lens で写真を開く",
                "I キーを押して写真情報パネルを開き、最上部の見出し（IPTC Headline）とキャプション（IPTC Description）を確認する",
                "⇧I キーで写真情報パネルの「基本」と「すべて」を切り替える",
                "外国語のキャプションが表示されたら、下の「翻訳」ボタンをクリックする（macOS 15 以降）",
            ],
            "faq": [
                (
                    "写真のキャプションはファイルのどこに保存されていますか？",
                    "画像ファイル内のメタデータにある IPTC Description フィールド（表示名 Caption/Description）に保存されます。XMP では dc:description、旧 IIM 形式では 2:120 Caption/Abstract として格納されます。",
                ),
                (
                    "Mac で写真の説明（Description）メタデータを確認する方法は？",
                    "プレビューでは写真を開いてツールバーの情報ボタンからインスペクタを開き、「詳しい情報」タブを確認します。Flipic Lens なら I キーを押すだけで、写真情報パネルの最上部にキャプションが表示されます。",
                ),
                (
                    "Flipic Lens で IPTC キャプションを編集できますか？",
                    "いいえ。Flipic Lens は IPTC データの読み取り専用で編集は行いません。キャプションを書き換える場合は IPTC 書き込み対応のツール（Adobe Bridge・Photo Mechanic・ApolloOne など）をお使いください。",
                ),
                (
                    "キャプションを翻訳するとき、文章は外部サーバーに送信されますか？",
                    "送信されません。macOS 内蔵の翻訳機能を使って Mac 上でローカル処理されます。初めて使う言語のときだけ macOS が言語データのダウンロード確認を行います（macOS 15 以降が必要）。",
                ),
                (
                    "IPTC キャプションの閲覧と翻訳は有料 Pro 機能ですか？",
                    "いいえ。写真情報パネル、IPTC キャプション表示、macOS 内蔵オフライン翻訳はいずれも無料版に含まれています。",
                ),
            ],
        },
        # 11. /ja/guides/view-raw-files-mac/
        {
            "path": "/ja/guides/view-raw-files-mac/",
            "short": "Mac で RAW ファイルを高速表示",
            "title": "Mac でカメラ RAW ファイルを高速表示・セレクトする方法（ARW / CR3 / NEF / RAF）",
            "title_suffix": True,
            "desc": (
                "Mac で ARW・CR3・NEF・RAF・DNG などのカメラ RAW フォルダをカタログ不要で矢印キー閲覧。"
                "0 長押しで 100% 等倍ピント確認、1〜5 星評価、同名 RAW+JPG ペアの扱いまで解説。"
            ),
            "summary": "RAW フォルダを取り込みなしで開き、矢印キー送りと等倍ピント確認を行う手順",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>撮影した RAW ファイルを Mac や外付けドライブのフォルダへコピーし、Flipic Lens でそのフォルダを開いて任意の 1 枚をダブルクリックすれば、"
                "<kbd>←</kbd> <kbd>→</kbd> キーだけでフォルダ全体をテンポよくめくれます。取り込み作業もカタログ作成も不要です。"
                "Flipic Lens は Sony <code>ARW</code>、Canon <code>CR2</code> / <code>CR3</code>、Nikon <code>NEF</code>、"
                "Fujifilm <code>RAF</code>、汎用 <code>DNG</code> など主要なカメラ RAW 形式に幅広く対応しています。</p>\n"
                "<h2>クイックルックとフォルダ対応ビューアの違い</h2>\n"
                "<p>数枚のファイルをさっと確認するだけなら macOS 標準のクイックルックも手軽です。Finder でファイルを選んで <kbd>Space</kbd> を押し、"
                "矢印キーで選択した範囲を送れます。ただし閲覧できるのは「そのとき選択したファイルだけ」で、フォルダ全体ではありません。</p>\n"
                "<p>またクイックルックは一時的なプレビューなので、ウインドウを閉じると選択状態がリセットされます。"
                "フォルダ対応ビューアなら開いた位置をそのまま保てるため、途中で休憩を挟んでも続きから確認できます。</p>\n"
                "<p>1 枚目の写真から順にフォルダ全体を見ていきたいときはフォルダ対応ビューアが圧倒的に快適です。"
                "Flipic Lens はフォルダそのものを読むため、「次の写真」は選択順ではなくフォルダ内の自然な並び順になります"
                '（プレビューやクイックルックの挙動については <a href="/ja/guides/mac-preview-next-image/">Mac プレビューで次の写真に進む方法</a> を参照）。'
                "ファイル名・撮影日時・変更日・ファイルサイズなど並べ替えもその場で切り替えられます。</p>\n"
                "<h2>星評価の前に 100% 等倍でピントを確認する</h2>\n"
                "<p>被写体の瞳や細部にカーソルを合わせて <kbd>0</kbd> を長押しすると、その位置を中心に 100% 等倍拡大します。キーを離せば全体表示に戻ります。"
                "<kbd>I</kbd> でカメラ・レンズ・シャッター速度・絞り・ISO・撮影日時を確認でき、似たカットで迷ったら <kbd>C</kbd> で 2 枚並び、"
                "<kbd>⇧C</kbd> で 4 枚並びの比較へ切り替えられます。</p>\n"
                "<p>連写を 1 枚ずつ行ったり来たりしながら記憶を頼りに比べるより、並べて見るほうがはるかに確実です。"
                "比較ビューでは拡大倍率と表示位置が同期するため、瞳のピントや微妙な表情差を一目で判定できます。</p>\n"
                "<p>決まったら <kbd>1</kbd>〜<kbd>5</kbd> で星評価、<kbd>P</kbd> で採用マークを付けます。"
                "評価は標準 XMP として保存され、JPEG・HEIC・TIFF はファイル内部へ、独自カメラ RAW は同名の <code>.xmp</code> サイドカーへ書き込まれます。"
                "RAW ファイル本体には一切変更を加えません。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens でカーソル位置を 100% 等倍表示してピント確認している画面" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>0 キー長押しでカーソル位置を 100% 等倍ピント確認、離せば全体表示に戻ります。</figcaption></figure>\n"
                "<h2>シンプルな RAW セレクトのルーティン</h2>\n"
                "<ol>"
                "<li>SD カードからフォルダへコピーします（この段階ではリネーム不要です）。</li>"
                '<li><a href="/ja/">Flipic Lens</a> でフォルダを開いて 1 枚目から矢印キーでめくり、甘そうに見えるカットだけ <kbd>0</kbd> で等倍確認します。</li>'
                "<li>残す写真に <kbd>1</kbd>〜<kbd>5</kbd> の星評価を付け、現像したい写真に <kbd>P</kbd> マークを入れてから、不要カットを整理します。</li>"
                "</ol>\n"
                "<h2>同名の RAW と JPG を同時記録している場合</h2>\n"
                "<p>カメラで RAW+JPG 同時記録を設定している場合、無料版では 2 枚として表示されますが、星評価・削除・移動・書き出しはペアとして連動し、"
                "整理モードでも 1 カットとしてカウントされます。Pro 版では「JPG と RAW をまとめて表示」オンでペアを 1 枚に統合でき、"
                "<kbd>V</kbd> キー（または 1.0.87 以降、上部中央の RAW+JPG バッジをクリック）でその場のズーム位置を保ったまま RAW と JPG を瞬時に切り替えられます。</p>\n"
                '<p>連写の比較テクニックは <a href="/ja/guides/compare-photos-side-by-side-mac/">Mac で似た写真を並べて比較する方法</a> をご覧ください。'
                "Flipic Lens を既定のビューアにしたい場合は、設定（<kbd>⌘,</kbd>）で「デフォルトのビューアにする」をクリックするだけで一般的な画像形式とカメラ RAW を一括関連付けできます。</p>\n"
                '<p>他の選択肢も比べるなら <a href="/ja/guides/open-source-image-viewers-mac/">Mac 向けオープンソース画像ビューア7選</a>、'
                '撮影 1 本まるごとのセレクト手順は <a href="/ja/guides/cull-photos-on-mac/">Mac でイベント写真数百枚を高速セレクトする手順</a> が参考になります。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Flipic Lens でカメラ RAW を閲覧すると元ファイルが書き換わりますか？",
                    "いいえ。閲覧は読み取り専用です。各社独自 RAW に星評価を付けても同名の .xmp サイドカーに保存されるため、RAW ファイル本体は変更されません。",
                ),
                (
                    "同時記録の RAW と JPG を 1 枚にまとめて表示できますか？",
                    "無料版では 2 枚表示になりますが、星評価・削除・移動・書き出しはペア単位で連動します。Pro 版ではペアを 1 枚に統合でき、V キーや上部バッジのクリックで RAW と JPG を切り替えられます。",
                ),
                (
                    "Flipic Lens はどのカメラ RAW 形式を開けますか？",
                    "Sony ARW、Canon CR2 / CR3、Nikon NEF、Fujifilm RAF、DNG をはじめ主要なカメラ RAW に対応しています。macOS がデコードできる他の RAW 形式も基本的にそのまま開けます。",
                ),
            ],
        },
        # 12. /ja/guides/irfanview-for-mac/
        {
            "path": "/ja/guides/irfanview-for-mac/",
            "short": "IrfanView の Mac 無料代替",
            "title": "IrfanView / Honeyview の Mac 版はある？Windows 風に使える無料代替ビューア",
            "title_suffix": True,
            "desc": (
                "IrfanView や Honeyview は Windows 専用です。Mac に乗り換えて矢印キーのフォルダ送りやマウスホイール拡大が恋しい方向けに、"
                "Flipic Lens・XnView MP・qView の3本と Mac 特有の操作差を解説。"
            ),
            "summary": "公式の Mac 版はなし。操作感と目的に合わせたネイティブ代替アプリ3選",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>Windows の IrfanView、Honeyview、そして標準の Windows フォトは、どれも同じ心地よいルールで動きます。"
                "「画像を 1 枚開く → 矢印キーでフォルダ内をめくる → マウスホイールで拡大縮小」。"
                "ところが Mac 標準のプレビューはそのように動かないため、Windows から乗り換えた方が最初につまずくポイントになっています。</p>\n"
                "<h2>IrfanView や Honeyview の Mac 公式版はありますか？</h2>\n"
                "<p>ありません。IrfanView は公式には Windows 専用であり、Bandisoft の Honeyview も Windows 専用です。"
                "ネット上で「IrfanView for Mac」などと称して配布されているものは別アプリか、Windows 版を Wine で強引に包んだ非公式パッケージであるため、"
                "出所不明のインストーラには十分ご注意ください。</p>\n"
                "<h2>Mac でネイティブに動く無料代替ビューア 3 選</h2>\n"
                f'<p><strong><a href="/ja/">Flipic Lens</a>：</strong>無料・オープンソース（MIT）、約 {SIZE} の Mac ネイティブアプリ。'
                "1 枚ダブルクリックして <kbd>←</kbd> <kbd>→</kbd> でフォルダ全体をめくれ、デフォルトでマウスホイール拡大縮小に対応、"
                "<kbd>0</kbd> 長押しでカーソル位置を 100% 等倍表示できます。すべてのショートカットを自由に割り当て直せるうえ、"
                "Mos などでホイール方向を反転させている場合も設定から拡大方向を切り替えられます。</p>\n"
                "<p><strong>XnView MP：</strong>個人利用無料のクロスプラットフォーム多機能ビューア＆ブラウザ。大量の形式変換やメタデータ編集に強い一方、画面はやや賑やかです。</p>\n"
                "<p><strong>qView：</strong>画像表示だけに徹した超ミニマルなオープンソースビューア。余計な UI を一切省いた設計です。</p>\n"
                "<h2>Windows から Mac へ移行したときに挙動が違う 3 つの点</h2>\n"
                "<ul>"
                "<li><strong>既定のビューア設定：</strong>Flipic Lens なら設定画面の「デフォルトのビューアにする」を押すだけで主要画像形式と RAW を一括登録できます。</li>"
                "<li><strong>写真の削除：</strong>Mac では Delete（BackSpace）キー単体ではなく、<kbd>⌘⌫</kbd> でゴミ箱へ移動するのが標準操作です（Flipic Lens では設定でショートカット変更も可能）。</li>"
                "<li><strong>スクロール方向：</strong>macOS の「ナチュラルスクロール」は Windows と上下が逆です。システム設定で変えるか、マウスだけ反転できる無料ツール Mos を使うのが定番です。</li>"
                "</ul>\n"
                '<p>macOS 標準のプレビューやクイックルックで矢印キーが効かない仕組みについては '
                '<a href="/ja/guides/mac-preview-next-image/">Mac のプレビューで次の写真に進めない原因と対処法3選</a>、'
                '他の選択肢も含めた一覧は <a href="/ja/compare/">Mac 写真ビューア・セレクトソフト比較一覧</a> をご覧ください。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="Flipic Lens でカーソル位置を中心に 100% 等倍拡大している画面" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>0 キーを長押しすればカーソル位置を 100% 等倍表示、離せば全体表示に戻ります。</figcaption></figure>"
            ),
            "howto": [],
            "faq": [
                (
                    "IrfanView や Honeyview の Mac 公式版はリリースされていますか？",
                    "いいえ。どちらも公式には Windows 専用です。Mac で快適に使うなら Flipic Lens・XnView MP・qView といったネイティブの macOS アプリを選ぶほうが安全で軽快です。",
                ),
                (
                    "Mac でマウスホイールによる拡大縮小と矢印キー送りを同時に使えますか？",
                    "はい。Flipic Lens は標準状態で「1 枚ダブルクリック → ← → でフォルダ送り → マウスホイールでカーソル位置を中心に拡大縮小」が動作します。ホイールの向きも設定で反転できます。",
                ),
                (
                    "Windows のように 1 キーだけで写真をゴミ箱へ送ることはできますか？",
                    "macOS 標準の削除は ⌘⌫ ですが、Flipic Lens の「設定 › ショートカット」を使えば、ゴミ箱へ移動するキーも含め好みのキーボード操作へカスタマイズできます。",
                ),
            ],
        },
        # 13. /ja/guides/batch-convert-heic-to-jpg-mac/
        {
            "path": "/ja/guides/batch-convert-heic-to-jpg-mac/",
            "short": "HEIC を JPG に一括変換",
            "title": "Mac で iPhone の HEIC 写真を JPG に一括変換する4つの無料方法",
            "title_suffix": True,
            "desc": (
                "iPhone の HEIC 写真を Mac で無料のまま JPG に一括変換する4つの方法："
                "Finder クイックアクション、プレビュー書き出し、ターミナル sips コマンド、Flipic Lens フォルダ一括変換を比較。"
            ),
            "summary": "Finder クイックアクション、プレビュー、sips コマンド、フォルダまるごと一括変換の4手順",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>iPhone で撮った写真は標準で容量の小さい <code>HEIC</code> 形式で保存されますが、Windows PC や Web の応募フォーム、"
                "古いアプリでは開けないことがよくあります。Mac なら有料ソフトを買わなくても無料で JPG に一括変換できます。"
                "違いは「一度にさばける枚数」と「手数の少なさ」です。</p>\n"
                "<h2>1. Finder のクイックアクション「画像を変換」</h2>\n"
                "<ol>"
                "<li>Finder で変換したい HEIC ファイルを選択します。</li>"
                "<li>Control＋クリック（右クリック）し、<strong>「クイックアクション › 画像を変換」</strong>を選びます。</li>"
                "<li>フォーマットを <strong>JPEG</strong>、イメージサイズを <strong>実際のサイズ</strong> にして「JPEG に変換」をクリックします。</li>"
                "</ol>\n"
                "<p>同じフォルダに元のファイルと並んで JPG が作成されます。macOS 12 以降に標準搭載されており、数十枚程度なら最短です。</p>\n"
                "<h2>2. プレビューからまとめて書き出す</h2>\n"
                "<p>対象写真をまとめてプレビューで開き、サイドバーのサムネイルを全選択（<kbd>⌘A</kbd>）したうえで、"
                "<strong>「ファイル › 選択中のイメージを書き出す…」</strong>を選び、オプションでフォーマットを JPEG に指定します。</p>\n"
                "<h2>3. ターミナルの <code>sips</code> コマンド（数千枚向け）</h2>\n"
                '<pre><code>mkdir -p jpg &amp;&amp; for f in *.HEIC *.heic; do [ -e "$f" ] &amp;&amp; sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                "<p>写真のフォルダ内で実行すると、<code>jpg</code> サブフォルダに一括出力されます。追加インストール不要で数千枚でも安定して処理できます。</p>\n"
                "<h2>4. Flipic Lens：フォルダ全体を品質指定で一括変換</h2>\n"
                "<ol>"
                '<li><a href="/ja/">Flipic Lens</a> で写真フォルダを開きます。</li>'
                "<li>メニューから<strong>「ツール › 形式を一括変換…」</strong>を選ぶか、<kbd>⇧⌘C</kbd> を押します。</li>"
                "<li>出力形式に JPEG を選び、画質（必要に応じて長辺リサイズやファイルサイズ上限、GPS 削除も指定可）を設定して開始します。進捗シートで残り枚数を確認しながら途中キャンセルも可能です。</li>"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="JPEG・PNG・HEIC に対応した Flipic Lens の形式一括変換ダイアログ" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>変換後のファイルはサブフォルダに出力され、元の HEIC ファイルはそのまま残ります。</figcaption></figure>\n"
                '<p>カメラ RAW の閲覧やセレクトもあわせて行う場合は <a href="/ja/guides/view-raw-files-mac/">Mac でカメラ RAW ファイルを高速表示・セレクトする方法</a> もご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens で変換したい HEIC 写真が入ったフォルダを開く",
                "メニューの「ツール › 形式を一括変換…」（⇧⌘C）を開く",
                "出力形式に JPEG を選び、画質を設定して一括変換を開始する",
            ],
            "faq": [
                (
                    "HEIC を JPG に一括変換すると元の HEIC ファイルは削除されますか？",
                    "いいえ。Finder のクイックアクション、プレビュー、sips コマンド、Flipic Lens のいずれを使っても元の HEIC ファイルはそのまま残り、変換後の JPG が新しく作成されます。",
                ),
                (
                    "Flipic Lens で一括変換すると撮影日時やカメラの EXIF 情報は残りますか？",
                    "はい。通常の形式変換では撮影情報（EXIF）が保持されます。SNS 提出などで位置情報やカメラのシリアル番号を消したい場合だけ、オプションで GPS 削除やシリアル番号削除を有効にできます。",
                ),
                (
                    "数百〜数千枚の iPhone 写真を一括変換するとき、どの方法が一番確実ですか？",
                    "コマンド操作に慣れているなら sips、GUI で画質や長辺サイズを指定しつつ進捗バーを見ながら安全に処理したいなら Flipic Lens の「形式を一括変換（⇧⌘C）」が便利です。数十枚なら Finder のクイックアクションが手軽です。",
                ),
            ],
        },
        # 14. /ja/guides/check-focus-histogram-zebra-mac/
        {
            "path": "/ja/guides/check-focus-histogram-zebra-mac/",
            "short": "ヒストグラム・ピーキング・AF 測距点",
            "title": "Mac でヒストグラム・白飛び警告・フォーカスピーキング・AF 測距点を無料確認する方法",
            "title_suffix": True,
            "desc": (
                "Lightroom へ取り込む前に Mac でライブ RGB ヒストグラム（H）、白飛び・黒つぶれゼブラ（J）、"
                "フォーカスピーキング（K）、カメラ AF 測距点（A）を無料確認する手順を解説。"
            ),
            "summary": "Lightroom 取り込み前に H / J / K / A の 4 オーバーレイで露出とピントを検査",
            "published": "2026-11-23",
            "updated": UPDATED,
            "body": (
                "<p>サムネイルの見た目だけでセレクトしていると、わずかに前ピンになったカットや白飛びして階調が戻らないカットが"
                "そのまま現像カタログに入り込んでしまいます。かといって露出とピントを確かめるためだけに全枚数を Lightroom へ取り込むのは時間のロスです。"
                '<a href="/ja/">Flipic Lens</a> なら、フォルダを開いた単体ビューアのまま <kbd>H</kbd>・<kbd>J</kbd>・<kbd>K</kbd>・<kbd>A</kbd> を押すだけで'
                "本格的な画質検査を行えます。これら 4 つのオーバーレイはすべて完全無料です。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="RGB ヒストグラム、赤い白飛びゼブラ、シアンのフォーカスピーキング、緑のカメラ AF 測距点を同時表示した Flipic Lens 単体ビューア" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>フォルダ直読みのままライブ RGB ヒストグラム（H）、白飛び・黒つぶれゼブラ（J）、シアン色のフォーカスピーキング（K）、カメラ AF 測距点（A）を表示。</figcaption></figure>\n"
                "<h2>ワンキーで呼び出せる 4 つの検査オーバーレイ</h2>\n"
                "<table><thead><tr><th>キー</th><th>オーバーレイ</th><th>写真セレクトでの役立ち方</th></tr></thead><tbody>\n"
                "<tr><td><kbd>H</kbd></td><td>ライブ RGB＆輝度ヒストグラム</td><td>RGB と輝度の分布に加え、シャドウ黒つぶれ率（<code>S %</code>）とハイライト白飛び率（<code>H %</code>）を数値表示。明るい画面設定に惑わされず露出を確認できます。</td></tr>\n"
                "<tr><td><kbd>J</kbd></td><td>白飛び・黒つぶれゼブラ警告</td><td>白飛び領域を赤い斜線、黒つぶれ領域を青で重ね表示。ウェディングドレス・青空・雪面の飛びを一瞬で発見できます。</td></tr>\n"
                "<tr><td><kbd>K</kbd></td><td>フォーカスピーキング</td><td>コントラストが高くピントが合っている輪郭をシアンで強調。連写の中でピントが瞳・耳・背景のどこにあるか一目で分かります。</td></tr>\n"
                "<tr><td><kbd>A</kbd></td><td>カメラ AF 測距点枠</td><td>撮影時にカメラが記録した AF 測距点フレームを重ね表示。AF の外し（ピン外れ）と手ブレ・被写体ブレを切り分けやすくなります。</td></tr>\n"
                "</tbody></table>\n"
                "<h2>読み取り対応の AF 測距点メタデータ</h2>\n"
                "<p>Flipic Lens は標準メタデータとカメラメーカー独自メタデータの双方を読み取り、写真を 90° 回転してもすべてのオーバーレイ位置を正確に追従させます。</p>\n"
                "<ul>\n"
                "<li>標準 EXIF <code>SubjectArea</code></li>\n"
                "<li>XMP <code>mwg-rs:Regions</code></li>\n"
                "<li>Sony MakerNotes（<code>0x2027</code> フォーカス位置）</li>\n"
                "<li>Fujifilm MakerNotes（<code>0x1023</code> フォーカス座標）</li>\n"
                "</ul>\n"
                "<h2>100% 等倍確認・複数枚比較との組み合わせ</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>0</kbd> キー長押し：</strong>緑の AF 測距点枠や被写体の瞳にカーソルを合わせて <kbd>0</kbd> を長押しすれば、その位置を 100% 等倍表示。離すと即座に全体表示へ戻ります。</li>\n"
                '<li><strong><kbd>C</kbd> / <kbd>⇧C</kbd> 並べて比較：</strong>2 枚または 4 枚を同期ズーム＆移動で横並び比較できます。大量連写をさばく場合は <a href="/ja/pro/">Pro ワークベンチ</a>で最大 9 枚を同一画面で比較しながら、選択枠に連動する写真情報カードと RGB ヒストグラムを確認できます。</li>\n'
                "<li><strong>クイック並べ替え（<kbd>⇅</kbd>）＆フィルムストリップ操作：</strong>右上バーから即座に並べ替え順を切り替え、下部フィルムストリップをスクロールして狙いのカットへスムーズに移動できます。</li>\n"
                "</ul>\n"
                '<p>あわせて <a href="/ja/guides/view-raw-files-mac/">Mac でカメラ RAW ファイルを高速表示する方法</a> や '
                '<a href="/ja/guides/compare-photos-side-by-side-mac/">Mac で似た写真を並べて比較する方法</a> もご覧ください。</p>'
            ),
            "howto": [
                "撮影フォルダ内の任意の RAW または JPEG をダブルクリックして Flipic Lens で開く",
                "H キーでライブ RGB・輝度ヒストグラム、J キーで赤・青の白飛び／黒つぶれゼブラ警告を表示する",
                "K キーでシアンのフォーカスピーキング、A キーでカメラ記録の AF 測距点枠を重ねて確認する",
                "被写体にカーソルを合わせて 0 を長押しして 100% 等倍ピントを最終確認し、採用カットに 1〜5 の XMP 星評価を付ける",
            ],
            "faq": [
                (
                    "ヒストグラム・フォーカスピーキング・白飛び警告・AF 測距点は無料ですか？",
                    "はい。単体ビューアの 4 つの検査オーバーレイ（H・J・K・A）はすべて完全無料で、オープンソースコアに含まれています。",
                ),
                (
                    "カメラの RAW ファイルでも動作しますか？",
                    "はい。ヒストグラム・白飛びゼブラ・フォーカスピーキングは表示画像からリアルタイム計算され、AF 測距点は RAW ヘッダの EXIF や Sony / Fujifilm MakerNotes をファイルを変更せず直接読み取ります。",
                ),
                (
                    "A キーを押しても AF 測距点枠が出ない写真があるのはなぜですか？",
                    "マニュアルフォーカス（MF）で撮影した写真、AF 座標を記録しない一部機種、または書き出し時に MakerNotes が削除された画像には AF 座標が存在しません。Flipic Lens は推測で偽の枠を出さないため、その場合はフォーカスピーキング（K）と 0 長押しの 100% 等倍確認をご利用ください。",
                ),
                (
                    "これらのオーバーレイをオンにすると矢印キー送りが遅くなりませんか？",
                    "遅くなりません。オーバーレイの解析はメインスレッド外の非同期処理で行われ、次へ送り続けると古いフレームの計算は即座にキャンセルされます。",
                ),
            ],
        },
        # 15. /ja/guides/compare-photos-side-by-side-mac/
        {
            "path": "/ja/guides/compare-photos-side-by-side-mac/",
            "short": "写真を並べてピント比較",
            "title": "Mac で似た写真・連写を並べて比較する方法（2枚・4枚同期ズームでピント確認）",
            "title_suffix": True,
            "desc": (
                "Mac で似た写真や連写カットを 2 枚（C）・4 枚（⇧C）並べて比較する無料手順。"
                "ズームと移動を同期させて瞳のピントや微妙な表情差を見極め、比較画面のまま星評価・採用マーク・削除ができます。"
            ),
            "summary": "2枚または4枚を並べて表示し、同期ズーム＆パンでピントと表情を見比べる方法",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="Flipic Lens で白鳥の連写 2 枚を同じ箇所に等倍拡大して並べ比較している画面：左はシャープで右はピンボケ" width="1600" height="1075" fetchpriority="high">\n'
                '<p>Mac で似た写真を並べて比較するには、<a href="/ja/">Flipic Lens</a> で <kbd>C</kbd> キーを押します。'
                "上の画面のように 2 枚の写真が同じ倍率で横に並ぶため、どちらのピントが甘いか（右側のカット）が一目瞭然になります。</p>\n"
                "<p>フォルダを Flipic Lens で開き、比較したい連写の 1 枚目を表示して <kbd>C</kbd> を押すと 2 枚並び、"
                "<kbd>⇧C</kbd> を押すと 4 枚並びになります。デフォルトでズーム倍率とドラッグ移動が全枠で同期するため、"
                "どの写真でも同じ場所をぴったり見比べられます。</p>\n"
                "<h2>2 枚比較と 4 枚比較の使い分け</h2>\n"
                "<p><strong>2 枚比較（<kbd>C</kbd>）</strong>は、連写の最終候補 2 枚からベスト 1 枚を決めるときに最適です。"
                "「片方は瞳がシャープ、もう片方は表情が良い」といった微妙なトレードオフを並べて判断できます。"
                "<strong>4 枚比較（<kbd>⇧C</kbd>）</strong>は、少し手前の段階で数カットの連写全体を俯瞰して候補を絞りたいときに役立ちます。</p>\n"
                "<p>コツは「評価する前に並べて比べる」ことです。隣を見ずに 1 枚目に星を付けてしまうと、"
                "ベストだからではなく最初に見たからという惰性で残してしまいがちになります。</p>\n"
                "<p>比較ビューはあくまで選別のための画面であり、画像を結合したり別コピーを作ったりはしません。"
                "フォルダ内の元ファイルをそのまま見ている状態なので、比較しながら直接星評価やゴミ箱移動を行えます。</p>\n"
                "<h2>フレーム間でピントを正確にチェックする操作</h2>\n"
                "<p><kbd>0</kbd> を押すとカーソル位置を中心に 100% 等倍拡大します。各ペインが同期しているため、拡大しても同じ位置が揃ったまま保たれます。"
                "構図が少しずれていて片方の写真だけ位置を微調整したいときは、<kbd>⌥</kbd>（Option）キーを押しながらドラッグしてください。"
                "<kbd>⇧L</kbd> を押すと同期のオン／オフをいつでも切り替えられます。</p>\n"
                "<p><kbd>←</kbd> <kbd>→</kbd> でフォルダ内を移動して次のペア・セットへ進めます。採用カットが決まったら "
                "<kbd>1</kbd>〜<kbd>5</kbd> で星評価、<kbd>P</kbd> で採用マーク、ボツは <kbd>⌘⌫</kbd> でゴミ箱へ移せます。</p>\n"
                "<h2>シンプルな並べて比較ルーティン</h2>\n"
                "<ol>"
                "<li>フォルダを開き、似た連写の先頭フレームまで移動します。</li>"
                "<li><kbd>C</kbd>（2 枚）または <kbd>⇧C</kbd>（4 枚）を押し、<kbd>0</kbd> で瞳のピントを確認します。</li>"
                "<li>ベストカットに星評価を付け、<kbd>→</kbd> で次の連写へ進んで同じ手順を繰り返します。</li>"
                "</ol>\n"
                "<h2>並べて比較が特に威力を発揮するシーン</h2>\n"
                "<p>瞬き、わずかな顔の向き、瞳ではなく耳にピントが抜けた連写など、1 枚ずつ切り替えて記憶で比べるのが難しい場面で効果絶大です。"
                "同じ拡大率で並べるだけで差がはっきり見えます。</p>\n"
                "<p>集合写真で「全員が目を開けていて、よそ見していない 1 枚」を探す作業にもぴったりです。"
                "短い連写なら 4 画面で十分見渡せ、長い連写は先にざっくりめくって候補に星を付けてから並べるとスムーズです。</p>\n"
                "<p>並べて比較機能は、閲覧・星評価・マーク・絞り込み・書き出し・整理モードとあわせて完全無料です。"
                'イベント写真全体のセレクト手順は <a href="/ja/guides/cull-photos-on-mac/">Mac でイベント写真数百枚を高速セレクトする手順</a>、'
                'RAW ワークフローは <a href="/ja/guides/view-raw-files-mac/">Mac でカメラ RAW ファイルを高速表示する方法</a>、'
                '他のオープンソース選択肢は <a href="/ja/guides/open-source-image-viewers-mac/">Mac 向けオープンソース画像ビューア7選</a> をご覧ください。</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Flipic Lens の並べて比較機能は無料で使えますか？",
                    "はい。2 枚比較（C）および 4 枚比較（⇧C）は、閲覧・星評価・マーク・絞り込み・書き出し・整理モードと同様に完全無料です。",
                ),
                (
                    "3 枚以上を同時に比較することもできますか？",
                    "無料版では C で 2 枚、⇧C で 4 枚を同期比較できます。さらに多くの連写を一度に見比べたい場合は、Pro ワークベンチで 2〜9 枚の多画面比較にも対応しています。",
                ),
                (
                    "1 枚だけ表示位置がずれて動いてしまったときはどうすればいいですか？",
                    "Option（⌥）キーを押しながらドラッグするとその 1 枠だけ位置を微調整できます。同期自体を切り替えたいときは ⇧L キーでオン／オフできます。",
                ),
            ],
        },
        # 16. /ja/guides/mac-photo-collage-maker-grid-freeform/
        {
            "path": "/ja/guides/mac-photo-collage-maker-grid-freeform/",
            "short": "写真コラージュ・自由配置",
            "title": "Mac 写真コラージュ＆結合：グリッド・長画像・自由配置",
            "title_suffix": False,
            "desc": (
                "Macで高画質の写真コラージュや縦長・横長連結を無料作成。"
                "Proのフリーフォームキャンバスでは背景を動かさず部分グリッド・⌘Gグループ化・自動保存に対応。"
            ),
            "summary": "テンプレートグリッド・ロングストリップ・部分グリッド対応のフリーフォームキャンバス",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>一般的なコラージュアプリはカメラのオリジナル写真を Web 画質へ圧縮したり、決め打ちの枠に押し込めたりしがちです。"
                "かといって数枚のベストショットをアルバム見開きに並べるためだけに InDesign や Photoshop を立ち上げるのは大げさです。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong> に組み込まれた <strong>コラージュスタジオ</strong>'
                "（ツール › コラージュスタジオ、v1.0.94 以降は「最近のコラージュ」にローカル下書きを自動保存）は、"
                "Mac で写真をセレクトした流れのまま高解像度で組版・書き出しできるよう設計されています。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="和紙風背景、2×2 部分グリッドグループ、ピクセル単位の間隔・枠線・整列コントロール、再利用可能な出力ボックスを表示した Flipic Lens コラージュスタジオ" width="1600" height="1018" loading="lazy" decoding="async">'
                "<figcaption>フリーフォームキャンバスでは 4 枚の写真を範囲選択して背景や他の写真を動かさずに 2×2 部分グリッドへ整列し、⌘G でグループ化、ピクセル間隔や枠線を調整して出力ボックスに再利用グループとして保存できます。</figcaption></figure>\n"
                "<h2>撮影後ワークフローに合う 3 つの作成モード</h2>\n"
                "<table><thead><tr><th>モード</th><th>向いている用途</th><th>主な機能</th><th>無料 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>テンプレートグリッド</td><td>Instagram カルーセル、4 面・9 面セレクト確認、均等グリッド</td><td>ピクセル単位の余白・間隔指定、白黒の細枠、角丸、ドロップシャドウ</td><td>無料（フル解像度書き出し対応）</td></tr>\n"
                "<tr><td>ロングストリップ</td><td>縦スクロールの写真エッセイ、パノラマ連作、横長ストリップ</td><td>縦方向・横方向の連結、余白・間隔の統一、オリジナル解像度を落とさず出力</td><td>無料</td></tr>\n"
                '<tr><td>フリーフォームキャンバス</td><td>ウェディングアルバム見開き、カスタム背景ポスター、大小混在レイアウト</td><td>範囲選択からの <code>2×2</code> / <code>3×2</code> / <code>3×3</code> 部分グリッド化、<code>⌘G</code> グループ、枠内ダブルクリックでトリミング／差し替え、再利用できる出力ボックス、ローカル背景ライブラリ</td><td><a href="/ja/pro/">Pro</a>（7日間無料トライアル付き）</td></tr>\n'
                "</tbody></table>\n"
                "<h2>フリーフォームキャンバスで思い通りに素早く組める 4 つの理由</h2>\n"
                "<ol>\n"
                "<li><strong>キャンバス上の一部の写真だけを部分グリッド化：</strong>カスタム背景と 10 枚の写真を配置した状態から、4 枚だけをドラッグで囲んで <code>2×2</code>（または「メイン 1 枚 + サブ 3 枚」などのスマート提案）をクリック。背景や周囲の写真を一切動かさず、選んだ 4 枚だけが編集可能なグリッドグループに揃います。</li>\n"
                "<li><strong>ダブルクリックで枠内の拡大移動・写真差し替え：</strong>フレーム枠と写真トリミングは独立して動作します。スクロールで拡大縮小、ドラッグで構図調整、写真ボックスから別の写真をドロップすれば枠サイズ・角丸・枠線を保ったまま差し替えられます。</li>\n"
                "<li><strong>InDesign 風のグループ化・スナップ・等間隔整列：</strong><kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd> でグループ化・解除、<kbd>⌘A</kbd> で全選択、<kbd>Space+ドラッグ</kbd> でキャンバス移動、<kbd>⌘0</kbd> で全体表示へリセット。ドラッグ中は等間隔スナップガイドでピタッと揃います。</li>\n"
                "<li><strong>再利用できる出力ボックス＆ローカル下書き自動保存：</strong>完成した見開きや複数写真グループを出力ボックスへ保存しておけば、あとからラスター画像ではなく編集可能なグループのまま引き出して再利用できます。開いている下書きはセッションをまたいで Mac に自動保存され、出力ボックスを整理しても保存済みレイアウトの書き出しには影響しません。</li>\n"
                "</ol>\n"
                '<p>写真を選んでそのまま紙面や PDF コンタクトシートに出力したい場合は、無料の <a href="/ja/guides/print-multiple-photos-one-page-contact-sheet-mac/">一括印刷＆PDF コンタクトシート（⌘P）</a> もあわせてご活用ください。</p>'
            ),
            "howto": [
                "Flipic Lens のビューアまたはワークベンチで写真を選び、「ツール › コラージュスタジオ」を開く",
                "標準グリッドや縦・横ロングストリップを作る場合はテンプレートグリッドまたはロングストリップを選択してフル解像度で書き出す",
                "Pro のフリーフォームキャンバス（7日間無料トライアル対象）へ切り替え、背景ライブラリからローカルフォルダ／画像を追加する",
                "複数枚を範囲選択して 2×2 や 3×3 の部分グリッドを適用し、⌘G でグループ化・出力ボックス保存して高画質出力する",
            ],
            "faq": [
                (
                    "コラージュスタジオの無料機能と Pro 版の違いは何ですか？",
                    "標準テンプレートグリッド、縦・横ロングストリップ、ピクセル単位の余白・枠線調整、フル解像度書き出しは無料で使えます。Pro 版ではフリーフォームキャンバス、選択範囲だけの部分グリッド、⌘G 編集グループ、ローカル背景ライブラリ、再利用可能な出力ボックスが解放され、初回は 7 日間の無料トライアルで試せます。",
                ),
                (
                    "作業途中でウインドウやアプリを閉じてもコラージュの下書きは消えませんか？",
                    "はい、消えません。v1.0.94 以降はレイアウト状態がローカルに自動保存されるため、「最近のコラージュ」から配置・トリミング・グループ・背景そのままですぐに作業を再開できます。",
                ),
                (
                    "自分のスタジオで使っている背景素材フォルダを背景ライブラリに登録できますか？",
                    "はい。背景ライブラリタブの「+ フォルダを追加」または「+ 画像を追加」から登録できます。macOS のアクセス権ブックマークを永続保存するため、起動し直すたびにフォルダ許可を求められることはありません。",
                ),
            ],
        },
        # 17. /ja/guides/check-shutter-count-serial-copyright-proof-mac/
        {
            "path": "/ja/guides/check-shutter-count-serial-copyright-proof-mac/",
            "short": "シャッター回数・シリアル・著作権証明",
            "title": "Mac でシャッター回数・シリアル確認＆著作権証明 PDF",
            "title_suffix": False,
            "desc": (
                "⌘Iでシャッター回数やボディ・レンズのシリアル番号をオフライン検索＆ピン留め。"
                "無断転載対策の原本著作権証明（完全版／マスク版）もPDF・PNG出力できます。"
            ),
            "summary": "⌘I でシャッター回数・シリアル番号を調査し、完全オフラインで著作権証明を書き出す手順",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>中古カメラボディのシャッター回数を確かめたいとき、同じカメラ 2 台で撮った結婚式のデータを仕分けたいとき、"
                "あるいは無断転載対策や権利申し立てを行うとき——何十 MB もある未編集 RAW を得体の知れない外部サイトへアップロードするのは手間もリスクもかかります。</p>\n"
                '<p>無料の <kbd>I</kbd> 基本情報パネルに加え、<strong><a href="/ja/pro/">Flipic Lens Pro</a></strong>（7日間無料トライアル対象）では '
                "<kbd>⌘I</kbd> の専用 <strong>Pro EXIF・機材インスペクター</strong> と、ワンクリックで完全オフライン生成できる <strong>オリジナル撮影証明・メタデータ証明書</strong> を利用できます。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="NIKON Z 8 のボディシリアル番号、シャッター回数 42,857、NIKKOR レンズシリアル番号を検索・サイドバー固定した Flipic Lens Pro EXIF インスペクター" width="1680" height="1338" loading="lazy" decoding="async">'
                "<figcaption>⌘I を押すと shutter・serial・AF・ISO などのタグや値を即座に検索し、6 つの機材・MakerNotes カテゴリで絞り込んで必要な項目を閲覧サイドバーへ固定表示できます。</figcaption></figure>\n"
                "<h2>Pro EXIF インスペクター（⌘I）：シャッター回数・シリアル検索＆サイドバー固定</h2>\n"
                "<ul>\n"
                "<li><strong>MakerNotes・生タグまで横断検索：</strong>主要項目、機材・シャッター、露出・フォーカス、画像・カラー、著作権・位置情報、MakerNotes（および全生タグ）の 6 カテゴリから、項目名・英語 EXIF タグ名・値（<em>shutter</em>、<em>serial</em>、<em>AF</em>、<em>ISO</em> など）で瞬時にフィルタリングできます。</li>\n"
                "<li><strong>普段使う機材項目を情報サイドバーにピン留め：</strong>「ボディシリアル番号」「レンズシリアル番号」「シャッター回数」「フォーカスモード」横のピンアイコンをクリックすると、通常の <kbd>←</kbd> <kbd>→</kbd> 閲覧中もサイドバーに固定表示され、フレームごとにリアルタイム更新されます。</li>\n"
                "</ul>\n"
                "<h2>100% オフラインでオリジナル撮影証明・著作権証拠を書き出す</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="完全版（異議申し立て用）とマスク版（公開用）、機材フィンガープリント、同一カメラの前後連写フレーム、PDF/PNG 書き出しを備えた Flipic Lens 著作権証明画面" width="1920" height="1458" loading="lazy" decoding="async">'
                "<figcaption>Pro EXIF ウインドウ右上の「著作権証明を作成…」をクリックすると、外部サーバーへ 1 バイトも送信せず同一カメラの前後連写フレームと SHA-256 指紋をまとめた証拠シートを PDF / PNG で出力できます。</figcaption></figure>\n"
                "<p>Pro EXIF ウインドウ右上の <strong>著作権証明を作成…</strong> をクリックすると、Mac ローカルだけで完結する証拠資料を作成できます。</p>\n"
                "<ol>\n"
                "<li><strong>完全版（申し立て用）とマスク版（公開用）の切り替え：</strong>DMCA 申し立てやプラットフォーム・法務提出にはカメラ／レンズのシリアル番号全文や GPS を含む <em>完全版（異議申し立て用）</em> を使用。SNS やブログで公開証明を出すときは <em>マスク版（公開用）</em> に切り替えるだけでシリアル番号の中央桁を自動伏せ字（例：<code>608****34</code>）にし、GPS 位置情報も非表示にします。</li>\n"
                "<li><strong>同一カメラの連続シャッター前後フレームを自動照合：</strong>対象写真の前後に同じカメラボディで数秒差で撮られた未公開オリジナルフレーム（例：シャッター <code>#42,856</code> → 対象カット <code>#42,857</code> → <code>#42,858</code>）をフォルダ内から自動ペアリングして連番性を証明します。</li>\n"
                "<li><strong>SHA-256 原本ファイル指紋＋即座に出力：</strong>正確なピクセル解像度・撮影タイムライン・元ファイルの SHA-256 ハッシュ値を埋め込み、「画像をコピー」「PDF を書き出す…」「証明画像を保存 (PNG)…」からすぐに出力できます。</li>\n"
                "</ol>\n"
                "<p>クライアント納品や SNS 投稿の<em>前</em>にシリアル番号や位置情報を消したい場合は、<kbd>⌘S</kbd>「フォルダに書き出す」や「形式を一括変換」にある無料の GPS 削除・カメラ／レンズシリアル削除チェックボックスも利用できます。"
                'IPTC キャプションや見出しの読み取り手順は <a href="/ja/guides/read-iptc-caption-mac/">Mac で写真の IPTC キャプションと撮影情報を確認する方法</a> をご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens でカメラ原本の JPEG または RAW を開き、⌘I を押して Pro EXIF インスペクターを起動する",
                "shutter や serial で検索（または「機材・シャッター」を選択）し、情報サイドバーに常時表示したい項目をピン留めする",
                "「著作権証明を作成…」をクリックし、完全版（申し立て用）またはマスク版（公開用）を選んで前後フレームと SHA-256 ハッシュを確認し、PDF・PNG・画像コピーで出力する",
            ],
            "faq": [
                (
                    "どの写真ファイルでもシャッター回数やレンズシリアル番号を確認できますか？",
                    "Nikon・Sony・Canon・Fujifilm などのカメラ原本（JPG / RAW）のように MakerNotes メタデータが残っているファイルで確認できます。SNS やメッセージアプリ経由で再圧縮された画像は MakerNotes が削除されているため読み取れません。",
                ),
                (
                    "著作権証明を作るときに未公開の RAW やシリアル番号が外部サーバーへ送信されませんか？",
                    "一切送信されません。メタデータ解析、前後フレーム照合、SHA-256 ハッシュ計算、PDF/PNG 生成まですべてお使いの Mac 内で 100% オフライン実行されます。",
                ),
                (
                    "マスク版（公開用）を使えば、SNS に証明画像を載せてもシリアル番号や自宅の GPS は守られますか？",
                    "はい。マスク版を選ぶと撮影タイムラインや前後連番の証拠性を保ったまま、カメラ・レンズのシリアル番号中央部分を伏せ字化し、GPS 座標を出力から除外します。",
                ),
            ],
        },
        # 18. /ja/guides/print-multiple-photos-one-page-contact-sheet-mac/
        {
            "path": "/ja/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "short": "複数枚を1ページ印刷＆PDF保存",
            "title": "Mac 写真複数枚まとめ印刷・インデックスプリント PDF",
            "title_suffix": False,
            "desc": (
                "写真を選んで⌘Pを押すだけで1ページ1〜16枚を無料印刷。"
                "全体収め／トリミング、自動回転、ファイル名印字、PDFコンタクトシート保存までプリンター不要で作成。"
            ),
            "summary": "⌘P で 1〜16 枚/ページの印刷と PDF コンタクトシート書き出しを行う無料手順",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>macOS 標準の「プレビュー」は 1 枚ずつ印刷するのには十分ですが、選んだ 4 枚・9 枚・16 枚をファイル名付きで 1 ページに並べたり、"
                "複数ページの PDF コンタクトシート（インデックスプリント）として保存したりするには Lightroom のプリントモジュールに頼るなど手間がかかります。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong>（単体ビューア・Pro ワークベンチともに完全無料）なら、必要な写真を選んで <kbd>⌘P</kbd> を押すだけで、'
                "複数枚配置と PDF コンタクトシート出力に最適化された macOS ネイティブのプリント画面が開きます。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="A4 1 ページに 4 枚の写真を並べ、全体収め／トリミング埋め、ファイル名表示、左下の PDF 保存メニューを備えた Flipic Lens の macOS ネイティブ印刷シート" width="2040" height="1340" loading="lazy" decoding="async">'
                "<figcaption>写真を選んで ⌘P を押すと、1 ページあたり 1・2・4・6・9・16 枚の配置、余白、全体収め／枠いっぱい埋め、用紙に合わせた自動回転、ファイル名印字を選び、左下の PDF メニューから直接保存できます。</figcaption></figure>\n"
                "<h2>4 ステップでコンタクトシート印刷・複数ページ PDF を作成</h2>\n"
                "<ol>\n"
                "<li><strong>印刷したい写真を選択する：</strong>下部フィルムストリップで <kbd>⌘</kbd> または <kbd>⇧</kbd> を押しながら複数選択します（ワークベンチで星評価絞り込み後に <kbd>⌘A</kbd> で全選択するのもスムーズです）。</li>\n"
                "<li><strong><kbd>⌘P</kbd> を押してネイティブ印刷パネルを開く：</strong>非同期バックグラウンドプレビュー読み込みにより、大量の写真や RAW を選んでも画面が固まらず軽快に開きます。</li>\n"
                "<li><strong>Flipic Lens 専用パネルでレイアウトを指定する：</strong>\n"
                "<ul>\n"
                "<li><strong>1 ページあたりの枚数：</strong><code>1</code>・<code>2</code>・<code>4</code>・<code>6</code>・<code>9</code>・<code>16 枚</code> から選択。</li>\n"
                "<li><strong>拡大縮小：</strong>トリミングなしの <code>画像全体を収める</code>、または枠サイズを均一に揃える <code>枠いっぱいにトリミング</code> を選択。</li>\n"
                "<li><strong>余白と向き：</strong>標準・狭い・フチなしの 3 段階余白に加え、縦位置・横位置混在でも無駄なく並べる<em>用紙に合わせて自動回転</em>をオン／オフできます。</li>\n"
                "<li><strong>写真の下にファイル名を印字：</strong>クライアントのセレクト確認シートや紙台帳のインデックス用にファイル名を表示できます。</li>\n"
                "</ul></li>\n"
                "<li><strong>プリンターへ送信、または左下の <code>PDF</code> › <code>PDF として保存…</code> をクリック：</strong>物理プリンターが接続されていなくても、そのまま複数ページのきれいな PDF コンタクトシートを生成できます。</li>\n"
                "</ol>\n"
                '<p>背景や余白を自由にデザインしてアルバム見開きや SNS 用グリッドを組みたい場合は、<a href="/ja/guides/mac-photo-collage-maker-grid-freeform/">Mac 写真コラージュ＆レイアウト作成ガイド</a> もご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens のフィルムストリップまたはワークベンチで 1 枚〜複数枚の写真を選択する（星絞り込み後の ⌘A にも対応）",
                "⌘P を押し、Flipic Lens 印刷オプションで 1〜16 枚/ページ・全体収め/埋め・余白・ファイル名印字を設定する",
                "「プリント」で印刷するか、左下「PDF › PDF として保存…」で複数ページの PDF コンタクトシートを書き出す",
            ],
            "faq": [
                (
                    "PDF コンタクトシートを保存するのに実物のプリンターを登録しておく必要はありますか？",
                    "いいえ。プリンターが 1 台も設定されていなくても、⌘P の印刷ダイアログ左下にある「PDF › PDF として保存…」から直接 PDF を作成できます。",
                ),
                (
                    "数十枚もの重いカメラ RAW ファイルを選んで ⌘P を押すとフリーズしませんか？",
                    "v1.0.91 以降は印刷サイズに合わせたプレビューを非同期読み込みし、読み込み中インジケーターを表示するため、大量の選択でもアプリが固まらずスムーズに開きます。",
                ),
                (
                    "複数枚の一括印刷や PDF コンタクトシート書き出しは有料の Pro 機能ですか？",
                    "いいえ。⌘P による 1〜16 枚/ページ印刷、ファイル名印字、PDF コンタクトシート保存はすべて無料版に含まれています。",
                ),
            ],
        },
        # 19. /ja/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/
        {
            "path": "/ja/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
            "short": "46種以上の対応形式＆Finderアイコン",
            "title": "MacでPSD・WebP・AVIF・ICO・RAW 46種を開く",
            "title_suffix": False,
            "desc": (
                "JPG・HEIC・WebP・AVIF・JXL・PSD・ICO・ICNS・EXR・26種のカメラRAWを瞬時に表示。"
                "18色のFinderアイコンと形式バッジ（既定オフ）も搭載。"
            ),
            "summary": "46 種以上の画像・RAW 対応一覧、18 色の Finder アイコン、任意の形式バッジ設定ガイド",
            "published": "2026-12-17",
            "updated": UPDATED,
            "body": (
                "<p>デザイナーやカメラマンの Mac フォルダには、<code>.psd</code> モックアップ、<code>.webp</code> や <code>.avif</code> の Web 書き出し画像、"
                "Windows 用 <code>.ico</code> や macOS 用 <code>.icns</code> アイコン、アニメーション GIF、Live Photos、そしてカメラの RAW ファイルが混在しがちです。"
                "Finder では似たアイコンが並び、プレビューでは形式をまたいで矢印キーでめくるのが途切れることも少なくありません。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong> は任意の 1 枚をダブルクリックするだけで <strong>46 種類以上の画像・カメラ RAW 形式</strong> をシームレスに矢印キー閲覧でき、'
                "さらにアプリ内の任意表示バッジと色味を揃えた <strong>18 種類のカラー別 Finder ドキュメントアイコン</strong> を搭載しています。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}format-badges-en.webp" alt="JPG、PNG、HEIC、ARW、WEBP、TIFF、GIF、BMP、JP2、PSD、AVIF、EXR、TGA の各ファイルに色分けされた角の形式バッジを表示している Flipic Lens" width="2880" height="1800" loading="lazy" decoding="async">'
                "<figcaption>さまざまな拡張子が混在するフォルダを一目で見分けたいときは「設定 › 表示」で形式バッジをオンにできます。配色は 18 種類の Finder アイコンと共通です。</figcaption></figure>\n"
                "<h2>macOS 12 以降で対応している画像・RAW・動画形式一覧</h2>\n"
                "<table><thead><tr><th>カテゴリ</th><th>標準対応拡張子</th><th>特徴・補足</th></tr></thead><tbody>\n"
                "<tr><td>日常写真・モダン Web 形式</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>、<code>PNG</code>、<code>HEIC</code> / <code>HEIF</code>、<code>WebP</code>、<code>AVIF</code>、<code>JPEG XL (.jxl)</code></td><td>iPhone HDR 写真の真の HDR 表示に対応（JPEG XL は macOS 14 以降が必要）</td></tr>\n"
                "<tr><td>デザイン・アイコン・VFX 形式</td><td><code>PSD</code>、<code>TIFF</code> / <code>TIF</code>、<code>ICO</code>、<code>ICNS</code>、<code>BMP</code>、<code>JP2</code>、<code>TGA</code>、<code>OpenEXR (.exr)</code>、<code>Radiance HDR (.hdr)</code></td><td>向きや透過チャンネルを保持。システムが読めるその他形式の UTType フォールバックにも対応</td></tr>\n"
                "<tr><td>26 種類のカメラ RAW 形式</td><td><code>ARW</code>、<code>CR3</code>、<code>CR2</code>、<code>NEF</code>、<code>RAF</code>、<code>DNG</code>、<code>ORF</code>、<code>RW2</code>、<code>PEF</code>、<code>SRW</code>、<code>NRW</code>、<code>CRW</code>、<code>SR2</code>、<code>SRF</code>、<code>3FR</code>、<code>FFF</code>、<code>IIQ</code>、<code>ERF</code>、<code>RWL</code>、<code>MRW</code>、<code>KDC</code>、<code>DCR</code>、<code>MEF</code>、<code>MOS</code>、<code>GPR</code>、<code>X3F</code></td><td>外付けドライブでも高速な先頭 4 MB 内蔵プレビュー読み込み＋<code>0</code> キー長押しでフル解像度確認</td></tr>\n"
                "<tr><td>アニメーション＆同梱動画</td><td><code>アニメーション GIF</code>、<code>Live Photos</code>、<code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>Live Photos の <code>.MOV</code> や DJI / GoPro / Sony の連動動画リネーム・移動・削除にも対応</td></tr>\n"
                "</tbody></table>\n"
                "<h2>18 色の Finder ドキュメントアイコン＆選べるコーナー形式バッジ</h2>\n"
                "<ul>\n"
                "<li><strong>ワンクリックで Finder アイコンを一括適用：</strong>設定（<kbd>⌘,</kbd>）› 一般 から <em>デフォルトビューアに設定</em>（Make Default Viewer）をクリックすると、JPG・PNG・HEIC・RAW・WebP・AVIF・JXL・GIF・PSD・TIFF・BMP・JP2・ICO・ICNS・TGA・EXR・HDR・その他画像の 18 種類に色分けされた Finder アイコンが登録されます。</li>\n"
                "<li><strong>初期状態はスッキリ、必要なときだけ表示：</strong>写真鑑賞の邪魔にならないよう、コーナーの形式バッジはデフォルトでオフになっています。<em>設定 › 表示</em> を開けば、サムネイル／グリッドの RAW バッジや大画面ビューアのカラーバッジ（左下・右上・右下から選択）をいつでもオンにでき、表記も具体的な RAW 拡張子（<code>CR3</code>、<code>ARW</code> 等）か汎用 <code>RAW</code> かを選べます。</li>\n"
                "</ul>\n"
                '<p>旧機種や外付け HDD での RAW 高速表示や他社アプリとの実測比較については、<a href="/ja/guides/view-raw-files-mac/">Mac でカメラ RAW ファイルを高速表示する方法</a>、'
                '<a href="/ja/guides/mac-photo-viewer-benchmark/">Mac 写真ビューア 5 製品の起動・切替速度ベンチマーク</a>、および <a href="/ja/">Flipic Lens トップページ</a>・<a href="/ja/pro/">Pro 版のご案内</a> をご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens の設定（⌘,）› 一般 を開き、「デフォルトビューアに設定」をクリックして全対応形式と 18 色の Finder アイコンを登録する",
                "必要に応じて「設定 › 表示 › 形式バッジ」をオンにし、表示位置（左下・右上・右下）と RAW 表記（個別拡張子 / RAW）を選ぶ",
                "PSD・ICO・ICNS・WebP・AVIF・GIF・26 種のカメラ RAW が混在するフォルダを ← → キーでシームレスにめくって閲覧する",
            ],
            "faq": [
                (
                    "インストールした直後に右や左下のカラー形式バッジが表示されないのはなぜですか？",
                    "写真の見た目や余白を損なわないよう、画面コーナーの形式バッジおよびサムネイルの RAW バッジはデフォルトでオフに設定されています。「設定 › 表示」からいつでもオンに切り替えられます。",
                ),
                (
                    "Photoshop が入っていない Mac でも .psd や Windows の .ico・Apple の .icns をそのまま開けますか？",
                    "はい。ICO・ICNS・PSD・TGA・OpenEXR・Radiance HDR・WebP・AVIF いずれもダブルクリックですぐにプレビューでき、そのまま矢印キーでフォルダ内の別形式ファイルへ進めます。",
                ),
                (
                    "macOS 12 Monterey や Intel 搭載の Mac でも動作しますか？",
                    "はい。Flipic Lens は Apple Silicon と Intel 両対応のユニバーサルアプリで、macOS 12 以降で動作します（JPEG XL のデコードのみ macOS 14 以降が必要です）。",
                ),
            ],
        },
        # 20. /ja/guides/exif-photo-frame-mac/
        {
            "path": "/ja/guides/exif-photo-frame-mac/",
            "short": "EXIF フォトフレームを入れる",
            "title": "写真にカメラ情報・EXIF フレームを入れる Mac 方法",
            "title_suffix": False,
            "desc": (
                "Macで写真にカメラ機種・レンズ・F値・SS・ISOのEXIFフレームを無料で追加。"
                "⇧Bで白・黒・ぼかし背景や4:5枠を選び、単体もフォルダ一括も書き出せます。"
            ),
            "summary": "カメラ機種・レンズ・露出 EXIF を自動で印字する余白フレームを単体＆一括作成",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Instagram 投稿やポートフォリオ、プリント確認用に、写真の下部余白へカメラ機種・レンズ・露出データをきれいに配置した白い枠や黒い枠を付けたい場面はよくあります。"
                "スマホへ AirDrop で往復すると画質が落ちたり EXIF が欠けたりしやすく、Photoshop で毎回テンプレートを組むのも手間がかかります。"
                'Mac の <a href="/ja/">Flipic Lens</a> なら、写真を見ながら <kbd>⇧B</kbd> を押すだけでライブプレビュー付きでフレームを付け、そのまま完全無料で書き出せます。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="サントリーニの写真に白い余白枠と下部の SONY ILCE-7M4、FE 35mm F1.4 GM、35mm f/8 1/2000s ISO 100 の EXIF 印字を施した Flipic Lens" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧B を押すとライブ枠編集バーが開き、「撮影情報」にチェックを入れると書き出しピクセル解像度を確認しながら保存できます。</figcaption></figure>\n"
                "<h2>自動で読み込まれてレイアウトされる EXIF 情報</h2>\n"
                "<p>「撮影情報」にチェックを入れると、ファイルヘッダから撮影データを直接読み取るため手入力は不要です。</p>\n"
                "<ul>\n"
                "<li><strong>左下：</strong>カメラボディ名（<code>SONY ILCE-7M4</code>、<code>Canon EOS R5</code>、<code>NIKON Z 8</code>、<code>FUJIFILM X-T5</code> など）とレンズ名（<code>FE 35mm F1.4 GM</code> など）。</li>\n"
                "<li><strong>右下：</strong>焦点距離・絞り値・シャッター速度・ISO 感度（<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>）および撮影日。</li>\n"
                "<li><strong>文字色の自動コントラスト調整：</strong>白や淡いカスタム背景では濃色文字、黒や暗い背景では明色文字へ自動切り替えされます。</li>\n"
                "</ul>\n"
                "<h2>対応するアスペクト比と背景バリエーション</h2>\n"
                "<ul>\n"
                "<li><strong>アスペクト比：</strong>元の比率（均等余白）、<code>4:5</code>（Instagram 縦長）、<code>1:1</code>、<code>3:4</code>、<code>16:9</code>、<code>9:16</code>、または任意のカスタム比率・ピクセルサイズ。</li>\n"
                "<li><strong>背景スタイル：</strong>白、黒、写真のぼかし背景（横位置の写真を縦 4:5 枠に収めるときに最適）、または任意のカスタムカラー。</li>\n"
                "<li><strong>元ファイルを汚さないコピー保存：</strong>フル解像度維持のほか長辺上限（2048px や 1440px など）も指定可能。<strong>元の JPEG や RAW ファイルが上書きされることはありません。</strong></li>\n"
                "</ul>\n"
                "<h2>1 枚だけの単体追加も、フォルダ一括書き出しも簡単</h2>\n"
                "<ol>\n"
                "<li><strong>単体写真に付ける：</strong>ビューアで <kbd>⇧B</kbd> を押し、比率・背景色・余白幅を選んで「撮影情報」をチェックしたら <kbd>Return</kbd> で別名コピーを保存します。前回設定は記憶されます。</li>\n"
                "<li><strong>採用カットを一括で仕上げる：</strong><kbd>1</kbd>〜<kbd>5</kbd> の星評価や <kbd>P</kbd> マークで絞り込んだあと、書き出し（<kbd>⌘S</kbd>）または形式を一括変換（<kbd>⇧⌘C</kbd>）で「フレーム＋撮影情報」をオンにしてサブフォルダへ一括出力します。</li>\n"
                '<li><strong>ワンキー納品プリセット：</strong>Instagram 用の定番仕様（例：4:5 白枠 EXIF ＋ 長辺 2048px ＋ GPS 削除）を <a href="/ja/pro/">Pro 書き出しプリセット</a>に登録しておけば、<kbd>⌥⌘1</kbd> 一発で毎回同じ仕上がりを出力できます。</li>\n'
                "</ol>\n"
                '<p>フレームを付ける前のピント・露出チェック手順は <a href="/ja/guides/check-focus-histogram-zebra-mac/">Mac でヒストグラム・白飛び警告・フォーカスピーキング・AF 測距点を無料確認する方法</a> もご覧ください。</p>'
            ),
            "howto": [
                "Mac の Flipic Lens で任意の写真（JPEG・HEIC・PNG・カメラ RAW）を開く",
                "⇧B を押してフレーム編集バーを開き、「撮影情報」にチェックを入れる",
                "アスペクト比（元比率均等・4:5・1:1 など）、背景（白・黒・ぼかし・カスタム色）、出力サイズを指定する",
                "Return でフレーム付きコピーを保存する（フォルダ一括適用は ⇧⌘C の形式を一括変換を使用）",
            ],
            "faq": [
                (
                    "EXIF フォトフレームを追加すると元の写真や RAW ファイルが書き換わりませんか？",
                    "いいえ、元のファイルは一切変更されません。Flipic Lens は常にフレーム付きサフィックス付きの別ファイルとしてコピーを保存します。",
                ),
                (
                    "EXIF メタデータが入っていない画像にフレームを付けるとどうなりますか？",
                    "空のメタデータ項目は自然に省略され、プレースホルダーの記号が崩れて表示されることなくきれいな無地またはぼかし枠だけが生成されます。",
                ),
                (
                    "EXIF フレーム付きの書き出し時に GPS 位置情報やカメラのシリアル番号だけを消せますか？",
                    "はい。書き出し（⌘S）と形式を一括変換（⇧⌘C）では、カメラ名や露出キャプションを残したまま GPS 座標やカメラ／レンズのシリアル番号だけを個別に削除できます。",
                ),
                (
                    "EXIF フォトフレーム機能は無料で使えますか？",
                    "はい。単体の ⇧B フレーム追加、⌘S 書き出し、⇧⌘C 一括フレーム適用はすべて無料です。複数設定をショートカット登録する書き出しプリセット（⌥⌘1〜⌥⌘9）のみ Pro 機能です。",
                ),
            ],
        },
        # 21. /ja/guides/match-client-photo-list-mac/
        {
            "path": "/ja/guides/match-client-photo-list-mac/",
            "short": "クライアント一覧から RAW 抽出",
            "title": "クライアントのファイル名一覧から RAW を一括抽出 Mac",
            "title_suffix": False,
            "desc": (
                "メールやチャットで届いたJPGファイル名や末尾番号リストをそのまま貼り付け、"
                "Mac上の元RAW（ARW/CR3/NEF/RAF）を一括照合・抽出できる手順を解説。"
            ),
            "summary": "チャットの番号・ファイル名一覧を貼り付けて元 RAW ファイルを一括抽出",
            "published": UPDATED,
            "updated": "2026-12-20",
            "body": (
                "<p>ウェディングやポートレート、商業撮影で透かし入り JPG 見本を納品したあと、クライアントからメールやチャットで"
                "「レタッチ希望は DSC04218、4252、4317.jpg と IMG_0899（合計 45 枚）でお願いします」と返信が届くのはよくある流れです。"
                "これを Finder や Lightroom で 1 枚ずつ手検索して拾い出す作業は時間がかかり、見落としも起きやすくなります。</p>\n"
                "<h2>手動検索が破綻しやすい 3 つの理由</h2>\n"
                "<ul>\n"
                "<li><strong>表記ゆれやコメント混在：</strong>クライアントのリストにはフルファイル名（<code>DSC04218.JPG</code>）、末尾 4 桁の番号（<code>4252</code>）、カンマ、箇条書き、コメント文が混ざっています。</li>\n"
                "<li><strong>拡張子の違い：</strong>クライアントが見ているのは <code>.jpg</code> の見本ですが、レタッチ用に抜き出したいのは元フォルダにある <code>.ARW</code>・<code>.CR3</code>・<code>.NEF</code>・<code>.RAF</code> の RAW 原本です。</li>\n"
                "<li><strong>入力ミスの検出が難しい：</strong>番号を 1 桁打ち間違えても、手作業の検索では「どれが一致しなかったか」の一覧をあとから正確に把握しにくくなります。</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens なら貼り付けだけで数秒で RAW を抽出</h2>\n"
                '<p><a href="/ja/pro/">Flipic Lens Pro</a>（すべてのダウンロードに 7 日間の無料試用付き）を使えば、次の手順で一瞬で完了します。</p>\n'
                "<ol>\n"
                "<li>Flipic Lens で撮影データの RAW フォルダを開く（またはワークベンチで案件プロジェクトを選択）。</li>\n"
                "<li>メニューバーから<strong>「写真 › ファイル名リストで絞り込み…」</strong>を選ぶ。</li>\n"
                "<li>メールやチャットの文面を整形せずそのまま貼り付ける（カンマ・感想文・<code>.jpg</code> 拡張子を消す必要はありません）。</li>\n"
                "<li>拡張子をまたいで自動照合（<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>）され、末尾番号や RAW+JPG ペアも認識したうえで「一致した写真」と「未一致（打ち間違い候補）」を明確に一覧表示します。</li>\n"
                "<li>ワンクリックで一致ファイルだけに絞り込み、<kbd>P</kbd> で一括採用マーク、レタッチ用フォルダへコピー書き出し（<kbd>⇧⌘E</kbd> → 現在の絞り込み結果）、または Lightroom / Capture One でそのまま開く（<kbd>⌘E</kbd>）ことができます。</li>\n"
                "</ol>\n"
                "<h2>見本 JPG を送る前の 2 つの実務コツ</h2>\n"
                "<ul>\n"
                "<li>Flipic Lens の無料透かし書き出しで見本 JPG を作るときは、元のファイル名を維持するか <code>{index}</code> 連番トークンを含めると、クライアントが番号を指定しやすくなります。</li>\n"
                '<li>2 台以上のカメラで撮った現場では、先に見本作成前に <a href="/ja/guides/exif-batch-rename-photos-mac/">EXIF テンプレート一括リネーム</a> をかけておくと、異なるボディ間で <code>DSC01234</code> が重複する事故を防げます。</li>\n'
                "</ul>\n"
                '<p>見本納品前の高速ファーストセレクト手順は <a href="/ja/guides/cull-photos-on-mac/">Mac でイベント写真数百枚を高速セレクトする手順</a> をご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens で元の RAW ファイルが入っている撮影フォルダを開く",
                "メニューバーの「写真 › ファイル名リストで絞り込み…」を選択する",
                "メール・Slack・LINE などからクライアントの返信テキストを整形せずに貼り付ける",
                "一致・未一致を確認して一致分だけ絞り込み、別フォルダへコピー（⇧⌘E → 現在の絞り込み結果）または Lightroom / Capture One で開く（⌘E）",
            ],
            "faq": [
                (
                    "DSC04218.ARW ではなく「4218」のように末尾 4 桁の数字だけでも一致しますか？",
                    "はい。完全なファイル名、拡張子を除いたファイル名幹、末尾の連番数字のすべてに対応しており、未一致や重複候補がある場合は明確にハイライト表示されます。",
                ),
                (
                    "クライアントの一覧が .jpg でも、フォルダ内の .ARW / .CR3 / .NEF / .RAF を抽出できますか？",
                    "はい、まさにそのための機能です。拡張子をまたいだ同名照合が組み込まれており、RAW+JPG ペア統合表示中でも重複カウントされません。",
                ),
                (
                    "ファイル名リスト照合は無料機能ですか、それとも Pro 機能ですか？",
                    "Flipic Lens Pro（買い切り $12.99）の機能です。ただし公式サイト・App Store どちらのダウンロードでも初回 7 日間のフル機能無料トライアルが付くため、実際の納品案件でそのまま試せます。",
                ),
            ],
        },
        # 22. /ja/guides/exif-batch-rename-photos-mac/
        {
            "path": "/ja/guides/exif-batch-rename-photos-mac/",
            "short": "EXIF で写真を一括リネーム",
            "title": "Mac写真を撮影日・カメラ名 EXIF で一括リネームする方法",
            "title_suffix": False,
            "desc": (
                "Finder一括改名はEXIF撮影日を読めず.xmpや.MOVも分離します。"
                "Flipic Lensなら{date}{camera}{focal}変数で同期し無料一括リネーム。"
            ),
            "summary": "{date}・{camera}・{focal} テンプレートで .xmp / .MOV も同期して無料一括リネーム",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>2 台のカメラで撮った結婚式データを撮影順にまとめたいときや、仕事案件ごとに <code>DSC01234.ARW</code> を「撮影日_カメラ名_連番」へ整理したいとき、"
                "macOS Finder 標準の「項目の名前を変更」には大きな弱点が 2 つあります。</p>\n"
                "<ul>\n"
                "<li><strong>EXIF の撮影日時や機材名が読めない：</strong>Finder は固定文字と連番しか付けられず、ファイル更新日時もディスク間のコピーで簡単にずれてしまいます。</li>\n"
                "<li><strong>付随ファイルが置き去りになる：</strong>RAW だけを改名すると、同名の Lightroom 調整・星評価ファイル（<code>.xmp</code>）や iPhone Live Photos の動画（<code>.MOV</code>）が別名のまま残り、リンクが切れてしまいます。</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens なら EXIF テンプレート一括リネームが完全無料</h2>\n"
                '<p><a href="/ja/">Flipic Lens</a> でフォルダを開き、<kbd>⇧⌘B</kbd>（ファイル › 一括リネーム…）を押すだけで、完全無料で EXIF ベースの一括改名ができます。</p>\n'
                "<table><thead><tr><th>変数トークン</th><th>取得される情報</th><th>出力例</th></tr></thead><tbody>\n"
                "<tr><td><code>{date}</code></td><td>EXIF 撮影日（無い場合はファイル作成日）</td><td><code>20261123</code></td></tr>\n"
                "<tr><td><code>{time}</code></td><td>EXIF 撮影時刻 HHMMSS（複数台の時刻同期に最適）</td><td><code>143508</code></td></tr>\n"
                "<tr><td><code>{camera}</code></td><td>カメラ機種名</td><td><code>ILCE-7M4</code></td></tr>\n"
                "<tr><td><code>{focal}</code></td><td>焦点距離</td><td><code>35mm</code></td></tr>\n"
                "<tr><td><code>{name}</code></td><td>元のファイル名（拡張子なし）</td><td><code>DSC04218</code></td></tr>\n"
                "<tr><td><code>{seq}</code></td><td>ゼロ埋め連番</td><td><code>001</code>、<code>002</code></td></tr>\n"
                "</tbody></table>\n"
                "<h2>5 つの実用プリセット・事前プレビュー・付随ファイル自動同期</h2>\n"
                "<ol>\n"
                "<li><kbd>⇧⌘B</kbd> を押し、5 種類の撮影向けプリセット（<code>{date}_{seq}</code>、<code>{date}_{time}_{seq}</code>、<code>{date}_{camera}_{seq}</code> など）から選ぶか、自由にトークンを組み合わせます。通常の接頭辞だけの入力でも自動連番が効きます。</li>\n"
                "<li>ディスクを書き換える前に、最初の 3 ファイルの変換後プレビューで書式を確認できます。</li>\n"
                '<li>同名衝突は安全に自動回避され、同名の <code>.xmp</code> サイドカーや Live Photos の <code>.MOV</code> も同じ新ファイル名へ連動リネームされます（<a href="/ja/pro/">Pro</a> では <code>.dop</code> や <code>.pp3</code> などの独自サイドカー拡張子も登録可能）。</li>\n'
                "</ol>\n"
                '<p>複数カメラ撮影の納品前整理として <a href="/ja/guides/match-client-photo-list-mac/">クライアントのファイル名一覧から RAW を一括抽出する方法</a> と組み合わせると番号重複を防げます。</p>'
            ),
            "howto": [
                "Flipic Lens で写真フォルダを開き、右上の ⇅ 並べ替えメニューから「撮影日時」順に並べる",
                "⇧⌘B を押して一括リネーム画面を開く",
                "プリセットを選ぶか、{date}・{time}・{camera}・{focal}・{name}・{seq} を組み合わせる",
                "先頭 3 枚の変更後プレビューを確認して実行する（.xmp や .MOV などの付随ファイルも同時改名）",
            ],
            "faq": [
                (
                    "一括リネームしたあと、Lightroom の .xmp ファイルと RAW の紐付けは切れませんか？",
                    "切れません。同名の .xmp サイドカーおよび Live Photos の .MOV ファイルも、同じ新しいベース名へ自動で同時リネームされます。",
                ),
                (
                    "フォルダ内に EXIF の無いスクリーンショットや PNG が混ざっているとエラーになりますか？",
                    "いいえ。EXIF 撮影日が無いファイルはファイル作成日に自動フォールバックし、カメラ名や焦点距離が無い場合も余分なアンダースコアが残らないようきれいに省略されます。",
                ),
                (
                    "EXIF テンプレートによる一括リネームは無料ですか？",
                    "はい。公式サイト版・Mac App Store 版ともに完全無料で利用できます。",
                ),
            ],
        },
        # 23. /ja/guides/cube-lut-preview-photos-mac/
        {
            "path": "/ja/guides/cube-lut-preview-photos-mac/",
            "short": ".cube 3D LUT プレビュー＆書出",
            "title": "Mac で .cube 3D LUT を写真に試写・一括書き出し",
            "title_suffix": False,
            "desc": (
                "JPGやRAWをめくりながらフィルムルック10種や自作.cube 3D LUT（17/33/64/65級）を⇧Fでリアルタイム試写。"
                "元画像非破壊で一括書き出し可能。"
            ),
            "summary": "フィルムルックとカスタム .cube 3D LUT を非破壊でリアルタイム試写・一括書き出し",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>手持ちの富士フイルム風レシピやソニー用 Look LUT、DaVinci Resolve から書き出した <code>.cube</code> 3D LUT を写真フォルダ全体で試してみたいとき、"
                "従来は Lightroom のプロファイルに変換して取り込むか、Photoshop で 1 枚ずつ当てるしかありませんでした。"
                '<a href="/ja/">Flipic Lens</a> なら <kbd>⇧F</kbd> を押すだけで、JPG やカメラ RAW を矢印キーでめくりながらフィルムルックや自作 <code>.cube</code> 3D LUT をリアルタイム試写でき、元ファイルには一切触れません。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}film-en.webp" alt="現在の写真を使った 10 種類のスウォッチと強さ・粒状感・ハレーションのスライダーを表示したフィルムルックパネル" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧F でフィルムルックパネルを開くと現在表示中の写真を使ったスウォッチが並び、ページ送りしても選択中のルックが維持されます。</figcaption></figure>\n"
                "<h2>10 種類の内蔵フィルムルック ＋ カスタム .cube 3D LUT 読み込み</h2>\n"
                "<ul>\n"
                "<li><strong>無料の内蔵ルック（2 種類）：</strong>「暖色ポートレート」と「クラシック白黒」は無料版でそのまま使え、「強さ」「粒状感」「ハレーション」の調整にも対応しています。</li>\n"
                "<li><strong>Pro で全 10 種類 ＋ 自作 <code>.cube</code> 対応：</strong>日常の暖色、濃厚なリバーサル、クールミント、きめ細かく鮮やか、シネマの夜、ドキュメンタリーグレー、ソフト白黒、粗粒子白黒に加え、任意の 3D <code>.cube</code> LUT（17 / 33 / 64 / 65 級対応、64 級超は自動で高品質リサンプリング）を読み込めます。7 日間の無料試用期間中にすべてお試しいただけます。</li>\n"
                "</ul>\n"
                "<h2>撮影カット全体をめくりながら試写・一括書き出し</h2>\n"
                "<ol>\n"
                "<li>ビューアで <kbd>⇧F</kbd> を押し、内蔵スウォッチを選ぶか自分の <code>.cube</code> ファイルを読み込んで「強さ」「粒状感」「ハレーション」を調整します。</li>\n"
                "<li>そのまま <kbd>←</kbd> <kbd>→</kbd> でフォルダ内を移動してもルックが継続します。<kbd>\\</kbd> 長押しでいつでも元写真と比較でき、<kbd>G</kbd> でオン／オフ、<kbd>,</kbd> / <kbd>.</kbd> で前後のルックへ切り替えられます。</li>\n"
                '<li>気に入った仕上がりは「コピーを保存…」で EXIF・キャプション・GPS を保ったまま 1 枚保存でき、フォルダ一括は書き出し（<kbd>⌘S</kbd>）、形式を一括変換（<kbd>⇧⌘C</kbd>）、または <a href="/ja/pro/">Pro 書き出しプリセット（⌥⌘1〜⌥⌘9）</a> でまとめて書き出せます。</li>\n'
                "</ol>\n"
                '<p>書き出し時には <a href="/ja/guides/exif-photo-frame-mac/">EXIF フォトフレーム（⇧B）</a> や透かしも同時に掛けられるため、SNS 投稿用データまで 1 パスで完成します。</p>'
            ),
            "howto": [
                "Flipic Lens で撮影フォルダを開き、⇧F を押してフィルムルックパネルを表示する",
                "内蔵フィルムルックを選ぶか、17/33/64/65 級の .cube 3D LUT ファイルを読み込む",
                "強さ・粒状感・ハレーションを調整し、← → で写真をめくりながら確認する（\\ 長押しで元画像比較）",
                "単体は「コピーを保存…」、フォルダ一括は ⇧⌘C 形式を一括変換や書き出しプリセットで出力する",
            ],
            "faq": [
                (
                    "どのサイズの .cube 3D LUT に対応していますか？元ファイルは変更されますか？",
                    "標準的な 3D .cube ファイル（17・33・64・65 級）をそのまま読み込め、64 級を超えるグリッドも自動でリサンプリングされます。プレビューは 100% 非破壊で、元の JPEG や RAW は一切変更されません。",
                ),
                (
                    "フォルダ内の動画、アニメーション GIF、HDR 写真にも LUT が適用されてしまいますか？",
                    "いいえ。動画、アニメーション画像、HDR 写真は色空間破綻を防ぐため自動でスキップされます。",
                ),
                (
                    "どのフィルムルックが無料で、どれが Pro 機能ですか？",
                    "「暖色ポートレート」と「クラシック白黒」は永久無料です。残り 8 種類のフィルムルックとカスタム .cube 3D LUT の読み込みは Pro（買い切り $12.99、全ダウンロードに 7 日間の試用付き）に含まれます。",
                ),
            ],
        },
        # 24. /ja/guides/fix-wrong-image-extension-mac/
        {
            "path": "/ja/guides/fix-wrong-image-extension-mac/",
            "short": "偽 JPG（不明な JPEG マーカー）修復",
            "title": "「不明または無効な JPEG マーカー」Mac 修復方法",
            "title_suffix": False,
            "desc": (
                "Mac の Photoshop やプレビューで「不明または無効な JPEG マーカーが見つかりました」と開けない原因（中身が WebP/PNG）と、"
                "無料アプリで一括修復する手順。"
            ),
            "summary": "中身が PNG/WebP の偽 .jpg を検出し、画質劣化なしで拡張子修正・真 JPEG 変換",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>AI 画像生成ツールや Web サイトから保存した画像で、ファイル名は <code>.jpg</code> なのに実際の中身は <code>PNG</code> や <code>WebP</code> というケースが頻繁にあります。"
                "こうした「拡張子違いの JPG」は macOS の Finder でサムネイルが表示されず汎用 JPG アイコンのままになり、Photoshop で開こうとしても「不明または無効な JPEG マーカーが見つかりました」とエラーになります。</p>\n"
                "<h2>Mac の Finder でサムネイルが出なくなる原因</h2>\n"
                "<p>Finder のサムネイル生成サービス（<code>QLThumbnailGenerator</code>）はまずファイル拡張子を見てデコーダを選びます。"
                "名前が <code>.jpg</code> なのに中身が PNG（先頭バイト <code>89 50 4E 47</code>）や WebP（<code>RIFF…WEBP</code>）だとデコードに失敗（<code>QLThumbnailErrorDomain error 0</code>）し、デフォルトアプリの汎用ドキュメントアイコンへフォールバックします。</p>\n"
                "<h2>Flipic Lens で 1 枚もフォルダ全体も無料で一括修復</h2>\n"
                '<p>1.0.63 以降の <a href="/ja/">Flipic Lens</a> には無料の「拡張子不一致の検出・修復」機能が内蔵されています。各ファイルの先頭 32 バイトだけを読むため数百枚でも数十ミリ秒で判定でき、カメラ RAW と動画は完全にスキップします。</p>\n'
                "<ol>\n"
                "<li><strong>開いた瞬間にその場で修復：</strong>問題の <code>.jpg</code> をダブルクリックすると、Flipic Lens は正しく画像を表示しつつ上部に通知バナーを出します（写真情報 <kbd>I</kbd> と右クリックメニューにも表示）。<strong>「.png にリネーム」</strong>をクリックするだけで画質劣化ゼロで修正完了です。</li>\n"
                "<li><strong>フォルダ全体を一括修復：</strong>バナーの<strong>「フォルダを修復…」</strong>、またはメニューの<strong>「ツール › 誤った画像拡張子を修復…」</strong>（ワークベンチでも利用可）を開くと、フォルダ内の PNG / JPEG / WebP / GIF / HEIC / AVIF / TIFF の不一致をすべて一覧表示します。</li>\n"
                "<li><strong>無劣化リネームと真の JPEG 変換を選択可能：</strong>\n"
                "<ul>\n"
                "<li><strong>実際の拡張子へリネーム（推奨・無劣化）：</strong>再圧縮なしで拡張子（<code>.jpg → .png</code> 等）だけを修正し、同名衝突を回避しつつ <code>.xmp</code> や <code>.MOV</code> 付随ファイルも同期します。Finder サムネイルは即座に復活します。</li>\n"
                "<li><strong>本物の JPEG に変換（<code>.jpg</code> ファイル名を維持）：</strong>JPEG しか受け付けないシステムへ提出したい場合は、標準 JPEG（品質 92%、透過 PNG は自動で白背景合成）へ再エンコードし、EXIF と Finder タグも引き継ぎます。</li>\n"
                "</ul></li>\n"
                "</ol>\n"
                '<p>iPhone の本物の HEIC 写真をまとめて JPG へ変換したい場合は、<a href="/ja/guides/batch-convert-heic-to-jpg-mac/">Mac で iPhone の HEIC 写真を JPG に一括変換する4つの無料方法</a> もご覧ください。</p>'
            ),
            "howto": [
                "Finder でサムネイルが出ないフォルダを Flipic Lens で開く",
                "単体なら上部バナーの「.png にリネーム」をクリック、フォルダ一括なら「ツール › 誤った画像拡張子を修復…」を開く",
                "「実際の拡張子へリネーム（無劣化）」または「本物の JPEG に変換（.jpg 維持）」を選ぶ",
                "「選択項目を修復」をクリックすると、Finder ですぐにすべてのサムネイルが表示される",
            ],
            "faq": [
                (
                    "壊れた JPG ファイルに既定のビューアアプリのアイコンが表示されるのはなぜですか？",
                    "macOS の QuickLook がサムネイル生成に失敗すると、Finder は「.jpg の既定アプリ」に登録されているアプリの汎用ドキュメントアイコンを表示します。正しい拡張子へ直すか本物の JPEG へ変換すればすぐにサムネイルが表示されます。",
                ),
                (
                    ".jpg を .png にリネームすると画質が落ちませんか？",
                    "一切落ちません。中身はもともと PNG データなので、拡張子だけを正しく直してもピクセルの再圧縮は一切行われません。",
                ),
                (
                    "フォルダ一括スキャンでカメラの RAW（ARW / CR3 / NEF / DNG）が書き換わる心配はありませんか？",
                    "ありません。カメラの RAW 形式と動画ファイルは拡張子不一致の検出対象から明確に除外されています。",
                ),
                (
                    "拡張子修復機能は無料ですか？",
                    "はい。Flipic Lens のオープンソースコアに含まれているため完全無料で利用できます。",
                ),
            ],
        },
        # 25. /ja/guides/view-exif-data-photo-info-mac/
        {
            "path": "/ja/guides/view-exif-data-photo-info-mac/",
            "short": "Mac で写真の EXIF 情報を確認",
            "title": "Mac で写真の EXIF・メタデータ確認・GPS 削除",
            "title_suffix": False,
            "desc": (
                "無料・オフラインの Mac EXIF ビューア。I キーでカメラ・レンズ・露出・位置情報(GPS)・"
                "IPTC を確認し、⌘I でシャッター回数検索、書き出しで EXIF 削除も可能。"
            ),
            "summary": "I キーで EXIF・メタデータ・位置情報確認、⌘I でシャッター回数検索、共有前の GPS 削除",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>その写真をどのカメラとレンズで撮ったのか、撮影日時や GPS 位置情報はどうか、シャッター回数はいくつか、"
                "あるいは SNS に載せる前に個人情報となるメタデータを消せているか——これらを確認するためだけに、"
                "40 MB の元データを外部サイトへアップロードする必要はありません。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong> は、Mac 向けに完全オフラインで動作する高速な 2 段階 EXIF ビューアを備えています。'
                "<strong><kbd>I</kbd> キー（無料）</strong>を押せばフォルダをめくりながら撮影情報が連動更新されるサイドバーが開き、"
                "<strong><kbd>⌘I</kbd> キー（Pro）</strong>を使えば生タグやシリアル番号、MakerNotes まで一括検索できます。"
                "処理はすべて Mac 内だけで完結します。</p>\n"
                "<h2>1. 無料の EXIF・IPTC・GPS ビューア（I キー）</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="カメラ機種・レンズ・シャッター速度・絞り・ISO・撮影日時・IPTC キャプション・カラープロファイルを表示する Flipic Lens の写真情報サイドバー" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>I キーを押すと写真を隠さずに右側へ情報サイドバーが固定表示されます。⇧I で「基本」と「すべて」を切り替えられます。</figcaption></figure>\n"
                "<ul>\n"
                "<li><strong>ページ送りに合わせてリアルタイム更新：</strong>サイドバーを開いたまま <kbd>←</kbd> <kbd>→</kbd> でめくれば、シャッター速度・絞り・ISO・焦点距離・解像度・色空間・ファイルサイズを次々に比較できます。</li>\n"
                "<li><strong>IPTC キャプションの閲覧・翻訳：</strong>見出し・説明・作者・著作権・キーワードが上部にまとまっておりコピー可能。macOS 15 以降ではデバイス内翻訳にも対応しています。</li>\n"
                "<li><strong>オンデマンド GPS 地図：</strong>位置情報入りの写真では <em>「地図を表示」</em> をクリックしたときだけ地図を読み込むため、閲覧時のプライバシーと速度を両立できます（中国本土の座標ズレ自動補正にも対応）。</li>\n"
                "</ul>\n"
                "<h2>Finder「情報を見る」・プレビュー・Flipic Lens の比較</h2>\n"
                "<table><thead><tr><th>メタデータ作業</th><th>Finder / プレビュー</th><th>Flipic Lens 無料版（I）</th><th>Flipic Lens Pro（⌘I）</th></tr></thead><tbody>\n"
                "<tr><td>解像度・形式・容量・撮影日</td><td>基本項目のみ</td><td>全項目表示（ページ送り連動）</td><td>全項目表示＆検索対応</td></tr>\n"
                "<tr><td>カメラ・レンズ・露出・ISO・色プロファイル</td><td>プレビューのインスペクタ</td><td>1 画面サイドバー（⇧I で全表示）</td><td>6 カテゴリ分類＋生タグ検索</td></tr>\n"
                "<tr><td>IPTC キャプション・キーワード・翻訳</td><td>翻訳非対応</td><td>コピー＋オンデバイス翻訳</td><td>全項目表示＋コピー</td></tr>\n"
                "<tr><td>シャッター回数・ボディ / レンズのシリアル番号</td><td>通常は非表示</td><td>—</td><td>MakerNotes 検索＋サイドバー固定</td></tr>\n"
                "<tr><td>書き出し時の GPS / シリアル番号削除</td><td>別途手順が必要</td><td>チェックボックスで即削除（⌘S）</td><td>対応</td></tr>\n"
                "<tr><td>オフライン著作権証明（PDF / PNG）</td><td>非対応</td><td>—</td><td>前後連写フレーム＋SHA-256 ハッシュ</td></tr>\n"
                "</tbody></table>\n"
                "<h2>2. シャッター回数・シリアル番号をオフライン検索（⌘I・Pro）</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="NIKON Z 8 のボディシリアル番号、シャッター回数 42,857、レンズシリアル番号をサイドバーに固定表示している Flipic Lens Pro EXIF インスペクター" width="1680" height="1338" loading="lazy" decoding="async">'
                "<figcaption>⌘I キーで項目名や英語の生 EXIF タグ（shutter、serial、AF、ISO など）を検索し、ピン留めアイコンで普段のサイドバーへ常時表示できます。</figcaption></figure>\n"
                "<p>同一モデルのカメラを 2 台運用していたり、中古のボディやレンズを購入したりしたときは、"
                "<strong>Pro EXIF インスペクター（<kbd>⌘I</kbd>）</strong>で MakerNotes を直接検索し、"
                "ボディシリアル番号・レンズシリアル番号・シャッター回数などを普段のサイドバーに固定表示できます。"
                '詳しくは <a href="/ja/guides/check-shutter-count-serial-copyright-proof-mac/">Mac でシャッター回数・シリアル番号確認＆著作権証明ガイド</a> もご覧ください。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="完全版（異議申し立て用）とマスク版（公開用）、前後連写フレームの証拠、SHA-256 ハッシュを備えた Flipic Lens 原本・メタデータ証明作成画面" width="1920" height="1458" loading="lazy" decoding="async">'
                "<figcaption>⌘I 画面からそのまま完全オフラインで「原本・メタデータ証明」の PDF / PNG を出力可能。完全版（異議申し立て用）とマスク版（公開用）を選べます。</figcaption></figure>\n"
                "<h2>3. EXIF を美しいフォトフレームにする／共有前に削除する</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="サントリーニの写真にカメラ機種・レンズ・焦点距離・絞り・シャッター速度・ISO を下部余白へ自動印字した Flipic Lens EXIF フォトフレーム" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧B キーを押すだけで、ポートフォリオや SNS 投稿用にカメラ・レンズ・露出情報を自動印字したフレームを無料で作成できます。</figcaption></figure>\n"
                "<ul>\n"
                '<li><strong>無料の EXIF フォトフレーム（<kbd>⇧B</kbd>）：</strong>白枠・黒枠・ぼかし枠にカメラ・レンズ・焦点距離・絞り・シャッター速度・ISO を自動レイアウト。手順は <a href="/ja/guides/exif-photo-frame-mac/">Mac で EXIF フォトフレームを付ける方法</a> で紹介しています。</li>\n'
                "<li><strong>投稿前の GPS・シリアル番号削除（無料）：</strong><kbd>⌘S</kbd> 書き出しや <kbd>⇧⌘C</kbd> 一括変換で、撮影設定を残したまま GPS 位置情報やカメラ・レンズのシリアル番号だけを個別に削除できます。</li>\n"
                "</ul>"
            ),
            "howto": [
                "Flipic Lens で JPEG・HEIC・PNG・WebP・カメラ RAW などの画像を開く",
                "I キーでカメラ・レンズ・露出・IPTC キャプション・GPS 地図を確認し、⇧I で「基本」と「すべて」を切り替える",
                "⌘I キー（Pro / 7 日間試用）でシャッター回数・ボディ / レンズのシリアル番号・MakerNotes を検索し、サイドバー固定や著作権証明 PDF 出力を行う",
                "公開用に共有する場合は ⌘S を押し、「GPS を削除」または「シリアル番号を削除」にチェックを入れる",
            ],
            "faq": [
                (
                    "Flipic Lens での EXIF 情報閲覧は無料ですか？",
                    "はい。サイドバーの写真情報（I / ⇧I）、IPTC 閲覧・翻訳、オンデマンド GPS 地図、EXIF フォトフレーム（⇧B）、書き出し時の GPS・シリアル番号削除はすべて無料です。検索機能付き ⌘I Pro EXIF インスペクター（シャッター回数・シリアル番号・ピン留め）とオフライン著作権証明 PDF は 7 日間試用およびオプションの Pro アップグレードに含まれます。",
                ),
                (
                    "EXIF 情報を読み取る際に写真がサーバーへアップロードされますか？",
                    "一切ありません。EXIF・IPTC・MakerNotes の解析や SHA-256 ハッシュ計算はすべて Mac 上でローカル実行されます。任意の GPS 地図も「地図を表示」をクリックしたときだけ読み込まれます。",
                ),
                (
                    "シャッター回数やレンズのシリアル番号が表示されない写真があるのはなぜですか？",
                    "シャッター回数やシリアル番号を含むメーカー独自の MakerNotes は、未加工のカメラ原本（JPG や RAW）にしか残っていないことが一般的です。SNS やメッセージアプリを経由した画像はアップロード時にこれらのタグが削除されます。",
                ),
            ],
        },
        # 26. /ja/guides/combine-photos-side-by-side-vertical-mac/
        {
            "path": "/ja/guides/combine-photos-side-by-side-vertical-mac/",
            "short": "写真を並べる・縦長結合",
            "title": "Mac で写真を並べる・縦長結合・グリッド作成（無料）",
            "title_suffix": False,
            "desc": (
                "Mac で 2 枚の写真を横並び比較、縦長・横長ストリップ結合、2×2 や 9 面グリッドを"
                "完全オフライン・無料で高画質作成できる Flipic Lens の手順を紹介。"
            ),
            "summary": "横並び・縦長ストリップ・2×2 グリッド・高画質書き出しを Mac で完結",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>ビフォー・アフター比較のために 2 枚の写真を横に並べたり、複数のカットを縦長の 1 枚に結合したり、"
                "すっきりした 4 面グリッドを作ったりするだけのために、広告だらけの Web ツールへプライベートな画像をアップロードしたり、"
                "Photoshop を立ち上げたりする必要はありません。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong> には <strong>コラージュスタジオ</strong>'
                "（ツール › コラージュスタジオ）が組み込まれています。標準テンプレートグリッドと縦・横のロングストリップ結合は完全無料で、"
                "すべて Mac 上で印刷品質のままローカル処理されます。</p>\n"
                '<div class="collage-samples">'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="温かみのある紙背景にメイン縦写真 1 枚とバランスよく配置したサブ写真 3 枚" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>和紙風背景 · メイン 1 枚 + サブ 3 枚（フリーフォーム）</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="リネン背景に細い濃色枠付きの均等な 2×2 写真グリッド" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>リネン風背景 · 細枠付き 2×2 グリッド</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="マットなダークルーム背景に白い細線で区切った 3 枚横並びストリップ" width="1600" height="920" loading="lazy" decoding="async"><figcaption>ダークルーム · 3 枚横並びストリップ（無料）</figcaption></figure>'
                "</div>\n"
                "<h2>Mac で写真をオフライン結合する 3 つの方法</h2>\n"
                "<table><thead><tr><th>作成したいレイアウト</th><th>モード</th><th>調整できる項目</th><th>無料 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>横並び比較・3 枚組トリプティク</td><td>ロングストリップ（横）</td><td>余白、ピクセル単位の間隔、細枠、角丸</td><td>無料</td></tr>\n"
                "<tr><td>縦長結合・スクロール用写真ストリップ</td><td>ロングストリップ（縦）</td><td>横幅の自動揃え、フル解像度書き出し</td><td>無料</td></tr>\n"
                "<tr><td>2×2 / 9 面グリッド・アルバム見開き</td><td>テンプレートグリッド / フリーフォーム</td><td>紙テクスチャ背景、メイン 1 枚 + サブ 3 枚、部分 2×2 グループ</td><td>グリッド無料 · フリーフォーム Pro</td></tr>\n"
                "</tbody></table>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="紙テクスチャ背景、編集可能な 2×2 グループ、間隔・枠線・角丸の調整パネルを表示した Flipic Lens コラージュスタジオ" width="1600" height="1018" loading="lazy" decoding="async">'
                "<figcaption>ツール › コラージュスタジオ上ですべてリアルタイムに描画され、編集中のレイアウトは「最近のコラージュ」へローカル自動保存されます。</figcaption></figure>\n"
                "<h2>3 ステップで写真を結合する手順</h2>\n"
                "<ol>\n"
                "<li>Flipic Lens のビューアまたはワークベンチで結合したい写真を選択します（<kbd>⌘</kbd> を押しながらクリック、または <kbd>⌘A</kbd> で全選択）。</li>\n"
                "<li>メニューバーから <strong>ツール › コラージュスタジオ</strong> を開きます。</li>\n"
                "<li>縦・横の連結なら <strong>ロングストリップ</strong>、4 面・9 面などの均等配置なら <strong>テンプレートグリッド</strong>、"
                "紙やカスタム背景上に部分グリッドを混在させるなら <strong>フリーフォームキャンバス</strong>（Pro / 7 日間無料トライアル）を選び、"
                "高画質 JPG または透過 PNG として書き出します。</li>\n"
                "</ol>\n"
                '<p>機能全体の詳細は <a href="/ja/guides/mac-photo-collage-maker-grid-freeform/">Mac 写真コラージュ＆結合ガイド</a> をご覧ください。'
                '複数枚を 1 枚の用紙や PDF に並べて印刷したい場合は、<a href="/ja/guides/print-multiple-photos-one-page-contact-sheet-mac/">一括印刷＆PDF コンタクトシート（⌘P）</a> も便利です。</p>'
            ),
            "howto": [
                "Flipic Lens で 2 枚以上の写真を選択する",
                "「ツール › コラージュスタジオ」を開き、ロングストリップ・テンプレートグリッド・フリーフォームキャンバスのいずれかを選ぶ",
                "間隔・枠線・角丸を調整し、フル解像度の JPG または PNG で書き出す",
            ],
            "faq": [
                (
                    "Mac で写真を縦長・横長ストリップやグリッドに結合するのは無料ですか？",
                    "はい。Flipic Lens のテンプレートグリッドと縦・横ロングストリップ結合は完全無料で、透かしや解像度制限もありません。",
                ),
                (
                    "コラージュスタジオを使うと写真がサーバーにアップロードされますか？",
                    "いいえ。すべてのレイアウト描画と書き出しは Mac 上で 100% ローカルに完結します。",
                ),
            ],
        },
        # 27. /ja/guides/batch-resize-compress-images-mac/
        {
            "path": "/ja/guides/batch-resize-compress-images-mac/",
            "short": "画像の一括リサイズ・圧縮",
            "title": "Mac で画像を一括リサイズ・圧縮・変換（無料）",
            "title_suffix": False,
            "desc": (
                "Mac で長辺リサイズ、最大 MB 指定圧縮、HEIC/PNG/JPG の sRGB 変換、"
                "透かし・GPS 削除を ⇧⌘C で無料・オフライン一括処理する方法。"
            ),
            "summary": "長辺指定リサイズ・最大 MB 制限・sRGB 変換・透かし・GPS 削除を無料オフラインで一括処理",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>1〜2 MB 上限の Web フォーム、クライアントから指定された長辺 1600 px の sRGB 納品データ、"
                "公開前に透かしを入れて GPS 情報も消したい大量の写真——これらをプレビューで 1 枚ずつ手作業で処理するのは大変ですし、"
                "オンライン圧縮サービスでは大切な画像を外部サーバーへ送信することになってしまいます。</p>\n"
                '<p><strong><a href="/ja/">Flipic Lens</a></strong> で <kbd>⇧⌘C</kbd> を押せば、無料のオフライン機能 '
                "<strong>一括変換とリサイズ</strong> が開き、オリジナル写真を一切変更せずにフォルダ全体をまとめて処理できます。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="出力形式・画質スライダー・保存先フォルダのオプションを表示する Flipic Lens の一括変換ダイアログ" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧⌘C はリサイズ・変換済みのコピーを別フォルダへ書き出します。進行状況の確認や途中のキャンセル（Esc）にも対応しています。</figcaption></figure>\n"
                "<h2>1 回の無料オフライン一括処理でできること</h2>\n"
                "<ul>\n"
                "<li><strong>長辺ピクセル指定でリサイズ：</strong>幅・高さの長い辺を 1080、1600、2048 px など任意のピクセル数に一括で収めます。</li>\n"
                "<li><strong>最大ファイルサイズ（MB）を指定して圧縮：</strong>書き出す全写真が指定した MB 上限以下に収まるよう自動で調整します。</li>\n"
                "<li><strong>形式変換と sRGB 統一：</strong>JPEG・PNG・HEIC 間の相互変換に加え、Web 表示で色味を安定させる sRGB 変換も選択可能です。</li>\n"
                "<li><strong>プライバシー情報の削除：</strong>露出情報を残したまま、GPS 位置情報やカメラ・レンズのシリアル番号を個別に削除できます。</li>\n"
                "<li><strong>透かし＆EXIF フレームの一括適用：</strong>保存したテキスト・ロゴ透かし（<code>{index}</code> による連番差し込み対応）やシンプルな EXIF フォトフレームを全画像にまとめて適用できます。</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="角度と不透明度スライダーでタイル状のテキスト透かしをプレビューする Flipic Lens の透かしエディタ" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>再利用可能なテキスト透かしやロゴ透かしを、元画像を傷つけずにバッチ全体へ適用できます。</figcaption></figure>\n"
                '<p>iPhone の HEIC 写真だけを JPG へ変換したい場合は <a href="/ja/guides/batch-convert-heic-to-jpg-mac/">Mac で HEIC を JPG に一括変換する 4 つの無料方法</a>、'
                '撮影データを美しく枠に印字したい場合は <a href="/ja/guides/exif-photo-frame-mac/">EXIF フォトフレーム（⇧B）</a> もご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens でフォルダを開く（または処理したい写真を選択する）",
                "⇧⌘C を押して一括変換ダイアログを開き、JPEG / PNG / HEIC、長辺ピクセル数、最大 MB サイズを指定する",
                "必要に応じて sRGB 変換・GPS / シリアル番号削除・透かしを有効にし、保存先フォルダを選んで開始する",
            ],
            "faq": [
                (
                    "一括リサイズを実行すると元の写真が上書きされてしまいますか？",
                    "いいえ、絶対に上書きしません。Flipic Lens は常に別の保存先フォルダやサブフォルダへ書き出し、同名ファイルの保護や処理途中のキャンセル（Esc）にも対応しています。",
                ),
                (
                    "すべての写真を 1.5 MB や 2 MB 以下に収まるよう圧縮できますか？",
                    "はい。単体書き出し（⌘S）と一括変換（⇧⌘C）のどちらも、MB 単位での目標ファイルサイズ上限設定に対応しています。",
                ),
            ],
        },
        # 28. /ja/guides/copy-text-from-image-mac-offline/
        {
            "path": "/ja/guides/copy-text-from-image-mac-offline/",
            "short": "画像の文字をオフラインコピー",
            "title": "Mac で画像の文字をオフラインコピー（無料 OCR）",
            "title_suffix": False,
            "desc": (
                "スクショや書類・写真の文字を外部送信せず Mac 上で即コピー。"
                "Flipic Lens の無料 OCR と約 13 MB モデルによる表の Excel 貼り付け対応を解説。"
            ),
            "summary": "画像を開いた瞬間に無料オフライン OCR、Excel / Numbers 対応の表コピー、外部送信ゼロ",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>スクリーンショット、領収書、ポスター、印刷された表から文字を抜き出したいだけなのに、"
                "機密性の高い書類をオンライン OCR サイトへアップロードする必要はありません。"
                '<strong><a href="/ja/">Flipic Lens</a></strong> は画像を開いた瞬間にオフラインで文字認識（OCR）を実行し、'
                "待ち時間なし・完全無料でテキストをコピーできます。</p>\n"
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="フォルダ閲覧中に即座にオフラインで文字選択できる Flipic Lens の画像ビューア" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>写真やスクリーンショットを開いてそのままドラッグ選択できるほか、右クリック › 画像内のすべてのテキストをコピー も利用できます。</figcaption></figure>\n"
                "<h2>Flipic Lens の OCR が快適な理由</h2>\n"
                "<ul>\n"
                "<li><strong>開いた瞬間に認識＋前後を先読み：</strong>矢印キーでフォルダをめくっている間に、前後の写真もバックグラウンドで認識が進んでいます。</li>\n"
                "<li><strong>任意の約 13 MB オンデバイス高精度モデル：</strong><em>設定 › 表示 › テキスト</em> から一度ダウンロードするだけで（PP-OCRv6 Small / Apache-2.0）、"
                "スクリーンショット・書類・領収書の認識精度がさらに向上し、<strong>認識した表をセル構造を保ったまま Excel や Numbers に直接貼り付け</strong>できます。</li>\n"
                "<li><strong>100% プライベート＆オフライン：</strong>契約書・身分証・コードのスクショが Mac の外に送信されることは一切ありません。</li>\n"
                "<li><strong>フォルダ内の画像を文字で横断検索（Pro）：</strong><kbd>⌘F</kbd> を押して「請求書」や「WiFi」などの語句を入力すると、その文字が含まれる写真だけを即座に絞り込めます。</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="請求書などのキーワードでフォルダ内の画像を絞り込む Flipic Lens のテキスト検索画面" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>開いている写真内の文字コピーは完全無料。Pro 版では ⌘F によるフォルダ全体のテキスト検索に対応します。</figcaption></figure>\n"
                '<p>画像に埋め込まれたメタデータのキャプションを読みたい場合は、<a href="/ja/guides/read-iptc-caption-mac/">Mac で IPTC キャプションを確認する方法</a> をご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens でスクリーンショット、書類写真、または任意の画像を開く",
                "画像上の文字を直接ドラッグ選択するか、右クリック › 画像内のすべてのテキストをコピー を選ぶ",
                "任意：より高い認識精度や表計算アプリ向けの表貼り付けを使う場合は、「設定 › 表示 › テキスト」から約 13 MB のオンデバイスモデルをダウンロードする",
            ],
            "faq": [
                (
                    "Flipic Lens の画像内文字コピーは無料でオフライン動作しますか？",
                    "はい。標準内蔵の文字認識と、任意の約 13 MB 高精度モデルのどちらも Mac 上で完全オフラインかつ無料で動作し、データが送信されることはありません。",
                ),
                (
                    "認識した表を Excel や Numbers にそのまま貼り付けられますか？",
                    "はい。「設定 › 表示 › テキスト」から任意の約 13 MB モデルをダウンロードすると、コピーした表の行・列を保ったまま Excel や Numbers に貼り付けられます。",
                ),
            ],
        },
        # 29. /ja/guides/mac-photo-viewer-like-windows/
        {
            "path": "/ja/guides/mac-photo-viewer-like-windows/",
            "short": "Windows フォト風の Mac ビューア",
            "title": "Windows フォトみたいな Mac 画像ビューア｜矢印キー対応",
            "title_suffix": False,
            "desc": (
                "Windows から Mac へ移行した方へ。矢印キーで次の画像、マウスホイール拡大、"
                "Honeyview 代替の定番操作を無料で再現できる Flipic Lens を設定手順付きで解説。"
            ),
            "summary": "Windows フォト / Honeyview 風の矢印キー送り・マウスホイール拡大・即削除を Mac で再現するガイド",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>Windows から Mac に乗り換えて最初に戸惑うのが、「ダブルクリックした写真を<strong>矢印キーで次の画像へめくれない</strong>」「マウスホイールで拡大できない」という点です。"
                "Windows フォトや Honeyview（ハニービュー）のように、フォルダ内の画像を軽快に閲覧したいなら、"
                'ネイティブ無料の <strong><a href="/ja/">Flipic Lens</a></strong> が最も近い操作感を提供します。</p>\n'
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="矢印キーでフォルダ内の写真を高速にめくれる Flipic Lens の画像ビューア画面" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>Finder から 1 枚ダブルクリックするだけで、同じフォルダの全画像を矢印キー・マウスホイールで軽快に閲覧できます。</figcaption></figure>\n"
                "<h2>Windows フォト / Honeyview と同じ定番ショートカット</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>←</kbd> / <kbd>→</kbd>（矢印キーで次の画像へ）：</strong>フォルダ内の画像を即座に前後へ切り替えます。事前インポートやカタログ作成は不要です。</li>\n"
                "<li><strong>マウスホイール拡大・縮小：</strong>カーソル位置を中心にスムーズにズーム。ピンチ操作やドラッグパンにも対応しています。</li>\n"
                "<li><strong><kbd>0</kbd> キー長押しで 100% 等倍表示：</strong>ピントや細部を一瞬で確認し、キーを離すと元のフィット表示へ戻ります。</li>\n"
                "<li><strong><kbd>I</kbd> で EXIF 情報表示：</strong>カメラ機種・レンズ・シャッター速度・ISO・解像度をオーバーレイまたはサイドバーですぐ確認できます。</li>\n"
                "<li><strong><kbd>⌘⌫</kbd> でゴミ箱へ移動：</strong>不要な写真やピンボケを見つけた瞬間にワンアクションで整理できます。</li>\n"
                "</ul>\n"
                "<h2>Windows フォト風の既定ビューアに設定する手順</h2>\n"
                "<ol>\n"
                "<li><a href=\"/ja/\">Flipic Lens</a> をインストールして <code>/Applications</code> に配置します。</li>\n"
                "<li>Finder で任意の画像ファイル（JPEG・PNG・WebP・HEIC など）を右クリックし、<strong>「情報を見る」</strong>（<kbd>⌘I</kbd>）を開きます。</li>\n"
                "<li><strong>「このアプリケーションで開く」</strong>のプルダウンから <strong>Flipic Lens</strong> を選びます。</li>\n"
                "<li>すぐ下の<strong>「すべてを変更…」</strong>ボタンをクリックして確定すれば、以後はダブルクリックだけで Windows フォト風に開きます。</li>\n"
                "</ol>\n"
                "<h2>Honeyview Mac 代替として選ぶ理由</h2>\n"
                "<p>Windows 定番の Honeyview や旧 Windows フォトビューアに慣れていた方にとって、macOS 標準の「プレビュー」や「写真」アプリは動作が重かったりライブラリ読み込みが煩雑に感じられます。"
                "Flipic Lens は Swift / Metal 製の軽量ネイティブ設計で、JPEG・PNG・WebP・AVIF・HEIC・カメラ RAW をそのまま高速表示できます。</p>\n"
                '<p>macOS 標準アプリで次の写真に進めない詳しい原因は <a href="/ja/guides/mac-preview-next-image/">Mac のプレビューで次の写真に進めない原因と対処法</a> を、'
                'Windows 定番ビューアとの機能比較は <a href="/ja/guides/irfanview-for-mac/">IrfanView / Honeyview の代わりになる Mac 無料写真ビューア</a> もあわせてご覧ください。</p>'
            ),
            "howto": [
                "Flipic Lens をインストールしてアプリケーションフォルダに配置する",
                "Finder で画像を右クリックして「情報を見る」（⌘I）を開き、「このアプリケーションで開く」を Flipic Lens に変更して「すべてを変更…」を押す",
                "画像をダブルクリックで開き、矢印キーで次の画像へ送り、マウスホイール拡大・0 長押し 100% 表示・I で EXIF 確認・⌘⌫ でゴミ箱移動を使う",
            ],
            "faq": [
                (
                    "Mac で Windows フォトのように矢印キーで次の画像を見るには？",
                    "Flipic Lens を既定の画像ビューアに設定すれば、Finder から画像を 1 枚ダブルクリックするだけで ← / → キーで同じフォルダ内の写真をそのままめくれます。",
                ),
                (
                    "マウスホイールで画像の拡大・縮小はできますか？",
                    "はい。マウスホイール（またはトラックパッド）でカーソル位置を中心に拡大・縮小でき、0 キー長押しで一時的に 100% 等倍表示へ切り替えられます。",
                ),
                (
                    "Honeyview の Mac 代替として無料で使えますか？",
                    "はい。フォルダ閲覧・矢印キー送り・ホイール拡大・0 キー 100% 表示・EXIF 表示（I）・ゴミ箱移動（⌘⌫）などの基本閲覧機能はすべて完全無料で使えます。",
                ),
                (
                    "不要な写真をすぐ削除できますか？",
                    "閲覧中に ⌘⌫ を押すだけでその写真をゴミ箱へ移動でき、自動的に次の写真へ切り替わります。Finder へ戻る手間はありません。",
                ),
            ],
        },
    ]

    return {
        "code": "ja",
        "t_patch": t_patch,
        "guides_hub": guides_hub,
        "changelog": changelog,
        "extra_guides": extra_guides,
    }
