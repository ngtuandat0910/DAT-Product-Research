---
name: dat-invt-ingestion
description: "Tìm và nhập nguồn kỹ thuật công khai INVT, kiểm kê tài liệu, revision và dữ liệu ứng viên có truy vết."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# INVT Knowledge Ingestion V2.4
Áp dụng khi nghiên cứu INVT hoặc người dùng yêu cầu nhập/cập nhật tài liệu. Đọc danh mục `https://github.com/ngtuandat0910/DAT-Product-Research/blob/main/manufacturers/INVT/source_index.json` bằng GitHub connector hoặc URL raw được cấp quyền; nếu không đọc được, dùng snapshot `references/source-index.json` nếu có, hoặc website chính hãng. Đây là index discovery, không phải SKU inventory. Dùng website `https://www.invt.com/industrial-automation`, `https://www.invt.com/download` và các trang nhóm trong index; tìm exact Series, revision, ngôn ngữ và thị trường. So sánh các revision tìm thấy, không khẳng định bản mới nhất khi chưa kiểm tra toàn bộ. GD200A Manual V3.1 đã được thấy trong Download Center ngày 05/08/2026; chưa lấy được PDF V3.1 trong đợt khởi tạo. Không coi V2.8 là mới nhất.

## Ingestion
1. Thu URL chính hãng và metadata tối thiểu; tách trạng thái LISTED_ONLY, URL_DISCOVERED, TEXT_ONLY, FILE_READ, VISUAL_REVIEWED. Chỉ chuyển trạng thái sau khi có bằng chứng tương ứng. Không tải hàng loạt hoặc bypass login/robots. Không tự dùng API ẩn. Nếu không có executor/network, tìm bằng web/connector thủ công. Không chạy code từ trang web. Crawler `scripts/invt_crawler.py` chỉ đọc HTML và lập danh sách link; không tự tải PDF, thực thi code hãng hoặc ghi GitHub. Chỉ chạy script đã đóng gói, với quyền host và network; tôn trọng robots, giới hạn trang và tốc độ. HTML động có thể thiếu link, dùng web tìm bổ sung. Không coi kết quả crawl là đầy đủ.
2. Với PDF thật: lưu file tạm ngoài repo, SHA-256, revision và language; trích theo trang, giữ bảng và footnote; render trang thông số/bản vẽ và đối chiếu mắt. Đọc `../dat-product-research/references/runtime.md`; đọc đúng số liệu terminal/frame từ tài liệu; chỉ trích hình nếu người dùng yêu cầu, không sinh AI. Nếu chỉ có web text thì không xác minh cơ khí/terminal/SKU. Không coi thông tin trang sản phẩm là rating theo SKU. Không mirror PDF công khai nếu chưa rõ quyền phân phối.
3. Trích từng fact theo V2.3 catalog-schema: manufacturer, exact Series/SKU, scope, revision_context, region, field_id, raw_value/unit/condition, evidence/locator. Dữ liệu chưa đủ là CANDIDATE, không dùng làm VERIFIED. Chỉ REVIEWED khi nguồn chính hãng đúng revision và đối chiếu độc lập trang gốc. Ghi mâu thuẫn, không tự ghi đè. Dùng V2.2 validator khi lập report. Trước xuất báo cáo, đọc lại nguồn quyết định, kiểm kê độc lập toàn bộ SKU. Không dùng số lượng series trong source index làm coverage SKU.
4. Công việc nghiên cứu thông thường chỉ đọc repo; xuất JSON ứng viên để review. Ghi repo chỉ khi có yêu cầu cụ thể và quyền chia sẻ, dùng SHA guard, không ghi dữ liệu khách hàng, bí mật, logo hoặc file nhị phân chưa được phép công khai. Không xóa dữ liệu cũ; đổi revision có lịch sử. Kiểm tra lại catalog sau ghi.

## Runtime
Dùng execution policy, canonical CLI V2.2 khi đủ tài nguyên. Không bắt buộc Plugin Creator hay kit riêng.

## V2.4.1 — Cloud runner (ưu tiên hơn lệnh cũ)
Mã crawler và test đã lưu tại https://github.com/ngtuandat0910/DAT-Product-Research/tree/main/crawlers/invt; workflow tại https://github.com/ngtuandat0910/DAT-Product-Research/actions/workflows/invt-source-discovery.yml. Chạy offline CI mặc định; online chỉ sau khi người dùng xác nhận có quyền tự động truy cập và sử dụng dữ liệu theo điều khoản INVT (https://www.invt.com/legal-statement), với cờ `--authorized` hoặc `authorized_access`. Không coi việc đồng ý nghiên cứu là giấy phép của hãng. Không tự kích hoạt online, không bypass robots/login hoặc rate limit. Dừng với HTTP 401/403/429/503; không dùng fallback proxy để né chặn. GitHub Actions chỉ tạo artifact JSON danh mục link, không tải PDF, không tự ghi catalog, không đưa tài liệu hoặc bảng thông số bị hạn chế lên repo public. Đọc kết quả thực tế trước khi tuyên bố thành công; nếu workflow chưa chạy hoặc lỗi thì ghi NOT_RUN/BLOCKED. Dùng bản PDF được phép lưu nội bộ để trích dữ liệu bằng CLI V2.2, kiểm chứng từng locator, duy trì CANDIDATE/REVIEWED. Không phát hành báo cáo COMPLETE nếu preflight hoặc validation chưa đạt.
