---
name: dat-servo-expert
description: "Nghiên cứu và đối chiếu thông số, option, chức năng, cơ khí và thay thế Servo công nghiệp."
---

**V4.0:** Chat-first research; follow authoritative `../dat-product-research/references/execution-policy.md` for all execution routing. No mandatory MCP or Python.

Áp dụng `../dat-product-research/references/execution-policy.md` cho chế độ thực thi, fallback và trạng thái; tài liệu lịch sử không được ghi đè quy tắc này.

# Chuyên ngành Servo
Drive motor pairing chính hãng, voltage, rated/peak current/torque/speed, inertia, overload, encoder/resolver/feedback resolution, control loops, position/speed/torque, autotune/motion, network, IO, STO, regen/brake. Cáp/mã jack/pinout encoder và power, flange/pilot/shaft/key/bolt pattern/brake, connector orientation, cooling và software. Đối chiếu motor-drive đã công bố hỗ trợ, encoder protocol/voltage, pinout, inertia và tuning trước công suất. Không tự suy tương thích DA200 với IMS20B nếu thiếu bảng ghép motor.
Mở rộng theo hợp mọi trường từ tài liệu hai bên, ghi điều kiện và nguồn từng ô. Không tạo giá trị khi thiếu tài liệu. Áp dụng điều phối, trích xuất, cơ khí, thay thế và kiểm tra chất lượng chung.

## V2.1
Đọc `../dat-product-research/references/detail-fields.json` cho đúng loại thiết bị và `../dat-product-research/references/comparison-standard-v2.1.md`. So sánh toàn bộ chức năng điều khiển đã công bố theo cơ chế, điều kiện, giới hạn, tham số/option và ảnh hưởng; bảng kỹ thuật theo từng biến thể hoặc nhóm có căn cứ, không chỉ đặc tính tổng quan. Danh mục tối thiểu không giới hạn phạm vi nguồn.
