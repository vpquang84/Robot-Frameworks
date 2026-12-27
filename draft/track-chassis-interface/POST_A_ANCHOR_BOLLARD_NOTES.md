# Chốt hạ tầng sạc — Cọc A là phương án chuẩn (draft)

**Quyết định:** dùng **Cọc A** (`dock_post_mount_draft`, SS304 60×60×3, flange 4×M8 khớp đầu dock
184×170×225 mm / 4,057 kg, bản mã đế 10 mm 4×Ø14/M12, máng cáp hở có slot xả dưới locknut R12).
**Tường B** (`dock_wall_mount_draft`, 8,2596 kg) chỉ còn là phương án tham chiếu; bản ghép chuẩn
`p6_docked_post_a_full_drafts` không dùng Tường B. Khối lượng dock/cọc **không cộng vào P6**:
cọc A 5,9539 kg; đầu dock 4,057 kg; riêng bộ sạc ≈10,011 kg.

## Ghi chú bản vẽ neo bê tông (PROVISIONAL_DFM — UNVERIFIED_CERT)

- Bản mã đế cọc A: 4 lỗ **Ø14** tại X=712/794, Y=±64 mm; dùng **4 neo M12** (A2/SS304 hoặc bu lông
  neo mạ kẽm cường độ cao có chứng nhận) + long đen phẳng + nyloc/khóa cơ khí.
- Neo vào **móng bê tông riêng** hoặc **bê tông kết cấu đã kiểm tra**; không neo vào gạch rỗng,
  gạch không chịu kéo, sàn nổi hoặc nền đất chưa gia cố. Cần kỹ sư kết cấu xác nhận:
  - cường độ bê tông, chiều sâu chôn neo/embedment, khoảng cách mép, khoảng cách giữa các neo;
  - kiểm **pull-out, cắt, nhổ nhóm neo, nứt bê tông** theo tải thực (pogo + va chạm nhẹ), hệ số an toàn;
  - chống ăn mòn/điện hóa giữa SS304, neo mạ kẽm và bê tông; dùng bạc cách điện/phớt nếu cần.
- Tải sơ bộ đã báo cáo: mô-men chân cọc ≈45,2 N·m, độ võng đàn hồi lý thuyết ≈0,013 mm (giả thiết ngàm
  cứng, pogo 40 N + va chạm 100 N). Đây **không phải** giá trị nghiệm thu; độ võng/lắc thực tế phụ thuộc
  móng, neo, khe bulông → `PENDING_TEST`; chứng nhận kết cấu/neo → `UNVERIFIED_CERT`.

## Bollard bảo vệ tách rời (UNVERIFIED_CERT)

- Dựng **bollard bảo vệ riêng** (trụ thép mạ kẽm/SS304 hoặc bê tông) đặt trước/ngoài vùng tiếp cận của
  cọc A, **không hàn/nối cứng vào cọc A, đầu dock hoặc khung robot**. Bollard có móng/neo độc lập;
  khoảng hở đủ cho bánh xích, cáp, E-stop đôi và thao tác móc cẩu/LIFT-A.
- Bollard không được nằm trong đường lùi/đỗ của robot và không che E-stop (X≈490,Y≈±360,Z265),
  camera pad (Z600…603), LiDAR/RTK hoặc đường cáp. Không dùng bollard làm điểm cẩu.
- Kích thước, chiều cao, vị trí và tính bền va chạm của bollard chưa được thiết kế/chứng nhận trong CAD
  này → `PROVISIONAL_DFM`/`UNVERIFIED_CERT`; cần kỹ sư kết cấu và thử nghiệm thực tế.

## Cáp DC 29,2 V/tín hiệu

- Đầu dock nhận **29,2 V DC + signal/IR** qua 2 gland IP67 phía dưới X=670,Y=±25; không có 220 V trên
  cọc/đầu dock. Bộ nguồn 220→29,2 V DC đặt rời trong tủ cố định.
- Máng cáp hở cọc A X670…723,Y±45,Z175…185, có 2 slot xả, nằm dưới locknut R12 (Z220…226) ≥30 mm;
  cáp đi xuống dưới locknut rồi mới vào máng, không bẻ ngang qua locknut, không tạo vũng nước.
- Cách ly 220 V/DC, nối đất, dòng rò, IP67 và độ bền cáp → `UNVERIFIED_CERT`/`PENDING_TEST`.
