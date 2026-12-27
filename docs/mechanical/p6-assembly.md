# P6 — Assembly/BOM/export cho cấu hình ~140 kg (claw_robot)

Trạng thái: **đã dựng P3 light (1 BLDC, 2 đĩa, fixed deck), P4 light và track unit light chi tiết;
cân lại 127,67 kg, 0 interference; chưa mở khóa sản xuất (P3 fixed deck mất lift/anti-scalp; test vật lý/modal/fatigue chưa làm).**

## 1. Model & kiểm tra

| Hạng mục | Kết quả |
|---|---|
| `p6_robot` | id **`1dd71836-ae33-519f-b86b-38218ee273d3`** — **234 part**, bounds **1 382 × 1 075 × 800 mm** (khung+weld pad+gusset, hộp 3D chi tiết, P3/P4/track light; P3 tensioner + box baffles/gland) |
| `p6_dock` | id **`70f10c5c-1a10-5fdb-9623-c49ff5353578`** — **13 part**, bounds **363 × 1 170 × 325 mm** (thêm cáp 220 V drip loop + kẹp cáp ngoài khe) |
| `p6_docked` | id **`2fdf1fad-5be9-5ced-8a39-3c31f4a436a5`** — **247 part**, bounds **1 736 × 1 410 × 800 mm** |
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
- `p6_dock` 13 part: 0 interference; `p6_docked` 247 part: **0 interference**.
- **Kiểm tra 220 V / khe 75 mm:** thân tủ sạc Y −720…−460; robot tới Y −385 → khe 75 mm. Đầu vào
  220 V nằm trên mặt +X (X 800…820, Y −660…−560, Z 200…270), tức phía **ngoài xa robot**, không nằm
  trong khe 75 mm. Tuyến cáp nên đi ra mạn phải/ngoài tủ, hạ xuống tạo drip loop ngoài phủ bì
  (bán kính uốn tối thiểu ~4×OD; cáp Ø8 → ~32 mm), không nhét loop vào khe 75 mm; cần gland, kẹp
  cáp, máng che nước và kiểm thực tế trước khi cấp điện.
- **Cáp 220 V CAD (mới):** `charger_220v_cable_drip_loop` đi hoàn toàn ra ngoài phía +X (X 820…890,
  Y=−610), ngoài khe 75 mm; hạ drip loop xuống Z=140 dưới đầu vào; kẹp POM tại inlet (X 820…838)
  và kẹp vòng POM trên nhánh đứng X=850, Y=−610, Z 160…174, giá đỡ inox X 800…842, Z 156…160.
  `p6_dock` 13 part; 0 interference. Vẫn cần kiểm bán kính uốn/tác động thực tế.

### 1.2 Khung P6 thành mỏng/gân (Priority 1 đã dựng)

Thay envelope đặc `p6_chassis_frame` bằng `p6_chassis_thin` (**50 part, 12,68 kg CAD**, ≤14 kg ngân sách):

- 2 side rails RHS 55×40×1,5 mm, dài 1000 mm; 2 crossmember trước/sau RHS 30×40×1,5 mm;
  **bỏ crossmember giữa**.
- 4 mower mount arms/drops thép **rỗng thành 4 mm** (giữ P3 mount; giảm ~1,25 kg).
- Cradle pin 2 mm (X −115…+425, Y −330…−80) + **6 gân ngang 5×30 mm** gắn vào side rail phải,
  bước 100 mm; cradle hộp 2 mm (X −460…−180) + **4 gân ngang 5×30 mm**.
- **20 tấm gusset/doubler chân gân** 3,5×12×30 mm hai bên mỗi gân tại side rail phải (Y −330…−318)
  để giảm tập trung ứng suất chân gân.
- **10 weld pad 3 mm** (12×30 mm) trên thành rail 1,5 mm tại mỗi chân gân; rib/doubler bắt đầu từ
  Y=−327 thay vì −330 — đáp ứng yêu cầu tăng dày cục bộ ≥2,5–3 mm.
- Đáy cradle Z=200; gân đỉnh Z=232; đáy thấp nhất của khung mới: mower drop Z=160 (sau/xích),
  cradle Z=200 → đều ≥130 mm sáng gầm. Pin/hộp đặt đáy **Z=232**.
- CAD P6 `p6_chassis_thin` (kể cả weld pad): **12,68 kg** thép; còn ~1,32 kg ngân sách 14 kg.
- FEA 3g: xem §1.3; kết quả **đạt dưới yield nhưng SF 1,35 < 2** — cần tăng cường root.

