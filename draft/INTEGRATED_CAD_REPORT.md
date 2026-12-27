# P6 INTEGRATED CAD REPORT — baseline `eb1f63d` + 3 draft branches

Ngày: 2026-12-27. Chế độ: non-human-in-the-loop auto-loop (tối đa 3 vòng; đã dùng **2 vòng auto-fix**
trong draft, không cần `ESCALATE_HUMAN_REQUIRED`). **Không sửa CAD/STEP/STL gốc `eb1f63d`**;
`git diff eb1f63d -- cad` = rỗng; gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**.
Không sửa 2 điểm DFM (neck 0,203 mm; guard-ring K-factor), không đổi khe scraper baseline 0,5 mm
(revB slot Z ±0,5/shim 0,5–1,0 mm, thực 0,8–1,2 mm vẫn là hướng dẫn lắp đặt).

## 1. Baseline audit (Bước 1)

| Hạng mục | Kết quả |
|---|---:|
| `p6_robot` | **234 part**, bounds 1.382×1.075×800 mm, **0 interference** |
| `p6_dock` | **13 part**, 0 interference |
| `p6_docked` | **247 part**, 0 interference |
| Tổng baseline | **127,67 kg** |
| CoG baseline | **(−145,6; −11,6; 194,7) mm** |
| Chia tải trái/phải | **48,04% / 51,96%** |
| Trạng thái | Lô mẫu 001 **HOLD**; Gate sản xuất **CLOSED**; 4 CSV test **trống dữ liệu** |

## 2. Model tích hợp & interference (Bước 2–4)

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `p6_robot` baseline | `1dd71836-ae33-519f-b86b-38218ee273d3` | 234 | 1.382×1.075×800 | **0** |
| `p6_docked` baseline | `2fdf1fad-5be9-5ced-8a39-3c31f4a436a5` | 247 | 1.660×1.410×800 | **0** |
| `underbody_mud_drainage_draft` | `09d587f6-f3f7-5538-8c84-05d5a3dfb2ca` | 29 | 1.180×796×206 | **0** |
| `p6_robot_full_3drafts` | `0e740f46-6c21-5021-aafb-870bda03351a` | **364** | 1.382×**1.088**×800 | **0** |
| `p6_docked_full_3drafts` | `fcfb1ce2-0d7b-5558-8111-93228dc8dd5b` | **377** | 1.736×1.410×800 | **0** |

Model tổng hợp gồm: baseline P6 + dock 220 V (13 part) + khay pin B1–B7 + sensor/E-stop/harness +
underbody U1–U9. Bước 3 auto-fix đã chạy trong `draft/` cho đến khi cả 3 model draft đều 0 interference.

## 3. Khối lượng

### CAD solid đo được

| Khối | CAD mass (kg) | Ghi chú |
|---|---:|---|
| Baseline P6 + dock (không tính dock trong robot) | 127,670 | Baseline |
| Khay pin B1–B7 (draft `284d73f`) | 2,485 | 38 part; thay battery reference, không sửa baseline |
| Sensor/E-stop/harness (draft `0b3b04e`, auto-fix right cable) | 0,916 | 63 part gồm IMU/camera/M12/cáp/kẹp/E-stop/LIFT |
| Underbody U1–U9 (draft mới) | **1,487** | 29 part; HDPE0,657 + SS304~0,830 + POM~0,001 |
| **Tổng CAD model tích hợp** | **132,559** | Còn **7,441 kg** dưới trần 140 kg |

### Ngân sách thiết kế (allowance chưa mô hình)

| Hạng mục | Dự kiến (kg) |
|---|---:|
| Baseline | 127,670 |
| Khay pin B1–B7 | 2,485 (CAD) |
| Sensor/E-stop/harness **allowance** (tổng 1,90; CAD 0,916) | **1,90** |
| Underbody U1–U9 **allowance** (tổng 2,30; CAD 1,487) | **2,30** |
| **Tổng dự kiến** | **134,355** |
| Còn dư tới 140 kg | **5,645 kg** |

