# DRAFT `draft/sensor-harness-estop` — CAD / interference / CoG report

**Baseline gốc:** `eb1f63d` (frozen). **Draft nền:** `p6_robot_with_battery_tray_draft` từ `284d73f`
(130,155 kg; CoG −139,87; −15,39; 197,68 mm; split 47,39/52,61%).
**Branch này:** `draft/sensor-harness-estop` — **không ghi đè P6_robot/STEP/STL gốc**; mọi script/export mới
nằm trong `draft/sensor-harness-estop/`. Gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**; không sửa 2 điểm DFM
(neck 0,203 mm; K-factor guard ring) hay khe scraper baseline 0,5 mm.

**Nhãn:** geometry mới = **`PROVISIONAL_DFM`**; FOV/bán kính uốn/thao tác tay = **`PENDING_TEST`**;
E-Stop/điểm cẩu = **`UNVERIFIED_CERT`**. Không có dữ liệu đo vật lý; không thêm dòng dữ liệu đo.

## 1. File CAD & model ID

- Script: `draft/sensor-harness-estop/cad/sensor_estop_draft.py`
- `sensor_estop_draft` ID **`af9dfecb-c861-59a1-812e-ed579c3ec02b`** — 63 part, bounds 1.035×764×363 mm, **0,909 kg CAD** (phần mới).
- `p6_robot_with_battery_tray_and_sensor_draft` ID **`a6f13480-10c6-5eea-8a3b-6c90cd1fff47`** — **335 part**, bounds 1.382×1.075×800 mm, **0 interference**.
- `p6_docked_draft` ID **`161f908d-7585-53af-9574-2dd02d6e2f4f`** — **348 part**, bounds 1.736×1.410×800 mm, **0 interference**.
- Export draft (chỉ trong thư mục draft): `draft/sensor-harness-estop/exports/{sensor_estop_draft,p6_robot_with_battery_tray_and_sensor_draft,p6_docked_draft}.step/.stl`.

## 2. Geometry theo yêu cầu

| Cụm | Hình học đã dựng (mm) | Nhãn |
|---|---|---:|
| **LiDAR / RTK baseline** | Giữ nguyên: LiDAR X435…525,Y±45,Z665…735 (mặt quét Z700); RTK X−330…−270,Y±30,Z780…800; RTK base X−330…−270,Z250…260; sensor guard/front bar baseline không đổi | `BASELINE_CAD` (không sửa) |
| **IMU** | Pad datum SS304 **60×60×3** tại X−515…−455,Y−30…30,Z240…243 trên rear crossmember; 4 đệm silicone dưới module; 4 grommet silicone + 4 vít M4 ngoài footprint; module **40×40×15** X−505…−465,Y±20,Z246…261; connector M8 IP67 trên đỉnh; branch cáp xuống Z265 | `PROVISIONAL_DFM` |
| **Camera/depth dự phòng** | Pad SS304 **12×50×3** tại **X508…520, Y±25, Z600…603** (nằm trong dải X500…520, dưới mặt quét Z700). Baseline front guard bar kết thúc ở X508 nên pad bắt đầu X508 để không chồng; chưa có camera/module | `PROVISIONAL_DFM`; FOV `PENDING_TEST` |
| **2× M12 bulkhead IP67** | Trên mặt sau hộp **X=−450** (thân đồng thau kéo ra X−464), tại **Y=−170,Z=300** và **Y=−130,Z=300**; nut ring R11; branch-only, không thay hộp baseline | `PROVISIONAL_DFM` |
| **Cáp 24V/tín hiệu** | `harness_24V_left_route_with_IMU_RTK_branches` (OD8/Ø8, R4): từ bulkhead Y−170 → X−482 → Z290 → dọc rear crossmember/X−482 → left side rail Y+360,Z290 → branches IMU/RTK (Ø6) → drops tại X455,Y+360 xuống connector E-stop trái Z264. `harness_signal_right_route_OD6` (Ø6,R3): bulkhead Y−130 → X−492 → Z282 → right side rail Y−360,Z282 → X455,Y−360 → connector E-stop phải Z264. **Không đi qua heatsink/fan (Z354…402), mặt quét LiDAR, khe P3/scraper, hay tuyến 220 V dock (X820…890,Y−610,Z140).** | `PROVISIONAL_DFM`; bend/IP `PENDING_TEST` |
| **Kẹp cáp & strain relief** | 3 kẹp POM mỗi bên tại X=−200,50,300 (trái Y360,Z290; phải Y−360,Z282) + 2 kẹp rear tại X−482,Y100,Z290 và X−492,Y−250,Z282; vòng POM + trụ SS304 R3 từ side rail/crossmember top Z240; connector POM tại E-stop là strain relief đầu cuối; bulkhead M12 là điểm giữ phía hộp | `PROVISIONAL_DFM`; tug test `PENDING_TEST` |
| **E-Stop đôi** | 2 nút mushroom **Ø40** ABS đỏ (stem R10, head R20) tại **X490,Y±360,Z260…265** (≈265), 2 kênh NC (ghi nhãn, chưa có mạch điện trong CAD); base SS304 3mm X461…514,Y±(340…382),Z240…243; U-guard SS304 2mm 3 thành (rear/front/outboard) Z243…274, mở phía trên/inboard để bấm; connector block POM trên thành rear | `PROVISIONAL_DFM`; chức năng/điện/va quệt `UNVERIFIED_CERT` |
| **4 điểm cẩu LIFT-A1…A4** | Pad SS304 3mm **40×40** tại (X±430,Y±360,Z240…243); M8 stud + eye/D-ring vertical (torus R11/3mm, đỉnh ~Z277), cùng trục X±430,Y±360; labels `LIFT_A1..A4` | `PROVISIONAL_DFM`; tải `UNVERIFIED_CERT` |
| **Thiếu chi tiết trong CAD** | Đầu nối/tiếp điểm E-stop bên trong, dây điện, bu lông M4/M6/M8 đầy đủ, khóa cơ khí/nyloc, tem nhãn, kẹp thực tế, D-ring có chứng nhận | `PROVISIONAL_DFM` allowance |

