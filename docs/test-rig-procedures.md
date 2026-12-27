# Quy trình test rig — P3 drive/thermal/ESC và hộp ASA/PETG IP67

Trạng thái: **quy trình đã lập, CHƯA thực hiện trên mẫu**. Không có kết luận đạt nếu chưa có biên bản đo.

## A. P3 light: 1 BLDC kéo 2 đĩa — nhiệt / đai / ESC

### A1. Chuẩn bị an toàn
- Che chắn dao/đĩa; khoá gantry; đeo PPE; không đặt tay trong vùng quét.
- Gắn cảm biến dòng DC, điện áp 24 V, nhiệt độ: winding motor (thermocouple/NTC dán stator),
  vỏ ESC, hộp; tốc độ quang/encoder.
- Xả pin qua cầu chì; dùng nguồn bench 24 V có giới hạn dòng ban đầu.

### A2. Không tải (no-load)
1. Tăng dần 0→3.000 rpm; ghi dòng không tải, nhiệt, tiếng ồn, rung; kiểm tra chiều quay hai đĩa.
2. Chạy 10 phút tại 3.000 rpm; nhiệt winding không vượt datasheet; nếu >80°C dừng.
3. Kiểm tra belt thẳng hàng, không cọ guard, tension đủ; không trượt khi tăng tốc/đảo chiều nhẹ.

### A3. Có tải (tải mô phỏng/dao thử)
1. Tăng tải theo bước (25%, 50%, 75%, 100% công suất motor) bằng phanh/bàn thử an toàn;
   ghi dòng, điện áp, nhiệt winding/ESC, tốc độ, trượt đai (đo bằng đĩa quang hai trục).
2. Duy trì tải liên tục đã chọn 30–60 phút; ghi mẫu mỗi 10 s.
3. Chấp nhận tạm: dòng liên tục ≤ định mức motor/ESC; nhiệt winding/ESC ổn định dưới giới hạn
   datasheet; không trượt đai quá 2–3%; không bảo vệ quá nhiệt/quá dòng cắt.
4. Nếu không đạt: giảm bề rộng/độ sâu cắt hoặc bổ sung motor thứ hai/khay đối trọng quạt/ESC lớn hơn;
   ghi rõ trạng thái fail.

### A4. Dừng/khởi động lại
- Đo dòng khởi động, thời gian tăng tốc 2 đĩa Ø300 (quán tính), nhiệt dây/ESC sau 20 chu kỳ
  start-stop; kiểm tra phanh điện/regenerative.

## B. Hộp ASA/PETG + gioăng + quạt + cold plate — IP67

1. Cân mẫu in thực tế; ghi vật liệu/lớp in/độ ẩm; lắp gioăng silicone đúng rãnh, siết insert
   theo lực danh định (ghi torque), van thở đúng chiều.
2. Kiểm tra khô: quạt Ø70 quay, lưu lượng gió, nhiệt cold plate/ESC/driver ở tải; ghi nhiệt độ
   tại điểm nóng nhất, không vượt nhiệt độ chịu của ASA/PETG/ESC.
3. IP67: đặt hộp trong bồn nước sạch 1 m (hoặc theo tiêu chuẩn IP67 1 m/30 min) với áp suất tương
   đương; không cấp điện vào hộp trong lúc thử. Ghi thời gian/độ sâu.
4. Sau thử: lau khô bên ngoài, mở hộp, kiểm tra có nước bên trong? Kiểm tra giấy chỉ thị ẩm,
   điện trở cách điện, chức năng điện; kiểm tra vết nứt/gioăng xô lệch.
5. Chấp nhận: không có nước trong hộp, không có nước trên báo hiệu ẩm; cách điện/chức năng đạt;
   ghi nếu có nhỏ giọt thì FAIL và sửa gioăng/lực siết/van.

## C. Biên bản

Mẫu ghi: ngày, người đo, số serial, nhiệt độ/độ ẩm phòng, thiết bị đo + hiệu chuẩn, dữ liệu thô,
ảnh, kết quả pass/fail, hành động khắc phục. Lưu dưới `docs/test-records/` trước khi cấp gate.
