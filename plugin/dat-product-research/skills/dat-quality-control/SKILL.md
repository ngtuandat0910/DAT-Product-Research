---
name: dat-quality-control
description: "Nghiệm thu dữ liệu, model, nguồn, tính tương thích và PDF trước khi bàn giao kết quả DAT."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Nghiệm thu bắt buộc — V2.2
Đọc `../dat-product-research/references/runtime.md` và `../dat-product-research/references/stability-v2.2.md`. Chỉ chạy `dat_engine_v22.py preflight`, `validate`, `report`, `check-pdf` khi executor và tài nguyên có sẵn. Không dùng backend `dat_engine.py` để bypass kiểm tra. Kiểm tra model/branch/variant theo nguồn, điều kiện rating, source locator của từng ô, đủ 20 mục, option và bảng kích thước, kết luận/điều kiện, không lẫn NOT_FOUND với không hỗ trợ, nguồn không có chứng cứ không được VERIFIED. Kiểm tra logo gốc mọi trang, font tiếng Việt, trang trống, glyph thay thế, text vượt biên, table header, hình đọc được nếu có, file mới thực sự tồn tại và log thành công. CLI không kiểm chứng nội dung nguồn chính hãng hoặc nhận dạng đầy đủ bản vẽ bằng ngữ nghĩa; người phân tích phải đối chiếu nguồn và xem render. Nếu lỗi blocking, sửa và chạy lại; nếu nguồn chưa đủ, phát hành dự thảo có giới hạn hoặc chỉ chat. Không dùng dữ liệu mẫu để lập báo cáo khách hàng. Không tuyên bố đã qua kiểm thử host nếu chỉ test trong Python. Lưu log JSON và kết quả kiểm tra vào artifact công việc khi có quyền, không lưu bí mật. Khi thay đổi plugin dùng regression fixtures và test thực tế ở ChatGPT/Codex, giữ release ID và version; không phát hành công khai.

## V2.1 và V2.2
Kiểm tra `comparison-standard-v2.1.md` và `detail-fields.json` trong references của dat-product-research. Mọi variant phải xuất hiện trong đối chiếu SKU và đủ trường tối thiểu thuộc loại thiết bị, bao gồm từng thông số kỹ thuật, chức năng và kích thước. Xác nhận số lượng độc lập từ catalogue, không chỉ đếm trường JSON. Kiểm tra mô tả chức năng có điều kiện/giới hạn, bảng kích thước số (hình tùy chọn), so khớp logo gốc. Kiểm tra gate ID theo loại thiết bị, chiều thay thế, đủ chứng cứ của cả hai sản phẩm; DIRECT không được dùng cho Series hay thiếu gate. Kiểm tra marker PDF không thay cho đối chiếu từng bảng và kiểm tra trực quan. Nếu nguồn chưa đủ, ghi đúng phạm vi thiếu và hạ DRAFT. Không claim COMPLETE chỉ vì validator qua. Nếu không thể chạy wrapper V2.2, chỉ được phát hành DRAFT có chú thích kiểm tra thủ công hoặc trả lời có căn cứ. Không dùng lại file cũ sau lỗi xuất hiện tại.

## V2.6 — Report Runtime
Áp dụng `../dat-report-runtime/SKILL.md` và `../dat-report-runtime/references/runtime-guide.md` cho đường thực thi PDF/Excel; wrapper gọi CLI V2.2 canonical, không thay các yêu cầu trên. Preflight kiểm tra lock/logo, prepare lưu output riêng + log + preview, attest chỉ sau khi xem toàn bộ PDF. Không coi logo thử nghiệm là logo DAT, thiếu resource/executor ghi BLOCKED và chỉ DRAFT thủ công có giới hạn. Không phê duyệt site tự động.

