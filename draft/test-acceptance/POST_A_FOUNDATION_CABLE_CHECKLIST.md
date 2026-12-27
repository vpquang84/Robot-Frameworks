# Checklist lắp móng & cáp Cọc A — bản trống nghiệm thu

**Phạm vi:** Cọc A SS304 60×60×3 (**5,9539 kg**, chuẩn trong draft) + đầu dock 184×170×225 mm /
4,057 kg; **tách rời khỏi P6, không cộng khối lượng vào P6**. Trạng thái nền: **Lô mẫu 001 HOLD,
Gate sản xuất CLOSED**. Các ô giá trị/ký dưới đây **để trống** — chỉ điền sau khi có số đo/biên bản thật.

## 1. Xác nhận móng bê tông & neo M12 trước khi đổ

- **Hồ sơ kết cấu:** bản vẽ móng độc lập cho trụ SS304 60×60×3; **không neo vào gạch rỗng/kết cấu yếu**.
- **Verification cần có:** xác nhận kết cấu về chiều sâu neo (embedment), lực nhổ (pull-out), chống nứt bê tông.
- **Trạng thái hiện tại:** `UNVERIFIED_CERT`.

| Nội dung xác nhận | Giá trị / số hiệu biên bản | Người xác nhận | Ngày |
|---|---|---|---:|
| Bản vẽ móng độc lập, vị trí & cao độ | | | |
| Embedment / cấp bê tông / khoảng cách mép | | | |
| Pull-out / chống nứt / hệ số an toàn | | | |
| Chống ăn mòn điện hóa (SS304–neo–bê tông) | | | |

[ ] Đủ xác nhận kết cấu — chỉ tick sau khi có biên bản ký.

## 2. Bố trí bollard bảo vệ tách rời

- **Mặt bằng & an toàn:** bollard trên **móng riêng**, **không hàn/liên kết cứng** vào Cọc A, đầu dock
  hay khung robot.
- **Verification:** không che E-Stop đôi (X≈490,Y≈±360,Z265), LIFT-A1..A4, cảm biến/camera/LiDAR,
  hành lang lùi đỗ.
- **Trạng thái:** thiết kế/kích thước/bền va chạm `PROVISIONAL_DFM`/`UNVERIFIED_CERT`.

| Kiểm tra bố trí | Kết quả thật (mm/biên bản) | Người kiểm | Ngày |
|---|---|---|---:|
| Khoảng cách bollard–Cọc A/đầu dock (không liên kết cứng) | | | |
| E-Stop đôi / LIFT-A1..A4 / camera/LiDAR không bị che | | | |
| Hành lang lùi/đỗ & đường cáp | | | |

[ ] Bố trí bollard được chấp thuận — để trống chờ xác nhận.

## 3. Lắp bản mã 10 mm với 4× Ø14 (M12)

- Căn phẳng mặt đế; xỏ **4× M12** qua lỗ Ø14; siết theo khuyến cáo neo/nhà sản xuất bằng cờ-lê lực
  hiệu chuẩn; đánh dấu sơn.
- **Verification:** thước thủy/đồng hồ so đạt thẳng đứng trụ; không xê dịch khi tác dụng lực ngang thử nghiệm.
- **Trạng thái:** `PENDING_TEST` (độ thẳng đứng/lắc) / `UNVERIFIED_CERT` (neo/kết cấu).

| Hạng mục | Giá trị thật | Thiết bị / hiệu chuẩn | Người thực hiện |
|---|---|---|---|
| Mô-men siết 4× M12 | N·m | | |
| Độ thẳng đứng trụ (thước thủy/đồng hồ so) | mm/m hoặc ° | | |
| Dịch chuyển khi thử lực ngang | mm | | |
| Dấu sơn kiểm tra | Có/không | | |

[ ] Đạt lắp đặt & kiểm độ thẳng đứng — để trống chờ số đo thật.

## 4. Đi cáp DC 29,2 V qua máng hở có slot xả

- Tách riêng tủ nguồn **220 V → 29,2 V DC** khỏi thân cọc; luồn cáp qua máng hở có khe thoát nước dưới
  locknut R12; chừa bán kính uốn an toàn; **không bẻ ngang qua locknut, không tạo vũng nước**.
- **Verification:** nước đọng thoát qua slot mà không ngập đầu nối; đo cách ly & dòng rò đạt trước khi
  cấp điện vào đầu dock.
- **Trạng thái:** `PENDING_TEST` (thoát nước/uốn cáp) / `UNVERIFIED_CERT` (cách ly, nối đất, dòng rò).

| Hạng mục | Giá trị thật | Thiết bị / hiệu chuẩn | Người thực hiện |
|---|---|---|---|
| Bán kính uốn cáp DC/tín hiệu | mm | | |
| Nước thoát qua 2 slot (thể tích/thời gian/quan sát) | | | |
| Điện trở cách ly 220 V / 29,2 V DC | MΩ | | |
| Dòng rò / nối đất | mA / Ω | | |
| Xác nhận không cấp 220 V lên đầu dock | Có/không | | |

[ ] Đủ điều kiện cấp 29,2 V DC — **chỉ tick sau khi có biên bản cách ly/nối đất của người có chuyên môn**.

## 5. Ghép đầu dock 4× M8 & kiểm tra tiếp xúc

- Kiểm độ đồng phẳng/ba-via hai mặt flange (**4 mm đầu dock** vs **8 mm Cọc A**); siết **4× M8 A2 +
  vòng đệm + nyloc**; sau đó lùi robot thử chậm.
- **Verification:** pogo-pin nén đều, khe cứng **3,0 mm** không cạ, không tia lửa/sụt áp bất thường.
- **Trạng thái:** `PENDING_TEST`; điện/tia lửa/thử tải `UNVERIFIED_CERT` cho đến khi có biên bản.

| Hạng mục | Giá trị thật | Thiết bị / hiệu chuẩn | Người thực hiện |
|---|---|---|---|
| Độ đồng phẳng/ba-via flange 4 mm vs 8 mm | mm | | |
| Mô-men 4× M8 A2 + long đen + nyloc | N·m | | |
| Khe cứng funnel–housing sau ghép | mm | | |
| Nhấn pogo đều / hành trình | mm/N | | |
| Thử lùi robot chậm: lực/va chạm/khe | | | |
| Điện áp/sụt áp/tia lửa khi tiếp xúc | V / quan sát | | |

[ ] Ghép dock & tiếp xúc đạt — để trống chờ kiểm thật.

## 6. Tổng kết trạng thái

- Tất cả mục trên **chưa có số đo/biên bản thật**; không tick, không điền giá trị suy đoán.
- Mọi ký xác nhận phải do người có thẩm quyền thực hiện sau khi đo bằng thiết bị hiệu chuẩn.
- **Lô mẫu 001 vẫn HOLD; Gate sản xuất CLOSED** — chỉ trình rà soát mở HOLD khi đủ 4 bộ dữ liệu CSV
  thật (a–d) và các xác nhận kết cấu/neo/DFM/cách ly. **Không sử dụng checklist này để tự động mở HOLD.**
