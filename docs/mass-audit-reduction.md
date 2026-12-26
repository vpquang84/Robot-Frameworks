# Rà soát khối lượng từng part & phương án giảm về 70–80 kg

Trạng thái: **audit hoàn tất; mục tiêu 70–80 kg KHÔNG đạt được nếu giữ nguyên
xích 180×60×36 + pin 8S LFP 100 Ah IP67 + cụm cắt P3/P4 hiện tại.** Cần chốt 3 trade-off
bắt buộc trước P6. Bỏ đối trọng 8 kg theo yêu cầu.

## 1. Kết quả audit BOM/CAD

- Bảng từng part CAD: [bom/cad_part_masses_p5.csv](../bom/cad_part_masses_p5.csv) — **141 leaf part**;
  **104 part có vật liệu** (tổng CAD material 73,5 kg), **37 part chưa gán vật liệu** (P1/P2/battery/
  electronics/antenna/pad…). Tổng CAD 73,5 kg **không phải** khối lượng BOM.
- Bảng đối chiếu CAD ↔ datasheet/BOM: [bom/mass_audit_key_items.csv](../bom/mass_audit_key_items.csv).
- Bảng mục tiêu giảm: [bom/mass_reduction_targets.csv](../bom/mass_reduction_targets.csv).
- Script tái lập: `cad/checks/export_mass_audit.py`; `cad/checks/balance_calc.py`.

### 1.1 Các phần CAD đang gán tạm so với datasheet/BOM

| Hạng mục | Khối lượng CAD | Khối lượng dùng (datasheet/BOM) | Ghi chú |
|---|---:|---:|---|
| Motor BLDC 86 mm #1 (P3 trái) | 2,212 kg (vỏ thép rỗng) | **2,9 kg** | Datasheet/listing 86 mm 400 W |
| Motor BLDC 86 mm #2 (P3 phải) | 2,212 kg | **2,9 kg** |  |
| Motor BLDC 86 mm #3 (P4) | 2,212 kg | **2,9 kg** |  |
| Xi lanh điện P3 | 1,951 kg (vỏ thép) | **1,2 kg** | Chọn 24 V 1000 N, 120 mm, IP65 |
| Lò xo xoắn P4 | 0,0089 kg (5 vòng rất nhỏ) | **0,15 kg** | Chưa chọn lò xo thực |
| Pin 8S LFP 100 Ah IP67 | 0 (không gán vật liệu) | **23,0 kg** | Pack 23 kg class |
| Hộp điều khiển IP67 + driver/PC | 0 | **8,0 kg** | Vỏ nhôm rỗng ~3 kg + nội dung ~5 kg |
| Xích 180×60×36 (2) | track belt CAD không gán vật liệu | **37,0 kg** (2×18,5) | Listing 16,2–21,3 kg/cái |
| Track unit khác xích (2) | CAD solid, không dùng làm khối lượng | **28,2 kg** | Ước tính kỹ thuật |
| Motor di chuyển + 5GU + phanh (2) | không mô hình | **8,0 kg** | Ước tính; cần datasheet |
| Khung gầm + khay cũ + skid + fastener | không gán vật liệu | **27,0 kg** | Ước tính |
| P3 deck top plate | 8,393 kg (304) | 8,393 kg | Ứng viên nhôm/giảm dày |
| P3 belt guard | 3,044 kg (304) | 3,044 kg | Ứng viên nhôm |
| P3 actuator tower (plate+post+bridge) | 4,611 kg (304) | 4,611 kg | Ứng viên nhôm |
| P3 cutting discs (2) | 5,488 kg (thép 5 mm) | 5,488 kg | Giảm 3 mm tiết kiệm ~2,2 kg |
| P4 trunk guard top plate | 5,715 kg (304) | 5,715 kg | Ứng viên nhôm/giảm kích thước |
| P4 arm | 2,666 kg | 2,666 kg | Ứng viên nhôm |
| P5 sensor/guard | CAD nhôm một phần | **6,0 kg** ước tính | LiDAR/RTK/guard |

