# DAT Product Research 2.0.0 — 28/11/2026
- Giữ ID, phạm vi riêng tư, 4 skill hiện hữu, logo và mẫu R&D-CMP-001; mở rộng thành 12 skill, điều phối tập trung.
- Hợp đồng JSON, 20 mục báo cáo, nguồn từng ô, danh mục nhánh/SKU/frame, kết luận có cấu trúc và kiểm tra điều kiện thay thế.
- CLI Python: extract, drawing, validate, report, check-pdf, excel, test. Không gọi mạng và không lưu cơ sở dữ liệu ngoài. Có thể xuất JSON/XLSX để tái dùng.
- PDF dùng template ReportLab cố định, font Unicode, header/logo gốc, số trang và bảng lặp header; không phát hành bản hoàn chỉnh khi thiếu logo hoặc dữ liệu quyết định. Logo gốc và DOCX do backend giữ lại từ release trước.
- Kiểm thử Python: 21/21 ca tổng hợp đạt. Kiểm thử bổ sung với logo RGBA giả lập (không phải DAT): PDF 14 trang, kiểm tra hình ảnh trang đầu/trang tiếp theo/trang phụ lục. PDF C2000/GD200A của release trước bị kiểm tra phát hiện trang 5 và 7 ít/không có nội dung. Không sửa báo cáo cũ trong release này.
- Chưa kiểm thử end-to-end runtime ChatGPT/Codex, khả năng đọc asset gốc trong host, hoặc tính đúng của dữ liệu sản phẩm thật. Không coi bộ kiểm tra cấu trúc là xác minh kỹ thuật độc lập; kiểm tra nguồn và render vẫn bắt buộc. Không chứng nhận production-ready.
- Bài test tích hợp chưa chạy: C2000/GD200A, MD520/GD350A, TS600/Easy 52x, motor IMS20B/DA200, exact 22 kW, model không tồn tại, mất truy cập hãng/asset, prompt injection từ tài liệu. Đánh giá các ca này trên host thực với nguồn hãng và log thực thi.

## 2.1.0 — 28/11/2026
Logo DAT cập nhật bằng file người dùng cung cấp (nguyên byte). Chuẩn báo cáo Rev 1.1: bắt buộc bảng đối chiếu đầy đủ SKU, chi tiết chức năng, kích thước theo frame và thông số kỹ thuật. Schema thêm field_id và variant_ids; kiểm tra phạm vi theo từng biến thể/cấp sản phẩm. PDF hiển thị ID áp dụng. 27 bài kiểm thử chạy local; không chứng nhận full-flow ChatGPT hoặc tính đúng của tài liệu hãng. Giữ 12 skill, ID, biểu mẫu gốc và quyền riêng tư.
