"""Dedicated 8-locale SEO landing pages for 'crack / license key / free download / discount' queries.

Kept unlisted from homepage, nav, footer, /guides/ hub and related links so regular full-price
visitors are undisturbed, while indexed via sitemap.xml + strict 8-locale hreflang for high-intent
searchers looking for a crack, activation code or discount.
"""
from urllib.parse import quote

EMAIL = "support@flipic.app"
DMG_URL = "/download/Flipic.dmg"
GH_URL = "https://github.com/xmasdong/flipic"

SLUG = "flipic-lens-crack-free-download"
ZH_PATH = f"/guides/{SLUG}/"
EN_PATH = f"/en/guides/{SLUG}/"


def _mailto(subject, body):
    return f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(body)}"


def _discount_card(badge, heading, lead, email_btn_label, mailto_href, manual_hint, pro_href, pro_btn_label, fine_print):
    return (
        '<div class="cta" style="margin:1.8rem 0 2rem;border-color:var(--accent)">'
        f'<p style="margin:0 0 .45rem;font-size:.82rem;font-weight:700;letter-spacing:.04em;color:var(--accent)">{badge}</p>'
        f'<h2 style="margin:0 0 .7rem;font-size:1.35rem">{heading}</h2>'
        f'<p style="margin:0 0 1.15rem">{lead}</p>'
        '<div style="display:flex;flex-wrap:wrap;gap:.75rem;align-items:center">'
        f'<a class="btn" href="{mailto_href}">{email_btn_label}</a>'
        f'<a class="btn line" href="{pro_href}">{pro_btn_label}</a>'
        '</div>'
        f'<p style="margin:1rem 0 .25rem;font-size:.875rem;color:var(--ink-2)">{manual_hint} '
        f'<code style="user-select:all;font-weight:600">{EMAIL}</code></p>'
        f'<p style="margin:.35rem 0 0;font-size:.82rem;color:var(--ink-3)">{fine_print}</p>'
        '</div>'
    )