### 1.2 Kiểm tra tính trùng

- **P5 robot chứa P3 và P4 đúng một lần** (cây part: `/p3_rear_deck/...`, `/p4_left_arm/...`);
  bảng balance không cộng thêm P3/P4 lần nào nữa. P3/P4 đã bao gồm bracket/adapter/tower của chúng.
- **Motor:** P1 chỉ có track unit, **không** chứa motor di chuyển trong CAD; motor di chuyển là dòng
  BOM riêng (8 kg). P3 có 2 motor cắt, P4 có 1 motor; balance thay đúng 3 motor CAD bằng 3×2,9 kg,
  không cộng thêm motor nào khác.
- **Pin/hộp điều khiển:** bản P5 không chứa pin cũ `p1p2_robot/battery_module` hay `sensor_mast` cũ;
  pin mới/điện tử mới chỉ là một hàng BOM mỗi thứ. **Không double-count pin.**
- **Khay:** P2 `chassis_frame` vẫn chứa khay pin cũ (nằm trong 27 kg khung); khay phải mới là 3,4 kg
  riêng. Không sửa P2; khay mới nằm trên khay cũ.
- **Bracket P3/P4:** adapter P3, tower P3, top plate P4, tay đòn P4 đã nằm trong P3/P4; không cộng
  thêm vào dòng khung.
- **Kết luận:** không phát hiện double-count trong bảng balance; điểm cần chốt là **số motor cắt
  hiện là 3 (P3×2 + P4×1), không phải 2 motor như yêu cầu ban đầu.**

## 2. Phương án giảm khối lượng

### 2.1 Xích / track

- Giữ xích 180×60×36: chỉ riêng 2 xích đã **32,4–42,6 kg** (budget 37 kg). Không thể đạt 70–80 kg.
- **T1 — bắt buộc:** chuyển sang lớp xích nhỏ/nhẹ hơn (ví dụ 150 mm hoặc 120 mm class; cần datasheet)
  và làm track unit nhẹ: track frame nhôm 6061 6 mm có khoét, nhông/idler/bánh đỡ bản mỏng hoặc
  composite có lõi thép, giảm số bánh đỡ nếu tải cho phép. Mục tiêu **≤20 kg cho cả cặp track
  hoàn chỉnh** (xích + frame + bánh + nhông), thay vì 65,2 kg.
- Nếu chọn xích 150 mm, áp lực đất ở 80 kg ≈ 3,3 kPa (ổn); xích 120 mm ≈ 4,1 kPa (sát ngưỡng);
  nên chọn ≥150 mm nếu mục tiêu 80 kg.

### 2.2 P3 — dàn cắt sau (hiện 38,33 kg)

- **3→2 motor cắt tổng:** P3 dùng **1 motor** kéo đai sang cả 2 trục dao; giảm 1 motor 2,9 kg +
  pulley/đai ~0,2 kg.
- Đổi deck top plate, skirt, lip, belt guard, tower/plate từ 304 sang **nhôm 6061-T6** (giữ dải mòn/
  ốc 304): P3 đang có **20,7 kg inox**; nhôm cùng kích thước ≈ 7 kg → tiết kiệm ~13 kg (kể cả
  các chi tiết khác).
- Giảm đĩa 5 mm → **3 mm**: 2×2,744 → ~2×1,65 kg, tiết kiệm **2,2 kg**; kiểm tra mòn/ứng suất.
- Belt guard 3,04 → ~1,0 kg; tower/plate nhẹ hơn; mục tiêu **P3 ≤14 kg** (stretch), thực tế 14–16 kg.

### 2.3 P4 — tay đòn gốc trái (hiện 20,85 kg)