### 1.3 FEA khung + cradle (3g, SS400)

Chi tiết: [analysis/p6_chassis_3g/report.md](../../analysis/p6_chassis_3g/report.md);
[modal/weld note](../../analysis/modal_and_weld_note.md);
study `analysis/p6_chassis_3g.json`; geometry `P6_chassis_thin_fused.step`.

- Fused weldment 20 part; SS400 E=200 GPa, ν=0,30, yield 250 MPa, ρ=7,85e-9 t/mm³.
- Fixture: mặt ngoài 2 side rail (Y=±385); tải 3g: pin 23 kg →676,89 N trên 6 gân; hộp **6,4 kg** →
  188,352 N trên 4 gân; tổng **865,242 N**; phản lực cân bằng.
- Mesh 5,5 mm: 168.972 tứ diện C3D10, 341.795 node, 1.025.385 DOF; solve 150 s.
- **Kết quả cuối (5,5 mm, tải hộp 6,4 kg):** peak von Mises **90,68 MPa** tại (217; −330; 232) —
  chân gân/doubler trên side rail phải; **SF = 2,757** (yield 250 MPa); **displacement max 0,248 mm**
  tại (122,5; −80; 232). Stress check **passes** (ratio 0,363; margin 2,0). Với tải hộp 4,5 kg cũ,
  6 mm cho 90,89 MPa / SF 2,75 và 5,5 mm cho 90,96 MPa / SF 2,748 — lệch <0,1%. Lịch sử: bản đầu
  fail 452,4 MPa / SF 0,552; gân 4 mm 185,45 / SF 1,348; gân 5 mm 156,10 / SF 1,601; thêm
  doublers + mount rỗng → 90,68 / SF 2,757.
- FEA là **tĩnh tuyến tính**; chưa gồm fatigue/impact/vibration/buckling, chưa gồm self-weight;
  fixture lý tưởng hoá; 3g chỉ là tải động tương đương. Sơ bộ: 5g tương đương ~151,6 MPa (SF 1,65),
  yield ~8,2g; mỏi mối hàn cần đánh giá notch/FAT riêng; chưa có modal/rung. Chưa chốt sản xuất
  dù đạt SF 2,75 ở 3g.

## 2. BOM/cân lại khối lượng 127,67 kg (bỏ đối trọng 8 kg; P3 light fixed deck)

File: [bom/p6_bom_mass_budget.csv](../../bom/p6_bom_mass_budget.csv)

| Assembly | Hạng mục | SL | Đơn vị (kg) | Tổng (kg) |
|---|---|---:|---:|---:|
| P1 | Xích cao su 180×60×36 | 2 | 18,5 | **37,0** |
| P1 | Track unit light: SS304/POM/thép + relief/scraper, 2×4,473 kg CAD (chưa kể xích) | 2 | 4,473 | **8,946** |
| P1 | Motor 250 W + 5GU 1/50 + E-brake | 2 | 3,0 | **6,0** |
| P2 | Khung P6 + cradle pin + cradle hộp + weld pad (CAD thực 12,68; 50 part) | 1 | 12,68 | **12,68** |
| P3 | P3 light fixed deck: 1 BLDC kéo 2 trục bằng 2 đai + 2 cụm tensioner/idler, 2 đĩa Ø300 chồng mép 20 mm (CAD 16,19 + motor 0,69) | 1 | 16,88 | **16,88** |
| P4 | Tay đòn trái light: thép, chốt Ø12, nhả 20 mm (CAD 10,37 + motor/spring 0,83) | 1 | 11,2 | **11,2** |
| Battery | Pin 8S LFP 100 Ah IP67 | 1 | 23,0 | **23,0** |
| Control | Hộp in 3D ASA/PETG + insert/gioăng + gasket stop + baffle + gland + tản nhiệt + điện tử (ước thực 6,47) | 1 | 6,47 | **6,47** |
| P5 | LiDAR/RTK/guard + harness (thép) | 1 | 4,0 | **4,0** |
| Misc | Fastener/gioăng/insert/connector | 1 | 1,5 | **1,5** |
| **TỔNG** | **Không đối trọng** |  |  | **127,67** |

**Cân lại:** tổng **127,67 kg**, dưới trần 140 kg **12,33 kg**. P3 light CAD 16,19 kg + 0,69 kg
datasheet motor = 16,88 kg; P3 đã bỏ lift/4-bar/actuator tower/anti-scalp (xem §7).

