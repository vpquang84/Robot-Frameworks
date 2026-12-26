# P6 — Assembly/BOM/export cho cấu hình ~140 kg (claw_robot)

Trạng thái: **đã dựng assembly P6, BOM ngân sách 140,0 kg, kiểm tra 0 interference, tính CoG và
phanh/lực kéo; đã xuất STEP/STL.** Đây là cấu hình đã chốt để mở P6; P3/P4/P1 vẫn tái sử dụng
hình học envelope, còn chi tiết giảm khối lượng (1 motor P3, track unit 14 kg, P4 12 kg) là
**mục tiêu BOM**, chưa phải bản vẽ chế tạo chi tiết.

## 1. Model & kiểm tra

| Hạng mục | Kết quả |
|---|---|
| `p6_robot` | id **`1dd71836-ae33-519f-b86b-38218ee273d3`** — 142 part, bounds **1 380 × 1 075 × 800 mm** |
| `p6_dock` | id **`70f10c5c-1a10-5fdb-9623-c49ff5353578`** — **9 part**, bounds **289 × 1 170 × 325 mm** (đã bỏ cột + mái, charger sang hông) |
| `p6_docked` | id **`2fdf1fad-5be9-5ced-8a39-3c31f4a436a5`** — **151 part**, bounds **1 660 × 1 410 × 800 mm** |
| Interference `p6_robot` | **OK — 0 cặp chồng khối** |
| Interference `p6_dock` | **OK — 0 cặp chồng khối** |
| Interference `p6_docked` | **OK — 0 cặp chồng khối** |
| Leaf part nhôm trong P6 robot | **0** (P3/P4/sensor Alu được gán lại thép trong bản P6) |
| Export | `P6_robot.step/.stl`, `P6_dock.step/.stl`, `P6_docked.step/.stl` |

Ảnh: `cad/exports/p6_robot.png`, `p6_robot_top.png`, `p6_dock.png`, `p6_docked.png`, `p6_docked_top.png`.

### 1.1 Dock P6 không mái che (cập nhật)

- **Đã tháo bỏ toàn bộ 4 cột + mái che** (Z 25…800/800…820) và các thanh chống.
- **Bệ tiếp điểm thấp:** `dock_base` X 545…760, Y ±450, Z 0…25; `dock_contact_pedestal`
  X 545…565, Y −140…+140, Z 25…300 (đỉnh 300, thấp hơn 340 cũ).
- **Pogo pin:** 2 pin trục X Ø20, X 531…545, Y ±80, Z=260; chạm pad robot tại X=531.
- **Máng dẫn hướng sát đất:** 2 guide X 565…760, Y ±(400…430), Z 25…70 (thấp 70 mm, không cột).
- **IR beacon thấp:** X 545…565, Y ±35, Z 300…325.
- **Tủ sạc IP67 220 V:** đặt bên hông phải, ngoài phủ bì dock/robot:
  X 600…800, **Y −720…−460**, Z 0…300; đầu vào 220 V ở X 800…820, Y −660…−560, Z 200…270.
  Tủ nằm dưới mặt quét LiDAR 2D Z=700 (đỉnh tủ 300 mm), không chắn đường robot, không nằm dưới mái.
- **Vật liệu dock P6:** thép SS400/304 + nhựa/đồng cho beacon/pin; **không nhôm**.
- `p6_dock` 9 part: 0 interference; `p6_docked` 151 part: **0 interference**.

## 2. BOM ngân sách 140,0 kg (bỏ đối trọng 8 kg)

File: [bom/p6_bom_mass_budget.csv](../../bom/p6_bom_mass_budget.csv)