## 3. Khối lượng

### CAD mass thực đo (model mới)

| Nhóm | CAD mass (kg) | Ghi chú |
|---|---:|---|
| IMU + camera pad (IMU pad/module/grommets/screws + camera pad) | **0,135** | Thuộc gói cảm biến P5 4,0 kg tái phân bổ |
| Harness + M12 + clamp (gồm branch/RTK connector, clamps/trụ) | **0,285** | Một phần thuộc harness P5 baseline; không cộng trùng toàn bộ |
| E-Stop đôi (mushroom, base, U-guard, connector POM) | **0,264** | Geometry đơn giản; thiếu tiếp điểm/đèn/nhãn |
| LIFT-A1…A4 (4 pad + 4 M8 eye) | **0,225** | Chưa gồm bu lông/backing/certified eye |
| **Tổng CAD model mới** | **0,909** | `PROVISIONAL_DFM` |

### Ngân sách thiết kế để tính tổng dự kiến

Theo `DESIGN.md`/yêu cầu: E-stop **0,80 kg**, 4 điểm cẩu **0,90 kg**, harness/kẹp phát sinh **0,20 kg**
→ **+1,90 kg ngoài gói P5 4,0 kg baseline**. Phần chênh CAD 0,909 kg so với 1,90 kg là **allowance**
cho E-stop công nghiệp/tiếp điểm, eye bolt/D-ring có chứng nhận, bu lông/nyloc, kẹp/harness, tem nhãn chưa mô hình.

| Hạng mục | Khối lượng dự kiến (kg) | Nhãn |
|---|---:|---:|
| P6 + khay pin draft (nền) | 130,155 | `PROVISIONAL_DFM` (từ `battery_tray_draft`) |
| E-Stop đôi + U-guard + phụ kiện | **0,80** | `PROVISIONAL_DFM` / `UNVERIFIED_CERT` |
| 4 điểm cẩu/neo + M8 eye/D-ring + backing/vít | **0,90** | `PROVISIONAL_DFM` / `UNVERIFIED_CERT` |
| Harness/kẹp/strain relief phát sinh | **0,20** | `PROVISIONAL_DFM` / `PENDING_TEST` |
| **Tổng mới dự kiến** | **132,055** | Còn **7,945 kg** dưới trần 140 kg |

- Gói P5 baseline **4,0 kg** được **tái phân bổ** (LiDAR/RTK/guard/harness), **không cộng trùng** vào 132,055 kg.
- Nếu chỉ tính CAD solid đã dựng: **130,155 + 0,909 = 131,064 kg**; còn **8,936 kg** dư. Con số dự kiến
  chính thức theo yêu cầu là **132,055 kg** với allowance nêu trên; cần cân mẫu thực tế trước khi chốt.

