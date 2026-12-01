---
name: dat-installation-layout
description: "So sánh kích thước cơ khí, frame và lắp đặt theo bảng số liệu chính hãng cho PLC, HMI, VFD, Servo; hình/bản vẽ tùy chọn."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Kích thước và lắp đặt — V3.1.1
Không bắt buộc bản vẽ 2D/3D; mặc định `drawings: []`. Quy tắc này thay thế điều kiện hình bắt buộc trong tài liệu lịch sử V2.1. Thu thập toàn bộ frame/SKU theo nguồn đúng SKU, voltage/duty/enclosure, frame và table/page. Đối chiếu W/H/D mm từng hàng, mounting centers ngang/dọc, hole diameter/kiểu lỗ, fasteners, hướng, kiểu lắp, clearance, cooling, khối lượng, cable access và heat loss nếu công bố. HMI: cutout, panel thickness; PLC: DIN rail, expansion; Servo: flange/pilot/shaft/key/bolt/connector/brake. Bảng số liệu bắt buộc, nguồn/trang và điều kiện từng ô, field_id và variant_ids. Không suy số đo từ pixel, không lấy một frame đại diện toàn dòng. Không khẳng định lắp vừa khi thiếu thông số cần thiết hoặc kích thước tủ thực tế. Chỉ khi người dùng yêu cầu hình, dùng bản vẽ chính hãng đúng nguồn; nếu đưa hình vào JSON, phải khai báo source_id, locator, frame_ids, local PNG/JPEG và caption; không tự vẽ. Thiếu hình không phải gap; thiếu kích thước áp dụng vẫn là gap. Nêu chênh lệch mm và tác động khi đủ căn cứ. Các trường ngoài danh mục tối thiểu cũng ghi nếu hãng công bố.
