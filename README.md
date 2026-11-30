# DAT Product Research — Industrial Engineering Intelligence

Kho mã nguồn, runtime, MCP và dữ liệu kỹ thuật dùng chung của DAT. Nghiên cứu, so sánh, lựa chọn và đánh giá thay thế VFD, PLC, HMI, Servo theo tài liệu chính hãng. Không bắt buộc bản vẽ 2D/3D; kích thước theo SKU/Frame và nguồn vẫn bắt buộc.

## Bắt đầu

[**Hướng dẫn cài đặt và phân phối**](INSTALL.md) · [**Mã nguồn plugin V3.2.5**](plugin/dat-product-research/) · [**Render Blueprint**](https://dashboard.render.com/blueprint/new?repo=https://github.com/ngtuandat0910/DAT-Product-Research)

- **ChatGPT:** [Remote MCP V3.2.5](product-research/mcp/README.md). Cần endpoint HTTPS MCP hoặc tunnel đã triển khai và quyền kết nối. Repo URL không tự cài plugin.
- **Codex:** [Runtime V3.1.1](https://github.com/ngtuandat0910/DAT-Product-Research/releases/tag/dat-runtime-v3.1.1). Tải đúng release, kiểm tra SHA-256, cài dependencies và chạy preflight.
- **Quản trị:** [MCP source + Docker](product-research/mcp/) · [Actions](https://github.com/ngtuandat0910/DAT-Product-Research/actions) · [Runtime source](product-research/runtime/v3.1.1/).

## Trạng thái
Runtime V3.1.1 đã phát hành. MCP V3.2 đã có build và kiểm thử giao thức CI, image GHCR theo commit; Blueprint Render chuẩn bị tự triển khai sau CI. Render mới đã LIVE; kết quả probe HTTPS độc lập của endpoint mới chưa được truy xuất. Chưa nghiệm thu gọi MCP có xác thực từ ChatGPT. Production Acceptance chưa xác nhận trên ChatGPT và sản phẩm thật. SCREEN_PASS không phải DIRECT.

## Cấu trúc
- `product-research/mcp/`: MCP, Docker, kiểm thử protocol và runbook.
- `product-research/runtime/v3.1.1/`: runtime, checksum, logo DAT, báo cáo.
- `product-research/knowledge/`: schema/catalog có nguồn, CANDIDATE và REVIEWED.
- `manufacturers/INVT/`: chỉ mục nguồn INVT, chưa phải kho SKU đầy đủ.
- `crawlers/invt/`: thu thập link có kiểm soát.
- `industrial-guide/`, `asset_index.json`: tài nguyên Guide Generator giữ nguyên.
- `.github/workflows/`: CI/CD runtime và MCP.

## Bảo mật và chất lượng
Repo Public. Không đưa hồ sơ khách hàng, token, tài liệu nội bộ hoặc PDF không có quyền phân phối lên GitHub. Logo thuộc DAT. Kiểm tra đúng SKU, revision, duty, trang nguồn; không dùng giả lập để phê duyệt kỹ thuật. Không mở MCP anonymous cho dữ liệu riêng.

## Người dùng cuối
Sau khi quản trị triển khai và chia sẻ plugin, người dùng kết nối một lần, không tải ZIP thủ công. Nếu chưa có endpoint thật, chỉ dùng local runtime/Codex. Không tuyên bố cài đặt thành công khi preflight hoặc tool discovery chưa chạy.


## V3.2.5 — MCP Recovery (2026-11-30)
Render Free Singapore service is LIVE at https://dat-product-research-mcp-vm95.onrender.com/mcp; deployment commit df064439d2e3b56a5651c9af17d7c749729621a1. Service: https://dashboard.render.com/web/srv-dc6pe33l550s73b2le8g. CI regression of recovery PR #1 PASS (run 46450871034, synthetic data). New unauthenticated HTTPS probe configured; its result has not yet been independently retrieved. ChatGPT authenticated tool discovery and real product/PDF delivery acceptance remain pending. Old endpoint retired from configuration. No credential in repository.
