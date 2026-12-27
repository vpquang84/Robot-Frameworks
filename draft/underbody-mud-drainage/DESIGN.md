# DRAFT branch `draft/underbody-mud-drainage` — P6 mud guards, drains & P3/scraper shielding

**Baseline CAD:** `eb1f63d` (frozen); **hồ sơ:** `f785ed7` / chỉ tài liệu; **không ghi đè CAD/STEP/STL**.
**Trạng thái:** `DRAFT_BRANCH`; mọi kích thước/khối lượng mới là **`PROVISIONAL_DFM`**; mọi kín nước/lưu lượng/
độ bền là **`PENDING_TEST`**; gate sản xuất **CLOSED**, lô mẫu 001 **HOLD**.
**Không đổi khe danh nghĩa scraper 0,5 mm trong CAD baseline**; hướng dẫn slot/shim revB (khe thực 0,8–1,2 mm,
min 0,5 mm, worst-case ±0,8 mm) chỉ là tài liệu chế tạo/lắp đặt. Không thay đổi 2 điểm DFM (neck 0,203 mm;
K-factor/guard ring).

## 1. Mục tiêu & hướng dòng

- Gom bùn/nước từ gầm, khung xích và vùng cắt P3 rồi dẫn **ra ngoài về phía sau/hai bên**, không đọng quanh
  **drip loop 220 V dock Z=140** (X 820…890, Y=−610) và không xả vào vùng P3 đang cắt.
- Giảm bắn bùn vào **POM scraper, idler/tensioner P3, lỗ R20 guard**, nhưng vẫn giữ **khoảng hở thao tác**
  để đo feeler gauge 3 vị trí và kiểm tra kẹt.
- Vật liệu ưu tiên tương thích ẩm: **SS304** cho tấm cứng/gutters/gá; **HDPE/PA6-GF** cho mud flap mềm;
  không nhôm; **cấm Loctite 243 trên ren/chi tiết POM**.

## 2. Các hạng mục chế tạo draft

| Mã | Hạng mục | Vị trí / hình dạng | Vật liệu | SL | KL ước tính | Nhãn |
|---|---|---|---:|---:|---:|---|
| U1 | Outer track mud flap | dọc ngoài khung xích trái/phải, X −450…450, Y≈±(386…392), Z 45…175; tai gập trên, khe hở ≥8 mm tới đai/ bánh | HDPE 3 mm, cắt/uốn nhiệt; viền SS304 1 mm + kẹp | 2 | 0,42 kg | `PROVISIONAL_DFM` |
| U2 | Inner track mud flap | phía trong khung xích, X −350…250, Y≈±(198…204), Z 70…150; không chạm POM wheel/idler | HDPE 3 mm; kẹp SS304 | 2 | 0,22 kg | `PROVISIONAL_DFM` |
| U3 | Longitudinal drain gutter | rãnh hở dưới gầm mỗi bên, X −450…+150, Y≈±250…±280, Z≈150…165; tiết diện hở ~25×10 mm, dốc 3–5° về **rear/outboard**, cửa xả sau X≈+160 | SS304 1,2 mm, gập; không nằm dưới P3 | 2 | 0,60 kg | `PROVISIONAL_DFM`; lưu lượng `PENDING_TEST` |
| U4 | Rear cross-drain / outlet lip | sau gầm, X≈+160…+190, Y −220…+220, Z≈135…150; dẫn chéo ra hai bên; **không hướng về charger/drip loop** | SS304 1,2 mm | 1 | 0,16 kg | `PROVISIONAL_DFM` |
| U5 | P3 guard side mud deflector | gắn lên cạnh ngoài belt guard P3 tại X −730…−550, Y≈±(216…222), Z 200…218; che ngang mức idler, không đậy kín lỗ R20 | SS304 1,2 mm; kẹp M4 + nylon washer | 2 | 0,34 kg | `PROVISIONAL_DFM`; không che cảm biến/tensioner |
| U6 | P3 idler access cover (removable) | nắp rời phía trên/ngoài mỗi idler, X −620…−570, Y≈±130…±80, Z 216…222; có cửa sổ/cỡ tay, kẹp wing-nut hoặc vít M4; **không chạm idler/đai/guard R20** | SS304 1,2 mm | 2 | 0,18 kg | `PROVISIONAL_DFM`; `PENDING_TEST` |
| U7 | Scraper debris deflector | tấm hắt phía trước/ngoài scraper, X −372…−362, Y −80…+80, Z 18…28; **không vào khe scraper**, không che cảm biến feeler; bắt vào side plate/gutter, **không chạm scraper POM** | SS304 1,2 mm, mép bo tròn | 2 (trái/phải) | 0,10 kg | `PROVISIONAL_DFM`; giữ baseline 0,5 / revB 0,8–1,2 |
| U8 | Scraper inspection cover / feeler port | nắp rời gần scraper, X −365…−335, Y ±(75…90), Z 12…28; bảo vệ nhưng mở được để đo khe tại 3 vị trí; **removable, không đè lên scraper** | PA6-GF/POM 3 mm + clip SS304 | 2 | 0,08 kg | `PROVISIONAL_DFM`; không threadlock POM |
| U9 | Clamps/fasteners/seals | kẹp SS304 + EPDM, M4/M5 A2; rivet nut/clamp; không dùng threadlock trên POM | SS304/A2, EPDM | 1 set | 0,20 kg | `PROVISIONAL_DFM` |
| **Tổng** |  |  |  |  | **2,30 kg** | **PROVISIONAL_DFM** |

