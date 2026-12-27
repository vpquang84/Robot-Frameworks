# Email gửi xưởng — yêu cầu duyệt DFM (bản nháp gửi)

**To:** [xưởng gia công / sheet-metal vendor]
**Subject:** P6 claw_robot — bản mẫu rev 2eb7554: duyệt DFM 5 DXF SS304 + 2 điểm bắt buộc phản hồi

Kính gửi xưởng,

Chúng tôi gửi gói DFM cho bản mẫu claw_robot (rev `2eb7554`). Đây là **đợt gia công mẫu** để kiểm thử
và đo đạc; **gate sản xuất vẫn CLOSED**, chưa phải đơn sản xuất hàng loạt.

Gói gồm 5 DXF SS304 (tất cả kích thước danh nghĩa, **chưa bù kerf**; xưởng tự bù theo máy/vật liệu):
- `p3_deck_top_2p5mm.dxf` — SS304 2,5 mm, 1 cái, 600×600 mm, 2 lỗ Ø40.
- `track_frame_plate_2mm.dxf` — SS304 2,0 mm, 4 cái, bao cắt 716,4×106 mm.
- `p4_guard_top_2mm.dxf` — SS304 2,0 mm, 1 cái, R158/R45; CAM có thể dùng true circle thay đa giác.
- `p4_guard_ring_blank_1p5mm.dxf` — SS304 1,5 mm, 1 cái, phôi 988,03×70 mm (uốn và hàn giáp mí).
- `p4_head_carrier_4mm.dxf` — SS304 4,0 mm, 1 cái, 180×120 mm, lỗ R12/R7.

**Hai điểm bắt buộc xưởng phản hồi trước khi cắt (xin trả lời bằng văn bản):**

1. **`track_frame_plate_2mm.dxf` — neck 0,203 mm tại ARC #30:** xưởng có cắt được an toàn với
   vật liệu SS304 2 mm / kerf thực tế không? Nếu không, xin đề xuất biên dạng thay thế (ví dụ mở
   rộng tấm/bo tròn/relief tại vùng X≈−338, Z≈24 mm) kèm bản vẽ đánh dấu; **không tự đổi geometry**
   khi chưa được duyệt.
2. **`p4_guard_ring_blank_1p5mm.dxf` — K-factor/springback:** xác nhận K-factor và chiều dài phôi
   cho uốn vòng (R trong 156,5; R ngoài 158; dày 1,5; trục trung hòa danh nghĩa R157,25 → L=988,03 mm).
   Nếu xưởng dùng K=0,33 thì L≈986,4 mm. Đề nghị **uốn thử một đoạn trước khi cắt loạt**; báo
   chiều dài phôi/độ bù springback thực tế và kết quả đo đường kính sau uốn.

**Scraper POM (không nằm trong 5 DXF):** gia công 4 mount POM 10×10×4 mm có **slot Z ±0,5 mm**
(hoặc cung cấp shim POM 0,5/1,0 mm) để lắp đặt căn khe scraper–đai thực tế **0,8–1,2 mm**
(tối thiểu 0,5 mm, không chạm đai); 2 scraper POM 14×140×7,5 mm.

Xin gửi lại: (a) DFM markup/nesting đã bù kerf; (b) xác nhận K-factor + chiều dài phôi; (c) trả lời
điểm neck 0,203 mm; (d) báo giá/thời gian/chứng chỉ SS304; (e) xác nhận làm slot POM.

**Industry benchmark / target tham khảo (`BENCHMARK_REFERENCE` / `PENDING_SHOP_CONFIRM`):** (i) SS304
2–3 mm laser fiber kerf thường 0,15–0,25 mm; cổ hẹp tối thiểu ≥1,0× độ dày (tốt nhất ≥1,5–2,0 mm) —
neck 0,203 mm dưới ngưỡng; đề xuất bo R1,5–2,0 mm hoặc cắt mở rãnh ≥2 mm, chờ xưởng xác nhận.
(ii) Uốn nguội SS304 thực tế K=0,33–0,42; đề xuất tạm K=0,33–0,38; bắt buộc uốn thử bend coupon
100 mm trên đúng cuộn tôn SS304 1,5 mm trước khi cắt loạt. (iii) Scraper POM: slot Z ±0,5 mm +
shim 0,5/1,0 mm để đạt khe thực 0,8–1,2 mm (min 0,5 mm); **cấm Loctite 243/threadlock trên POM/PA6-GF**
(ESC/nứt), dùng nyloc hoặc khóa cơ khí/ren kim loại. Đây chỉ là benchmark/đề xuất, không phải sửa CAD.

Trân trọng,
[tên/điện thoại/email người gửi]