## 4. CoG & tỷ lệ chia tải

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Ghi chú |
|---|---:|---|---|---:|
| Baseline `eb1f63d` (234 part) | 127,67 | (−145,6; −11,6; 194,7) | **48,04 / 51,96** | Đối chiếu gốc |
| P6 + khay pin draft (`284d73f`) | 130,155 | (−139,87; −15,39; 197,68) | **47,39 / 52,61** | Không trim CoG |
| + sensor/E-stop/harness CAD model (0,909 kg) | **131,064** | **(−138,77; −15,28; 198,15)** | **47,41 / 52,59** | CAD solid thực đo; CoG sensor model (18,71;0,64;265,18) |
| + sensor/E-stop/harness **dự kiến +1,90 kg** | **132,055** | **(−137,59; −15,16; 198,65)** | **47,43 / 52,57** | Dùng CoG sensor model xấp xỉ; allowance; `PROVISIONAL_DFM` |

→ So baseline: bản có khay pin lệch phải (−15,39 mm); thêm sensor/E-stop/harness gần trục giữa/trước làm
CoG x dịch về phía trước một chút (từ −139,87 → −137,59 mm) và Y bớt lệch phải nhẹ (−15,39 → −15,16 mm);
split vẫn **~47,4/52,6%**, chưa về 48,04/51,96. Muốn trả về baseline cần trim trái ~1,55 kg (như khay pin
DESIGN) hoặc dùng khối lượng sensor/underbody bên trái; **chưa thêm trim trong CAD draft này**. Tất cả CoG là
`PROVISIONAL_DFM`.

## 5. Interference & clearance đặc biệt

| Kiểm tra | Kết quả CAD / tính toán | Nhãn |
|---|---|---:|
| Toàn bộ `sensor_estop_draft` (63 part) | **0 interference** | `PROVISIONAL_DFM` |
| `p6_robot_with_battery_tray_and_sensor_draft` (335 part) | **0 interference** | `PROVISIONAL_DFM` |
| `p6_docked_draft` (348 part; robot + dock baseline 13 part) | **0 interference** | `PROVISIONAL_DFM` |
| **Pin nâng Z243,5…463,5 vs tuyến cáp 24V** | Cáp trái X−482/Z290, cáp phải X−492/Z282, cáp hai bên Y±360; pin X−105…415,Y−325…−85 → **cáp nằm ngoài footprint pin**; không chồng; 0 interference | `PROVISIONAL_DFM`; kẹp rung `PENDING_TEST` |
| **Pin vs pad IMU** | IMU ở X−515…−455,Y±30,Z240…265; pin X≥−105 → cách xa; không chồng | `PROVISIONAL_DFM` |
| **Pin vs vỏ hộp** | Hộp X−450…−190,Y−325…−85; bulkhead M12 ở X−464…−450,Y−170/−130,Z300 nằm ngoài mặt sau; cáp X−482/−492 ngoài hộp; 0 interference | `PROVISIONAL_DFM` |
| **E-Stop (X490,Y±360,Z~265) vs điểm cẩu trước (X+430,Y±360,Z240)** | Tâm cách **60 mm**; pad cẩu X410…450, guard/base E-stop bắt đầu X461 → khe hở mép **11 mm**; eye/D-ring ngoài cùng X≈444 → cách guard rear X461 **17 mm**; cáp trái Z290/trái đáy286 cách eye đỉnh277 **9 mm**; cáp phải Z282/đáy279 cách eye đỉnh277 **2 mm**. Thao tác tay/móc cẩu bị giới hạn ~11–17 mm giữa pad và guard → **PENDING_TEST** (cần thử găng tay/móc/khóa; có thể dịch E-stop thêm +5 mm hoặc giảm pad nếu chưa đạt) | `PENDING_TEST` |
| **E-Stop / cẩu vs P4 top plate** | P4 top plate X−540…−460,Y330…385,Z240…244; pad cẩu sau X−450…−410 → khe X **10 mm**; eye ngoài X≈−444 → khe **16 mm**; cáp trái Y360,Z290 đi trên vùng P4 nhưng đáy cáp286 > đỉnh P4 pivot ~268 (18 mm) và > top plate244; 0 interference | `PROVISIONAL_DFM`; thao tác sau `PENDING_TEST` |
| **LiDAR/RTK FOV** | LiDAR giữ Z665…735, mặt quét Z700; mọi part mới cao nhất ~Z277 (trừ hook? eye top277) và camera pad Z600…603 < Z665; RTK giữ Z780…800; không nằm trên mặt quét; LiDAR guard base/posts không bị che; 0 interference. FOV quang học/camera (nếu lắp) chưa kiểm → `PENDING_TEST` | `PENDING_TEST` |
| **LiDAR guard** | Guard base X420…500,Y±96,Z240…250; E-stop base Y±340…382, hook pad Y±340…380 → không chạm; camera pad X508…520,Y±25,Z600…603 bắt đầu sau front bar X508; 0 interference | `PROVISIONAL_DFM` |
| **Dock/pogo/guide** | `p6_docked_draft` 348 part: 0 interference; robot front E-stop/camera pad X≤520, dock pedestal X545…565,pogo X531…545; guide Y±400…430; cáp 24V X≤−464/left side rail; 220V dock X820…890,Y−610,Z140 → tách biệt; 0 interference | `PROVISIONAL_DFM`; dock FOV/van `PENDING_TEST` |
| **M12 bulkhead vs box** | Thân M12 X−464…−450,Y−170/−130,Z300 chạm mặt sau X−450 (không xuyên vào vỏ); nut ring X−458…−452; 0 interference; chưa có lỗ cắt thực tế | `PROVISIONAL_DFM` |
| **Cable route vs heatsink/fan & 220V** | Cáp hành lang X−482/−492,Z282/290 và hai bên Y±360,Z290; không qua hộp/heatsink/fan Z354…402; không tới X820…890/Y−610/Z140; 0 interference; bend radius/IP67 chưa test | `PENDING_TEST` |
| **Hand/LOTO & hook load** | E-stop guard U mở phía trên/inboard; latch khay pin B4 ở Y−339…−326,Z243.5…260, không bị E-stop/cẩu che; nhưng khe pad–guard 11 mm cần thử tay; **không có chứng nhận E-stop/FAT/cẩu** | `PENDING_TEST` / `UNVERIFIED_CERT` |