- Đổi guard top plate 5,715 kg, guard ring 1,638 kg, head carrier 1,665 kg, motor mount 0,474 kg,
  pivot top plate 0,34 kg sang **nhôm 6061**; arm 2,666 → nhôm ~0,9 kg; giữ ốc/chốt thép.
- Đĩa 5 → **3 mm** tiết kiệm ~0,9 kg; giảm kích thước/độ dày guard; mục tiêu **P4 ≤6 kg** (stretch),
  thực tế 6–8 kg.
- Có thể bỏ P4 (một mower) để giảm mạnh hơn nhưng mất yêu cầu cắt gốc trái.

### 2.4 Khung & khay

- Hiện khung 27 kg + khay mới 3,4 kg =30,4 kg. Dùng khung **nhôm 6061-T6** hoặc thép tấm 3 mm có
  khoét; bỏ khay pin cũ, tích hợp khay phải thấp; skid nhôm 3 mm; mục tiêu **11–12 kg**.
- Giữ P3/P4 bracket gắn trên khung; không thêm khung phụ.

### 2.5 Pin — thấp, trong khung, không nhô cao

- Hiện pin 23 kg, 520×240×220 mm, Z 253…473, tâm (235; −240; 363) → **cao và nhô lên**.
- **T2 — bắt buộc:** không thể giữ 8S LFP 100 Ah 23 kg cho mục tiêu 70–80 kg. Chọn pack nhẹ hơn
  (khoảng **14 kg stretch**): 8S NMC/higher-energy hoặc LFP dung lượng thấp hơn (~70 Ah ≈16–17 kg);
  chấp nhận **giảm thời gian chạy dưới 2 h** hoặc chuyển hóa học.
- Bố trí mới: pack ~350×230×170 mm, **tâm Y ≈ −100 mm, Z ≈ 200 mm** (đáy ~115, đỉnh ~285), nằm
  trong khung/giữa 2 xích, không nhô cao; hộp điều khiển thấp phải.
- Nếu vẫn dùng 23 kg, tổng tăng 9 kg và nhiều khả năng >90 kg.

### 2.6 Điện / harness / cảm biến

- Hộp điều khiển IP67 8 → **4 kg** (vỏ nhôm mỏng hơn, tích hợp driver + máy tính, bớt connector).
- Harness 3 → **1,5 kg** (đi dây ngắn, CAN, connector tích hợp).
- P5 sensor/guard 6 → **2,5 kg** (LiDAR/RTK nhẹ, guard mỏng, bỏ tấm chắn trước dày; kiểm tra che khuất).
- Motor di chuyển/5GU/phanh 8 → **5 kg** (chọn motor 250 W nhẹ hơn/phanh tích hợp; cần datasheet).

## 3. Ngân sách 80 kg (stretch) & các trade-off bắt buộc

Bảng mục tiêu trong `bom/mass_reduction_targets.csv`:

| Hệ | Hiện tại (kg) | Mục tiêu 80 kg (kg) | Cắt (kg) | Hành động |
|---|---:|---:|---:|---|
| Xích + track unit | 65,2 | **20,0** | 45,2 | **T1** — đổi lớp xích nhẹ + track nhôm |
| Motor/5GU/phanh | 8,0 | 5,0 | 3,0 | lựa chọn nhẹ |
| Khung + khay | 30,4 | 11,0 | 19,4 | nhôm/thép tối ưu, bỏ khay cũ |
| P3 | 38,329 | 14,0 | 24,329 | **T3** — 1 motor, nhôm, đĩa 3 mm |
| P4 | 20,845 | 6,0 | 14,845 | **T3** — nhôm, mỏng, nhẹ |
| Pin | 23,0 | 14,0 | 9,0 | **T2** — pin nhẹ hơn, thấp/trong khung |
| Hộp điều khiển + điện tử | 8,0 | 4,0 | 4,0 | tích hợp |
| P5 sensor/guard | 6,0 | 2,5 | 3,5 | nhẹ |
| Harness | 3,0 | 1,5 | 1,5 | ngắn/tích hợp |
| Fastener/misc | 0 | 2,0 | −2,0 | allowance |
| **TỔNG (không đối trọng)** | **202,77** | **80,0** | **122,77** | chỉ đạt nếu T1+T2+T3 |

