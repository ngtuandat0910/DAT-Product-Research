# Hợp đồng dữ liệu nghiên cứu — V2.0
Dùng `report-schema.json` làm schema chính. Đầu vào là JSON UTF-8, không phải dữ liệu mẫu. Mỗi giá trị là string để giữ nguyên định mức, ký hiệu và điều kiện; đơn vị tách riêng; không gộp duty/rating. `sources` ghi đường dẫn tài liệu hoặc URL đã tra, title, revision (nếu chưa rõ phải nêu), loại và checked. `evidence` chứa source_id + locator (trang PDF/trang in, bảng/section). `checked=true` chỉ khi thực sự đã đọc đúng phần. `VERIFIED`, `FAMILY_LEVEL`, `CONDITIONAL`, `NOT_SUPPORTED`, `CONFLICT` phải có nguồn được kiểm tra; CONFLICT có ít nhất 2 nguồn. `NOT_FOUND` ghi nguyên văn chưa có dữ liệu xác minh, không dùng "không hỗ trợ". Nguồn thứ cấp ghi nhãn và không tự nâng thành chính hãng. `products` là các đối tượng so sánh theo đúng thứ tự; mọi row có một cell mỗi product theo cùng thứ tự; mỗi cell có condition và impact ở row.

`branches` liệt kê mọi nhánh theo danh mục hãng; `expected_ids` phải được tạo từ danh sách SKU thực đã đọc; `variants` giữ mỗi SKU/duty/voltage/frame và nguồn; không dùng số mẫu tùy tiện. Với PLC/HMI/servo, trường điện áp/duty/current/power/frame không áp dụng ghi rõ Không áp dụng; không để trống. Với SKU cũng cần nhánh tương ứng. `drawings.frame_ids` khớp đúng trường frame của variants cùng product, `path` là PNG/JPEG từ nguồn local thật, không phải URL. `gates` ghi chiều, yêu cầu, kết quả, evidence/action; với so sánh hai chiều, có hai tập riêng.

`sections` có đủ ID 1–20 theo thứ tự sau. COMPLETE nghĩa đã đối chiếu phạm vi của mục, không chỉ có tiêu đề. PARTIAL ghi chính xác thiếu gì. NOT_APPLICABLE cần lý do. Mục không dùng bảng có thể ghi note đầy đủ; mục kỹ thuật chính cần rows. `state=COMPLETE` chỉ khi mọi nội dung bắt buộc có căn cứ, không thiếu nhánh/mục/frame hoặc tài liệu quyết định. `DRAFT` cho thiếu dữ liệu; `limitations` ghi cụ thể. Không biến trạng thái COMPLETE thành phê duyệt site.

1. Kiểm soát tài liệu
2. Kết luận tổng quan
3. Mục tiêu, phạm vi, điều kiện đánh giá
4. Tổng quan sản phẩm
5. Model và phân cấp sản phẩm
6. Đặc tả kỹ thuật
7. Chức năng và thuật toán điều khiển
8. Phần cứng và I/O
9. Truyền thông và tích hợp
10. Cơ khí và lắp đặt
11. Option và phụ kiện
12. Phần mềm và triển khai kỹ thuật
13. An toàn, bảo vệ, độ tin cậy
14. Đánh giá ứng dụng
15. Khả năng thay thế
16. Ưu điểm và hạn chế
17. Chi phí, nguồn cung, vòng đời
18. Kiểm chứng và thử nghiệm
19. Kết luận kỹ thuật và đề xuất
20. Tài liệu tham chiếu, lịch sử hiệu chỉnh và phụ lục

`decisions`: mỗi chiều có classification DIRECT / CONDITIONAL / RETROFIT / INCOMPATIBLE / INSUFFICIENT, scope SERIES / SKU / SITE và reason. `direction` phải khớp nguyên văn các dòng gates; so sánh hai sản phẩm đánh giá hai chiều. Không DIRECT nếu có điều kiện chưa đạt. Ảnh bản vẽ phải nằm trong thư mục chứa JSON hoặc thư mục con, không tham chiếu ngoài phạm vi.

## Bổ sung bắt buộc V2.1
Mỗi `sections.rows` có `field_id` (snake_case); danh sách trường tối thiểu theo category và section ID tại `detail-fields.json`. Mỗi cell có `variant_ids` (mảng ID từ `variants`, đúng product). Một giá trị dùng cho nhiều SKU chỉ khi nguồn chứng minh chung và phải liệt kê tất cả ID áp dụng. Dùng `sku_equivalence` ở mục 05 để đối chiếu tất cả SKU/định mức; một cell chứa SKU/duty/dòng/kW/frame đúng các variant tương ứng. Trường ngoài danh mục tối thiểu có ID riêng. Ô không có đối ứng NOT_APPLICABLE + danh sách rỗng + lý do; chưa tìm được đối ứng NOT_FOUND. Mỗi variant cần đủ các field tối thiểu theo mục, kể cả trường không áp dụng có giải thích. DRAFT cho thiếu coverage; COMPLETE bị chặn. Không tự thêm danh sách SKU hoặc thông số chưa có nguồn. Đọc `comparison-standard-v2.1.md` để kiểm chứng ý nghĩa. Schema cũ không có hai trường này phải được bổ sung căn cứ trước khi dùng V2.1, không tự điền mặc định mọi biến thể.