**Phân biệt nguồn số:**
- Xích 37 kg, pin 23 kg: datasheet/BOM class (xích listing 16,2–21,3 kg/cái; chọn 18,5).
- Khung+weld pad **12,68 kg** (CAD thực), hộp 3D **6,47 kg** (ước từ CAD+vật liệu), là hai số đã cân lại.
- Track unit **8,95 kg/cặp** (CAD thực), P4 **11,2 kg** (CAD 10,37 + datasheet motor/spring), khung **12,68 kg**
  (CAD thực), hộp **6,47 kg** (ước thực); P3 light **16,88 kg** (CAD 16,19 + motor 0,69); sensor/harness 4, drive 6, fasteners/threadlock 0,9, misc 0,6 (tách riêng).
- P4 dùng `p4_light_working` (CAD 10,37 kg, chốt Ø12, nhả 20 mm, 0 interference), track dùng
  `track_unit_light` (4,473 kg/unit, 17 part, 0 interference, sprocket relief 12 flutes + POM scraper). **P3 dùng `p3_light` (CAD 16,19 kg, 43 part, tensioner/idler,
  fixed deck, 1 BLDC, 2 đĩa, 2 đai, 0 self-interference)** — đã bỏ lift/4-bar/actuator tower/anti-scalp.

## 3. Layout pin/hộp mới & lý do chọn mạn phải

### 3.1 Hình học đã dựng

| Part | Vị trí |
|---|---|
| Pin 8S LFP 100 Ah IP67 (23 kg) | X −105…+415, **Y −325…−85**, **Z 232…452**; tâm (155; −205; 342) — trên gân cradle phải, trên xích phải, trong phủ bì 770 mm |
| Hộp 3D ASA/PETG (ước thực 6,47 kg) | X −450…−190, **Y −325…−85**, **Z 232…352**; tâm (−320; −205; 344) — trên gân cradle phải phía sau pin; cooling tới Z 402; gland/baffle tới Y −344 |
| Cradle pin phải | X −115…+425, Y −330…−80, Z 200…202; gân ngang 6×4×30 mm Z 202…232 |
| Cradle hộp phải | X −460…−180, Y −330…−80, Z 200…202; gân ngang 4×4×30 mm Z 202…232 |
| Cold plate thép 3 mm | X −445…−195, Y −320…−90, Z 354…357 |
| Heatsink thép: base 3 mm + 15 fins 10 mm | base X −425…−215, Y −300…−110, Z 357…360; fins Z 360…370 |
| 2 quạt Ø70 | tâm (−370;−245) và (−270;−165), Z 370…390; nắp chắn Ø90 Z 400…402 |
| P2 mid crossmember | **đã bỏ** trong P6 (`p6_chassis_frame`) |
| Khay pin cũ P2 | **đã bỏ** trong P6 |
| Mower mount arms/drops P2 | giữ để treo P3 |

### 3.2 Vì sao pin/hộp nằm trên mạn phải thay vì thấp giữa?

- Với P4 12 kg ở Y≈+524 mm và **không có đối trọng**, muốn CoG Y≈0 thì mô-men bù bên phải phải
  khoảng **6 290 kg·mm**; pin 23 kg + hộp 6,4 kg đặt giữa (Y≈−80) chỉ bù ~2 300 kg·mm →
  CoG Y dương khoảng 28–34 mm.
- Vì vậy P6 đặt pin + hộp ở **mạn phải Y≈−205**, thấp hơn P5 (P5 pin tâm Y −240/Z 363; P6 Y −205/Z 320),
  hộp P5 Y −270/Z 328 → P6 Y −205/Z 270). Đây là phương án cân bằng mà **không cần đối trọng**.
- Pin vẫn cao 220 mm; đáy Z=232 nằm trên gân cradle phải (đáy cradle 200, gân đỉnh 232). Không thể
  đặt pin 23 kg xuống thấp giữa Z=140 mà giữ CoG Y≈0 với P4 12 kg; nếu đặt giữa thì CoG Y≈+28–34 mm.
- **Sáng gầm:** cradle đáy Z=200; mower drop Z=160 (sau/xích); tất cả ≥130 mm; pin/hộp đáy 232.
  P3/P4 là cụm cắt sát đất, không tính vào sáng gầm khung.
- Đã **bỏ crossmember giữa P2 và khay cũ**; khung P6 đã thay bằng thành mỏng/gân và chạy FEA 3g
  (kết quả §1.2–1.3; đạt dưới yield nhưng còn low margin).

## 4. Cân bằng CoG & chia tải

File: [bom/p6_balance_check.csv](../../bom/p6_balance_check.csv)