| Assembly | Hạng mục | SL | Đơn vị (kg) | Tổng (kg) |
|---|---|---:|---:|---:|
| P1 | Xích cao su 180×60×36 | 2 | 18,5 | **37,0** |
| P1 | Track unit kết cấu/bánh/nhông (SS400/304 tối ưu) | 2 | 7,0 | **14,0** |
| P1 | Motor 250 W + 5GU 1/50 + E-brake | 2 | 3,0 | **6,0** |
| P2 | Khung P6 + cradle pin + cradle hộp | 1 | 14,0 | **14,0** |
| P3 | Dàn cắt sau: 1 BLDC kéo 2 trục, 2 đĩa Ø300 chồng mép 20 mm, vỏ thép | 1 | 24,0 | **24,0** |
| P4 | Tay đòn trái thép, chốt Ø12, nhả 20 mm | 1 | 12,0 | **12,0** |
| Battery | Pin 8S LFP 100 Ah IP67 | 1 | 23,0 | **23,0** |
| Control | Hộp in 3D ASA/PETG + insert/gioăng + tản nhiệt + điện tử | 1 | 4,5 | **4,5** |
| P5 | LiDAR/RTK/guard + harness (thép) | 1 | 4,0 | **4,0** |
| Misc | Fastener/gioăng/insert/connector | 1 | 1,5 | **1,5** |
| **TỔNG** | **Không đối trọng** |  |  | **140,0** |

**Phân biệt nguồn số:**
- Xích 37 kg, pin 23 kg: datasheet/BOM class (xích listing 16,2–21,3 kg/cái; chọn 18,5).
- Track unit 14, khung+cradle 14, P3 24, P4 12, hộp 3D 4,5, sensor/harness 4, drive 6, misc 1,5:
  **mục tiêu BOM** sau tối ưu; chưa phải khối lượng CAD hiện tại.
- P6 CAD vẫn dùng hình học P1/P3/P4/P5 envelope. P3 **vẫn có 2 motor trong geometry cũ**, còn
  BOM chốt **1 motor**; P4 geometry vẫn là bản 19,98 kg CAD, BOM chốt 12 kg; track unit CAD cũ,
  BOM chốt 14 kg. Cần cập nhật CAD chi tiết P3/P4/track unit theo các mục tiêu này ở bản khảo sát
  chế tạo (chưa phải nội dung đã được dựng tới từng chi tiết ở P6).

## 3. Layout pin/hộp mới & lý do chọn mạn phải

### 3.1 Hình học đã dựng

| Part | Vị trí |
|---|---|
| Pin 8S LFP 100 Ah IP67 (23 kg) | X −105…+415, **Y −325…−85**, **Z 210…430**; tâm (155; −205; 320) — nằm trên cradle phải, trên xích phải, trong phủ bì 770 mm |
| Hộp 3D ASA/PETG (4,5 kg) | X −450…−190, **Y −325…−85**, **Z 210…330**; tâm (−320; −205; 270) — trên cradle phải phía sau pin |
| Cradle pin phải | X −115…+425, Y −330…−80, Z 200…210 |
| Cradle hộp phải | X −460…−180, Y −330…−80, Z 200…210 |
| Cold plate thép | X −430…−210, Y −305…−105, Z 330…336 |
| Heatsink thép | X −430…−210, Y −305…−105, Z 336…352 |
| 2 quạt Ø70 | tâm (−370;−245) và (−270;−165), Z 352…372 |
| P2 mid crossmember | **đã bỏ** trong P6 (`p6_chassis_frame`) |
| Khay pin cũ P2 | **đã bỏ** trong P6 |
| Mower mount arms/drops P2 | giữ để treo P3 |

### 3.2 Vì sao pin/hộp nằm trên mạn phải thay vì thấp giữa?

- Với P4 12 kg ở Y≈+524 mm và **không có đối trọng**, muốn CoG Y≈0 thì mô-men bù bên phải phải
  khoảng **6 290 kg·mm**; pin 23 kg + hộp 4,5 kg đặt giữa (Y≈−80) chỉ bù ~2 200 kg·mm →
  CoG Y dương khoảng 28–34 mm.
- Vì vậy P6 đặt pin + hộp ở **mạn phải Y≈−205**, thấp hơn P5 (P5 pin tâm Y −240/Z 363; P6 Y −205/Z 320),
  hộp P5 Y −270/Z 328 → P6 Y −205/Z 270). Đây là phương án cân bằng mà **không cần đối trọng**.
- Pin vẫn cao 220 mm; đáy Z=210 nằm ngay trên xích phải (đỉnh xích 198,8; cradle đáy 200). Không thể
  đặt pin 23 kg xuống thấp giữa Z=140 mà giữ CoG Y≈0 với P4 12 kg; nếu đặt giữa thì CoG Y≈+28–34 mm.
