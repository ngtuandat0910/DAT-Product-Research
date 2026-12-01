---
name: dat-model-resolver
description: "Nhận diện mã sản phẩm công nghiệp, Series, voltage class, duty, frame và ordering code trước khi so sánh."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Nhận diện và phân cấp
- Xác định hãng, loại thiết bị, tên chính xác, SKU, revision/firmware, region, voltage class, tải, enclosure, frame. Giữ nguyên tên người dùng, phân biệt tên gần giống.
- Nếu tên Series rõ, truy tài liệu hãng, catalogue, selection tables và ordering code. Tạo danh sách nhánh điện áp/cấu hình/định mức, mỗi nhánh có nguồn và locator; thu đủ SKU đã công bố, không suy mã từ công suất. Lập `branches`, `variants` và danh sách expected_ids được lấy từ nguồn; ghi nhánh chưa đọc được. Không coi danh sách do AI tự tạo là bằng chứng đầy đủ.
- Nếu không nhận diện sau khi tìm chính hãng và tra cứu mục tiêu, hỏi đúng một thông tin (ảnh tem/mã/hãng). Không xuất kết luận hoàn chỉnh cho model chưa nhận diện.
- Chỉ ghép SKU khi cùng điều kiện điện áp, dòng, duty, tải, môi trường; trường hợp không có đối ứng ghi riêng. Với yêu cầu lựa chọn, lấy dòng motor/nameplate, overload, yêu cầu ứng dụng trước khi chốt.

## V2.1
Bắt buộc mục 05 theo `../dat-product-research/references/comparison-standard-v2.1.md`: mọi variant phải có hàng `sku_equivalence` với mã, dòng, kW, duty, frame và nguồn; không có đối ứng vẫn xuất hàng riêng. Danh sách expected_ids lấy độc lập từ các bảng nguồn, không tạo từ danh sách đã trích. Đối chiếu số dòng từng bảng hãng và ghi phạm vi thiếu.