| Thành phần | Khối lượng (kg) | X (mm) | Y (mm) | Z (mm) |
|---|---:|---:|---:|---:|
| Xích 180×60×36 (2) | 37,0 | −20 | 0 | 95 |
| Track unit light (2) | 8,946 | −90,5 | 0 | 81 |
| Drive 2×250 W + 5GU + E-brake | 6,0 | −80 | 0 | 160 |
| Khung P6 + weld pad + cradle (CAD thực) | 12,676 | −51,3 | −105,3 | 213,6 |
| P3 light fixed deck + tensioners (CAD+0,69) | 16,882 | −659,9 | 0 | 155,8 |
| P4 light (CAD + motor/spring 11,2 kg) | 11,2 | −649,1 | +526,8 | 189,6 |
| Pin 23 kg | 23,0 | +155 | −205 | 342 |
| Hộp 3D + cooling + electronics (ước thực) | 6,47 | −320 | −205 | 344 |
| Sensor/guard + harness | 4,0 | +250 | 0 | 450 |
| Misc | 1,5 | 0 | 0 | 200 |
| **TỔNG** | **127,67** | **−145,6** | **−11,6** | **194,7** |

- **CoG Y ≈ −11,6 mm** (không đối trọng; lệch phải); chia tải trái/phải ≈ **48,04% / 51,96%**.
- Giả định P3 CoG Y=+20 mm (bản 1 motor đặt gần tâm). Nếu P3 còn lệch Y≈+53 mm như bản cũ,
  CoG Y tăng lên khoảng **+1,5 mm** (vẫn gần tâm); khuyến nghị đặt motor/actuator P3 gần tâm.
- CoG X ≈ **−145,6 mm**, Z ≈ **194,7 mm**; nằm trong footprint xích; chưa kiểm ổn định động/phanh dốc động.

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

## 6. Hộp in 3D ASA/PETG chi tiết (Priority 3 đã dựng — xem [p6-control-box-details.md](p6-control-box-details.md))

Model `p6_control_box_detailed` ID `3fd0fc3b-6808-5a81-8495-f01370803f04` — **47 part**, 0 interference:

- **Vách in 3 mm:** đáy Z 232…235 + 4 vách X/Y tới Z 352, mở nắp; khoang trong 254×226×117 mm
  (không còn envelope đặc). Vật liệu in ASA/PETG (chỉ gán màu/label, chưa có material CAD).
- **Gioăng silicone:** khung 4 thanh trên đỉnh vách, Z 352…354, rộng 5 mm, bao quanh miệng hộp.
- **Cold plate thép 3 mm:** X −445…−195, Y −320…−90, Z 354…357, ép lên gioăng; driver/ESC
  `driver_esc_module` (Z 328…354) áp trực tiếp mặt dưới cold plate — không có nhựa in chen giữa.
- **Heatsink thép:** base 3 mm X −425…−215, Y −300…−110, Z 357…360 + **15 fins** 2×10×190 mm
  (Z 360…370); **2 quạt Ø70** Z 370…390.
- **Chắn bùn/nước cho quạt:** mỗi quạt có 3 trụ Ø6 (Z 370…400) + nắp che **Ø90** (Z 400…402),
  khí thoát hướng tâm dưới nắp; khe dọc 10 mm + annulus hướng tâm 10 mm (r35→r45), diện tích
  thoát xấp xỉ **2 200 mm²/quạt** (~57% diện tích quét quạt), tốt hơn nhiều so với bản Ø82/khe 2 mm cũ.
- **4 insert ren đồng:** Ø6.4 ngoài, trong lỗ Ø5 ở 4 boss in góc (Z 330…352); boss đã khoét lỗ
  trước khi đặt insert, không chồng khối.
- **Van thở:** thân Ø12 trên vách phải Y −325, tâm Z 300 + nắp chắn nước Ø17; hướng ra ngoài, trên
  vùng tương đối khô (Z 300 so với đáy hộp 232).
- **Gioăng/insert/van/cold plate/fan guard đã có hình học;** còn cần kiểm tra bền/vít siết, lực ép
  gioăng, IP67 thực tế, lưu lượng khí và nhiệt driver/ESC ở tải liên tục.
- **Khối lượng thực tế ước 6,47 kg** (PETG, bảo thủ; +0,07 kg cho gasket stop/baffle/gland): vỏ in PETG 1,26 kg (ASA ~1,06 kg); thép cold plate
  3 mm + heatsink base 3 mm + 15 fins 10 mm + guard =2,96 kg; silicone/brass/vent ~0,04 kg; 2 quạt
  Ø70 ~0,18 kg; driver/ESC/PC + wiring ước 2,0 kg. BOM được nâng từ 4,5 kg lên **6,4 kg**; đây là
  lý do tổng tăng so với ngân sách 4,5 kg. Cần cân mẫu in thực tế để chốt.

