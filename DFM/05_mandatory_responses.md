# Phiếu phản hồi DFM bắt buộc — cần xưởng điền

Trạng thái: **CHƯA GỬI / CHƯA CÓ PHẢN HỒI XƯỞNG**. Không tự điền thay xưởng.

## (i) Track frame neck 0,203 mm (ARC #30)

- **BENCHMARK_REFERENCE:** SS304 2–3 mm laser fiber kerf **0,15–0,25 mm**; cổ hẹp tối thiểu
  **≥1,0× độ dày** (tốt nhất **≥1,5–2,0 mm**). **PENDING_SHOP_CONFIRM.**
- **Đề xuất relief/trim (chờ thiết kế duyệt):** bo cung **R1,5–2,0 mm** hoặc cắt mở rãnh **≥2 mm**
  tại vùng neck; không tự sửa geometry baseline.
- Vị trí theo DFM: layer CUT, ARC #30, local ≈ (−338,43; −52,85) mm; đây là vùng lỗ clearance
  sprocket R100,7 gần biên dưới tấm (biên local y=−53).
- Tiêu chí guideline: vùng vật liệu giữa hai đường cắt nên ≥2 mm; 0,203 mm là **dưới ngưỡng**,
  có nguy cơ cháy cạnh/gãy mảnh khi cắt.
- **Đánh giá kỹ thuật phía thiết kế:** không nên chốt 0,203 mm cho sản xuất; **đề nghị xưởng xác nhận
  cắt được hay không**, nếu không thì duyệt phương án bo relief/trim vùng (−338; −53) hoặc tăng
  biên dạng tấm. Chưa có phản hồi xưởng; chưa sửa DXF.

**Trả lời xưởng:**
- [ ] Cắt được với kerf thực tế _______ mm; điều kiện: ______________________
- [ ] Không khuyến nghị; đề xuất sửa: ______________________________________
- Người duyệt / ngày: ____________________

## (ii) K-factor / springback guard ring 1,5 mm

- **BENCHMARK_REFERENCE:** uốn nguội SS304 thực tế **K = 0,33–0,42**; đề xuất tạm **K = 0,33–0,38**
  (`PENDING_SHOP_CONFIRM`). DXF 988,03 mm (K=0,5) so với 986,4 mm (K=0,33). **Bắt buộc bend coupon
  100 mm trên đúng cuộn tôn SS304 1,5 mm trước khi cắt loạt.**
- DXF phôi hiện tại: **988,03 × 70 mm**; R trong 156,5, R ngoài 158, dày 1,5; K=0,5 (R trung hòa
  157,25). K=0,33 cho L≈986,4 mm (ngắn hơn 1,6 mm).
- Với bán kính uốn rất lớn (R/t ≈ 104), trục trung hòa thực tế thường gần giữa dày (K→0,5); tuy
  nhiên K/springback phụ thuộc máy, khuôn và vật liệu. **Bắt buộc uốn thử trước khi cắt loạt.**
- **Đánh giá kỹ thuật phía thiết kế:** đề xuất thử với phôi 988,03 mm trước; nếu đường kính sau uốn
  lệch ngoài ±0,5 mm hoặc khe hàn quá lớn/nhỏ, xưởng báo K/chiều dài hiệu chỉnh. Chưa chốt K thay
  xưởng.

**Trả lời xưởng:**
- K-factor dùng: _______ ; chiều dài phôi yêu cầu: _______ mm
- Uốn thử: đường kính trong sau uốn _______ mm; đường kính ngoài _______ mm; khe hàn _______ mm
- Kết luận: [ ] Dùng 988,03 mm  [ ] Dùng chiều dài khác: _______ mm
- Người duyệt / ngày: ____________________

## Scraper POM

- **BENCHMARK_REFERENCE:** slot Z ±0,5 mm + shim 0,5/1,0 mm → khe thực tế **0,8–1,2 mm** (min 0,5 mm;
  worst-case stack ±0,8 mm). **Cấm Loctite 243/threadlock trên POM/PA6-GF (ESC/nứt); bắt buộc nyloc
  hoặc khóa cơ khí, ren kim loại.** `PENDING_SHOP_CONFIRM`.
- [ ] Làm slot Z ±0,5 mm cho 4 mount POM 10×10×4 mm (hoặc shim 0,5/1,0 mm)
- [ ] Xác nhận vật liệu POM, số lượng: 2 scraper 14×140×7,5 + 4 mount
- Khe lắp đặt mục tiêu: **0,8–1,2 mm** (tối thiểu 0,5 mm, không chạm đai)
- Người duyệt / ngày: ____________________