- Phần chênh allowance: sensor ~0,984 kg (E-stop công nghiệp/tiếp điểm, eye bolt/D-ring chứng nhận,
  bu lông/nyloc, harness/tem) + underbody ~0,813 kg (kẹp, fastener, keo/EPDM, clip, dự phòng);
  tất cả **`PROVISIONAL_DFM`**, chưa phải as-built.
- Gói P5 4,0 kg baseline được **tái phân bổ** cho LiDAR/RTK/IMU/camera/harness, **không cộng trùng**.
- Tổng CAD 132,559 kg và tổng dự kiến 134,355 kg đều **≤140 kg**; biên dự kiến **5,645 kg** (≥3–5 kg).

## 4. CoG & tỷ lệ chia tải

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) |
|---|---:|---|---:|
| Baseline `eb1f63d` | 127,670 | (−145,6; −11,6; 194,7) | **48,04 / 51,96** |
| + khay pin B1–B7 (`284d73f`) | 130,155 | (−139,87; −15,39; 197,68) | **47,39 / 52,61** |
| + sensor/E-stop/harness (`0b3b04e`) | 131,071 | (−138,77; −15,30; 198,16) | **47,41 / 52,59** |
| **Full 3 drafts CAD** | **132,559** | **(−138,37; −15,13; 197,36)** | **47,44 / 52,56** |
| Full 3 drafts **dự kiến** (allowance) | **134,356** | **(−137,01; −14,94; 197,44)** | **47,47 / 52,53** |

Nhận xét: khay pin đặt lệch phải làm CoG Y từ −11,6 → −15,39 mm; sensor (gần trục giữa/trước) và
underbody (gần tâm) kéo Y bớt lệch phải nhẹ (−15,13 mm CAD / −14,94 mm dự kiến) nhưng split vẫn
~47,4/52,6% thay vì 48,04/51,96%. Cần trim trái ~1,55 kg hoặc bố trí lại khối lượng trái nếu muốn trả
đúng baseline; chưa thêm trim trong CAD này. Tất cả là **`PROVISIONAL_DFM`**.

## 5. Auto-fix log trong draft (Bước 3, 2 vòng ≤3)

### Vòng 1–2 — sensor/harness/E-stop

- Guard U: rear/front walls rút khỏi outboard wall (Y±340…380 thay ±340…382) để không chồng góc;
  outboard wall giữ Y±380…382, button vẫn trong U.
- Cáp trái + branch IMU/RTK được **hợp nhất thành một harness part** (không còn overlap tại junction);
  right signal route chuyển từ X−482/Z282 sang **X−492/Z290** để tách khỏi cáp trái (khoảng cách trục10 mm,
  bán kính 4+3=7 → hở3 mm) và tăng khe với eye LIFT.
- Kẹp/trụ cáp phải nâng từ Z282 lên **Z290**; trụ side rail cao Z240…284; kẹp rear phải tại X−492,Y−250,Z290.
- **Hiệu quả:** khe đáy cáp signal phải (Z287) tới đỉnh eye LIFT (Z277) tăng từ **2 mm → 10 mm**;
  khe cáp trái đáy286 tới eye **9 mm**. Cả `sensor_estop_draft` (63 part), `p6_robot_with_battery_tray_and_sensor_draft`
  (335 part) và `p6_docked_draft` (348 part) **0 interference**.

### Vòng 1–2 — underbody U1–U9

- U3/U4 walls bắt đầu tại Z151.2/139.2 (trên mặt bottom) để hết overlap tại gấp.
- U1 outer flaps đặt **Y±393…396** (cách track outer Y385 **8 mm**; giảm chiều cao Z45…125 để kiểm soát
  khối lượng HDPE; so với DESIGN.md ±386…392/Z45…175 là auto-fix).
