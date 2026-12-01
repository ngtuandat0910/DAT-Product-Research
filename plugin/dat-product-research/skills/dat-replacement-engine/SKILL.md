---
name: dat-replacement-engine
description: "Đánh giá khả năng thay thế thiết bị công nghiệp, các điều kiện bắt buộc, thay đổi phần cứng/phần mềm và nghiệm thu."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Đánh giá thay thế
Phân biệt chiều A→B và B→A khi người dùng chỉ yêu cầu so sánh. Ưu tiên INVT khi tìm thiết bị thay hãng khác nhưng không ép kết quả. Với mỗi chiều, đối chiếu nguồn, dòng liên tục, duty/overload, loại motor, chế độ điều khiển, safety, I/O, network, cơ khí, môi trường, option và phần mềm. Mỗi dòng có căn cứ, điều kiện, hậu quả, hành động; không bù lỗi bằng điểm. Nếu một yêu cầu bắt buộc không đáp ứng: KHÔNG TƯƠNG THÍCH trong cấu hình đó; nếu có giải pháp cải tạo khả thi, mô tả phạm vi và xác minh lại. Thiếu dữ liệu quyết định: CHƯA ĐỦ CƠ SỞ KẾT LUẬN ở cấp SKU/site. THAY THẾ CÓ ĐIỀU KIỆN chỉ cho thay đổi/kiểm tra xác định được; CẦN CẢI TẠO nếu sửa đáng kể; THAY THẾ TRỰC TIẾP khi tất cả điều kiện bắt buộc đã xác minh không cần thiết kế lại. Tách kết luận capability cấp Series. Lập danh sách phụ kiện mua thêm/mã đã xác minh, sửa dây/terminal, mapping tham số và thanh ghi, test bench/no-load/load, liên động và nghiệm thu; không ghi test đạt khi chưa chạy. Giá, nguồn cung, vòng đời phải có nguồn và thời điểm, nếu chưa có ghi chưa xác minh.

## V2.2 — quy tắc bắt buộc ưu tiên
Đọc `../dat-product-research/references/stability-v2.2.md`. Mỗi chiều `product_id -> product_id` có đủ gate ID chuẩn, không trùng, có nguồn đã đọc cho cả hai phía. DIRECT chỉ ở scope SKU (không SITE), với SKU cụ thể mỗi phía và đúng một variant định mức, tất cả gate đã đạt hoặc N/A có căn cứ (không miễn SUPPLY/RATING/MECHANICAL/SAFETY), không còn gap. Không kết luận trực tiếp ở cấp Series hoặc nhiều SKU. Với hồ sơ có điểm FAIL đã chứng minh nhưng thiếu phần đánh giá còn lại, nêu rõ điểm FAIL và không tương thích trong phạm vi đó, quyết định tổng thể INSUFFICIENT/DRAFT. CONDITIONAL, RETROFIT, INCOMPATIBLE cần điều kiện tương ứng và đầy đủ hồ sơ gate theo V2.2. Nếu chưa chạy được wrapper hoặc chưa có căn cứ quyết định, không khẳng định thay thế trực tiếp. Kiểm tra máy thực và phê duyệt site là nhiệm vụ riêng; không tự xác nhận.

## V3.0 — Engineering Intelligence
Đọc dat-engineering-intelligence V3.0 cho match/screen theo exact SKU và điều kiện; chạy hai chiều nếu yêu cầu compare. Chỉ dùng SCREEN_PASS làm shortlist, không biến thành gate PASS hoặc DIRECT. Đánh giá độc lập mọi gate V2.2 với nguồn thật; ghi lý do nếu khác kết quả sàng lọc. Không tự suy ra motor pairing, pinout, option, firmware, safety, CAD fit hoặc chương trình tương thích.
