# DRAFT `compact-post-dock` — Post/Wall-Mounted Contact Dock

**Baseline CAD gốc:** `eb1f63d` (không sửa). **Draft robot kiểm tra:** `p6_robot_full_3drafts`
(364 part, 0 interference). **Trạng thái:** `DRAFT_BRANCH` — **Lô mẫu 001 HOLD; Gate sản xuất CLOSED**;
không sửa 2 điểm DFM (`ARC #30` neck 0,203 mm; guard-ring K-factor) và khe scraper baseline 0,5 mm.

**Nhãn:** geometry đầu dock/cọc mới = **`PROVISIONAL_DFM`**; mài mòn tiếp điểm, IP/chống nước,
độ lắc cọc = **`PENDING_TEST`**; cách ly điện 220 V/DC = **`UNVERIFIED_CERT`**.

## 1. Mục tiêu bao & kết quả

| Hạng mục | Dock cũ baseline | Compact post dock draft |
|---|---:|---:|
| Bounds đầu tiếp xúc X×Y×Z | 363×1.170×325 mm (cả dock) | **184×170×225 mm** (≤190×170×230) |
| Bao thể tích | 138,03×10⁶ mm³ | 7,038×10⁶ mm³ |
| Giảm thể tích bao | — | **94,9%** |
| Ray dẫn hướng sàn Y±400…430 | Có | **Không** |
| Tủ nguồn 220 V trên dock | Có | **Không** — 220→29,2 V DC đặt rời ở tủ cố định |
| Đầu vào đầu dock | 220 V AC | **29,2 V DC + signal/IR** qua 2 gland IP67 phía dưới |
| Số part | 13 | **16** |

Đầu dock: X **531…715**, Y **−85…85**, Z **215…440** mm; khối lượng CAD **4,057 kg**
(SS304 3,841; PA6 housing 0,066; brass pogo/gland 0,150; beacon chưa gán vật liệu). Dock không cộng vào P6.

## 2. Gắn cọc/tường cố định

- Bản mã sau **4 lỗ SS304 4 mm**: X711…715, Y−85…85, Z230…425; **4 lỗ M8** (xuyên trục X) tại
  Y=±62, Z=270/385 → bắt vào bản mã cột/tường cố định bằng 4 bu lông M8 + long đen/nyloc.
  Có thể thay bằng U-bolt ôm cọc nhưng CAD này dùng bản mã 4 lỗ.
- **Cột/tường cố định không nằm trong bounds đầu dock**; cần thiết kế kết cấu đỡ riêng (neo tường
  hoặc cột thép ngoài dock) và kiểm độ lắc/độ võng dưới lực cắm pogo, gió va chạm → `PENDING_TEST`.
- Đầu dock không treo lên robot và không dùng làm điểm cẩu; robot rời dock vẫn thao tác cẩu độc lập.

## 3. Tiếp điểm & cao độ — xung đột baseline

- Robot pads baseline (`charging_pad_left/right`): X530…531, Y **−110…−50** và **50…110**,
  Z **250…280** mm — thuộc `eb1f63d`, không được sửa.
- Yêu cầu đặt mặt tiếp xúc ở Z≈215–250 **không thể áp đầy vào pad Z250…280**. Đầu dock giữ tương thích:
  - **4 pogo pin Ø14**, trục X, **X531…545**, Y **−78, −58, +58, +78**, tâm **Z=265**, đỉnh Z272,
    đầu pin chạm pad tại X531; đều nằm trong pad Y±50…110/Z250…280.
  - Chiều dài 14 mm → hành trình thiết kế ≥12 mm; hành trình/lực đàn hồi/mài mòn thực chưa đo → `PENDING_TEST`.
  - Housing PA6 X545…567, Y±(45…85), **Z235…272**; đầu shell và housing kéo xuống thấp, glands dưới
    tới **Z=215** để hạn chế bùn bắn trực tiếp; **tiếp điểm hoạt động vẫn ở Z265** do pad baseline.
  - Nếu muốn tiếp điểm thấp Z220–250: phải làm draft robot mới hạ pads (ví dụ Z215–245) và bổ sung
    bảo vệ bùn cho pad; **không làm trong branch dock này**.