## V2.6.1 — logo DAT người dùng cung cấp 29/11/2026
Logo PNG mới 800 × 310 px, 6.557 bytes, SHA-256 `0837f3d51e6d695337558b608ef53ff1193f723aa4a02959e70b62bb0dba4fa5` được khóa riêng trong runtime-lock. Giữ nguyên logo 768 × 291 cũ trong package account; runner ưu tiên file `assets/dat-logo-user-20261129.png` nếu có, hoặc logo cũ đúng hash, hoặc `--logo` trùng một trong hai hash. Không chấp nhận logo bất kỳ khác. Recovery kit mới đã chứa logo người dùng cung cấp; bỏ `--logo` khi chạy. Không public tài sản DAT. Quy tắc này thay thế mọi mô tả trước đó rằng recovery kit không chứa logo hoặc chỉ có một hash.

## V3.0 — Engineering Intelligence
Đối chiếu kết quả V3.0 với bản ghi SKU, nguồn và điều kiện thật; kiểm tra không trộn context, không bỏ sót FAIL/UNKNOWN, không nâng SCREEN_PASS thành DIRECT/COMPLETE, không coi thiếu dữ liệu là không tương thích. Mọi gate V2.2 và kiểm tra V2.6.1 vẫn bắt buộc. Không khẳng định V3.0 chạy nếu không có log/output thực.

## V3.1 — Acceptance Testing
Khi yêu cầu kiểm thử/nghiệm thu hoặc chuẩn bị release, đọc `../dat-acceptance-testing/SKILL.md`. Chạy Test Runner thật, phân biệt PASS/FAIL/BLOCKED, ghi log mới và coverage; không dùng kết quả lưu lịch sử như kết quả mới. Không tự chứng nhận production-ready khi thiếu benchmark thật, host trace hoặc kỹ sư review. Không tự sửa/release plugin. Báo cáo kỹ thuật thông thường vẫn theo V3.0 và Runtime V2.6.1; không chạy regression dài mỗi lần tra cứu.

## V3.1.1 — Quy tắc ưu tiên hiện hành (thay thế yêu cầu hình/bản vẽ cũ)
- Không yêu cầu chèn bản vẽ 2D/3D, không mất thời gian trích ảnh nếu người dùng không yêu cầu. JSON `drawings: []` là hợp lệ; thiếu ảnh không phải gap/FAIL/BLOCKED. Chỉ kiểm tra file, nguồn và phạm vi của hình nếu chủ động đưa vào báo cáo. Bảng số theo manual chính hãng vẫn bắt buộc: W/H/D từng frame/SKU, mounting centers ngang/dọc, hole diameter/kiểu lỗ, clearance, khối lượng và kiểu lắp khi công bố; HMI cutout/panel, PLC rail/expansion, servo flange/pilot/shaft/bolt pattern. Gắn nguồn, locator, điều kiện và variant_ids cho từng ô, không suy từ pixel; không được gọi COMPLETE nếu thiếu kích thước áp dụng/coverage. Các trường không áp dụng phải có lý do và căn cứ. Không khẳng định lắp vừa tại hiện trường khi chưa biết giới hạn cơ khí hiện trường.
- Chính sách này ưu tiên hơn mọi câu yêu cầu hình/bản vẽ bắt buộc trong chuẩn lịch sử V2.1/V2.2, report-standard, data-contract, template, benchmark và các skill chuyên ngành. Không bỏ điều kiện kỹ thuật, nguồn, SKU hoặc safety khác.
- Thực thi và fallback theo execution policy; không yêu cầu kit riêng.
- Khi không có kit/code, fallback PDF dùng công cụ artifact hiện hữu: 20 mục đúng R&D-CMP-001, bảng số theo từng SKU/frame, logo DAT chỉ khi file PNG đã duyệt đúng hash và đọc được, font Unicode, header/footer, số trang, nguồn/locator, review render; ghi DRAFT và `canonical runtime BLOCKED`, không claim validator hoặc COMPLETE. Không tự đổi điều kiện phát hành chính thức khi thiếu dữ liệu/kiểm tra bắt buộc.