- U2 inner flaps **Y±194…197** (cách track inner Y205 **8 mm**; Z70…140).
- U3/U4 gutter chuyển vào **center bay Y±168…192** (thay vì ±250…280 nằm trong track), U4 X150…190,
  Y−192…192, Z138…150; cách track inner Y205 **13 mm**; không xả về drip loop dock.
- U7 downstream deflector đặt **X−332…−330.8**, Y±225…365 (trong belt width), Z15…24 — hết overlap với
  POM scraper mounts (X−345…−335); cách belt wrap R99.7 **≥16 mm**; cách scraper blade X−344.5 **≥12.5 mm**.
- U8 POM inspection cover đặt **X−340…−332, Y±365…368, Z14…24** — trên cạnh ngoài frame side, không
  chồng POM mounts/belt; cách belt bottom inner Z12 **2 mm**; U7/U8 không chồng.
- Underbody (29 part), full P6 (364 part), docked (377 part) **0 interference**.

## 6. Clearance trọng yếu (CAD)

| Kiểm tra | Kết quả |
|---|---|
| Khay pin B1–B7 vs 6 weld pad | Base B1 Z242 cách pad top232 **10 mm**; B7 Z240 cách **8 mm** + Y≥21 mm; B2/B4 **11.5 mm**; pads EPDM Y−230…−180 cách weld pad ≥97 mm; tải trên đỉnh 6 gân Y−230…−180 (trong −320…−90); 0 interference |
| Sensor cable vs pin nâng Z243.5…463.5 | Cáp trái X−482/Z290, phải X−492/Z290, hai nhánh Y±360; pin X−105…415/Y−325…−85 → cáp ngoài footprint pin; 0 interference |
| Sensor cable vs hộp/heatsink/fan | Bulkhead M12 tại X−464…−450,Y−170/−130,Z300 ngoài mặt sau hộp; cáp X−482/−492 ngoài hộp; không qua vùng Z354…402; 0 interference |
| E-Stop vs LIFT-A forward | Tâm (490,±360) vs (430,±360): **60 mm**; pad cẩu X410…450 vs base/guard X461 → hở **11 mm**; eye ngoài X≈444 vs guard rear X461 → **17 mm**; cáp trái/phải tới eye đỉnh277 lần lượt **9/10 mm**. Thao tác tay/móc cẩu **`PENDING_TEST`** |
| Sensor vs P4 top plate | P4 top plate X−540…−460,Y330…385,Z240…244; pad cẩu sau X−450…−410 → hở X **10 mm**; eye ngoài X≈−444 → **16 mm**; cáp trái Z290/đáy286 trên vùng P4 nhưng trên pivot ~268; 0 interference |
| LiDAR/RTK FOV | Part mới cao nhất eye ~Z277; camera pad Z600…603; LiDAR Z665…735/mặt quét Z700; RTK Z780…800 → không che/không vượt; FOV camera/quang học **`PENDING_TEST`** |
| LiDAR guard / front bar | Guard base X420…500,Y±96,Z240…250; E-stop Y±340…382; camera pad X508…520,Y±25,Z600…603 (bắt đầu sau front bar X508); 0 interference |
| Dock/pogo/guide | `p6_docked_full_3drafts` 377 part **0 interference**; E-stop/camera pad X≤520; pedestal X545…565; pogo X531…545; guide Y±400…430; 0 interference |
| U1/U2 vs track_unit_light | U1 Y±393…396 cách track outer385 **8 mm**; U2 Y±194…197 cách track inner205 **8 mm**; 0 interference |
| U3/U4 vs track/P3/dock drip loop | Center bay Y±168…192 cách track inner205 **13 mm**; U3 X−450…150; U4 X150…190; outlet xả sau/hai bên không về drip loop X820…890/Y−610/Z140; 0 interference |
| U7/U8 vs scraper revB/belt/POM mounts | U7 X−332…−330.8 sau POM mounts X−345…−335 (hở3 mm); wrap R99.7 hở≥16 mm; scraper blade X−344.5 hở≥12.5 mm; U8 X−340…−332,Y±365…368,Z14…24 cách belt inner bottom Z12 **2 mm**, không chồng POM mount; **khe scraper CAD baseline 0.5 mm không đổi**; revB 0.8–1.2 vẫn là hướng dẫn lắp |
| U5/U6 vs P3 guard/idler | U5 Y±215…216.2 sát cạnh ngoài guard, Z200…218; U6 Z218…220 trên guard, X−620…−570,Y±80…130; không bịt lỗ R20; idler phải đỉnh Z218 chạm đáy U6 (contact boundary, no volume); 0 interference; khe thao tác đo **`PENDING_TEST`** |
| Underbody vs dock/drip loop | U1/U2/U3/U4 không đi tới X820…890/Y−610/Z140; U1/U9 ngoài Y±398 vẫn trong bounds draft 1.088 mm; docked full 0 interference |