Ghi chú: khối lượng 2,30 kg nằm trong phần dư **12,33 kg**; nếu kết hợp cả 3 branch phải cộng dồn và cân lại
(xem `draft/README.md`). Chưa chốt BOM as-built.

## 3. Mô tả lắp ghép & dòng chảy

1. **U1/U2** kẹp vào side rail/cạnh khung xích bằng kẹp SS304 + EPDM, có khe hở ≥8 mm tới đai/bánh; mép dưới
   cách mặt đất ≥45 mm, không che cảm biến hoặc điểm đo. Mud flap mềm HDPE uốn theo địa hình, không tạo túi đọng.
2. **U3** chạy dọc dưới gầm, đặt **thấp hơn** vùng bụng nhưng **cao hơn** mặt đất, dốc 3–5° ra sau; cửa xả
   U4 đưa nước/bùn chéo ra hai bên **sau robot (X≈+170)** — xa dock 220 V và **không xả về drip loop Y=−610, Z=140**.
   Không đặt cửa xả dưới hộp điều khiển, dưới heatsink/fan hoặc dưới P3.
3. **U5** lắp ngoài cạnh guard P3 để hắt bùn/cỏ khỏi idler/tensioner; **U6** là nắp rời có thể tháo bằng tay
   để đo/kiểm tra. U5/U6 không bịt lỗ R20, không chạm bánh idler POM R18 hay đai; khoảng hở thao tác ≥20 mm.
4. **U7** hắt dòng bùn đi trước khi tới khe scraper; đặt **ngoài** khoảng X −365…−335/Z 12…20; không làm thay đổi
   khe danh nghĩa CAD 0,5 mm. **U8** chỉ là nắp bảo vệ/tháo rời, có cửa cho feeler gauge tại 3 vị trí trái/giữa/phải;
   không được đè lên lưỡi scraper hay belt.
5. Kiểm tra dòng bằng cách tưới bùn/nước màu ở gầm, chạy tĩnh và chạy thử track; ghi hướng xả, vị trí đọng,
   vùng xả gần dock (X 800…900,Y −650…−570,Z 120…160) — kết quả `PENDING_TEST`.

## 4. Quy tắc vật liệu & fastener

- SS304 cho U3/U4/U5/U6/U7, HDPE/PA6-GF cho flap/nắp mềm; không nhôm; EPDM gasket; vít A2-70.
- **KHÔNG Loctite/threadlock trên POM/PA6-GF** (U8, kẹp POM); dùng nyloc, bu lông, clip hoặc ren kim loại.
  Loctite 243 chỉ dùng trên ren kim loại và ghi trong BOM fastener riêng.
- Fasteners/threadlock dùng allowance hiện tại 0,9 kg; misc seals/inserts/consumables tách 0,6 kg; nếu vượt phải
  cập nhật BOM (không tự sửa CAD baseline).
- Tất cả kích thước U1–U9 là **`PROVISIONAL_DFM`**; lưu lượng thoát, độ bền bùn, mài mòn, IP/dẫn nước là
  **`PENDING_TEST`**; không dùng làm chứng nhận.

## 5. Vùng kiểm tra va chạm / clearance (track_unit_light & P3_light)

