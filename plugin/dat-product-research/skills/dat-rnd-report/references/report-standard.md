# DAT — Biểu mẫu kỹ thuật R&D-CMP-001 | Rev 1.0

## 01. Kiểm soát tài liệu
Bìa/header: BÁO CÁO SO SÁNH SẢN PHẨM CÔNG NGHIỆP; hãng và model/Series; mã báo cáo R&D-CMP-001-[định danh báo cáo]; Revision, ngày, phạm vi, trạng thái (Dự thảo kỹ thuật/Đã kiểm tra nguồn/Chờ thử nghiệm). Người lập/kiểm tra/phê duyệt chỉ ghi nếu có dữ liệu, nếu không ghi Chưa phân công/Chờ phê duyệt. Lịch sử Revision ở cuối báo cáo. Không tự tuyên bố đã phê duyệt. Mục lục đối với báo cáo dài.

## 02. Kết luận tổng quan
Một đoạn kết luận có căn cứ, điểm khác biệt quyết định, chiều thay thế, phạm vi rating/model, yêu cầu thay đổi bắt buộc, nội dung chưa xác minh ảnh hưởng kết luận. Bảng: Nội dung | Kết quả | Căn cứ/điều kiện. Nêu rõ model đề xuất khi đủ dữ liệu.

## 03. Mục tiêu, phạm vi, điều kiện đánh giá
Bảng: Hạng mục | Điều kiện/yêu cầu | Nguồn hoặc trạng thái xác nhận. Mục tiêu, ứng dụng, nguồn cấp, tải, duty, môi trường, I/O, mạng, yêu cầu an toàn, điều kiện cơ khí, firmware/region/revision nếu có. Nếu chưa cung cấp ứng dụng thực tế, đánh giá ở cấp sản phẩm với phạm vi nêu rõ, không bịa điều kiện vận hành.

## 04. Tổng quan sản phẩm
Bảng: Hạng mục | Hãng + model A | Hãng + model B | Khác biệt/ý nghĩa. Định vị kỹ thuật, thế hệ, kiến trúc, nhóm ứng dụng, phạm vi cấu hình. Không dùng ngôn từ marketing làm kết luận kỹ thuật.

## 05. Model và phân cấp sản phẩm
Giải mã ordering code, toàn bộ subseries, lớp điện áp, pha, công suất/dòng/duty, CPU, I/O, màn hình, frame, phần cứng và option liên quan theo nhóm sản phẩm. Bảng: Phân cấp/model A | Model B tương ứng | Điều kiện rating/cấu hình | Kết luận/nguồn. Liệt kê đầy đủ các model đã công bố, kể cả model không có đối ứng và phần chưa xác minh. Nếu chỉ có Series, nghiên cứu toàn Series; không chọn vài công suất đại diện. So sánh các tổ hợp hãng công bố, không tự sinh mã. Phụ lục có danh sách đầy đủ rating/model, nguồn và phần chưa truy cập.

## 06. Đặc tả kỹ thuật
Bảng chính: Đặc tả | Đơn vị/điều kiện | [Hãng + model A] | [Hãng + model B] | Khác biệt và ảnh hưởng kỹ thuật. Nếu có yêu cầu ứng dụng cụ thể, thêm cột yêu cầu hoặc tách thành bảng riêng. Cột A và B liền nhau, giữ thứ tự xuyên suốt. Mã nguồn và trang/mục gắn từng ô giá trị hoặc chú thích rõ cho từng hàng. Mỗi hàng là một đại lượng; cùng điều kiện rating, duty, môi trường và firmware. Không trộn định mức liên tục với peak, giới hạn tham số với thông số vật lý, độ phân giải với độ chính xác. Nêu nguồn và điều kiện cho mọi giá trị quyết định. Mở rộng theo hợp toàn bộ trường thông số có trong tài liệu và checklist; không giới hạn số hàng. Với nhiều sản phẩm giữ các cột model cạnh nhau, phân nhóm hợp lý không bỏ dữ liệu.

## 07. Chức năng và thuật toán điều khiển
Bảng: Chức năng | A (cách hoạt động/điều kiện) | B (cách hoạt động/điều kiện) | Khác biệt/ảnh hưởng. Gồm control modes, performance, thuật toán, giới hạn, tính năng đặc biệt theo nhóm. Không chỉ ghi Có/Không khi phụ thuộc mode, firmware, option hoặc tham số.