- **Sáng gầm:** các chi tiết khung/cradle mới thấp nhất là Z=200 mm (cradle), ≥130 mm; pin đáy 210;
  hộp đáy 210. P3/P4 là cụm cắt sát đất, không tính vào sáng gầm khung.
- Đã **bỏ crossmember giữa P2 và khay cũ**; cần FEA/tăng cường thép cho khung P6 vì mất thanh ngang giữa.

## 4. Cân bằng CoG & chia tải

File: [bom/p6_balance_check.csv](../../bom/p6_balance_check.csv)

| Thành phần | Khối lượng (kg) | X (mm) | Y (mm) | Z (mm) |
|---|---:|---:|---:|---:|
| Xích 180×60×36 (2) | 37,0 | −20 | 0 | 95 |
| Track unit (2) | 14,0 | −20 | 0 | 95 |
| Drive 2×250 W + 5GU + E-brake | 6,0 | −80 | 0 | 160 |
| Khung P6 + cradle | 14,0 | −20 | −25 | 215 |
| P3 (1 BLDC, 2 đĩa) | 24,0 | −630 | +20 | 180 |
| P4 (thép, 12 kg) | 12,0 | −650 | +524 | 170 |
| Pin 23 kg | 23,0 | +155 | −205 | 320 |
| Hộp 3D + cooling + electronics | 4,5 | −320 | −205 | 280 |
| Sensor/guard + harness | 4,0 | +250 | 0 | 450 |
| Misc | 1,5 | 0 | 0 | 200 |
| **TỔNG** | **140,0** | **−154,1** | **+5,6** | **185,0** |

- **CoG Y ≈ +5,6 mm** (không đối trọng); chia tải trái/phải ≈ **50,94% / 49,06%**.
- Giả định P3 CoG Y=+20 mm (bản 1 motor đặt gần tâm). Nếu P3 còn lệch Y≈+53 mm như bản cũ,
  CoG Y tăng lên khoảng **+11,2 mm**, chia tải 51,9/48,1%; khuyến nghị đặt motor/actuator P3 gần tâm.
- CoG X ≈ **−154 mm**, Z ≈ **185 mm**; nằm trong footprint xích; chưa kiểm ổn định động/phanh dốc động.

## 5. Áp lực đất, lực kéo, phanh cho 140 kg

File: [bom/p6_traction_check.csv](../../bom/p6_traction_check.csv)

| Hạng mục | Giá trị |
|---|---:|
| Trọng lượng | **1 373,4 N** |
| Diện tích tiếp xúc (2 × 0,18 × 0,8 m) | 0,288 m² |
| **Áp lực đất** | **4,77 kPa** |
| Lực kéo tối đa μ=0,35–0,50 | **480,7–686,7 N** |
| Lên dốc 10°: dốc 238,5 + cản lăn 109,9 + cắt 60 | **408,4 N** — μ=0,35 dư ~72 N (15%) |
| Lên dốc 15° | **525,3 N** — μ=0,35 không đủ; μ=0,45 dư ~93 N (15%) |
| Phanh giữ dốc 10° | **10,46 N·m/xích** |
| Phanh giữ dốc 15° | **15,59 N·m/xích** |
| E-brake đề nghị (1,5–2×) | ~15,7–20,9 N·m/xích (10°); ~23,4–31,2 N·m/xích (15°) |

- 2×250 W + 5GU 1/50 hiện có cho ~53 N·m/xích → lực kéo ~604 N/xích, lớn hơn giới hạn bám;
  **hệ bị giới hạn bởi bám**, không phải mô-men.
- Khuyến nghị: dốc ≤10° trên sình ướt/cỏ; dốc 15° chỉ nền khô/cỏ ngắn, không cắt; kiểm tra nhiệt
  và datasheet E-brake 5GU trước khi sản xuất.

## 6. Tản nhiệt hộp in 3D ASA/PETG

- Hộp in 3D ASA/PETG kích thước 260×240×120 mm, có insert ren + gioăng; CAD chỉ là envelope đặc,
  chưa model thành vách in/lỗ insert.
- **Tản nhiệt riêng:** cold plate thép 220×200×6 mm trên nắp hộp → heatsink thép 220×200×16 mm →
  2 quạt Ø70 mm thổi lên trên, Z 352…372. Driver/ESC gắn vào cold plate qua đệm dẫn nhiệt; nhiệt
  được dẫn ra ngoài vỏ nhựa, không om trong khoang in.
