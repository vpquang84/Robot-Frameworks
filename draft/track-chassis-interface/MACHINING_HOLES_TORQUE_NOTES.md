# Inner U cradle — ghi chú khoan, backing & mô-men siết tham chiếu

**Trạng thái:** `PROVISIONAL_DFM` — `PENDING_TEST` (pull-out/torque/rung/kẹt bùn) —
`UNVERIFIED_CERT` (kết cấu/neo/cách ly điện). Không tự đóng HOLD/CLOSED. Chỉ dùng SS304/A2;
**cấm threadlock trên POM/PA6-GF** (các chi tiết kẹt bùn/nẹp nhựa nếu có dùng khóa cơ khí).

## 1. Danh sách lỗ & vị trí

| Cụm | Vị trí (mm) | Lỗ | Vật tư / liên kết |
|---|---|---|---|
| Pad M8 trên mặt trong frame plate (2 pad/track tại X=0 & +250) | X=xc±10, Z=119, trục Y; pad SS304 X±20, Y±(220,5…226,5), Z108…134 | **Ø9,0 mm**, 2 lỗ/pad → **8 lỗ** tổng | M8 A2 xuyên pad + frame2 mm; **weld-nut M8** mặt ngoài frame Y±(228,5…234,5), 8 cái; khu vực vật liệu đặc Z108…130; không khoan window Z56…108. |
| Top arm + adapter riser → side rail bottom | X=xc, Y=±346 và ±362, trục Z; top arm Z189…194, adapter Z193,5…200; side rail bottom Z200 | **Ø9,0 mm** qua top arm + adapter, 2 lỗ/trạm → **8 lỗ** | M8 A2 xuyên adapter/top arm + vách đáy RHS1,5 mm (khoan Ø9) + **common backing bar SS304 4 mm** Y±342…366, Z201,5…205,5, 2 thanh dài X−30…280; **8× nyloc M8** phía trên thanh (Z205,5…211,5). |
| Common backing bar | X−30…280, Y±342…366, Z201,5…205,5 | **8× Ø9** khớp X=0/250, Y=±346/362 | SS304 4 mm; đặt trong hộp side rail, áp mặt dưới trong; không hàn; khoan lỗ trên backing bar trước khi lắp. |
| Cọc A base anchor (không cộng P6) | X=712/794, Y=±64, trục Z | **4× Ø14** | Neo M12 vào móng bê tông riêng; xem `POST_A_ANCHOR_BOLLARD_NOTES.md`; `UNVERIFIED_CERT`. |

## 2. Thứ tự lắp & kiểm tra

1. Khoan/dùi lỗ pad Ø9, frame plate Ø9, vách đáy side rail Ø9, backing bar Ø9 bằng dưỡng;
   làm sạch bavia, kiểm vị trí so khe belt/U2/U3/U4.
2. Lắp weld-nut M8 vào mặt ngoài frame plate (đúng vùng vật liệu đặc Z108…130; không đè window).
3. Đặt cradle U (một chiếc cho mỗi bên) sao cho pad áp mặt trong frame, top arm nằm trên belt và
   adapter áp mặt dưới side rail; luồn common backing bar vào hộp side rail qua đầu hở X.
4. Xiết tạm 4× M8 frame pad + 4× M8 side rail mỗi bên theo thứ tự chéo (đối xứng); kiểm lại khe:
   - khe 1,2 mm Z198,8…200 không bị bóp chèn belt;
   - khe U2 ≥ **5 mm** (thiết kế 5 mm; dùng thước lá/cảm biến khe);
   - top arm–belt ≥ **8,5 mm** tại X=−30 và lớn hơn về +X;
   - 10 weld pad ≥ **8 mm**;
   - không cấn U3/U4, scraper revB, E-stop, LIFT, receiver.
5. Xiết cuối lực theo lực kế; đánh dấu kiểm tra; sau 50–100 giờ chạy thử kiểm lại lực/độ mở khe.

## 3. Mô-men siết tham chiếu (chỉ để lập quy trình — chưa phải nghiệm thu)

- **M8 A2 (SS304/A2-70 hoặc A2-80):** vùng tham chiếu khô **≈18–25 N·m** tùy mác/cấp và bôi trơn;
  khuyến nghị nhà cung cấp/chuyên gia cơ khí chốt giá trị theo bảng torque chính thức.
- **M12 neo bê tông:** vùng tham chiếu **≈60–100 N·m** tùy loại neo/mác bê tông; phải theo khuyến cáo
  nhà sản xuất neo và kỹ sư kết cấu; **không tự áp dụng** nếu chưa có chứng nhận.
- Bulông inox dễ galled: dùng bôi trơn/anti-seize tương thích thực phẩm/môi trường nếu quy trình duyệt;
  không dùng threadlock trên POM/PA6-GF; nyloc thay lại sau 3–5 lần tháo.
- **CẢNH BÁO:** các giá trị trên là tham chiếu để lập SOP, không phải bằng chứng đạt. Cần
  torque wrench hiệu chuẩn, thử pull-out mẫu, kiểm rung/kẹt bùn → `PENDING_TEST`.