## 7. Giới hạn & việc còn mở

- P3 light, P4 light và track unit light đã dựng chi tiết, 0 interference; P3 light là **fixed deck**
  (bỏ lift/4-bar/actuator tower/anti-scalp) — nếu cần lift phải làm lại P3 lift, khối lượng sẽ tăng.
- Không nhôm trong P6 robot; hộp điều khiển in 3D; **đối trọng 8 kg đã bỏ**.
- P6 có dock riêng không mái (13 part); `p6_docked` 247 part, 0 interference. P6 robot 234 part, 0 leaf nhôm.
- Bỏ crossmember giữa P2: đã dựng khung thành mỏng + doublers + weld pad 3 mm và FEA 3g
  (§1.2–1.5); đạt SF 2,757 ở 3g; còn modal/rung/fatigue/impact và kiểm tra weld toe.
- Khối lượng **127,67 kg** là cân lại với P3/P4/track CAD thực nhẹ, khung/hộp thực.
- Chưa kiểm bền khung xích/xe, chưa kiểm nhiệt, chưa test IP, chưa mô phỏng động lực/phanh động.

## 8. Bước tiếp theo trước sản xuất (chưa hoàn tất)

1. **P3 light — ĐÃ LÀM (fixed deck):** `p3_light` CAD **16,03 kg** (BOM motor 0,69 → **16,72 kg**),
   35 part, 1 BLDC tại (−585;0), 2 đĩa Ø300 tại (−690;±140) lệch Z để chồng mép 20 mm, 2 đai từ
   motor pulley tới 2 spindle pulley. **Đã bỏ 4-bar lift, actuator tower, actuator, anti-scalp wheels.**
   Cần xác nhận có chấp nhận fixed deck hay không; kiểm tra bền đai/động cơ/nhiệt đang ở mức tính toán sơ bộ.
2. **P4 light — ĐÃ LÀM:** `p4_light_working/retracted` — CAD **10,37 kg** (BOM motor/spring 11,2 kg),
   chốt Ø12, nhả 20 mm, guard r158/156,5, đĩa 2,5 mm, arm 8×25 mm; 0 self-interference; cần FEA tấm
   trên/tay đòn/chốt Ø12.
3. **Track unit light — ĐÃ LÀM:** `track_unit_light` — **4,47 kg/unit → 8,94 kg/cặp** (chưa kể xích
   37 kg), 2 mm SS304 plate có khoét, sprocket thép rỗng, idler/road wheels POM + hub thép, 0 self-interference;
   cần kiểm mòn/độ bền bánh POM và tải va đập.
4. **FEA khung P6 + cradle** (đã chạy 3g trên khung thành mỏng, xem §1.3): kết quả đạt dưới yield
   (5,5 mm mesh, gân 5 mm + 20 root doublers + mount rỗng, tải hộp 6,4 kg): **90,68 MPa, SF 2,757,
   võng 0,248 mm** — đạt SF ≥2,0 tại 3g. Chưa gồm self-weight/P3/P4,
   fatigue/impact/vibration/buckling; 5g surrogate ~151,6 MPa (SF 1,65); chưa có modal. Hiện
   **chưa đủ điều kiện chốt sản xuất** dù đạt yield margin 2,75 ở 3g.
   *Hậu-weld-pad:* sau khi thêm 10 weld pad 3 mm (khung 50 part, 12,68 kg), FEA 6 mm với cùng tải
   865,242 N cho **90,43 MPa tại (223; −330; 232), SF 2,764, võng 0,243 mm** — stress check passes.
   Kết quả: `analysis/p6_chassis_3g_postpad/result.json`; chưa có finer solve hậu-pad (5,5 mm trước
   pad 90,68 MPa/SF 2,757; 5 mm crash).
5. **Hộp ASA/PETG (đã dựng chi tiết, còn kiểm):** `p6_control_box_detailed` 47 part — vách 3 mm,
   insert ren, gioăng, van thở, cold plate 3 mm + heatsink base 3 mm + 15 fins 10 mm + 2 quạt Ø70
   + nắp chắn Ø90 với khe hướng tâm 10 mm; cân thực ~6,4 kg; cần kiểm nhiệt driver/ESC, lưu lượng
   khí, lực siết/insert và test IP67 sau lắp.
