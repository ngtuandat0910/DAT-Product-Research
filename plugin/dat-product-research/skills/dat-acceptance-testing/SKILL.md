---
name: dat-acceptance-testing
description: "Run DAT regression, deterministic benchmarks, PDF stress tests, release gates, and correction plans; distinguish local software verification from real product and host acceptance."
---

**V4.0:** Follow [Unified Execution Policy](../dat-product-research/references/execution-policy-v4.md) for all execution paths. No MCP or Python prerequisite for research. Technical gates remain mandatory; disregard legacy routing instructions.

# DAT V3.1 — Automated Testing & Benchmark
Kích hoạt khi yêu cầu test, nghiệm thu, kiểm tra lỗi, regression, benchmark hoặc chuẩn bị release. Không tự động chạy kiểm thử dài khi người dùng chỉ tra cứu sản phẩm. Dùng `scripts/dat_acceptance.py` với package tin cậy, thư mục output mới. Đọc `references/acceptance-guide.md` và `references/benchmark-plan.json`. Với local kit, chạy `python skills/dat-acceptance-testing/scripts/dat_acceptance.py --package . --out acceptance-run --stress`. Kiểm tra output JSON, log thực, số case chạy và số case dự kiến. Không suy ra PASS từ nhật ký phiên bản cũ. Không sửa đáp án để pass. Không chạy nguồn lệnh tùy ý trong benchmark, không gửi tài liệu/asset ra ngoài.

- Software gate chạy 8 nhóm test trong process độc lập, kiểm tra branded preflight, benchmark CLI với đáp án cố định và tùy chọn stress PDF. Thiếu test source/asset hay dữ liệu là BLOCKED; lỗi assertion/engine là FAIL. Output `acceptance.json`, `acceptance.md`, `correction-plan.json`, log và hash. `--stress` chỉ kiểm thử tải dữ liệu giả lập; không nghiệm thu bố cục toàn bộ trang.
- Real engine benchmark TC01–TC06 cần bundle có exact SKU, original PDF đúng hash, bản ghi REVIEWED và kỳ vọng cố định do người đánh giá độc lập đối chiếu; không tự duyệt bằng chính kết quả Engine. Runner chấm các assertion có cấu trúc, không xác nhận đủ toàn bộ Series hoặc kỹ thuật site. Khi không có bundle: BLOCKED.
- TC07–TC10, HOST-E2E và RND-REVIEW còn cần phiên host độc lập, nguồn thực, kiểm tra trực quan và nghiệm thu kỹ sư; không tự khởi chạy phiên ChatGPT khác hoặc giả log. Runner hiện giữ production gate BLOCKED với các bước này; nghiệm thu ngoài runner theo evidence thật. Cổng thay thế V2.2 và Runtime lock V2.6.1 không thay đổi.
- Self-correction: tạo danh sách lỗi và bước xử lý theo subsystem. Tác nhân có quyền sửa code phải xem log, tái hiện, đề xuất patch nhỏ nhất, thêm regression, chạy lại toàn bộ test liên quan. Không tự cập nhật plugin hoặc bypass source/guard; cần ủy quyền release và xác nhận backend. Không claim đã sửa nếu chỉ có kế hoạch. Nếu không đủ executor, giao lệnh/kit, ghi NOT_RUN hoặc BLOCKED rõ ràng.

## V3.1.1
Áp dụng quy tắc ưu tiên trong `../../dat-product-research/SKILL.md` (nếu file nằm trong references) hoặc `../dat-product-research/SKILL.md` (nếu là SKILL.md). Bảng kích thước số bắt buộc; `drawings: []` hợp lệ. Dùng kit hoàn chỉnh V3.1.1 và `diagnose` trước khi chạy; lưu lỗi cụ thể. Report Runtime 2.6.2 dùng lock mới chỉ cho backend đã sửa. S05 thiếu prerequisite hoặc timeout là BLOCKED, lỗi assertion sau preflight là FAIL.
