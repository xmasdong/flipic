"""Turkish (tr) lite locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (ilk olarak {STORE_NAME} adıyla yayınlandı)" if STORE_NAME else ""
    T = {
        "lang": "tr",
        "lang_aria": "Dil seçin",
        "home": "/tr/",
        "features": "Özellikler",
        "guides": "Rehberler",
        "faq": "SSS",
        "other": "English",
        "download": "Mac için ücretsiz indir",
        "github_alt": (
            'veya <a href="{gh}/releases/latest">GitHub</a> ya da '
            '<a href="{store}">Mac App Store</a> üzerinden indirin (oradan mı yüklediniz? '
            '<a href="{review}">yorum bırakın</a>)'
        ),
        "facts": [
            "Ücretsiz ve açık kaynak",
            f"Yaklaşık {SIZE} indirme",
            "macOS 12 veya üzeri",
            "Apple Silicon ve Intel",
            "Apple onaylı (notarized)",
            "Hesap gerekmez",
        ],
        "phone": (
            "Flipic Lens bir Mac uygulamasıdır ve telefona yüklenemez. "
            "Adresi kopyalayıp Mac'inizin tarayıcısında açın."
        ),
        "phone_btn": "flipic.app adresini kopyala",
        "phone_done": "Kopyalandı. Mac'inizde yapıştırın.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Rehberler",
        "updated": f"Güncellendi: {UPDATED}",
        "cta": (
            "Flipic Lens, Mac için ücretsiz ve açık kaynaklı bir fotoğraf görüntüleyicidir: "
            "bir fotoğrafa çift tıklayın ve tüm klasörü ok tuşlarıyla gezin."
        ),
        "related": "Diğer rehberler",
        "footer_credit": (
            "Ekran görüntülerindeki fotoğraflar Wikimedia Commons'tan alınmıştır ve tamamı CC0 lisanslıdır: "
            "Santorini (Aidan Meyer ve Anthony Delanoix), Bled Gölü (Aleš Krivec), "
            "Hallstatt (Fineas Anton ve Martin Horák), İzlanda (Alexandre Godreau), "
            "Yosemite (John Salzarulo) ve Yangshuo (Manon Boyer)."
        ),
        "footer_line": "Flipic Lens {v} · MIT Lisansı · eski adı PixDeck",
        "src": "Kaynak kod",
        "feedback": "Geri bildirim",
        "releases": "Sürüm notları",
        "privacy": "Gizlilik",
        "terms": "Koşullar",
        "og_locale": "tr_TR",
        "skip": "İçeriğe atla",
        "gh_label": "GitHub'da Flipic Lens'e yıldız ver",
        "brew": "Veya Homebrew ile: ",
        "stage_label": "Ürün demosu",
        "tab_reel": "▶ 42 sn video",
        "tab_deck": "← → Ok tuşlarını deneyin (8 fotoğraf)",
        "reel_meta": (
            "42 saniyelik gerçek demo: anında RAW geçişi, netliği %100 kontrol etmek için 0'a basılı tutma, "
            "ücretsiz H/J/K/A araçları, kapalı gözler için yerel Temizlik Modu, Pro Çalışma Masası, "
            "film/LUT görünümleri ve EXIF çerçeveleri (tuş seslerini duymak için sağ alttan sesi açın)."
        ),
        "video_name": "Flipic Lens: 42 sn video (Mac fotoğraf görüntüleyici, RAW eleme, 24 filtre ve kolaj)",
        "video_desc": (
            "42 saniyelik gerçek demo: çift tıklayıp 20'den fazla kamera RAW formatını gezin, "
            "netliği %100 kontrol etmek için 0'a basılı tutun, Lightroom için XMP olarak 1–5 yıldız verin, "
            "ücretsiz H/J/K/A araçlarını, yerel Temizlik Modu'nu, çoklu karşılaştırmalı Pro Çalışma Masası'nı, "
            "film/LUT stillerini ve EXIF çerçevelerini kullanın."
        ),
        "updated_prefix": "Güncellendi: ",
        "wm_tail": " ve filigran",
        "media_lang": "tr",
        "pro_path": "/tr/pro/",
        "guides_hub_path": "/tr/guides/",
        "changelog_path": "/en/changelog/",
        "all_guides_link": "Tüm rehberleri gör →",
        "legal_prefix": "/en",
        "app_features": [
            "İçe aktarma veya katalog olmadan klasörlerde ve kamera RAW dosyalarında ok tuşlarıyla anında gezinme",
            "İmleç altında %100 yakınlaştırma için 0'a basılı tutma; senkronize 2 veya 4 fotoğraf karşılaştırması için C ve ⇧C",
            "Standart XMP olarak 1–5 yıldız ve renk etiketleri (Lightroom ve Capture One ile uyumlu)",
            "Ücretsiz inceleme araçları: H histogram, J taşma uyarısı, K odak vurgulama, A kamera AF noktası",
            "Seri çekimleri, kopyaları, kapalı gözleri ve bulanık kareleri gruplayan yerel Temizlik Modu",
            "Harici diskler için dahili SSD'de 500 MB yerel önbellek ve RAW dosyaların ilk 4 MB'ından hızlı önizleme",
            "EXIF çerçeveleri, şablonlu toplu yeniden adlandırma, toplu dönüştürme, filigran, kolaj ve toplu yazdırma",
            "İsteğe bağlı Pro: çok görünümlü Çalışma Masası, göz yakınlaştırma, müşteri listesi filtresi ve özel .cube 3D LUT desteği",
        ],
    }

    HOME = {
        "title": "Flipic Lens: Hızlı ve Ücretsiz Mac Fotoğraf Görüntüleyici",
        "desc": (
            "Mac için hızlı, hafif ve ücretsiz fotoğraf görüntüleyici: ok tuşları, 46+ format, EXIF (I), metin kopyalama, "
            "kolaj, toplu yazdırma ve RAW eleme."
        ),
        "eyebrow": "Mac için hızlı, hafif ve ücretsiz fotoğraf görüntüleyici",
        "h1": "Mac'te fotoğraf görüntüleyici<br>olması gerektiği gibi",
        "lede": (
            "Flipic Lens, Mac için hızlı, hafif ve ücretsiz bir fotoğraf görüntüleyicidir. "
            "Herhangi bir görsele çift tıklayın ve 46'dan fazla formatta (JPG, PNG, HEIC, WebP, AVIF, PSD ve 20+ RAW) "
            "tüm klasörü ok tuşlarıyla gezin. EXIF verilerini görmek için I tuşuna basın, fotoğrafın içindeki metni doğrudan "
            "kopyalayın, kolaj hazırlayın veya tek sayfaya birden fazla fotoğraf yazdırın; çekimden döndüğünüzde ise "
            "0 tuşuna basılı tutarak netliği %100 kontrol edin ve Lightroom ile Capture One uyumlu XMP yıldızları verin."
        ),
        "deck_hint": "Bu gerçek Flipic Lens penceresidir. Fotoğraflar arasında geçmek için klavyenizde <kbd>←</kbd><kbd>→</kbd> tuşlarına basın",
        "deck_alt": "Bir klasördeki {n}. fotoğrafı gösteren Flipic Lens",
        "prev": "Önceki",
        "next": "Sonraki",
        "features": [
            [
                "filmstrip.webp",
                "Flipic Lens'te alt film şeridi ve ok tuşlarıyla gezinme",
                "İçe aktarmadan tüm klasörü gezin",
                (
                    "<p>Klasördeki herhangi bir fotoğrafa çift tıklayın; sonraki için <kbd>→</kbd>, önceki için <kbd>←</kbd> "
                    "tuşuna basın. Sağ üstteki <kbd>⇅</kbd> düğmesine (veya sağ tık › Sırala) tıklayarak Finder ile aynı, Ad, "
                    "Çekim tarihi, Eklenme tarihi, Boyut veya Derecelendirme arasında anında geçiş yapın; alt şeridi fare tekeri "
                    "ya da izleme dörtgeniyle serbestçe kaydırın ve farenin yan tuşlarıyla fotoğraf değiştirin.</p>"
                    "<p>Sıradaki fotoğraflar arka planda hazırlanır. Harici diskler ve exFAT SD kartlardaki önizlemeler "
                    "Mac'inizin dahili SSD'sinde önbelleğe alınır; böylece aynı diski tekrar bağladığınızda yerel hızda gezersiniz. "
                    "Pencereyi fotoğrafın oranına tam oturtmak için <kbd>Boşluk</kbd> tuşuna basın.</p>"
                ),
            ],
            [
                "zoom.webp",
                "Flipic Lens'te netlik kontrolü için imleç altında %100 yakınlaştırma",
                "Netliği kontrol etmek için 0'a basılı tutun",
                (
                    "<p>İmleci gözlerin veya keskin olması gereken noktanın üzerine getirip <kbd>0</kbd> tuşuna basılı tutun: "
                    "tam o nokta %100 büyütülür ve netliği anında görürsünüz. Bıraktığınızda tüm kareye geri döner. "
                    "İzleme dörtgeninde kıstırma ve fare tekeri de imleç merkezli yakınlaştırma yapar.</p>"
                    "<p>Seri çekimdeki birkaç kare arasında mı kaldınız? İki fotoğrafı yan yana koymak için <kbd>C</kbd> "
                    "(dört fotoğraf için <kbd>⇧C</kbd>) tuşuna basın; yakınlaştırma ve kaydırma senkronize hareket eder.</p>"
                ),
            ],
            [
                "inspect-suite-en.webp",
                "Sol altta canlı RGB histogram, kırmızı parlaklık uyarısı, camgöbeği odak vurgulama ve yeşil AF noktası kutusuyla Flipic Lens inceleme araçları",
                "Histogram, taşma uyarısı, odak vurgulama ve AF noktası",
                (
                    "<p>Hiçbir yere içe aktarmadan teknik kontrol yapın: canlı RGB ve parlaklık histogramı (gölge/açık alan "
                    "taşma yüzdesiyle) için <kbd>H</kbd>, kırmızı aşırı pozlama ve mavi gölge zebraları için <kbd>J</kbd>, "
                    "camgöbeği odak vurgulama için <kbd>K</kbd> ve kameranın AF odak noktası kutusunu göstermek için <kbd>A</kbd> "
                    "tuşuna basın.</p>"
                    "<p>AF verileri EXIF SubjectArea, XMP MWG-RS ile Sony ve Fujifilm MakerNotes alanlarından okunur; "
                    "90° döndürme sonrası bile tüm katmanlar doğru hizada kalır. Dört inceleme aracı da tamamen ücretsizdir.</p>"
                ),
            ],
            [
                "settings-en.webp",
                "Özelleştirilebilir klavye kısayollarına sahip Flipic Lens Ayarlar penceresi",
                "Lightroom'un tanıdığı yıldızlar ve işaretler",
                (
                    "<p>Yıldız vermek için <kbd>1</kbd>–<kbd>5</kbd> (aynı tuşa tekrar basmak puanı kaldırır), kırmızı, sarı, "
                    "yeşil ve mavi renk etiketleri için <kbd>6</kbd>–<kbd>9</kbd>, seçtiklerinizi işaretlemek için <kbd>P</kbd> "
                    "tuşuna basın. Derecelendirme ve etiketler standart XMP (<code>xmp:Label</code> dahil) olarak kaydedilir; "
                    "JPEG/HEIC dosyaları yeniden sıkıştırılmadan güncellenir, RAW dosyalarında ise aynı adlı .xmp yan dosyasına yazılır.</p>"
                    "<p>İşiniz bittiğinde yalnızca işaretlenenleri görmek için <kbd>⇧P</kbd> tuşuna basın veya minimum yıldız filtresi "
                    "uygulayın; <kbd>⇧⌘E</kbd> ile «Geçerli filtre sonuçları» seçeneğini seçip tümünü başka bir klasöre kopyalayın. "
                    "Tüm kısayollar Ayarlar'dan değiştirilebilir.</p>"
                ),
            ],
            [
                "cleanup-en.webp",
                "Benzer seri çekimleri gruplayan Flipic Lens Temizlik Modu",
                "Seri çekimler, kapalı gözler ve bulanık kareler sizin için gruplanır",
                (
                    "<p>Bir etkinlik veya geziden sonra <kbd>⇧⌘K</kbd> tuşuna basıp Temizlik Modu'nu açın. Flipic Lens klasörü "
                    "kendi Mac'inizde yerel olarak tarar; benzer seri çekimleri, birebir kopyaları, kapalı gözleri ve bulanık "
                    "kareleri gruplayarak her grubun en keskin fotoğrafını öne çıkarır.</p>"
                    "<p>Neyin kalacağına ve neyin gideceğine siz karar verirsiniz. Çöp Sepeti'ne Taşı demeden hiçbir dosya silinmez; "
                    "<kbd>⌘Z</kbd> ile anında geri alabilirsiniz. Aynı adlı RAW ve JPG çiftleri birlikte işlenir.</p>"
                ),
            ],
            [
                "exif.webp",
                "Kamera, lens ve pozlama bilgilerini gösteren Flipic Lens Fotoğraf Bilgisi paneli",
                "Yalnızca ihtiyaç duyduğunuzda görünen çekim bilgileri",
                (
                    "<p>Varsayılan olarak pencere sadece fotoğrafı gösterir. Kamera, lens, enstantane, diyafram, ISO, çekim tarihi, "
                    "IPTC açıklamaları ve renk profilini sağda açmak için <kbd>I</kbd> tuşuna basın; fotoğraf kapanmayacak şekilde "
                    "kenara kayar. Kapatmak için <kbd>Esc</kbd> tuşuna basın.</p>"
                    "<p>GPS verili fotoğraflarda yalnızca Haritayı Göster dediğinizde yüklenen küçük bir harita yer alır; "
                    "anakara Çin'de çekilen kareler için koordinat kayması otomatik düzeltilir. iPhone HDR fotoğraflar da "
                    "uyumlu ekranlarda gerçek HDR olarak görüntülenir.</p>"
                ),
            ],
            [
                "exif-frame-en.webp",
                "Santorini fotoğrafı etrafında beyaz galeri kenarlıklı Flipic Lens EXIF çerçevesi: alt kenarda SONY ILCE-7M4, FE 35mm F1.4 GM ve 35mm f/8 1/2000s ISO 100",
                "Tek kısayolla EXIF verili galeri çerçevesi",
                (
                    "<p>Instagram, portfolyo veya baskı provaları için <kbd>⇧B</kbd> tuşuna basıp EXIF Verileri seçeneğini "
                    "işaretleyin: kamera gövdesi, lens, odak uzaklığı, diyafram, enstantane, ISO ve tarih alt kenarlığa "
                    "otomatik olarak yerleştirilir.</p>"
                    "<p>Orijinal oranda eşit kenarlıklar ya da 4:5, 1:1 ve 16:9 gibi sosyal medya oranları seçin; arka plan olarak "
                    "beyaz, siyah, bulanık veya özel renk kullanın. Yazı kontrastı otomatik ayarlanır. Tekil kaydetme, Dışa Aktar "
                    "(⌘S), Toplu Dönüştürme ve Pro hazır ayarlarında tamamen ücretsiz çalışır.</p>"
                ),
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Flipic Lens Film Stilleri paneli: Yoğunluk, Gren ve Halation sürgüleriyle on canlı önizleme",
            "Fotoğraflarınıza film rengi katın",
            (
                "<p>Film Stilleri panelini açmak için <kbd>⇧F</kbd> tuşuna basın. Her küçük önizleme o görünümün mevcut "
                "fotoğrafta nasıl durduğunu gösterir ve tek tıkla uygulanır. On yerleşik stil gelir: sıcak portre, günlük sıcak, "
                "canlı dia, taze nane, ince canlı renk, sinematik gece, sakin belgesel grisi ve üç siyah-beyaz görünüm.</p>"
                "<p>Üç sürgü Yoğunluk, Gren ve Halation ayarlar. Seri boyunca nasıl göründüğünü takip etmek için seçili stil "
                "fotoğraf geçerken korunur. Orijinali görmek için <kbd>\\</kbd> tuşuna basılı tutun, stili açıp kapatmak için "
                "<kbd>G</kbd>, önceki/sonraki stile geçmek için <kbd>,</kbd> ve <kbd>.</kbd> tuşlarını kullanın.</p>"
                "<p>Yalnızca ekrandaki görünüm değişir; orijinal dosyalarınıza asla dokunulmaz. Sonucu saklamak için Kopya Kaydet… "
                "seçeneğini kullanın; kamera bilgisi, açıklama ve konum korunur. Dışa Aktar, Toplu Dönüştürme ve hazır ayarlar "
                "da seçili stili toplu uygular.</p>"
                "<p>Sıcak Portre ve Klasik S/B ücretsizdir. Diğer sekiz stil ve özel .cube 3D LUT içe aktarma Pro kapsamındadır "
                "ve 7 günlük deneme süresince tamamı açıktır.</p>"
            ),
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Flipic Lens Dışa Aktarma Filigranı penceresi: örnek belge üzerinde çapraz döşenmiş metin filigranı önizlemesi",
            "Dışa aktardığınız kopyalara filigran ekleyin",
            (
                "<p>Kimlik fotokopisi veya müşteriye önizleme görseli mi gönderiyorsunuz? Dışa aktarılan kopyaya metin ya da "
                "kendi logonuz gibi bir görsel filigran ekleyin. Çapraz döşeme veya dokuz konumdan birinde tekil yerleşim "
                "seçebilir; boyut, opaklık, renk ve açıyı ayarlayabilirsiniz.</p>"
                "<p>Üç başlangıç şablonu hazırdır: Yalnızca doğrulama amaçlı, Prova ve İmza. Metinler numaralı müşteri provaları "
                "için <code>{index}</code> değişkenini destekler; kayıtlı filigranınızı değiştirmeden tek seferlik özel bir "
                "satır da yazabilirsiniz.</p>"
                "<p>Dışa Aktar (⌘S), Toplu Dönüştürme veya Dosya › Filigranla Dışa Aktar… yolundan ulaşın. Orijinaller hiç "
                "değiştirilmez; video ve hareketli görseller atlanır. Filigran izinsiz kullanımı zorlaştırır ama tamamen "
                "engellemez; hassas belgelerde tek başına güvenmeyin.</p>"
            ),
        ],
        "more_title": "Diğer özellikler",
        "more": [
            [
                "Herhangi bir fotoğraftan metin seçme ve kopyalama (ücretsiz)",
                "Fotoğraf açıldığı anda üzerindeki metin tanınır: sürükleyip seçebilir, kopyalayabilir veya sağ tık › Görseldeki Tüm Metni Kopyala diyerek tüm sayfayı alabilirsiniz. Ekran görüntüleri, belgeler ve tablolar için Ayarlar › Görünüm › Metin altından isteğe bağlı ~13 MB modeli indirerek daha yüksek doğruluk elde edebilir; tabloları hücreleri bozulmadan Excel veya Numbers'a yapıştırabilirsiniz. Her şey Mac'inizde yerel çalışır.",
            ],
            [
                "Kolaj stüdyosu ve tek sayfaya çoklu fotoğraf yazdırma",
                "Izgara veya serbest tuvalde kolayca kolaj oluşturun, kenar boşluğu/köşe yuvarlaklığı ve arka planı ayarlayıp yüksek çözünürlükte dışa aktarın. Baskı alırken ise seçtiğiniz fotoğrafları tek sayfada kontak baskı (contact sheet) veya düzenli ızgara halinde doğrudan yazdırın.",
            ],
            [
                "Hızlı sıralama (⇅) + serbest kaydırılan alt şerit",
                "Hem Görüntüleyici sağ üst çubuğunda (ve sağ tık › Sırala) hem de Çalışma Masası'nın 5 görünümünde ⇅ menüsüyle Finder ile aynı, Ad, Çekim tarihi, Eklenme tarihi, Boyut veya Derecelendirme sırasına geçin. Alt film şeridini tekerlek veya izleme dörtgeniyle ekrandaki fotoğrafı değiştirmeden kaydırın.",
            ],
            [
                "Yanlış görsel uzantılarını algılama ve düzeltme (ücretsiz)",
                ".jpg adıyla kaydedilmiş PNG veya WebP dosyaları Finder önizlemelerini bozar ve Photoshop'ta hata verir. Flipic Lens bu uyumsuzluğu açılışta tespit eder; Araçlar › Yanlış Uzantıları Düzelt… tüm klasörü milisaniyeler içinde tarayıp kayıpsız yeniden adlandırır veya gerçek JPEG'e dönüştürür.",
            ],
            [
                "exFAT ve harici diskler için derin hızlandırma",
                "Harici diskler, exFAT SD kartlar ve ağ klasörleri için büyük bloklu sıralı okuma, RAW dosyaların ilk 4 MB'ından hızlı gömülü önizleme, gereksiz Finder etiketi ve AppleDouble sorgularının kapatılması ve Mac SSD'sinde 500 MB yerel önbellek sunar.",
            ],
            [
                "Konum haritası ve GPS",
                "I tuşuna bastığınızda GPS verili fotoğraflar çekildiği yeri gösterir. Harita yalnızca siz istediğinizde yüklenir. Anakara Çin'de çekilen fotoğraflarda koordinat kayması otomatik olarak düzeltilir.",
            ],
            [
                "2–4 fotoğrafı Görüntüleyici'de, 2–9 fotoğrafı Çalışma Masası'nda karşılaştırma",
                "Seri çekimden 4 kareyi senkronize yakınlaştırmayla yan yana görmek için ⇧C tuşuna basın; Pro Çalışma Masası ise 2–9 fotoğrafı esnek ızgarada ve sağdaki Fotoğraf Bilgisi kartıyla eşzamanlı karşılaştırmanızı sağlar.",
            ],
            [
                "Düzenleyicinizde açın",
                "⌘E geçerli fotoğrafı —varsa aynı adlı RAW dosyasını— doğrudan Photoshop, Lightroom veya Capture One'da açar.",
            ],
            [
                "RAW ve JPG tek fotoğraf gibi (Pro)",
                "RAW + JPG çekiyorsanız aynı adlı çift tek bir fotoğraf gibi görünür; V tuşuyla ikisi arasında geçiş yapın. Yıldız, işaret ve silme işlemi çifte tek seferde uygulanır.",
            ],
            [
                "Müşteri listesiyle filtreleme (Pro)",
                "Müşterinin sohbet veya e-postayla gönderdiği dağınık dosya adı/numara listesini yapıştırın (Fotoğraf › Ad Listesiyle Filtrele…); .JPG → .ARW ve RAW+JPG çiftlerini otomatik eşleştirip filtreleyin veya dışa aktarın.",
            ],
            [
                "Özel .cube 3D LUT içe aktarma (Pro)",
                "Sony, Fujifilm, DaVinci Resolve veya Adobe kaynaklı 17/33/64/65 noktalı .cube 3D LUT dosyalarını doğrudan Film Stilleri (⇧F) paneline ekleyin; canlı önizleme, Yoğunluk sürgüsü ve toplu dışa aktarma desteklenir.",
            ],
            [
                "Öncesi ve sonrası (Pro)",
                "Düzenlenmiş dışa aktarma ile orijinali üst üste koyun: orijinali görmek için \\ tuşuna basılı tutun, düzenlemeyi görmek için bırakın.",
            ],
            [
                "Yıldıza göre klasörlere ayırma ve favori klasörler (Pro)",
                "Eleme bitince tüm klasörü tek seferde yıldız alt klasörlerine kopyalayın/taşıyın veya gezinirken ⌥1–⌥9 ile favori klasörlere gönderin.",
            ],
            [
                "Kayıpsız 90° döndürme, kırpma ve düzeltme",
                "90° döndürmeler JPEG, HEIC ve 20 kamera RAW formatında (Canon .CR3 dahil) yeniden kodlama yapmadan yön etiketini günceller. ⇧R kırpma ve düzeltme açar; önceki en-boy oranı sonraki fotoğrafta hatırlanır.",
            ],
            [
                "EXIF şablonlarıyla toplu yeniden adlandırma",
                "{date}, {time}, {camera}, {focal}, {name} ve {seq} değişkenleriyle tüm klasörleri canlı önizlemeyle yeniden adlandırın; .xmp/.MOV ve DJI/GoPro/Sony yan dosyaları otomatik senkronize edilir.",
            ],
            [
                "Dosya boyutu sınırı, GPS ve seri numarası temizleme",
                "Dışa Aktar (⌘S) ve Toplu Dönüştürme uzun kenar piksel sınırı, hedef MB boyutu ve sRGB dönüşümü sunar; GPS ile kamera/lens seri numaralarını ayrı ayrı temizleyebilirsiniz.",
            ],
            [
                "Her zaman üstte tutma, paylaşım ve slayt gösterisi",
                "Sağ üstteki iğne simgesiyle pencereyi diğer uygulamaların üstünde sabitleyin; AirDrop/Mail ile paylaşın veya 1–10 sn arası slayt gösterisi başlatın.",
            ],
            [
                "Toplu HEIC → JPG dönüştürme ve diller",
                "Tüm klasörü orijinallere dokunmadan JPEG, PNG veya HEIC'e dönüştürün. Arayüz 14'ten fazla dili destekler ve sistem dilinizi otomatik izler.",
            ],
        ],
        "vs_title": "Önizleme'den farkı nedir?",
        "vs_head": ["", "Önizleme (Preview)", "Flipic Lens"],
        "vs": [
            ["Bir fotoğraf açıp sonrakine geçme", "Finder'a dönüp hepsini seçmek gerekir", "Sadece ← → tuşlarına basın"],
            ["İmleç altında %100 yakınlaştırma", "Özel kısayol yok", "0 tuşuna basılı tutun"],
            ["Lightroom'un okuduğu yıldızlar", "Yok", "1–5 tuşları (XMP)"],
            ["Seri çekim, kapalı göz, bulanıklık tespiti", "Yok", "Temizlik Modu"],
            ["RAW ve JPG çiftlerini birlikte yönetme", "Yok", "Silme, 90° döndürme ve temizlik"],
            ["Kolaj ve tek sayfaya çoklu baskı", "Sınırlı", "Yerleşik Kolaj ve Çoklu Baskı"],
            ["Toplu HEIC → JPG dönüştürme", "Adım adım elle dışa aktarma", "Tüm klasör tek seferde"],
        ],
        "keys_title": "Klavye kısayolları",
        "keys": [
            ["← →", "Önceki / sonraki fotoğraf"],
            ["Boşluk", "Pencereyi fotoğrafa sığdır"],
            ["0", "İmleçte %100 yakınlaştır; basılı tutarak bak"],
            ["I / ⇧I", "Fotoğraf bilgisi (Temel / Tümü)"],
            ["H / J / K / A", "Histogram / taşma / odak vurgulama / AF noktası"],
            ["⇧R / ⇧B", "Kırp ve düzelt / EXIF çerçevesi"],
            ["1–5", "1–5 yıldız ver; tekrar basınca kaldır"],
            ["6–9", "Kırmızı, sarı, yeşil, mavi etiket (XMP + Finder)"],
            ["C / ⇧C", "2 veya 4 fotoğrafı yan yana karşılaştır"],
            ["⌘E", "Fotoğraf düzenleyicinizde aç"],
            ["⇧⌘K", "Temizlik Modu"],
            ["⇧F", "Film Stilleri ve .cube LUT"],
            ["⌘⌫", "Çöp Sepeti'ne taşı"],
            ["⌘,", "Ayarlar; tüm kısayolları özelleştir"],
        ],
        "guides_title": "Rehberler",
        "faq": [
            [
                "Flipic Lens ücretsiz mi?",
                'Evet. Görüntüleme, yıldızlama, işaretleme, filtreleme, dışa aktarma, kolaj, çoklu baskı, Temizlik Modu ve iki film stili ücretsizdir; reklam veya hesap yoktur ve kaynak kodu MIT lisansıyla GitHub\'dadır. İsteğe bağlı <a href="/tr/pro/">Pro</a> yükseltmesi tek seferlik ödemedir ($12.99) ve her indirmede 7 günlük ücretsiz deneme dahildir.',
            ],
            [
                "Flipic Lens, App Store'daki Flipic ile aynı uygulama mı?",
                "Hayır. Flipic Lens daha önce Flipic (ve ondan önce PixDeck) adıyla biliniyordu ve Mac için geliştirilmiş bir fotoğraf görüntüleyici ve eleme uygulamasıdır. App Store'daki «Flipic: Photo Organizer» başka bir geliştiricinin iPhone uygulamasıdır. Karışıklığı önlemek için Kasım 2026'da Flipic Lens adına geçtik.",
            ],
            [
                "Flipic Lens Mac App Store'da var mı?",
                (
                    f'Evet. <a href="https://apps.apple.com/app/id6829623097">Mac App Store</a> üzerinde Flipic Lens olarak arayabilirsiniz{store_former}; '
                    "indirmek ücretsizdir. Yeni kurulumlarda ödeme gerektirmeyen 7 günlük Pro önizlemesi gelir ve 8. günde otomatik "
                    "olarak kalıcı ücretsiz sürüme döner. Web sürümü lisansı ile App Store satın alımı birbirinden ayrıdır."
                ),
            ],
            [
                "İndirmek güvenli mi?",
                "Uygulama Developer ID ile imzalanmış ve Apple tarafından onaylanmıştır (notarized); macOS kurulum sırasında doğrular. Hesap gerekmez ve tüm fotoğraflarınız kendi Mac'inizde kalır.",
            ],
            [
                "Fotoğraf seçimi için Lightroom'un yerini alabilir mi?",
                "Eleme ve ilk seçim için evet; ham işleme ve renk düzenleme için hayır. Klasörü gezin, netliği kontrol edin, yıldız verin ve gereksiz kareleri Flipic Lens'te temizleyin; Lightroom veya Capture One yıldızlarınızı doğrudan okur. Düzenlemeye alıştığınız yazılımda ⌘E ile devam edin.",
            ],
            [
                "Fotoğrafa gömülü başlık veya IPTC verisini okuyabilir miyim?",
                "Evet. I tuşuna bastığınızda bilgi panelinin üst kısmında IPTC başlık ve açıklaması; altında yazar, telif, konum ve anahtar kelimeler görünür. Metin seçilip kopyalanabilir. Açıklama farklı bir dildeyse Çevir düğmesi macOS 15+ yerleşik çeviri motoruyla doğrudan Mac'inizde çevirir.",
            ],
            [
                "Harici diskteki fotoğraflarda hızlı çalışır mı?",
                "Harici diskler, SD kartlar ve ağ klasörleri için Flipic Lens ekran boyutundaki önizlemeleri Mac'inizin dahili SSD'sinde önbelleğe alır (500 MB'a kadar, LRU otomatik temizlik). RAW dosyalarında gömülü önizleme için yalnızca ilk 4 MB okunur; %100 yakınlaştırmada ise her zaman orijinal dosya okunur.",
            ],
            [
                "Mac'te sonraki görsele nasıl geçerim?",
                'Flipic Lens ile herhangi bir fotoğrafa çift tıklayın; aynı klasörde sonraki için sağ ok, önceki için sol ok tuşuna basın. Ayrıntılı adımlar için <a href="/tr/guides/mac-preview-next-image/">Mac Önizleme\'de sonraki fotoğrafa geçme rehberine</a> bakın.',
            ],
            [
                "Varsayılan fotoğraf görüntüleyici olarak nasıl ayarlarım?",
                "Ayarlar (⌘,) penceresini açıp Genel sekmesinde Varsayılan Görüntüleyici Yap düğmesine tıklayın; yaygın görsel ve kamera RAW formatları tek seferde bağlanır.",
            ],
            [
                "Hangi formatları destekliyor?",
                "JPEG, PNG, HEIC, WebP, hareketli GIF, TIFF, AVIF, PSD, ICO, ICNS, JPEG XL (macOS 14+) ve Sony, Canon, Nikon, Fujifilm ile diğer markaların 20'den fazla RAW formatını destekler.",
            ],
            [
                "Intel işlemcili Mac'lerde çalışır mı?",
                "Evet. Flipic Lens hem Apple Silicon hem Intel için evrensel (universal) bir uygulamadır ve macOS 12 veya üzerini gerektirir.",
            ],
        ],
        "wm_faq": [
            [
                "Dışa aktarılan fotoğraflara filigran ekleyebilir miyim?",
                "Evet, tamamen ücretsizdir. Dışa Aktar (⌘S) veya Toplu Dönüştürme içinde filigran seçin ya da Dosya › Filigranla Dışa Aktar… yolunu izleyin. Metin veya kendi görselinizi çapraz döşeyebilir veya dokuz konumdan birine yerleştirebilirsiniz. Orijinal dosyalar asla değiştirilmez.",
            ],
        ],
        "end": "Flipic Lens'i İndir",
    }

    HOME_PRO = (
        "Ücretsiz sürüm yeterli mi?",
        (
            "Evet. Yukarıdaki tüm özellikler —görüntüleme, teknik inceleme katmanları, yıldızlama, EXIF çerçevesi, kolaj, "
            "çoklu yazdırma ve toplu araçlar— ücretsizdir ve öyle kalacaktır. Her çekimde yüzlerce ya da binlerce fotoğraf "
            "eliyorsanız Pro'ya göz atabilirsiniz: 5 görünümlü Çalışma Masası, göz yakınlaştırma, müşteri listesi filtresi, "
            "özel .cube 3D LUT'lar, kalan sekiz film stili ve dışa aktarma hazır ayarlarını tek seferlik ödemeyle ekler."
        ),
        "/tr/pro/",
        "Pro'nun eklediklerini gör",
    )

    WAITLIST = {
        "h": "Windows sürümü ister misiniz?",
        "p": (
            "Flipic Lens şu anda yalnızca Mac'te çalışıyor. Henüz bir Windows sürümü yok ve söz veremiyoruz. "
            "Kullanmayı düşünüyorsanız e-postanızı bırakın. Yeterli talep olursa geliştirip hazır olduğunda size tek bir "
            "e-posta göndeririz. Adresinizi başka hiçbir amaçla kullanmayız."
        ),
        "label": "E-posta",
        "ph": "E-posta adresiniz",
        "btn": "Bana haber ver",
        "link": "Windows mu kullanıyorsunuz?",
        "sending": "Gönderiliyor",
        "ok": "Kaydedildi. Geliştirirsek size haber veririz.",
        "invalid": "Bu e-posta adresi geçerli görünmüyor. Kontrol edip tekrar deneyin.",
        "error": "Gönderilemedi. Biraz sonra tekrar deneyin.",
        "busy": "Bugün çok fazla kayıt alındı. Yarın tekrar deneyin.",
        "nojs": "Formu göndermek için JavaScript etkin olmalıdır.",
    }

    VOICES = {"title": "", "note": "", "items": []}

    PRO = {
        "path": "/tr/pro/",
        "title": "Flipic Lens Pro: Yoğun fotoğraf eleme için gelişmiş araçlar",
        "desc": (
            "Çoğu kullanıcı için ücretsiz sürüm yeterlidir. Pro; Çalışma Masası, göz yakınlaştırma, içerik/metin araması, "
            "özel .cube LUT ve öncesi-sonrası görünümünü tek seferlik ödemeyle ekler."
        ),
        "eyebrow": "Yüksek hacimli fotoğraf seçenler için",
        "h1": "Flipic Lens Pro",
        "lede": (
            "Her çekimde yüzlerce ya da binlerce fotoğrafı gözden geçirenler için ek araç seti. "
            "Tek seferlik ödeme, her indirmede 7 günlük ücretsiz deneme."
        ),
        "try": "İndir ve 7 gün ücretsiz dene",
        "hero_alt": (
            "Flipic Lens Pro Çalışma Masası: solda katlanabilir proje çubuğu, ortada canlı yıldız sayaçlı Slayt Şeridi görünümü "
            "ve sağda RGB histogram, kamera/lens EXIF ve harita içeren Fotoğraf Bilgisi kartı"
        ),
        "honest_title": "Önce şunu söyleyelim: çoğu kişi için ücretsiz sürüm yeterlidir",
        "honest": [
            "Görüntüleme, hızlı RAW önizleme, histogram/odak vurgulama/AF noktası, EXIF çerçevesi, kolaj, çoklu baskı, yıldızlar, işaretler, filtreleme, klasöre dışa aktarma, yan yana karşılaştırma ve Temizlik Modu ücretsiz ve açık kaynaklıdır; bunların hiçbiri ücretliye taşınmayacaktır.",
            "Pro, düzenli olarak yüzlerce veya binlerce kare eleyen fotoğrafçılar için tasarlanmıştır. Ara sıra fotoğraf açıp birkaç kare seçiyorsanız Pro'ya ihtiyacınız olmayabilir. Pro satışları Flipic Lens'in sürekli gelişimini finanse eder; ücretsiz sürüm güncellenmeye devam eder.",
        ],
        "skip_title": "Şu durumlarda Pro gerekmez",
        "skip": [
            "sadece bir fotoğrafa çift tıklayıp tüm klasörü ok tuşlarıyla gezmek istiyorsanız",
            "ara sıra birkaç fotoğrafı yıldızlayıp bir klasöre kopyalamak istiyorsanız",
            "telefonunuzdaki kopya veya bulanık fotoğrafları temizlemek istiyorsanız",
        ],
        "workbench": {
            "h": "Çalışma Masası: 5 görünüm ve tek ekranda Bilgi kartı",
            "body": [
                "Çekimlerinizi düzenlemek için özel bir pencere (Pencere › Çalışma Masası veya <kbd>⌥⌘B</kbd>). Soldaki her çekim klasörü sabitlenebilir, gruplanabilir, renklendirilebilir ve Seçim Bekliyor, Seçiliyor veya Teslim Edildi olarak işaretlenebilir; kenar çubuğunu <kbd>⌃⌘S</kbd> ile istediğiniz an gizleyin.",
                "Beş görünüm arasında geçiş yapın: Izgara, Izgara + Önizleme, Slayt Şeridi (<kbd>T</kbd>), Tekil ve 2–9 Fotoğraf Karşılaştırma. Canlı yıldız sayaçları (★1–★5) tek tıkla filtreler, <kbd>⇅</kbd> sıralamayı anında değiştirir ve <kbd>I</kbd> tuşu tam Fotoğraf Bilgisi kartını sağa sabitler.",
                "Tek tıkla İşaretlenenler, Kapalı Gözler, Bulanık veya Seri Çekimler'e göre filtreleyin: Kapalı Gözler göz kırpma tespit edilen her kareyi ayırır ve yüzü işaretler.",
            ],
            "img": "pro-closed-eyes-en.webp",
            "alt": "Kapalı Gözler filtresi açık Çalışma Masası: gözleri kapalı yüzler turuncu çerçeveyle işaretlenmiş dört fotoğraf",
        },
        "compare": {
            "h": "2 ila 9 fotoğrafı yan yana karşılaştırın",
            "body": (
                "Çalışma Masası'nda bir seri çekimden 2 ila 9 kare seçip boşluk bırakmayan esnek ızgarada karşılaştırın. "
                "Tüm panellerde senkronize yakınlaştırma ve kaydırma yapın; tüm karelerde doğrudan gözlere zıplamak için "
                "<kbd>E</kbd> tuşuna basın. <kbd>Tab</kbd> veya ok tuşlarıyla odağı değiştirip puan verin; sağdaki Fotoğraf "
                "Bilgisi kartı ve RGB histogram aktif kareyi gerçek zamanlı izler."
            ),
            "img": "pro-compare-en.webp",
            "alt": "Beş Santorini fotoğrafını yan yana karşılaştıran ve aktif karenin bilgisini sağda gösteren Flipic Lens Pro Çalışma Masası",
        },
        "eyes": {
            "h": "Doğrudan gözlere yakınlaştırma",
            "body": (
                "Konunun iki gözü arasına doğrudan yakınlaştırmak için <kbd>E</kbd> tuşuna basın. Sonraki fotoğrafa "
                "geçtiğinizde aynı konum korunur; seri çekimlerde netlik kontrolünü çok hızlandırır."
            ),
            "shots": [
                ["pro-eyes-fit.webp", "Pencereye sığdırılmış portre fotoğrafı", "Tam kare"],
                ["pro-eyes-zoom.webp", "E tuşuna bastıktan sonra doğrudan gözlere yakınlaştırılmış görünüm", "E tuşu sonrası"],
            ],
        },
        "search": {
            "h": "Fotoğrafları içindeki nesnelere göre arayın",
            "body": [
                "<kbd>⌘F</kbd> tuşuna basıp «cat», «beach» veya «night» yazarak klasördeki eşleşen fotoğrafları bulun. Film şeridi yalnızca eşleşenleri gösterir.",
                "Ayarlar'daki tek seferlik 141 MB indirmeyle daha ayrıntılı aramalar da yapabilirsiniz. Tanıma işlemi tamamen Mac'inizde yerel çalışır; hiçbir fotoğraf yüklenmez.",
            ],
            "img": "pro-search-en.webp",
            "alt": "Kedi, köpek ve yemek fotoğrafları içeren klasörde cat araması; film şeridinde yalnızca kedi kareleri kalıyor",
        },
        "text": {
            "h": "Fotoğrafları içindeki metne göre arayın",
            "body": [
                "«invoice», «meeting notes» veya «WiFi password» gibi kelimeleri arayın; bu metni içeren fotoğraflar en üste çıkar. Klasörü tek tek gezmeden fatura, menü veya tabelaları bulun.",
            ],
            "img": "pro-text-en.webp",
            "alt": "invoice araması sonucunda basılı fatura fotoğrafının öne çıkması",
        },
        "ba": {
            "h": "Öncesi ve sonrası",
            "body": (
                "Orijinal ve düzenlenmiş sürüm birebir üst üste biner. Orijinali görmek için <kbd>\\</kbd> tuşuna basılı tutun, "
                "düzenlemeyi görmek için bırakın. Ayrıca kaydırılabilir bölme çizgisi veya opaklık sürgüsü kullanabilirsiniz."
            ),
            "img": "pro-before-after-en.webp",
            "alt": "Öncesi ve sonrası bölünmüş görünüm: solda orijinal, sağda daha parlak ve serin düzenleme",
        },
        "film": {
            "h": "On film stili + özel .cube 3D LUT",
            "body": [
                "Film Stilleri içindeki on yerleşik görünümden Sıcak Portre ve Klasik S/B ücretsizdir. Kalan sekiz stil Pro'dur: Günlük Sıcak, Canlı Dia, Taze Nane, İnce Renk, Sinematik Gece, Belgesel Grisi, Yumuşak S/B ve Kalın Grenli S/B. Pro ayrıca Sony, Fujifilm, DaVinci Resolve veya Adobe kaynaklı özel <code>.cube</code> 3D LUT dosyalarını içe aktarır.",
                "Paneli <kbd>⇧F</kbd> ile açın. Yoğunluk, Gren ve Halation ayarlanabilir; orijinal dosyalarınız hiçbir zaman değişmez.",
            ],
            "img": "film-en.webp",
            "alt": "Yoğunluk, Gren ve Halation sürgülerinin üstünde on film stili önizlemesini gösteren panel",
        },
        "small_title": "Ve ayrıca",
        "small": [
            [
                "Müşteri ad listesiyle filtreleme",
                "Müşterinin gönderdiği dağınık dosya adı/numara listesini yapıştırıp .JPG → .ARW ve RAW+JPG çiftlerini otomatik eşleştirerek filtreleyin veya orijinalleri dışa aktarın.",
            ],
            [
                "Dışa aktarma hazır ayarları",
                "Sık kullandığınız teslim ayarlarını kaydedip ⌥⌘1–⌥⌘9 ile tek adımda uygulayın; format, boyut sınırı, film stili/LUT ve EXIF çerçevesi{wm} dahil edilir.",
            ],
            [
                "JPG ve RAW çiftlerini tek fotoğraf gösterme",
                "Aynı adlı RAW ve JPG çiftleri sayı şişirmeden tek kare görünür; V ile geçiş yapın, yıldız ve silme işlemleri çifte birlikte uygulansın.",
            ],
            [
                "Yıldıza göre klasörlere ayırma",
                "Eleme bittiğinde tüm klasörü tek adımda «5 yıldız», «4 yıldız» gibi alt klasörlere kopyalayın veya taşıyın.",
            ],
            [
                "Favori klasörler",
                "Dokuz adede kadar klasör tanımlayın; fotoğrafları gezerken ⌥1–⌥9 ile mevcut kareyi doğrudan oraya kopyalayın veya taşıyın.",
            ],
            [
                "Seçilmeyenleri silme",
                "İşaretleme veya yıldızlamadan sonra kalan tüm fotoğrafları tek seferde Çöp Sepeti'ne gönderin; anında geri alabilirsiniz.",
            ],
            [
                "Düzenleyicide toplu açma",
                "Filtrelenen tüm fotoğrafları (varsa RAW dosyalarını) tek seferde Lightroom, Photoshop veya Capture One'da açın.",
            ],
            [
                "Özel bağlı yan dosyalar",
                "Kopyalama, taşıma veya silme sırasında .xmp, .dop, .pp3 gibi hangi aynı adlı dosyaların fotoğrafı takip edeceğini belirleyin.",
            ],
        ],
        "buy": "Pro Satın Al",
        "price_note": (
            "Gelecek güncellemeler dahil tek seferlik ödeme. Ödeme sonrası lisans anahtarınız anında görünür. Hesap gerekmez. "
            "Anahtar size ait en fazla 2 Mac'te kişisel kullanım içindir."
        ),
        "trial": "Her indirmede 7 günlük ücretsiz deneme dahildir; süre dolduğunda ücretsiz özellikler süresiz çalışmaya devam eder.",
        "free_title": "Ücretsiz ve Pro",
        "free_head": ["Özellik", "Ücretsiz", "Pro"],
        "free_rows": [
            ["Görüntüleme, hızlı RAW, harici disk SSD önbelleği, HDR ve slayt gösterisi", "Evet", "Evet"],
            ["Histogram (H), taşma (J), odak vurgulama (K) ve AF noktası (A)", "Evet", "Evet"],
            ["Yıldızlar, renk etiketleri (XMP + Finder), işaretler ve filtreler", "Evet", "Evet"],
            ["EXIF çerçevesi, kolaj, çoklu yazdırma, yan yana karşılaştırma ve Temizlik Modu", "Evet", "Evet"],
            ["Toplu dönüştürme, EXIF yeniden adlandırma, filigran ve seri numarası temizleme", "Evet", "Evet"],
            ["Çalışma Masası (5 görünüm, 2–9 karşılaştırma, sabit Bilgi kartı)", "", "Evet"],
            ["Gözlere doğrudan yakınlaştırma", "", "Evet"],
            ["İçerik veya metinle fotoğraf arama", "", "Evet"],
            ["Müşteri ad listesiyle filtreleme", "", "Evet"],
            ["Öncesi ve sonrası görünümü", "", "Evet"],
            ["JPG ve RAW çiftlerini birleştirme", "", "Evet"],
            ["Yıldıza göre klasörlere ayırma", "", "Evet"],
            ["Favori klasörler ⌥1–⌥9", "", "Evet"],
            ["Seçilmeyenleri toplu silme", "", "Evet"],
            ["Düzenleyiciye toplu gönderme", "", "Evet"],
            ["Özel bağlı yan dosyalar", "", "Evet"],
            ["Film Stilleri: Sıcak Portre ve Klasik S/B", "Evet", "Evet"],
            ["Film Stilleri: diğer sekiz + özel .cube 3D LUT", "", "Evet"],
            ["Dışa aktarma hazır ayarları", "", "Evet"],
        ],
        "faq": [
            [
                "Nasıl etkinleştiririm?",
                "Ödeme onay sayfası lisans anahtarınızı ve «Flipic Lens'te Etkinleştir» düğmesini gösterir. Anahtarı kopyalayıp Flipic Lens › Ayarlar › Pro alanına da yapıştırabilirsiniz.",
            ],
            [
                "İnternet bağlantısı gerekli mi?",
                "İlk etkinleştirme, anahtarı bu Mac'e bağlamak için bir kez bağlanır; yalnızca sipariş ve cihaz kimliğinin özet (hash) değerleri gönderilir. Sonrasında çevrimdışı çalışır; uzun süre çevrimdışı kalınırsa (60 gün) bir kez bağlanmak yeterlidir.",
            ],
            [
                "Kaç Mac'te kullanabilirim?",
                "Her anahtar kişisel kullanım içindir ve size ait en fazla 2 Mac'te etkinleştirilebilir. Mac değiştirirken eskisinden Ayarlar › Pro altında devre dışı bırakıp hakkı boşa çıkarabilirsiniz.",
            ],
            [
                "Anahtarımı kaybettim",
                'Ödeme yaptığınız e-posta ve kartınızın son dört hanesiyle <a href="https://pay.flipic.app/recover?lang=en">Anahtar Kurtarma</a> sayfasını kullanın.',
            ],
            [
                "Mac App Store'dan indirdim, buradaki anahtarı kullanabilir miyim?",
                'Hayır. <a href="https://apps.apple.com/app/id6829623097">Mac App Store sürümü</a> Apple uygulama içi satın alımını kullanır ve flipic.app anahtarlarından ayrıdır. Anahtar kullanmak için uygulamayı bu siteden indirin.',
            ],
            [
                "Flipic Lens hâlâ açık kaynak mı?",
                "Evet. Çekirdek görüntüleyici ve temel eleme özellikleri MIT lisansıyla açık kaynaklıdır. Pro modülü açık depoda yer almaz.",
            ],
        ],
    }

    GUIDES_HUB = {
        "title": "Mac Fotoğraf Görüntüleyici ve EXIF Rehberleri",
        "desc": (
            "Mac'te Önizleme ile sonraki fotoğrafa geçme, EXIF bilgisi görme, fotoğraf birleştirme, toplu boyutlandırma, "
            "çevrimdışı OCR ve çoklu yazdırma rehberleri."
        ),
        "h1": "Mac fotoğraf rehberleri",
        "lede": (
            "Günlük fotoğraf görüntüleme, EXIF inceleme, kolaj ve fotoğraf birleştirme, toplu boyutlandırma, çevrimdışı metin "
            "kopyalama ve toplu baskı için kısa ve pratik rehberler."
        ),
        "categories": [
            (
                "Görüntüleme ve EXIF bilgileri",
                [
                    "mac-preview-next-image",
                    "mac-photo-viewer-like-windows",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "copy-text-from-image-mac-offline",
                ],
            ),
            (
                "Kolaj, birleştirme ve toplu araçlar",
                [
                    "batch-convert-heic-to-jpg-mac",
                    "fix-wrong-image-extension-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                ],
            ),
            (
                "Karşılaştırmalar",
                [
                    "open-source-image-viewers-mac",
                ],
            ),
        ],
    }

    GUIDES = [
        {
            "path": "/tr/guides/mac-preview-next-image/",
            "title": "Mac Önizleme'de sonraki fotoğrafa geçme (3 kolay yöntem)",
            "short": "Önizleme'de sonraki fotoğrafa geçme",
            "desc": (
                "Mac Önizleme'de ok tuşu neden sıradaki fotoğrafı açmaz? Hızlı Bakış, toplu açma ve tek tıkla klasör gezen "
                "Flipic Lens ile 3 pratik çözüm."
            ),
            "summary": "Mac'te bir fotoğrafa çift tıklayıp tüm klasörü ok tuşlarıyla gezmenin yolları",
            "body": (
                "<p>Mac'te bir fotoğrafa çift tıkladığınızda Apple'ın <strong>Önizleme (Preview)</strong> uygulaması yalnızca "
                "o tek dosyayı açar. Sağ ok tuşuna bastığınızda klasördeki diğer fotoğraflara geçmez; çünkü Önizleme bir "
                "klasör görüntüleyici değildir. Neyse ki bunu çözmenin üç pratik yolu var.</p>\n"
                "<h2>1. Finder'da Hızlı Bakış (Quick Look) kullanmak</h2>\n"
                "<p>Klasörü açın, ilk fotoğrafa tek tıklayın ve <kbd>Boşluk</kbd> tuşuna basın. Hızlı Bakış penceresi açıkken "
                "<kbd>↓</kbd> / <kbd>↑</kbd> (simge görünümünde <kbd>←</kbd> / <kbd>→</kbd>) tuşlarıyla klasörde ilerleyebilirsiniz. "
                "Hızlıdır ama tam ekran yakınlaştırma, %100 netlik kontrolü, yıldızlama veya RAW inceleme özellikleri sınırlıdır.</p>\n"
                "<h2>2. Önizleme'de tüm fotoğrafları birlikte açmak</h2>\n"
                "<p>Finder'da <kbd>⌘A</kbd> ile tüm dosyaları seçin ve <kbd>⌘O</kbd> tuşlarına basın (ya da sürükleyip "
                "Önizleme simgesine bırakın). Sol kenar çubuğu açıkken ok tuşları açılan dosyalar arasında geçiş yapar. "
                "Ancak yüzlerce fotoğraf veya büyük RAW dosyaları olduğunda Önizleme hepsini aynı anda belleğe yüklemeye çalışır "
                "ve yavaşlayabilir.</p>\n"
                "<h2>3. Flipic Lens ile tek çift tıkla tüm klasörü gezmek</h2>\n"
                f"<p><a href=\"/tr/\">Flipic Lens</a> ({SIZE}, ücretsiz ve açık kaynak) tek bir fotoğrafa çift tıkladığınızda "
                "aynı klasördeki tüm görselleri arka planda hazırlar. Doğrudan <kbd>←</kbd> ve <kbd>→</kbd> tuşlarıyla 46'dan "
                "fazla formatta (JPG, PNG, HEIC, WebP, AVIF, PSD ve 20+ RAW) akıcı şekilde gezersiniz.</p>\n"
                "<ul>"
                "<li><strong>Varsayılan yapma:</strong> Ayarlar (<kbd>⌘,</kbd>) › Genel › Varsayılan Görüntüleyici Yap.</li>"
                "<li><strong>Sıralama:</strong> Sağ üstteki <kbd>⇅</kbd> menüsünden Finder ile aynı, Ad veya Çekim tarihi seçin.</li>"
                "<li><strong>Netlik ve bilgi:</strong> <kbd>0</kbd> tuşuna basılı tutup %100 büyütün; EXIF için <kbd>I</kbd> tuşuna basın.</li>"
                "</ul>\n"
                "<p>Diğer ücretsiz seçenekleri merak ediyorsanız "
                '<a href="/tr/guides/open-source-image-viewers-mac/">Mac için açık kaynaklı fotoğraf görüntüleyiciler karşılaştırmasına</a> '
                "göz atabilirsiniz. Çekim bilgilerini görmek içinse "
                '<a href="/tr/guides/view-exif-data-photo-info-mac/">Mac\'te EXIF verilerini görüntüleme rehberini</a> inceleyin.</p>'
            ),
            "howto": {
                "name": "Mac'te klasördeki fotoğrafları ok tuşlarıyla gezme",
                "steps": [
                    ("Flipic Lens'i kurun", "Ücretsiz ve Apple onaylı Mac uygulamasını indirip Uygulamalar klasörüne sürükleyin."),
                    ("Varsayılan görüntüleyici yapın", "Ayarlar (⌘,) › Genel bölümünden Varsayılan Görüntüleyici Yap seçeneğine tıklayın."),
                    ("Herhangi bir fotoğrafa çift tıklayın", "Finder'da tek bir fotoğrafa çift tıklayıp ok tuşlarıyla (← →) tüm klasörde gezinin."),
                ],
            },
            "faq": [
                [
                    "Mac Önizleme'de ok tuşları neden sonraki fotoğrafa geçmiyor?",
                    "Önizleme yalnızca çift tıkladığınız tek dosyayı açar, klasörün geri kalanını otomatik olarak listeye eklemez. Geçiş yapmak için tüm dosyaları seçip açmanız veya klasör tabanlı bir görüntüleyici kullanmanız gerekir.",
                ],
                [
                    "Hızlı Bakış ile Flipic Lens arasındaki fark nedir?",
                    "Hızlı Bakış temel bir önizleme sunar; Flipic Lens ise 46+ format, %100 imleç yakınlaştırma, EXIF paneli, metin kopyalama, kolaj, toplu yazdırma ve Lightroom uyumlu XMP yıldızları ekler.",
                ],
                [
                    "Flipic Lens ücretsiz mi?",
                    "Evet. Görüntüleme, ok tuşlarıyla klasör gezme, EXIF inceleme ve temel araçlar tamamen ücretsiz ve MIT lisansıyla açık kaynaklıdır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/view-exif-data-photo-info-mac/",
            "title": "Mac'te EXIF ve Meta Veri Görme / Konum Silme (Ücretsiz)",
            "short": "Mac'te EXIF ve meta veri görme",
            "desc": (
                "Mac için ücretsiz çevrimdışı EXIF görüntüleyici: I tuşuyla kamera, lens, ISO, GPS ve IPTC görün, "
                "⌘I ile seri no arayın ve dışa aktarırken GPS silin."
            ),
            "summary": "Ücretsiz EXIF, meta veri, GPS ve IPTC görüntüleme ile paylaşmadan önce konum silme",
            "body": (
                "<p>Bir fotoğrafın hangi kamera ve lensle çekildiğini, diyafram/enstantane/ISO ayarlarını, çekim tarihini, "
                "GPS konumunu veya içine gömülü telif hakkı (IPTC) notlarını öğrenmek istiyorsanız Mac'te birkaç farklı yol "
                "bulunur. Aşağıda yerleşik yöntemleri ve Flipic Lens'in sunduğu tam EXIF panelini karşılaştırıyoruz.</p>\n"
                f'<figure><img src="{SHOTS}exif.webp" alt="Flipic Lens Fotoğraf Bilgisi paneli: kamera, lens, pozlama ve renk profili" '
                'loading="lazy" width="1280" height="800">'
                "<figcaption>Klasörde gezerken <kbd>I</kbd> tuşuna basın: çekim bilgileri fotoğrafı kapatmadan sağ kenarda açılır.</figcaption></figure>\n"
                "<h2>Hızlı karşılaştırma: Mac'te EXIF görüntüleme araçları</h2>\n"
                "<table><thead><tr><th>Yöntem</th><th>Temel EXIF</th><th>IPTC / Telif</th><th>Canlı histogram</th><th>EXIF çerçevesi</th></tr></thead><tbody>"
                "<tr><td>Finder Bilgi Ver (⌘I)</td><td>Sınırlı</td><td>Hayır</td><td>Hayır</td><td>Hayır</td></tr>"
                "<tr><td>Önizleme Denetçisi (⌘I)</td><td>Evet</td><td>Kısmi</td><td>Evet (ayrı pencere)</td><td>Hayır</td></tr>"
                '<tr><td><a href="/tr/">Flipic Lens</a> (I / ⇧I)</td><td>Tam + RAW</td><td>Evet + çeviri</td><td>Evet (tek panel)</td><td>Evet (⇧B, ücretsiz)</td></tr>'
                "</tbody></table>\n"
                "<h2>Tek ekranda tüm çekim ve teknik veriler</h2>\n"
                "<p>Flipic Lens'te <kbd>I</kbd> tuşuna bastığınızda temel kamera, lens, pozlama ve boyut bilgileri sağda "
                "açılır. <kbd>⇧I</kbd> ile Temel ve Tümü görünümleri arasında geçiş yaparak renk uzayı, odak modu, "
                "flaş, GPS koordinatları ve IPTC alanlarının tamamını görebilirsiniz. Ok tuşlarıyla fotoğraf değiştirirken "
                "panel anında güncellenir.</p>\n"
                f'<figure><img src="{SHOTS}pro-exif-en.webp" alt="Flipic Lens genişletilmiş EXIF ve teknik bilgi görünümü" '
                'loading="lazy" width="1280" height="800">'
                "<figcaption>Genişletilmiş panelde RGB histogram, kamera/lens ayrıntıları ve isteğe bağlı harita tek bakışta görünür.</figcaption></figure>\n"
                "<h2>Telif hakkı (IPTC) ve seri numarası kontrolü</h2>\n"
                "<p>IPTC başlık ve açıklama alanları panelin en üstünde seçilebilir metin olarak görünür; açıklama farklı bir "
                "dildeyse macOS 15+ üzerinde tek tıkla cihaz içi çeviri yapılabilir. Ayrıca dışa aktarırken GPS konumunu "
                "ve kamera/lens seri numaralarını ayrı ayrı temizleyerek gizliliğinizi koruyabilirsiniz.</p>\n"
                f'<figure><img src="{SHOTS}copyright-proof-en.webp" alt="Flipic Lens içinde IPTC telif hakkı, yazar ve fotoğraf bilgisi kanıt görünümü" '
                'loading="lazy" width="1280" height="800">'
                "<figcaption>Fotoğrafa gömülü yazar, telif ve kredi bilgileri okunabilir şekilde görüntülenir ve kopyalanabilir.</figcaption></figure>\n"
                "<h2>EXIF verisini fotoğrafın altına galeri çerçevesi olarak ekleme</h2>\n"
                "<p>Çekim ayarlarını paylaşım için şık bir çerçeveyle göstermek isterseniz <kbd>⇧B</kbd> tuşuna basıp "
                "<strong>EXIF Verileri</strong> seçeneğini açın. Kamera modeli, lens, odak uzaklığı, diyafram, enstantane "
                "ve ISO otomatik yerleştirilir; beyaz, siyah, bulanık veya özel renkli kenarlık seçebilirsiniz.</p>\n"
                f'<figure><img src="{SHOTS}exif-frame-en.webp" alt="Alt kenarında kamera, lens ve pozlama bilgilerini gösteren beyaz EXIF çerçeveli Santorini fotoğrafı" '
                'loading="lazy" width="1280" height="800">'
                "<figcaption><kbd>⇧B</kbd> ile oluşturulan galeri çerçevesi: orijinal dosya bozulmaz, kopya olarak dışa aktarılır.</figcaption></figure>\n"
                '<p>Daha fazla bilgi için <a href="/tr/guides/mac-preview-next-image/">Mac Önizleme\'de sonraki fotoğrafa geçme</a> '
                've <a href="/tr/guides/mac-photo-collage-maker-grid-freeform/">Mac fotoğraf kolajı oluşturma</a> rehberlerine göz atın.</p>'
            ),
            "howto": {
                "name": "Mac'te Flipic Lens ile EXIF verilerini görüntüleme",
                "steps": [
                    ("Fotoğrafı Flipic Lens ile açın", "Herhangi bir JPG, HEIC, PNG veya RAW dosyasına çift tıklayın."),
                    ("I tuşuna basın", "Kamera, lens, enstantane, diyafram, ISO ve IPTC bilgileri sağ panelde açılır."),
                    ("Tüm alanlar için ⇧I kullanın", "Renk profili, GPS ve detaylı etiketleri görmek için ⇧I ile genişletin; çerçeve için ⇧B tuşuna basın."),
                ],
            },
            "faq": [
                [
                    "Mac'te fotoğrafın çekildiği kamerayı ve lensi en hızlı nasıl görürüm?",
                    "Fotoğrafı Flipic Lens'te açıp I tuşuna basın. Kamera gövdesi, lens, diyafram, enstantane, ISO ve çekim tarihi fotoğrafı kapatmadan sağ panelde görünür.",
                ],
                [
                    "Fotoğrafı paylaşmadan önce GPS ve kamera seri numarasını silebilir miyim?",
                    "Evet. Dışa Aktar (⌘S) veya Toplu Dönüştürme penceresinde GPS konumunu ve kamera/lens seri numaralarını ayrı ayrı kaldırmayı seçebilirsiniz.",
                ],
                [
                    "EXIF bilgilerini fotoğrafın altına çerçeve olarak eklemek ücretli mi?",
                    "Hayır. Flipic Lens'te ⇧B EXIF çerçevesi özelliği tamamen ücretsizdir ve orijinal dosyayı değiştirmez.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/mac-photo-collage-maker-grid-freeform/",
            "title": "Mac'te fotoğraf kolajı yapma: ızgara ve serbest tuval",
            "short": "Mac'te fotoğraf kolajı yapma",
            "desc": (
                "Mac'te ücretsiz fotoğraf kolajı nasıl yapılır? Flipic Lens Kolaj Stüdyosu ile ızgara veya serbest düzende "
                "yüksek çözünürlüklü kolaj hazırlayın."
            ),
            "summary": "Filigransız ve aboneliksiz ızgara ve serbest fotoğraf kolajı oluşturma rehberi",
            "body": (
                "<p>Çoğu çevrimiçi kolaj aracı ya fotoğraflarınızı sunucuya yüklemenizi ister ya da dışa aktarımda filigran "
                "koyar. <strong>Flipic Lens Kolaj Stüdyosu</strong> ile tüm işlemler doğrudan Mac'inizde yerel olarak yapılır; "
                "hesap, reklam ve filigran yoktur.</p>\n"
                f'<figure><img src="{SHOTS}collage-studio-en.webp" alt="Flipic Lens Kolaj Stüdyosu: ızgara ve serbest yerleşimli kolaj düzenleyici" '
                'loading="lazy" width="1600" height="1018">'
                "<figcaption>Izgara ve serbest tuval arasında geçiş yapın; boşluk, köşe yuvarlaklığı ve arka planı canlı ayarlayın.</figcaption></figure>\n"
                "<h2>Izgara düzeni mi, serbest tuval mi?</h2>\n"
                "<ul>"
                "<li><strong>Izgara düzeni:</strong> Ürün karşılaştırmaları, seyahat özetleri ve Instagram gönderileri için hızlıdır. Fotoğraflar otomatik hizalanır; dış kenar boşluğu, hücre aralığı ve köşe yuvarlaklığını tek sürgüyle ayarlarsınız.</li>"
                "<li><strong>Serbest tuval:</strong> Dergi kapağı veya ruh hali panosu (mood board) gibi özel yerleşimler için uygundur. Her fotoğrafı serbestçe taşıyın, ölçeklendirin, döndürün ve katman sırasını değiştirin.</li>"
                "</ul>\n"
                "<h2>Adım adım kolaj oluşturma</h2>\n"
                "<ol>"
                "<li>Flipic Lens'te kolaj yapmak istediğiniz fotoğrafları açın veya klasör içinden seçin.</li>"
                "<li>Kolaj Stüdyosu'nu başlatın ve hedef en-boy oranını (1:1, 4:5, 16:9, A4 vb.) belirleyin.</li>"
                "<li>Izgara şablonlarından birini seçin ya da serbest yerleşime geçip fotoğrafları sürükleyerek düzenleyin.</li>"
                "<li>Arka plan rengi, kenar boşluğu ve köşe yuvarlaklığını ayarladıktan sonra yüksek çözünürlüklü JPEG veya PNG olarak kaydedin.</li>"
                "</ol>\n"
                "<p>Kolajı dijital olarak paylaşmak yerine kağıda basmak istiyorsanız "
                '<a href="/tr/guides/print-multiple-photos-one-page-contact-sheet-mac/">Mac\'te tek sayfaya birden fazla fotoğraf yazdırma rehberine</a> '
                "geçebilirsiniz.</p>"
            ),
            "howto": {
                "name": "Mac'te ücretsiz fotoğraf kolajı oluşturma",
                "steps": [
                    ("Fotoğrafları seçin", "Flipic Lens'te aynı klasörden kolajda kullanmak istediğiniz kareleri seçin."),
                    ("Düzen ve oranı belirleyin", "Kolaj Stüdyosu'nda ızgara veya serbest tuvali ve tuval en-boy oranını seçin."),
                    ("Görünümü ince ayarlayın", "Boşluk, köşe yuvarlaklığı ve arka planı ayarlayıp yüksek çözünürlüklü kopya kaydedin."),
                ],
            },
            "faq": [
                [
                    "Flipic Lens kolajlara filigran ekler mi?",
                    "Hayır. Oluşturduğunuz tüm kolajlar filigransız ve tam çözünürlüklü olarak kaydedilir.",
                ],
                [
                    "Fotoğraflarım internete yükleniyor mu?",
                    "Hayır. Kolaj Stüdyosu tamamen çevrimdışı ve Mac'inizde yerel olarak çalışır.",
                ],
                [
                    "Aynı kolajda yatay ve dikey fotoğrafları kullanabilir miyim?",
                    "Evet. Hem ızgara modunda kırpma/sığdırma ayarıyla hem de serbest tuvalde her fotoğrafı ayrı boyutlandırarak kullanabilirsiniz.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "title": "Mac'te tek sayfaya birden fazla fotoğraf yazdırma",
            "short": "Tek sayfaya çoklu fotoğraf yazdırma",
            "desc": (
                "Mac'te tek sayfaya 2, 4, 6 veya daha fazla fotoğrafı nasıl yazdırırsınız? Flipic Lens ile düzenli kontak baskı "
                "ve PDF çıktısı rehberi."
            ),
            "summary": "A4 veya Letter kağıdına birden fazla fotoğrafı ve kontak baskıyı düzenli dizme",
            "body": (
                "<p>Tek bir A4 veya Letter sayfasına 2, 4, 6, 9 veya daha fazla fotoğraf sığdırmak; çekim arşivi için "
                "<strong>kontak baskı (contact sheet)</strong> almak ya da belge fotokopilerini tek yaprakta toplamak "
                "için oldukça pratiktir. macOS Yazdır penceresi bu konuda sınırlı ayarlar sunarken, Flipic Lens'in çoklu "
                "yazdırma düzenleyicisi tüm kontrolü size verir.</p>\n"
                f'<figure><img src="{SHOTS}multi-print-en.webp" alt="Flipic Lens çoklu fotoğraf yazdırma ve kontak baskı penceresi" '
                'loading="lazy" width="2040" height="1340">'
                "<figcaption>Sayfa boyutu, satır/sütun sayısı, kenar boşlukları ve dosya adı etiketlerini canlı önizlemeyle ayarlayın.</figcaption></figure>\n"
                "<h2>Çoklu baskıda ayarlayabileceğiniz seçenekler</h2>\n"
                "<ul>"
                "<li><strong>Satır ve sütun ızgarası:</strong> Tek sayfada 2'li, 4'lü, 6'lı, 9'lu veya özel ızgara düzeni oluşturun.</li>"
                "<li><strong>Sığdırma veya doldurma:</strong> Fotoğrafları kırpmadan tam sığdırın ya da hücreleri tamamen doldurun.</li>"
                "<li><strong>Kenar boşluğu ve yön:</strong> Dikey/yatay sayfa yönü ve yazıcınızın kesme paylarına uygun dış/iç boşluklar belirleyin.</li>"
                "<li><strong>PDF olarak kaydetme:</strong> Doğrudan yazıcıya göndermek yerine düzenli bir kontak baskı PDF dosyası dışa aktarın.</li>"
                "</ul>\n"
                "<h2>Adım adım tek sayfaya çoklu fotoğraf yazdırma</h2>\n"
                "<ol>"
                "<li>Flipic Lens'te yazdırmak istediğiniz fotoğrafları açıp seçin.</li>"
                "<li>Çoklu yazdırma penceresini açın; sayfa boyutunu (ör. A4) ve yönünü belirleyin.</li>"
                "<li>İstediğiniz satır/sütun sayısını seçip önizlemede kırpma ve boşlukları kontrol edin.</li>"
                "<li>Yazdır'a basın veya arşivlemek için PDF olarak kaydedin.</li>"
                "</ol>\n"
                '<p>Ekranda paylaşmak üzere estetik bir düzen arıyorsanız <a href="/tr/guides/mac-photo-collage-maker-grid-freeform/">Mac fotoğraf kolajı oluşturma rehberine</a> de göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te tek sayfaya birden fazla fotoğraf yazdırma",
                "steps": [
                    ("Fotoğrafları seçin", "Flipic Lens'te aynı sayfada yer alacak fotoğrafları seçin."),
                    ("Izgara düzenini ayarlayın", "Sayfa boyutunu (A4/Letter), satır ve sütun sayısını ve kenar boşluklarını seçin."),
                    ("Yazdırın veya PDF kaydedin", "Canlı önizlemeyi kontrol edip yazıcıya gönderin ya da PDF olarak dışa aktarın."),
                ],
            },
            "faq": [
                [
                    "Fotoğrafları kağıda basmadan PDF kontak baskısı olarak kaydedebilir miyim?",
                    "Evet. Yazdır penceresinden doğrudan PDF olarak kaydet seçeneğini kullanarak dijital kontak baskı arşivi oluşturabilirsiniz.",
                ],
                [
                    "Fotoğrafların kenarları kesilir mi?",
                    "Sığdır modunu seçerseniz her fotoğraf kırpılmadan orijinal oranıyla hücreye yerleşir. Doldur modu ise hücreyi tamamen kaplar.",
                ],
                [
                    "Tek sayfada 2, 4 veya 9 fotoğraf sığdırmak mümkün mü?",
                    "Evet. Satır ve sütun sayısını ihtiyacınıza göre ayarlayarak aynı sayfada dilediğiniz sayıda fotoğraf dizebilirsiniz.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/open-source-image-viewers-mac/",
            "title": "Mac için açık kaynaklı fotoğraf görüntüleyiciler",
            "short": "Açık kaynaklı Mac görüntüleyiciler",
            "desc": (
                "Flipic Lens, qView, FlowVision ve XnView MP karşılaştırması: hız, RAW desteği, lisans, EXIF ve eleme "
                "özelliklerine göre doğru seçim."
            ),
            "summary": "Flipic Lens, qView, FlowVision ve XnView MP arasında nesnel karşılaştırma",
            "body": (
                "<p>Mac'te Önizleme'den daha hızlı bir klasör görüntüleyici ararken karşınıza genellikle dört popüler isim "
                "çıkar: <strong>Flipic Lens</strong>, <strong>qView</strong>, <strong>FlowVision</strong> ve "
                "<strong>XnView MP</strong>. Her birinin güçlü olduğu kullanım senaryosu farklıdır. (Not: XnView MP "
                "kişisel kullanım için ücretsizdir ancak açık kaynaklı değildir; karşılaştırma bütünlüğü için tabloya dahil edilmiştir.)</p>\n"
                "<h2>Hızlı karşılaştırma tablosu</h2>\n"
                "<table><thead><tr><th>Uygulama</th><th>Lisans / Fiyat</th><th>Öne çıkan yön</th><th>RAW ve eleme</th></tr></thead><tbody>"
                '<tr><td><a href="/tr/">Flipic Lens</a></td><td>MIT (açık kaynak) · Ücretsiz; isteğe bağlı Pro</td><td>Ok tuşları, 46+ format, EXIF/IPTC, metin kopyalama, kolaj, çoklu baskı</td><td>20+ RAW, %100 imleç yakınlaştırma, XMP yıldız, Temizlik Modu</td></tr>'
                "<tr><td>qView</td><td>GPL-3.0 (açık kaynak) · Ücretsiz</td><td>Çok sade, minimal pencere, hızlı açılış</td><td>Temel görüntüleme; yıldızlama ve eleme yok</td></tr>"
                "<tr><td>FlowVision</td><td>GPL-3.0 (açık kaynak) · Ücretsiz</td><td>Şelale (waterfall) / ızgara görünümü ve video desteği</td><td>Klasör tarama iyi; XMP eleme aracı sınırlı</td></tr>"
                "<tr><td>XnView MP</td><td>Ücretsiz (kişisel), kapalı kaynak; ticari ücretli</td><td>Çok geniş format desteği, gelişmiş toplu dönüştürme</td><td>Klasör ve katalog; arayüz daha klasik</td></tr>"
                "</tbody></table>\n"
                "<h2>Hangisini seçmelisiniz?</h2>\n"
                "<ul>"
                "<li><strong>Günlük kullanım + fotoğraf eleme:</strong> Flipic Lens hem çok hafif (~10–15 MB civarı) hem de tek uygulamada ok tuşuyla gezinme, EXIF paneli, metin kopyalama, kolaj, çoklu baskı ve Lightroom uyumlu XMP yıldızlarını bir araya getirir.</li>"
                "<li><strong>Sadece en sade pencere:</strong> Hiçbir ek panel istemiyor, sadece görseli açıp kapatmak istiyorsanız qView harika bir minimalist seçenektir.</li>"
                "<li><strong>Şelale görünümünde fotoğraf + video tarama:</strong> Karışık görsel ve video klasörlerini ızgara halinde görsel olarak keşfetmek için FlowVision öne çıkar.</li>"
                "<li><strong>Çapraz platform ve eski/nadir formatlar:</strong> Windows, Linux ve macOS arasında aynı aracı kullanmak ve yüzlerce formatı toplu işlemek istiyorsanız XnView MP güçlüdür.</li>"
                "</ul>\n"
                f"<p>Flipic Lens ({SIZE}) MIT lisansıyla açık kaynaklıdır ve tüm fotoğraflarınız Mac'inizde yerel kalır. "
                'Başlamak için <a href="/tr/guides/mac-preview-next-image/">Mac Önizleme\'de sonraki fotoğrafa geçme</a> '
                've <a href="/tr/guides/view-exif-data-photo-info-mac/">EXIF verilerini görme</a> rehberlerine bakabilirsiniz.</p>'
            ),
            "howto": None,
            "faq": [
                [
                    "Mac için en hızlı açık kaynaklı fotoğraf görüntüleyici hangisi?",
                    "Çok sade bir deneyim için qView, hem hız hem de EXIF, metin kopyalama, kolaj, çoklu baskı ve RAW eleme araçlarını tek uygulamada isteyenler için Flipic Lens öne çıkar.",
                ],
                [
                    "XnView MP açık kaynaklı mı?",
                    "Hayır. XnView MP kişisel ve eğitim amaçlı kullanımda ücretsizdir (ticari kullanımda lisans gerekir), ancak kaynak kodu açık değildir.",
                ],
                [
                    "Flipic Lens'in hangi bölümleri açık kaynaklı?",
                    "Çekirdek görüntüleyici, ok tuşlarıyla gezinme, EXIF/IPTC okuma, yıldızlama, Temizlik Modu ve temel araçlar MIT lisansıyla açık kaynaklıdır. İsteğe bağlı Pro paketi kapalı kaynaktır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/combine-photos-side-by-side-vertical-mac/",
            "title": "Mac'te Fotoğraf Birleştirme: Yan Yana, Dikey Şerit ve Izgara",
            "short": "Fotoğrafları yan yana ve dikey birleştirme",
            "desc": (
                "Flipic Lens Kolaj Stüdyosu ile Mac'te çevrimdışı ve ücretsiz olarak fotoğrafları yan yana, dikey uzun "
                "şerit veya 2×2 / 9'lu ızgara halinde birleştirin."
            ),
            "summary": "Yan yana, dikey uzun şerit, 2×2 ızgara ve yüksek çözünürlüklü dışa aktarma",
            "body": (
                "<p>Öncesi/sonrası karşılaştırması için iki fotoğrafı yan yana koymak, birden fazla yatay kareyi dikey "
                "bir uzun şeritte birleştirmek ya da düzenli bir 4'lü ızgara hazırlamak için özel fotoğraflarınızı reklamlı "
                "web sitelerine yüklemenize veya Photoshop açmanıza gerek yok.</p>\n"
                '<p><strong><a href="/tr/">Flipic Lens</a></strong> içinde yer alan <strong>Kolaj Stüdyosu</strong> '
                "(Araçlar › Kolaj Stüdyosu) ile standart ızgaralar ile yatay ve dikey uzun şerit birleştirme tamamen "
                "ücretsizdir; tüm işlemler baskı kalitesinde ve yerel olarak Mac'inizde yapılır.</p>\n"
                '<div class="collage-samples">'
                f'<figure><img src="{SHOTS}collage-sample-editorial.webp" alt="1 ana portre ve 3 dengeli detay karesiyle sıcak kağıt dokulu arka plan" '
                'loading="lazy" width="1600" height="1200">'
                "<figcaption>Sıcak kağıt · 1 ana + 3 detay (Serbest tuval)</figcaption></figure>"
                f'<figure><img src="{SHOTS}collage-sample-grid.webp" alt="İnce koyu kenarlıklı düzenli 2×2 fotoğraf ızgarası ve keten dokulu arka plan" '
                'loading="lazy" width="1600" height="1200">'
                "<figcaption>Keten · İnce kenarlıklı 2×2 ızgara</figcaption></figure>"
                f'<figure><img src="{SHOTS}collage-sample-strip.webp" alt="Keskin beyaz ince çizgili mat karanlık oda üçlü yatay fotoğraf şeridi" '
                'loading="lazy" width="1600" height="920">'
                "<figcaption>Karanlık oda · 3'lü yatay şerit (Ücretsiz)</figcaption></figure>"
                "</div>\n"
                "<h2>Mac'te fotoğrafları çevrimdışı birleştirmenin üç yolu</h2>\n"
                "<table><thead><tr><th>Düzen amacı</th><th>Mod</th><th>Kontroller</th><th>Ücretsiz / Pro</th></tr></thead><tbody>"
                "<tr><td>Yan yana / yatay üçlü</td><td>Uzun Şerit (Yatay)</td><td>Kenar boşluğu, piksel aralığı, ince çerçeve ve köşe yuvarlaklığı</td><td>Ücretsiz</td></tr>"
                "<tr><td>Dikey fotoğraf şeridi / kaydırmalı hikâye</td><td>Uzun Şerit (Dikey)</td><td>Otomatik genişlik hizalama, tam çözünürlüklü dışa aktarma</td><td>Ücretsiz</td></tr>"
                "<tr><td>2×2 / 9'lu ızgara veya dergi tipi albüm sayfası</td><td>Şablon Izgaralar / Serbest</td><td>Kağıt dokuları, 1 ana + 3 detay, yerel 2×2 gruplar</td><td>Izgaralar Ücretsiz · Serbest Pro</td></tr>"
                "</tbody></table>\n"
                f'<figure><img src="{SHOTS}collage-studio-en.webp" alt="Kağıt dokulu arka plan, düzenlenebilir 2×2 grup, aralık, kenarlık ve köşe yuvarlaklığı kontrolleriyle Flipic Lens Kolaj Stüdyosu" '
                'loading="lazy" width="1600" height="1018">'
                "<figcaption>Tüm değişiklikler Araçlar › Kolaj Stüdyosu içinde canlı işlenir; açık düzenler Son Kolajlar altında yerel olarak otomatik kaydedilir.</figcaption></figure>\n"
                "<h2>3 adımda fotoğraf birleştirme</h2>\n"
                "<ol>"
                "<li>Flipic Lens Görüntüleyici veya Çalışma Masası içinde birleştirmek istediğiniz fotoğrafları seçin (<kbd>⌘</kbd> basılı tutun veya <kbd>⌘A</kbd> tuşuna basın).</li>"
                "<li><strong>Araçlar › Kolaj Stüdyosu</strong> seçeneğini açın.</li>"
                "<li>Dikey/yatay birleştirme için <strong>Uzun Şerit</strong>, 4'lü veya 9'lu ızgaralar için <strong>Şablon Izgaralar</strong> ya da kağıt dokulu/özel arka planlarda yerel alt ızgaraları birleştirmek için <strong>Serbest Tuval</strong> (Pro / 7 günlük deneme) seçin; ardından net JPG veya şeffaf PNG olarak dışa aktarın.</li>"
                "</ol>\n"
                '<p>Tüm özelliklerin ayrıntıları için <a href="/tr/guides/mac-photo-collage-maker-grid-freeform/">Mac Fotoğraf Kolajı Stüdyosu rehberine</a> '
                'göz atabilir veya <a href="/tr/guides/print-multiple-photos-one-page-contact-sheet-mac/">Çoklu Fotoğraf Yazdırma ve PDF Kontak Baskı (⌘P)</a> '
                "ile prova sayfası basabilirsiniz.</p>"
            ),
            "howto": {
                "name": "Mac'te fotoğrafları yan yana, dikey şerit veya ızgara halinde birleştirme",
                "steps": [
                    ("Fotoğrafları seçin", "Flipic Lens içinde birleştirmek istediğiniz iki veya daha fazla fotoğrafı seçin."),
                    ("Kolaj Stüdyosu'nu açın", "Araçlar › Kolaj Stüdyosu yolundan Uzun Şerit, Şablon Izgaralar veya Serbest Tuval modunu seçin."),
                    ("İnce ayar yapıp kaydedin", "Aralık, kenarlık ve köşe yuvarlaklığını ayarlayıp tam çözünürlüklü JPG veya PNG olarak dışa aktarın."),
                ],
            },
            "faq": [
                [
                    "Mac'te fotoğrafları uzun şerit veya ızgara olarak birleştirmek ücretsiz mi?",
                    "Evet. Flipic Lens'te şablon ızgaralar ile hem yatay hem dikey uzun şerit birleştirme filigransız ve çözünürlük sınırı olmadan tamamen ücretsizdir.",
                ],
                [
                    "Kolaj Stüdyosu fotoğraflarımı bir sunucuya yüklüyor mu?",
                    "Hayır. Tüm yerleşim ve dışa aktarma işlemleri %100 yerel olarak kendi Mac'inizde çalışır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/batch-resize-compress-images-mac/",
            "title": "Mac'te Toplu Yeniden Boyutlandırma, Sıkıştırma ve Dönüştürme",
            "short": "Toplu boyutlandırma ve sıkıştırma",
            "desc": (
                "Flipic Lens'te ⇧⌘C ile Mac'te çevrimdışı olarak uzun kenara göre boyutlandırın, MB sınırı koyun, "
                "HEIC/PNG/JPG dönüştürün, filigran ve GPS temizliği yapın."
            ),
            "summary": "Uzun kenar boyutu, MB sınırı, sRGB, filigran ve GPS temizliği",
            "body": (
                "<p>1–2 MB sınırı olan web formları, 1600 px sRGB kopya isteyen müşteriler veya paylaşmadan önce hem filigran "
                "hem de GPS temizliği gereken klasörler... Bunları Önizleme'de tek tek yapmak zaman kaybettirir; çevrimiçi "
                "sıkıştırıcılar ise özel dosyalarınızı sunucuya yüklemenizi gerektirir.</p>\n"
                '<p><strong><a href="/tr/">Flipic Lens</a></strong> içinde <kbd>⇧⌘C</kbd> tuşlarına basarak ücretsiz ve '
                "çevrimdışı <strong>Toplu Dönüştürme ve Boyutlandırma</strong> penceresini açın; orijinallerinize hiç "
                "dokunmadan tüm klasörü tek seferde işleyin.</p>\n"
                f'<figure><img src="{SHOTS}convert.webp" alt="Format seçimi, kalite sürgüsü ve çıktı klasörü seçeneklerini gösteren Flipic Lens Toplu Dönüştürme penceresi" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption><kbd>⇧⌘C</kbd> yeniden boyutlandırılmış ve dönüştürülmüş kopyaları canlı ilerleme çubuğu ve İptal/Esc desteğiyle ayrı bir klasöre kaydeder.</figcaption></figure>\n"
                "<h2>Tek bir çevrimdışı toplu işlemde neler yapabilirsiniz? (Ücretsiz)</h2>\n"
                "<ul>"
                "<li><strong>Uzun kenara göre boyutlandırma:</strong> Genişlik veya yüksekliği 1080, 1600, 2048 px ya da istediğiniz herhangi bir piksel sınırına sabitleyin.</li>"
                "<li><strong>Hedef maksimum dosya boyutu (MB):</strong> Dışa aktarılan her fotoğrafı otomatik olarak belirli bir MB eşiğinin altında tutun.</li>"
                "<li><strong>Format dönüştürme ve sRGB:</strong> Web'de tutarlı renkler için isteğe bağlı sRGB dönüşümüyle JPEG, PNG ve HEIC arasında çevirin.</li>"
                "<li><strong>Gizlilik temizliği:</strong> Pozlama bilgilerini koruyarak GPS koordinatlarını ve kamera/lens seri numaralarını ayrı ayrı temizleyin.</li>"
                "<li><strong>Filigran ve EXIF çerçeveleri:</strong> Tüm toplu işleme kayıtlı metin/logo filigranlarını (<code>{index}</code> numaralandırmasıyla) veya temiz EXIF çerçevelerini uygulayın.</li>"
                "</ul>\n"
                f'<figure><img src="{SHOTS}wm-editor-en.webp" alt="Açı ve opaklık sürgüleriyle döşenmiş metin filigranı önizlemesini gösteren Flipic Lens filigran düzenleyicisi" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>Orijinalleri değiştirmeden herhangi bir toplu işleme tekrar kullanılabilir metin veya logo filigranı uygulayın.</figcaption></figure>\n"
                '<p>Yalnızca fotoğraf boyutlandırma sonrası albüm hazırlamak istiyorsanız <a href="/tr/guides/combine-photos-side-by-side-vertical-mac/">Mac\'te fotoğraf birleştirme rehberine</a> '
                'veya çekim bilgilerini incelemek için <a href="/tr/guides/view-exif-data-photo-info-mac/">Mac\'te EXIF verilerini görme rehberine</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te görselleri toplu yeniden boyutlandırma ve sıkıştırma",
                "steps": [
                    ("Klasörü açın", "Flipic Lens'te klasörünüzü açın veya işlemek istediğiniz görselleri seçin."),
                    ("Toplu Dönüştürme'yi başlatın", "⇧⌘C tuşlarına basın; JPEG/PNG/HEIC formatını, uzun kenar piksel sınırını veya maksimum MB boyutunu seçin."),
                    ("Ayarları tamamlayıp çalıştırın", "İsteğe bağlı olarak sRGB, GPS/seri numarası temizliği veya filigran açın, çıktı klasörünü belirleyin ve başlatın."),
                ],
            },
            "faq": [
                [
                    "Toplu boyutlandırma orijinal fotoğraflarımın üzerine yazar mı?",
                    "Asla. Flipic Lens sonuçları her zaman ayrı bir hedef klasöre veya alt klasöre kaydeder, aynı adlı orijinallerin üzerine yazmaz ve işlem ortasında İptal/Esc destekler.",
                ],
                [
                    "Fotoğrafları tek tek 1,5 MB veya 2 MB altında kalacak şekilde sıkıştırabilir miyim?",
                    "Evet. Hem Dışa Aktar (⌘S) hem de Toplu Dönüştürme (⇧⌘C) hedef dosya boyutunu MB cinsinden sınırlamanızı destekler.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/copy-text-from-image-mac-offline/",
            "title": "Mac'te Görselden Çevrimdışı Metin Kopyalama (Ücretsiz OCR)",
            "short": "Görselden çevrimdışı metin kopyalama",
            "desc": (
                "Ekran görüntüsü, belge ve fotoğraflardan yükleme yapmadan metin kopyalayın. Flipic Lens ile ücretsiz "
                "anında OCR ve Excel uyumlu 13 MB tablo modeli."
            ),
            "summary": "Açılışta anında çevrimdışı OCR, Excel uyumlu tablolar, sıfır yükleme",
            "body": (
                "<p>Bir ekran görüntüsünden, fişten, afişten veya basılı tablodan metin almak için hassas belgelerinizi "
                'çevrimiçi bir OCR sitesine yüklemeniz gerekmez. <strong><a href="/tr/">Flipic Lens</a></strong> herhangi '
                "bir görsel açıldığı anda çevrimdışı metin tanımayı çalıştırır; tamamen ücretsizdir ve bekleme süresi yoktur.</p>\n"
                f'<figure><img src="{SHOTS}browse-01.webp" alt="Klasörde gezinirken anında çevrimdışı metin seçimine hazır Flipic Lens fotoğraf görüntüleyici" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>Herhangi bir fotoğraf veya ekran görüntüsünü açıp metni doğrudan sürükleyerek seçin ya da sağ tık › Görseldeki Tüm Metni Kopyala deyin.</figcaption></figure>\n"
                "<h2>Flipic Lens OCR neden zahmetsiz çalışır?</h2>\n"
                "<ul>"
                "<li><strong>Açılışta anında + komşu kareleri ön tarama:</strong> Klasörde ok tuşlarıyla gezerken önceki ve sonraki fotoğraflar arka planda zaten taranmış olur.</li>"
                "<li><strong>İsteğe bağlı ~13 MB cihaz içi yüksek doğruluk modeli:</strong> <em>Ayarlar › Görünüm › Metin</em> altından bir kez indirin (PP-OCRv6 Small, Apache-2.0); ekran görüntüleri, belgeler ve fişlerde çok daha temiz sonuç alın ve <strong>tabloları hücreleri bozulmadan doğrudan Excel veya Numbers'a yapıştırın</strong>.</li>"
                "<li><strong>%100 gizli ve çevrimdışı:</strong> Sözleşmeleriniz, kimlikleriniz ve kod ekran görüntüleriniz Mac'inizden asla dışarı çıkmaz.</li>"
                "<li><strong>Tüm klasörde metne göre arama (Pro):</strong> <kbd>⌘F</kbd> tuşuna basıp «invoice» veya «WiFi» gibi kelimeler yazarak o metni içeren tüm fotoğrafları filtreleyin.</li>"
                "</ul>\n"
                f'<figure><img src="{SHOTS}pro-text-en.webp" alt="invoice kelimesi için klasörü filtreleyen Flipic Lens metin arama görünümü" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>Açık herhangi bir fotoğraftan metin kopyalamak ücretsizdir; Pro sürümü <kbd>⌘F</kbd> ile tüm klasörde metin araması ekler.</figcaption></figure>\n"
                '<p>Bunun yerine fotoğrafa gömülü başlık ve açıklama (IPTC) verilerini mi okumak istiyorsunuz? '
                '<a href="/tr/guides/view-exif-data-photo-info-mac/">Mac\'te EXIF ve IPTC verilerini görme rehberine</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te görselden çevrimdışı metin ve tablo kopyalama",
                "steps": [
                    ("Görseli açın", "Herhangi bir ekran görüntüsünü, belge fotoğrafını veya görseli Flipic Lens ile açın."),
                    ("Metni seçip kopyalayın", "Görselin üzerinde metni doğrudan sürükleyip seçin veya sağ tık › Görseldeki Tüm Metni Kopyala seçeneğini kullanın."),
                    ("İsteğe bağlı yüksek doğruluk modeli", "Daha yüksek doğruluk ve Excel/Numbers uyumlu tablo yapıştırma için Ayarlar › Görünüm › Metin altından ~13 MB cihaz içi modeli indirin."),
                ],
            },
            "faq": [
                [
                    "Flipic Lens'te görsellerden metin kopyalamak ücretsiz ve çevrimdışı mı?",
                    "Evet. Yerleşik metin tanıma ve isteğe bağlı ~13 MB yüksek doğruluk modeli tamamen ücretsiz olarak Mac'inizde çevrimdışı çalışır; hiçbir veri yüklenmez.",
                ],
                [
                    "Tanınan tabloları doğrudan Excel veya Numbers'a yapıştırabilir miyim?",
                    "Evet. Ayarlar › Görünüm › Metin altından isteğe bağlı ~13 MB modeli indirdikten sonra kopyalanan tablolar Excel veya Numbers'a satır ve sütunları korunarak yapıştırılır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/mac-photo-viewer-like-windows/",
            "title": "Mac için Windows Benzeri Fotoğraf Görüntüleyici (Ücretsiz)",
            "short": "Windows benzeri Mac fotoğraf görüntüleyici",
            "desc": "Windows Fotoğraflar alışkanlığını Mac'e taşıyın: ok tuşlarıyla gezinme, tekerlekle yakınlaştırma, ⌘⌫ silme ve ⌘I ile varsayılan uygulama yapma.",
            "summary": "Ok tuşları, fare tekerleğiyle yakınlaştırma, ⌘⌫ ile silme ve ⌘I varsayılan ayarı",
            "body": (
                "<p>Windows'tan Mac'e geçen kullanıcıların en çok şaşırdığı detaylardan biri fotoğraf görüntüleme deneyimi olur. "
                "Windows Fotoğraflar uygulamasında tek bir fotoğrafa çift tıklayıp <kbd>←</kbd> <kbd>→</kbd> ok tuşlarıyla "
                "klasördeki tüm kareleri gezebilir, fare tekerleğiyle yakınlaştırabilir ve Delete tuşuyla istemediğiniz kareleri "
                "silebilirsiniz. macOS'taki yerleşik <strong>Önizleme (Preview)</strong> ise varsayılan olarak yalnızca tıkladığınız "
                "tek dosyayı açar.</p>\n"
                f'<figure><img src="{SHOTS}filmstrip.webp" alt="Alt film şeridi ve ok tuşlarıyla klasör gezen Flipic Lens penceresi" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>Flipic Lens'te herhangi bir fotoğrafa çift tıklayıp tüm klasörü Windows'taki gibi ok tuşlarıyla gezin.</figcaption></figure>\n"
                "<h2>Mac'te aradığınız Windows kısayolları ve alışkanlıkları</h2>\n"
                "<ul>"
                "<li><strong>Ok tuşlarıyla klasör gezme (← →):</strong> Finder'da tüm dosyaları seçmenize gerek kalmaz. Flipic Lens aynı klasördeki görselleri Finder sırasıyla (veya sağ üstteki <kbd>⇅</kbd> menüsünden Ad, Çekim tarihi, Boyut sırasıyla) otomatik hazırlar.</li>"
                "<li><strong>Fare tekerleğiyle yakınlaştırma:</strong> İmleci yüzün veya detayın üzerine getirip fare tekerleğini çevirin ya da izleme dörtgeninde kıstırın. Hızlı netlik kontrolü için <kbd>0</kbd> tuşuna basılı tutmak imleç altını anında %100 büyütür.</li>"
                "<li><strong>Tek kısayolla Çöp Sepeti'ne taşıma (⌘⌫):</strong> Mac'te silme kısayolu <kbd>⌘⌫</kbd> (Command + Geri/Sil) tuşlarıdır. Dosyalar kalıcı olarak silinmez, Çöp Sepeti'ne taşınır ve yanlışlıkla sildiyseniz <kbd>⌘Z</kbd> ile hemen geri alabilirsiniz.</li>"
                "<li><strong>Diğer pratik kısayollar:</strong> Kayıpsız 90° döndürme için <kbd>R</kbd> / <kbd>L</kbd>, pencereye sığdırmak için <kbd>Boşluk</kbd>, EXIF bilgisi için <kbd>I</kbd> ve tam ekran için <kbd>⌘F</kbd> kullanabilirsiniz.</li>"
                "</ul>\n"
                "<h2>⌘I ile varsayılan fotoğraf görüntüleyici yapma</h2>\n"
                "<p>Mac'te çift tıkladığınız her fotoğrafın doğrudan Flipic Lens ile açılmasını sağlamak yalnızca birkaç saniye sürer:</p>\n"
                "<ol>"
                '<li>Ücretsiz ve açık kaynaklı <strong><a href="/tr/">Flipic Lens</a></strong> uygulamasını indirip Uygulamalar klasörüne sürükleyin.</li>'
                "<li>Finder'da herhangi bir <code>.jpg</code> dosyasına tıklayın ve <kbd>⌘I</kbd> tuşlarına basarak <strong>Bilgi Ver</strong> penceresini açın.</li>"
                "<li><strong>Şununla aç (Open with)</strong> bölümünü genişletip listeden <strong>Flipic Lens</strong>'i seçin.</li>"
                "<li><strong>Tümünü Değiştir… (Change All…)</strong> düğmesine tıklayıp onaylayın. Dilerseniz <code>.png</code>, <code>.heic</code> ve <code>.webp</code> için de tekrarlayın ya da <em>Ayarlar (⌘,) › Genel › Varsayılan Görüntüleyici Yap</em> düğmesini kullanın.</li>"
                "</ol>\n"
                "<h2>Hızlı karşılaştırma: Önizleme, Hızlı Bakış ve Flipic Lens</h2>\n"
                "<table><thead><tr><th>Özellik</th><th>Önizleme</th><th>Hızlı Bakış</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Tek çift tıkla klasörü ← → gezme</td><td>Hayır</td><td>Sadece Finder içinde</td><td>Evet (otomatik)</td></tr>"
                "<tr><td>Fare tekerleğiyle imleçte yakınlaştırma</td><td>Sınırlı</td><td>Hayır</td><td>Evet</td></tr>"
                "<tr><td>Basılı tutarak %100 netlik kontrolü</td><td>Hayır</td><td>Hayır</td><td>Evet (0 tuşu)</td></tr>"
                "<tr><td>⌘⌫ ile silme ve geri alma</td><td>Kısıtlı</td><td>Evet</td><td>Evet + ⌘Z geri alma</td></tr>"
                "<tr><td>WebP, AVIF, PSD ve RAW desteği</td><td>Kısmi</td><td>Temel</td><td>46+ format</td></tr>"
                "</tbody></table>\n"
                "<h2>Çok sayıda fotoğrafı fareye dokunmadan yönetme ipuçları</h2>\n"
                "<p>Windows'ta fotoğraf ayıklarken alıştığınız seri ritmi Mac'te de kurabilirsiniz. Klasördeki yüzlerce tatil veya "
                "etkinlik karesini incelerken bir eliniz ok tuşlarında, diğer eliniz kısayollarda kaldığında hızınız belirgin biçimde artar:</p>\n"
                "<ul>"
                "<li><strong>Yan yana karşılaştırma (C / ⇧C):</strong> Birbirine benzeyen iki kareyi yan yana koymak için <kbd>C</kbd>, dört kare için <kbd>⇧C</kbd> tuşuna basın. Yakınlaştırma ve kaydırma tüm panellerde aynı anda hareket eder.</li>"
                "<li><strong>Görsel sırasını kilitleme:</strong> Finder'da isme, boyuta veya eklenme tarihine göre sıraladığınız düzeni Flipic Lens'te sağ üstteki <kbd>⇅</kbd> menüsünden birebir eşleştirebilirsiniz.</li>"
                "<li><strong>Fare yan tuşları ve izleme dörtgeni:</strong> Destekleyen farelerde ileri/geri yan tuşları da önceki ve sonraki fotoğrafa geçiş yapar. Alt film şeridini tekerlekle serbestçe kaydırıp aradığınız kareye tek tıkla atlayabilirsiniz.</li>"
                "</ul>\n"
                '<p>Önizleme uygulamasının neden bu şekilde çalıştığını görmek için <a href="/tr/guides/mac-preview-next-image/">Mac Önizleme\'de sonraki fotoğrafa geçme rehberine</a>, '
                'diğer ücretsiz alternatifler için <a href="/tr/guides/open-source-image-viewers-mac/">Mac açık kaynaklı fotoğraf görüntüleyiciler karşılaştırmasına</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te Windows benzeri fotoğraf görüntüleyici kurma",
                "steps": [
                    ("Flipic Lens'i kurun", "Ücretsiz ve Apple onaylı Mac uygulamasını indirip Uygulamalar klasörüne taşıyın."),
                    ("⌘I ile varsayılan yapın", "Finder'da bir .jpg dosyasında ⌘I açın, Şununla aç altından Flipic Lens seçip Tümünü Değiştir… tıklayın."),
                    ("Kısayollarla hızlı gezin", "← → ile klasörü gezin, tekerlekle veya 0 tuşuyla yakınlaştırın, ⌘⌫ ile Çöp Sepeti'ne taşıyın."),
                ],
            },
            "faq": [
                [
                    "Mac'te Windows Fotoğraflar'a en çok benzeyen ücretsiz uygulama hangisi?",
                    "Flipic Lens ücretsiz ve MIT lisansıyla açık kaynaklıdır. Tek bir fotoğrafa çift tıklayarak tüm klasörü ok tuşlarıyla gezmeyi, fare tekerleğiyle yakınlaştırmayı ve ⌘⌫ ile silmeyi destekler.",
                ],
                [
                    "Fotoğraf bakarken klavyeden nasıl silerim?",
                    "⌘⌫ (Command + Delete) kısayolu geçerli fotoğrafı Çöp Sepeti'ne taşır. Yanlışlıkla silerseniz ⌘Z ile anında geri alabilirsiniz.",
                ],
                [
                    "⌘I ile varsayılan uygulamayı değiştirmek fotoğraflarıma dokunur mu?",
                    "Hayır. Tümünü Değiştir… yalnızca o dosya uzantısının hangi programla açılacağını günceller; görsellerin içeriğine veya klasör yapısına dokunmaz.",
                ],
                [
                    "Uygulama hafif mi, bilgisayarı yavaşlatır mı?",
                    "Flipic Lens Apple Silicon ve Intel için yerel (universal) çalışır, katalog oluşturmaz ve yalnızca ihtiyaç duyduğunuzda EXIF (I) veya inceleme araçlarını açan sade bir arayüze sahiptir.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/batch-convert-heic-to-jpg-mac/",
            "title": "Mac'te Toplu HEIC'ten JPG'ye Dönüştürme (4 Kolay Yöntem)",
            "short": "Toplu HEIC'ten JPG'ye dönüştürme",
            "desc": "iPhone HEIC fotoğraflarını Mac'te toplu olarak JPG'ye çevirin: Finder Hızlı İşlemler, Önizleme, sips komutu ve Flipic Lens ⇧⌘C ile çevrimdışı.",
            "summary": "iPhone HEIC dosyalarını internete yüklemeden Mac'te toplu JPG yapmanın 4 yolu",
            "body": (
                "<p>iPhone fotoğrafları varsayılan olarak daha az yer kaplayan <strong>HEIC</strong> formatında kaydedilir. "
                "Ancak resmi web formları, eski yazılımlar veya bazı Windows bilgisayarlar hâlâ <strong>JPG</strong> dosyası ister. "
                "Özel fotoğraflarınızı çevrimiçi dönüştürücü sitelere yüklemek yerine Mac'inizde tamamen çevrimdışı çalışan dört güvenilir yöntem kullanabilirsiniz.</p>\n"
                "<h2>1. Finder Hızlı İşlemler (ek uygulama gerektirmeyen en hızlı yol)</h2>\n"
                "<ol>"
                "<li>Finder'da dönüştürmek istediğiniz HEIC dosyalarını seçin (<kbd>⌘A</kbd>).</li>"
                "<li>Sağ tıklayıp <strong>Hızlı İşlemler (Quick Actions) › Görseli Dönüştür (Convert Image)</strong> yolunu izleyin.</li>"
                "<li>Biçim olarak <strong>JPEG</strong> seçin, istediğiniz görsel boyutunu belirleyin ve meta veri koruma kutusunu ayarlayın.</li>"
                "<li><strong>JPEG'ye Dönüştür</strong> düğmesine basın. Yeni dosyalar aynı klasörde oluşturulur.</li>"
                "</ol>\n"
                "<p>Hızlıdır ama özel kalite yüzdesi, hedef dosya boyutu (MB) sınırı veya ayrı çıktı klasörü seçimi sunmaz.</p>\n"
                "<h2>2. Önizleme (Preview) ile toplu dışa aktarma</h2>\n"
                "<p>HEIC dosyalarını Önizleme'de açın, sol kenar çubuğunda <kbd>⌘A</kbd> ile tümünü seçin ve "
                "<strong>Dosya › Seçili Görüntüleri Dışa Aktar…</strong> menüsüne tıklayın. <strong>Seçenekler</strong> altından "
                "JPEG formatını ve kalite sürgüsünü ayarlayın. Az sayıda fotoğraf için pratiktir; yüzlerce dosyada yavaşlayabilir.</p>\n"
                "<h2>3. Terminal'de yerleşik sips komutu</h2>\n"
                "<p>Komut satırını seviyorsanız macOS ile birlikte gelen <code>sips</code> aracını doğrudan kullanabilirsiniz:</p>\n"
                "<pre><code>mkdir -p jpg_cikti\nfor f in *.HEIC *.heic; do\n  [ -f \"$f\" ] &amp;&amp; sips -s format jpeg -s formatOptions 85 \"$f\" --out \"jpg_cikti/${f%.*}.jpg\"\ndone</code></pre>\n"
                "<p>Bu komut mevcut klasördeki tüm HEIC dosyalarını %85 kalitede JPG'ye çevirir ve <code>jpg_cikti</code> alt klasörüne kaydeder.</p>\n"
                "<h2>4. Flipic Lens ⇧⌘C (en kapsamlı çevrimdışı araç)</h2>\n"
                f'<figure><img src="{SHOTS}convert.webp" alt="Format seçimi, kalite sürgüsü ve çıktı klasörü içeren Flipic Lens Toplu Dönüştürme penceresi" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>⇧⌘C ile tüm HEIC klasörünü ayrı bir hedef klasöre JPG olarak dönüştürün; kalite, boyut ve gizlilik ayarlarını tek ekranda yönetin.</figcaption></figure>\n"
                '<p>Ücretsiz <strong><a href="/tr/">Flipic Lens</a></strong> uygulamasında klasörü açıp <kbd>⇧⌘C</kbd> tuşlarına basın. '
                "<strong>Toplu Dönüştürme</strong> penceresi size şunları sunar:</p>\n"
                "<ul>"
                "<li><strong>Orijinal dosyalar güvende kalır:</strong> Tüm JPG kopyaları ayrı bir çıktı klasörüne yazılır, aynı adlı dosyaların üzerine yazılmaz.</li>"
                "<li><strong>Kalite, boyut ve MB sınırı:</strong> Uzun kenar piksel sınırını (1080/1600/2048 px) veya dosya başına maksimum MB hedefini belirleyebilirsiniz.</li>"
                "<li><strong>sRGB ve gizlilik temizliği:</strong> Web uyumlu sRGB renk profiline çevirin; dilerseniz GPS konumunu ve kamera seri numarasını ayrı ayrı temizleyin.</li>"
                "<li><strong>Tek adımda filigran ve EXIF çerçevesi:</strong> İsterseniz dışa aktarılan JPG kopyalarına otomatik filigran veya bilgi çerçevesi ekleyin.</li>"
                "</ul>\n"
                "<h2>Hangi HEIC → JPG yöntemini seçmelisiniz?</h2>\n"
                "<table><thead><tr><th>Yöntem</th><th>Kurulum</th><th>Özel kalite / MB sınırı</th><th>Ayrı çıktı klasörü</th></tr></thead><tbody>"
                "<tr><td>Finder Hızlı İşlemler</td><td>Gerekmez</td><td>Hayır (hazır boyutlar)</td><td>Hayır (aynı klasör)</td></tr>"
                "<tr><td>Önizleme Dışa Aktar</td><td>Gerekmez</td><td>Kalite var, MB sınırı yok</td><td>Evet</td></tr>"
                "<tr><td>Terminal sips komutu</td><td>Gerekmez</td><td>Kalite var, MB sınırı yok</td><td>Evet (komutla)</td></tr>"
                "<tr><td>Flipic Lens (⇧⌘C)</td><td>Ücretsiz uygulama</td><td>Evet (ikisi de var)</td><td>Evet (otomatik)</td></tr>"
                "</tbody></table>\n"
                "<p>İpucu: iPhone'dan Mac'e AirDrop ile fotoğraf aktarırken <em>Ayarlar › Fotoğraflar › Mac veya PC'ye Aktar</em> altında «Otomatik» seçeneği açıksa dosyalar zaten JPG olarak gelebilir. "
                "Eğer elinizde halihazırda yüzlerce HEIC dosyası varsa ⇧⌘C en düzenli ve kontrol edilebilir çözümdür.</p>\n"
                '<p>Sıkıştırma ve piksel boyutu ayarları için <a href="/tr/guides/batch-resize-compress-images-mac/">Mac\'te toplu yeniden boyutlandırma ve sıkıştırma rehberine</a> '
                've hatalı uzantı sorunları için <a href="/tr/guides/fix-wrong-image-extension-mac/">Mac\'te yanlış görsel uzantısını düzeltme rehberine</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Flipic Lens ile Mac'te toplu HEIC → JPG dönüştürme",
                "steps": [
                    ("Klasörü açın", "HEIC fotoğraflarının bulunduğu klasörü Flipic Lens ile açın."),
                    ("⇧⌘C ile Toplu Dönüştürme'yi başlatın", "Çıktı formatını JPEG olarak seçip kalite, boyut veya MB sınırı belirleyin."),
                    ("Çıktı klasörünü seçip çalıştırın", "İsteğe bağlı sRGB veya GPS temizliğini açıp tüm klasörü ayrı bir klasöre kaydedin."),
                ],
            },
            "faq": [
                [
                    "Uygulama kurmadan Mac'te HEIC'i JPG'ye çevirmenin en hızlı yolu nedir?",
                    "Finder'da fotoğrafları seçin, sağ tıklayın › Hızlı İşlemler › Görseli Dönüştür › JPEG seçeneğini kullanın. Basit ve hızlı dönüşümler için yeterlidir.",
                ],
                [
                    "HEIC'ten JPG'ye dönüştürürken kalite kaybı olur mu?",
                    "%85–92 kalite aralığında gözle görülür bir kayıp olmaz. Ayrıca orijinal HEIC dosyalarınız silinmeden olduğu gibi kalır.",
                ],
                [
                    "Flipic Lens ⇧⌘C çekim tarihini ve EXIF verilerini korur mu?",
                    "Evet. Pozlama ve tarih bilgileri korunur; paylaşmadan önce gizlemek isterseniz GPS ve seri numarası temizleme seçeneklerini açabilirsiniz.",
                ],
                [
                    "Çevrimiçi HEIC dönüştürücü yerine neden yerel yöntem kullanmalıyım?",
                    "İnternet siteleri özel fotoğraflarınızı uzak sunuculara yükler ve büyük klasörlerde yavaşlar. Yukarıdaki dört yöntemin tamamı Mac'inizde yerel ve gizli çalışır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/view-raw-files-mac/",
            "title": "Mac'te RAW Dosyalarını Açma: CR3, ARW, NEF, DNG ve XMP",
            "short": "Mac'te RAW (CR3/ARW/NEF/DNG) açma",
            "desc": "Mac'te kamera RAW dosyalarını (CR3, ARW, NEF, DNG) ok tuşlarıyla açın, %100 netlik kontrolü yapın, 1–5 yıldız XMP verin ve RAW+JPG yönetin.",
            "summary": "CR3/ARW/NEF/DNG dosyalarını anında gezin, %100 netlik kontrolü ve XMP yıldızlama yapın",
            "body": (
                "<p>Bir çekimden döndüğünüzde kartta yüzlerce <strong>Canon CR3/CR2</strong>, <strong>Sony ARW</strong>, "
                "<strong>Nikon NEF</strong>, <strong>Fujifilm RAF</strong> veya <strong>DNG</strong> dosyası sizi bekler. "
                "Bunları Önizleme ile tek tek açmak yavaştır; yalnızca bulanık kareleri ayıklamak için tüm klasörü Lightroom'a "
                "içe aktarmak ise uzun önizleme oluşturma süreleri gerektirir.</p>\n"
                f'<figure><img src="{SHOTS}inspect-suite-en.webp" alt="RGB histogram, taşma uyarısı, odak vurgulama ve AF noktası kutusu gösteren Flipic Lens RAW inceleme ekranı" '
                'loading="lazy" width="1440" height="900">'
                "<figcaption>Ücretsiz H/J/K/A inceleme araçlarıyla RAW dosyalarının pozlama ve netliğini içe aktarmadan kontrol edin.</figcaption></figure>\n"
                "<h2>Katalog olmadan 20'den fazla RAW formatında anında gezinme</h2>\n"
                '<p><strong><a href="/tr/">Flipic Lens</a></strong> klasörleri doğrudan sabit diskinizden, SD karttan veya '
                "exFAT harici diskten açar. RAW dosyalarının yalnızca ilk 4 MB'ından gömülü önizlemeyi okuyup Mac SSD'sinde "
                "500 MB'lık akıllı önbellek kullandığı için <kbd>←</kbd> <kbd>→</kbd> tuşlarıyla geçişler neredeyse anında gerçekleşir.</p>\n"
                "<h2>Hızlı RAW eleme ve netlik kontrolü iş akışı</h2>\n"
                "<ol>"
                "<li><strong>İmleç altında %100 yakınlaştırma (0):</strong> İmleci gözlerin üzerine getirip <kbd>0</kbd> tuşuna basılı tutun; tam o nokta %100 büyür. Tuşu bıraktığınızda tüm kareye geri dönersiniz.</li>"
                "<li><strong>Ücretsiz teknik katmanlar (H / J / K / A):</strong> Canlı histogram için <kbd>H</kbd>, aşırı pozlama/gölge taşma uyarısı için <kbd>J</kbd>, odak vurgulama (focus peaking) için <kbd>K</kbd> ve kameranın AF odak noktası için <kbd>A</kbd> tuşuna basın.</li>"
                "<li><strong>Seri çekimleri yan yana karşılaştırma:</strong> İki kareyi senkronize yakınlaştırmayla görmek için <kbd>C</kbd>, dört kare için <kbd>⇧C</kbd> tuşunu kullanın.</li>"
                "<li><strong>Standart XMP yıldız ve etiketler:</strong> <kbd>1</kbd>–<kbd>5</kbd> ile yıldız verin (tekrar basınca kaldırır), <kbd>6</kbd>–<kbd>9</kbd> ile renk etiketi atayın ve <kbd>P</kbd> ile favorilerinizi işaretleyin.</li>"
                "</ol>\n"
                "<h2>Lightroom Classic ve Capture One ile tam XMP uyumu</h2>\n"
                "<p>Flipic Lens orijinal RAW dosyalarınızı hiçbir zaman değiştirmez. Verdiğiniz 1–5 yıldız ve renk etiketleri, "
                "fotoğrafın yanına standart <code>.xmp</code> yan dosyası olarak kaydedilir. Klasörü Lightroom Classic, Adobe Bridge "
                "veya Capture One'a aktardığınızda tüm seçimleriniz otomatik görünür. Seçtiğiniz kareyi düzenleyicide açmak için "
                "<kbd>⌘E</kbd> kısayoluna basmanız yeterlidir.</p>\n"
                "<h2>RAW + JPG çiftlerini düzenli yönetme</h2>\n"
                "<p>Kameranız hem RAW hem JPG kaydediyorsa Flipic Lens aynı adlı dosyaları birlikte ele alır; 90° döndürme, "
                'temizlik ve silme işlemleri çifti korur. İsteğe bağlı <strong><a href="/tr/pro/">Pro</a></strong> sürümde '
                "çiftler tek fotoğraf olarak listelenir (<kbd>V</kbd> tuşuyla RAW ve JPG arasında geçiş yaparsınız).</p>\n"
                "<h2>Yaygın kamera RAW formatları ve pratik ipuçları</h2>\n"
                "<ul>"
                "<li><strong>Canon CR3 / CR2:</strong> Modern Canon EOS R serisi CR3 dosyalarında gömülü önizlemeler hızlı okunur; 90° döndürme yön etiketini yeniden kodlama yapmadan günceller.</li>"
                "<li><strong>Sony ARW ve Fujifilm RAF:</strong> Flipic Lens hem EXIF hem de Sony/Fujifilm MakerNotes alanlarını okuyarak kameranın AF odak noktası kutusunu <kbd>A</kbd> tuşuyla gösterebilir.</li>"
                "<li><strong>Nikon NEF ve Adobe DNG:</strong> Uzun pozlama veya yüksek ISO çekimlerinde <kbd>H</kbd> histogram ve <kbd>J</kbd> taşma uyarısıyla kurtarılabilir gölge ve parlak alanları saniyeler içinde ayırt edebilirsiniz.</li>"
                "<li><strong>Eleme sonrası hızlı teslim:</strong> Yıldızladığınız kareleri filtreleyip <kbd>⇧⌘E</kbd> ile ayrı bir klasöre kopyalayabilir veya <kbd>⇧⌘C</kbd> ile müşteriye göndermek üzere düşük boyutlu JPG önizlemelerine dönüştürebilirsiniz.</li>"
                "</ul>\n"
                '<p>Kamera, lens, ISO ve odak bilgilerini görmek için <a href="/tr/guides/view-exif-data-photo-info-mac/">Mac\'te EXIF verilerini görme rehberine</a> '
                've ok tuşlarıyla gezinme ipuçları için <a href="/tr/guides/mac-preview-next-image/">Mac Önizleme\'de sonraki fotoğrafa geçme rehberine</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te kamera RAW dosyalarını açma ve XMP ile eleme",
                "steps": [
                    ("Klasörü doğrudan açın", "CR3, ARW, NEF, RAF veya DNG dosyalarının bulunduğu klasörü Flipic Lens'te açın."),
                    ("Netlik ve pozlamayı kontrol edin", "← → ile gezin, 0 tuşuna basılı tutarak %100 bakın, H/J/K/A araçlarıyla pozu inceleyin."),
                    ("XMP yıldız verip düzenleyiciye gönderin", "1–5 ile yıldız verin, 6–9 ile etiketleyin ve ⌘E ile Lightroom veya Capture One'da açın."),
                ],
            },
            "faq": [
                [
                    "Flipic Lens hangi kamera RAW formatlarını destekliyor?",
                    "Canon (CR2, CR3), Sony (ARW), Nikon (NEF), Fujifilm (RAF), Adobe DNG, Olympus (ORF), Panasonic (RW2) ve Pentax (PEF) dahil 20'den fazla RAW formatını destekler.",
                ],
                [
                    "Verdiğim 1–5 yıldızlar Lightroom Classic'te görünür mü?",
                    "Evet. Derecelendirme ve renk etiketleri standart .xmp yan dosyasına yazıldığı için Lightroom Classic, Bridge ve Capture One tarafından doğrudan okunur.",
                ],
                [
                    "Harici diskteki veya SD karttaki büyük RAW klasörleri yavaş açılır mı?",
                    "Hayır. Flipic Lens önizleme için RAW dosyasının yalnızca ilk 4 MB'ını okur ve Mac'inizin dahili SSD'sinde 500 MB'a kadar önbellek tutar.",
                ],
                [
                    "RAW dosyalarını açıp XMP yıldız vermek ücretli mi?",
                    "Hayır. RAW görüntüleme, %100 imleç yakınlaştırma, H/J/K/A inceleme araçları ve XMP yıldızlama tamamen ücretsizdir. RAW+JPG çiftlerini tek kare olarak birleştirme özelliği Pro kapsamındadır.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/tr/guides/fix-wrong-image-extension-mac/",
            "title": "Mac'te Yanlış Görsel Uzantısını Düzeltme (JPG Önizleme)",
            "short": "Yanlış görsel uzantısını düzeltme",
            "desc": "Finder'da önizlemesi görünmeyen JPG dosyaları aslında PNG veya WebP mi? Yanlış uzantılı görselleri Mac'te ücretsiz tespit edip toplu düzeltin.",
            "summary": "Önizlemesi bozulan PNG/WebP dosyalarını ücretsiz tespit edip toplu düzeltin",
            "body": (
                "<p>İnternetten indirdiğiniz veya mesajla aldığınız bir <code>.jpg</code> dosyası <strong>Finder'da boş simge</strong> "
                "olarak görünüyor, Önizleme açılmıyor ya da Photoshop <em>“Could not complete your request because an unknown or invalid JPEG marker type is found”</em> "
                "hatası mı veriyor? Bu durumun en yaygın nedeni, dosyanın aslında <strong>PNG, WebP veya AVIF</strong> olmasına rağmen "
                "yanlışlıkla <code>.jpg</code> uzantısıyla kaydedilmiş olmasıdır.</p>\n"
                "<h2>Yanlış uzantı Finder önizlemesini neden bozar?</h2>\n"
                "<p>Finder ve pek çok düzenleyici, dosyayı hangi çözücüyle okuyacağına yalnızca uzantısına bakarak karar verir. "
                "JPEG çözücüsü bir WebP veya PNG dosyasının başlık verisini (magic bytes) okuduğunda hata verir ve küçük resim "
                "(thumbnail) oluşturulamaz. Fotoğrafınız bozuk değildir; yalnızca dosya uzantısı gerçek biçimiyle uyuşmamaktadır.</p>\n"
                "<h2>Yöntem 1: Terminal ile tek tek kontrol etme</h2>\n"
                "<p>Az sayıda dosya için Terminal'i açıp <code>file</code> komutunun ardından dosyayı pencereye sürükleyebilirsiniz:</p>\n"
                "<pre><code>file ~/Downloads/acilmayan-foto.jpg</code></pre>\n"
                "<p>Çıktıda <code>PNG image data</code> veya <code>Web/P image</code> yazıyorsa dosya uzantısını elle "
                "<code>.png</code> ya da <code>.webp</code> olarak değiştirdiğinizde Finder önizlemesi düzelir. Ancak yüzlerce "
                "dosyalık bir klasörde bunu tek tek yapmak çok zaman alır.</p>\n"
                "<h2>Yöntem 2: Flipic Lens ile ücretsiz toplu tespit ve düzeltme</h2>\n"
                '<p><strong><a href="/tr/">Flipic Lens</a></strong> dosyaları uzantıya değil gerçek ikili içeriğine göre okuduğu için '
                "yanlış uzantılı görselleri de sorunsuz gösterir. Ayrıca tüm klasörü ücretsiz olarak tarayıp düzeltebilir:</p>\n"
                "<ol>"
                "<li>Sorunlu görsellerin bulunduğu klasörü Flipic Lens'te açın. Uyumsuz bir uzantı algılandığında uygulama sizi bilgilendirir.</li>"
                "<li>Menü çubuğundan <strong>Araçlar › Yanlış Uzantıları Düzelt…</strong> seçeneğini açın.</li>"
                "<li>Flipic Lens tüm klasörü milisaniyeler içinde tarar ve her dosyanın mevcut uzantısını (ör. <code>.jpg</code>) gerçek formatıyla (ör. <code>.png</code> / <code>.webp</code>) yan yana listeler.</li>"
                "<li>İhtiyacınıza göre <strong>kayıpsız yeniden adlandır</strong> (gerçek uzantıya çevir) veya <strong>gerçek JPEG'e dönüştür</strong> seçeneğini uygulayın.</li>"
                "</ol>\n"
                "<h2>Yeniden adlandırmak mı, gerçek JPEG'e dönüştürmek mi?</h2>\n"
                "<table><thead><tr><th>Kullanım senaryosu</th><th>Önerilen işlem</th><th>Neden?</th></tr></thead><tbody>"
                "<tr><td>Sadece görüntüleme, arşiv veya Photoshop</td><td>Gerçek uzantıya yeniden adlandır</td><td>Anında tamamlanır, yeniden sıkıştırma ve kalite kaybı yoktur</td></tr>"
                "<tr><td>Yalnızca JPEG kabul eden web formları</td><td>Gerçek JPEG'e dönüştür</td><td>Her sistemin okuduğu standart JPEG dosyası oluşturur</td></tr>"
                "<tr><td>Şeffaf arka planlı görseller (gerçekte PNG)</td><td>.png olarak yeniden adlandır</td><td>JPEG formatı şeffaflığı (alpha kanalı) desteklemez</td></tr>"
                "</tbody></table>\n"
                "<h2>Bu sorun en sık nereden kaynaklanır?</h2>\n"
                "<p>Yanlış uzantılı görseller genellikle birkaç tanıdık durumdan doğar:</p>\n"
                "<ul>"
                "<li><strong>Web tarayıcıları ve CDN'ler:</strong> Pek çok site görselleri hız için WebP veya AVIF olarak sunar; ancak bazı eski indirme eklentileri ya da «Farklı Kaydet» alışkanlıkları dosyayı yine <code>.jpg</code> adıyla kaydeder.</li>"
                "<li><strong>Mesajlaşma uygulamaları ve e-posta ekleri:</strong> Farklı platformlardan gelen görsellerin dosya adı yeniden yazılırken gerçek biçim başlığı korunur fakat uzantı bozulabilir.</li>"
                "<li><strong>Otomatik dışa aktarma betikleri:</strong> Yanlış uzantı sabiti kullanan küçük araçlar PNG çıktılarını <code>.jpg</code> adıyla diske yazabilir; bu da Finder önizlemelerinin topluca kaybolmasına yol açar.</li>"
                "</ul>\n"
                "<p>Flipic Lens ile bu uyumsuzlukları düzenli olarak tarayıp tek seferde düzelttiğinizde hem Finder'da küçük resimler anında geri gelir hem de Photoshop, Figma ve web formlarında hata almazsınız.</p>\n"
                '<p>Düzeltme sonrası toplu format dönüşümü için <a href="/tr/guides/batch-convert-heic-to-jpg-mac/">Mac\'te toplu HEIC → JPG dönüştürme rehberine</a> '
                'veya boyut küçültme için <a href="/tr/guides/batch-resize-compress-images-mac/">Mac\'te toplu yeniden boyutlandırma ve sıkıştırma rehberine</a> göz atabilirsiniz.</p>'
            ),
            "howto": {
                "name": "Mac'te yanlış uzantılı görselleri toplu düzeltme",
                "steps": [
                    ("Klasörü Flipic Lens ile açın", "Finder'da önizlemesi görünmeyen JPG dosyalarının klasörünü açın."),
                    ("Araçlar › Yanlış Uzantıları Düzelt… açın", "Uygulama tüm dosyaların gerçek ikili formatını saniyeler içinde tarayıp listeler."),
                    ("Düzeltme yöntemini seçin", "Kayıpsız şekilde doğru uzantıya (.png/.webp) yeniden adlandırın veya gerçek JPEG'e dönüştürün."),
                ],
            },
            "faq": [
                [
                    "Dosya uzantısını .jpg'den .png veya .webp'ye değiştirmek görseli bozar mı?",
                    "Hayır. Dosya zaten gerçekte PNG veya WebP ise uzantıyı düzeltmek yalnızca Finder ve Photoshop'un doğru çözücüyü kullanmasını sağlar; piksel verisine dokunulmaz.",
                ],
                [
                    "Photoshop neden invalid JPEG marker type hatası verir?",
                    "Bu hata çoğunlukla .jpg adıyla kaydedilmiş dosyanın gerçekte WebP, PNG veya HEIC formatında olmasından kaynaklanır.",
                ],
                [
                    "Flipic Lens'teki Yanlış Uzantıları Düzelt aracı ücretsiz mi?",
                    "Evet. Klasörü taramak, gerçek formatı tespit etmek, kayıpsız yeniden adlandırmak ve gerçek JPEG'e dönüştürmek tamamen ücretsiz ve çevrimdışıdır.",
                ],
                [
                    "Yanlışlıkla .jpg yapılmış HEIC veya GIF dosyaları da bulunur mu?",
                    "Evet. Flipic Lens dosyaların ikili imzasını (magic bytes) kontrol ettiği için JPG, PNG, WebP, GIF, HEIC, AVIF ve TIFF uyumsuzluklarını eksiksiz yakalar.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
    ]

    return {
        "code": "tr",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES_HUB": GUIDES_HUB,
        "GUIDES": GUIDES,
    }