### 3 trade-off bắt buộc

1. **T1 — Xích/undercarriage:** phải rời xích 180×60×36 (hoặc chấp nhận >110 kg). Mục tiêu cả cặp
   track hoàn chỉnh ≤20 kg; chọn xích 150 mm class hoặc nhỏ hơn, track frame nhôm, bánh nhẹ.
2. **T2 — Pin:** phải rời pack 8S LFP 100 Ah 23 kg. Chọn pack nhẹ hơn ~14 kg (NMC/higher-energy
   hoặc LFP dung lượng thấp hơn) đặt thấp/trong khung; **chấp nhận thời gian chạy <2 h** hoặc
   thay đổi hóa học. Nếu giữ 23 kg, tổng không thể về 80 kg.
3. **T3 — Cụm cắt:** phải giảm từ **3 BLDC** (P3×2 + P4×1) xuống **2 BLDC tổng** (P3 1 motor kéo
   2 trục dao) và dùng nhôm/đĩa mỏng để P3 ≤14 kg, P4 ≤6 kg; nếu giữ P3/P4 hiện tại (59,2 kg)
   thì tổng tối thiểu >110 kg.

**Kiểm tra mục tiêu:**

- Giữ 180×60×36 + pin 23 kg: tối thiểu (xích+track 42,4 + pin 23 + các phần đã cắt mạnh còn lại ~46)
  ≈ **111 kg** → không thể ≤80.
- Chỉ T1+T2, giữ P3/P4 nặng: 20 + 14 + 59,2 + khung 11 + drive 5 + điện tử 4 + sensor 2,5 +
  harness 1,5 + misc 2 ≈ **119 kg** → không thể ≤80.
- Đủ T1+T2+T3: ngân sách trên = **80,0 kg** (stretch). **70 kg không khả thi** nếu vẫn giữ P4/
  hai đầu cắt; muốn 70 kg phải bỏ P4 hoặc giảm thêm đầu cắt/pin.

## 4. Cân bằng sau khi bỏ đối trọng 8 kg (kịch bản 80 kg stretch)

Đặt pin thấp/trong khung ở tâm Y ≈ −100 mm; hộp điều khiển phải Y ≈ −300 mm; P4 nhẹ 6 kg ở Y ≈ +520;
P3 đặt đối xứng Y ≈ 0.

| Khối | Khối lượng | Y (mm) |
|---|---:|---:|
| Track + track unit | 20,0 | 0 |
| Drive | 5,0 | 0 |
| Khung + khay | 11,0 | 0 |
| P3 (1 motor, nhôm) | 14,0 | 0 |
| P4 (nhẹ) | 6,0 | +520 |
| Pin (thấp/trong khung) | 14,0 | −100 |
| Hộp điều khiển phải | 4,0 | −300 |
| P5 sensor/guard | 2,5 | 0 |
| Harness | 1,5 | 0 |
| Misc | 2,0 | 0 |
| **TỔNG** | **80,0 kg** | **+6,5 mm** |

- **CoG Y ≈ +6,5 mm** (không đối trọng); chia tải trái/phải ≈ **51,1% / 48,9%**.
  Nếu P3 còn lệch Y +30 mm do motor/actuator đặt lệch, CoG Y ≈ +11,8 mm → chia 52,0/48,0%;
  nên đặt P3/motor đối xứng.
- CoG X ≈ **−151 mm** (lệch sau do P3/P4); CoG Z ≈ **177 mm**; nằm trong footprint xích.
- Nếu giữ P3+P4 nặng (38,33 + 20,85) nhưng chỉ đổi pin sang Y=−100 và bỏ đối trọng, CoG Y sẽ
  ≈ **+87 mm** — không thể gọi là cân bằng. **T3 là bắt buộc để cân bằng, không chỉ để giảm kg.**

