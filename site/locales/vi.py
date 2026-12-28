"""Vietnamese (vi) lite locale pack for Flipic Lens."""


def get_locale(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    store_former = f" (từng phát hành dưới tên {STORE_NAME})" if STORE_NAME else ""
    T = {
        "lang": "vi",
        "home": "/vi/",
        "features": "Tính năng",
        "guides": "Hướng dẫn",
        "faq": "FAQ",
        "other": "English",
        "download": "Tải miễn phí cho Mac",
        "github_alt": (
            'hoặc tải từ <a href="{gh}/releases/latest">GitHub</a> hoặc '
            '<a href="{store}">Mac App Store</a> (cài từ Store? '
            '<a href="{review}">để lại đánh giá</a>)'
        ),
        "facts": [
            "Miễn phí & mã nguồn mở",
            f"Dung lượng khoảng {SIZE}",
            "macOS 12 trở lên",
            "Apple Silicon & Intel",
            "Đã được Apple chứng thực",
            "Không cần tài khoản",
        ],
        "phone": (
            "Flipic Lens là ứng dụng dành cho Mac nên không thể cài trên điện thoại. "
            "Hãy sao chép địa chỉ trang này và mở trên trình duyệt của Mac."
        ),
        "phone_btn": "Sao chép flipic.app",
        "phone_done": "Đã sao chép. Dán trên máy Mac của bạn.",
        "crumbs_home": "Flipic Lens",
        "crumbs_guides": "Hướng dẫn",
        "updated": f"Cập nhật {UPDATED}",
        "cta": (
            "Flipic Lens là trình xem ảnh miễn phí, mã nguồn mở và nhanh nhẹ cho Mac: "
            "nhấp đúp vào bất kỳ ảnh nào và lướt cả thư mục bằng phím mũi tên."
        ),
        "related": "Hướng dẫn khác",
        "footer_credit": (
            "Ảnh minh họa trong giao diện lấy từ Wikimedia Commons (CC0): "
            "Santorini bởi Aidan Meyer và Anthony Delanoix, Hồ Bled bởi Aleš Krivec, "
            "Hallstatt bởi Fineas Anton và Martin Horák, Iceland bởi Alexandre Godreau, "
            "Yosemite bởi John Salzarulo và Yangshuo bởi Manon Boyer."
        ),
        "footer_line": "Flipic Lens {v} · Giấy phép MIT · trước đây là PixDeck",
        "src": "Mã nguồn",
        "feedback": "Góp ý",
        "releases": "Nhật ký phiên bản",
        "privacy": "Quyền riêng tư",
        "terms": "Điều khoản",
        "og_locale": "vi_VN",
        "skip": "Chuyển đến nội dung chính",
        "gh_label": "Gắn sao Flipic Lens trên GitHub",
        "brew": "Hoặc qua Homebrew: ",
        "stage_label": "Bản trình diễn sản phẩm",
        "tab_reel": "▶ Video 42 giây",
        "tab_deck": "← → Thử phím mũi tên (8 ảnh)",
        "reel_meta": (
            "Demo thực tế 42 giây: duyệt ảnh RAW tức thì, giữ phím 0 để soi nét 100%, "
            "công cụ miễn phí H/J/K/A, Chế độ dọn dẹp phát hiện nhắm mắt, Bàn làm việc Pro, "
            "màu phim/LUT và khung EXIF (bật âm thanh ở góc dưới bên phải để nghe tiếng phím bấm)."
        ),
        "video_name": "Flipic Lens: video 42 giây (trình xem ảnh Mac, lọc RAW, 24 bộ lọc & ghép ảnh)",
        "video_desc": (
            "Bản trình diễn 42 giây: nhấp đúp và lướt hơn 20 định dạng RAW máy ảnh, "
            "giữ phím 0 để soi nét 100%, chấm 1–5 sao chuẩn XMP cho Lightroom, "
            "dùng công cụ soi miễn phí H/J/K/A, Chế độ dọn dẹp cục bộ, Bàn làm việc Pro so sánh nhiều ảnh, "
            "màu phim/LUT và khung thông tin EXIF."
        ),
        "updated_prefix": "Cập nhật ",
        "wm_tail": " và đóng dấu bản quyền",
        "media_lang": "vi",
        "pro_path": "/vi/pro/",
        "guides_hub_path": "/vi/guides/",
        "changelog_path": "/en/changelog/",
        "legal_prefix": "/en",
        "all_guides_link": "Xem tất cả 12 hướng dẫn →",
        "lang_aria": "Chọn ngôn ngữ",
        "app_features": [
            "Mở trực tiếp thư mục ảnh và hơn 46 định dạng kể cả RAW bằng phím mũi tên, không cần nhập thư viện",
            "Giữ phím 0 để phóng to 100% tại vị trí con trỏ; nhấn C và ⇧C để so sánh đồng bộ 2 hoặc 4 ảnh",
            "Chấm 1–5 sao và gắn nhãn màu chuẩn XMP (tương thích Lightroom Classic và Capture One)",
            "Công cụ kiểm tra kỹ thuật miễn phí: H biểu đồ sáng, J cảnh báo cháy sáng, K vùng nét (focus peaking), A điểm lấy nét AF",
            "Chế độ dọn dẹp ngoại tuyến giúp gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và bị mờ",
            "Bộ nhớ đệm 500 MB trên SSD trong máy giúp duyệt ổ cứng ngoài nhanh hơn và quét nhanh 4 MB đầu file RAW",
            "Khung EXIF, đổi tên hàng loạt theo mẫu EXIF, chuyển đổi định dạng, đóng dấu bản quyền, ghép ảnh và in nhiều ảnh",
            "Pro tùy chọn: Bàn làm việc dạng lưới, phóng to thẳng vào mắt, lọc theo danh sách khách chọn và LUT 3D .cube",
        ],
    }

    HOME = {
        "title": "Flipic Lens: trình xem ảnh Mac miễn phí, nhanh và nhẹ",
        "desc": (
            "Trình xem ảnh Mac miễn phí, nhanh nhẹ: phím mũi tên, 46+ định dạng, xem EXIF (I), "
            "chép chữ, ghép ảnh, in nhiều ảnh — và lọc RAW/Lightroom."
        ),
        "eyebrow": "Trình xem ảnh Mac miễn phí, nhanh và nhẹ",
        "h1": "Trình xem ảnh trên Mac<br>đúng nghĩa phải thế",
        "lede": (
            "Flipic Lens là trình xem ảnh miễn phí, nhanh và nhẹ dành cho Mac. "
            "Nhấp đúp vào bất kỳ bức ảnh nào và duyệt cả thư mục bằng phím mũi tên trên hơn 46 định dạng "
            "(JPG, PNG, HEIC, WebP, AVIF, PSD và hơn 20 định dạng RAW). Nhấn I để xem thông số EXIF, sao chép chữ trực tiếp "
            "từ ảnh, tạo ảnh ghép, in nhiều ảnh trên một trang — và khi cần lọc ảnh RAW, bạn có sẵn chấm sao XMP cho Lightroom."
        ),
        "deck_hint": "Dùng phím ← → trên bàn phím, hoặc nhấp vào ảnh.",
        "deck_alt": "Flipic Lens hiển thị ảnh thứ {n} trong thư mục",
        "prev": "Ảnh trước",
        "next": "Ảnh tiếp theo",
        "features": [
            [
                "filmstrip.webp",
                "Dải ảnh thu nhỏ phía dưới và mũi tên chuyển ảnh trong Flipic Lens",
                "Lướt cả thư mục mà không cần nhập ảnh",
                "<p>Nhấp đúp vào bất kỳ ảnh nào trong Finder rồi nhấn <kbd>→</kbd> để sang ảnh tiếp theo hoặc <kbd>←</kbd> để quay lại. "
                "Nhấp vào <kbd>⇅</kbd> ở góc trên bên phải (hoặc chuột phải › Sắp xếp theo) để đổi tức thì giữa Giống Finder, Tên, Ngày chụp, Ngày thêm, Dung lượng hay Đánh giá; "
                "cuộn tự do trên dải ảnh phía dưới bằng trackpad hoặc con lăn chuột, và dùng nút hông của chuột để lật ảnh.</p>"
                "<p>Những ảnh kế tiếp được nạp sẵn ở nền. Với ổ cứng ngoài hoặc thẻ SD định dạng exFAT, ảnh xem trước được lưu tạm vào SSD trong máy "
                "nên mỗi lần mở lại hay cắm lại đều lướt mượt như trên ổ cứng nội bộ. Nhấn <kbd>Space</kbd> để vừa khít cửa sổ theo đúng tỷ lệ ảnh.</p>",
            ],
            [
                "zoom.webp",
                "Giữ phím 0 để phóng to 100% kiểm tra độ nét tại vị trí con trỏ",
                "Phóng to 100% tại đúng điểm bạn cần soi",
                "<p>Di chuột đến khuôn mặt, đôi mắt hoặc chi tiết kiến trúc rồi giữ phím <kbd>0</kbd> để phóng to đúng tỷ lệ 100% ngay tại con trỏ. "
                "Thả phím ra là ảnh tự thu về vừa khít cửa sổ — thao tác nhanh hơn nhiều so với cuộn chuột rồi kéo tìm vị trí.</p>"
                "<p>Nhấn <kbd>C</kbd> để đặt 2 ảnh cạnh nhau hoặc <kbd>⇧C</kbd> để so sánh 4 ảnh cùng lúc. Phóng to và kéo rê luôn đồng bộ trên tất cả các khung hình, "
                "giúp bạn chọn ra tấm nét nhất trong loạt ảnh chụp liên tiếp chỉ trong vài giây.</p>",
            ],
            [
                "inspect-suite-en.webp",
                "Các lớp kiểm tra miễn phí trong Flipic Lens: biểu đồ sáng, cảnh báo cháy sáng, vùng nét và điểm AF",
                "Kiểm tra độ phơi sáng và lấy nét ngay trong trình xem",
                "<p>Bốn lớp kiểm tra kỹ thuật được tích hợp sẵn và hoàn toàn miễn phí: <kbd>H</kbd> hiện biểu đồ sáng (histogram), "
                "<kbd>J</kbd> cảnh báo vùng cháy sáng/bết tối, <kbd>K</kbd> tô nổi vùng nét (focus peaking) và <kbd>A</kbd> hiển thị điểm lấy nét AF mà máy ảnh đã ghi lại.</p>"
                "<p>Tất cả hoạt động tức thì trên ảnh JPG, HEIC lẫn RAW mà không cần chờ mở phần mềm hậu kỳ nặng nề.</p>",
            ],
            [
                "settings-en.webp",
                "Cài đặt Flipic Lens: tăng tốc ổ cứng ngoài, phím tắt và tùy chọn hiển thị",
                "Nhanh nhẹ cả trên ổ cứng ngoài và thư viện lớn",
                "<p>Flipic Lens chạy tự nhiên trên cả Apple Silicon lẫn Intel, mở thư mục hàng chục nghìn ảnh gần như tức thì nhờ cơ chế quét nhanh và bộ nhớ đệm SSD cục bộ 500 MB.</p>"
                "<p>Mọi thứ đều tối giản, không quảng cáo, không tạo file cơ sở dữ liệu rác trong thư mục ảnh gốc của bạn. "
                "Bạn cũng có thể đặt Flipic Lens làm trình xem ảnh mặc định chỉ với một cú nhấp.</p>",
            ],
            [
                "cleanup-en.webp",
                "Chế độ dọn dẹp ngoại tuyến: gom nhóm ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và bị mờ",
                "Dọn ảnh thừa hoàn toàn ngoại tuyến",
                "<p>Nhấn <kbd>⇧⌘K</kbd> để mở Chế độ dọn dẹp ngay trên máy của bạn. Ứng dụng tự động phân tích và gom các loạt ảnh chụp liên tiếp, "
                "ảnh giống hệt nhau, ảnh bị rung mờ và ảnh có người nhắm mắt để bạn duyệt lại nhanh chóng trước khi đưa vào Thùng rác.</p>"
                "<p>Không có bức ảnh nào bị gửi lên máy chủ hay đám mây — mọi xử lý AI đều diễn ra cục bộ trên Mac.</p>",
            ],
            [
                "exif.webp",
                "Bảng thông tin ảnh (nhấn I) hiển thị EXIF, ống kính, số lần chụp, ICC và tiêu đề IPTC",
                "Nhấn I để xem đầy đủ thông tin ảnh và EXIF",
                "<p>Nhấn <kbd>I</kbd> để mở bảng Thông tin ảnh nổi ngay trên trình xem: tiêu đề và chú thích IPTC, máy ảnh, ống kính, khẩu độ, tốc độ màn trập, ISO, "
                "tiêu cự, cấu hình màu ICC, vị trí GPS (nếu có) và thậm chí cả số lần chụp (shutter count) hay số seri thân máy khi file hỗ trợ.</p>"
                "<p>Mọi thông số đọc trực tiếp từ file gốc, giúp bạn kiểm tra nhanh ảnh mà không cần mở ứng dụng chuyên dụng.</p>",
            ],
            [
                "exif-frame-en.webp",
                "Xuất ảnh kèm khung viền hiển thị thông số EXIF và logo máy ảnh",
                "Tạo khung thông số EXIF đẹp mắt để chia sẻ",
                "<p>Chọn một hoặc nhiều ảnh rồi thêm khung viền EXIF thanh lịch để đăng lên mạng xã hội hoặc portfolio: tên máy ảnh, ống kính, thông số phơi sáng và ngày chụp "
                "đều được điền tự động từ siêu dữ liệu của ảnh gốc.</p>"
                "<p>Bạn có thể tùy chỉnh màu nền, khoảng cách lề, phông chữ và xem trước kết quả ngay trước khi xuất bản sao mới.</p>",
            ],
        ],
        "film_feature": [
            "film-en.webp",
            "Áp thử màu phim và file LUT 3D .cube trực tiếp trên ảnh trong Flipic Lens",
            "Xem trước màu phim và LUT 3D ngay khi duyệt ảnh",
            "<p>Thử nhanh các giả lập màu phim tích hợp sẵn trực tiếp trên ảnh đang xem để hình dung tông màu trước khi hậu kỳ. "
            "Ảnh gốc không bao giờ bị ghi đè — bạn chỉ cần bật hoặc tắt để so sánh.</p>"
            "<p>Bản Pro mở thêm 8 phong cách phim cổ điển khác cùng khả năng nạp file LUT 3D định dạng <code>.cube</code> của riêng bạn "
            "để xem trước và xuất ảnh hàng loạt đồng bộ.</p>",
        ],
        "wm_feature": [
            "wm-editor-en.webp",
            "Cửa sổ đóng dấu bản quyền của Flipic Lens: xem trước dấu chữ lặp chéo trên ảnh mẫu",
            "Đóng dấu bản quyền cho bản sao xuất ra",
            "<p>Cần gửi bản sao giấy tờ tùy thân hoặc ảnh mẫu cho khách hàng duyệt? Thêm dấu bản quyền ngay khi xuất: "
            "dùng chữ hoặc hình ảnh (logo), lặp chéo toàn ảnh hoặc đặt cố định ở 9 vị trí tùy chọn, chỉnh được kích thước, độ mờ, màu sắc và góc xoay.</p>"
            "<p>Có sẵn 3 mẫu khởi đầu: Chỉ dùng để xác minh, Bản xem thử và Chữ ký. Nội dung chữ hỗ trợ đánh số tự động <code>{index}</code> cho bộ ảnh gửi khách, "
            "và bạn có thể nhập một dòng ghi chú nhanh cho riêng lần xuất đó mà không làm thay đổi mẫu đã lưu.</p>"
            "<p>Dùng ngay trong Xuất thành (⌘S), Chuyển đổi định dạng hàng loạt, hoặc Tệp › Xuất kèm dấu bản quyền…. Ảnh gốc luôn được giữ nguyên.</p>",
        ],
        "more_title": "Còn nhiều công cụ thiết thực khác",
        "more": [
            ["Chọn và sao chép chữ trong ảnh (miễn phí)", "Văn bản trong ảnh được nhận diện ngoại tuyến ngay khi mở: kéo chuột bôi đen và nhấn ⌘C để sao chép."],
            ["Ghép ảnh dạng lưới và tự do (Collage Studio)", "Chọn nhiều ảnh và sắp xếp thành bố cục lưới cân đối hoặc kéo thả tự do, chỉnh khe hở, bo góc và màu nền."],
            ["Nối ảnh dọc hoặc ngang thành dải dài", "Gộp ảnh chụp màn hình hoặc bộ ảnh kể chuyện thành một tấm duy nhất chỉ trong vài giây."],
            ["In nhiều ảnh trên một trang / Contact Sheet", "Xếp nhiều ảnh vào cùng một tờ giấy A4/Letter hoặc xuất PDF dạng bảng mục lục kèm tên file."],
            ["Đổi định dạng hàng loạt (HEIC sang JPG, PNG, WebP…)", "Chuyển cả thư mục ảnh sang định dạng nhẹ hơn, chỉnh chất lượng và giữ hoặc xóa EXIF."],
            ["Thu nhỏ và nén ảnh hàng loạt", "Giảm kích thước theo cạnh dài hoặc dung lượng mục tiêu để gửi email, đăng web nhanh gọn."],
            ["Đổi tên hàng loạt theo mẫu EXIF", "Tự động đặt tên theo ngày chụp, tên máy ảnh, ống kính hoặc số thứ tự mà không sợ trùng lặp."],
            ["Xóa siêu dữ liệu nhạy cảm trước khi chia sẻ", "Gỡ tọa độ GPS, tên máy và lịch sử chỉnh sửa chỉ bằng một bước trước khi gửi ảnh công khai."],
            ["Chấm 1–5 sao và nhãn màu chuẩn XMP", "Mọi đánh giá được ghi vào file sidecar XMP chuẩn để Lightroom Classic và Capture One đọc ngay lập tức."],
            ["Lọc nhanh theo sao, nhãn màu và loại file", "Ẩn ngay ảnh rác hoặc chỉ hiện ảnh 3 sao trở lên, chỉ RAW hoặc chỉ JPG."],
            ["So sánh ảnh trước / sau và nhiều khung hình", "Đặt 2 hoặc 4 ảnh (lên tới 9 ảnh trên Bàn làm việc Pro) cạnh nhau với phóng to và kéo rê đồng bộ."],
            ["Chuyển đổi nhanh sang Lightroom hoặc Photoshop", "Nhấn ⌘E để mở ngay những ảnh đã chấm chọn trong trình chỉnh sửa yêu thích."],
            ["Hỗ trợ hơn 46 định dạng ảnh phổ biến & chuyên nghiệp", "Từ JPG, PNG, HEIC, GIF, WebP, AVIF, TIFF, PSD, ICO, ICNS đến hơn 20 định dạng RAW của Sony, Canon, Nikon, Fujifilm, Leica…"],
            ["Xem ảnh HDR và trình chiếu toàn màn hình", "Hỗ trợ dải tương phản động rộng (EDR/HDR) trên màn hình Mac đời mới cùng chế độ slideshow mượt mà."],
            ["Phát hiện sai phần mở rộng file", "Tự nhận diện đúng định dạng thật của file ngay cả khi đuôi .jpg/.png/.webp bị đặt nhầm."],
            ["Tăng tốc ổ cứng ngoài và thẻ SD", "Bộ nhớ đệm 500 MB trên SSD trong máy giúp duyệt lại thư mục lớn trên ổ exFAT mượt mà."],
            ["Chế độ dọn dẹp phát hiện nhắm mắt & ảnh mờ", "Phân tích cục bộ 100%, không cần mạng, gom nhanh loạt chụp liên tiếp để xóa gọn."],
            ["Khung viền thông số EXIF", "Tạo khung chữ trắng/đen tinh tế kèm thông tin máy ảnh, ống kính và khẩu/tốc/ISO."],
            ["Đóng dấu bản quyền hàng loạt", "Chèn chữ hoặc logo bảo vệ ảnh mẫu và giấy tờ tùy thân khi xuất bản sao."],
            ["Hoạt động hoàn toàn ngoại tuyến, không cần tài khoản", "Không đăng nhập, không tải ảnh lên đám mây, không theo dõi hành vi xem ảnh."],
            ["Nhẹ, mã nguồn mở (giấy phép MIT)", f"Gói cài chỉ khoảng {SIZE}, có thể kiểm tra mã nguồn trực tiếp trên GitHub."],
            ["Hỗ trợ phím tắt giống Windows & macOS", "Lướt ảnh bằng mũi tên, xóa bằng ⌘⌫, xoay bằng R/L, vừa màn hình bằng Space."],
            ["Hỗ trợ nút hông của chuột và cuộn trackpad", "Lật ảnh bằng một tay cực kỳ thoải mái khi duyệt hàng trăm bức ảnh du lịch hoặc sự kiện."],
            ["Hỗ trợ nhiều ngôn ngữ", "Giao diện gọn gàng, rõ ràng, dễ làm quen ngay từ lần mở đầu tiên."],
            ["Cập nhật qua Homebrew hoặc bản tải trực tiếp", "Cài nhanh từ flipic.app, GitHub Releases, Mac App Store hoặc `brew install --cask`."],
        ],
        "vs_title": "So với ứng dụng Preview mặc định trên Mac",
        "vs_head": ["Tính năng", "Preview (macOS)", "Flipic Lens"],
        "vs": [
            ["Lướt ảnh bằng phím mũi tên", "Không (phải chọn tất cả trước)", "Có, nhấp đúp 1 ảnh là lướt cả thư mục"],
            ["Xem hơn 46 định dạng (WebP, AVIF, PSD, RAW…)", "Hạn chế một số định dạng", "Đầy đủ, kèm hơn 20 định dạng RAW"],
            ["Kiểm tra nét 100%, biểu đồ sáng, focus peaking", "Không", "Có sẵn miễn phí (0 / H / J / K / A)"],
            ["Xem EXIF đầy đủ, số lần chụp, ICC", "Cơ bản trong cửa sổ Inspector", "Bảng nổi nhấn I, đầy đủ IPTC & shutter count"],
            ["Ghép ảnh, in nhiều ảnh, đóng dấu bản quyền", "Rất hạn chế", "Tích hợp sẵn, không làm hỏng ảnh gốc"],
            ["Chấm sao chuẩn XMP cho Lightroom", "Không", "Có (1–5 sao & nhãn màu)"],
        ],
        "keys_title": "Phím tắt thường dùng",
        "keys": [
            ["← →", "Ảnh trước / ảnh tiếp theo"],
            ["Giữ 0", "Phóng to 100% tại vị trí con trỏ"],
            ["Space", "Vừa khít cửa sổ theo tỷ lệ ảnh"],
            ["I", "Mở / đóng bảng thông tin EXIF & IPTC"],
            ["H / J / K / A", "Biểu đồ sáng / cháy sáng / vùng nét / điểm AF"],
            ["C / ⇧C", "So sánh đồng bộ 2 ảnh / 4 ảnh"],
            ["1 – 5", "Chấm 1 đến 5 sao (chuẩn XMP)"],
            ["R / L", "Xoay phải / xoay trái"],
            ["⇧⌘K", "Mở Chế độ dọn dẹp (trùng, mờ, nhắm mắt)"],
            ["⇧⌘C", "Chuyển đổi định dạng hàng loạt"],
            ["⌘S", "Xuất ảnh (tùy chọn khung EXIF / dấu bản quyền)"],
            ["⌘E", "Mở ảnh đã chọn trong Lightroom / Photoshop"],
            ["⌘⌫", "Chuyển ảnh vào Thùng rác"],
            ["⌘F", "Toàn màn hình / trình chiếu"],
        ],
        "guides_title": "Hướng dẫn thực tế cho người dùng Mac",
        "faq": [
            [
                "Flipic Lens có thực sự miễn phí không?",
                "Có. Các tính năng xem ảnh bằng phím mũi tên, hỗ trợ 46+ định dạng, xem EXIF (I), sao chép chữ từ ảnh, chấm sao XMP, ghép ảnh, in nhiều ảnh, khung EXIF, đóng dấu bản quyền và Chế độ dọn dẹp đều miễn phí và mã nguồn mở (giấy phép MIT). Bản Pro tùy chọn chỉ dành cho người cần lọc ảnh chuyên sâu với số lượng lớn.",
            ],
            [
                "Có cần nhập ảnh vào thư viện như Photos hay Lightroom không?",
                "Không. Flipic Lens mở trực tiếp thư mục ảnh trên ổ cứng hoặc thẻ SD của bạn. Không tạo thư viện khổng lồ, không di chuyển hay sao chép ảnh gốc.",
            ],
            [
                "Tại sao Preview trên Mac không cho nhấn phím mũi tên để xem ảnh kế tiếp?",
                "Mặc định Preview chỉ mở duy nhất file bạn nhấp đúp nên không biết các ảnh còn lại trong thư mục. Bạn phải bôi đen tất cả hoặc dùng Quick Look (Space). Với Flipic Lens, chỉ cần nhấp đúp 1 ảnh là lướt được toàn bộ thư mục.",
            ],
            [
                "Ứng dụng có hỗ trợ ảnh RAW máy ảnh không?",
                "Có. Flipic Lens hỗ trợ hơn 20 định dạng RAW phổ biến như ARW (Sony), CR2/CR3 (Canon), NEF (Nikon), RAF (Fujifilm), DNG, ORF, RW2, PEF… và đọc rất nhanh cả trên ổ cứng ngoài.",
            ],
            [
                "Chấm sao trong Flipic Lens có chuyển sang Lightroom Classic được không?",
                "Có. Điểm sao (1–5) và nhãn màu được ghi vào file sidecar XMP chuẩn công nghiệp nên Lightroom Classic, Bridge và Capture One đều nhận ngay lập tức.",
            ],
            [
                "Dữ liệu ảnh và nhận diện chữ (OCR) có gửi lên mạng không?",
                "Không. Tất cả quá trình phân tích ảnh mờ, phát hiện nhắm mắt, nhận diện chữ OCR và tạo ảnh ghép đều chạy hoàn toàn ngoại tuyến ngay trên máy Mac của bạn.",
            ],
            [
                "Flipic Lens có làm thay đổi hoặc hỏng ảnh gốc của tôi không?",
                "Không. Các thao tác xem trước màu phim, tạo khung EXIF, đóng dấu bản quyền, đổi định dạng hay ghép ảnh luôn xuất ra file bản sao mới và giữ nguyên ảnh gốc.",
            ],
            [
                "Làm sao để đặt Flipic Lens làm trình xem ảnh mặc định trên Mac?",
                "Trong Finder, nhấn chuột phải vào một file ảnh (ví dụ .jpg) › Lấy thông tin (Get Info) › Mở bằng (Open with) › chọn Flipic Lens › nhấn Thay đổi tất cả (Change All…).",
            ],
            [
                "Ứng dụng chạy được trên Mac chip M và Intel không?",
                "Có. Flipic Lens là bản Universal chạy gốc trên cả Apple Silicon (M1/M2/M3/M4) lẫn Intel, yêu cầu macOS 12 trở lên.",
            ],
            [
                "Duyệt ổ cứng ngoài exFAT có bị giật lag không?",
                "Flipic Lens có bộ nhớ đệm 500 MB trên SSD trong máy để lưu ảnh xem trước từ ổ cứng ngoài và thẻ SD. Sau lần đọc đầu, bạn duyệt lại gần như mượt như trên ổ nội bộ.",
            ],
            [
                "Làm sao để sao chép chữ từ ảnh?",
                "Mở ảnh bất kỳ trong Flipic Lens, văn bản sẽ được nhận diện tự động ngoại tuyến. Chỉ cần kéo chuột chọn đoạn chữ rồi nhấn ⌘C để dán vào nơi bạn cần.",
            ],
            [
                "Có thể in nhiều ảnh trên một trang giấy hoặc tạo file PDF contact sheet không?",
                "Có. Bạn có thể chọn nhiều ảnh, xếp thành lưới nhiều cột/hàng trên một trang A4 hoặc Letter kèm tùy chọn tên file và xuất thẳng ra máy in hoặc PDF.",
            ],
            [
                "Flipic Lens có hỗ trợ ảnh HEIC từ iPhone không?",
                "Có. Bạn có thể xem ảnh HEIC bình thường và chuyển đổi hàng loạt sang JPG hoặc PNG ngay trong ứng dụng khi cần gửi cho máy Windows hoặc tải lên web.",
            ],
            [
                "Ứng dụng có nặng máy không?",
                f"Không. Gói cài chỉ khoảng {SIZE}, khởi động nhanh và tiêu tốn ít bộ nhớ so với các phần mềm quản lý thư viện nặng nề.",
            ],
        ],
        "wm_faq": [
            [
                "Tôi có thể đóng dấu bản quyền cho ảnh gửi khách hoặc giấy tờ tùy thân không?",
                "Có. Chọn Tệp › Xuất kèm dấu bản quyền… hoặc bật tùy chọn dấu bản quyền khi Xuất thành (⌘S) / Chuyển đổi hàng loạt. Bạn có thể chèn chữ hoặc logo, xoay chéo lặp kín toàn trang hoặc đặt ở 9 vị trí tùy ý. Bản gốc không bao giờ bị sửa đổi.",
            ]
        ],
        "end": "Tải Flipic Lens",
    }

    HOME_PRO = (
        "Bản miễn phí có đủ dùng không?",
        "Đủ cho phần lớn mọi người. Toàn bộ tính năng xem ảnh, phím mũi tên, công cụ soi nét H/J/K/A, xem EXIF, sao chép chữ, ghép ảnh, in nhiều ảnh, chấm sao XMP và xử lý hàng loạt đều miễn phí. Nếu bạn thường xuyên phải lọc hàng trăm đến hàng nghìn ảnh RAW mỗi buổi chụp, bản Pro bổ sung Bàn làm việc dạng lưới 5 chế độ (so sánh 2–9 ảnh), phóng to thẳng vào mắt, lọc theo danh sách khách chọn, LUT 3D .cube và 8 phong cách phim — trả một lần duy nhất.",
        "/vi/pro/",
        "Xem bản Pro có gì thêm",
    )

    WAITLIST = {
        "h": "Bạn muốn có bản cho Windows?",
        "p": "Hiện tại Flipic Lens chỉ hoạt động trên Mac. Chúng tôi chưa có bản Windows và chưa thể hứa trước ngày ra mắt. Nếu bạn muốn dùng, hãy để lại email — khi đủ số lượng quan tâm, chúng tôi sẽ làm và gửi duy nhất một email báo tin. Email không bao giờ dùng cho mục đích khác.",
        "label": "Địa chỉ email",
        "ph": "Email của bạn",
        "btn": "Báo cho tôi",
        "link": "Dùng Windows?",
        "sending": "Đang gửi",
        "ok": "Đã ghi nhận! Chúng tôi sẽ báo bạn nếu có bản Windows.",
        "invalid": "Địa chỉ email có vẻ chưa đúng. Vui lòng kiểm tra và thử lại.",
        "error": "Không gửi được lúc này. Vui lòng thử lại sau.",
        "busy": "Quá nhiều lượt đăng ký hôm nay. Vui lòng thử lại vào ngày mai.",
        "nojs": "Bạn cần bật JavaScript để gửi biểu mẫu này.",
    }

    VOICES = {"title": "", "note": "", "items": []}

    PRO = {
        "path": "/vi/pro/",
        "title": "Flipic Lens Pro: công cụ lọc ảnh RAW chuyên sâu cho Mac",
        "desc": "Bản miễn phí đã đủ cho hầu hết người dùng. Pro thêm Bàn làm việc 5 chế độ, so sánh 2–9 ảnh, zoom vào mắt và LUT 3D .cube.",
        "eyebrow": "Dành cho nhiếp ảnh gia lọc ảnh số lượng lớn",
        "h1": "Flipic Lens Pro",
        "lede": "Bộ công cụ nâng cao cho những ai thường xuyên duyệt hàng trăm hoặc hàng nghìn bức ảnh sau mỗi buổi chụp. Trả một lần, dùng lâu dài, không thuê bao.",
        "try": "Tải về dùng thử 7 ngày",
        "hero_alt": "Bàn làm việc Flipic Lens Pro: thanh bên dự án, lưới ảnh thu nhỏ và bộ lọc ảnh nhắm mắt",
        "honest_title": "Trước hết: phần lớn người dùng chỉ cần bản miễn phí",
        "honest": [
            "Xem ảnh 46+ định dạng, lướt RAW nhanh, biểu đồ sáng/focus peaking/điểm AF, xem EXIF, sao chép chữ, ghép ảnh, in nhiều ảnh, chấm sao XMP và đóng dấu bản quyền đều miễn phí mãi mãi.",
            "Bạn chỉ cần cân nhắc bản Pro nếu muốn tăng tốc các buổi lọc ảnh sự kiện, cưới hỏi hoặc studio có hàng nghìn file RAW cần giao gấp.",
        ],
        "skip_title": "Bạn không cần mua Pro nếu",
        "skip": [
            "bạn chỉ muốn nhấp đúp một ảnh và lướt thư mục bằng phím mũi tên",
            "bạn thỉnh thoảng mới lọc ảnh du lịch và Chế độ dọn dẹp miễn phí đã đủ",
            "bạn chỉ cần xem EXIF, sao chép chữ, ghép ảnh hoặc in nhiều ảnh trên một trang",
        ],
        "workbench": {
            "h": "Bàn làm việc 5 chế độ và phát hiện nhắm mắt thông minh",
            "body": "Chuyển nhanh giữa các góc nhìn lưới thu nhỏ, chi tiết, so sánh và thẻ thông tin ảnh gắn cố định. Gom nhanh ảnh nhắm mắt, ảnh mờ và ảnh trùng để loại bỏ cả loạt trước khi đưa vào Lightroom.",
            "img": "pro-closed-eyes-en.webp",
            "alt": "Bàn làm việc Pro đang lọc ra các ảnh có người nhắm mắt trong thư mục chụp sự kiện",
        },
        "compare": {
            "h": "So sánh đồng bộ từ 2 đến 9 ảnh cạnh nhau",
            "body": "Chọn từ 2 đến 9 tấm trong loạt chụp liên tiếp trên Bàn làm việc để đặt cạnh nhau theo lưới tự co giãn không thừa khoảng trống (ví dụ 5 ảnh sẽ xếp 3 trên, 2 dưới). Phóng to, kéo rê và nhấn <kbd>E</kbd> để zoom thẳng vào mắt đồng bộ trên mọi khung, chuyển khung bằng <kbd>Tab</kbd> hoặc phím mũi tên để chấm sao ngay.",
            "img": "pro-compare-en.webp",
            "alt": "So sánh nhiều ảnh chụp liên tiếp cạnh nhau trong Flipic Lens Pro",
        },
        "eyes": {
            "h": "Phóng to thẳng vào mắt bằng một phím bấm",
            "body": "Nhấn <kbd>E</kbd> để phóng to ngay vào khoảng giữa hai mắt nhân vật. Khi lướt sang ảnh tiếp theo, ứng dụng giữ nguyên vị trí soi đó giúp bạn kiểm tra độ nét cả loạt chân dung cực nhanh.",
            "shots": [
                ["pro-eyes-fit.webp", "Ảnh chân dung hiển thị vừa khít cửa sổ", "Ảnh toàn khung"],
                ["pro-eyes-zoom.webp", "Sau khi nhấn E, ảnh tự phóng to thẳng vào đôi mắt", "Sau khi nhấn E"],
            ],
        },
        "search": {
            "h": "Tìm kiếm và lọc nhanh trong thư mục lớn",
            "body": "Lọc tức thì theo từ khóa, tên file, thiết bị chụp, tiêu cự, sao đánh giá hoặc trạng thái ảnh để tìm đúng bức cần giao giữa hàng nghìn file.",
            "img": "pro-search-en.webp",
            "alt": "Giao diện tìm kiếm và lọc nhanh ảnh trong Flipic Lens Pro",
        },
        "text": {
            "h": "Tìm kiếm theo chữ nằm bên trong ảnh",
            "body": "Tự động lập chỉ mục văn bản ngoại tuyến trong thư mục dự án (bảng tên, số báo danh, banner, slide…). Gõ vài chữ là tìm ra đúng tấm ảnh chứa nội dung đó ngay lập tức.",
            "img": "pro-text-en.webp",
            "alt": "Tìm kiếm ảnh theo nội dung chữ nhận diện bên trong ảnh",
        },
        "ba": {
            "h": "So sánh ảnh trước / sau và nhiều phiên bản",
            "body": "Đặt ảnh RAW gốc cạnh ảnh JPG đã chỉnh hoặc so sánh các phiên bản xuất ra với thanh kéo trượt mượt mà ngay trong Bàn làm việc.",
            "img": "pro-before-after-en.webp",
            "alt": "Chế độ so sánh ảnh trước và sau chỉnh sửa trong Flipic Lens Pro",
        },
        "film": {
            "h": "8 phong cách màu phim bổ sung và LUT 3D .cube",
            "body": "Nạp trực tiếp file LUT 3D <code>.cube</code> của riêng bạn để xem trước màu khi duyệt ảnh và áp dụng đồng bộ trong các cấu hình xuất hàng loạt.",
            "img": "film-en.webp",
            "alt": "Xem trước các phong cách màu phim và LUT 3D .cube trong Flipic Lens Pro",
        },
        "small_title": "Các tiện ích nhỏ nhưng tiết kiệm nhiều thời gian",
        "small": [
            ["Lọc theo danh sách tên file khách chọn", "Dán thẳng danh sách tên hoặc số thứ tự lộn xộn mà khách nhắn qua Zalo/email để ứng dụng tự lọc đúng các ảnh đó."],
            ["Cấu hình xuất ảnh lưu sẵn (Export Presets)", "Tạo sẵn các gói xuất như “Giao khách web 2048px”, “In ấn gốc” hay “Có dấu bản quyền” và chạy lại bằng một cú nhấp."],
            ["Đánh dấu và xuất nhiều máy ảnh cùng lúc", "Đồng bộ và lọc mượt các buổi chụp kết hợp 2–3 thân máy khác nhau."],
            ["Thẻ thông tin ảnh gắn cố định", "Giữ luôn thông số EXIF và IPTC ở cạnh bên khi duyệt lưới trên Bàn làm việc."],
            ["Chế độ xem lưới 5 bố cục linh hoạt", "Dễ dàng chuyển đổi tùy theo kích thước màn hình MacBook hay màn hình rời."],
            ["Phím tắt liền mạch cho lọc nhanh", "Phối hợp E, C, Tab và 1–5 để giữ hai tay hoàn toàn trên bàn phím."],
            ["Không thuê bao, không khóa tài khoản", "Mua một lần bằng mã kích hoạt rõ ràng, kích hoạt xong dùng ngoại tuyến bình thường."],
            ["Hỗ trợ các bản cập nhật tính năng tiếp theo", "Giữ nguyên quyền lợi cập nhật cho các phiên bản mới mà không phát sinh phí ẩn."],
        ],
        "buy": "Mua bản Pro",
        "price_note": "Thanh toán một lần, bao gồm các bản cập nhật sau này. Bạn nhận mã kích hoạt ngay sau khi thanh toán. Không cần tài khoản.",
        "trial": "Mỗi bản tải về đều có sẵn 7 ngày dùng thử Pro miễn phí; hết hạn dùng thử, toàn bộ tính năng miễn phí vẫn hoạt động bình thường.",
        "free_title": "So sánh bản Miễn phí và Pro",
        "free_head": ["Tính năng", "Miễn phí", "Pro"],
        "free_rows": [
            ["Xem ảnh 46+ định dạng, lướt RAW nhanh, bộ nhớ đệm SSD ổ ngoài, HDR & trình chiếu", "Có", "Có"],
            ["Phím mũi tên, phóng to 100% (giữ 0), xoay ảnh, vừa cửa sổ", "Có", "Có"],
            ["Biểu đồ sáng (H), cháy sáng (J), vùng nét (K), điểm AF (A)", "Có", "Có"],
            ["Bảng thông tin ảnh (I): EXIF, IPTC, ICC, shutter count", "Có", "Có"],
            ["Chọn và sao chép chữ từ ảnh (OCR ngoại tuyến)", "Có", "Có"],
            ["Ghép ảnh lưới & tự do (Collage Studio) + nối ảnh dài", "Có", "Có"],
            ["In nhiều ảnh trên một trang / Contact Sheet PDF", "Có", "Có"],
            ["Đổi định dạng, thu nhỏ, nén và đổi tên hàng loạt theo EXIF", "Có", "Có"],
            ["Khung viền EXIF & đóng dấu bản quyền hàng loạt", "Có", "Có"],
            ["Chấm 1–5 sao & nhãn màu chuẩn XMP cho Lightroom", "Có", "Có"],
            ["Chế độ dọn dẹp ngoại tuyến (ảnh trùng, mờ, nhắm mắt)", "Có", "Có"],
            ["So sánh đồng bộ 2 hoặc 4 ảnh", "Có", "Có"],
            ["Bàn làm việc 5 chế độ kèm thẻ thông tin gắn cố định", "—", "Có"],
            ["So sánh linh hoạt từ 2 đến 9 ảnh cùng lúc", "—", "Có"],
            ["Phóng to thẳng vào mắt bằng phím E", "—", "Có"],
            ["Lọc theo danh sách tên file khách gửi", "—", "Có"],
            ["Tìm kiếm theo chữ nằm bên trong nhiều ảnh", "—", "Có"],
            ["LUT 3D .cube tùy chỉnh & 8 phong cách màu phim bổ sung", "—", "Có"],
            ["Lưu cấu hình xuất ảnh hàng loạt (Export Presets)", "—", "Có"],
        ],
        "faq": [
            ["Làm sao để kích hoạt bản Pro?", "Trang xác nhận sau khi thanh toán sẽ hiển thị mã bản quyền và nút Kích hoạt. Mở Flipic Lens › Cài đặt › Pro, dán mã vào là xong."],
            ["Hết 7 ngày dùng thử có bị khóa ứng dụng không?", "Không. Flipic Lens tự quay về bản miễn phí đầy đủ. Toàn bộ tính năng xem ảnh, EXIF, OCR, ghép ảnh, in nhiều ảnh, chấm sao và dọn dẹp vẫn dùng bình thường."],
            ["Thanh toán một lần hay thu phí hàng tháng?", "Thanh toán một lần duy nhất, không gia hạn tự động và không yêu cầu tạo tài khoản."],
            ["Tôi có thể dùng trên máy Mac khác của mình không?", "Có, mã bản quyền cho phép bạn kích hoạt trên các máy Mac cá nhân của bạn theo điều khoản cấp phép tiêu chuẩn."],
            ["Bản Pro có cần kết nối Internet liên tục không?", "Chỉ cần Internet một lần khi kích hoạt mã bản quyền. Sau đó mọi tính năng đều chạy hoàn toàn ngoại tuyến."],
            ["Nếu không phù hợp thì sao?", "Bạn có 7 ngày dùng thử miễn phí ngay khi tải về để kiểm tra kỹ trên đúng thư mục ảnh thực tế của mình trước khi quyết định mua."],
        ],
    }

    GUIDES_HUB = {
        "title": "Hướng dẫn xem ảnh, EXIF, ghép ảnh & in ấn trên Mac",
        "desc": "Các hướng dẫn thực tế cho người dùng Mac: chuyển ảnh bằng phím mũi tên, xem thông số EXIF, ghép ảnh lưới, in nhiều ảnh và so sánh trình xem ảnh mã nguồn mở.",
        "h1": "Hướng dẫn xem ảnh trên Mac",
        "lede": "Các mẹo và hướng dẫn từng bước giúp bạn duyệt ảnh nhanh hơn, kiểm tra thông số EXIF, tạo ảnh ghép, in nhiều ảnh trên một trang và chọn trình xem ảnh mã nguồn mở phù hợp cho macOS.",
        "categories": [
            (
                "Xem ảnh nhanh & kiểm tra thông tin EXIF",
                [
                    "mac-preview-next-image",
                    "mac-photo-viewer-like-windows",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "copy-text-from-image-mac-offline",
                ],
            ),
            (
                "Ghép ảnh, xử lý hàng loạt, in ấn & so sánh",
                [
                    "batch-convert-heic-to-jpg-mac",
                    "fix-wrong-image-extension-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                    "open-source-image-viewers-mac",
                ],
            ),
        ],
    }

    GUIDES = [
        {
            "path": "/vi/guides/mac-preview-next-image/",
            "title": "Cách chuyển ảnh tiếp theo trong Preview trên Mac",
            "short": "Chuyển ảnh bằng phím mũi tên trên Mac",
            "desc": "Vì sao Preview trên Mac không cho nhấn phím mũi tên xem ảnh tiếp theo, và 3 cách nhanh nhất để duyệt cả thư mục ảnh trên macOS.",
            "summary": "Khắc phục bất tiện không lướt được ảnh bằng phím mũi tên trong Preview",
            "body": (
                "<p>Rất nhiều người mới chuyển từ Windows sang Mac đều ngạc nhiên khi nhấp đúp vào một bức ảnh để mở bằng ứng dụng <strong>Preview (Xem trước)</strong> mặc định, "
                "sau đó nhấn phím mũi tên <kbd>→</kbd> nhưng không có gì xảy ra. Lý do rất đơn giản: Preview chỉ mở đúng một tệp bạn vừa nhấp, "
                "nó không tự nạp danh sách các ảnh còn lại trong cùng thư mục.</p>"
                "<h2>3 cách chuyển ảnh tiếp theo trên Mac</h2>"
                "<h3>1. Dùng Quick Look ngay trong Finder</h3>"
                "<p>Chọn một ảnh trong Finder rồi nhấn <kbd>Space</kbd> (phím cách). Cửa sổ xem nhanh hiện lên và bạn có thể dùng phím <kbd>↑</kbd> <kbd>↓</kbd> "
                "(hoặc <kbd>←</kbd> <kbd>→</kbd> ở chế độ xem biểu tượng) để duyệt qua các ảnh kế tiếp. Tuy nhiên Quick Look thiếu các công cụ như soi nét 100%, "
                "xem biểu đồ sáng hay chuyển đổi định dạng.</p>"
                "<h3>2. Chọn toàn bộ ảnh trước khi mở bằng Preview</h3>"
                "<p>Trong Finder, nhấn <kbd>⌘A</kbd> để bôi đen cả thư mục rồi nhấn <kbd>⌘O</kbd> để mở tất cả trong Preview. "
                "Cách này hoạt động nhưng khá chậm và tốn bộ nhớ nếu thư mục có vài trăm ảnh độ phân giải cao hoặc file RAW.</p>"
                "<h3>3. Dùng trình xem ảnh chuyên dụng Flipic Lens (khuyên dùng)</h3>"
                "<p>Với <strong>Flipic Lens</strong> (miễn phí, mã nguồn mở), bạn chỉ cần nhấp đúp một ảnh bất kỳ là có thể nhấn <kbd>←</kbd> / <kbd>→</kbd> "
                "để lướt toàn bộ thư mục giống hệt Windows Photo Viewer. Ứng dụng hỗ trợ hơn 46 định dạng kể cả WebP, AVIF, PSD và hơn 20 loại RAW, "
                "lại cho phép giữ phím <kbd>0</kbd> để phóng to 100% hoặc nhấn <kbd>I</kbd> để <a href=\"/vi/guides/view-exif-data-photo-info-mac/\">xem đầy đủ thông số EXIF</a>.</p>"
                "<h2>Đặt Flipic Lens làm trình xem ảnh mặc định</h2>"
                "<p>Nhấn chuột phải vào một file ảnh (ví dụ <code>.jpg</code>) trong Finder › chọn <strong>Lấy thông tin (Get Info)</strong> › "
                "mục <strong>Mở bằng (Open with)</strong> chọn <strong>Flipic Lens</strong> › nhấn <strong>Thay đổi tất cả (Change All…)</strong>. "
                "Từ nay mỗi lần nhấp đúp, bạn đều có thể lướt cả thư mục bằng phím mũi tên.</p>"
                "<p>Nếu muốn xem thêm các lựa chọn khác, bạn có thể tham khảo bài <a href=\"/vi/guides/open-source-image-viewers-mac/\">so sánh trình xem ảnh mã nguồn mở cho Mac</a>.</p>"
            ),
            "howto": [
                "Tải và mở Flipic Lens trên máy Mac (macOS 12 trở lên)",
                "Nhấp chuột phải vào một ảnh .jpg trong Finder › Lấy thông tin (Get Info) › Mở bằng Flipic Lens › Thay đổi tất cả",
                "Nhấp đúp vào bất kỳ ảnh nào trong thư mục để mở",
                "Nhấn phím ← và → để lướt ảnh; nhấn ⌘⌫ để chuyển ảnh xấu vào Thùng rác",
            ],
            "faq": [
                [
                    "Tại sao nhấn phím mũi tên trong Preview không chuyển sang ảnh tiếp theo?",
                    "Vì khi bạn nhấp đúp 1 ảnh, macOS chỉ truyền duy nhất tệp đó cho Preview. Preview không tự động quét các tệp bên cạnh trong thư mục.",
                ],
                [
                    "Có cách nào đổi mặc định của Preview để tự lướt cả thư mục không?",
                    "Không có tùy chọn đó trong cài đặt Preview. Bạn cần dùng Quick Look (nhấn Space trong Finder) hoặc cài một trình xem ảnh như Flipic Lens.",
                ],
                [
                    "Flipic Lens có đọc được thứ tự sắp xếp giống Finder không?",
                    "Có. Nhấp nút ⇅ ở góc trên bên phải để chọn sắp xếp Giống Finder, Tên, Ngày chụp, Ngày thêm, Dung lượng hoặc Đánh giá.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/view-exif-data-photo-info-mac/",
            "title": "Xem dữ liệu EXIF, siêu dữ liệu & xóa GPS trên Mac",
            "short": "Xem EXIF & siêu dữ liệu trên Mac",
            "desc": "Trình xem EXIF miễn phí ngoại tuyến trên Mac: nhấn I xem máy ảnh, ống kính, ISO, GPS, IPTC; ⌘I tìm số lần chụp; xóa GPS khi xuất ảnh.",
            "summary": "Xem siêu dữ liệu EXIF, bản đồ GPS, số lần chụp và xóa vị trí khi chia sẻ trên Mac",
            "body": (
                "<p>Dữ liệu <strong>EXIF</strong> (Exchangeable Image File Format) lưu trữ mọi thông số kỹ thuật ngay bên trong file ảnh: "
                "máy ảnh, ống kính, khẩu độ, tốc độ màn trập, ISO, tiêu cự, ngày giờ chụp, cấu hình màu ICC và đôi khi cả tọa độ GPS hoặc số lần chụp (shutter count). "
                "Dưới đây là cách xem nhanh và đầy đủ nhất trên Mac.</p>"
                "<h2>1. Xem nhanh bảng thông tin ảnh bằng phím I</h2>"
                "<p>Mở ảnh bằng <strong>Flipic Lens</strong> và nhấn phím <kbd>I</kbd>. Bảng thông tin ảnh nổi gọn gàng ngay trên trình xem "
                "với đầy đủ tiêu đề/chú thích IPTC ở trên cùng, tiếp theo là máy ảnh, ống kính, thông số phơi sáng, kích thước, dung lượng và ICC profile.</p>"
                f'<figure><img src="{SHOTS}exif.webp" alt="Bảng thông tin ảnh (nhấn I) trong Flipic Lens hiển thị EXIF, ống kính và thông số phơi sáng" loading="lazy">'
                "<figcaption>Nhấn I để xem bảng EXIF nổi gọn mà không cần thoát chế độ xem ảnh.</figcaption></figure>"
                "<h2>2. Thẻ thông tin gắn cố định và thông số chuyên sâu</h2>"
                "<p>Khi lọc nhiều ảnh trên Bàn làm việc, bạn có thể gắn cố định bảng Thông tin ảnh ở cạnh bên để so sánh nhanh khẩu độ, tốc độ hay tiêu cự "
                "giữa các tấm chụp liên tiếp mà không phải bấm mở đi mở lại.</p>"
                f'<figure><img src="{SHOTS}pro-exif-en.webp" alt="Thẻ thông tin EXIF chi tiết hiển thị cạnh ảnh trong Flipic Lens" loading="lazy">'
                "<figcaption>Thẻ thông tin chi tiết giúp theo dõi đồng thời máy ảnh, ống kính, ISO và trạng thái đánh giá.</figcaption></figure>"
                "<h2>3. Kiểm tra số lần chụp, số seri và bằng chứng bản quyền</h2>"
                "<p>Với các dòng máy ảnh có ghi dữ liệu MakerNote trong file gốc (JPG/RAW), Flipic Lens có thể đọc cả số lần chụp màn trập (shutter count), "
                "số seri thân máy và thông tin tác giả/bản quyền IPTC — cực kỳ hữu ích khi kiểm tra máy ảnh cũ hoặc đối chiếu bản quyền tác phẩm.</p>"
                f'<figure><img src="{SHOTS}copyright-proof-en.webp" alt="Kiểm tra thông tin bản quyền, số seri máy ảnh và siêu dữ liệu trong Flipic Lens" loading="lazy">'
                "<figcaption>Đối chiếu nhanh thông tin bản quyền, tác giả và số seri ghi trực tiếp trong tệp ảnh gốc.</figcaption></figure>"
                "<h2>4. Xuất ảnh kèm khung viền thông số EXIF</h2>"
                "<p>Thay vì gõ tay thông số dưới bài đăng mạng xã hội, bạn có thể xuất bản sao ảnh có sẵn khung viền EXIF thanh lịch kèm logo hãng máy, "
                "tiêu cự, khẩu độ, tốc độ màn trập và ISO tự động điền.</p>"
                f'<figure><img src="{SHOTS}exif-frame-en.webp" alt="Xuất ảnh kèm khung viền thông số EXIF tự động trong Flipic Lens" loading="lazy">'
                "<figcaption>Khung viền EXIF tự động đọc thông số từ tệp gốc và giữ nguyên bức ảnh ban đầu.</figcaption></figure>"
                "<h2>So sánh các cách xem EXIF trên Mac</h2>"
                "<table><thead><tr><th>Cách thực hiện</th><th>Ưu điểm</th><th>Hạn chế</th></tr></thead><tbody>"
                "<tr><td>Finder › Lấy thông tin (⌘I)</td><td>Có sẵn trong macOS</td><td>Thông tin rất cơ bản, không có biểu đồ hay IPTC chi tiết</td></tr>"
                "<tr><td>Preview › Trình kiểm tra (⌘I)</td><td>Có sẵn, xem được EXIF/GPS cơ bản</td><td>Không xem được số lần chụp, khó lướt nhiều ảnh cùng lúc</td></tr>"
                "<tr><td>Flipic Lens (nhấn I)</td><td>Nhanh, đầy đủ EXIF/IPTC/ICC/shutter count, tạo được khung EXIF</td><td>Cần tải ứng dụng (miễn phí, mã nguồn mở)</td></tr>"
                "</tbody></table>"
                "<p>Mẹo nhỏ: trước khi đăng ảnh nhạy cảm lên mạng, bạn có thể dùng công cụ xóa siêu dữ liệu trong Flipic Lens để gỡ tọa độ GPS. "
                "Xem thêm <a href=\"/vi/guides/mac-preview-next-image/\">cách chuyển ảnh bằng phím mũi tên trên Mac</a>.</p>"
            ),
            "howto": [
                "Mở ảnh trong Flipic Lens",
                "Nhấn phím I để bật bảng thông tin EXIF, IPTC, ICC và tọa độ GPS",
                "Kiểm tra số lần chụp / bản quyền nếu tệp ảnh gốc có lưu trữ MakerNote",
                "Chọn xuất kèm khung EXIF nếu muốn tạo ảnh chia sẻ có sẵn thông số chụp",
            ],
            "faq": [
                [
                    "Xem EXIF trong Preview trên Mac bấm phím nào?",
                    "Trong Preview, nhấn ⌘I (Command + I) để mở cửa sổ Inspector rồi chọn thẻ EXIF. Nếu muốn bảng nổi nhanh hơn và đầy đủ hơn, hãy dùng Flipic Lens và nhấn I.",
                ],
                [
                    "Tại sao một số ảnh không có dữ liệu EXIF?",
                    "Nhiều mạng xã hội (Facebook, Zalo, Messenger) hoặc ứng dụng chụp màn hình sẽ tự động xóa thông số EXIF để giảm dung lượng và bảo vệ quyền riêng tư.",
                ],
                [
                    "Tôi có thể xóa tọa độ GPS trước khi gửi ảnh đi không?",
                    "Có. Flipic Lens hỗ trợ gỡ bỏ siêu dữ liệu nhạy cảm trên bản sao xuất ra trong khi vẫn giữ nguyên tệp gốc.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/mac-photo-collage-maker-grid-freeform/",
            "title": "Cách ghép ảnh dạng lưới và tự do trên Mac",
            "short": "Ghép ảnh lưới & tự do trên Mac",
            "desc": "Hướng dẫn tạo ảnh ghép (collage) dạng lưới cân đối hoặc kéo thả tự do ngay trên Mac bằng Flipic Lens, không cần tải ảnh lên web.",
            "summary": "Tạo ảnh ghép lưới và bố cục tự do ngoại tuyến ngay trên macOS",
            "body": (
                "<p>Khi cần ghép nhiều bức ảnh du lịch, so sánh sản phẩm hoặc làm ảnh tổng hợp kỷ niệm, bạn không nhất thiết phải tải ảnh cá nhân lên các trang web ghép ảnh trực tuyến "
                "đầy quảng cáo hoặc bị giảm chất lượng. Trong <strong>Flipic Lens</strong>, công cụ <strong>Collage Studio</strong> chạy hoàn toàn ngoại tuyến ngay trên Mac.</p>"
                f'<figure><img src="{SHOTS}collage-studio-en.webp" alt="Giao diện Collage Studio trong Flipic Lens: ghép ảnh dạng lưới và tự do" width="1600" height="1018" loading="lazy">'
                "<figcaption>Collage Studio hỗ trợ cả bố cục lưới tự động lẫn kéo thả tự do, xem trước trực tiếp trước khi xuất.</figcaption></figure>"
                "<h2>Hai chế độ ghép ảnh linh hoạt</h2>"
                "<ul>"
                "<li><strong>Chế độ lưới (Grid):</strong> chọn số ảnh bạn muốn, ứng dụng tự động chia ô đều đẹp. Bạn chỉ cần chỉnh độ dày viền, khoảng cách khe hở, bo góc và màu nền.</li>"
                "<li><strong>Chế độ tự do (Freeform):</strong> thoải mái kéo vị trí, phóng to/thu nhỏ, xoay nhẹ hoặc xếp lớp ảnh lên nhau để tạo bố cục mang dấu ấn riêng.</li>"
                "</ul>"
                "<h2>Các bước thực hiện nhanh</h2>"
                "<ol>"
                "<li>Mở thư mục ảnh trong Flipic Lens và chọn các bức ảnh muốn ghép.</li>"
                "<li>Mở <strong>Collage Studio</strong> từ thanh công cụ hoặc menu Công cụ.</li>"
                "<li>Chọn tỷ lệ khung hình đầu ra (1:1 cho Instagram, 4:5, 16:9 hoặc kích thước tùy chỉnh).</li>"
                "<li>Tinh chỉnh bố cục lưới/tự do, khoảng cách viền và màu nền.</li>"
                "<li>Nhấn <strong>Xuất ảnh</strong> để lưu thành tệp mới chất lượng cao — ảnh gốc không bao giờ bị thay đổi.</li>"
                "</ol>"
                "<p>Sau khi ghép xong, nếu bạn cần in cả bộ ảnh ra giấy A4 hoặc tạo mục lục ảnh dạng PDF, hãy xem tiếp "
                "<a href=\"/vi/guides/print-multiple-photos-one-page-contact-sheet-mac/\">hướng dẫn in nhiều ảnh trên một trang trên Mac</a>.</p>"
            ),
            "howto": [
                "Chọn các ảnh muốn ghép trong Flipic Lens",
                "Mở Collage Studio từ menu Công cụ",
                "Chọn bố cục lưới (Grid) hoặc tự do (Freeform), chỉnh tỷ lệ, khe hở và màu nền",
                "Xuất thành tệp JPG/PNG mới chất lượng cao",
            ],
            "faq": [
                [
                    "Collage Studio có miễn phí và chạy ngoại tuyến không?",
                    "Có. Toàn bộ quá trình ghép ảnh diễn ra cục bộ trên máy Mac của bạn, không tải ảnh lên máy chủ và không chèn logo quảng cáo.",
                ],
                [
                    "Tôi có thể ghép ảnh RAW hoặc HEIC trực tiếp không?",
                    "Có. Bạn có thể kéo trực tiếp cả ảnh JPG, PNG, HEIC lẫn RAW vào cùng một bố cục ghép mà không cần chuyển đổi thủ công trước.",
                ],
                [
                    "Ảnh gốc có bị cắt hay ghi đè không?",
                    "Không. Ảnh ghép luôn được xuất thành một tệp mới hoàn toàn độc lập.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "title": "Cách in nhiều ảnh trên một trang giấy (Contact Sheet) trên Mac",
            "short": "In nhiều ảnh 1 trang & Contact Sheet",
            "desc": "Hướng dẫn xếp nhiều ảnh lên một trang A4/Letter hoặc xuất PDF dạng contact sheet kèm tên file trên Mac bằng Flipic Lens.",
            "summary": "In nhiều ảnh trên cùng một trang giấy hoặc tạo PDF contact sheet trên macOS",
            "body": (
                "<p>Khi muốn in ảnh thẻ, in ảnh kỷ niệm dán sổ hoặc gửi bảng mục lục (contact sheet) dạng PDF cho khách chọn hình, "
                "việc xếp thủ công từng ảnh vào Pages hay Word rất mất thời gian. <strong>Flipic Lens</strong> tích hợp sẵn công cụ in nhiều ảnh "
                "giúp bạn sắp xếp gọn gàng trên cùng một trang A4, Letter hoặc kích thước tùy chọn chỉ trong vài giây.</p>"
                f'<figure><img src="{SHOTS}multi-print-en.webp" alt="Cửa sổ in nhiều ảnh trên một trang và tạo Contact Sheet PDF trong Flipic Lens" width="2040" height="1340" loading="lazy">'
                "<figcaption>Tùy chỉnh số hàng, số cột, lề giấy, khe hở và chú thích tên file trực tiếp trước khi in hoặc xuất PDF.</figcaption></figure>"
                "<h2>Những tùy chọn hữu ích khi in nhiều ảnh</h2>"
                "<ul>"
                "<li><strong>Tùy chỉnh lưới hàng × cột:</strong> dễ dàng chọn 2×2, 3×3, 4×4 hoặc tự nhập số lượng ảnh mỗi trang.</li>"
                "<li><strong>Căn chỉnh lề và khoảng cách:</strong> kiểm soát chính xác lề giấy và khoảng trắng giữa các khung ảnh để dễ cắt rời.</li>"
                "<li><strong>Hiển thị tên file / chú thích:</strong> rất tiện khi in bảng contact sheet để khách hàng ghi nhanh mã số tấm hình họ muốn chọn.</li>"
                "<li><strong>In trực tiếp hoặc lưu thành PDF:</strong> gửi thẳng ra máy in hoặc lưu thành tệp PDF gọn nhẹ để chia sẻ qua email/Zalo.</li>"
                "</ul>"
                "<h2>Mẹo để bản in sắc nét nhất</h2>"
                "<p>Trước khi in, hãy kiểm tra đúng khổ giấy (A4 tại Việt Nam hoặc US Letter) và chọn chế độ vừa khung (Fit) nếu không muốn ảnh bị cắt mất rìa. "
                "Nếu bạn muốn xuất một bức ảnh duy nhất với bố cục sáng tạo có khe hở màu và bo góc, hãy tham khảo "
                "<a href=\"/vi/guides/mac-photo-collage-maker-grid-freeform/\">cách ghép ảnh dạng lưới và tự do trên Mac</a>.</p>"
            ),
            "howto": [
                "Chọn các ảnh cần in trong Flipic Lens",
                "Mở công cụ in nhiều ảnh / Contact Sheet",
                "Chọn khổ giấy (A4/Letter), số hàng/cột, lề và bật tùy chọn tên file nếu cần",
                "Nhấn In hoặc chọn Lưu dưới dạng PDF",
            ],
            "faq": [
                [
                    "Có thể in nhiều ảnh khác nhau trên cùng một tờ A4 không?",
                    "Có. Chọn toàn bộ ảnh bạn muốn in rồi đặt lưới ví dụ 2×2 (4 ảnh/trang) hoặc 3×3 (9 ảnh/trang).",
                ],
                [
                    "Tôi muốn lưu thành file PDF thay vì in ra giấy được không?",
                    "Có. Trong hộp thoại in hoặc xuất contact sheet, bạn chỉ cần chọn lưu thành tệp PDF nhiều trang.",
                ],
                [
                    "Tên file có hiển thị được bên dưới mỗi ảnh không?",
                    "Có. Bạn có thể bật tùy chọn chú thích để hiện tên file bên dưới từng khung ảnh, rất thuận tiện khi làm việc với khách hàng.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/open-source-image-viewers-mac/",
            "title": "So sánh các trình xem ảnh mã nguồn mở tốt nhất cho Mac",
            "short": "Trình xem ảnh mã nguồn mở cho Mac",
            "desc": "So sánh thực tế Flipic Lens, qView, FlowVision và XnView MP trên Mac: tốc độ, định dạng RAW, EXIF, chấm sao XMP và giấy phép.",
            "summary": "Đặt cạnh nhau Flipic Lens, qView, FlowVision và XnView MP cho macOS",
            "body": (
                "<p>Nếu bạn không muốn dùng Preview mặc định vì thiếu tính năng lướt phím mũi tên, nhưng cũng ngại phần mềm trả phí hoặc đòi hỏi tạo thư viện nặng nề, "
                "dưới đây là so sánh khách quan giữa 4 trình xem ảnh phổ biến trên Mac — trong đó có các dự án mã nguồn mở tiêu biểu.</p>"
                "<h2>Bảng so sánh nhanh</h2>"
                "<table><thead><tr><th>Ứng dụng</th><th>Mã nguồn mở</th><th>Điểm mạnh nổi bật</th><th>Hạn chế cần lưu ý</th></tr></thead><tbody>"
                "<tr><td><strong>Flipic Lens</strong></td><td>Có (MIT)</td><td>Nhanh nhẹ, 46+ định dạng & RAW, soi nét 0/H/J/K/A, EXIF (I), OCR, ghép ảnh, in nhiều ảnh, XMP cho Lightroom</td><td>Chỉ có trên macOS (chưa có Windows)</td></tr>"
                "<tr><td><strong>qView</strong></td><td>Có (GPLv3)</td><td>Cực kỳ tối giản, giao diện gọn, nhẹ máy, đa nền tảng</td><td>Ít công cụ nâng cao (không XMP, không ghép ảnh/in ấn, soi nét cơ bản)</td></tr>"
                "<tr><td><strong>FlowVision</strong></td><td>Có (GPLv3)</td><td>Xem dạng thác nước (waterfall), mở cả thư mục lớn tốt, phù hợp xem minh họa</td><td>Không chuyên về lọc RAW hay ghi XMP cho Lightroom</td></tr>"
                "<tr><td><strong>XnView MP</strong></td><td>Không (miễn phí cá nhân)</td><td>Hỗ trợ rất nhiều định dạng cổ, trình duyệt file kiểu truyền thống nhiều tính năng</td><td>Giao diện phức tạp, nặng hơn và không phải mã nguồn mở</td></tr>"
                "</tbody></table>"
                "<h2>Nên chọn ứng dụng nào cho nhu cầu của bạn?</h2>"
                "<ul>"
                "<li><strong>Chọn Flipic Lens</strong> nếu bạn muốn một trình xem ảnh gốc cho macOS vừa nhanh nhẹ cho hằng ngày (mũi tên, EXIF, sao chép chữ, ghép ảnh, in nhiều ảnh) vừa đủ mạnh khi cần lọc ảnh RAW và chấm sao XMP cho Lightroom.</li>"
                "<li><strong>Chọn qView</strong> nếu bạn chỉ cần một cửa sổ tối giản tuyệt đối để xem ảnh tĩnh và không cần thêm công cụ phụ trợ.</li>"
                "<li><strong>Chọn FlowVision</strong> nếu bạn hay duyệt thư mục truyện tranh, ảnh minh họa hoặc thiết kế theo dạng cuộn dọc nhiều cột.</li>"
                "<li><strong>Chọn XnView MP</strong> nếu bạn cần quản lý các định dạng đồ họa cũ ít gặp và quen giao diện giống Windows/Linux truyền thống.</li>"
                "</ul>"
                "<p>Xem thêm: <a href=\"/vi/guides/mac-preview-next-image/\">cách chuyển ảnh tiếp theo trong Preview trên Mac</a> "
                "và <a href=\"/vi/guides/view-exif-data-photo-info-mac/\">cách xem thông số EXIF đầy đủ trên Mac</a>.</p>"
            ),
            "howto": [
                "Xác định nhu cầu chính: xem ảnh tối giản, duyệt minh họa hay kết hợp lọc RAW/EXIF",
                "Nếu dùng macOS và cần đa năng nhưng gọn nhẹ, cài Flipic Lens (miễn phí, giấy phép MIT)",
                "Thử duyệt thực tế trên thư mục ảnh quen thuộc bằng phím mũi tên và phím I",
                "Đặt ứng dụng ưng ý làm trình xem ảnh mặc định trong Finder › Get Info",
            ],
            "faq": [
                [
                    "Flipic Lens có thực sự là mã nguồn mở không?",
                    "Có. Mã nguồn Flipic Lens được phát hành theo giấy phép MIT và bạn có thể xem trực tiếp trên GitHub.",
                ],
                [
                    "XnView MP có phải mã nguồn mở không?",
                    "Không. XnView MP miễn phí cho mục đích sử dụng cá nhân nhưng là phần mềm mã nguồn đóng.",
                ],
                [
                    "Ứng dụng nào gọn nhẹ nhất để thay thế Preview cho nhu cầu hằng ngày?",
                    "qView tối giản nhất nếu bạn chỉ xem ảnh; Flipic Lens cân bằng tốt nhất giữa tốc độ nhẹ nhàng và bộ công cụ hữu ích (EXIF, OCR, ghép ảnh, in nhiều ảnh, RAW/XMP).",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/combine-photos-side-by-side-vertical-mac/",
            "title": "Ghép ảnh cạnh nhau, nối dọc & lưới trên Mac (miễn phí)",
            "short": "Ghép ảnh cạnh nhau & nối dài trên Mac",
            "desc": "Ghép hai hoặc nhiều ảnh cạnh nhau, nối dải dọc hay tạo lưới 2×2 / 9 ảnh miễn phí, ngoại tuyến trên Mac bằng Flipic Lens Collage Studio.",
            "summary": "Ghép cạnh nhau, nối ảnh dọc/ngang, lưới 2×2 và xuất sắc nét",
            "body": (
                "<p>Đặt hai bức ảnh cạnh nhau để so sánh trước/sau, nối nhiều ảnh thành một dải dọc dài "
                "hay xếp gọn bộ ảnh 4 tấm thành lưới không nhất thiết phải tải ảnh riêng tư lên các trang web đầy quảng cáo hoặc mở Photoshop.</p>"
                '<p><strong><a href="/vi/">Flipic Lens</a></strong> tích hợp sẵn <strong>Collage Studio</strong> (Công cụ › Collage Studio) — '
                "chế độ lưới chuẩn và nối dải ngang hoặc dọc hoàn toàn miễn phí, kết xuất cục bộ ngay trên máy Mac ở chất lượng in sắc nét.</p>"
                '<div class="collage-samples">'
                f'<figure><img src="{SHOTS}collage-sample-editorial.webp" alt="Nền giấy ấm với 1 ảnh chính lớn và 3 ảnh chi tiết bố trí cân đối" width="1600" height="1200" loading="lazy">'
                "<figcaption>Nền giấy ấm · 1 ảnh chính + 3 chi tiết (Tự do)</figcaption></figure>"
                f'<figure><img src="{SHOTS}collage-sample-grid.webp" alt="Nền vải lanh với lưới ảnh 2×2 đều nhau và viền mảnh tối màu" width="1600" height="1200" loading="lazy">'
                "<figcaption>Nền vải lanh · lưới 2×2 viền mảnh</figcaption></figure>"
                f'<figure><img src="{SHOTS}collage-sample-strip.webp" alt="Dải ngang 3 ảnh trên nền phòng tối với đường kẻ trắng sắc nét" width="1600" height="920" loading="lazy">'
                "<figcaption>Nền tối · dải ngang 3 ảnh (Miễn phí)</figcaption></figure>"
                "</div>\n"
                "<h2>Ba cách ghép ảnh ngoại tuyến trên Mac</h2>"
                "<table><thead><tr><th>Mục đích bố cục</th><th>Chế độ</th><th>Tùy chỉnh</th><th>Miễn phí / Pro</th></tr></thead><tbody>"
                "<tr><td>Đặt cạnh nhau / bộ 3 ảnh ngang</td><td>Dải dài (Ngang)</td><td>Lề, khoảng cách pixel, viền mảnh &amp; bo góc</td><td>Miễn phí</td></tr>"
                "<tr><td>Nối ảnh dọc / kể chuyện cuộn dài</td><td>Dải dài (Dọc)</td><td>Tự căn đều chiều rộng, xuất độ phân giải gốc</td><td>Miễn phí</td></tr>"
                "<tr><td>Lưới 2×2 / 9 ảnh hoặc trang album biên tập</td><td>Lưới mẫu / Tự do</td><td>Nền giấy, 1 ảnh chính + 3 chi tiết, nhóm lưới 2×2 cục bộ</td><td>Lưới miễn phí · Tự do Pro</td></tr>"
                "</tbody></table>"
                f'<figure><img src="{SHOTS}collage-studio-en.webp" alt="Giao diện Collage Studio trong Flipic Lens với nền giấy, nhóm lưới 2×2, khoảng cách, viền và bo góc" width="1600" height="1018" loading="lazy">'
                "<figcaption>Mọi thay đổi hiển thị trực tiếp trong Công cụ › Collage Studio; bố cục đang mở tự lưu cục bộ trong mục Ảnh ghép gần đây.</figcaption></figure>"
                "<h2>Cách ghép ảnh chỉ trong 3 bước</h2>"
                "<ol>"
                "<li>Chọn các bức ảnh muốn ghép trong trình xem hoặc Bàn làm việc của Flipic Lens (giữ <kbd>⌘</kbd> hoặc nhấn <kbd>⌘A</kbd>).</li>"
                "<li>Mở <strong>Công cụ › Collage Studio</strong>.</li>"
                "<li>Chọn <strong>Dải dài (Long Strip)</strong> để nối dọc/ngang, <strong>Lưới mẫu (Template Grids)</strong> cho bố cục 4 hoặc 9 ảnh, "
                "hoặc <strong>Bố cục tự do (Freeform Canvas)</strong> (Pro / dùng thử 7 ngày) để phối lưới con trên nền giấy hoặc nền tùy chỉnh, rồi xuất JPG sắc nét hoặc PNG trong suốt.</li>"
                "</ol>"
                '<p>Xem chi tiết tính năng trong <a href="/vi/guides/mac-photo-collage-maker-grid-freeform/">hướng dẫn ghép ảnh lưới và tự do trên Mac</a>, '
                'hoặc in nhiều ảnh cùng lúc với <a href="/vi/guides/print-multiple-photos-one-page-contact-sheet-mac/">hướng dẫn in nhiều ảnh 1 trang &amp; Contact Sheet PDF (⌘P)</a>.</p>'
            ),
            "howto": [
                "Chọn hai hoặc nhiều ảnh trong Flipic Lens",
                "Mở Công cụ › Collage Studio và chọn Dải dài, Lưới mẫu hoặc Bố cục tự do",
                "Chỉnh khoảng cách, viền và bo góc, sau đó xuất JPG hoặc PNG độ phân giải gốc",
            ],
            "faq": [
                [
                    "Ghép ảnh thành dải dài hoặc lưới trên Mac có miễn phí không?",
                    "Có. Chế độ lưới mẫu và nối dải ngang/dọc trong Flipic Lens đều miễn phí hoàn toàn, không đóng dấu logo và không giới hạn độ phân giải.",
                ],
                [
                    "Collage Studio có tải ảnh của tôi lên máy chủ không?",
                    "Không. Mọi thao tác dàn trang và xuất ảnh đều chạy 100% cục bộ trên máy Mac của bạn.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/batch-resize-compress-images-mac/",
            "title": "Thu nhỏ, nén & đổi định dạng ảnh hàng loạt trên Mac",
            "short": "Thu nhỏ & nén ảnh hàng loạt trên Mac",
            "desc": "Thu nhỏ theo cạnh dài, giới hạn dung lượng MB, đổi HEIC/PNG/JPG sang sRGB, đóng dấu bản quyền và xóa GPS ngoại tuyến trên Mac với ⇧⌘C.",
            "summary": "Thu nhỏ cạnh dài, giới hạn MB, sRGB, đóng dấu & xóa GPS",
            "body": (
                "<p>Biểu mẫu web giới hạn 1–2 MB, khách hàng yêu cầu bộ ảnh 1600 px hệ màu sRGB, hay cần đóng dấu bản quyền kèm xóa tọa độ GPS trước khi đăng tải — "
                "làm thủ công từng tấm trong Preview rất mất thời gian, còn các trang nén ảnh trực tuyến lại buộc bạn tải tệp riêng tư lên mạng.</p>"
                '<p>Nhấn <kbd>⇧⌘C</kbd> trong <strong><a href="/vi/">Flipic Lens</a></strong> để mở hộp thoại <strong>Chuyển đổi &amp; Thu nhỏ hàng loạt</strong> '
                "miễn phí, chạy hoàn toàn ngoại tuyến và xử lý cả thư mục mà không chạm tới ảnh gốc.</p>"
                f'<figure><img src="{SHOTS}convert.webp" alt="Hộp thoại Chuyển đổi hàng loạt trong Flipic Lens với bộ chọn định dạng, thanh trượt chất lượng và thư mục xuất" width="1440" height="900" loading="lazy">'
                "<figcaption>⇧⌘C lưu các bản sao đã thu nhỏ và chuyển đổi vào thư mục riêng kèm tiến độ trực tiếp và hỗ trợ Hủy/Esc.</figcaption></figure>"
                "<h2>Một lượt xử lý hàng loạt ngoại tuyến làm được gì (Miễn phí)</h2>"
                "<ul>"
                "<li><strong>Thu nhỏ theo cạnh dài:</strong> giới hạn chiều rộng/cao ở 1080, 1600, 2048 px hoặc bất kỳ kích thước pixel tùy chỉnh nào.</li>"
                "<li><strong>Giới hạn dung lượng tối đa (MB):</strong> tự động giữ mỗi ảnh xuất ra dưới mức MB bạn đặt.</li>"
                "<li><strong>Đổi định dạng &amp; sRGB:</strong> chuyển đổi giữa JPEG, PNG và HEIC kèm tùy chọn chuyển về sRGB để màu sắc ổn định trên web.</li>"
                "<li><strong>Xóa dữ liệu nhạy cảm:</strong> gỡ riêng tọa độ GPS và số seri máy ảnh/ống kính trong khi vẫn giữ lại thông số phơi sáng.</li>"
                "<li><strong>Đóng dấu bản quyền &amp; khung EXIF:</strong> áp dụng mẫu dấu chữ/logo đã lưu (hỗ trợ đánh số <code>{index}</code>) hoặc khung viền EXIF gọn gàng cho cả lô ảnh.</li>"
                "</ul>"
                f'<figure><img src="{SHOTS}wm-editor-en.webp" alt="Trình chỉnh sửa dấu bản quyền trong Flipic Lens hiển thị xem trước dấu chữ lặp chéo với thanh trượt góc xoay và độ mờ" width="1440" height="900" loading="lazy">'
                "<figcaption>Áp dụng dấu bản quyền chữ hoặc logo dùng lại nhiều lần cho bất kỳ lô ảnh nào mà không sửa đổi ảnh gốc.</figcaption></figure>"
                '<p>Cần kiểm tra kỹ siêu dữ liệu trước khi xuất? Xem thêm <a href="/vi/guides/view-exif-data-photo-info-mac/">cách xem EXIF và thông tin ảnh đầy đủ trên Mac</a>, '
                'hoặc ghép nhiều ảnh đã nén thành một tấm bằng <a href="/vi/guides/combine-photos-side-by-side-vertical-mac/">hướng dẫn ghép ảnh cạnh nhau &amp; nối dài trên Mac</a>.</p>'
            ),
            "howto": [
                "Mở thư mục ảnh trong Flipic Lens (hoặc chọn một nhóm ảnh cụ thể)",
                "Nhấn ⇧⌘C để mở Chuyển đổi hàng loạt, chọn JPEG/PNG/HEIC, kích thước cạnh dài hoặc giới hạn dung lượng MB",
                "Tùy chọn bật sRGB, xóa GPS/số seri hoặc đóng dấu bản quyền, chọn thư mục xuất rồi bắt đầu",
            ],
            "faq": [
                [
                    "Thu nhỏ hàng loạt có ghi đè lên ảnh gốc không?",
                    "Không bao giờ. Flipic Lens luôn lưu kết quả vào thư mục đích hoặc thư mục con riêng biệt, không ghi đè tệp trùng tên và cho phép nhấn Hủy/Esc giữa chừng.",
                ],
                [
                    "Tôi có thể nén ảnh để mỗi tấm dưới 1.5 MB hoặc 2 MB không?",
                    "Có. Cả Xuất ảnh (⌘S) và Chuyển đổi hàng loạt (⇧⌘C) đều hỗ trợ đặt ngưỡng dung lượng tối đa theo MB.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/copy-text-from-image-mac-offline/",
            "title": "Sao chép chữ từ ảnh trên Mac ngoại tuyến (OCR miễn phí)",
            "short": "Sao chép chữ từ ảnh ngoại tuyến (Mac)",
            "desc": "Sao chép chữ trực tiếp từ ảnh chụp màn hình, tài liệu và ảnh trên Mac không cần tải lên. OCR miễn phí tức thì và model bảng 13 MB.",
            "summary": "OCR ngoại tuyến tức thì khi mở ảnh, dán bảng vào Excel, không tải lên",
            "body": (
                "<p>Lấy đoạn văn bản từ ảnh chụp màn hình, hóa đơn, áp phích hay bảng biểu in sẵn không đáng để phải tải tài liệu nhạy cảm lên một trang web OCR trực tuyến. "
                '<strong><a href="/vi/">Flipic Lens</a></strong> chạy nhận diện chữ ngoại tuyến ngay khoảnh khắc bạn mở ảnh — hoàn toàn miễn phí và không phải chờ đợi.</p>'
                f'<figure><img src="{SHOTS}browse-01.webp" alt="Trình xem ảnh Flipic Lens sẵn sàng chọn và sao chép chữ ngoại tuyến ngay khi duyệt thư mục" width="1440" height="900" loading="lazy">'
                "<figcaption>Mở bất kỳ ảnh hay ảnh chụp màn hình nào rồi kéo chuột bôi đen chữ ngay, hoặc chuột phải › Sao chép toàn bộ chữ trong ảnh.</figcaption></figure>"
                "<h2>Vì sao OCR trong Flipic Lens rất nhẹ nhàng và tiện lợi</h2>"
                "<ul>"
                "<li><strong>Nhận diện ngay khi mở + quét trước ảnh kế cận:</strong> khi bạn nhấn phím mũi tên lướt thư mục, ảnh trước và ảnh sau đã được nhận diện sẵn ở nền.</li>"
                "<li><strong>Model độ chính xác cao tùy chọn ~13 MB:</strong> tải một lần trong <em>Cài đặt › Xem ảnh › Văn bản</em> (PP-OCRv6 Small, Apache-2.0) để đọc chữ trên ảnh chụp màn hình, "
                "tài liệu và hóa đơn sạch hơn hẳn — đồng thời <strong>dán bảng biểu trực tiếp vào Excel hoặc Numbers giữ nguyên từng ô</strong>.</li>"
                "<li><strong>Riêng tư &amp; ngoại tuyến 100%:</strong> hợp đồng, giấy tờ tùy thân và ảnh chụp code của bạn không bao giờ rời khỏi máy Mac.</li>"
                "<li><strong>Tìm kiếm theo chữ trong cả thư mục (Pro):</strong> nhấn <kbd>⌘F</kbd> và gõ từ khóa như “hóa đơn” hay “WiFi” để lọc ra mọi tấm ảnh có chứa nội dung đó.</li>"
                "</ul>"
                f'<figure><img src="{SHOTS}pro-text-en.webp" alt="Tìm kiếm văn bản trong Flipic Lens đang lọc thư mục ảnh theo từ khóa invoice" width="1440" height="900" loading="lazy">'
                "<figcaption>Sao chép chữ trong từng ảnh đang mở là miễn phí; bản Pro bổ sung tìm kiếm chữ trên toàn thư mục bằng ⌘F.</figcaption></figure>"
                '<p>Bạn muốn đọc chú thích hay thông số nhúng sẵn trong tệp ảnh thay vì chữ trên hình? Hãy xem <a href="/vi/guides/view-exif-data-photo-info-mac/">cách xem EXIF và thông tin ảnh đầy đủ trên Mac</a> '
                'hoặc tìm hiểu <a href="/vi/guides/mac-preview-next-image/">cách chuyển ảnh tiếp theo trong Preview trên Mac</a>.</p>'
            ),
            "howto": [
                "Mở bất kỳ ảnh chụp màn hình, ảnh tài liệu hoặc bức ảnh nào trong Flipic Lens",
                "Kéo chuột chọn trực tiếp văn bản trên ảnh hoặc chuột phải › Sao chép toàn bộ chữ trong ảnh",
                "Tùy chọn: tải model ngoại tuyến ~13 MB trong Cài đặt › Xem ảnh › Văn bản để tăng độ chính xác và dán bảng biểu giữ nguyên cột vào Excel/Numbers",
            ],
            "faq": [
                [
                    "Sao chép chữ từ ảnh trong Flipic Lens có miễn phí và ngoại tuyến không?",
                    "Có. Nhận diện chữ tích hợp sẵn và model độ chính xác cao tùy chọn ~13 MB đều chạy hoàn toàn ngoại tuyến, miễn phí trên máy Mac của bạn — không có dữ liệu nào bị tải lên mạng.",
                ],
                [
                    "Tôi có thể dán bảng biểu đã nhận diện trực tiếp vào Excel hoặc Numbers không?",
                    "Có. Sau khi tải model tùy chọn ~13 MB trong Cài đặt › Xem ảnh › Văn bản, bảng biểu sao chép ra sẽ giữ nguyên hàng và cột khi dán vào Excel hoặc Numbers.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/mac-photo-viewer-like-windows/",
            "title": "Trình xem ảnh Mac giống Windows: mũi tên, cuộn zoom, ⌘⌫",
            "short": "Trình xem ảnh Mac giống Windows",
            "desc": "Tìm trình xem ảnh trên Mac giống Windows Photos? Lướt cả thư mục bằng phím mũi tên, cuộn chuột để zoom, xóa bằng ⌘⌫ và đặt mặc định qua ⌘I.",
            "summary": "Lướt thư mục bằng phím mũi tên, cuộn chuột zoom, xóa ⌘⌫ và đặt mặc định qua ⌘I",
            "body": (
                "<p>Nếu bạn mới chuyển từ Windows sang Mac, có lẽ cú sốc đầu tiên là trải nghiệm xem ảnh: "
                "trên Windows, bạn nhấp đúp vào bất kỳ tấm ảnh nào là có thể nhấn <kbd>←</kbd> <kbd>→</kbd> để lướt cả thư mục, "
                "cuộn con lăn chuột để phóng to/thu nhỏ và nhấn Delete để xóa ảnh xấu. Trên macOS, ứng dụng <strong>Preview</strong> "
                "mặc định chỉ mở duy nhất một tệp bạn vừa nhấp nên mọi thói quen quen thuộc đều bị gián đoạn.</p>"
                f'<figure><img src="{SHOTS}filmstrip.webp" alt="Flipic Lens hiển thị dải ảnh thu nhỏ phía dưới và duyệt cả thư mục bằng phím mũi tên" width="1440" height="900" loading="lazy">'
                "<figcaption>Nhấp đúp một ảnh bất kỳ trong Flipic Lens để duyệt cả thư mục mượt mà giống Windows Photo Viewer.</figcaption></figure>"
                "<h2>Những thao tác giống Windows mà bạn cần trên Mac</h2>"
                "<ul>"
                "<li><strong>Phím mũi tên ← → lướt cả thư mục:</strong> không cần bôi đen trước bằng <kbd>⌘A</kbd>. Flipic Lens tự đọc danh sách ảnh cùng thư mục theo đúng thứ tự Finder (hoặc đổi nhanh sang Tên, Ngày chụp, Dung lượng qua menu <kbd>⇅</kbd>).</li>"
                "<li><strong>Cuộn chuột để zoom tại con trỏ:</strong> di chuột đến khuôn mặt hoặc chi tiết cần xem rồi cuộn bánh xe chuột hoặc chụm/mở trackpad. Muốn soi nét tức thì ở tỷ lệ 100%, chỉ cần giữ phím <kbd>0</kbd>; thả ra ảnh tự về vừa khít cửa sổ.</li>"
                "<li><strong>Xóa nhanh ảnh xấu bằng ⌘⌫:</strong> trên Mac phím xóa sang Thùng rác là <kbd>⌘⌫</kbd> (Command + Delete). Ảnh bị chuyển an toàn vào Thùng rác (Trash), có thể nhấn <kbd>⌘Z</kbd> để hoàn tác ngay lập tức nếu lỡ tay.</li>"
                "<li><strong>Phím tắt quen tay khác:</strong> nhấn <kbd>R</kbd> / <kbd>L</kbd> để xoay phải/trái không suy giảm chất lượng, <kbd>Space</kbd> để vừa khít cửa sổ, <kbd>I</kbd> để xem EXIF và <kbd>⌘F</kbd> để xem toàn màn hình.</li>"
                "</ul>"
                "<h2>Cách đặt Flipic Lens làm trình xem ảnh mặc định (⌘I)</h2>"
                "<p>Bạn chỉ mất khoảng 15 giây để mỗi lần nhấp đúp ảnh trên Mac đều mở ra trải nghiệm quen thuộc:</p>"
                "<ol>"
                "<li>Tải và cài đặt <strong><a href=\"/vi/\">Flipic Lens</a></strong> (miễn phí, mã nguồn mở, đã được Apple chứng thực) vào thư mục Ứng dụng (Applications).</li>"
                "<li>Trong Finder, chọn một tệp ảnh (ví dụ <code>.jpg</code>) rồi nhấn <kbd>⌘I</kbd> (Get Info / Lấy thông tin).</li>"
                "<li>Mở rộng mục <strong>Mở bằng (Open with)</strong>, chọn <strong>Flipic Lens</strong> từ danh sách thả xuống.</li>"
                "<li>Nhấn nút <strong>Thay đổi tất cả… (Change All…)</strong> và xác nhận. Lặp lại thao tác tương tự cho <code>.png</code>, <code>.heic</code> hoặc <code>.webp</code> nếu bạn muốn, hoặc dùng nút một chạm ngay trong <em>Cài đặt (⌘,) › Chung</em> của Flipic Lens.</li>"
                "</ol>"
                "<h2>So sánh nhanh Preview, Quick Look và Flipic Lens</h2>"
                "<table><thead><tr><th>Thao tác kiểu Windows</th><th>Preview</th><th>Quick Look (Space)</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>Nhấp đúp 1 ảnh, nhấn ← → xem ảnh kế</td><td>Không</td><td>Chỉ khi ở Finder</td><td>Có (mặc định)</td></tr>"
                "<tr><td>Cuộn con lăn chuột để zoom</td><td>Khác thói quen</td><td>Không</td><td>Có (zoom tại con trỏ)</td></tr>"
                "<tr><td>Giữ phím xem nét 100%</td><td>Không</td><td>Không</td><td>Có (giữ phím 0)</td></tr>"
                "<tr><td>Xóa nhanh vào Thùng rác (⌘⌫)</td><td>Hạn chế</td><td>Có</td><td>Có + Hoàn tác ⌘Z</td></tr>"
                "<tr><td>Hỗ trợ WebP, AVIF, PSD, RAW</td><td>Một phần</td><td>Cơ bản</td><td>Hơn 46 định dạng</td></tr>"
                "</tbody></table>"
                "<p>Nếu bạn muốn tìm hiểu vì sao Preview lại hoạt động như vậy, hãy đọc thêm bài "
                '<a href="/vi/guides/mac-preview-next-image/">cách chuyển ảnh tiếp theo trong Preview trên Mac</a>. '
                "Cần đối chiếu các lựa chọn miễn phí khác? Xem "
                '<a href="/vi/guides/open-source-image-viewers-mac/">so sánh các trình xem ảnh mã nguồn mở cho Mac</a>.</p>'
            ),
            "howto": [
                "Tải và kéo Flipic Lens vào thư mục Applications trên Mac",
                "Trong Finder, chọn một tệp .jpg, nhấn ⌘I › Mở bằng › chọn Flipic Lens › nhấn Thay đổi tất cả…",
                "Nhấp đúp bất kỳ ảnh nào để lướt bằng ← →, cuộn chuột để zoom, giữ 0 soi nét 100% và nhấn ⌘⌫ để xóa vào Thùng rác",
            ],
            "faq": [
                [
                    "Trên Mac có trình xem ảnh nào giống Windows Photo Viewer miễn phí không?",
                    "Có. Flipic Lens là trình xem ảnh miễn phí, mã nguồn mở (giấy phép MIT) cho phép nhấp đúp một ảnh rồi dùng phím mũi tên ← → lướt cả thư mục, cuộn chuột để phóng to và xóa bằng ⌘⌫.",
                ],
                [
                    "Làm sao để xóa ảnh bằng bàn phím khi đang xem trên Mac?",
                    "Nhấn ⌘⌫ (Command + Delete) để chuyển ảnh đang xem vào Thùng rác. Trên Flipic Lens bạn có thể nhấn ⌘Z để hoàn tác nếu xóa nhầm, và với cặp RAW+JPG ứng dụng có thể xử lý đồng bộ.",
                ],
                [
                    "Đặt Flipic Lens làm mặc định qua ⌘I có ảnh hưởng đến ảnh gốc không?",
                    "Không. Thao tác Thay đổi tất cả… trong ⌘I chỉ đổi ứng dụng dùng để mở loại tệp đó, hoàn toàn không chỉnh sửa hay di chuyển ảnh của bạn.",
                ],
                [
                    "Tôi có thể giữ nguyên giao diện sạch sẽ không thanh công cụ rườm rà không?",
                    "Có. Mặc định Flipic Lens chỉ hiển thị ảnh và dải điều hướng gọn gàng. Các bảng nâng cao như EXIF (I) hay lớp soi kỹ thuật (H/J/K/A) chỉ hiện ra khi bạn gọi.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/batch-convert-heic-to-jpg-mac/",
            "title": "Đổi ảnh HEIC sang JPG hàng loạt trên Mac (4 cách nhanh)",
            "short": "Đổi HEIC sang JPG hàng loạt trên Mac",
            "desc": "Hướng dẫn chuyển đổi ảnh iPhone HEIC sang JPG hàng loạt trên Mac bằng Finder Quick Action, Preview, lệnh sips và Flipic Lens ⇧⌘C ngoại tuyến.",
            "summary": "4 cách đổi ảnh iPhone HEIC sang JPG hàng loạt trên Mac không cần tải lên web",
            "body": (
                "<p>Ảnh chụp từ iPhone mặc định được lưu dưới định dạng <strong>HEIC</strong> để tiết kiệm dung lượng mà vẫn giữ chất lượng cao. "
                "Tuy nhiên, nhiều cổng nộp hồ sơ, phần mềm chỉnh sửa cũ hoặc máy Windows vẫn yêu cầu định dạng <strong>JPG</strong>. "
                "Thay vì tải ảnh cá nhân lên các trang web chuyển đổi trực tuyến, bạn có 4 cách hoàn toàn ngoại tuyến ngay trên máy Mac.</p>"
                "<h2>1. Dùng Finder Quick Action (nhanh nhất cho thao tác cơ bản)</h2>"
                "<ol>"
                "<li>Mở thư mục chứa ảnh HEIC trong Finder và chọn tất cả ảnh cần đổi (<kbd>⌘A</kbd>).</li>"
                "<li>Nhấn chuột phải › <strong>Tác vụ nhanh (Quick Actions)</strong> › <strong>Chuyển đổi hình ảnh (Convert Image)</strong>.</li>"
                "<li>Chọn định dạng <strong>JPEG</strong>, kích thước ảnh (Nhỏ / Trung bình / Lớn / Thực tế) và giữ hay bỏ tùy chọn siêu dữ liệu (Metadata).</li>"
                "<li>Nhấn <strong>Chuyển đổi sang JPEG</strong>. Các tệp mới sẽ được lưu ngay trong cùng thư mục.</li>"
                "</ol>"
                "<p>Ưu điểm là không cần cài thêm phần mềm; nhược điểm là bạn không chỉnh được mức chất lượng nén cụ thể (ví dụ 85%), không đặt được giới hạn dung lượng MB hay đổi sang thư mục xuất riêng.</p>"
                "<h2>2. Dùng ứng dụng Preview (Xem trước)</h2>"
                "<p>Chọn các ảnh HEIC, mở bằng <strong>Preview</strong>, nhấn <kbd>⌘A</kbd> trong thanh bên trái để chọn tất cả, "
                "sau đó vào <strong>Tệp › Xuất hình ảnh đã chọn…</strong>. Nhấp <strong>Tùy chọn</strong> để chọn định dạng JPEG và kéo thanh trượt chất lượng. "
                "Cách này tiện cho 10–30 ảnh nhưng dễ chậm máy nếu bạn cần đổi hàng trăm tấm cùng lúc.</p>"
                "<h2>3. Dùng dòng lệnh sips trong Terminal</h2>"
                "<p>Nếu thích thao tác nhanh bằng dòng lệnh trên macOS, công cụ <code>sips</code> có sẵn sẵn mà không cần cài Homebrew:</p>"
                "<pre><code>mkdir -p jpg_out\nfor f in *.HEIC *.heic; do\n  [ -f \"$f\" ] &amp;&amp; sips -s format jpeg -s formatOptions 85 \"$f\" --out \"jpg_out/${f%.*}.jpg\"\ndone</code></pre>"
                "<p>Lệnh trên chuyển toàn bộ tệp HEIC trong thư mục hiện tại sang JPG chất lượng 85% và lưu vào thư mục con <code>jpg_out</code>.</p>"
                "<h2>4. Dùng Flipic Lens ⇧⌘C (linh hoạt nhất, ngoại tuyến 100%)</h2>"
                f'<figure><img src="{SHOTS}convert.webp" alt="Hộp thoại Chuyển đổi hàng loạt Flipic Lens đổi HEIC sang JPG với thanh trượt chất lượng và thư mục xuất riêng" width="1440" height="900" loading="lazy">'
                "<figcaption>Nhấn ⇧⌘C trong Flipic Lens để đổi cả thư mục HEIC sang JPG, giới hạn dung lượng MB, chuyển về sRGB và xóa GPS.</figcaption></figure>"
                "<p>Với <strong><a href=\"/vi/\">Flipic Lens</a></strong> (miễn phí, mã nguồn mở), bạn mở thư mục ảnh HEIC và nhấn <kbd>⇧⌘C</kbd> để mở hộp thoại "
                "<strong>Chuyển đổi hàng loạt</strong>. Ngoài đổi HEIC sang JPG/PNG, bạn còn có thể:</p>"
                "<ul>"
                "<li><strong>Giữ nguyên ảnh gốc:</strong> mọi tệp JPG luôn lưu vào thư mục đích riêng biệt, không ghi đè tệp trùng tên.</li>"
                "<li><strong>Kiểm soát chất lượng &amp; dung lượng:</strong> chỉnh thanh trượt chất lượng, giới hạn cạnh dài (1080/1600/2048 px) hoặc đặt giới hạn tối đa theo MB cho từng ảnh.</li>"
                "<li><strong>Chuẩn màu web &amp; riêng tư:</strong> bật chuyển hệ màu về sRGB và tùy chọn xóa tọa độ GPS hoặc số seri máy ảnh trước khi chia sẻ.</li>"
                "<li><strong>Tùy chọn thêm:</strong> chèn sẵn khung EXIF hoặc dấu bản quyền ngay trong cùng một lượt chạy hàng loạt.</li>"
                "</ul>"
                "<p>Cần tìm hiểu sâu hơn về nén ảnh và đặt ngưỡng dung lượng MB? Đọc tiếp "
                '<a href="/vi/guides/batch-resize-compress-images-mac/">hướng dẫn thu nhỏ &amp; nén ảnh hàng loạt trên Mac</a>. '
                "Nếu bạn gặp ảnh đã đổi đuôi nhưng không hiện thumbnail, hãy xem "
                '<a href="/vi/guides/fix-wrong-image-extension-mac/">cách sửa lỗi sai phần mở rộng ảnh trên Mac</a>.</p>'
            ),
            "howto": [
                "Mở thư mục chứa ảnh HEIC trong Flipic Lens (hoặc chọn các ảnh cần chuyển)",
                "Nhấn ⇧⌘C để mở Chuyển đổi hàng loạt và chọn định dạng đầu ra JPEG",
                "Chỉnh mức chất lượng, kích thước cạnh dài, tùy chọn sRGB hoặc xóa GPS, chọn thư mục đích rồi nhấn Bắt đầu",
            ],
            "faq": [
                [
                    "Cách nhanh nhất để đổi HEIC sang JPG trên Mac mà không cài app là gì?",
                    "Chọn các ảnh trong Finder, nhấn chuột phải › Tác vụ nhanh (Quick Actions) › Chuyển đổi hình ảnh › chọn JPEG. Cách này hợp với nhu cầu nhanh, không cần tùy chỉnh sâu.",
                ],
                [
                    "Đổi HEIC sang JPG có làm giảm chất lượng ảnh không?",
                    "JPG là định dạng nén có hao hụt nhưng ở mức chất lượng 85–92% mắt thường gần như không thấy khác biệt, đồng thời ảnh gốc HEIC vẫn được giữ nguyên vẹn.",
                ],
                [
                    "Dùng Flipic Lens ⇧⌘C có giữ lại thông tin ngày chụp và EXIF không?",
                    "Có. Flipic Lens giữ lại thông tin EXIF cơ bản theo mặc định, và bạn có thể tự chọn xóa riêng GPS hoặc số seri máy ảnh nếu cần chia sẻ công khai.",
                ],
                [
                    "Tại sao không nên dùng trang web đổi HEIC sang JPG miễn phí?",
                    "Các trang web yêu cầu tải ảnh cá nhân hoặc tài liệu lên máy chủ bên thứ ba, tốn thời gian chờ đợi với thư mục lớn và tiềm ẩn rủi ro riêng tư. Cả 4 cách trên đều chạy 100% cục bộ trên Mac.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/view-raw-files-mac/",
            "title": "Mở file ảnh RAW trên Mac: CR3, ARW, NEF, DNG & lọc XMP",
            "short": "Mở file RAW (CR3/ARW/NEF/DNG) trên Mac",
            "desc": "Cách mở và lướt ảnh RAW máy ảnh (CR3, ARW, NEF, DNG) trên Mac bằng phím mũi tên, soi nét 100%, chấm 1–5 sao chuẩn XMP và gộp cặp RAW+JPG.",
            "summary": "Lướt RAW CR3/ARW/NEF/DNG cực nhanh, soi nét 100%, chấm sao XMP và RAW+JPG",
            "body": (
                "<p>Sau mỗi buổi chụp, bạn thường phải lọc hàng trăm hoặc hàng nghìn tệp RAW như <strong>Canon CR3/CR2</strong>, "
                "<strong>Sony ARW</strong>, <strong>Nikon NEF</strong>, <strong>Fujifilm RAF</strong> hay <strong>DNG</strong>. "
                "Mở trực tiếp bằng Preview khá chậm và không thể chấm sao, còn nhập thẳng toàn bộ vào Lightroom chỉ để xóa ảnh mờ lại tốn rất nhiều thời gian chờ dựng preview.</p>"
                f'<figure><img src="{SHOTS}inspect-suite-en.webp" alt="Flipic Lens kiểm tra ảnh RAW với biểu đồ sáng RGB, cảnh báo cháy sáng, focus peaking và điểm AF" width="1440" height="900" loading="lazy">'
                "<figcaption>Kiểm tra nhanh độ phơi sáng và độ nét của ảnh RAW ngay trong trình xem miễn phí với H/J/K/A.</figcaption></figure>"
                "<h2>Mở và duyệt hơn 20 định dạng RAW không cần nhập thư viện</h2>"
                "<p><strong><a href=\"/vi/\">Flipic Lens</a></strong> mở trực tiếp thư mục trên máy tính, thẻ SD hoặc ổ cứng ngoài exFAT. "
                "Nhờ kỹ thuật đọc nhanh ảnh xem trước nhúng từ 4 MB đầu tiên của tệp RAW kết hợp bộ nhớ đệm 500 MB trên SSD nội bộ, "
                "bạn có thể nhấn <kbd>←</kbd> <kbd>→</kbd> lướt qua các file CR3, ARW, NEF hay DNG gần như tức thì.</p>"
                "<h2>Quy trình soi nét và chấm chọn ảnh RAW nhanh gọn</h2>"
                "<ol>"
                "<li><strong>Soi nét 100% tại đúng con trỏ:</strong> di chuột vào mắt hoặc chủ thể chính rồi giữ phím <kbd>0</kbd>. Thả phím để quay lại toàn khung hình — nhanh hơn nhiều so với cuộn zoom thủ công.</li>"
                "<li><strong>Dùng bộ công cụ kỹ thuật miễn phí (H / J / K / A):</strong> nhấn <kbd>H</kbd> mở biểu đồ sáng (histogram), <kbd>J</kbd> cảnh báo vùng cháy sáng/bết tối, <kbd>K</kbd> tô nổi vùng nét (focus peaking) và <kbd>A</kbd> xem điểm lấy nét AF máy ảnh đã lưu.</li>"
                "<li><strong>So sánh ảnh chụp liên tiếp:</strong> nhấn <kbd>C</kbd> để đặt 2 tấm cạnh nhau (hoặc <kbd>⇧C</kbd> cho 4 tấm) với thao tác zoom và kéo rê đồng bộ.</li>"
                "<li><strong>Chấm 1–5 sao &amp; nhãn màu chuẩn XMP:</strong> nhấn phím số <kbd>1</kbd>–<kbd>5</kbd> (nhấn lại để xóa sao), <kbd>6</kbd>–<kbd>9</kbd> cho nhãn màu Đỏ/Vàng/Xanh lá/Xanh dương hoặc <kbd>P</kbd> để đánh dấu chọn.</li>"
                "</ol>"
                "<h2>Tương thích hoàn hảo với Lightroom Classic và Capture One</h2>"
                "<p>Với tệp RAW, Flipic Lens <strong>không bao giờ sửa đổi file gốc</strong>. Mọi điểm sao, cờ đánh dấu và nhãn màu "
                "đều được ghi vào tệp sidecar <code>.xmp</code> cùng tên ngay cạnh file ảnh. Khi bạn kéo thư mục vào Lightroom Classic, "
                "Adobe Bridge hoặc Capture One, toàn bộ đánh giá sẽ hiện ra sẵn sàng để bạn bắt đầu chỉnh màu. Bạn cũng có thể nhấn "
                "<kbd>⌘E</kbd> để mở ngay tấm ảnh (ưu tiên tệp RAW) trong trình hậu kỳ yêu thích.</p>"
                "<h2>Xử lý gọn gàng cặp ảnh RAW + JPG</h2>"
                "<p>Nếu máy ảnh của bạn chụp song song cả RAW lẫn JPG, Flipic Lens hiểu rằng chúng là hai nửa của cùng một khoảnh khắc. "
                "Khi xoay 90°, dọn dẹp hoặc xóa vào Thùng rác, ứng dụng hỗ trợ thao tác đồng bộ. Trên bản <strong><a href=\"/vi/pro/\">Pro</a></strong>, "
                "chế độ gộp cặp RAW+JPG còn hiển thị mỗi cặp thành duy nhất một khung hình (nhấn <kbd>V</kbd> để lật qua lại giữa RAW và JPG) giúp danh sách gọn hơn một nửa.</p>"
                "<p>Để kiểm tra sâu hơn thông số ống kính, khẩu độ, số lần chụp (shutter count) hay hồ sơ màu ICC, hãy xem "
                '<a href="/vi/guides/view-exif-data-photo-info-mac/">hướng dẫn xem dữ liệu EXIF đầy đủ trên Mac</a>. '
                "Cần làm quen phím tắt? Đọc thêm "
                '<a href="/vi/guides/mac-preview-next-image/">cách chuyển ảnh bằng phím mũi tên trên Mac</a>.</p>'
            ),
            "howto": [
                "Mở thư mục chứa file CR3, ARW, NEF, RAF hoặc DNG trực tiếp trong Flipic Lens (không cần import)",
                "Lướt bằng phím mũi tên ← →, giữ phím 0 soi nét 100%, dùng H/J/K/A để kiểm tra phơi sáng và vùng nét",
                "Nhấn 1–5 chấm sao và 6–9 gắn nhãn màu chuẩn XMP, sau đó mở trong Lightroom/Capture One bằng ⌘E",
            ],
            "faq": [
                [
                    "Flipic Lens hỗ trợ những định dạng RAW máy ảnh nào?",
                    "Ứng dụng hỗ trợ hơn 20 định dạng RAW phổ biến bao gồm Canon (CR2, CR3), Sony (ARW), Nikon (NEF), Fujifilm (RAF), Adobe DNG, Olympus (ORF), Panasonic (RW2), Pentax (PEF) và nhiều hãng khác.",
                ],
                [
                    "Chấm sao trên file RAW trong Flipic Lens có bị Lightroom bỏ qua không?",
                    "Không. Đánh giá 1–5 sao và nhãn màu được ghi vào tệp sidecar .xmp theo chuẩn quốc tế mà Lightroom Classic, Bridge và Capture One đều tự động đọc khi mở thư mục.",
                ],
                [
                    "Mở thư mục ảnh RAW trên ổ cứng ngoài hoặc thẻ SD có bị chậm không?",
                    "Flipic Lens chỉ đọc phần đầu 4 MB để lấy ảnh xem trước nhanh và lưu tạm vào bộ nhớ đệm 500 MB trên SSD trong máy, giúp những lần duyệt lại mượt mà như trên ổ cứng nội bộ.",
                ],
                [
                    "Chức năng gộp cặp RAW+JPG có bắt buộc mua Pro không?",
                    "Không bắt buộc để xem và lọc RAW: duyệt RAW, soi nét 100%, H/J/K/A và chấm sao XMP đều miễn phí. Tính năng gộp RAW+JPG thành 1 ô duy nhất (nhấn V để chuyển) nằm trong gói Pro tùy chọn.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
        {
            "path": "/vi/guides/fix-wrong-image-extension-mac/",
            "title": "Sửa lỗi ảnh JPG không hiện thumbnail trên Mac (sai đuôi)",
            "short": "Sửa lỗi ảnh sai đuôi không hiện thumbnail",
            "desc": "File JPG không hiện ảnh thu nhỏ trong Finder vì thực chất là PNG hoặc WebP? Cách phát hiện và sửa hàng loạt phần mở rộng ảnh sai miễn phí.",
            "summary": "Phát hiện ảnh PNG/WebP đội lốt .jpg làm lỗi thumbnail Finder và sửa hàng loạt miễn phí",
            "body": (
                "<p>Bạn tải một loạt ảnh về từ web hoặc nhận file qua ứng dụng nhắn tin, thấy chúng có đuôi <code>.jpg</code> "
                "nhưng <strong>Finder chỉ hiện biểu tượng trắng trống trơn</strong>, Preview báo không mở được hoặc Photoshop hiện thông báo lỗi "
                "<em>“Could not complete your request because an unknown or invalid JPEG marker type is found”</em>. "
                "Nguyên nhân rất phổ biến: tệp đó thực chất là <strong>PNG, WebP hoặc AVIF</strong> nhưng bị lưu nhầm phần mở rộng <code>.jpg</code>.</p>"
                "<h2>Tại sao sai đuôi ảnh lại gây lỗi trên Mac?</h2>"
                "<p>Finder và nhiều phần mềm chỉnh sửa dựa vào phần mở rộng tệp để chọn bộ giải mã. Khi bộ giải mã JPEG đọc nhầm "
                "tiêu đề nhị phân (magic bytes) của một ảnh WebP hoặc PNG, quá trình tạo ảnh thu nhỏ (thumbnail) thất bại hoàn toàn. "
                "Tệp ảnh của bạn không hề bị hỏng — nó chỉ đang mặc sai chiếc áo tên tệp.</p>"
                "<h2>Cách 1: Kiểm tra thủ công từng file bằng Terminal</h2>"
                "<p>Nếu chỉ có vài file lẻ, bạn có thể mở Terminal, gõ lệnh <code>file</code> rồi kéo thả bức ảnh vào cửa sổ Terminal và nhấn Enter:</p>"
                "<pre><code>file ~/Downloads/broken-photo.jpg</code></pre>"
                "<p>Nếu kết quả trả về <code>PNG image data</code> hoặc <code>RIFF (little-endian) data, Web/P image</code> thì bạn chỉ cần "
                "đổi lại đuôi thành <code>.png</code> hoặc <code>.webp</code> là thumbnail trong Finder sẽ hiện lại ngay. Tuy nhiên, "
                "làm cách này cho cả thư mục vài trăm ảnh rất mất thời gian.</p>"
                "<h2>Cách 2: Quét và sửa hàng loạt miễn phí bằng Flipic Lens</h2>"
                "<p><strong><a href=\"/vi/\">Flipic Lens</a></strong> đọc trực tiếp định dạng thật từ nội dung tệp thay vì chỉ tin vào đuôi file, "
                "nên ảnh vẫn hiển thị bình thường ngay cả khi đặt sai tên. Hơn thế nữa, ứng dụng có sẵn công cụ phát hiện và sửa hàng loạt hoàn toàn miễn phí:</p>"
                "<ol>"
                "<li>Mở thư mục chứa các file ảnh lỗi trong Flipic Lens. Khi gặp ảnh bị đặt sai đuôi, ứng dụng sẽ tự nhận diện và cảnh báo ngay khi mở.</li>"
                "<li>Vào thanh menu chọn <strong>Công cụ › Sửa phần mở rộng sai… (Tools › Fix Wrong Extensions…)</strong>.</li>"
                "<li>Flipic Lens quét toàn bộ thư mục trong tích tắc và liệt kê rõ từng tệp: phần mở rộng hiện tại (ví dụ <code>.jpg</code>) so với định dạng thật (ví dụ <code>.png</code> hoặc <code>.webp</code>).</li>"
                "<li>Chọn một trong hai cách xử lý: <strong>Đổi tên không hao hụt</strong> về đúng đuôi thật (giữ nguyên 100% chất lượng gốc) hoặc <strong>Chuyển đổi sang JPEG thật</strong> nếu bạn bắt buộc cần định dạng JPG.</li>"
                "</ol>"
                "<h2>Nên đổi tên lại hay chuyển đổi sang JPG thật?</h2>"
                "<table><thead><tr><th>Tình huống của bạn</th><th>Nên chọn</th><th>Lý do</th></tr></thead><tbody>"
                "<tr><td>Chỉ cần xem, lưu trữ hoặc mở trong Photoshop</td><td>Đổi tên về đúng đuôi (.png / .webp)</td><td>Nhanh tức thì, không nén lại, giữ 100% dữ liệu gốc</td></tr>"
                "<tr><td>Cần nộp lên web chỉ nhận JPG</td><td>Chuyển đổi sang JPG thật</td><td>Tạo mã hóa JPEG chuẩn tương thích mọi biểu mẫu</td></tr>"
                "<tr><td>Ảnh có nền trong suốt (thực chất là PNG)</td><td>Đổi tên về .png</td><td>JPEG không hỗ trợ kênh trong suốt alpha</td></tr>"
                "</tbody></table>"
                "<p>Sau khi sửa xong, nếu bạn cần chuyển hàng loạt ảnh iPhone sang JPG chuẩn thì xem thêm "
                '<a href="/vi/guides/batch-convert-heic-to-jpg-mac/">hướng dẫn đổi ảnh HEIC sang JPG hàng loạt trên Mac</a>, '
                "hoặc thu nhỏ kích thước ảnh bằng "
                '<a href="/vi/guides/batch-resize-compress-images-mac/">hướng dẫn thu nhỏ &amp; nén ảnh hàng loạt (⇧⌘C)</a>.</p>'
            ),
            "howto": [
                "Mở thư mục có ảnh JPG không hiện thumbnail trong Flipic Lens",
                "Chọn Công cụ › Sửa phần mở rộng sai… để quét định dạng thật của từng file trong thư mục",
                "Chọn Đổi tên không hao hụt sang đúng đuôi (.png/.webp) hoặc Chuyển đổi sang JPG thật để hoàn tất",
            ],
            "faq": [
                [
                    "Đổi tên file từ .jpg sang .png hoặc .webp có làm mất ảnh không?",
                    "Không. Nếu đó thực chất đã là ảnh PNG hoặc WebP bị ghi sai đuôi, việc đổi tên chỉ sửa nhãn định dạng để Finder và Photoshop đọc đúng bộ giải mã, không chạm tới dữ liệu điểm ảnh.",
                ],
                [
                    "Tại sao Photoshop báo lỗi invalid JPEG marker type?",
                    "Lỗi này xảy ra gần như luôn luôn do tệp có đuôi .jpg nhưng nội dung bên trong lại được mã hóa theo định dạng WebP, PNG hoặc HEIC.",
                ],
                [
                    "Công cụ Sửa phần mở rộng sai trong Flipic Lens có miễn phí không?",
                    "Có. Quét phát hiện, đổi tên đúng định dạng thật và chuyển đổi sang JPEG thật đều hoàn toàn miễn phí và chạy cục bộ trên máy Mac của bạn.",
                ],
                [
                    "Nếu thư mục có cả file HEIC bị lưu nhầm tên .jpg thì ứng dụng có tìm ra không?",
                    "Có. Flipic Lens nhận diện theo chữ ký nhị phân (magic bytes) bên trong file nên phát hiện chính xác các trường hợp nhầm lẫn giữa JPG, PNG, WebP, GIF, HEIC, AVIF và TIFF.",
                ],
            ],
            "title_suffix": False,
            "updated": UPDATED,
            "published": UPDATED,
        },
    ]

    return {
        "code": "vi",
        "T": T,
        "HOME": HOME,
        "HOME_PRO": HOME_PRO,
        "WAITLIST": WAITLIST,
        "VOICES": VOICES,
        "PRO": PRO,
        "GUIDES_HUB": GUIDES_HUB,
        "GUIDES": GUIDES,
    }