## 4. Mái che 15°, IR beacon, cone pins

- **Mái che mưa SS304 1,5 mm dốc 15°**: `sloped_rain_hood_15deg_SS304_with_supports`, rộng Y±85,
  X≈531,7…553,7, Z≈272,5…279,9; hai trụ đỡ Ø8 SS304 tại Y±70 hợp nhất vào part mái. Mái nằm trên đỉnh
  pogo (Z272), dưới đỉnh shell; che mưa nhưng chưa thử IP → `PENDING_TEST`.
- **IR beacon nhỏ gọn trên đỉnh:** X650…680, Y±15, Z425…440 (đỉnh 440 trong tổng cao 225);
  cần kiểm tầm nhìn/che nắng mưa → `PENDING_TEST`.
- **2 cone guide pins SS304:** trục X, đầu nhỏ X531 R4 → đáy X567 R10, dài 36 mm, tại **Y±75, Z225**
  (dưới pads), nằm trong Y±85/Z215…440.
- **Ràng buộc baseline:** robot `eb1f63d`/`p6_robot_full_3drafts` **không có chậu nhận cone** ở mặt trước;
  pad charger chỉ dày 1 mm. Cone pins một mình không tự định tâm ±30 mm Y/±15 mm Z nếu không có
  receiver phía robot. Đề xuất (draft robot riêng, chưa làm): 2 chậu/funnel miệng ≥70×40 mm giảm dần về
  cône, gắn vào khung/bumper chịu lực dọc trục; khi đó mới có thể kiểm tolerance tiếp cận.
  Hiện tự định tâm là **`PENDING_TEST` + giao diện robot còn thiếu**.

## 5. Tách 220 V & đầu nối IP67

- Không có tủ nguồn 220 V, không dây 220 V trên đầu dock. **2 gland IP67 phía dưới** tại X=670,
  Y=−25 (DC 29,2 V) và Y=+25 (signal/IR), thân đồng thau R8 Z215…230, locknut R12 Z220…226.
- Nguồn 220→29,2 V DC (8S LFP) đặt **rời trong tủ điện cố định**, có cách ly/BCM/OCP riêng; cáp DC
  và tín hiệu đi từ tủ tới 2 gland dưới bằng cáp chịu nước, strain relief ngoài đầu dock.
- **Cách ly 220 V/DC, điện trở cách điện, dòng rò, nối đất, khóa liên động khi mất cáp:** chưa có biên bản
  → **`UNVERIFIED_CERT`**; chỉ người có chuyên môn điện được nghiệm thu.
- IP67 gland/thân shell/chống nước mưa, chiều dài cáp/độ bền uốn: **`PENDING_TEST`**.

## 6. Vật liệu & ren

- Shell 2 mm SS304, bản mã sau 4 mm SS304, mái/cone/trụ SS304; housing PA6; pogo/gland đồng thau;
  beacon ABS/nhựa. **Không nhôm.**
- **Cấm threadlock (Loctite 243) trên POM/PA6-GF**; pogo/housing dùng khóa cơ khí/nyloc/ren kim loại;
  bu lông bản mã M8 dùng long đen + nyloc hoặc khóa ren kim loại, chỉ threadlock trên ren kim loại.

## 7. Giới hạn & việc còn mở

1. Baseline vẫn thiếu liên kết khung gầm ↔ track_unit_light (xem compact-dock CAD_REPORT §5);
   chưa sửa trong branch này → lực tiếp điểm/chịu tải chưa có đường truyền lực tin cậy.
2. Robot-side cone receiver chưa có → tự định tâm ±30 Y/±15 Z chưa chứng minh.
3. Cao độ active contact Z265 khác yêu cầu 215–250 do pad baseline Z250–280; cần quyết định.
4. Mài mòn pogo/tiếp điểm, lực tiếp xúc, IP/mưa, lắc cọc/tường, rung khi sạc: `PENDING_TEST`.
5. 220 V/DC isolation, ground, leakage: `UNVERIFIED_CERT`.
6. Gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**; không sửa CAD gốc.