## 5. Phanh & lực kéo trên nền sình nhẹ (80 kg, không đối trọng)

Tính tĩnh, chưa có mô phỏng động lực:

- Khối lượng 80 kg → trọng lượng **784,8 N**.
- Với track 150 mm × tiếp xúc 0,8 m: diện tích 2×0,15×0,8 = **0,24 m²** → áp lực **3,27 kPa**;
  nếu track 120 mm → **4,09 kPa**; nếu vẫn 180 mm → 2,72 kPa (nhưng không đạt 80 kg vì xích nặng).
  Ở đất sình lún 3–5 cm, 150 mm là lựa chọn hợp lý; 120 mm sát ngưỡng.
- Hệ số bám ướt/sình nhẹ μ = **0,35–0,50** → lực kéo tối đa **275–392 N**.
- Lên dốc 10°: thành phần dốc 136 N + cản lăn ~63 N + lực cắt ước 60 N = **259 N**.
  - μ=0,35: dư 16 N (6%) — **sát giới hạn, nên giới hạn ≤8° trên sình ướt**.
  - μ=0,45: dư 133 N — ổn.
- Lên dốc 15°: 203 + 63 + 60 = **326 N** → μ=0,35 không đủ; μ=0,45 vừa đủ. Chỉ nên đi dốc 15°
  trên nền khô/cỏ ngắn, không cắt cỏ.
- **Phanh giữ dốc** (E-brake): dốc 10° cần lực mỗi xích ≈ 68 N → mô-men nhông ≈ **5,96 N·m/xích**;
  dốc 15° → ≈101 N/xích → **8,8 N·m/xích**. E-brake phải ≥1,5–2× các giá trị này; cần datasheet
  phanh 5GU và kiểm nhiệt.
- Mô-men motor/5GU 1/50 hiện có (2×250 W, 36 rpm) cho ~53 N·m/xích → lực kéo ~604 N/xích, lớn hơn
  giới hạn bám; hệ thống **bị giới hạn bởi bám, không phải mô-men** khi còn 2×250 W. Nếu giảm
  motor/gearbox để tiết kiệm kg, phải kiểm lại mô-men dốc + cắt.
- Kết luận: 80 kg giúp áp lực đất và lực kéo tốt hơn nhiều so với 210 kg (210 kg/180 mm ≈ 7,15 kPa,
  rất kém cho sình). Với 80 kg, khuyến nghị **≤8–10° trên sình ướt**, phanh phải được chọn/kiểm
  theo 8,8 N·m/xích (15°) trở lên; cần thử nghiệm thực địa.

## 6. Kết luận & việc cần chốt

1. Bảng per-part đã xuất; không phát hiện double-count. Motor cắt hiện là **3**, không phải 2.
2. **Không thể 70–80 kg** nếu giữ 180×60×36 + pin 8S LFP 100 Ah 23 kg + P3/P4 59 kg.
3. Muốn 80 kg: chấp nhận **T1 (đổi xích/track), T2 (pin nhẹ hơn, <2 h hoặc hóa học khác),
   T3 (còn 2 BLDC, P3/P4 nhôm nhẹ)**; 70 kg cần bỏ P4 hoặc cắt thêm đáng kể.
4. Bỏ đối trọng 8 kg; với kịch bản 80 kg stretch, CoG Y ≈ +6,5 mm và chia tải 51,1/48,9 nếu
   đặt pin thấp/trong khung Y ≈ −100, hộp điều khiển phải Y ≈ −300, P4 nhẹ 6 kg, P3 đối xứng.
5. Trước P6 cần chốt: chọn T1/T2/T3 hay nâng mục tiêu khối lượng; sau đó cập nhật CAD P3/P4/
   khung/pin/layout và BOM chính thức.
