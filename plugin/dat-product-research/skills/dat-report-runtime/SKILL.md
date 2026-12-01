---
name: dat-report-runtime
description: "Thực thi báo cáo DAT PDF/Excel bằng runtime V2.6 có khóa tài nguyên, cổng V2.2, log, preview và nghiệm thu trực quan."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Report Runtime V2.6 — canonical report workflow
V4.0.1: mandatory execution attempt for substantive tasks; use `scripts/dat_execute.py` with actual jobs/report/inventory and new output directory when mounted. PDF default unless user opts out. Read authoritative execution-policy.md. Never equate Standard mode with permission to skip execution.
Áp dụng khi tạo hoặc kiểm tra PDF R&D-CMP-001. Đọc `references/runtime-guide.md` và `references/runtime-lock.json`. Runtime không gọi mạng và không tự cài dependency. Không gửi hồ sơ, manual hay logo lên repository Public. V2.6 bao ngoài CLI V2.2, không thay đổi thuật toán, schema hoặc điều kiện thay thế. Không gọi trực tiếp backend `dat_engine.py` để bypass guard.

1. **Preflight:** theo execution policy; kiểm tra runtime-lock, logo đúng hash và executor. DOCX là tham chiếu tùy chọn. Không chạy tài nguyên không kiểm chứng.
2. **Recovery:** theo execution policy và native-guide.md. Khi archive không truy cập được hoặc chuyển file rời thiếu, dùng nhóm validation và report-extra theo nhu cầu; không bắt buộc runtime ZIP riêng.
3. **Prepare.** Tạo JSON thật theo data-contract, schema và stability-v2.2, có drawings tương đối trong cùng thư mục JSON. Dùng `dat_runtime.py prepare --package <path> --logo <original if needed> --data <report.json> --out <new directory> --excel` (bỏ --excel nếu không cần). Runner snapshot JSON/drawings, chạy subprocess V2.2 preflight, validate, report, check-pdf, và Excel tùy chọn; ghi hash file và log. Không ghi đè thư mục cũ. Lỗi bất kỳ => BLOCKED, không dùng file cũ. Nếu dữ liệu không đủ mà hợp DRAFT, kết quả vẫn DRAFT; PASS cấu trúc không phải VERIFIED thông số.
4. **Review.** `PENDING_VISUAL_REVIEW` chưa phải phát hành. Đọc `engine-log.json`, `run-manifest.json`; xem preview trang đầu/giữa/cuối và trang bản vẽ, mở PDF kiểm tra toàn bộ trang, tiêu đề, dòng bảng nối trang, source locator, dữ liệu và logo. Không dùng hình preview thay nguồn gốc. Nếu nội dung/cắt chữ/nhầm SKU thì sửa JSON/ảnh đúng nguồn và tạo run mới. Chỉ sau khi thực sự kiểm tra mới gọi `dat_runtime.py attest --out <directory> --reviewer <actual reviewer> --note <actual review note> --confirm-visual`. Reviewer có thể là tác nhân đã thực sự xem tài liệu, phải ghi đúng vai trò, không giả danh kỹ sư/người phê duyệt. Receipt local không phải chữ ký số, chứng nhận kỹ thuật độc lập hay nghiệm thu site. Không tự attest nếu chưa xem. Giao PDF thật và trạng thái DRAFT/COMPLETE theo data, log/receipt nếu người dùng cần; không gọi COMPLETE nếu nguồn chưa đủ. 
5. **Fallback.** Nếu không có Python hoặc kit/logo, chỉ tạo DRAFT bằng artifact tool có sẵn với nội dung xác minh được; ghi rõ không chạy validator/cổng runtime và không có logo gốc nếu thiếu. Không claim runtime PASS hoặc phát hành hoàn chỉnh. Đối chiếu nguồn kỹ thuật, bảo vệ an toàn và giới hạn V2.2 luôn bắt buộc.

## V2.6.1 — logo DAT người dùng cung cấp 29/11/2026
Logo PNG mới 800 × 310 px, 6.557 bytes, SHA-256 `0837f3d51e6d695337558b608ef53ff1193f723aa4a02959e70b62bb0dba4fa5` được khóa riêng trong runtime-lock. Giữ nguyên logo 768 × 291 cũ trong package account; runner ưu tiên file `assets/dat-logo-user-20261129.png` nếu có, hoặc logo cũ đúng hash, hoặc `--logo` trùng một trong hai hash. Không chấp nhận logo bất kỳ khác. Recovery kit mới đã chứa logo người dùng cung cấp; bỏ `--logo` khi chạy. Không public tài sản DAT. Quy tắc này thay thế mọi mô tả trước đó rằng recovery kit không chứa logo hoặc chỉ có một hash.

## V3.1.1
Áp dụng execution policy. Bảng kích thước số bắt buộc; `drawings: []` hợp lệ. Dùng kit hoàn chỉnh V3.1.1 và `diagnose` trước khi chạy; lưu lỗi cụ thể. Report Runtime 2.6.2 dùng lock mới chỉ cho backend đã sửa. S05 thiếu prerequisite hoặc timeout là BLOCKED, lỗi assertion sau preflight là FAIL.