## 08. Phần cứng và I/O
Bảng: Giao diện/thông số điện | A | B | Khác biệt/ảnh hưởng. Số lượng và loại cổng vật lý, mức điện áp/dòng, sink/source, analog, tốc độ, terminal, pinout, module mở rộng, cách ly, cấp nguồn; chỉ số liên quan tùy nhóm. Đối chiếu trực tiếp sơ đồ đấu nối/terminal khi có nguồn chính thức. Không suy diễn tương thích chân cắm từ hình dạng.

## 09. Truyền thông và tích hợp
Bảng: Giao thức/cổng | A | B | Khác biệt/ảnh hưởng. Phân biệt tích hợp/mua thêm, vật lý, role master/slave/client/server, profile, tốc độ, số kết nối, topology, dữ liệu/thanh ghi, mapping, file mô tả thiết bị và phụ thuộc firmware. Cùng tên giao thức không đồng nghĩa tương thích giao tiếp hoặc program.

## 10. Cơ khí và lắp đặt
Bảng: Model/frame và tiêu chí | A | B | Chênh lệch/ảnh hưởng | Nguồn. Kích thước W×H×D (mm), lỗ/đường kính lắp, mounting, cân nặng, clearance, làm mát, hướng lắp, không gian dây. PLC: DIN rail/module; HMI: panel cutout, độ dày panel; servo: flange, pilot, shaft, bolt pattern, key, connector, phanh. VFD/drive: frame, lỗ bắt vít, làm mát. Với Series, đối chiếu toàn bộ frame theo model/rating. Chèn bản vẽ 2D hãng, nguồn/trang, chú thích và liên kết hàng tương ứng; không tự vẽ kích thước chưa xác minh. Không kết luận lắp vừa nếu chưa có căn cứ cần thiết.

## 11. Option và phụ kiện
Bảng: Chức năng/phụ kiện | A (trạng thái, mã) | B (trạng thái, mã) | Tương thích, điều kiện và hệ quả. Ghi tích hợp/mua thêm/ngoài/không hỗ trợ/chưa xác minh; model/frame, slot, firmware, hạn chế dùng chung, mục đích và số lượng khi có. Bao gồm card mạng, encoder/PG, I/O, STO, braking unit/resistor, reactor, filter, keypad, dây/cáp, connector, license, module PLC, drive/motor phù hợp. Tách danh sách phụ kiện cần mua bắt buộc khi thay thế khỏi phụ kiện tùy chọn; không suy đoán mã hoặc dùng chung khác hãng.

## 12. Phần mềm và triển khai kỹ thuật
Bảng: Hạng mục | A | B | Ảnh hưởng/việc cần thực hiện. Phần mềm, phiên bản, license, công cụ cấu hình/lập trình, tham số/địa chỉ, program conversion, backup/restore, commissioning và giới hạn chuyển đổi. Khi thích hợp lập bảng đối chiếu tham số/chức năng có nguồn; không ngụ ý có thể import chương trình khác hãng nếu chưa xác minh.

## 13. An toàn, bảo vệ, độ tin cậy
Bảng: Tiêu chí | A | B | Đánh giá/điều kiện. Bảo vệ, STO/SIL/PL nếu tài liệu xác nhận, EMC, chứng nhận, IP, điều kiện nhiệt độ/độ cao/ẩm/rung, derating, môi trường, cooling. Phân biệt tính năng an toàn thiết bị với xác nhận an toàn cấp hệ thống. Không kết luận tương đương chỉ vì cùng nhãn tiêu chuẩn.

## 14. Đánh giá ứng dụng
Bảng: Ứng dụng/yêu cầu | A | B | Đánh giá kỹ thuật. Tải, duty, topology và yêu cầu vận hành; phân tích lợi ích, giới hạn và thay đổi triển khai. Chỉ ghi đạt theo điều kiện đã xác định; phân biệt khả năng công bố với kiểm nghiệm. Không áp đặt ứng dụng thực tế chưa được người dùng cung cấp.

