---
name: dat-rnd-report
description: "Chuẩn báo cáo kỹ thuật DAT R&D-CMP-001; xuất PDF và bảng dữ liệu từ dữ liệu có cấu trúc."
---

# Báo cáo DAT R&D-CMP-001 — V3.1.1
Quy tắc hiện hành: chỉ bắt buộc bảng kích thước theo từng frame/SKU có nguồn/trang; bản vẽ 2D/3D tùy chọn. `drawings: []` hợp lệ. Mọi yêu cầu bắt buộc hình trong report-standard hoặc template lịch sử được thay thế bởi quy tắc này. Giữ đầy đủ 20 mục và các gate khác.
Áp dụng cùng skill điều phối. Đọc `references/report-standard.md` (đủ 20 mục) và dùng `references/RD-CMP-001.docx` làm tham chiếu bố cục, không phải báo cáo hoàn chỉnh. Dùng JSON trung gian; các cột sản phẩm liền nhau, nguồn và locator từng ô, tác động ở cột cuối. Với nhiều dòng, tách nhóm hoặc bảng cặp. Đính kèm PDF thực có logo DAT gốc `../dat-product-research/assets/dat-logo.png` mỗi trang, title/mã/Rev/số trang, font Unicode, table header lặp qua trang, không trang trắng, không chồng lấn. Script `../dat-product-research/scripts/dat_engine_v22.py report` dùng backend template PDF cố định cùng cổng nghiệm thu V2.2; `preflight`, `validate`, `check-pdf` kiểm tra tài nguyên, dữ liệu và file; `excel` xuất bảng chỉnh sửa được khi cần. Không chạy `dat_engine.py` riêng để phát hành V2.2. Hình nguồn nếu được yêu cầu và có trong báo cáo phải giữ chú thích và frame. Không biến template mẫu thành báo cáo giả. Dùng tiêu chuẩn tiếng Việt, không thuật ngữ quy trình nội bộ; không tự tạo phê duyệt. Nếu không có logo thật, chỉ dự thảo được phép có chú thích thiếu logo. Nếu không có script/tool, áp dụng checklist thủ công và chỉ xuất DRAFT ghi rõ giới hạn, không claim nghiệm thu tự động. Nếu chỉ xác nhận model thì không tạo PDF. Đầu ra chat kết luận trước rồi bảng. Báo cáo đầy đủ 20 mục, không bỏ mục vì thiếu thông tin: ghi lý do và trạng thái rõ.

## Rev 1.1
Đọc thêm `../dat-product-research/references/comparison-standard-v2.1.md`; bổ sung nội dung chi tiết cho mục 05/06/07/10, các mục liên quan và phụ lục. Giữ bố cục 20 mục, không cắt bảng SKU/frame; gắn ID biến thể trong từng ô. Logo gốc mới tại `../dat-product-research/assets/dat-logo.png` là file nguyên bản người dùng vừa gửi. Không đổi nền, màu, tỷ lệ. Dùng revision 1.1 trở lên cho báo cáo theo chuẩn này.

## V2.2
Đọc `../dat-product-research/references/stability-v2.2.md` và `../dat-product-research/references/runtime.md`. Dùng file tạm rồi chuyển thành file cuối khi kiểm tra thành công; giữ mã báo cáo/revision, không gửi file cũ khi lượt tạo hiện tại lỗi. Đối chiếu marker 20 mục và SKU tự động, đối chiếu nội dung bảng, bố cục và hình nếu có trước giao; chỉ claim COMPLETE nếu tất cả điều kiện đã đạt. Không đánh đồng COMPLETE với phê duyệt hiện trường.

## V2.6 — Report Runtime
Áp dụng `../dat-report-runtime/SKILL.md` và `../dat-report-runtime/references/runtime-guide.md` cho đường thực thi PDF/Excel; wrapper gọi CLI V2.2 canonical, không thay các yêu cầu trên. Preflight kiểm tra lock/logo, prepare lưu output riêng + log + preview, attest chỉ sau khi xem toàn bộ PDF. Không coi logo thử nghiệm là logo DAT, thiếu resource/executor ghi BLOCKED và chỉ DRAFT thủ công có giới hạn. Không phê duyệt site tự động.

## V2.6.1 — logo DAT người dùng cung cấp 29/11/2026
Logo PNG mới 800 × 310 px, 6.557 bytes, SHA-256 `0837f3d51e6d695337558b608ef53ff1193f723aa4a02959e70b62bb0dba4fa5` được khóa riêng trong runtime-lock. Giữ nguyên logo 768 × 291 cũ trong package account; runner ưu tiên file `assets/dat-logo-user-20261129.png` nếu có, hoặc logo cũ đúng hash, hoặc `--logo` trùng một trong hai hash. Không chấp nhận logo bất kỳ khác. Recovery kit mới đã chứa logo người dùng cung cấp; bỏ `--logo` khi chạy. Không public tài sản DAT. Quy tắc này thay thế mọi mô tả trước đó rằng recovery kit không chứa logo hoặc chỉ có một hash.

## V3.0 — Engineering Intelligence
Nếu V3.0 đã chạy, ghi phạm vi, điều kiện, kết quả sàng lọc và phép tính chênh lệch tại mục 05/06/10/15/18, nguồn từng SKU và giới hạn. Giữ JSON tính toán riêng; không tự sửa schema hoặc lock runtime. Không coi SCREEN_PASS là DIRECT/COMPLETE. Nếu chưa chạy, ghi NOT_RUN và lý do.

## Runtime 2.6.2
Dùng quy trình diagnose/recovery trong `../dat-product-research/SKILL.md`; nếu host không mount package, dùng kit DAT_Acceptance_Runtime_v3.1.1.zip được cấp và xác minh. Nếu không truy cập được kit/executor chỉ phát hành DRAFT có nguồn và giới hạn, nêu nguyên nhân BLOCKED cụ thể.


## V3.2 — Distribution and MCP readiness (current)
Canonical repository https://github.com/ngtuandat0910/DAT-Product-Research. Use pinned Runtime v3.1.1 (same ZIP and manifest SHA-256); historical V2.3 catalog repository field remains a legacy identifier. Use new name for retrieval. Remote MCP source and CI in product-research/mcp; only call actual connected tools after discovery and dat_preflight. No live endpoint has been provisioned in this package. Until then use verified bootstrap/runtime; when unavailable report exact BLOCKED reason and DRAFT. dat_engineering follows V3.0 contract; dat_validate is structural validation, dat_report_preview DRAFT only, optional drawings, pending visual review, bounded embedded PDF. Do not send confidential data to public-data gateway. Never equate SCREEN_PASS with DIRECT or site approval. A repository URL cannot silently install a ChatGPT plugin. User must approve supported installation/connection. Public source includes approved logo only; legacy logo and DOCX reference omitted. DOCX is optional for runtime. Do not treat historical test results as current runs.


## V3.2.1 — Live Remote MCP (highest priority)
Endpoint https://dat-product-research-mcp-9n4u.onrender.com/mcp; HTTPS health and unauthorized denial passed GitHub Actions 46263091826. Authenticate through supported credential UI with operator-provided DAT_API_KEY. Never paste key in chat or repo. Actual authenticated tool discovery, preflight and PDF delivery in ChatGPT remain unverified. Use connected tools first; otherwise report BLOCKED or verified local fallback. Public technical input only; dimensions and evidence mandatory, drawings optional. SCREEN_PASS is not DIRECT.