## 7. Nhãn trạng thái & giới hạn

- **`PROVISIONAL_DFM`**: toàn bộ geometry/khối lượng/allowance mới (tray, sensor, underbody, E-stop, LIFT).
- **`PENDING_TEST`**: FOV camera/optical; bán kính uốn cáp 24V/signal (≥4×OD); thao tác tay E-stop/latch/LOTO;
  tug/IP67 M12; khả năng tháo/lắp U6/U8; lưu lượng xả U3/U4; mòn/bùn track; rung.
- **`UNVERIFIED_CERT`**: tải trọng 4 điểm cẩu (tính 140 kg: 343 N tĩnh/điểm, động 2.0→686 N, worst-case
  2 điểm 1.373 N, proof đề xuất ≥5,5 kN/điểm SF4.0) — chưa chứng nhận eye/D-ring/pad/backing/load test;
  E-Stop chưa có mạch/tiếp điểm/test dừng khẩn cấp/IP.
- **Không threadlock trên POM/PA6-GF**; chỉ khóa cơ khí/ren kim loại; SS304/A2.

## 8. Gate-check tự động

Script: `draft/gate_check_p6.py` — **ALL CHECKS PASSED**:

- `git diff --name-only eb1f63d -- cad` → **rỗng** (baseline CAD intact).
- 4 CSV test (`FRF_RUNUP`, `P3_THERMAL_BELT_ESC`, `IP67_BOX`, `TRACK_MUD_WEAR`) → **chỉ 1 dòng header**,
  có 7 cột metadata (`commit_sha`, `part_id`, `test_env`, `torque_nm`, `sensor_calib`,
  `pass_fail_criteria`, `benchmark_target`), **không có dữ liệu đo/PASS/FAIL**.
- `GATE_STATUS.md`: **CLOSED / HOLD**; `PROTOTYPE_BATCH_001.md`: **HOLD**.
- 0 interference: baseline robot (234), baseline docked (247), underbody (29), full 3 drafts (364),
  docked full (377).

**Không có điều kiện STOP nào xảy ra:** interference = 0; tổng dự kiến 134,355 kg ≤140 kg; baseline/CSV/threadlock
guardrails đạt. **Không ghi `ESCALATE_HUMAN_REQUIRED`** — phần còn lại là nghiệm thu vật lý/DFM xưởng
(4 CSV a–d, FAT-class mối hàn, neck 0,203 mm, K-factor guard ring) vẫn chờ ngoài CAD.

## 9. Artifact & commit

- `underbody_mud_drainage_draft` STEP/STL: `draft/underbody-mud-drainage/exports/underbody_mud_drainage_draft.step/.stl`
- `p6_robot_full_3drafts` STEP/STL: `draft/underbody-mud-drainage/exports/p6_robot_full_3drafts.step/.stl`
- `p6_docked_full_3drafts` STEP/STL: `draft/underbody-mud-drainage/exports/p6_docked_full_3drafts.step/.stl`
- Script: `draft/underbody-mud-drainage/cad/underbody_mud_drainage_draft.py`
- Báo cáo này: `draft/INTEGRATED_CAD_REPORT.md`; gate script: `draft/gate_check_p6.py`.