## 15. Khả năng thay thế
Ghi chiều A → B; khi cần, lập bảng riêng chiều B → A. Bảng: Yêu cầu bắt buộc | Thiết bị hiện hữu | Thiết bị đề xuất | Đạt/Không đạt/Có điều kiện/Chưa xác minh | Việc phải thực hiện và nguồn. Kiểm tra nguồn cấp, tải, duty, điều khiển, I/O, truyền thông, cơ khí, option, phần mềm, an toàn, môi trường, phụ kiện, commissioning. Mọi điều kiện cần cải tạo ghi cụ thể, có danh sách model tương ứng, BOM phụ kiện, thay đổi dây/terminal, panel, mạng/chương trình/tham số, các phép thử. Điều kiện bắt buộc không đạt không được bù bằng ưu điểm khác. Với family, kết luận theo từng phân cấp matched/unmatched; không khẳng định một SKU dùng được cho toàn family. Ưu tiên INVT khi tìm thay thế cho hãng khác, nhưng không ép kết luận hoặc bóp méo số liệu; so sánh được chỉ định vẫn trung lập.

Phân loại (giữ năm mức của plugin):
- THAY THẾ TRỰC TIẾP: đáp ứng các điều kiện bắt buộc, không cần thay đổi đáng kể thiết kế; ghi các cấu hình và commissioning thông thường.
- THAY THẾ CÓ ĐIỀU KIỆN: khả thi nếu thực hiện những thay đổi hoặc option cụ thể đã xác định, không phải cải tạo đáng kể hệ thống.
- CẦN CẢI TẠO: khả thi nhưng cần sửa đáng kể phần cứng, phần mềm, tủ, mạng, motor hoặc quy trình; nêu phạm vi thiết kế lại và test.
- KHÔNG TƯƠNG THÍCH: có ít nhất một yêu cầu bắt buộc không đáp ứng trong phạm vi đánh giá; nêu điều kiện và bằng chứng.
- CHƯA ĐỦ CƠ SỞ KẾT LUẬN: thiếu dữ liệu quyết định; nêu chính xác tài liệu/thông số/test cần bổ sung. Không đồng nghĩa không hỗ trợ.

## 16. Ưu điểm và hạn chế
Bảng: Tiêu chí | A | B | Hệ quả thực tế. Chỉ nêu khác biệt có căn cứ, không lặp lại toàn bộ bảng thông số, không chấm điểm chủ quan hoặc gọi tốt hơn nếu không có tiêu chí và điều kiện so được.

## 17. Chi phí, nguồn cung, vòng đời
Bảng: Hạng mục | A | B | Ghi chú/nguồn. Giá, option, license, chi phí cải tạo, downtime, availability, lifecycle/EOL, bảo hành nếu có dữ liệu phù hợp thị trường/thời điểm. Không có giá, lead time hoặc EOL xác minh thì ghi Chưa xác minh; không invent. Hạng mục không áp dụng ghi rõ.

## 18. Kiểm chứng và thử nghiệm
Bảng: ID/phép thử | Model/cấu hình/điều kiện | Tiêu chí đạt | Kết quả/bằng chứng | Trạng thái. Gồm kiểm tra tài liệu, test bench, test tải/duty, I/O, mạng, chương trình, an toàn và nghiệm thu tại site theo yêu cầu thực tế. Chỉ ghi Đạt/Không đạt test thực tế khi có kết quả test; nếu chưa chạy ghi Chưa thực hiện. Tách dữ liệu công bố, đánh giá kỹ thuật và test thực tế. Chỉ ghi các rủi ro cụ thể có ảnh hưởng quyết định. Nêu người chịu trách nhiệm/thời hạn khi được giao, không tự tạo.

## 19. Kết luận kỹ thuật và đề xuất
Nêu rõ mức kết luận, chiều thay thế, model/mã đầy đủ nếu đã xác minh, điều kiện rating/cấu hình, các thay đổi bắt buộc, BOM, phép thử còn mở và đề xuất lựa chọn theo ứng dụng. Chỉ cam kết trong phạm vi bằng chứng; không dùng câu chung chung, không khẳng định tương thích 100% nếu chưa có căn cứ. Nếu dữ liệu đủ ở cấp family nhưng chưa đủ tại site, tách kết luận family và điều kiện xác nhận model thực tế. Không lặp lại toàn bộ báo cáo.

