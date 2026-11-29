# DAT Product Research — Industrial Engineering Intelligence

Kho mã nguồn, runtime, MCP và dữ liệu kỹ thuật dùng chung của DAT. Nghiên cứu, so sánh, lựa chọn và đánh giá thay thế VFD, PLC, HMI, Servo theo tài liệu chính hãng. Không bắt buộc bản vẽ 2D/3D; kích thước theo SKU/Frame và nguồn vẫn bắt buộc.

## Bắt đầu

[**Hướng dẫn cài đặt và phân phối**](INSTALL.md) · [**Mã nguồn plugin V3.2**](plugin/dat-product-research/) · [**Render Blueprint**](https://dashboard.render.com/blueprint/new?repo=https://github.com/ngtuandat0910/DAT-Product-Research)

- **ChatGPT:** [Remote MCP V3.2](product-research/mcp/README.md). Cần endpoint HTTPS MCP hoặc tunnel đã triển khai và quyền kết nối. Repo URL không tự cài plugin.
- **Codex:** [Runtime V3.1.1](https://github.com/ngtuandat0910/DAT-Product-Research/releases/tag/dat-runtime-v3.1.1). Tải đúng release, kiểm tra SHA-256, cài dependencies và chạy preflight.
- **Quản trị:** [MCP source + Docker](product-research/mcp/) · [Actions](https://github.com/ngtuandat0910/DAT-Product-Research/actions) · [Runtime source](product-research/runtime/v3.1.1/).

## Trạng thái
Runtime V3.1.1 đã phát hành. MCP V3.2 đã có build và kiểm thử giao thức CI, image GHCR theo commit; Blueprint Render chuẩn bị tự triển khai sau CI. Render đã LIVE; HTTPS health và chặn yêu cầu không xác thực đã PASS. Chưa nghiệm thu gọi MCP có xác thực từ ChatGPT. Production Acceptance chưa xác nhận trên ChatGPT và sản phẩm thật. SCREEN_PASS không phải DIRECT.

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


## V3.2.1 — Remote MCP đã triển khai
Endpoint: https://dat-product-research-mcp-9n4u.onrender.com/mcp. Xem [INSTALL.md](INSTALL.md) để cài plugin và nhập API Key qua giao diện bảo mật. Repo không chứa key. [HTTPS probe PASS](https://github.com/ngtuandat0910/DAT-Product-Research/actions/runs/46263091826). Chưa nghiệm thu PDF trong ChatGPT hoặc dữ liệu sản phẩm thật.