| Kiểm tra | Đối tượng / toạ độ baseline | Yêu cầu | Trạng thái |
|---|---|---|---:|
| U1/U2 vs track_unit_light | track 180×60×36, tâm Y±295, Y ±(205…385), X −519…497; bánh POM, idler R65, sprocket R87,4, scraper blade X −358,5…−344,5,Y±70,Z12,5…20 | flap ngoài/in chỉ ở ngoài đường bao đai/bánh; hở ≥8 mm; không chạm sprocket/idler/POM; không che scraper | `PENDING_TEST` |
| U3/U4 vs gầm | chassis Z200–240; P3 hangers X −540…−537,Y250…300,Z140…200; ground Z0; track unit Z≤198,8 | gutters không đè lên crossmember/side rail; không nằm dưới P3 belt; cửa xả ≥60 mm trên mặt đất | `PENDING_TEST` |
| U5/U6 vs P3 guard/idlers | guard X −730…−550,Y±215,Z216…218; lỗ R20 tại (−594,3;±102,4); idler POM R18, stud/arm, slot M5 ±3 mm | không bịt lỗ R20; không chạm idler/stud/đai/arm; tháo nắp không cần tháo guard; hở thao tác ≥20 mm | `PENDING_TEST` |
| U5/U6 vs P3 belts | belt trái Z202…208, phải Z209…215; mặt ngoài R36; motor/spindle pulleys | deflector/nắp phải ngoài đường bao đai ≥10 mm; không cản belt | `PENDING_TEST` |
| U7/U8 vs scraper revB | baseline blade X −358,5…−344,5,Y±70,Z12,5…20; khe CAD 0,5 mm; revB thực 0,8–1,2 mm; belt inner Z12 | **không đổi khe CAD 0,5**; không nằm trong vùng scraper–belt; tháo nắp được; feeler gauge 3 vị trí đo được | `PENDING_TEST` |
| U3/U4 vs dock 220 V | dock drip loop X 820…890,Y=−610,Z=140; charger X600…800,Y−720…−460,Z0…300; dock guide X565…760,Y±400…430 | cửa xả hướng ra sau/hai bên, **không xả về Y≈−610, X≈820…890**; không va dock khi docked | `PENDING_TEST` |
| U1/U2 vs dock/pogo/guide | P6_docked: dock 13 part, guide chute Y±(400…430),Z25…70; pedestal X545…565,Y±140,Z25…300 | flap không chạm guide/pogo; khi docked không kẹp dây/cáp 220 V | `PENDING_TEST` |
| U1–U8 vs E-stop/lifting (branch khác) | E-stop X≈480,Y±360,Z265; lift pad X±430,Y±360,Z240 | nếu kết hợp branch: flap/gutter không che E-stop/guard/chốt cẩu | `PENDING_TEST` |
| U1–U8 vs battery branch (nếu kết hợp) | battery/tray X −105…415,Y −325…−85,Z232…455 | gutter/flap không đè lên battery cradle, weld pad 1…6 hoặc tray khóa | `PENDING_TEST` |

## 6. Liên kết trực tiếp bài test (d) — bùn/mòn

- Dùng `test-records/TRACK_MUD_WEAR_record_template.csv` (nhóm **d**); bổ sung ghi chú U1–U8 vào `post_test_condition`:
  - Khe scraper 3 vị trí: **trái/giữa/phải** ghi trong `scraper_gap_*_mm`; tiêu chí lắp **0,8–1,2 mm**, tuyệt đối
    không chạm, min 0,5 mm; so sánh baseline CAD 0,5 mm và revB; **không suy diễn rằng CAD đã đổi**.
  - `sprocket_relief_condition`: 12 rãnh relief còn nguyên, không mẻ/bít bùn.
  - `idler_wear_mm` / `road_wheel_wear_mm`: POM wheel/idler; `scraper_gap` sau test; `stall_or_jam`.
  - Thêm ghi chú hướng xả U3/U4, có đọng nước không, có chạm/che khuất feeler gauge không, nắp U6/U8 có mở
    được bằng tay không; kiểm tra dock drip loop không bị nước/bùn xả vào.
- Tiêu chí rút khỏi HOLD cho branch này: test (d) đạt + ảnh/đo lưu lượng/xả nước + xác nhận clearance track/P3/scraper
  + xưởng DFM; trước đó branch chỉ là `DRAFT_BRANCH` / `PROVISIONAL_DFM` / `PENDING_TEST`.