## 20. Tài liệu tham chiếu, lịch sử hiệu chỉnh và phụ lục
Bảng: Mã nguồn | Hãng/tên tài liệu | Revision/ngày | Trang/mục/bảng | URL hoặc tên file người dùng cung cấp. Mỗi giá trị quan trọng truy xuất được mã nguồn. Ghi rõ mâu thuẫn phiên bản và phạm vi. Bảng lịch sử Revision và kiểm tra/phê duyệt để người có thẩm quyền điền; không tự phê duyệt. Phụ lục: full rating/model/frame tables, bản vẽ 2D gốc, bảng option, tham số/terminal, bảng phạm vi đã kiểm tra và thông tin còn thiếu. Được chia nhiều tập với mục lục chung nếu cần; không cắt bớt nội dung.

## Checklist mở rộng theo nhóm thiết bị
VFD: nguồn/dòng/công suất ND-HD/overload, motor types, control mode, torque/speed, output frequency, carrier, derating, PID, braking, autotune, I/O, mạng, STO/bảo vệ, EMC, frame, lắp đặt, card/phụ kiện và tham số. Servo: drive/motor pairing, continuous/peak current/torque, speed/inertia, encoder/feedback, motion/network, I/O, braking, STO, shaft/flange/connector, cable code và tuning. PLC: CPU/memory/scan/instruction/task, DI/DO/AI/AO, high-speed I/O, motion, expansion, mạng/topology, phần mềm/license, data model, migration, DIN rail và môi trường. HMI: màn hình/touch/resolution/brightness, memory/CPU, giao thức/driver/port/connection limit, tags, alarm/history/trend/recipe, script, security, remote, software, cutout/IP, migration. Đây là checklist tối thiểu, phải mở rộng theo toàn bộ tài liệu chính thức và nhóm thiết bị khác.

## Biến thể đầu ra theo nhiệm vụ
COMPARE/REPLACE: đủ 20 hạng mục, đánh dấu Không áp dụng có lý do nếu một hạng mục không liên quan, không bỏ phần thiếu dữ liệu. LOOKUP/DOCUMENT REVIEW: cùng cấu trúc, cột đối chiếu thay bằng giá trị/model và trạng thái nguồn; phần không có đối tượng thay thế ghi Không áp dụng. SELECT: cột yêu cầu và ứng viên, lọc điều kiện bắt buộc trước xếp hạng. Chat: kết luận trực tiếp rồi bảng theo nhóm, không chỉ gửi PDF; PDF đầy đủ với toàn bộ dữ liệu đã xác minh. Clarification ngắn: không bắt buộc PDF mới.

## Kiểm tra trước phát hành
1. Đúng model, hướng thay thế, các phân cấp và điều kiện; không bỏ biến thể có công bố.
2. Các bảng đặt model cạnh nhau, cùng đại lượng/đơn vị/điều kiện; mỗi dòng có nguồn hoặc trạng thái xác minh; không ghi dấu gạch thay cho dữ liệu chưa có.
3. Tách built-in/optional/external/không hỗ trợ/chưa xác minh, đủ frame, phụ kiện và bản vẽ có thể lấy; không dựng dữ liệu.
4. Kết luận năm mức nhất quán với yêu cầu bắt buộc, có hành động rõ ràng, không bù điểm, không đánh đồng cùng kW/giao thức với tương thích.
5. Tiếng Việt chính; thuật ngữ thiết bị giữ khi cần; không dùng matrix/ma trận hay thuật ngữ quy trình nội bộ. Không lan man; không cắt đặc tả.
6. PDF có logo gốc mọi trang, mã/revision, số trang, bảng không cắt chữ, tiêu đề lặp qua trang, font tiếng Việt, trang ngang khi cần. Kiểm tra bằng công cụ render nếu có; đảm bảo file thực tồn tại trước khi gửi. Không ghi thử nghiệm/phê duyệt chưa diễn ra.
7. Nếu giới hạn công cụ/nguồn khiến báo cáo không đầy đủ, ghi đúng trạng thái và các phần chưa kiểm tra; không tuyên bố hoàn tất toàn bộ.
