"""Vietnamese (vi) expansion of 10 high-intent competitor and feature guides."""

GUIDES_ADD = {
    "vi": [
        {
            "path": "/vi/guides/irfanview-for-mac/",
            "title": "Thay thế IrfanView trên Mac (2026): 3 trình xem ảnh gốc miễn phí",
            "short": "Thay thế IrfanView trên Mac",
            "desc": "IrfanView chưa có bản DMG chính thức cho macOS. So sánh Flipic Lens (phím mũi tên, EXIF, đổi định dạng hàng loạt), qView và XnView MP — đều là ứng dụng Mac gốc miễn phí.",
            "summary": "Chọn trình xem ảnh gốc trên Mac theo cách bạn duyệt ảnh, đổi kích thước hay chuyển đổi định dạng",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p><strong>Không có bản IrfanView gốc cho Mac.</strong> Trang <a href="https://www.irfanview.com/faq.htm">FAQ của IrfanView</a> chỉ hướng dẫn chạy bản Windows thông qua lớp tương thích. Nếu công việc của bạn bắt buộc cần một plug-in chỉ có trên Windows, hãy xem hướng dẫn ở đó trước.</p>
<h2>Ứng dụng Mac nào hợp với cách dùng IrfanView của bạn?</h2>
<ul><li><a href="/vi/">Flipic Lens</a> mở cả thư mục chỉ từ một bức ảnh, thu phóng ngay tại vị trí con trỏ và đổi định dạng ảnh hàng loạt. Trình xem ảnh và công cụ chuyển đổi hàng loạt đều miễn phí trên macOS 12 trở lên, hỗ trợ cả Intel lẫn Apple silicon.</li>
<li><a href="https://interversehq.com/qview/">qView</a> là lựa chọn tối giản để xem từng bức ảnh trong một cửa sổ gọn gàng, không thừa chi tiết.</li>
<li><a href="https://www.xnview.com/en/xnviewmp/">XnView MP</a> kết hợp trình duyệt ảnh thu nhỏ, sắp xếp tệp và xử lý hàng loạt trên cả Mac lẫn Windows.</li></ul>
<h2>Thử duyệt ảnh bằng phím mũi tên trên Mac</h2>
<p>Dùng nút bấm hoặc phím mũi tên bên dưới để thử thanh ảnh thu nhỏ của Flipic Lens. Khi dùng ứng dụng, bạn chỉ cần nhấp chuột phải vào một ảnh trong Finder, chọn Mở bằng › Flipic Lens rồi dùng <kbd>←</kbd> <kbd>→</kbd> để lật ảnh. Cuộn chuột để phóng to hoặc giữ phím <kbd>0</kbd> để soi nét ở mức 100%.</p>
<div class="paging-demo" role="group" tabindex="0" aria-label="Flipic Lens · Ảnh trước / Ảnh sau">
    <div class="frame" id="frame" data-total="8" data-base="{{SHOTS}}" data-alt="Flipic Lens đang hiển thị ảnh {n} trong thư mục"><img class="on" src="{{SHOTS}}browse-01.webp" alt="Flipic Lens đang hiển thị ảnh 1 trong thư mục" width="1440" height="900" loading="lazy"></div>
    <div class="deck">
      <span class="hint-keys">Đây là cửa sổ thật của Flipic Lens. Nhấn <kbd>←</kbd><kbd>→</kbd> trên bàn phím để lật ảnh</span>
      <span class="keys">
        <button type="button" data-step="-1" aria-label="Ảnh trước"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
        <span class="count" id="count" aria-live="polite">1 / 8</span>
        <button type="button" data-step="1" aria-label="Ảnh sau"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
      </span>
    </div>
  </div>
<h2>Đổi kích thước và chuyển đổi định dạng ảnh hàng loạt</h2>
<p>Chọn nhiều ảnh, nhấn <kbd>⇧⌘C</kbd> để mở <strong>Chuyển đổi định dạng hàng loạt</strong> rồi chọn định dạng và kích thước xuất. Nên xuất ra một thư mục mới trước để dễ đối chiếu với ảnh gốc. Xem thêm hướng dẫn <a href="/vi/guides/batch-convert-heic-to-jpg-mac/">chuyển đổi hàng loạt HEIC sang JPG trên Mac</a>.</p>
<p>Để đặt trình xem mặc định và làm quen thao tác phóng to, xem bài <a href="/vi/guides/mac-photo-viewer-like-windows/">trình xem ảnh Mac giống Windows Photos</a>. Nếu muốn tham khảo thêm các lựa chọn khác, xem danh sách <a href="/vi/guides/open-source-image-viewers-mac/">trình xem ảnh mã nguồn mở cho Mac</a>.</p>""",
            "faq": [
                (
                    "Có tải được file DMG của IrfanView cho macOS không?",
                    "IrfanView chỉ phát hành bản cho Windows. Flipic Lens, qView và XnView MP đều có bộ cài gốc cho Mac.",
                ),
            ],
        },
        {
            "path": "/vi/guides/fastrawviewer-alternative-mac/",
            "title": "Thay thế FastRawViewer trên Mac: so sánh với Flipic Lens",
            "short": "FastRawViewer vs Flipic Lens",
            "desc": "FastRawViewer đọc trực tiếp dữ liệu cảm biến RAW để đo biểu đồ sáng, phơi sáng và lấy nét. Flipic Lens là trình xem thư mục miễn phí để lật ảnh, chấm sao và lọc ảnh nhanh.",
            "summary": "Kiểm tra dữ liệu RAW gốc bằng FastRawViewer, lọc ảnh nhanh bằng Flipic Lens",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Hãy chọn FastRawViewer nếu bạn cần đánh giá dữ liệu RAW gốc từ cảm biến trước bước giải mã màu (demosaic): biểu đồ RAW chuẩn, biên độ cứu vùng cháy sáng, Shadow Boost và kiểm tra bù trừ phơi sáng. Hãy chọn <a href="/vi/">Flipic Lens</a> nếu bạn cần một công cụ thay thế FastRawViewer nhẹ hơn và miễn phí trên Mac để lọc ảnh theo thư mục, có sẵn biểu đồ hiển thị (<kbd>H</kbd>), cảnh báo cháy/bết sáng (<kbd>J</kbd>), báo nét focus peaking (<kbd>K</kbd>), điểm lấy nét AF của máy ảnh (<kbd>A</kbd>), so sánh đồng bộ cạnh nhau, chấm sao và nhãn màu XMP, chế độ Cleanup Mode và bộ nhớ đệm SSD cho ổ cứng ngoài. Bạn hoàn toàn có thể dùng song song cả hai: FastRawViewer khi cần soi biên độ cứu sáng RAW, và Flipic Lens cho vòng lọc ảnh rộng hơn.</p>
<table><thead><tr><th></th><th>FastRawViewer</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Chi phí</td><td>Bản quyền trả phí</td><td>Miễn phí; bản Pro mua một lần (tùy chọn)</td></tr><tr><td>Nhập ảnh hay thư viện</td><td>Không cần catalog; duyệt thẳng thư mục</td><td>Không nhập, không catalog; đọc trực tiếp thư mục</td></tr><tr><td>RAW &amp; kiểm tra ảnh</td><td>Giải mã dữ liệu RAW từ cảm biến; biểu đồ RAW thực, Shadow Boost, xem từng kênh màu, focus peaking</td><td>Mở RAW máy ảnh; giữ 0 phóng 100%; biểu đồ RGB hiển thị (H), cảnh báo cháy sáng (J), focus peaking (K), điểm AF máy ảnh (A)</td></tr><tr><td>Chấm sao &amp; nhãn màu</td><td>Ghi sao và nhãn vào tệp phụ .xmp</td><td>1–5 sao và nhãn màu chuẩn XMP; file RAW dùng tệp phụ .xmp cùng tên</td></tr><tr><td>So sánh cạnh nhau</td><td>Xem lưới và xem đơn; trang chủ không liệt kê chế độ so sánh 2 ảnh đồng bộ</td><td>C cho 2 ảnh, Shift-C cho 4 ảnh, đồng bộ thu phóng</td></tr><tr><td>Nhắm mắt / mờ / chụp liên tiếp</td><td>Không liệt kê trên trang chính thức</td><td>Có: Cleanup Mode tự gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và ảnh mờ ngay trên máy Mac</td></tr><tr><td>Nền tảng</td><td>macOS và Windows</td><td>macOS 12 trở lên</td></tr><tr><td>Mã nguồn mở</td><td>Không</td><td>Có, giấy phép MIT</td></tr></tbody></table>
<h2>Điểm mạnh của FastRawViewer</h2>
<ul><li><strong>Đọc dữ liệu RAW từ cảm biến, không chỉ ảnh xem trước nhúng sẵn.</strong> Ứng dụng giải mã trực tiếp file RAW để tính biểu đồ và thống kê dữ liệu RAW gốc trước khi áp dụng đường cong sáng.</li><li><strong>Công cụ kiểm tra khả năng cứu sáng.</strong> Shadow Boost, xem từng kênh màu và bù trừ phơi sáng giúp bạn biết trước phần mềm hậu kỳ RAW còn kéo lại được bao nhiêu stop.</li><li><strong>Quy trình RAW+JPEG đa nền tảng.</strong> Chạy mượt trên cả macOS và Windows mà không cần tạo catalog.</li></ul>
<h2>Khi nào Flipic Lens phù hợp hơn</h2>
<ul><li><strong>Lật ảnh gọn và kiểm tra hằng ngày.</strong> Nhấp đúp một ảnh rồi dùng phím mũi tên; nhấn <kbd>H</kbd> xem biểu đồ RGB, <kbd>J</kbd> xem vùng cháy/bết sáng, <kbd>K</kbd> bật focus peaking, <kbd>A</kbd> xem điểm AF của máy ảnh và <kbd>0</kbd> để phóng 100% ngay tại con trỏ.</li><li><strong>So sánh đồng bộ &amp; bộ nhớ đệm ổ cứng ngoài.</strong> Nhấn C và Shift-C để đặt 2 hoặc 4 ảnh cạnh nhau với thao tác phóng/kéo đồng bộ; ảnh xem trước từ ổ cứng ngoài được lưu đệm vào SSD nội bộ của máy Mac.</li><li><strong>Chấm sao &amp; nhãn màu theo chuẩn XMP.</strong> Đánh giá 1–5 sao và gắn nhãn màu chuẩn XMP (dùng tệp phụ .xmp cho RAW độc quyền); dấu chọn P được lưu thành thẻ Finder.</li></ul>
<p><strong>Cleanup Mode.</strong> Miễn phí gom nhóm ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và mờ nét ngay trên máy, quyền xóa hoàn toàn do bạn quyết định.<br><strong>Nhỏ gọn, chạy cục bộ &amp; hỗ trợ nhiều máy ảnh.</strong> Dung lượng khoảng 17.2 MB, mã nguồn mở MIT trên Mac; hỗ trợ xuất chọn lọc theo từng định dạng RAW/JPG (CR3, ARW, JPG kèm tùy chọn <code>.xmp</code>), thanh tiến trình xuất trực tiếp có nút Hủy, gắn nhãn màu 6–9 hỗ trợ cả bàn phím số, hoàn tác theo thứ tự thời gian <kbd>⌘Z</kbd> / làm lại <kbd>⇧⌘Z</kbd>, và mở thư mục 50.000 ảnh trên ổ exFAT dưới 1 giây. Bản Pro mua một lần (dùng thử 7 ngày) bổ sung lưới Workbench, bộ lọc định dạng tệp, 3D LUT <code>.cube</code> tùy chỉnh và đối chiếu danh sách tên tệp khách chọn.</p>
<h2>Kết hợp cả hai trong cùng quy trình</h2>
<p>Mở buổi chụp trong FastRawViewer khi bạn cần biểu đồ RAW gốc trước giải mã để kiểm tra vùng sáng cháy có cứu được không. Dùng Flipic Lens cho vòng lọc chính: lật ảnh, soi nét, chấm sao, gắn nhãn màu, lọc theo định dạng RAW của từng máy và xuất các ảnh chọn kèm thanh tiến trình. Xem thêm hướng dẫn <a href="/vi/guides/view-raw-files-mac/">xem nhanh file RAW trên Mac</a>.</p>
<p>Xem thêm các bài so sánh và hướng dẫn lọc ảnh tại <a href="/vi/guides/">danh sách hướng dẫn cho Mac</a>.</p>""",
            "faq": [
                (
                    "FastRawViewer có miễn phí không?",
                    "Không. Phần mềm bán bản quyền trả phí và có bản dùng thử đủ tính năng 30 ngày; bạn có thể kiểm tra mức giá mới nhất trên trang của LibRaw.",
                ),
                (
                    "Biểu đồ của Flipic Lens khác gì so với FastRawViewer?",
                    "FastRawViewer tính biểu đồ từ dữ liệu RAW cảm biến trước khi xử lý tông màu để đo đúng biên độ cứu vùng cháy sáng. Flipic Lens tính nhanh biểu đồ RGB & độ sáng trên ảnh hiển thị (H), đi kèm cảnh báo cháy sáng (J), focus peaking (K) và điểm lấy nét AF (A).",
                ),
                (
                    "Có thể dùng chung FastRawViewer và Flipic Lens không?",
                    "Có. Bạn có thể dùng FastRawViewer để kiểm tra biên độ phơi sáng RAW, còn Flipic Lens để lật ảnh, chấm sao, đánh dấu chọn, xuất chọn lọc RAW/JPG và gom nhóm trong Cleanup Mode.",
                ),
                (
                    "Cả hai có cùng ghi đánh giá và nhãn màu XMP không?",
                    "Có. Cả hai đều ghi đánh giá sao và nhãn màu theo chuẩn XMP, dùng tệp phụ .xmp cùng tên cho file RAW độc quyền.",
                ),
            ],
        },
        {
            "path": "/vi/guides/xnview-mp-alternative-mac/",
            "title": "XnView MP cho Mac vs Flipic Lens: trình xem ảnh nào hợp hơn?",
            "short": "XnView MP vs Flipic Lens",
            "desc": "XnView MP cho Mac hỗ trợ rất nhiều định dạng, xử lý hàng loạt và catalog tùy chọn trên Mac, Windows, Linux. Flipic Lens là trình lọc ảnh Mac gọn nhẹ theo thư mục và XMP.",
            "summary": "XnView MP mạnh về định dạng và xử lý hàng loạt; Flipic Lens gọn cho vòng lọc ảnh nhanh",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Hãy chọn <strong>XnView MP cho Mac</strong> nếu bạn cần một trình xem và quản lý ảnh đa nền tảng mở được danh sách định dạng cực rộng, đổi tên và chuyển đổi hàng loạt kèm catalog tùy chọn. Hãy chọn <a href="/vi/">Flipic Lens</a> nếu nhu cầu chính của bạn là mở một thư mục, lật ảnh bằng phím mũi tên, soi nét và chấm sao buổi chụp mà không phải quản lý catalog. Bạn hoàn toàn có thể giữ XnView MP cho việc chuyển đổi và sắp xếp kho tệp, còn dùng Flipic Lens cho lượt lọc ảnh đầu tiên.</p>
<table><thead><tr><th></th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Chi phí</td><td>Miễn phí cho cá nhân, giáo dục, công lập và phi lợi nhuận; dùng thương mại cần mua bản quyền</td><td>Miễn phí; bản Pro mua một lần (tùy chọn)</td></tr><tr><td>Nhập ảnh hay thư viện</td><td>Duyệt thư mục; có catalog tùy chọn</td><td>Không nhập, không catalog; đọc thẳng thư mục</td></tr><tr><td>Ảnh RAW</td><td>Xem được RAW máy ảnh; không phải phần mềm hậu kỳ RAW</td><td>Mở RAW máy ảnh; nhấn 0 phóng 100% tại vị trí con trỏ</td></tr><tr><td>Chấm sao</td><td>Tệp phụ XMP, trao đổi sao với Lightroom và Bridge</td><td>1–5 sao chuẩn XMP; file RAW dùng tệp phụ .xmp cùng tên</td></tr><tr><td>So sánh cạnh nhau</td><td>Image Compare tối đa 4 ảnh</td><td>C cho 2 ảnh, Shift-C cho 4 ảnh, đồng bộ thu phóng</td></tr><tr><td>Nhắm mắt / mờ / chụp liên tiếp</td><td>Không liệt kê trên trang chính thức</td><td>Có: Cleanup Mode gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và ảnh mờ ngay trên máy Mac</td></tr><tr><td>Nền tảng</td><td>macOS, Windows và Linux</td><td>macOS 12 trở lên</td></tr><tr><td>Mã nguồn mở</td><td>Không</td><td>Có, giấy phép MIT</td></tr></tbody></table>
<h2>Điểm mạnh của XnView MP</h2>
<ul><li><strong>Độ phủ định dạng rất rộng.</strong> Mở được danh sách dài các định dạng ảnh và RAW máy ảnh, kèm cả PDF, DICOM và nhiều tệp chuyên biệt khác.</li><li><strong>Công cụ hàng loạt đầy đủ.</strong> Chuyển đổi hàng loạt, đổi tên hàng loạt và bộ xử lý hàng loạt dùng chung với XnConvert.</li><li><strong>Đa nền tảng và có catalog.</strong> Chạy trên macOS, Windows và Linux, có thêm cơ sở dữ liệu SQLite tùy chọn để tìm kiếm theo sao, nhãn màu, từ khóa và metadata.</li></ul>
<p><strong>Image Compare.</strong> Cho phép so sánh tối đa 4 ảnh trong cùng một khung xem.</p>
<h2>Khi nào Flipic Lens hợp tay hơn</h2>
<ul><li><strong>Không có catalog phải chăm.</strong> Mở thư mục là lật ảnh ngay; không bước nhập, không thư viện phát sinh.</li><li><strong>Soi nét và so sánh nhanh.</strong> Nhấn 0 để phóng 100% ngay vị trí con trỏ; nhấn C và Shift-C để so sánh 2 hoặc 4 ảnh với thao tác phóng và kéo đồng bộ.</li><li><strong>Chấm sao chuẩn XMP.</strong> Đánh giá 1–5 sao, tự tạo tệp phụ .xmp cùng tên cho file RAW độc quyền; dấu chọn P lưu thành thẻ Finder.</li></ul>
<p><strong>Cleanup Mode.</strong> Miễn phí gom nhóm ảnh chụp liên tiếp gần giống nhau, ảnh trùng, nhắm mắt và mờ nét ngay trên máy Mac; bạn tự xem lại rồi mới xóa.<br><strong>Gọn, miễn phí và chạy cục bộ.</strong> Khoảng 17.2 MB, mã nguồn mở MIT trên Mac. Bản Pro mua một lần kèm 7 ngày dùng thử, bổ sung lưới dự án Workbench.</p>
<h2>Dùng chung cả hai</h2>
<p>Giữ XnView MP cho các việc như đổi định dạng đặc thù, đổi tên hàng loạt, tìm kiếm trong catalog và làm việc xuyên hệ điều hành. Dùng Flipic Lens khi bạn muốn ngồi gọn trong một thư mục để lọc ảnh nhanh. Vì cả hai đều ghi được sao XMP, bạn nên chọn một ứng dụng cố định cho bước chấm sao để tệp phụ luôn gọn gàng.</p>
<p>Xem thêm các bài so sánh trình xem ảnh Mac tại <a href="/vi/guides/">mục hướng dẫn Flipic Lens</a>.</p>""",
            "faq": [
                (
                    "XnView MP có miễn phí không?",
                    "Miễn phí cho mục đích cá nhân, giáo dục, cơ quan công lập và tổ chức phi lợi nhuận. Sử dụng thương mại trong doanh nghiệp cần mua bản quyền.",
                ),
                (
                    "XnView MP có mở được nhiều định dạng hơn Flipic Lens không?",
                    "Có. XnView MP hỗ trợ danh sách định dạng rất rộng, bao gồm cả PDF, DICOM và nhiều định dạng RAW máy ảnh.",
                ),
                (
                    "Có bắt buộc dùng catalog của XnView MP không?",
                    "Không. Bạn vẫn có thể duyệt thẳng thư mục mà không dùng catalog; catalog chỉ là tùy chọn để tìm kiếm nhanh trên kho ảnh lớn.",
                ),
                (
                    "Có dùng chung XnView MP và Flipic Lens được không?",
                    "Được. Dùng XnView MP để chuyển đổi định dạng và sắp xếp kho tệp, còn Flipic Lens để lọc nhanh từng thư mục.",
                ),
            ],
        },
        {
            "path": "/vi/guides/adobe-bridge-alternative-mac/",
            "title": "Thay thế Adobe Bridge trên Mac: so sánh với Flipic Lens khi lọc ảnh",
            "short": "Bridge vs Flipic Lens",
            "desc": "Adobe Bridge là trình quản lý tài nguyên miễn phí mạnh về metadata và xử lý hàng loạt. Flipic Lens là trình lọc ảnh nhẹ trên Mac, mở thư mục và lật ảnh ngay bằng phím mũi tên.",
            "summary": "Adobe Bridge cho metadata và xử lý hàng loạt; Flipic Lens cho vòng lọc thư mục nhanh",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Hãy chọn Adobe Bridge nếu bạn cần một trình duyệt tài nguyên miễn phí với khả năng sửa metadata chuyên sâu, gắn từ khóa, gom bộ sưu tập và chạy lệnh hàng loạt trong hệ sinh thái Adobe. Hãy chọn <a href="/vi/">Flipic Lens</a> nếu bạn đang tìm một giải pháp <strong>thay thế Adobe Bridge</strong> nhẹ hơn trên Mac để mở thẳng thư mục, lật ảnh bằng phím mũi tên, soi nét và chấm sao mà không cần catalog. Bạn cũng có thể dùng cả hai: Bridge cho metadata và xuất hàng loạt, còn Flipic Lens cho vòng lọc ảnh đầu tiên.</p>
<table><thead><tr><th></th><th>Adobe Bridge</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Chi phí</td><td>Miễn phí</td><td>Miễn phí; bản Pro mua một lần (tùy chọn)</td></tr><tr><td>Nhập ảnh hay thư viện</td><td>Duyệt thư mục; có Photo Downloader tùy chọn; không bắt buộc catalog</td><td>Không nhập, không catalog; đọc thẳng thư mục</td></tr><tr><td>Ảnh RAW</td><td>Mở file RAW sang Adobe Camera Raw từ Bridge</td><td>Mở RAW máy ảnh; nhấn 0 phóng 100% tại vị trí con trỏ</td></tr><tr><td>Chấm sao</td><td>Lưu sao trong metadata XMP</td><td>1–5 sao chuẩn XMP; file RAW dùng tệp phụ .xmp cùng tên</td></tr><tr><td>So sánh cạnh nhau</td><td>Lưới và khung xem trước; trang chủ không nêu chế độ 2 ảnh đồng bộ thu phóng</td><td>C cho 2 ảnh, Shift-C cho 4 ảnh, đồng bộ thu phóng</td></tr><tr><td>Nhắm mắt / mờ / chụp liên tiếp</td><td>Không liệt kê trên trang chính thức</td><td>Có: Cleanup Mode gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và mờ nét ngay trên Mac</td></tr><tr><td>Nền tảng</td><td>macOS và Windows</td><td>macOS 12 trở lên</td></tr><tr><td>Mã nguồn mở</td><td>Không</td><td>Có, giấy phép MIT</td></tr></tbody></table>
<h2>Điểm mạnh của Adobe Bridge</h2>
<ul><li><strong>Quản lý metadata và tài nguyên.</strong> Bridge sửa sâu metadata, gắn từ khóa, nhãn màu và sao, đồng thời lọc tệp qua bộ sưu tập và tìm kiếm metadata.</li><li><strong>Tích hợp Adobe Camera Raw.</strong> Mở trực tiếp file RAW trong Camera Raw và gắn liền với Photoshop cùng hệ Creative Cloud.</li><li><strong>Xử lý hàng loạt.</strong> Đổi tên hàng loạt, xuất hàng loạt, tạo trang liên hệ PDF và đẩy thẳng lên Adobe Stock hoặc Portfolio.</li></ul>
<h2>Điểm hợp tay của Flipic Lens</h2>
<ul><li><strong>Không cần bước nhập ảnh.</strong> Mở thư mục, nhấp đúp một ảnh rồi nhấn phím mũi tên. Không có catalog cần dựng hay bảo trì.</li><li><strong>Soi nét và so sánh tức thì.</strong> Nhấn 0 để phóng 100% đúng chỗ đặt con trỏ; nhấn C để xem 2 ảnh hoặc Shift-C xem 4 ảnh với thao tác phóng và kéo đồng bộ.</li><li><strong>Lưu đánh giá ngay theo tệp.</strong> Đánh giá 1–5 sao ghi theo chuẩn XMP, tự tạo tệp phụ .xmp cùng tên với RAW độc quyền. Dấu chọn P lưu thành thẻ Finder.</li></ul>
<p><strong>Cleanup Mode.</strong> Miễn phí gom nhóm ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và ảnh mờ ngay trên máy. Không có tệp nào bị xóa cho đến khi bạn tự bấm Chuyển vào Thùng rác.<br><strong>Nhẹ, cục bộ &amp; mượt trên ổ cứng ngoài dung lượng lớn.</strong> Khoảng 17.2 MB, mã nguồn mở MIT trên Mac; mở thư mục 50.000 ảnh trên ổ exFAT dưới 1 giây và thư mục Workbench 170.000 ảnh trong khoảng 2 giây, hỗ trợ xuất chọn lọc theo từng định dạng RAW/JPG, thanh tiến trình xuất trực tiếp kèm nút Hủy và hoàn tác <kbd>⌘Z</kbd> / làm lại <kbd>⇧⌘Z</kbd> theo thứ tự thời gian. Bản Pro mua một lần (dùng thử 7 ngày) bổ sung lưới dự án Workbench và bộ lọc định dạng tệp.</p>
<h2>Kết hợp cả hai trong công việc</h2>
<p>Dùng Bridge khi công việc đòi hỏi biên tập metadata, từ khóa, Adobe Camera Raw hoặc bàn giao hàng loạt theo chuẩn Adobe. Dùng Flipic Lens khi bạn muốn mở đúng thư mục đó — đặc biệt trên ổ cứng ngoài dung lượng lớn — để lọc nhanh mà không phải nhập ảnh. Flipic Lens ghi sao và nhãn màu chuẩn XMP, đồng thời tự đọc lại số sao bạn vừa sửa trong Bridge. Xem thêm <a href="/vi/features/">tổng quan tính năng lọc ảnh của Flipic Lens</a> và <a href="/vi/guides/view-raw-files-mac/">hướng dẫn xem nhanh file RAW trên Mac</a>.</p>
<p>Xem thêm các bài so sánh công cụ duyệt và lọc ảnh tại <a href="/vi/guides/">danh sách hướng dẫn cho Mac</a>.</p>""",
            "faq": [
                (
                    "Adobe Bridge có miễn phí không?",
                    "Có. Adobe cung cấp Bridge miễn phí riêng biệt, không bắt buộc mua các gói trả phí của Creative Cloud.",
                ),
                (
                    "Dùng Bridge có cần cài Photoshop không?",
                    "Không. Bridge là trình duyệt tệp và quản lý tài nguyên độc lập; nó chỉ liên kết thêm với ứng dụng Adobe khi máy bạn có cài sẵn.",
                ),
                (
                    "Cả Bridge và Flipic Lens có cùng chấm sao được không?",
                    "Có. Cả hai đều gắn sao và nhãn màu được; Flipic Lens ghi theo chuẩn XMP và tự động cập nhật lại nếu bạn thay đổi số sao bên Bridge.",
                ),
                (
                    "Nên dùng ứng dụng nào để lọc ảnh?",
                    "Dùng Bridge nếu bạn cần chỉnh metadata, từ khóa và xuất hàng loạt Adobe ngay trong cùng một lượt. Dùng Flipic Lens nếu bạn muốn mở thư mục cực nhanh, lật ảnh bằng phím mũi tên, chạy mượt trên ổ cứng ngoài exFAT và lọc vòng đầu không cần catalog.",
                ),
            ],
        },
        {
            "path": "/vi/guides/photo-mechanic-alternative-mac/",
            "title": "Thay thế Photo Mechanic cho Mac: trình lọc ảnh miễn phí, gọn nhẹ",
            "short": "Thay thế Photo Mechanic",
            "desc": "Photo Mechanic là phần mềm trả phí chuyên sâu với hệ tính năng rất rộng. Flipic Lens là trình xem ảnh Mac miễn phí, mã nguồn mở dành cho việc lật ảnh, soi nét, chấm sao và đánh dấu chọn.",
            "summary": "Lựa chọn nhẹ và miễn phí hơn khi bạn chỉ cần lật ảnh, soi nét, chấm sao và đánh dấu",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Photo Mechanic là trình duyệt ảnh chuyên nghiệp trả phí rất lâu đời của Camera Bits. Phần mềm này được xây dựng cho quy trình nạp thẻ khối lượng lớn, duyệt ảnh, lọc ảnh, biên tập metadata và tải lên máy chủ, làm được nhiều việc hơn <a href="/vi/">Flipic Lens</a> rất nhiều. Nếu nhu cầu thực tế của bạn chủ yếu chỉ là mở một thư mục, lật ảnh nhanh, kiểm tra nét, chấm sao và đánh dấu chọn, thì Flipic Lens là lựa chọn miễn phí, mã nguồn mở dành riêng cho phần việc gọn hơn đó.</p>
<h2>Photo Mechanic được thiết kế cho ai</h2>
<p>Photo Mechanic là một bộ công cụ quy trình khép kín. Điểm mạnh của nó là sao chép thẻ nhớ và lọc ảnh ngay trong lúc đang nạp (ingest), bảng contact sheet để duyệt số lượng lớn, từ khóa và mẫu chú thích IPTC, sao chép/xóa/đổi tên hàng loạt, so sánh cạnh nhau và đẩy ảnh lên thư viện trực tuyến hay dịch vụ giao ảnh. Hãng còn có bản Plus tích hợp cơ sở dữ liệu để lập danh mục ảnh trên nhiều ổ đĩa.</p>
<p>Chính sự đầy đủ đó là giá trị cốt lõi của nó. Nếu bạn chụp cho khách hàng hay tòa soạn và cần nạp thẻ, nhập metadata, viết chú thích rồi bàn giao trong cùng một nơi, Photo Mechanic vẫn là công cụ toàn diện hơn. Đây là phần mềm trả phí (có dùng thử); bạn nên xem trực tiếp chính sách bản quyền hiện tại của Camera Bits.</p>
<h2>Những gì Flipic Lens làm gọn gàng</h2>
<p>Flipic Lens bắt đầu từ thư mục, không phải từ catalog. Bạn tự chép thẻ vào máy hoặc ổ cứng, nhấp đúp một ảnh bất kỳ rồi nhấn <kbd>←</kbd> <kbd>→</kbd> để đi hết thư mục. Không có bước nhập ảnh và không có thư viện phải quản lý. Đó là phạm vi hẹp hơn Photo Mechanic — và cũng là chủ đích thiết kế.</p>
<p>Các phím tắt cốt lõi cho việc lọc ảnh đều có sẵn. Nhấn <kbd>0</kbd> để phóng 100% đúng vị trí con trỏ kiểm tra nét. Nhấn <kbd>1</kbd> đến <kbd>5</kbd> để chấm sao, <kbd>P</kbd> để đánh dấu ảnh giữ lại. Nhấn <kbd>C</kbd> xem 2 ảnh cạnh nhau hoặc <kbd>⇧C</kbd> xem 4 ảnh với thao tác phóng và kéo đồng bộ. Cleanup Mode tự gom ảnh chụp liên tiếp, ảnh trùng hệt nhau, ảnh nhắm mắt và ảnh mờ ngay trên máy Mac trước khi bạn quyết định xóa. Tất cả tính năng xem, chấm sao, đánh dấu, so sánh cạnh nhau và Cleanup Mode đều miễn phí.</p>
<figure><img class="shot" src="{{SHOTS}}filmstrip.webp" alt="Thanh ảnh thu nhỏ và thao tác lật ảnh bằng phím mũi tên trong Flipic Lens" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Flipic Lens: mở một bức ảnh bất kỳ rồi lật nhanh qua cả thư mục.</figcaption></figure>
<h2>Điểm khác nhau giữa hai phần mềm</h2>
<p>Photo Mechanic mạnh hơn hẳn khi công việc yêu cầu tự động nạp thẻ, điền metadata chi tiết, gắn từ khóa và giao ảnh trực tiếp. Flipic Lens mạnh hơn khi bạn muốn mở một thư mục ngay lập tức — kể cả 50.000 đến 170.000 ảnh trên ổ cứng ngoài exFAT — và đánh giá từng khung hình mà không cần catalog. Từ bản 1.0.83–1.0.86 trở đi, Flipic Lens còn có xuất chọn lọc theo từng định dạng RAW/JPG (chọn riêng CR3, ARW hoặc JPG kèm tùy chọn tệp phụ <code>.xmp</code>), thanh tiến trình xuất hàng loạt có nút Hủy, bộ lọc loại tệp và khoảng ngày chụp (<kbd>⇧D</kbd>) trong Workbench, nhãn màu phím 6–9 hỗ trợ cả bàn phím số, hoàn tác <kbd>⌘Z</kbd> / làm lại <kbd>⇧⌘Z</kbd> theo thứ tự thời gian và tùy chọn chống xóa sao khi bấm lặp phím số. Ứng dụng đọc được tiêu đề và chú thích IPTC lưu trong ảnh (kèm dịch nhanh chú thích) nhưng không dùng để biên tập metadata. Flipic Lens chỉ có bản cho Mac, mã nguồn mở MIT, nặng khoảng 17.2 MB và yêu cầu macOS 12 trở lên.</p>
<p>Photo Mechanic không phải lựa chọn chuyên sâu duy nhất, và Flipic Lens cũng không cố thay thế toàn bộ quy trình đó. Nếu bạn đang cần nạp thẻ tự động, mẫu IPTC và đẩy FTP, hãy tiếp tục dùng Photo Mechanic. Còn khi cần một trình lọc ảnh miễn phí, nhanh, không catalog trên Mac, bạn có thể xem thêm <a href="/vi/features/">tổng quan tính năng trên ổ exFAT &amp; nhiều máy ảnh</a> và <a href="/vi/guides/view-raw-files-mac/">hướng dẫn xem file RAW trên Mac</a>.</p>
<h2>Có thể dùng song song cả hai không?</h2>
<p>Hoàn toàn được. Bạn có thể dùng phần mềm quy trình đầy đủ cho bước nạp thẻ và metadata, rồi mở thẳng thư mục đó bằng trình xem nhẹ hơn để lọc nhanh. Flipic Lens không nhập, không sao chép và không lập catalog; việc mở thư mục không làm di chuyển bất kỳ tệp nào. Trừ khi bạn xoay hoặc cắt ảnh, dữ liệu duy nhất nó ghi xuống chỉ là số sao theo chuẩn XMP; dấu chọn được lưu bằng thẻ Finder nên các phần mềm khác đều đọc lại được. Nếu sau này bạn muốn quay lại quy trình cũ, không có bước chuyển đổi nào phải lo.</p>
<p>Để xem thêm các lựa chọn cùng nhóm, xem <a href="/vi/guides/open-source-image-viewers-mac/">trình xem ảnh mã nguồn mở cho Mac</a>, <a href="/vi/guides/cull-before-lightroom/">cách lọc ảnh trước khi đưa vào Lightroom</a>, hoặc duyệt toàn bộ <a href="/vi/guides/">các bài hướng dẫn và so sánh cho Mac</a>.</p>""",
            "faq": [
                (
                    "Flipic Lens có thay thế hoàn toàn Photo Mechanic được không?",
                    "Không. Photo Mechanic bao phủ cả nạp thẻ, biên tập metadata, gắn từ khóa và giao ảnh; Flipic Lens là trình xem gọn hơn dành cho việc lật ảnh, soi nét, chấm sao, đánh dấu và lọc ảnh. Nếu cần đủ quy trình chuyên sâu, hãy giữ Photo Mechanic.",
                ),
                (
                    "Flipic Lens có miễn phí không?",
                    "Có, miễn phí và mã nguồn mở (MIT). Bản Pro trả phí tùy chọn bổ sung các công cụ dự án và hàng loạt; còn xem ảnh, chấm sao, đánh dấu, so sánh cạnh nhau và Cleanup Mode đều miễn phí.",
                ),
                (
                    "Flipic Lens có nhập hay lập catalog ảnh không?",
                    "Không. Ứng dụng đọc trực tiếp thư mục bạn mở, không tạo thư viện và không nhân bản tệp.",
                ),
            ],
        },
        {
            "path": "/vi/guides/flowvision-alternative/",
            "title": "FlowVision cho macOS vs Flipic Lens khi lọc ảnh RAW",
            "short": "FlowVision vs Flipic Lens",
            "desc": "Link tải FlowVision chính thức cho macOS, so sánh bố cục thác nước (waterfall) với thanh filmstrip điều khiển bằng phím và cách chấm sao, xuất cặp RAW+JPG.",
            "summary": "So sánh trực diện hai trình xem ảnh macOS miễn phí, mã nguồn mở",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Bạn đang tìm bản tải cho Mac? Có thể lấy <a href="https://flowvision.app/en/">FlowVision từ trang chủ chính thức</a> hoặc <a href="https://github.com/netdcy/FlowVision/releases">mục phát hành GitHub</a>. Bố cục thác nước (waterfall) của nó rất tiện khi lướt nhanh các thư mục trộn lẫn ảnh và video. Còn nếu bạn muốn đi qua từng bức ảnh trong buổi chụp, soi nét và chọn xuất file RAW theo số sao, hãy thử trải nghiệm Flipic Lens miễn phí ngay dưới đây.</p>
<h2>So sánh nhanh FlowVision trên macOS và Flipic Lens</h2>
<table><thead><tr><th>Tính năng</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Miễn phí</td><td>Bản cốt lõi miễn phí; Pro mua một lần tùy chọn</td></tr>
<tr><td>Giấy phép</td><td>GPL-3.0</td><td>MIT (trình xem cốt lõi)</td></tr>
<tr><td>macOS tối thiểu</td><td>macOS 11.0+</td><td>macOS 12.0+ (Apple silicon &amp; Intel)</td></tr>
<tr><td>Giao diện chính</td><td>Duyệt dạng thác nước &amp; lưới</td><td>Xem ảnh đơn + thanh filmstrip bên dưới (<a href="/vi/pro/">Workbench Pro</a> cho lưới dự án)</td></tr>
<tr><td>RAW máy ảnh</td><td>Có</td><td>Có (20+ định dạng RAW + xoay 90° không suy hao đồng bộ cặp JPG/RAW)</td></tr>
<tr><td>Phát video</td><td>Tích hợp ngay trong giao diện lưới</td><td>Phát trực tiếp MP4/MOV/M4V theo đúng thứ tự thư mục</td></tr>
<tr><td>Lọc ảnh &amp; sao XMP</td><td>Quản lý tệp, thẻ và đánh giá</td><td>1–5 sao XMP &amp; nhãn màu 6–9 (Lightroom / Capture One đọc được), Cleanup Mode</td></tr>
<tr><td>Kiểm tra nét &amp; sáng</td><td>Xem và phóng to cơ bản</td><td>Miễn phí: giữ <kbd>0</kbd> phóng 100%, <kbd>H</kbd> biểu đồ, <kbd>J</kbd> cháy sáng, <kbd>K</kbd> focus peaking, <kbd>A</kbd> điểm AF</td></tr>
<tr><td>Đệm ổ cứng ngoài / thẻ SD</td><td>Đọc thư mục tiêu chuẩn</td><td>Tích hợp bộ đệm SSD nội bộ 500 MB + tối ưu đọc tuần tự cho HDD</td></tr>
<tr><td>Hợp nhất với</td><td>Duyệt kho tư liệu tham khảo &amp; thư mục trộn ảnh/video</td><td>Lọc ảnh nhanh bằng phím mũi tên sau buổi chụp mà không cần nhập thư viện</td></tr>
</tbody></table>
<h2>FlowVision trên macOS: điểm mạnh và giới hạn</h2>
<p>FlowVision nổi bật khi bạn có thói quen quan sát cả thư mục bằng thị giác. Bố cục thác nước đặc trưng xếp các ảnh nhiều tỉ lệ khung hình cạnh nhau mà không bị cắt xén khó chịu, rất hợp cho thư mục tải xuống, kho ảnh tham khảo thiết kế hoặc thư mục lưu chung ảnh và video. Bạn có thể di chuyển, sao chép, đổi tên, gắn thẻ và chuyển giữa các thư mục ngay lúc duyệt. Ứng dụng viết bằng Swift gốc, giấy phép GPL-3.0 và chạy từ macOS 11.0 trở lên.</p>
<h2>Thử duyệt ảnh theo cách lọc một buổi chụp</h2>
<div class="paging-demo" role="group" tabindex="0" aria-label="Flipic Lens · Ảnh trước / Ảnh sau">
    <div class="frame" id="frame" data-total="8" data-base="{{SHOTS}}" data-alt="Flipic Lens đang hiển thị ảnh {n} trong thư mục"><img class="on" src="{{SHOTS}}browse-01.webp" alt="Flipic Lens đang hiển thị ảnh 1 trong thư mục" width="1440" height="900" loading="lazy"></div>
    <div class="deck">
      <span class="hint-keys">Đây là cửa sổ thật của Flipic Lens. Nhấn <kbd>←</kbd><kbd>→</kbd> trên bàn phím để lật ảnh</span>
      <span class="keys">
        <button type="button" data-step="-1" aria-label="Ảnh trước"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
        <span class="count" id="count" aria-live="polite">1 / 8</span>
        <button type="button" data-step="1" aria-label="Ảnh sau"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
      </span>
    </div>
  </div>
<p>Trong Flipic Lens trên Mac, nhấn <kbd>1</kbd>–<kbd>5</kbd> để chấm sao một bức ảnh rồi quan sát số sao hiện ngay trên thanh filmstrip. Khi mở bảng xuất ảnh, chọn <strong>Chỉ RAW</strong> và giữ lại tệp phụ XMP để mang toàn bộ số sao sang phần mềm chỉnh sửa. Xem thêm <a href="/vi/guides/view-raw-files-mac/">hướng dẫn xem và làm việc với file RAW trên Mac</a>.</p>
<h2>Flipic Lens trên macOS: điểm mạnh và giới hạn</h2>
<p><a href="/vi/">Flipic Lens</a> đi theo hướng ngược lại: một bức ảnh mở tràn cửa sổ kèm thanh filmstrip cuộn mượt ở cạnh dưới. Nhấp đúp một ảnh bất kỳ trong Finder rồi nhấn <kbd>←</kbd> <kbd>→</kbd> để lật hết thư mục. Giữ <kbd>0</kbd> để kiểm tra độ nét 100% ngay dưới con trỏ, nhấn <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> để bật biểu đồ RGB, cảnh báo cháy sáng, focus peaking và điểm lấy nét AF của máy ảnh, nhấn <kbd>1</kbd>–<kbd>5</kbd> để ghi sao chuẩn XMP (tệp phụ <code>.xmp</code> không làm thay đổi file RAW gốc). Cleanup Mode tự gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và mờ nét ngay trên máy Mac, còn bộ nhớ đệm SSD 500 MB giúp duyệt mượt ổ cứng ngoài và thẻ SD exFAT. Trình xem cốt lõi có giấy phép MIT (bộ cài 17.2 MB, macOS 12+).</p>
<p>Phần Flipic Lens bản miễn phí làm ít hơn: nếu nhu cầu chính của bạn là lưới thác nước để quét nhanh thư mục ảnh tham khảo hoặc quản lý cây thư mục chuyên sâu, FlowVision cho bạn giao diện lưới đó ngay từ đầu và hoàn toàn miễn phí (Flipic Lens đặt lưới dự án nhiều thư mục trong Workbench của bản Pro tùy chọn).</p>
<h2>FlowVision hay Flipic Lens: nên chọn cái nào?</h2>
<ul><li><strong>Chọn FlowVision cho macOS</strong> nếu bạn muốn giao diện thác nước hoặc lưới miễn phí để nhìn tổng quan cả thư mục ảnh và video cùng lúc, hoặc máy đang chạy macOS 11.</li><li><strong>Chọn Flipic Lens cho macOS</strong> nếu bạn thích kiểu mở một ảnh rồi lật bằng phím mũi tên như Windows, lọc ảnh RAW nhanh trên ổ cứng ngoài, đồng bộ sao XMP sang Lightroom/Capture One và cần sẵn focus peaking, biểu đồ sáng, điểm AF miễn phí.</li><li><strong>Cài cả hai cũng rất nhẹ:</strong> Cả hai đều miễn phí, gọn nhẹ, mã nguồn mở gốc cho macOS và không khóa ảnh trong catalog; nhiều người dùng Mac mở FlowVision khi cần duyệt lưới thư mục, và đặt Flipic Lens làm trình xem ảnh mặc định khi nhấp đúp.</li></ul>
<h2>Thông tin và liên kết FlowVision</h2>
<p>FlowVision được phát triển tại <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a> và <a href="https://flowvision.app/">flowvision.app</a> (GPL-3.0, macOS 11.0+, hỗ trợ RAW máy ảnh và video). Để xem toàn cảnh các lựa chọn khác, xem <a href="/vi/guides/">các bài so sánh trình xem ảnh Mac</a> hoặc <a href="/vi/guides/open-source-image-viewers-mac/">danh sách trình xem ảnh mã nguồn mở cho Mac</a>.</p>""",
            "faq": [
                (
                    "Giữa FlowVision và Flipic Lens, ứng dụng nào tốt hơn trên macOS?",
                    "FlowVision hợp hơn nếu bạn chủ yếu duyệt thư mục theo lưới thác nước kèm video (hoặc dùng macOS 11). Flipic Lens hợp hơn nếu bạn nhấp đúp một ảnh để lật bằng phím mũi tên, kiểm tra nét 100%/biểu đồ/điểm AF, lọc ảnh RAW trên ổ cứng ngoài và đồng bộ sao XMP sang Lightroom hoặc Capture One.",
                ),
                (
                    "FlowVision có miễn phí và mã nguồn mở trên macOS không?",
                    "Có. FlowVision miễn phí và mã nguồn mở theo giấy phép GPL-3.0, còn trình xem cốt lõi và bộ công cụ lọc ảnh của Flipic Lens miễn phí, mã nguồn mở theo giấy phép MIT.",
                ),
                (
                    "FlowVision có đọc được ảnh RAW máy ảnh và video trên macOS không?",
                    "Có. FlowVision hỗ trợ các định dạng RAW máy ảnh và phát video ngay trong trình duyệt thư mục macOS. Flipic Lens cũng mở 20+ định dạng RAW và phát trực tiếp video MP4/MOV, đồng thời thêm xoay 90° không suy hao cho cặp JPG+RAW và bộ nhớ đệm SSD cho ổ cứng ngoài.",
                ),
                (
                    "Có ứng dụng thay thế FlowVision trên macOS theo kiểu lật ảnh bằng phím mũi tên không?",
                    "Flipic Lens là lựa chọn mã nguồn mở gần nhất trên macOS nếu bạn thích lọc từng ảnh bằng phím mũi tên thay vì lưới thác nước: nhấp đúp một ảnh, lật bằng ← →, giữ 0 phóng 100% và chấm 1–5 sao chuẩn XMP.",
                ),
                (
                    "Có thể dùng FlowVision và Flipic Lens trên cùng một thư mục ảnh không?",
                    "Có. Không ứng dụng nào nhập ảnh vào cơ sở dữ liệu độc quyền; cả hai đều đọc trực tiếp thư mục Finder hiện có của bạn.",
                ),
            ],
        },
        {
            "path": "/vi/guides/cull-before-lightroom/",
            "title": "Lọc ảnh trước khi đưa vào Lightroom: vì sao nên thêm một bước nhẹ?",
            "short": "Lọc ảnh trước Lightroom",
            "desc": "Đã dùng Lightroom Classic rồi? Lọc vòng đầu trong Flipic Lens giúp tránh nhập ảnh hỏng vào catalog, giữ nguyên số sao XMP và chỉ đưa ảnh đạt vào Lightroom.",
            "summary": "Không phải nhập ảnh hỏng vào catalog; chấm sao trước rồi chỉ nhập ảnh giữ lại",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<p>Nếu bạn đang dùng Lightroom Classic, bạn hoàn toàn có thể nhập hết thẻ nhớ rồi lọc ngay trong đó. Nhưng bước nhập sẽ tạo bản ghi catalog và ảnh xem trước cho mọi tấm ảnh, kể cả hàng trăm tấm bạn sắp loại bỏ. <strong>Lọc ảnh trước khi đưa vào Lightroom</strong> bằng <a href="/vi/">Flipic Lens</a> cho phép bạn mở thẳng thư mục, chấm sao và đánh dấu chọn, rồi chỉ nhập những tấm thực sự giữ lại. Lightroom Classic cũng có tính năng Assisted Culling tự chấm điểm độ nét chủ thể, mắt mở và phơi sáng — rất ổn nếu bạn vốn quen lọc trong catalog. Hãy dùng Flipic Lens cho vòng lọc đầu khi bạn không muốn làm phình catalog bởi ảnh loại, và giữ Lightroom Classic cho việc hậu kỳ cùng quản lý kho ảnh dài hạn.</p>
<table><thead><tr><th></th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody><tr><td>Chi phí</td><td>Thuê bao định kỳ</td><td>Miễn phí; bản Pro mua một lần (tùy chọn)</td></tr><tr><td>Nhập ảnh hay thư viện</td><td>Bắt buộc nhập vào catalog</td><td>Không nhập, không catalog; đọc trực tiếp thư mục</td></tr><tr><td>Ảnh RAW</td><td>Xử lý RAW qua Camera Raw</td><td>Mở RAW máy ảnh; nhấn 0 phóng 100% tại vị trí con trỏ</td></tr><tr><td>Chấm sao</td><td>Lưu trong catalog, có thể ghi ra XMP hoặc tệp phụ</td><td>1–5 sao chuẩn XMP; file RAW dùng tệp phụ .xmp cùng tên</td></tr><tr><td>So sánh cạnh nhau</td><td>Compare view cho 2 ảnh; Survey view cho nhiều ảnh</td><td>C cho 2 ảnh, Shift-C cho 4 ảnh, đồng bộ thu phóng</td></tr><tr><td>Nhắm mắt / mờ / chụp liên tiếp</td><td>Assisted Culling chấm điểm nét chủ thể và mắt, mắt mở và phơi sáng trong Library và cửa sổ Import (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>Có: Cleanup Mode gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và mờ nét ngay trên Mac</td></tr><tr><td>Nền tảng</td><td>macOS và Windows</td><td>macOS 12 trở lên</td></tr><tr><td>Mã nguồn mở</td><td>Không</td><td>Có, giấy phép MIT</td></tr></tbody></table>
<h2>Điểm mạnh của Lightroom Classic</h2>
<ul><li><strong>Chỉnh màu và hậu kỳ RAW.</strong> Đầy đủ thanh kéo Develop, chỉnh cục bộ, preset, mặt nạ và toàn bộ bộ công cụ hậu kỳ của Lightroom.</li><li><strong>Quản lý catalog dài hạn.</strong> Bộ sưu tập, từ khóa, bộ sưu tập thông minh, lịch sử chỉnh sửa và tìm kiếm xuyên suốt nhiều năm chụp ảnh.</li><li><strong>Xuất bản và in ấn.</strong> Hỗ trợ in, làm sách ảnh, trình chiếu, thư viện web và preset xuất ảnh.</li></ul>
<p><strong>So sánh và rà soát.</strong> Có sẵn Compare view cho hai ảnh và Survey view cho một nhóm ảnh.</p>
<h2>Vai trò của Flipic Lens trước bước Lightroom</h2>
<ul><li><strong>Không nhập ảnh hỏng vào catalog.</strong> Mở thư mục rồi lật bằng phím mũi tên; sau này không cần dọn lại những mục đã loại khỏi catalog.</li><li><strong>Soi nét và so sánh nhanh.</strong> Nhấn 0 để phóng 100% đúng vị trí con trỏ; nhấn C và Shift-C so sánh 2 hoặc 4 ảnh với thao tác phóng và kéo đồng bộ.</li><li><strong>Số sao Lightroom đọc được ngay.</strong> Đánh giá 1–5 sao theo chuẩn XMP, tự tạo tệp phụ .xmp cùng tên với file RAW độc quyền. Lightroom Classic đọc trực tiếp metadata và tệp phụ XMP này.</li></ul>
<p><strong>Cleanup Mode &amp; tốc độ trên ổ đĩa lớn.</strong> Miễn phí gom ảnh chụp liên tiếp, ảnh trùng, nhắm mắt và ảnh mờ ngay trên máy (thư mục quá lớn sẽ hỏi trước khi quét để bạn chỉ cần kiểm tra nhóm đã lọc); mở thư mục 50.000 ảnh trên ổ exFAT dưới 1 giây và thư mục Workbench 170.000 ảnh trong khoảng 2 giây.<br><strong>Bản Pro khi cần lưới dự án.</strong> Workbench bổ sung lưới quản lý theo từng buổi chụp, bộ lọc kết hợp định dạng + số sao, ghi nhớ bộ đếm sao (tự làm mới khi bạn đổi sao trong Lightroom), xuất chọn lọc theo từng định dạng RAW/JPG và nhãn màu phím 6–9 — mua một lần, có 7 ngày dùng thử.</p>
<h2>Một quy trình lọc trước Lightroom đơn giản</h2>
<p>Chép thẻ nhớ vào một thư mục (trên máy hoặc ổ cứng ngoài exFAT). Mở bằng Flipic Lens, lọc theo khoảng ngày (<kbd>⇧D</kbd>) hoặc định dạng máy ảnh nếu cần, soi nét, chấm sao (có hoàn tác <kbd>⌘Z</kbd> theo thứ tự thời gian và tùy chọn chống xóa sao khi bấm lặp phím số) và gắn nhãn màu. Xuất riêng những tấm giữ lại — chỉ RAW, chỉ JPG hoặc cả hai kèm tệp <code>.xmp</code> — theo dõi qua thanh tiến trình trực tiếp, rồi mới nhập đúng nhóm ảnh đạt đó vào Lightroom Classic. Xem thêm <a href="/vi/features/">tính năng lọc ảnh tốc độ cao trên ổ cứng ngoài</a> và <a href="/vi/guides/view-raw-files-mac/">cách xem nhanh file RAW trên Mac</a>.</p>
<p>Xem thêm các bài so sánh trình xem và lọc ảnh khác tại <a href="/vi/guides/">danh sách hướng dẫn cho Mac</a>.</p>""",
            "faq": [
                (
                    "Có bắt buộc nhập hết ảnh vào Lightroom rồi mới lọc không?",
                    "Không. Bạn có thể lọc trong Flipic Lens trước — kể cả trên ổ cứng ngoài exFAT chứa 100.000 ảnh — rồi chỉ xuất hoặc nhập những tấm đạt vào Lightroom Classic.",
                ),
                (
                    "Lightroom Classic có đọc được số sao chấm bằng Flipic Lens không?",
                    "Có. Flipic Lens ghi sao và nhãn màu theo chuẩn XMP, và Lightroom Classic đọc trực tiếp metadata XMP cùng tệp phụ .xmp cùng tên. Nếu bạn chỉnh lại số sao bên Lightroom, Flipic Lens cũng tự động cập nhật.",
                ),
                (
                    "Cách này có áp dụng cho ảnh JPEG và HEIC không?",
                    "Có. Flipic Lens ghi thẳng đánh giá vào metadata của JPEG, HEIC và TIFF, còn với file RAW độc quyền thì dùng tệp phụ .xmp.",
                ),
                (
                    "Tôi vẫn chỉnh sửa các ảnh giữ lại trong Lightroom bình thường chứ?",
                    "Được. Bạn có thể nhập các ảnh đã chọn vào Lightroom, hoặc đặt Lightroom làm trình chỉnh sửa ngoài trong Flipic Lens rồi nhấn Cmd-E ngay trên bức ảnh đang xem.",
                ),
            ],
        },
        {
            "path": "/vi/guides/compare-photos-side-by-side-mac/",
            "title": "Cách so sánh hai ảnh cạnh nhau trên Mac để soi nét và chọn khoảnh khắc",
            "short": "So sánh hai ảnh cạnh nhau",
            "desc": "So sánh hai hoặc bốn bức ảnh tương tự cạnh nhau trên Mac với thao tác thu phóng và kéo đồng bộ để kiểm tra độ nét, ánh mắt trước khi giữ lại tấm đẹp nhất.",
            "summary": "Đặt hai hoặc bốn khung hình cạnh nhau, đồng bộ thu phóng và di chuyển",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [],
            "body": """<img class="shot" src="{{SHOTS}}compare-focus-en.webp" alt="Hai khung hình thiên nga đặt cạnh nhau trong Flipic Lens, phóng to cùng một vị trí: ảnh bên trái sắc nét, ảnh bên phải bị out nét" width="1600" height="1075" fetchpriority="high">
<p>Để <strong>so sánh hai ảnh cạnh nhau trên Mac</strong>, chỉ cần nhấn phím <kbd>C</kbd> trong <a href="/vi/">Flipic Lens</a>: hai khung hình sẽ xếp sát nhau ở cùng mức phóng to, giúp nhận ra ngay tấm nào bị trượt nét như khung bên phải ở ảnh trên.</p>
<p>Mở thư mục trong Flipic Lens, dừng ở bức ảnh đầu tiên cần đối chiếu rồi nhấn <kbd>C</kbd> để đặt hai ảnh cạnh nhau. Nhấn <kbd>⇧C</kbd> nếu muốn so sánh bốn ảnh cùng lúc. Mặc định thao tác phóng to và kéo ảnh sẽ đồng bộ trên mọi khung, nên bạn luôn nhìn vào đúng cùng một chi tiết giữa các tấm.</p>
<h2>Nên mở hai khung hay bốn khung?</h2>
<p>Chế độ hai khung rất gọn khi bạn phân vân giữa hai tấm cuối của một loạt chụp liên tiếp: một tấm mắt nét hơn, tấm kia biểu cảm tự nhiên hơn. Chế độ bốn khung hữu ích ở bước đầu, khi bạn có một chuỗi ngắn các ảnh na ná nhau và muốn nhìn tổng thể trước khi thu hẹp.</p>
<p>Một thói quen nên giữ là so sánh trước rồi mới chấm sao. Nếu chấm sao tấm đầu tiên trước khi liếc sang tấm kế bên, bạn rất dễ giữ tấm đầu theo thói quen thay vì thực sự chọn tấm tốt hơn.</p>
<p>Chế độ so sánh chỉ dùng để đánh giá, không chỉnh sửa ảnh. Nó không gộp tệp hay tạo bản sao mới. Bạn vẫn đang xem trực tiếp ảnh gốc trong thư mục và có thể chấm sao hoặc xóa ngay trong cửa sổ này.</p>
<h2>Cách kiểm tra độ nét qua từng khung hình</h2>
<p>Nhấn <kbd>0</kbd> để phóng to 100% đúng vị trí con trỏ. Vì các khung đang đồng bộ, cùng một vùng chi tiết sẽ giữ nguyên khi bạn đảo mắt qua lại. Nếu cần dịch nhẹ riêng một khung mà không kéo theo khung khác, hãy giữ phím <kbd>⌥</kbd> khi kéo. Nhấn <kbd>⇧L</kbd> để tắt đồng bộ và nhấn lại để bật lại.</p>
<p>Dùng phím <kbd>←</kbd> <kbd>→</kbd> để đi tiếp trong thư mục và nạp cặp hoặc bộ ảnh kế tiếp. Khi đã chọn được tấm ưng ý, nhấn <kbd>1</kbd> đến <kbd>5</kbd> để chấm sao hoặc <kbd>P</kbd> để đánh dấu giữ lại. Nhấn <kbd>⌘⌫</kbd> để chuyển ảnh loại vào Thùng rác.</p>
<h2>Thao tác so sánh gọn trong 3 bước</h2>
<ol><li>Mở thư mục và dừng ở tấm đầu tiên của một loạt chụp gần giống nhau.</li><li>Nhấn <kbd>C</kbd> để xem 2 ảnh hoặc <kbd>⇧C</kbd> để xem 4 ảnh, rồi nhấn <kbd>0</kbd> kiểm tra mắt và độ nét.</li><li>Chấm sao tấm giữ lại, nhấn <kbd>→</kbd> đi tiếp và lặp lại cho loạt ảnh kế tiếp.</li></ol>
<h2>Khi nào so sánh cạnh nhau hiệu quả nhất</h2>
<p>Cách này phát huy rõ nhất với các loạt chụp liên tiếp mà khác biệt chỉ nằm ở một cái chớp mắt, góc nghiêng đầu rất nhẹ, hoặc điểm nét rơi vào tai thay vì mắt. Xem từng ảnh rời rạc rất khó giữ chi tiết trong trí nhớ; đặt hai khung cùng độ phóng giúp nhìn ra ngay lập tức.</p>
<p>Nó cũng rất tiện cho ảnh chụp tập thể, khi bạn cần chọn khung hình mà mọi người đều mở mắt và không ai đang quay đi nửa chừng. Bốn khung là đủ cho hầu hết chuỗi ảnh ngắn; với loạt ảnh dài hơn, lật qua và chấm sao sơ bộ trước sẽ nhẹ đầu hơn.</p>
<p>Tính năng so sánh cạnh nhau hoàn toàn miễn phí, cùng với xem ảnh, chấm sao, đánh dấu chọn, lọc, xuất ảnh và Cleanup Mode. Nếu muốn xem quy trình lọc ảnh trọn vẹn trước khi hậu kỳ, xem bài <a href="/vi/guides/cull-before-lightroom/">lọc ảnh trước khi đưa vào Lightroom</a>. Về quy trình RAW, xem <a href="/vi/guides/view-raw-files-mac/">xem nhanh file RAW trên Mac</a>, và nếu muốn tham khảo thêm phần mềm khác, xem <a href="/vi/guides/open-source-image-viewers-mac/">trình xem ảnh mã nguồn mở cho Mac</a>.</p>""",
            "faq": [
                (
                    "Tính năng so sánh cạnh nhau có miễn phí không?",
                    "Có, miễn phí hoàn toàn cùng với xem ảnh, chấm sao, đánh dấu chọn, lọc ảnh, xuất ảnh và Cleanup Mode.",
                ),
                (
                    "Có so sánh được nhiều hơn hai ảnh không?",
                    "Nhấn C để so sánh 2 ảnh hoặc Shift-C để so sánh 4 ảnh cùng lúc.",
                ),
                (
                    "Vì sao chỉ có một khung hình di chuyển?",
                    "Giữ phím Option (⌥) sẽ dịch riêng một khung; nhấn Shift-L để bật hoặc tắt chế độ đồng bộ giữa các khung.",
                ),
            ],
        },
        {
            "path": "/vi/guides/check-shutter-count-serial-copyright-proof-mac/",
            "title": "Kiểm tra số shot máy ảnh trên Mac, số serial & tạo chứng cứ bản quyền (⌘I)",
            "short": "Số shot, serial & chứng cứ bản quyền",
            "desc": "Kiểm tra số shot máy ảnh trên Mac, tra số serial thân máy/ống kính và MakerNotes hoàn toàn offline bằng ⌘I, đồng thời xuất bản PDF chứng minh ảnh gốc kèm mã SHA-256.",
            "summary": "Nhấn ⌘I xem số shot, số serial và tạo chứng cứ bản quyền ảnh gốc offline",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [
                "Mở một ảnh JPEG hoặc RAW gốc từ máy ảnh trong Flipic Lens rồi nhấn ⌘I để mở Trình kiểm tra Pro EXIF",
                "Tìm theo từ khóa shutter hoặc serial (hoặc chọn mục Thiết bị & Màn trập), rồi bấm biểu tượng ghim ở các trường bạn muốn giữ sẵn trên thanh thông tin bên cạnh",
                "Bấm Tạo chứng cứ bản quyền…, chọn chế độ Đầy đủ (Khiếu nại) hoặc Ẩn bớt (Công khai), đối chiếu các khung hình liền kề cùng máy và mã SHA-256, rồi xuất ra PDF hoặc PNG",
            ],
            "body": """<p>Dù bạn đang cần <strong>kiểm tra số shot máy ảnh trên Mac</strong> khi mua thân máy cũ, phân biệt hai thân máy giống hệt nhau chụp trong cùng một đám cưới, hay chuẩn bị hồ sơ khiếu nại DMCA khi ảnh bị đăng lại không xin phép, việc tải file RAW nguyên bản lên các trang web lạ vừa chậm vừa tiềm ẩn rủi ro lộ ảnh gốc.</p>
<p>Bên cạnh bảng thông tin cơ bản miễn phí (<kbd>I</kbd>), <strong><a href="/vi/">Flipic Lens Pro</a></strong> bổ sung bảng <kbd>⌘I</kbd> <strong>Trình kiểm tra Pro EXIF &amp; Thiết bị</strong> và công cụ tạo <strong>Chứng cứ Bản quyền &amp; Metadata Ảnh Gốc</strong> hoàn toàn offline chỉ với một cú bấm (có sẵn trong gói dùng thử miễn phí 7 ngày).</p>
<figure><img class="shot" src="{{SHOTS}}pro-exif-en.webp" alt="Trình kiểm tra Pro EXIF trong Flipic Lens hiển thị số serial thân máy NIKON Z 8, số shot 42,857 và số serial ống kính NIKKOR được ghim ra thanh bên" width="1680" height="1338" loading="lazy" decoding="async"><figcaption>Nhấn ⌘I để tìm bất kỳ thẻ hay giá trị EXIF nào (shutter, serial, AF, ISO), lọc qua 6 nhóm phần cứng/MakerNotes và ghim các thông số quan trọng ra thanh thông tin khi duyệt ảnh.</figcaption></figure>
<h2>Trình kiểm tra Pro EXIF (⌘I): số shot, số serial &amp; thanh bên tùy biến</h2>
<ul>
<li><strong>Tìm kiếm tức thì trong MakerNotes &amp; thẻ gốc:</strong> Lọc theo tên trường, tên thẻ EXIF tiếng Anh gốc hoặc giá trị (như <em>shutter</em>, <em>serial</em>, <em>AF</em> hay <em>ISO</em>) xuyên suốt các mục Trường chính, Thiết bị &amp; Màn trập, Phơi sáng &amp; Lấy nét, Ảnh &amp; Màu sắc, Bản quyền &amp; Vị trí, MakerNotes và Toàn bộ thẻ gốc.</li>
<li><strong>Ghim thông số Pro ra thanh thông tin hằng ngày:</strong> Bấm biểu tượng ghim bên cạnh Số serial thân máy, Số serial ống kính, Số shot màn trập (Shutter Count) hoặc Chế độ lấy nét. Khi bạn dùng phím mũi tên (<kbd>←</kbd> <kbd>→</kbd>) đi qua thư mục chụp, các chỉ số phần cứng đã ghim sẽ tự động cập nhật theo từng tấm ảnh.</li>
</ul>
<h2>Xuất Chứng cứ Ảnh Gốc &amp; Bản quyền 100% offline</h2>
<figure><img class="shot" src="{{SHOTS}}copyright-proof-en.webp" alt="Công cụ tạo Chứng cứ Ảnh Gốc & Metadata trong Flipic Lens với chế độ Đầy đủ và Ẩn bớt, dấu vân tay thiết bị, ảnh liền kề cùng máy và nút xuất PDF/PNG" width="1920" height="1458" loading="lazy" decoding="async"><figcaption>Bấm Tạo chứng cứ bản quyền… trong cửa sổ Pro EXIF để ghép các khung hình liền kề từ cùng một thân máy và xuất bản chứng cứ PDF hoặc PNG mà không tải lên mạng bất kỳ byte nào.</figcaption></figure>
<p>Bấm <strong>Tạo chứng cứ bản quyền…</strong> ở góc trên bên phải cửa sổ Pro EXIF để lập bản đối chứng trực tiếp trên máy Mac:</p>
<ol>
<li><strong>Chế độ Đầy đủ (Khiếu nại) vs Ẩn bớt (Công khai):</strong> Chọn <em>Đầy đủ (Khiếu nại)</em> khi gửi yêu cầu gỡ bỏ DMCA, làm việc với nền tảng hoặc hồ sơ pháp lý (hiển thị trọn vẹn số serial thân máy/ống kính và tọa độ GPS); chuyển sang <em>Ẩn bớt (Công khai)</em> khi đăng công khai lên mạng xã hội để tự động che các chữ số giữa của serial (ví dụ <code>608****34</code>) và bỏ tọa độ GPS.</li>
<li><strong>Bằng chứng chuỗi ảnh liên tiếp cùng thân máy:</strong> Flipic Lens tự tìm các khung hình chưa công bố chụp bằng đúng thân máy đó ngay trước và sau tác phẩm chính trong cùng thư mục (ví dụ shot <code>#42,856</code>, ảnh cần chứng minh <code>#42,857</code> và <code>#42,858</code>).</li>
<li><strong>Dấu vân tay SHA-256 tệp gốc + xuất ngay:</strong> Ghi kèm kích thước điểm ảnh chính xác, mốc thời gian chụp gốc và mã băm SHA-256 của tệp — sẵn sàng để Sao chép ảnh, Xuất PDF… hoặc Lưu chứng cứ (PNG)….</li>
</ol>
<p>Ngược lại, nếu bạn muốn xóa sạch số serial hoặc GPS <em>trước khi</em> gửi ảnh cho khách, Flipic Lens cũng có sẵn tùy chọn miễn phí để xóa riêng GPS và số serial máy ảnh/ống kính ngay trong cửa sổ Xuất (<kbd>⌘S</kbd>) và Chuyển đổi hàng loạt. Để xem thêm cách đọc thông số EXIF và thông tin ảnh cơ bản bằng phím <kbd>I</kbd>, xem <a href="/vi/guides/view-exif-data-photo-info-mac/">hướng dẫn xem dữ liệu EXIF và thông tin ảnh trên Mac</a>.</p>""",
            "faq": [
                (
                    "Mọi tệp ảnh đều có sẵn số shot và số serial ống kính chứ?",
                    "Chỉ những tệp còn giữ metadata MakerNotes của hãng máy ảnh — thường là ảnh gốc chưa bị cắt metadata (JPG hoặc RAW từ Nikon, Sony, Canon, Fujifilm…). Ứng dụng nhắn tin và mạng xã hội thường tự xóa MakerNotes khi nén lại ảnh tải lên.",
                ),
                (
                    "Ảnh RAW chưa công bố hay số serial của tôi có bị tải lên máy chủ khi tạo chứng cứ bản quyền không?",
                    "Không bao giờ. Toàn bộ quá trình đọc metadata, đối chiếu khung hình liền kề, tính mã băm SHA-256 và xuất PDF/PNG đều chạy 100% cục bộ trên máy Mac của bạn.",
                ),
                (
                    "Chế độ Ẩn bớt (Công khai) có che được số serial và GPS nhà riêng khi đăng chứng cứ lên mạng không?",
                    "Có. Chế độ này tự động che phần giữa của số serial thân máy/ống kính và bỏ tọa độ GPS, trong khi vẫn giữ nguyên dòng thời gian chụp và bằng chứng chuỗi khung hình liền kề.",
                ),
            ],
        },
        {
            "path": "/vi/guides/exif-photo-frame-mac/",
            "title": "Tạo khung ảnh thông số EXIF trên Mac (viền ghi máy ảnh, ống kính & phơi sáng)",
            "short": "Khung ảnh thông số EXIF Mac",
            "desc": "Thêm khung viền trắng, đen hoặc nền mờ kèm tự động ghi thông số máy ảnh, ống kính, tiêu cự, khẩu độ, tốc độ màn trập và ISO trên Mac — miễn phí, làm từng ảnh hoặc hàng loạt.",
            "summary": "Đóng khung ảnh tự động điền máy ảnh, ống kính và thông số phơi sáng EXIF trên Mac",
            "published": "2026-12-25",
            "updated": "2026-12-25",
            "title_suffix": True,
            "howto": [
                "Mở bất kỳ bức ảnh nào (JPEG, HEIC, PNG hoặc RAW máy ảnh) bằng Flipic Lens trên Mac",
                "Nhấn ⇧B để mở thanh Khung viền và tick chọn Thông tin ảnh",
                "Chọn tỉ lệ khung hình (giữ nguyên tỉ lệ gốc, 4:5, 1:1…), màu nền (Trắng, Đen, Nền mờ hoặc màu tùy chọn) và kích thước xuất",
                "Nhấn Return để lưu bản sao có khung, hoặc áp dụng cùng khung EXIF đó cho cả thư mục trong Chuyển đổi hàng loạt (⇧⌘C)",
            ],
            "body": """<p>Khi chia sẻ ảnh lên Instagram, portfolio hoặc gửi bản duyệt in, một <strong>khung ảnh thông số EXIF</strong> nền trắng hoặc đen tối giản ghi rõ máy ảnh, ống kính và thông số chụp ở cạnh dưới luôn tạo cảm giác chỉn chu. Làm trên điện thoại thì phải AirDrop qua lại và dễ giảm chất lượng ảnh; còn dựng mẫu thủ công trong Photoshop lại mất quá nhiều thời gian. Với <a href="/vi/">Flipic Lens</a> trên Mac, chỉ cần nhấn <kbd>⇧B</kbd> ngay khi đang xem ảnh để đóng khung trực tiếp và xuất tệp — hoàn toàn miễn phí.</p>
<figure><img class="shot" src="{{SHOTS}}exif-frame-en.webp" alt="Khung ảnh thông số EXIF trong Flipic Lens trên bức ảnh Santorini với viền trắng hiển thị SONY ILCE-7M4, FE 35mm F1.4 GM và 35mm f/8 1/2000s ISO 100" width="1440" height="900" loading="lazy" decoding="async"><figcaption>Nhấn ⇧B để mở thanh khung viền trực tiếp, tick chọn Thông tin ảnh và xem chính xác kích thước pixel xuất ra trước khi lưu.</figcaption></figure>
<h2>Những thông số EXIF nào được trình bày tự động?</h2>
<p>Khi bật mục Thông tin ảnh, Flipic Lens đọc trực tiếp phần đầu tệp ảnh — không cần gõ tay:</p>
<ul>
<li><strong>Góc dưới bên trái:</strong> Thân máy ảnh (ví dụ <code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code>) và tên ống kính (ví dụ <code>FE 35mm F1.4 GM</code>).</li>
<li><strong>Góc dưới bên phải:</strong> Tiêu cự, khẩu độ, tốc độ màn trập, ISO (<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) và ngày chụp.</li>
<li><strong>Tự động chỉnh tương phản chữ:</strong> Tự dùng chữ tối trên viền trắng hoặc nền sáng, và chữ sáng trên viền đen hoặc nền tối.</li>
</ul>
<h2>Các tỉ lệ khung hình và kiểu nền hỗ trợ</h2>
<ul>
<li><strong>Tỉ lệ khung hình:</strong> Tỉ lệ gốc (viền đều các cạnh), <code>4:5</code> (khung dọc Instagram), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code>, hoặc bất kỳ tỉ lệ hay kích thước pixel tùy chỉnh nào.</li>
<li><strong>Kiểu nền:</strong> Trắng, đen, nền làm mờ từ chính bức ảnh (rất hợp khi đặt ảnh ngang vào khung dọc 4:5), hoặc bất kỳ màu tùy chọn nào.</li>
<li><strong>Xuất bản sao an toàn:</strong> Giữ nguyên độ phân giải gốc hoặc giới hạn cạnh dài (ví dụ 2048px hay 1440px). <strong>Ảnh gốc và file RAW không bao giờ bị ghi đè.</strong></li>
</ul>
<h2>Đóng khung EXIF cho một ảnh và hàng loạt</h2>
<ol>
<li><strong>Một bức ảnh:</strong> Nhấn <kbd>⇧B</kbd> trong cửa sổ xem ảnh, chọn tỉ lệ, màu nền, độ dày viền và bật Thông tin ảnh, rồi nhấn <kbd>Return</kbd> để lưu bản sao. Lần sau mở lại, thiết lập gần nhất được tự động ghi nhớ.</li>
<li><strong>Cả buổi chụp trong một lượt:</strong> Lọc các ảnh đạt bằng <kbd>1–5</kbd> sao hoặc dấu <kbd>P</kbd>, mở Xuất ảnh (<kbd>⌘S</kbd>) hoặc Chuyển đổi hàng loạt (<kbd>⇧⌘C</kbd>), bật Khung viền + Thông tin ảnh rồi xuất gọn vào một thư mục con.</li>
<li><strong>Preset bàn giao một phím bấm:</strong> Nếu bạn luôn xuất cùng một quy cách cho Instagram (ví dụ khung EXIF trắng 4:5 + cạnh dài 2048px + xóa GPS), hãy lưu thành <a href="/vi/pro/">Preset xuất ảnh Pro</a> để chạy ngay bất cứ lúc nào bằng <kbd>⌥⌘1</kbd>.</li>
</ol>
<p>Trước khi đóng khung các tấm ưng ý, bạn có thể xem thêm các công cụ kiểm tra độ nét, biểu đồ sáng, cảnh báo cháy sáng và điểm lấy nét AF tại <a href="/vi/features/">trang tính năng Flipic Lens</a>.</p>""",
            "faq": [
                (
                    "Thêm khung ảnh thông số EXIF có làm thay đổi ảnh gốc hay file RAW không?",
                    "Không bao giờ. Flipic Lens luôn lưu ra một bản sao mới (có hậu tố khung viền) và giữ nguyên ảnh JPEG hay RAW gốc.",
                ),
                (
                    "Nếu bức ảnh không có metadata EXIF thì sao?",
                    "Flipic Lens sẽ tự bỏ qua phần thông số trống một cách gọn gàng và tạo khung màu trơn hoặc nền mờ mà không để lại chữ giữ chỗ bị lỗi.",
                ),
                (
                    "Có thể xóa tọa độ GPS và số serial máy ảnh khi xuất ảnh đóng khung không?",
                    "Có. Trong mục Xuất ảnh (⌘S) và Chuyển đổi hàng loạt (⇧⌘C), bạn có thể bật xóa riêng tọa độ GPS và số serial máy ảnh/ống kính trong khi vẫn giữ nguyên dòng chữ máy ảnh và thông số phơi sáng trên khung.",
                ),
                (
                    "Tính năng khung ảnh thông số EXIF có miễn phí không?",
                    "Có. Đóng khung từng ảnh (⇧B), Xuất ảnh (⌘S) và Chuyển đổi hàng loạt (⇧⌘C) có khung EXIF đều miễn phí. Chỉ các Preset xuất ảnh nhiều bước lưu sẵn (⌥⌘1–⌥⌘9) thuộc bản Pro.",
                ),
            ],
        },
    ]
}