## 6. Tải cẩu/E-Stop — chỉ PROVISIONAL, UNVERIFIED_CERT

- Tính cho **140 kg** (trần trên): W=1373 N; 4 điểm → **343 N/điểm tĩnh**; hệ số động 2,0 → **686 N/điểm**;
  worst-case chỉ 2 điểm chịu → **1373 N/điểm**; SF tĩnh thiết kế đề xuất 4,0 → **proof ≥5,5 kN/điểm**.
- Pad SS304 3mm 40×40 + M8 stud/eye CAD chỉ là hình học đại diện; **chưa có chứng nhận eye bolt/D-ring, chưa
  có backing/nyloc/khóa thực tế, chưa proof load, chưa kiểm weld/hàn tại rail**. Nhãn **`UNVERIFIED_CERT`**;
  không dùng để nâng thiết bị/người thật cho đến khi có chứng nhận và thử tải.
- E-Stop: 2 nút 2NC mới là hình học; chưa có mạch, chưa test dừng khẩn cấp/va quệt/IP → **`UNVERIFIED_CERT`**.

## 7. Kết luận

- Draft CAD riêng đã dựng trên nền khay pin draft; **0 interference** cho sensor parts (63), robot tổng hợp
  (335 part) và docked draft (348 part).
- Tổng dự kiến **132,055 kg** (E-stop0,80 + cẩu0,90 + harness/kẹp0,20; P5 4,0 kg thay thế không cộng trùng),
  còn **7,945 kg** dưới trần 140 kg. CAD solid đo được **0,909 kg** (tổng CAD 131,064 kg); allowance chưa mô hình
  là `PROVISIONAL_DFM`.
- CoG dự kiến **(−137,59; −15,16; 198,65) mm**, split **47,43/52,57%**; CAD solid **(−138,77; −15,28; 198,15)**,
  split **47,41/52,59%**; chưa bằng baseline 48,04/51,96%.
- **Gate sản xuất vẫn CLOSED; Lô mẫu 001 HOLD; không sửa CAD/STEP/STL gốc; `git diff eb1f63d -- cad` rỗng.**