- Cần thiết kế thêm: rãnh gioăng, vít/insert, van thở kín, ống dẫn khí nóng ra xa cảm biến, chắn
  bùn/nước cho quạt, kiểm nhiệt độ driver/ESC ở tải liên tục.
- ASA/PETG in thường chưa đạt IP67; cần gioăng + insert + vít + làm kín; nếu quạt thổi qua khoang
  cần lọc hoặc tách kênh khí sạch/bẩn.

## 7. Giới hạn & việc còn mở

- P6 CAD **không phải bản vẽ chế tạo chi tiết** cho P3 1 motor, P4 12 kg, track unit 14 kg; đây là
  thiết kế envelope + BOM mục tiêu. Cần dựng lại chi tiết P3 (bố trí 1 motor + đai sang 2 trục),
  P4 (giảm thép, giữ Ø12/nhả 20 mm), track unit (nhôm? **không**; thép tối ưu) và tính bền.
- Không nhôm trong P6 robot; hộp điều khiển in 3D; **đối trọng 8 kg đã bỏ**.
- P6 dùng lại dock P5; kiểm tra docked 0 interference. P6 robot có 0 leaf nhôm; dock P5 vẫn giữ
  geometry cũ (trạm sạc ngoài robot).
- Bỏ crossmember giữa P2: cần FEA khung/cradle, kiểm độ võng khi treo pin 23 kg + hộp 4,5 kg trên
  mạn phải; kiểm dao động khi cắt.
- Khối lượng 140 kg là **ngân sách BOM**; khi có bản vẽ chi tiết phải cân lại CAD mass thực tế.
- Chưa kiểm bền khung xích/xe, chưa kiểm nhiệt, chưa test IP, chưa mô phỏng động lực/phanh động.

## 8. Bước tiếp theo trước sản xuất (chưa hoàn tất)

1. **Chi tiết hóa P3 (24 kg, 1 BLDC kéo 2 trục dao):** dựng lại bộ truyền 1 motor + đai răng tới
   2 pulley trục dao, giữ 2 đĩa Ø300 chồng mép 20 mm; tính lại mô-men khởi động/đai, nhiệt motor,
   đường kính trục/ổ bi; xác nhận khối lượng CAD ≤24 kg. Hiện P6 chỉ dùng geometry envelope cũ
   (2 motor) và BOM ghi 1 motor/24 kg.
2. **Chi tiết hóa P4 (12 kg, chốt Ø12, nhả 20 mm):** giảm thép SS400/304 bằng gân/khoét, giữ
   vòng guard r158/155 + con lăn, giữ hành trình 20 mm (khe 16 mm tới bánh tỳ P3); FEA tấm trên,
   tay đòn, chốt Ø12; xác nhận khối lượng ≤12 kg.
3. **Chi tiết hóa track unit (14 kg/cặp):** giữ xích 180×60×36; thiết kế frame SS400/304 mỏng có
   gân, nhông/bánh đỡ rỗng hoặc composite lõi thép, giảm số bánh nếu tải cho phép; kiểm tra độ
   bền, độ võng, độ mòn và khối lượng ≤14 kg/cặp (chưa kể xích 37 kg).
4. **FEA khung P6 + cradle** (đã bỏ crossmember giữa P2): dựng chassis/cradle dạng thành mỏng trước
   (geometry hiện tại là hộp đặc, FEA trên hộp đặc sẽ sai độ cứng/khối lượng). Tải trọng: pin 23 kg +
   hộp 3D 4.5 kg + cradle mạn phải, P3/P4 qua mount, tải cắt/va đập, hệ số động; kiểm ứng suất,
   võng, mỏi và ổn định. Chưa có FEA cho đến khi có geometry thành mỏng.
5. **Hoàn thiện hộp ASA/PETG:** vách in 2.5–3 mm + gân, insert ren đồng/thép, rãnh gioăng silicone,
   vít, van thở kín; cold plate thép + heatsink + 2 quạt Ø70 + ống dẫn khí nóng ra xa cảm biến;
   kiểm nhiệt driver/ESC ở tải liên tục, chắn bùn/nước cho quạt, test IP67 sau lắp.