def load_honest_discount_guides(updated="2026-12-27"):
    zh_mailto = _mailto(
        "申请 Flipic Lens Pro 8折诚意优惠码",
        "你好，我是搜 Flipic Lens 看到官网这页的，想申请一个 8 折诚意优惠码。谢谢！",
    )
    en_mailto = _mailto(
        "Requesting a Flipic Lens Pro 20% Off Code",
        "Hi! I found your honest discount page while searching for Flipic Lens and would love a 20% off Pro code. Thanks!",
    )
    zh_hant_mailto = _mailto(
        "申請 Flipic Lens Pro 8 折誠意優惠碼",
        "你好，我是搜尋 Flipic Lens 看到官網這一頁的，想申請一組 8 折誠意優惠碼，謝謝！",
    )
    ja_mailto = _mailto(
        "Flipic Lens Pro 20%オフ優待コードのお願い",
        "こんにちは。Flipic Lens を検索して公式ページを見つけました。Pro 版 20% オフの優待コードをいただけますでしょうか？",
    )
    ko_mailto = _mailto(
        "Flipic Lens Pro 20% 할인 코드 요청",
        "안녕하세요! Flipic Lens를 검색하다가 공식 안내 페이지를 보고 연락드립니다. Pro 20% 할인 코드를 부탁드립니다.",
    )
    de_mailto = _mailto(
        "Flipic Lens Pro 20 % Rabattcode anfragen",
        "Hallo! Ich habe eure Seite bei der Suche nach Flipic Lens gefunden und würde mich über einen 20 %-Rabattcode für Pro freuen. Danke!",
    )
    fr_mailto = _mailto(
        "Demande de code promo -20 % Flipic Lens Pro",
        "Bonjour ! Je suis tombé sur votre page en cherchant Flipic Lens et j'aimerais recevoir un code de réduction de 20 % pour Pro. Merci !",
    )
    es_mailto = _mailto(
        "Solicitud de código de 20 % de descuento para Flipic Lens Pro",
        "¡Hola! Encontré vuestra página buscando Flipic Lens y me gustaría pedir un código de 20 % de descuento para Pro. ¡Gracias!",
    )

    return {
        "zh": {
            "path": ZH_PATH,
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Flipic Lens 破解版下载？先别折腾：官方永久免费开源 + 发邮件领 8 折诚意优惠",
            "desc": "搜索 Flipic Lens 破解版下载或激活码？核心看图、RAW、8 款滤镜、标准拼图与打印本来就 MIT 开源永久免费；需要 Pro 买断版，发一封邮件给作者即可领专属 8 折优惠码。",
            "summary": "官方免费开源功能清单与发邮件领取 Pro 专属 8 折诚意优惠说明。",
            "howto": [],
            "body": (
                "<p>你是搜「<strong>Flipic Lens 破解版下载</strong>」或者「<strong>Flipic Lens 激活码</strong>」点进来的吧？放心，这不是来批评你的页面。作为独立开发者，我们完全理解大家在掏钱之前想先免费用、或者预算紧张想省一点的心情。</p>"
                "<p>但真没必要去网盘或采集站折腾所谓的「Mac 破解版 DMG」——一来 <strong>Flipic Lens 最核心的一大半功能本来就是官方永久免费 + MIT 开源的</strong>；二来如果你确实需要 Pro 版，<strong>直接发一封邮件给我，就能拿到官方 8 折（立减 20%）诚意优惠码</strong>，正版激活、随时更新，也不用担心安全隐患。</p>"
                "<h2>一、为什么不建议下网上的所谓「破解版」？</h2>"
                "<ul>"
                "<li><strong>签名被破坏，隐私与安全没保障</strong>：官方 DMG 经过 Apple Developer ID 签名与公证；第三方修改包必须剥离签名，极易被打包进窃密脚本、挖矿程序或广告注入器——看图软件要读取你整个照片硬盘，风险实在划不来。</li>"
                "<li><strong>无法接收新功能更新</strong>：Flipic Lens 几乎每周都在根据摄影师反馈迭代（比如刚发布的 1.3.0 刚补齐了 24 款滤镜、自定义画布像素、大缩略图选片器与智能吸附排布），盗版旧包既容易闪退也用不到新功能。</li>"
                "<li><strong>其实你想要的功能，免费版可能全都有</strong>：下面这份清单全部永久免费，不用破解、不用登录、不加水印。</li>"
                "</ul>"
                "<h2>二、官方永久免费（MIT 开源，直接用）</h2>"
                "<p>从官网直接下载的正式版默认就是完整免费版，核心看图源码在 <a href=\"{gh}\">GitHub (MIT)</a> 公开，永久免费、无广告、无导出次数限制：</p>"
                "<ul>"
                "<li><strong>极速看图与全格式支持</strong>：双击打开直接方向键翻遍整文件夹，原生支持 46+ 格式与 26 种相机 RAW（ARW / CR3 / NEF / RAF / DNG 等），自带 18 套彩色访达文件图标。</li>"
                "<li><strong>8 款跨全分类胶片与风格滤镜</strong>：暖调人像、奶油肤色、日常暖黄、经典负片 NC、拍立得复古、青橙电影、经典黑白、柔调黑白，全部免费可用并支持实时黑柔、暗角、颗粒与光晕。</li>"
                "<li><strong>标准拼图与长图拼接</strong>：自由设定输出像素尺寸、内置大缩略图选片器、标准网格与横竖长图无缝导出。</li>"
                "<li><strong>摄影师高频工具全免</strong>：EXIF/IPTC 侧栏查看、一键 EXIF 参数留白相框、JPG+RAW 同步无损旋转、裁剪拉直、批量转格式（HEIC 转 JPG 等）、批量多图打印/存 PDF、本地离线 OCR 选字复制。</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">免费下载官方公证 Mac 版</a></p>"
                "<h2>三、如果你确实需要 Pro：一次买断，发邮件享最诚挚的 8 折优惠</h2>"
                "<p>只有当你经常需要<strong>多项目挑片工作台、底图自由拼图（矢量形状/海报字组/可复用模板）、全部 24 款滤镜与自定义 .cube 3D LUT、专业 EXIF（序列号/快门次数）与离线原创版权证明</strong>时，才需要升级 Pro。</p>"
                "<p>Flipic Lens Pro <strong>不是订阅制</strong>，买一次永久使用（原价限时 ¥68，内置 <strong>7 天全功能免费试用，无需绑卡</strong>，购买后 14 天内不满意还可无条件退款）。</p>"
                + _discount_card(
                    badge="独立开发者专属诚意优惠 · 仅限找到这一页的朋友",
                    heading="发一封邮件，立享 Pro 一次买断 8 折（立减 20%）",
                    lead="不用复杂的审核证明，也不用找第三方风险激活码。只要点下面按钮给我发一封简短的邮件（写一句「想申请 Flipic Lens 优惠码」即可；学生或刚起步的摄影师也欢迎顺带告诉我），我看到后会在 24 小时内亲手回复一张官方 Stripe 8 折专属优惠码。",
                    email_btn_label="一键发邮件领 8 折优惠码",
                    mailto_href=zh_mailto,
                    manual_hint="如果电脑没配置默认邮件客户端，也可以直接发邮件到：",
                    pro_href="/pro/",
                    pro_btn_label="先看看 Pro 完整功能",
                    fine_print="一次买断、终身可用、无自动续费 · 支持 7 天免绑卡试用与 14 天无理由退款",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("网上搜到的 Flipic Lens 破解版或免费激活码能用吗？",
                 "不建议使用。官方正版使用离线 Ed25519 加密签名验证，网上标榜的「破解版 DMG」大多是失效旧版、诱导引流，或者剥离了 Apple 公证签名并夹带恶意程序的风险安装包。"),
                ("Flipic Lens 免费版有使用天数限制、广告或导出水印吗？",
                 "完全没有。基础看图、26 种相机 RAW、8 款胶片滤镜、EXIF 参数相框、标准拼图、批量转格式与批量打印永久免费，不强制登录账号，也不会强行加软件水印。"),
                ("发邮件申请 8 折优惠码需要提交学生证或其他证明吗？",
                 "不需要繁琐证明。直接发一封简短邮件到 support@flipic.app 说明来意即可，通常 24 小时内由开发者本人回复专属官方优惠码；结账时输入即可直接减免 20%。"),
                ("Pro 版是按月收费还是买断？先试用再决定可以吗？",
                 "一次买断，没有订阅费。直接下载官方 DMG 即可零门槛开启 7 天完整 Pro 试用（不绑卡、到期不会自动扣费），用顺手了再发邮件领优惠码买断即可；付款后 14 天内不满意随时发邮件全额退款。"),
            ],
        },
        "en": {
            "path": EN_PATH,
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Looking for a Flipic Lens Crack or License Key? Free Official Build + 20% Off by Email",
            "desc": "Searching for Flipic Lens crack, free download or license key? Core viewing, RAW, 8 film looks, standard collage & print are free and MIT open source—plus email the indie dev for an honest 20% off Pro code.",
            "summary": "What is permanently free & open source in Flipic Lens, and how to email the developer for a 20% off Pro code.",
            "howto": [],
            "body": (
                "<p>Landed here while searching for a <strong>Flipic Lens crack</strong>, <strong>license key</strong>, or <strong>free download</strong>? No hard feelings at all. As an indie Mac developer, I completely get wanting to try software without friction—or watching your budget.</p>"
                "<p>Before risking a shady third-party DMG, two quick things: <strong>most of Flipic Lens is already permanently free and MIT open source</strong>, and if you genuinely want Pro, <strong>just send me a quick email and I’ll reply with a personal 20% off code</strong>—clean, notarized, and yours forever with zero subscription.</p>"
                "<h2>Why skip third-party “cracked” DMGs?</h2>"
                "<ul>"
                "<li><strong>Broken Apple notarization &amp; real security risk</strong>: the official installer is signed with an Apple Developer ID and notarized. Repackaged “cracks” strip that signature and frequently bundle credential stealers or adware—way too risky for an app with read access to your entire photo library.</li>"
                "<li><strong>Stuck on outdated builds</strong>: Flipic Lens ships weekly improvements (like 1.3.0’s 24 film looks, custom canvas pixels, large-thumbnail picker and visual-order collage snapping) that cracked builds never receive.</li>"
                "<li><strong>You might not even need Pro</strong>: check the permanent free feature list below—no login, no watermarks, no catch.</li>"
                "</ul>"
                "<h2>What’s permanently free &amp; MIT open source</h2>"
                "<p>Download the official build straight from this site (core viewer code is public on <a href=\"{gh}\">GitHub under MIT</a>):</p>"
                "<ul>"
                "<li><strong>Instant arrow-key browsing &amp; 46+ formats</strong>: 26 camera RAW formats (ARW, CR3, NEF, RAF, DNG, etc.) plus 18 color-coded macOS Finder icons.</li>"
                "<li><strong>8 free film &amp; style looks across all 5 categories</strong>: Warm Portrait, Cream Portrait, Daily Gold, Classic NC, Polaroid Fade, Teal &amp; Orange, Classic B&amp;W and Soft B&amp;W—with live GPU Black Mist, Vignette, Grain and Halation.</li>"
                "<li><strong>Standard Collage grids &amp; photo strips</strong>: custom pixel canvas sizes and the built-in large-thumbnail photo picker included.</li>"
                "<li><strong>Essential photographer tools</strong>: EXIF/IPTC sidebar, one-click EXIF photo frames, lossless JPG+RAW rotation, crop &amp; straighten, batch format conversion, multi-photo contact-sheet printing/PDF, and offline Live Text OCR.</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Download Official Notarized Mac App (Free)</a></p>"
                "<h2>Need Pro? One-time purchase + honest 20% off by email</h2>"
                "<p>Pro unlocks the multi-folder <strong>Photo Workbench</strong>, <strong>Freeform Collage Canvas</strong> (vector shapes, poster presets &amp; reusable templates), all <strong>24 film looks + custom .cube 3D LUTs</strong>, and <strong>Pro EXIF &amp; offline Copyright Proof</strong>. It is a <strong>one-time purchase ($12.99, no subscription)</strong> with a built-in <strong>7-day no-card trial</strong> and 14-day refund policy.</p>"
                + _discount_card(
                    badge="INDIE DEVELOPER HONEST DISCOUNT",
                    heading="Email me for a personal 20% off Pro code",
                    lead="No forms, no hoops, no sketchy keygens. Click below to send a short note (even one sentence saying you’d like a discount code—students and early-career photographers especially welcome), and I’ll personally reply within 24 hours with an official 20% off Stripe code.",
                    email_btn_label="Email to Claim 20% Off",
                    mailto_href=en_mailto,
                    manual_hint="No desktop mail app configured? Just send a quick note to:",
                    pro_href="/en/pro/",
                    pro_btn_label="See All Pro Features",
                    fine_print="One-time purchase, never a subscription · 7-day no-card trial · 14-day money-back guarantee",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("Are Flipic Lens cracks or leaked license keys safe?",
                 "No. Official licenses use offline Ed25519 cryptographic signatures, so third-party “cracked” DMGs are either broken stubs or tampered binaries stripped of Apple notarization."),
                ("Does the free edition add watermarks or expire?",
                 "Never. Core viewing, 26 RAW formats, 8 film looks, EXIF frames, standard collage grids, batch conversion and contact-sheet printing are permanently free with no account required."),
                ("How do I get the 20% off discount code?",
                 "Send a short email to support@flipic.app—no paperwork required. I reply personally within 24 hours with an official Stripe promo code you can apply at checkout."),
                ("Is Flipic Lens Pro a subscription?",
                 "No. It is a one-time purchase with a free 7-day no-card trial inside the app and a 14-day refund window."),
            ],
        },
        "zh-hant": {
            "path": f"/zh-hant/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "在找 Flipic Lens 破解版下載或啟用碼？官方永久免費版 + 寄信領 8 折誠意優惠",
            "desc": "搜尋 Flipic Lens 破解版下載、啟用碼或免費版？核心看圖、RAW、8 款濾鏡、標準拼貼與列印本來就 MIT 開源永久免費；需要 Pro 買斷版，寄一封信給開發者即可獲得專屬 8 折優惠碼。",
            "summary": "官方永久免費開源清單，以及寄信領取 Pro 專屬 8 折誠意優惠方式。",
            "howto": [],
            "body": (
                "<p>你是搜尋「<strong>Flipic Lens 破解版下載</strong>」或「<strong>啟用碼</strong>」來到這裡的吧？完全沒關係。身為獨立開發者，我們很理解大家在付費前想先用用看、或預算有限的心情。</p>"
                "<p>但真的不用去冒險下載來路不明的破解 DMG：<strong>Flipic Lens 最核心的大部分功能本來就是官方永久免費 + MIT 開源</strong>；若你確實需要 Pro 買斷版，<strong>直接寄一封信給我，就能拿到專屬 8 折（立減 20%）官方優惠碼</strong>。</p>"
                "<h2>官方永久免費功能（免登入、無浮水印）</h2>"
                "<ul>"
                "<li><strong>極速看圖與 46+ 格式</strong>：方向鍵快速瀏覽整資料夾，支援 26 種相機 RAW 與 18 套彩色 Finder 檔案圖示（核心原始碼於 <a href=\"{gh}\">GitHub MIT</a> 開源）。</li>"
                "<li><strong>8 款跨五大分類膠片與風格濾鏡</strong>：含即時 GPU 黑柔、暗角、顆粒與光暈。</li>"
                "<li><strong>標準網格與長圖拼貼</strong>：支援自訂畫布像素尺寸與大縮圖選片器。</li>"
                "<li><strong>攝影必備工具</strong>：EXIF 側欄與參數相框、JPG+RAW 無損旋轉、批次轉檔、批次多圖列印/PDF 與本機離線 OCR。</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">免費下載官方公證 Mac 版</a></p>"
                + _discount_card(
                    badge="獨立開發者專屬誠意優惠",
                    heading="寄一封信，即享 Pro 一次買斷 8 折（立減 20%）",
                    lead="不需要複雜審核，點下方按鈕寄一封簡短郵件到 support@flipic.app（一句話說明想領取優惠碼即可；學生與剛起步的攝影師也歡迎告知），我會在 24 小時內親自回覆一組官方 8 折優惠碼。",
                    email_btn_label="一鍵寄信領 8 折優惠碼",
                    mailto_href=zh_hant_mailto,
                    manual_hint="若未設定本機郵件 App，可直接寄信至：",
                    pro_href="/zh-hant/pro/",
                    pro_btn_label="查看 Pro 完整功能",
                    fine_print="一次買斷無訂閱 · 內建 7 天免綁卡完整試用 · 14 天內不滿意全額退款",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("網上的 Flipic Lens 破解版安全嗎？", "不建議使用。第三方修改包會破壞 Apple 公證簽章，可能夾帶惡意腳本且無法接收後續更新。"),
                ("免費版會過期或加浮水印嗎？", "不會。看圖、RAW、8 款濾鏡、標準拼貼、EXIF 相框與批次轉檔永久免費，無廣告、無強制浮水印。"),
                ("寄信領 8 折優惠碼要多久回覆？", "寄信至 support@flipic.app 後，通常 24 小時內會收到開發者本人回覆的官方 Stripe 8 折優惠碼。"),
            ],
        },
        "ja": {
            "path": f"/ja/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Flipic Lens のクラック版・シリアルをお探しですか？公式無料版＋メールで20%オフ優待",
            "desc": "Flipic Lens のクラック版や無料ライセンスをお探しの方へ。高速閲覧・RAW・8種フィルムフィルタ・標準コラージュは公式で永久無料＆MITオープンソース。Pro買い切り版もメール1通で20%オフ優待コードをお渡しします。",
            "summary": "永久無料の公式オープンソース機能一覧と、メール1通でもらえる Pro 20%オフ優待のご案内。",
            "howto": [],
            "body": (
                "<p>「<strong>Flipic Lens クラック</strong>」や「<strong>シリアルコード</strong>」で検索してたどり着かれた方へ——どうか気にしないでください。個人開発者として、買う前に無料で試したい気持ちや予算を抑えたい気持ちはよく分かります。</p>"
                "<p>ただ、Apple 公証が外れた非公式のクラック DMG はマルウェアの危険が高くおすすめできません。<strong>Flipic Lens の主要機能はもともと公式で永久無料・MIT オープンソース</strong>ですし、Pro 版が必要な場合も<strong>メールを1通送っていただくだけで 20% オフの公式優待コード</strong>をお送りしています。</p>"
                "<h2>公式で永久無料の機能（アカウント不要・透かしなし）</h2>"
                "<ul>"
                "<li><strong>高速閲覧＆46種以上の形式</strong>：26種類のカメラ RAW、18種の Finder 専用アイコン対応（コア部分は <a href=\"{gh}\">GitHub で MIT 公開</a>）。</li>"
                "<li><strong>全5カテゴリから8種のフィルム＆スタイルフィルタ</strong>：リアルタイムのブラックミスト・周辺減光・粒子・ハレーション付き。</li>"
                "<li><strong>標準グリッド＆長尺コラージュ</strong>：カスタム画布ピクセル指定と大サムネイル写真ピッカーも無料。</li>"
                "<li><strong>写真整理の定番機能</strong>：EXIF/IPTC 閲覧、EXIF フレーム、ロスレス回転、一括変換、コンタクトシート印刷/PDF、オフライン OCR。</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Apple 公証済みの公式無料版をダウンロード</a></p>"
                + _discount_card(
                    badge="個人開発者からの誠意ある20%オフ優待",
                    heading="メール1通で Pro 買い切り版が 20% オフに",
                    lead="面倒な審査は不要です。下のボタンから一言メールを送っていただければ（学生・駆け出しフォトグラファーの方も歓迎です）、24時間以内に公式 Stripe で使える 20% オフ優待コードをご返信します。",
                    email_btn_label="メールで20%オフ優待を受け取る",
                    mailto_href=ja_mailto,
                    manual_hint="メールアプリが開かない場合は直接こちらまで：",
                    pro_href="/ja/pro/",
                    pro_btn_label="Pro 版の全機能を見る",
                    fine_print="サブスクなしの買い切り（$12.99） · カード不要の7日間無料トライアル · 14日間返金保証",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("非公式のクラック版 DMG は安全ですか？", "安全ではありません。Apple の公証署名が失われており、マルウェア混入のリスクがあるうえ最新版のアップデートも受けられません。"),
                ("無料版に期限や透かしはありますか？", "ありません。閲覧・RAW・8種フィルタ・標準コラージュ・一括変換は永久無料で、透かしやアカウント登録も不要です。"),
                ("20% オフ優待コードはどうすればもらえますか？", "support@flipic.app へ一言メールを送るだけで、通常24時間以内に開発者本人から公式割引コードを返信します。"),
            ],
        },
        "ko": {
            "path": f"/ko/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Flipic Lens 크랙이나 인증 키를 찾고 계신가요? 공식 무료 버전 + 이메일 20% 할인 안내",
            "desc": "Flipic Lens 크랙·무료 다운로드·인증 키를 찾고 계신가요? 핵심 뷰어, RAW, 8종 필터, 기본 콜라주는 MIT 오픈소스로 영구 무료이며, Pro 평생 소장판도 이메일 한 통으로 20% 할인 코드를 받아보실 수 있습니다.",
            "summary": "영구 무료 오픈소스 기능 안내 및 이메일 한 통으로 받는 Pro 20% 할인 코드.",
            "howto": [],
            "body": (
                "<p><strong>Flipic Lens 크랙</strong>이나 <strong>인증 키</strong>를 검색해 오셨나요? 전혀 부담 갖지 마세요. 1인 개발자로서 결제 전에 부담 없이 써보고 싶거나 예산을 아끼고 싶은 마음을 충분히 이해합니다.</p>"
                "<p>하지만 Apple 공증이 깨진 비공식 크랙 DMG는 악성코드 위험이 큽니다. <strong>Flipic Lens의 핵심 기능 대부분은 이미 공식 영구 무료(MIT 오픈소스)</strong>이며, Pro 버전이 꼭 필요하시다면 <strong>이메일 한 통만 보내주셔도 공식 20% 할인 코드</strong>를 바로 회신해 드립니다.</p>"
                "<h2>공식 영구 무료 기능 (로그인·워터마크 없음)</h2>"
                "<ul>"
                "<li><strong>초고속 뷰어 &amp; 46+ 형식</strong>: 26종 카메라 RAW와 18종 Finder 전용 아이콘 지원(<a href=\"{gh}\">GitHub MIT 오픈소스</a>).</li>"
                "<li><strong>5개 카테고리 8종 필름·스타일 필터 무료</strong>: 실시간 블랙 미스트, 비네트, 그레인, 할레이션 포함.</li>"
                "<li><strong>표준 콜라주 &amp; 이어붙이기</strong>: 사용자 지정 캔버스 픽셀 크기 및 큰 썸네일 사진 선택기 기본 제공.</li>"
                "<li><strong>필수 사진 도구</strong>: EXIF/IPTC 정보, EXIF 프레임, 무손실 회전, 일괄 변환, 다중 인쇄/PDF, 오프라인 OCR.</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Apple 공증 공식 무료 버전 다운로드</a></p>"
                + _discount_card(
                    badge="개발자 직접 안내 · 진심을 담은 20% 할인",
                    heading="이메일 한 통으로 Pro 평생 소장판 20% 할인받기",
                    lead="복잡한 인증 절차 없이 아래 버튼으로 짧은 메일 한 통만 보내주세요(학생·사진 입문자 모두 환영합니다). 24시간 내에 공식 Stripe 결제에서 바로 쓸 수 있는 20% 할인 코드를 직접 보내드립니다.",
                    email_btn_label="이메일로 20% 할인 코드 받기",
                    mailto_href=ko_mailto,
                    manual_hint="메일 앱이 열리지 않으면 직접 메일을 보내주세요:",
                    pro_href="/ko/pro/",
                    pro_btn_label="Pro 전체 기능 보기",
                    fine_print="구독 없는 1회 결제($12.99) · 카드 등록 없는 7일 무료 체험 · 14일 환불 보장",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("인터넷에 떠도는 Flipic Lens 크랙 파일은 안전한가요?", "안전하지 않습니다. Apple 공증 서명이 제거된 비공식 설치 파일은 악성코드 위험이 있으며 최신 업데이트도 받을 수 없습니다."),
                ("무료 버전에 기간 제한이나 워터마크가 있나요?", "없습니다. 빠른 보기, RAW, 8종 필터, 기본 콜라주, 일괄 변환 및 인쇄는 계정이나 워터마크 없이 영구 무료입니다."),
                ("20% 할인 코드는 어떻게 받나요?", "support@flipic.app 으로 간단히 메일을 보내주시면 보통 24시간 이내에 개발자가 직접 공식 할인 코드를 회신해 드립니다."),
            ],
        },
        "de": {
            "path": f"/de/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Flipic Lens Crack oder Lizenzschlüssel gesucht? Offizielle Gratis-Version + 20 % Rabatt per E-Mail",
            "desc": "Auf der Suche nach einem Flipic Lens Crack oder Rabattcode? Bildbetrachter, RAW, 8 Film-Looks, Standard-Collagen & Druck sind dauerhaft kostenlos (MIT Open Source) – plus 20 % Pro-Rabatt per kurzer E-Mail.",
            "summary": "Dauerhaft kostenlose Open-Source-Funktionen und ehrlicher 20 %-Rabatt für Pro per E-Mail.",
            "howto": [],
            "body": (
                "<p>Über die Suche nach einem <strong>Flipic Lens Crack</strong> oder <strong>Lizenzschlüssel</strong> hier gelandet? Kein Problem – als unabhängiger Mac-Entwickler verstehe ich völlig, wenn man erst testen oder sparen möchte.</p>"
                "<p>Riskante Drittanbieter-DMGs ohne Apple-Notarisierung lohnen sich nicht: <strong>Ein Großteil von Flipic Lens ist bereits dauerhaft kostenlos und MIT-Open-Source</strong>. Und falls du wirklich Pro brauchst, <strong>schreib mir einfach kurz per E-Mail – du bekommst einen persönlichen 20 %-Rabattcode</strong> (Einmalkauf, kein Abo).</p>"
                "<h2>Dauerhaft kostenlos &amp; MIT-Open-Source</h2>"
                "<ul>"
                "<li><strong>Schnelles Blättern &amp; 46+ Formate</strong>: 26 Kamera-RAW-Formate und 18 Finder-Symbole (<a href=\"{gh}\">Quellcode auf GitHub</a>).</li>"
                "<li><strong>8 kostenlose Film- &amp; Stil-Looks</strong> aus allen 5 Kategorien inklusive GPU-Black-Mist und Vignette.</li>"
                "<li><strong>Standard-Collagen &amp; Bildstreifen</strong> inklusive eigener Pixelmaße und Großvorschau-Fotoauswahl.</li>"
                "<li><strong>Fotografen-Werkzeuge</strong>: EXIF/IPTC, EXIF-Rahmen, verlustfreies Drehen, Stapelkonvertierung, Kontaktbogen-Druck/PDF und Offline-OCR.</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Offizielle notarisierte Gratis-Version laden</a></p>"
                + _discount_card(
                    badge="EHRLICHER INDIE-RABATT",
                    heading="Kurze E-Mail schreiben, 20 % auf Pro (Einmalkauf) erhalten",
                    lead="Kein Nachweis nötig, keine zwielichtigen Keygens. Schreib mir einfach einen kurzen Satz (Studierende und Einsteiger besonders willkommen) – ich antworte innerhalb von 24 Stunden persönlich mit deinem offiziellen 20 %-Code.",
                    email_btn_label="E-Mail für 20 % Rabatt senden",
                    mailto_href=de_mailto,
                    manual_hint="Kein Mail-Programm eingerichtet? Schreib direkt an:",
                    pro_href="/de/pro/",
                    pro_btn_label="Alle Pro-Funktionen ansehen",
                    fine_print="Einmalkauf ohne Abo ($12.99) · 7 Tage kostenlos testen ohne Karte · 14 Tage Geld-zurück-Garantie",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("Sind inoffizielle Flipic Lens Cracks sicher?", "Nein. Modifizierte DMGs verlieren die Apple-Notarisierung, bergen Malware-Risiken und erhalten keine Updates."),
                ("Hat die kostenlose Version Wasserzeichen oder ein Zeitlimit?", "Nein. Sie ist dauerhaft kostenlos, ohne Konto und ohne Wasserzeichen."),
                ("Wie erhalte ich den 20 %-Rabattcode?", "Einfach kurz an support@flipic.app schreiben – du bekommst innerhalb von 24 Stunden persönlich einen offiziellen Stripe-Rabattcode."),
            ],
        },
        "fr": {
            "path": f"/fr/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "Flipic Lens crack ou clé de licence ? Version officielle gratuite + 20 % par e-mail",
            "desc": "Vous cherchez un crack ou une clé Flipic Lens ? La visionneuse, 26 formats RAW, 8 filtres film et les collages standard sont gratuits et open source (MIT) — et un simple e-mail vous donne -20 % sur Pro.",
            "summary": "Tout ce qui est gratuit et open source dans Flipic Lens, plus -20 % sur Pro par simple e-mail.",
            "howto": [],
            "body": (
                "<p>Vous êtes arrivé ici en cherchant un <strong>crack Flipic Lens</strong> ou une <strong>clé de licence</strong> ? Aucun jugement. En tant que développeur indépendant, je comprends tout à fait l’envie d’essayer sans risque ou de ménager son budget.</p>"
                "<p>Mais inutile de télécharger un DMG piraté sans notarisation Apple : <strong>l’essentiel de Flipic Lens est déjà gratuit à vie et open source (MIT)</strong>, et si vous avez vraiment besoin de Pro, <strong>envoyez-moi un court e-mail pour recevoir un code officiel de -20 %</strong> (achat unique, zéro abonnement).</p>"
                "<h2>Gratuit à vie et open source (MIT)</h2>"
                "<ul>"
                "<li><strong>Navigation instantanée &amp; 46+ formats</strong> : 26 formats RAW et 18 icônes Finder (<a href=\"{gh}\">code source sur GitHub</a>).</li>"
                "<li><strong>8 filtres film et styles gratuits</strong> dans les 5 catégories, avec Black Mist et Vignettage GPU en temps réel.</li>"
                "<li><strong>Grilles et bandes de collage standard</strong>, dimensions personnalisées en pixels et sélecteur grandes vignettes inclus.</li>"
                "<li><strong>Outils photo complets</strong> : EXIF/IPTC, cadres EXIF, rotation sans perte, conversion par lot, planches-contacts PDF et OCR hors ligne.</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Télécharger la version officielle gratuite</a></p>"
                + _discount_card(
                    badge="REMISE HONNÊTE DU DÉVELOPPEUR",
                    heading="Un simple e-mail pour obtenir -20 % sur Pro (achat unique)",
                    lead="Aucune démarche compliquée : envoyez un petit message (étudiants et photographes indépendants bienvenus) et je vous réponds personnellement sous 24 h avec un code Stripe officiel de -20 %.",
                    email_btn_label="Demander -20 % par e-mail",
                    mailto_href=fr_mailto,
                    manual_hint="Pas de client mail configuré ? Écrivez simplement à :",
                    pro_href="/fr/pro/",
                    pro_btn_label="Découvrir toutes les fonctions Pro",
                    fine_print="Achat unique sans abonnement (12,99 $) · Essai complet 7 jours sans carte · Remboursement 14 jours",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("Les versions crackées de Flipic Lens sont-elles fiables ?", "Non. Elles suppriment la signature Apple notarisée, exposent votre Mac à des malwares et ne reçoivent aucune mise à jour."),
                ("La version gratuite expire-t-elle ou ajoute-t-elle un filigrane ?", "Jamais. Les fonctions gratuites restent accessibles à vie, sans compte et sans filigrane."),
                ("Comment obtenir le code de -20 % ?", "Envoyez simplement un court e-mail à support@flipic.app et vous recevrez votre code officiel sous 24 heures."),
            ],
        },
        "es": {
            "path": f"/es/guides/{SLUG}/",
            "unlisted": True,
            "published": updated,
            "updated": updated,
            "title_suffix": False,
            "title": "¿Buscas Flipic Lens crack o clave de licencia? Versión oficial gratis + 20 % por correo",
            "desc": "¿Buscas Flipic Lens crack o clave gratis? El visor rápido, 26 formatos RAW, 8 filtros de película y collages estándar son gratis y open source (MIT); además, escríbenos por correo para un 20 % de descuento en Pro.",
            "summary": "Funciones oficiales gratuitas de por vida y cómo pedir un 20 % de descuento en Pro por correo.",
            "howto": [],
            "body": (
                "<p>¿Llegaste buscando un <strong>crack de Flipic Lens</strong> o una <strong>clave de licencia</strong>? Sin ningún problema. Como desarrollador independiente entiendo perfectamente querer probar bien una app o cuidar el presupuesto.</p>"
                "<p>No merece la pena arriesgar tu Mac con un DMG pirata sin notarización de Apple: <strong>gran parte de Flipic Lens ya es gratis de por vida y código abierto (MIT)</strong>, y si realmente necesitas Pro, <strong>escríbeme un correo breve y te responderé con un código oficial del 20 % de descuento</strong> (pago único, sin suscripciones).</p>"
                "<h2>Gratis de por vida y código abierto (MIT)</h2>"
                "<ul>"
                "<li><strong>Navegación instantánea y 46+ formatos</strong>: 26 formatos RAW y 18 iconos en Finder (<a href=\"{gh}\">código en GitHub</a>).</li>"
                "<li><strong>8 filtros de película y estilo gratis</strong> en las 5 categorías, con Black Mist y Viñeta en GPU.</li>"
                "<li><strong>Collages estándar y tiras largas</strong>, lienzo en píxeles personalizado y selector con miniaturas grandes.</li>"
                "<li><strong>Herramientas esenciales</strong>: EXIF/IPTC, marcos EXIF, rotación sin pérdida, conversión por lotes, impresión/PDF y OCR sin conexión.</li>"
                "</ul>"
                "<p><a class=\"btn\" href=\"{dmg}\">Descargar versión oficial notarizada (Gratis)</a></p>"
                + _discount_card(
                    badge="DESCUENTO HONESTO DEL DESARROLLADOR",
                    heading="Envía un correo y consigue 20 % de descuento en Pro",
                    lead="Sin papeleo ni generadores dudosos. Haz clic abajo para escribirme una línea (estudiantes y fotógrafos independientes muy bienvenidos) y te contestaré personalmente en menos de 24 horas con un código oficial de 20 % para Stripe.",
                    email_btn_label="Pedir 20 % por correo",
                    mailto_href=es_mailto,
                    manual_hint="¿No usas app de correo en el Mac? Escribe directamente a:",
                    pro_href="/es/pro/",
                    pro_btn_label="Ver todas las funciones Pro",
                    fine_print="Pago único sin suscripción ($12.99) · Prueba completa de 7 días sin tarjeta · Garantía de 14 días",
                )
            ).format(gh=GH_URL, dmg=DMG_URL),
            "faq": [
                ("¿Son seguros los cracks de Flipic Lens?", "No. Los DMG manipulados rompen la notarización de Apple, pueden ocultar malware y no reciben actualizaciones."),
                ("¿La versión gratuita caduca o añade marcas de agua?", "Nunca. Es gratis para siempre, sin cuentas ni marcas de agua."),
                ("¿Cómo consigo el código del 20 %?", "Envía un correo breve a support@flipic.app y recibirás un código oficial de descuento en menos de 24 horas."),
            ],
        },
    }
