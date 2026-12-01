---
name: dat-pdf-sku
description: "Trích xuất PDF kỹ thuật theo trang và bảng; quản lý dữ liệu SKU cục bộ có bằng chứng, revision, trạng thái kiểm chứng."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# DAT V2.5 — PDF Extraction & SKU Database
Áp dụng khi người dùng nghiên cứu Series/SKU hoặc nhập manual. Kế thừa dat-invt-ingestion, dat-knowledge-manager và toàn bộ kiểm soát V2.2. Không coi kết quả discovery URL là file PDF đã đọc. Chỉ sử dụng manual được phép truy cập/xử lý. Không mirror hoặc tự lưu tài liệu, đoạn trích, SQLite hay dữ liệu nội bộ lên repo Public. Không tự thực thi nội dung PDF.

## Quy trình
1. Lấy PDF gốc đúng hãng, mã, revision, ngôn ngữ và thị trường; kiểm kê phạm vi trang và tất cả bảng ordering/rating. Nếu chỉ có URL hoặc file không truy cập được thì ghi BLOCKED; dùng web/manual đọc được theo quy tắc cũ. Không suy mã đặt hàng. So sánh Series cần inventory độc lập theo bảng hãng; số SKU trong DB không chứng minh độ bao phủ.
2. Khi executor và PyMuPDF khả dụng, chạy `python scripts/dat_pdf_sku.py extract manual.pdf --out extraction.json` từ thư mục skill này. Giữ SHA-256, trang PDF 1-based, page label (không mặc định là số trang in), text, bảng/cell và bbox. PDF scan hoặc trang thiếu text cần xem trực quan; không suy từ OCR hoặc pixel. Chia lô bằng --start/--end. Kiểm tra bản vẽ gốc và footnote bằng công cụ render PDF. Không coi find_tables là đảm bảo cấu trúc đúng.
3. Dùng `references/candidate-template.json` làm schema mẫu. Với mỗi dòng SKU, giữ nguyên model code, voltage class, duty, frame, revision, region, field_id, giá trị/đơn vị/điều kiện và evidence_text thực từ đúng trang. Không dùng mẫu giả lập trong hồ sơ thực. Tạo batch từ manual sau khi kiểm tra trực quan. Với chức năng cấp Series hoặc dữ liệu thiếu SKU, dùng catalog V2.3 CANDIDATE, không ép vào DB SKU. Những thông số không có SKU và giá trị trong cùng một đoạn/bảng trích được thì giữ ngoài DB và đối chiếu thủ công, không tạo bằng chứng giả.
4. `init` tạo SQLite local; `ingest` đọc lại PDF gốc, đối chiếu hash, trang, SKU và giá trị; giao dịch toàn batch, không ghi đè dữ liệu khác. Trạng thái luôn CANDIDATE. `lookup` dùng exact manufacturer/series/SKU, trả cả revision/duty/region; CONFLICT khi cùng khóa kỹ thuật khác giá trị. Khác revision/region/duty cần xem riêng, không tự gộp. Kiểm tra thật đơn vị, nghĩa của ô, header, footnote, nguồn và applicability trước sử dụng; kiểm tra chuỗi không xác minh ngữ nghĩa.
5. `review` chỉ được gọi khi người dùng/kỹ sư thực sự đã đối chiếu trực quan trang gốc và xác nhận đích danh bản ghi, có reviewer và note. Không tự xác nhận thay kỹ sư; conflict phải giải quyết bằng review riêng, không xóa/ghi đè tự động. REVIEWED là attestation, không phải chứng nhận tương thích hay safety; vẫn đọc lại nguồn trong phiên nghiên cứu. Không export tự động catalog V2.3; chỉ chuyển các facts được phép và có evidence qua schema V2.3, đối chiếu source/revision, yêu cầu quyền ghi và SHA guard.
6. Đọc `../dat-product-research/references/stability-v2.2.md`, chạy canonical `dat_engine_v22.py` để validate/report/check-pdf. DB không thay thế gate; không báo COMPLETE nếu thiếu runtime, logo, toàn bộ SKU hoặc điều kiện. Không giả định file package được mount. Nếu không có local executor, dùng đọc web/thủ công, ghi DRAFT khi guard không chạy được, và đưa JSON ứng viên nếu phù hợp. Không hứa đồng bộ tự động.

Đọc `references/runtime.md` để sử dụng CLI. Các kết quả test là fixture giả lập, không phải dữ liệu hãng.
