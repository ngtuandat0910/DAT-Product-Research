# DAT Industrial Knowledge Base

Kho tài nguyên dùng chung cho DAT Industrial Guide Generator.

Repository hiện ở chế độ Public. Chỉ đưa tài nguyên được phép công khai; không đưa tài liệu khách hàng, dữ liệu nội bộ, token hoặc mật khẩu.

## Cấu trúc
- `industrial-guide/assets/`: logo, ảnh thiết bị, mẫu poster và CSS.
- `industrial-guide/scripts/`: bộ dựng HTML và kiểm tra.
- `industrial-guide/references/`: hướng dẫn dữ liệu.
- `asset_index.json`: danh mục tài nguyên dự kiến, checksum và đường dẫn. Chỉ coi tài nguyên sẵn sàng khi file tồn tại và checksum khớp.

## Trạng thái
Đang khởi tạo. Các ảnh nhị phân phải được tải lên trước khi plugin có thể sử dụng kho. Không dùng ảnh mẫu làm nguồn thông số hoặc sơ đồ điện. Không dùng ảnh ngoại vi để suy ra NO/NC, pinout, tín hiệu hoặc định mức.

## DAT Product Research

- [`product-research/`](product-research/): dữ liệu và tiêu chuẩn báo cáo kỹ thuật dùng chung (nguồn V2.1.1).
- [`product-research/index.json`](product-research/index.json): danh mục tài nguyên và trạng thái tải lên.
- Logo DAT sử dụng đường dẫn chung đã có trong `asset_index.json`; kiểm tra file và SHA-256 trước khi dùng.
