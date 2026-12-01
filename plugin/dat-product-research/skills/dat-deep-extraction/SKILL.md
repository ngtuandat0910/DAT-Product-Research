---
name: dat-deep-extraction
description: "Trích xuất đầy đủ thông số và chức năng công nghiệp từ tài liệu theo từng SKU, điều kiện và nguồn."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Trích xuất chuyên sâu
Đọc manual/catalogue, rating/ordering, function, I/O/terminal, option, environment, installation, parameter tables, footnotes và appendix. Dùng `../dat-product-research/references/data-contract.md`. Lập danh mục nguồn + phạm vi trang và nhóm thông số đã đọc; mỗi ô giữ giá trị gốc, đơn vị, điều kiện, nguồn/trang, trạng thái, mode/duty/frame nếu liên quan. Đối chiếu hợp tất cả trường từ cả hai sản phẩm, không giới hạn số hàng. Đọc mô tả chức năng, điều kiện bật, giới hạn, dependency. Đọc bảng nối tiếp giữ header và footnote; render hình PDF quan trọng. Không coi OCR là xác nhận; kiểm tra dấu âm, decimal, đơn vị. Chuẩn hóa chỉ khi cùng đại lượng và điều kiện; phân biệt setting/rating, peak/continuous, default/limit. Tìm ngược ô chưa thấy ở nguồn tương ứng. Ghi xung đột và vùng thiếu dữ liệu. Cơ chế CLI chỉ kiểm tra cấu trúc; không thay thế kiểm chứng ý nghĩa từ nguồn.

## V2.1
Áp dụng danh mục trường tối thiểu `../dat-product-research/references/detail-fields.json`; mở rộng hợp mọi trường thực trong nguồn. Gắn field_id/variant_ids. Chức năng: nguyên lý, mode, điều kiện, mã tham số đã xác minh, giới hạn và phụ thuộc. Không sử dụng mỗi chữ Có/Không làm mô tả chức năng. Mỗi thông số kỹ thuật một hàng, phân biệt đại lượng, duty và test conditions.
