# P6 INTEGRATED CAD REPORT — baseline `eb1f63d` + draft branches

> **CẬP NHẬT MỚI NHẤT (2026-12-30, §29):** WP3b bỏ pin/tray/cradle cũ, thêm 2 module thấp trong
> floor bay; full **326 part**, 0 interference; CAD **132,263 kg** / dự kiến **134,060 kg**
> (dư **5,940 kg**); gate **CLOSED/HOLD**. Module mass thực chưa cân; upper/WP4 chưa làm.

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

## 10. CẬP NHẬT — `robot-dock-interface` + carrier + post/wall support (mới nhất)

### 10.1 Phạm vi & trạng thái gate

- **Mới:** `draft/robot-dock-interface/` — 2 chậu/funnel nhận cone guide pins, gắn vào mặt trước
  robot, khớp pogo Z265 / pad robot Z250…280. Script:
  `draft/robot-dock-interface/cad/robot_dock_interface_draft.py`.
- **Giữ:** `modular-battery-cog`, `sensor-harness-estop`, `underbody-mud-drainage`,
  `compact-post-dock` (386a096), `track-chassis-interface` (0bb6f7e).
- Auto-loop: **1 vòng dựng + kiểm tra, 0 vòng auto-fix cần thiết** (tất cả 0 interference ngay lần đầu).
- **Không ESCALATE_HUMAN_REQUIRED**: 0 interference; P6 dự kiến 134,966 kg ≤140 kg (dư 5,034 kg);
  baseline/CSV/HOLD/CLOSED guardrails PASS.
- **Lô mẫu 001 HOLD; Gate sản xuất CLOSED**; `git diff eb1f63d -- cad` rỗng; 4 CSV vẫn chỉ header;
  không sửa 2 điểm DFM (ARC #30 neck 0,203 mm; guard-ring K-factor) hay khe scraper baseline 0,5 mm.

### 10.2 Receiver funnels — geometry & clearance

- 2 part SS304 `receiver_funnel_left_SS304_D72x44`, `receiver_funnel_right_SS304_D72x44`.
- Bounds cụm receiver: **X500…544.5, Y−112.5…112.5, Z201.5…248.5** (44.5×225×47 mm).
- Center khớp cone pins dock: **Y=±75, Z=225**. Dock cone pin tip X531 R4 → base X567 R10.
- **Miệng funnel hướng +X:** lòng miệng **72×44 mm** (half 36×22), thành SS304 **1,5 mm** (outer 75×47);
  lòng họng tại X531 **12×12 mm** (half 6×6). Khe hở hướng kính tại đầu cone tip R4: **2 mm**.
- **Dung sai tiếp cận:** với ±30 mm Y và ±15 mm Z, cross-section cone tip R4 cần half-width
  30+4=34 mm <36 mm; half-height 15+4=19 mm <22 mm → **miệng đủ bắt ±30 Y/±15 Z về hình học**;
  lực dẫn/căn thực tế, mài mòn, va đập vẫn **`PENDING_TEST`**.
- **Máng/cone/robot clearances:**
  - Không chạm dock contact housing X545…567: funnel max X544.5 → **hở 0,5 mm**.
  - Không chạm pogo pins Z258…272: funnel max Z248.5 → **hở ≥9,5 mm**; pogo vẫn ở **Z265**,
    pad robot Z250…280 không bị che.
  - Không chạm charging pads (X530…531, Z250…280): funnel top tại X531=232.5; tại miệng X544.5=248.5
    → **hở ≥1,5 mm**; pad hoàn toàn tiếp xúc pogo.
  - Không chạm cone pins: lòng họng half6 so tip R4 → **2 mm**; lòng miệng rộng hơn cone R6.25 nhiều.
  - Cách U2 (Y±194…197) **≥81.5 mm**; U3/U4 (center bay Y±168…192) **≥55.5 mm**; U1/U9, scraper revB
    (X−340…−330), P3 đều ở xa; **không cắt/thu hẹp U1–U9 hay scraper**.
  - E-Stop X≈490,Y±360,Z265: receiver Y±112.5 → **Y cách 247.5 mm**, không che; LIFT-A X±430,Y±360
    không giao; carrier X±250,Y±399…405 không giao receiver.
- **Mount:** flange SS304 X500…506, Y±(57…93), Z207…235, **2× M6 clearance Ø6.4**
  tại Y=±(75±10), Z222, bắt vào mặt trước crossmember X=500; tay SS304 X505…531, Z211.5…218
  dẫn xuống đáy funnel; tất cả hợp nhất một part mỗi bên. CAD **chưa khoan lỗ trên crossmember**:
  cần rivet-nut/backing cho thân crossmember, kiểm pull-out và mô-men dẫn hướng → `PENDING_TEST`.

### 10.3 Ma trận model & interference (mới nhất)

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `robot_dock_interface_draft` | `8594db11-2997-5fe3-ba55-840ce63d4561` | 2 | 44.5×225×47 | **0** |
| `p6_robot_full_3drafts_with_robot_dock_interface_draft` | `24290a3e-e536-5c7b-b488-725b5f27b0f7` | 366 | 1.386×1.088×800 | **0** |
| `p6_robot_full_3drafts_with_carrier_and_receiver_draft` | `157504ca-938e-5674-b4ac-2dac4fa508fa` | 370 | 1.386×1.095×800 | **0** |
| `p6_docked_post_dock_with_robot_dock_interface_draft` | `a28dff7c-cd28-59e6-8882-65f7f05c6589` | 382 | 1.556×1.088×800 | **0** |
| `p6_docked_post_dock_with_post_mount_and_receiver_draft` | `749d72b8-43b6-52e0-90f4-6732df5827ca` | 386 | 1.648×1.088×800 | **0** |
| `p6_docked_post_dock_with_wall_mount_and_receiver_draft` | `5d9ed9a0-0914-5885-8ed0-ce95924bd95b` | 387 | 1.664×1.088×800 | **0** |
| `track_chassis_carrier_draft` | `191ac170-ebc0-5ee9-aac7-ba3c4faa081f` | 4 | 508×810×130 | **0** |
| `dock_post_mount_draft` — cọc A | `af74c0b7-b65c-5ac3-9a6f-ef64064f7459` | 4 | 136×170×450 | **0** |
| `dock_wall_mount_draft` — tường B | `3cf56645-8458-570a-ac14-9d9169fa55de` | 5 | 153×300×285 | **0** |
| `dock_post_mount_with_dock_draft` | `8fa1e728-d1df-5316-91f8-ef5648e4b995` | 20 | 275×170×450 | **0** |
| `p6_docked_post_dock_with_post_mount_draft` | `800e8093-d38e-5489-9b99-2f3c8e4b9f2e` | 384 | 1.648×1.088×800 | **0** |
| `dock_wall_mount_with_dock_draft` | `7ac13f87-4e3a-5c46-90ce-21215635c208` | 21 | 292×300×285 | **0** |
| `p6_docked_post_dock_with_wall_mount_draft` | `49db3788-45f3-5324-902f-3be52b9d7cc0` | 385 | 1.664×1.088×800 | **0** |
| `p6_robot_full_3drafts_with_carrier_draft` | `d8ce61d6-38c1-54c7-bd58-5715376be7aa` | 368 | 1.382×1.095×800 | **0** |

### 10.4 Khối lượng, CoG & split mới nhất

| Hạng mục | CAD mass (kg) | Ghi chú |
|---|---:|---|
| Baseline P6 | 127,670 | Baseline |
| Khay pin B1–B7 | 2,485 | |
| Sensor/E-stop/harness | 0,916 | |
| Underbody U1–U9 | 1,487 | |
| Carrier 4 bracket SS304 8 mm | **0,3847** | `PROVISIONAL_DFM` |
| Receiver 2 funnel + mount SS304 | **0,2254** | mới, `PROVISIONAL_DFM` |
| **P6 CAD hiện tại (có carrier + receiver)** | **133,169** | còn **6,831 kg** dưới 140 kg |
| Allowance sensor (tổng 1,90; CAD 0,916) | 1,90 | thay 0,916 |
| Allowance underbody (tổng 2,30; CAD 1,487) | 2,30 | thay 1,487 |
| **P6 dự kiến hiện tại** | **134,966** | còn **5,034 kg** dưới 140 kg |
| Nếu cộng thêm fastener/backing allowance carrier+receiver 0,10 kg | ≈135,066 | còn ≈4,934 kg → vẫn <140, dư dự kiến ~4,9 kg |

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) |
|---|---:|---|---:|
| Baseline `eb1f63d` | 127,670 | (−145,6; −11,6; 194,7) | 48,04 / 51,96 |
| Full 3 drafts trước carrier/receiver | 132,559 | (−138,37; −15,13; 197,36) | 47,44 / 52,56 |
| + carrier | 132,944 | (−137,97; −15,09; 197,29) | 47,44 / 52,56 |
| **+ carrier + receiver (CAD hiện tại)** | **133,169** | **(−136,86; −15,06; 197,33)** | **47,45 / 52,55** |
| **P6 dự kiến (allowance + carrier + receiver)** | **134,966** | **(−135,53; −14,88; 197,41)** | **47,48 / 52,52** |

- Receiver CoG=(516,53; 0; 219,16) mm, đối xứng Y; mass 0,2254 kg; carrier CoG=(0;0;174,18) mm.
  Cả hai kéo CoG X nhẹ về trước; split vẫn ~47,45/52,55% CAD và 47,48/52,52% dự kiến — chưa về baseline
  48,04/51,96%; cần trim trái ~1,55 kg nếu muốn trả baseline.
- **Không cộng dock/cọc/tường vào P6:** đầu dock 4,057 kg; cọc A **5,9539 kg**; tường B **8,2596 kg**.
  Riêng dock + cọc A ≈10,011 kg; dock + tường B ≈12,317 kg — công trình cố định, ngoài P6.

### 10.5 Carrier & 2 phương án đỡ — tóm tắt kiểm tra

- **Carrier:** 4 bracket SS304 8 mm tại X±250; bản ốp side rail Y±385…391/Z202…238; strap ngoài
  Y±399…405/Z130…240; tay trong dưới belt Y±362.5…399/Z130…142; chân kẹp frame plate
  Y±363.5…369/Z110…142. **Khe 1,2 mm Z198.8…200 giữ nguyên**; 10 weld pad Y−330…−327 → hở **≥54 mm**;
  U1 hở **3 mm** (strap) / **5 mm** (tay trong); U9 hở **1 mm Y/18 mm Z**; U3/U4 center bay → hở
  **≥170 mm**; P3/ARC#30/guard R20/scraper revB không giao. Cần khoan lỗ M8/M6, backing/rivet-nut,
  kiểm bền bản ốp side rail RHS 1,5 mm/frame plate 2 mm → `PENDING_TEST`.
- **Phương án A cọc đứng:** SS304 60×60×3, X723…783,Y±30,Z10…450; flange sau dock SS304 8 mm
  X715…723,Y±85,Z230…425, **4 lỗ M8 Ø9 tại Y±62,Z270/385** khớp đầu dock; base SS304 10 mm
  X700…806,Y±80,Z0…10, **4 lỗ Ø14 M12** tại X712/794,Y±64; máng cáp X670…723,Y±45,Z175…185
  dưới locknut R12 ≥30 mm, 2 slot xả. **0 interference** với dock/docked.
- **Phương án B gắn tường:** flange 8 mm cùng pattern 4×M8; 2 tay rỗng 40×30×3 tại Z250…280 và
  Z390…420, X723…815; bản mã tường 8 mm X815…823,Y±150,Z170…455, 4 lỗ Ø12 tại Y±110,Z220/420;
  máng cáp X670…815,Y±45,Z175…185 dưới locknut R12 ≥30 mm. **0 interference** với dock/docked.
- **Đường cáp:** gland dưới X670,Y−25 (DC 29,2 V) và Y+25 (signal/IR); cáp xuống dưới locknut R12
  rồi vào máng hở có slot xả; không bấm qua locknut, không vòng trũng; không 220 V trên dock/cọc.
  Dốc thực tế/đọng nước/độ bền cáp `PENDING_TEST`; cách ly 220 V/DC, nối đất, dòng rò `UNVERIFIED_CERT`.
- **E-Stop/LIFT/lùi đỗ:** E-Stop X≈490,Y±360,Z265; dock head Y±85, support X≥715 → không che/không chạm;
  LIFT X±430,Y±360; carrier X±250,Y±399…405, support X≥715 → không cản; receiver Y±112.5/ X500…544.5
  → không giao E-stop/LIFT; 0 interference.

### 10.6 Mô-men / độ võng / neo — PROVISIONAL, không phải FEA

**Giả thiết:** đầu dock 4,057 kg, CoG (652,3;0;320,2) mm → W=39,8 N; pogo 4×10 N=40 N tại Z265;
va chạm nhẹ 100 N ngang X tại Z320; SS304 E≈193 GPa; ngàm cứng; bỏ qua độ mềm neo/tường/khe bulông/
preload/rung/ăn mòn.

| Hạng mục | Cọc A 60×60×3 | Tường B – 2 tay 40×30×3 |
|---|---:|---:|
| I | 371.412 mm⁴ | 101.664 mm⁴ (2 tay) |
| Mô-men lớn nhất | ≈**45,2 N·m** tại chân cọc | ≈**20,5 N·m** tại tường |
| Độ võng đàn hồi | ≈**0,013 mm** tại Z265 | ≈**0,0024 mm** tại flange |
| Ứng suất uốn danh nghĩa | ≈**3,65 MPa** (SF hình học ≈56 vs yield≥205) | ≈**3,0 MPa** |
| M8 flange | Trọng lượng gây ≈2,50 N·m → cặp bulông ≈21,7 N (≈10,9 N/bulông) | tương tự |
| Neo | M12 ≈276 N/neo từ mô-men chân + cắt ≈35 N/neo | M10/M12 tải thấp; neo tường chưa kiểm |

- **Nhãn:** mô-men/độ võng/ứng suất = `PROVISIONAL_DFM`; độ lắc/độ võng thực, pull-out, rung,
  mài mòn tiếp điểm = `PENDING_TEST`; chứng nhận cọc/tường/neo bê tông, tải pogo/dock, cách ly = `UNVERIFIED_CERT`.
- Receiver SS304 1,5 mm + flange/tay 6 mm chưa FEA; tải dẫn hướng ngang ±30 mm Y/±15 mm Z, mô-men
  tại 2×M6/crossmember cần kiểm → `PENDING_TEST`.

### 10.7 Gate-check & artifact mới

- Export mới trong `draft/robot-dock-interface/exports/`: `robot_dock_interface_draft`,
  `p6_robot_full_3drafts_with_robot_dock_interface_draft`,
  `p6_robot_full_3drafts_with_carrier_and_receiver_draft`,
  `p6_docked_post_dock_with_robot_dock_interface_draft`,
  `p6_docked_post_dock_with_post_mount_and_receiver_draft`,
  `p6_docked_post_dock_with_wall_mount_and_receiver_draft` (STEP + STL mỗi model).
- `draft/gate_check_p6.py` đã mở rộng kiểm tra baseline, full 3 drafts, compact dock, compact post dock,
  carrier, post A, wall B và toàn bộ assembly receiver; chạy lại **ALL CHECKS PASSED**.
- **Không đóng HOLD/CLOSED; không giả mạo CSV; không threadlock trên POM/PA6-GF; không sửa CAD gốc.**

## 11. CẬP NHẬT LỖ GIA CÔNG & BACKING / RIVET-NUT (mới nhất)

### 11.1 Danh sách lỗ & liên kết đã mô hình hóa trong draft

| Cụm | Vị trí / tọa độ (mm) | Lỗ & bulông | Backing / rivet-nut & lưu ý |
|---|---|---|---|
| 4 Carrier bracket → side rail khung `p6_chassis_thin` | X=±250; bản ốp SS304 8 mm, Y=±385…393, Z=202…238 | **2× M8/bracket (tổng 8), lỗ Ø9,0 mm** tại X=±250, **Z=211 & 225**, trục Y xuyên bản ốp | Thành RHS dày 1,5 mm; draft đã mô hình **8× rivet-nut M8** (vòng đồng thau/thép SS304 R6,5 ngoài/R4,0 trong, dài6 mm) bên trong hộp tại Y=±377,5…383,5. Phải khoan thủng vách RHS Ø9,0 khi chế tạo; dùng rivet-nut M8 A2 hoặc thay bằng backing SS304 2–3 mm + nyloc bên trong hộp; tránh vặn quá lực làm móp vách1,5 mm. |
| 4 Carrier bracket → frame plate xích `track_unit_light` | X=±250; chân kẹp Y=±363,5…369, Z=110…142 | **2× M6/bracket (tổng 8), lỗ Ø6,5 mm** tại X=±250, **Z=113 & 125**, trục Y | Frame plate dày2 mm; draft mô hình **8× weld-nut M6** (R5,0 ngoài/R3,2 trong, dài5 mm) trên mặt trong frame tại Y=±(356,5…361,5). Vùng vật liệu frame tại X±250 là dải trên Z108…130 (lỗ nằm trọn Z109,75…128,25, không vào window Z56…108). Không khoan rỗng/không sát belt; kiểm tra ren/đai ốc hàn trước khi siết. |
| 2 Receiver funnel → front crossmember | Flange X=500…506, Y=±(57…93), Z=207…235 | **2× M6/funnel (tổng 4), lỗ Ø6,4 mm** tại Y=±(75±10), **Z=222**, trục X | Draft đã có lỗ trên flange; bổ sung **2× backing plate SS304 2 mm** bên trong crossmember RHS tại X=496,5…498,5, Y tâm±18, Z=207…235, có 2 lỗ Ø6,4 khớp flange. Phải khoan vách trước crossmember Ø6,4 (chưa cắt trong baseline); dùng rivet-nut M6 hoặc backing+nyloc phía sau để chịu mô-men dẫn hướng khi cone tỳ lệch tâm ±30 mm Y/±15 mm Z. |
| Bản mã đầu dock ↔ Cọc A / Tường B | Dock plate 4 mm X=711…715; post/wall flange 8 mm X=715…723; Y=±62, Z=270/385 | **4× M8 Ø9,0 mm** trên mỗi flange (đã có trong CAD); Cọc A base **4× Ø14 (M12)** tại X=712/794,Y=±64; Tường B plate **4× Ø12** tại Y=±110,Z=220/420 | Dùng bu-lông A2 + vòng đệm phẳng + nyloc; kiểm tra độ đồng phẳng/độ phẳng bề mặt flange 4 mm đầu dock (X=711…715) và flange 8 mm cọc/tường (X=715…723) trước khi siết; khe ghép phải khít, không vênh/bavia. Neo bê tông/tường vẫn `UNVERIFIED_CERT`. |

### 11.2 Model, part count & interference sau bổ sung

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `track_chassis_carrier_draft` | `191ac170-ebc0-5ee9-aac7-ba3c4faa081f` | **20** | 520×810×132 | **0** |
| `p6_robot_full_3drafts_with_carrier_draft` | `d8ce61d6-38c1-54c7-bd58-5715376be7aa` | **384** | 1.382×1.095×800 | **0** |
| `robot_dock_interface_draft` | `8594db11-2997-5fe3-ba55-840ce63d4561` | **4** | 48×225×47 | **0** |
| `p6_robot_full_3drafts_with_robot_dock_interface_draft` | `24290a3e-e536-5c7b-b488-725b5f27b0f7` | **368** | 1.386×1.088×800 | **0** |
| `p6_robot_full_3drafts_with_carrier_and_receiver_draft` | `157504ca-938e-5674-b4ac-2dac4fa508fa` | **388** | 1.386×1.095×800 | **0** |
| `p6_docked_post_dock_with_robot_dock_interface_draft` | `a28dff7c-cd28-59e6-8882-65f7f05c6589` | **384** | 1.556×1.088×800 | **0** |
| `p6_docked_post_dock_with_post_mount_and_receiver_draft` | `749d72b8-43b6-52e0-90f4-6732df5827ca` | **388** | 1.648×1.088×800 | **0** |
| `p6_docked_post_dock_with_wall_mount_and_receiver_draft` | `5d9ed9a0-0914-5885-8ed0-ce95924bd95b` | **389** | 1.664×1.088×800 | **0** |

- Carrier gồm: 4 bracket SS304 8 mm + 8 rivet-nut M8 + 8 weld-nut M6 = **20 part**.
- Receiver gồm: 2 funnel SS304 1,5 mm + 2 backing plate SS304 2 mm = **4 part**.
- Auto-fix trong đợt bổ sung: tách weld-nut M6 khỏi chồng (Z113/125, R5,0) và tách rivet-nut M8
  (Z211/225, R6,5) — sau đó **toàn bộ 24 model gate-check PASS, 0 interference**.

### 11.3 Khối lượng & CoG mới nhất

| Hạng mục | Giá trị |
|---|---:|
| Carrier CAD (4 bracket + 8 rivet-nut M8 + 8 weld-nut M6) | **0,5327 kg** (trước bổ sung 0,3847 kg) |
| Receiver CAD (2 funnel + 2 backing plate SS304 2 mm) | **0,2553 kg** (trước bổ sung 0,2254 kg) |
| P6 full 3 drafts trước carrier/receiver | 132,559 kg |
| **P6 CAD hiện tại (có carrier + receiver + hardware)** | **133,347 kg** |
| **CoG CAD** | **(−136,57; −15,10; 197,35) mm** |
| **Split CAD trái/phải** | **47,44 / 52,56%** |
| **Còn dư tới 140 kg (CAD)** | **6,653 kg** |
| **P6 dự kiến (allowance sensor 1,90 + underbody 2,30)** | **135,144 kg** |
| **CoG dự kiến** | **(−135,24; −14,91; 197,43) mm** |
| **Split dự kiến** | **47,47 / 52,53%** |
| **Còn dư dự kiến tới 140 kg** | **4,856 kg** |

- Dự kiến **135,144 kg ≤140 kg** — đạt trần cứng; dư **4,856 kg**, thấp hơn mục tiêu ưu tiên ≥5 kg
  **0,144 kg** do bổ sung retained hardware (rivet-nut/weld-nut/backing). Không có escalation vì không
  vượt 140 kg; nếu muốn khôi phục dư ≥5 kg phải giảm allowance hoặc tối ưu lại bracket/funnel ở vòng sau.
- Dock/cọc/tường **không cộng vào P6**; khối lượng riêng: đầu dock 4,057 kg; cọc A 5,9539 kg; tường B 8,2596 kg.
- Mô-men/độ võng/neo giữ như §10.6 (`PROVISIONAL_DFM`, không phải FEA; `PENDING_TEST`/`UNVERIFIED_CERT`).
  Rivet-nut M8 trên vách RHS 1,5 mm và weld-nut M6 trên frame 2 mm chưa có pull-out/torque test → `PENDING_TEST`.

### 11.4 Gate-check

- `draft/gate_check_p6.py` — **ALL CHECKS PASSED**: baseline CAD diff rỗng; 4 CSV header-only;
  HOLD/CLOSED; **24 model 0 interference**, kể cả carrier20/receiver4 và các assembly mới.
- **Không tự đóng HOLD/CLOSED; không sửa baseline; không threadlock trên POM/PA6-GF; không fake CSV.**

## 12. RÀ SOÁT CHỐT 82fa6e8 — lùi miệng funnel khỏi contact housing

### 12.1 Quyết định & thay đổi CAD

- **Vấn đề:** trong `82fa6e8`, `receiver_funnel_*` dừng tại X=544,5 trong khi dock contact housing PA6
  bắt đầu tại X=545,0 → khe danh nghĩa chỉ **0,5 mm**, có nguy cơ cạ khi robot pitch/roll trên nền bùn.
- **Đã xử lý trong draft:** lùi toàn bộ miệng funnel **2,5 mm** từ X=544,5 → **X=542,0**
  (throat X=531 giữ nguyên; backing/mount X=496,5…498,5 giữ nguyên).
  - **Khe mới tới dock contact housing X=545:** **3,0 mm** (tăng từ 0,5 mm lên 3,0 mm).
  - Miệng ngoài tại X=542: **75×47 mm**; lòng cavity tại X=542 xấp xỉ **71,0×43,5 mm**
    (half ≈35,5×21,7 mm) — vẫn đủ hình học bắt ±30 mm Y (30+4=34<35,5) và ±15 mm Z (15+4=19<21,7)
    với cone tip R4; nhỏ hơn mốc 72×44 cũ một chút do lùi miệng, cần xác nhận va chạm thực tế.
  - Hành trình pogo vẫn giữ thiết kế ≥12 mm; **không dùng giả thiết “pogo nén hết trước khi chạm”**
    để biện minh khe cũ — khe cứng đã được tăng độc lập lên 3,0 mm. Hành trình/lực pogo thực tế
    vẫn `PENDING_TEST`.
- Các khe khác không đổi: funnel max Z248,5 → dưới pogo pin Z258 **≥9,5 mm**; trên pad bottom Z250
  **≥1,5 mm**; cone tip R4 → khe hướng kính tại throat **2 mm**; U2/U3/U4/scraper/U1/U9 không đổi.

### 12.2 Kiểm tra lại & khối lượng

- `robot_dock_interface_draft` (4 part, 2 funnel + 2 backing): bounds **45,5×225×47 mm**
  (X=496,5…542,0); **0 interference**.
- Các assembly giảm 2 mm theo X: `p6_robot_full_3drafts_with_robot_dock_interface_draft` (368 part,
  1.384×1.088×800), `p6_robot_full_3drafts_with_carrier_and_receiver_draft` (388 part,
  1.384×1.095×800), `p6_docked_post_dock_with_robot_dock_interface_draft` (384 part, 1.556×1.088×800),
  `p6_docked_post_dock_with_post_mount_and_receiver_draft` (388 part, 1.648×1.088×800),
  `p6_docked_post_dock_with_wall_mount_and_receiver_draft` (389 part, 1.664×1.088×800) — tất cả **0 interference**.
- Gate-check mở rộng: **ALL CHECKS PASSED — 24 model 0 interference; baseline diff rỗng; 4 CSV header-only;
  HOLD/CLOSED**.

| Hạng mục | Trước (82fa6e8) | Sau khi lùi funnel |
|---|---:|---:|
| Receiver CAD (2 funnel + 2 backing) | 0,2553 kg | **0,2392 kg** |
| Carrier CAD (không đổi) | 0,5327 kg | **0,5327 kg** |
| **P6 CAD** | 133,347 kg | **133,331 kg** |
| **CoG CAD** | (−136,57; −15,10; 197,35) | **(−136,65; −15,11; 197,35) mm** |
| **Split CAD** | 47,44 / 52,56% | **47,44 / 52,56%** |
| **Dư CAD tới 140 kg** | 6,653 kg | **6,669 kg** |
| **P6 dự kiến (allowance)** | 135,144 kg | **135,128 kg** |
| **CoG dự kiến** | (−135,24; −14,91; 197,43) | **(−135,32; −14,92; 197,43) mm** |
| **Split dự kiến** | 47,47 / 52,53% | **47,47 / 52,53%** |
| **Dư dự kiến tới 140 kg** | 4,856 kg | **4,872 kg** |

- Không phát sinh chi tiết phụ; lùi miệng còn giảm nhẹ **0,0161 kg** (16,1 g). Dư dự kiến **4,872 kg**:
  đạt trần cứng ≤140 kg nhưng vẫn chớm dưới mốc ưu tiên 5 kg **0,128 kg** — chấp nhận ở giai đoạn draft,
  không thêm chi tiết phụ nếu chưa cắt giảm bù.
- **Không cộng dock/cọc/tường vào P6:** đầu dock 4,057 kg; cọc A 5,9539 kg; tường B 8,2596 kg.

### 12.3 Điểm mở để mở khóa Lô mẫu 001 (chưa thực hiện, cần quyết định/nguồn ngoài)

1. **Chốt Cọc A (5,9539 kg) hay Tường B (8,2596 kg)** để làm bản vẽ neo bê tông/tường thực tế — đây là
   quyết định hệ thống, chưa tự chọn thay người; cả hai vẫn 0 interference và cùng pattern 4×M8.
2. **Phản hồi DFM xưởng:** ARC #30 neck 0,203 mm; bend coupon 100 mm guard ring (K=0,33–0,38);
   xác nhận scraper revB + cấm threadlock trên POM — chưa có biên bản, không tự đóng.
3. **Test vật lý + nạp số đo thật vào 4 CSV (a)–(d) kèm `commit_sha`** — chưa chạy, CSV vẫn header-only;
   không tạo số đo giả. Chỉ sau bước này mới xét mở HOLD Lô mẫu 001.
4. Các kiểm tra vật lý khác vẫn `PENDING_TEST`/`UNVERIFIED_CERT`: độ mòn/lực pogo, va chạm pitch/roll funnel,
   pull-out rivet-nut/weld-nut, độ võng/lắc cọc/tường, neo bê tông, rung, cách ly 220 V/DC.

## 13. CẬP NHẬT CHỐT 3 QUYẾT ĐỊNH — Cọc A, inner carrier, rear flail

### 13.1 Cọc A là phương án chuẩn

- Chốt **Cọc A** (`dock_post_mount_draft`, SS304 60×60×3, flange 4×M8, base 10 mm 4×Ø14/M12,
  máng cáp hở có slot xả dưới locknut R12, khối lượng **5,9539 kg**). **Tường B** chỉ là tham chiếu.
- Bản ghép chuẩn mới: `p6_docked_post_a_full_drafts` (421 part, **0 interference**), dùng Cọc A và
  đầu dock 4,057 kg; không dùng Tường B, **không cộng dock/cọc vào P6**.
- Ghi chú bản vẽ neo bê tông & **bollard bảo vệ tách rời**:
  `draft/track-chassis-interface/POST_A_ANCHOR_BOLLARD_NOTES.md`. Neo M12 vào móng bê tông riêng/đúng
  kết cấu, không neo gạch rỗng; bollard có móng riêng, không hàn vào cọc/dock/robot, không chắn E-stop,
  LIFT, camera/LiDAR hay đường lùi. Kết cấu/neo/bollard `PROVISIONAL_DFM`/`UNVERIFIED_CERT`,
  độ võng/lắc thực `PENDING_TEST`.

### 13.2 Liên kết khung–xích mặt trong

- `track_chassis_carrier_draft` mới: **32 part**, **1,4935 kg**, bounds 310×739×102,5 mm, **0 interference**;
  **4 cụm L bracket SS304** tại X=0 và X=+250 (2/track). Pad bắt **mặt trong frame plate** bằng
  2×M6/bracket + 8× weld-nut M6 trong dải vật liệu đặc Z108…130. Riser inboard belt Y±198,5…203,5;
  lower link + gusset web dưới nhánh belt; top arm dài Z188…194 chạy trên belt, adapter riser Z193,5…200
  bắt **mặt dưới side rail Z200** bằng 2×M8/bracket (8×M8 A2), backing plate SS304 **3 mm** trong hộp
  + 8× nyloc M8. Không còn bracket vòng ngoài.
- Khe belt: top arm Z188…194 so belt top ~176,7 tại X=0 → **≈11,3 mm**; tại X=+250 ~163,2 → **≈24,8 mm**.
  Khe **1,2 mm Z198,8…200 giữ nguyên** (không chèn vào vệt belt).
- **U2:** riser Y±198,5…203,5 so U2 Y±194…197 → **1,5 mm**; belt inner edge Y205 → **1,5 mm**.
  **U3/U4:** center bay Y±168…192 so riser min 198,5 → **6,5 mm**; U1/U9 ngoài không còn bị quấn.
- **10 weld pad:** Y−330…−327; top arm Z188…194 → hở đứng **8,0 mm**; adapter/backing tránh theo Y;
  nyloc gần nhất tâm Y−346 R7,5 → mép −338,5 so pad −330 → **8,5 mm**. ARC #30/K-factor/scraper0,5
  không sửa.
- So carrier cũ: khối lượng 0,5327→**1,4935 kg** (+0,9608 kg) do gusset/backing/nyloc; đã giảm top arm
  còn 6 mm dày, X rộng20 mm; bù lại flail P3 nhẹ hơn baseline 1,1626 kg.

### 13.3 Rear cutter flail & alt 1 thanh cắt

- Model: `rear_cutter_flail_draft` (44 part, 15,0313 kg CAD, CoG −673,66;46,74;138,83; **0 interference**),
  `rear_cutter_single_bar_draft` (26 part, 11,956 kg CAD, **0 interference**).
- Cụm flail: rotor trục ngang Y tại X−700,Z75 (drum rỗng R36/R33 dài430; trục R12/R7; 12 flail hammer
  4×30×24 mm), 2 bearing plate SS3046 mm, motor ngang Y X−600,Z266, puly motor/rotor R30 (1:1), đai
  XZ rộng12 mm, tensioner idler POM R18 + tay SS304 + chốt, vỏ chắn văng/belt SS3041,5 mm ở Y262,5…264,
  chắn văng rubber trước/sau, deck top mới có slot đai; giữ deck skirt/lip/hanger/guard cũ để U5/U6 khớp.
  Không chạm U1–U9, bánh xích, scraper revB, E-stop, LIFT hay receiver; docked Cọc A 421 part **0 interference**.
- Single-bar alt: 1 trục đứng tâm (−690,0), 1 thanh cắt ngang dài220 mm + 2 swing blades, 1 đai từ motor
  baseline; so sánh khối lượng/CoG, không phải cấu hình chính (vùng cắt hẹp hơn).

### 13.4 Bảng khối lượng / CoG / split mới nhất

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| `p6_robot_full_3drafts` tham chiếu cũ (đĩa kép) | 132,559 | (−138,37; −15,13; 197,36) | 47,44 / 52,56 | 7,441 |
| `robot_dock_interface_draft` (chỉ receiver) | 0,2392 | (512,36; 0; 218,99) | — | — |
| **Full flail CAD** `p6_robot_full_drafts` | **133,129** | **(−130,85; −9,79; 196,30)** | **48,34 / 51,66** | **6,871** |
| **Full flail dự kiến** (allowance) | **134,926** | **(−129,60; −9,67; 196,39)** | **48,36 / 51,64** | **5,074** |
| **Alt 1 thanh cắt CAD** | **130,054** | **(−116,31; −15,42; 200,44)** | **47,39 / 52,61** | **9,946** |
| **Alt 1 thanh cắt dự kiến** | **131,851** | **(−115,23; −15,23; 200,48)** | **47,42 / 52,58** | **8,149** |

- Delta flail so `p6_robot_full_3drafts`: **+0,570 kg** CAD; CoG X **+7,52 mm**, Y **+5,34 mm**,
  Z **−1,06 mm**; split trái **+0,90 điểm %** (47,44→48,34%). Flail P3 15,0313 kg so baseline16,1939
  → **−1,1626 kg**; carrier +0,9608 kg; receiver giữ nguyên 0,2392 kg.
- Delta alt single-bar so full3drafts: **−2,505 kg**; CoG X +22,06, Y −0,29, Z +3,08 mm; split trái
  −0,05 điểm %; nhẹ hơn flail 3,075 kg nhưng vùng cắt chỉ 1 thanh ngang bán kính ~150 mm.
- **Ngân sách:** flail dự kiến **134,926 kg ≤140 kg**, dư **5,074 kg** (đạt mục tiêu ưu tiên ≥5 kg);
  alt dự kiến131,851 kg dư8,149 kg. Dock/cọc A 5,9539 kg + đầu dock4,057 kg **không cộng P6**.
- Tải đai/trục: mô-men/rpm motor thực, lực căng/trượt/nhiệt đai, quán tính/ly tâm flail, FEA/cân bằng
  động, mài mòn/rung/kẹt bùn **chưa kiểm** → `PENDING_TEST`; kết cấu/neo bê tông, cách ly 220V/DC,
  nối đất/dòng rò → `UNVERIFIED_CERT`. Không hàn/chốt threadlock trên POM/PA6-GF (idler POM dùng khóa cơ khí).

### 13.5 Artifact & gate-check

- Export mới: `draft/rear-cutter-flail/exports/{rear_cutter_flail_draft,rear_cutter_single_bar_draft,
  p6_robot_full_drafts,p6_docked_post_a_full_drafts,p6_robot_full_single_bar_alt_draft}.step/.stl`;
  carrier/inner assembly cập nhật trong `draft/track-chassis-interface/exports/` và
  `draft/robot-dock-interface/exports/`; báo cáo chi tiết `draft/rear-cutter-flail/CAD_REPORT.md`.
- `draft/gate_check_p6.py` bổ sung 5 model flail/alt; **ALL CHECKS PASSED** trên toàn bộ model — 0 interference;
  baseline CAD diff rỗng; 4 CSV header-only; HOLD/CLOSED. **Không ESCALATE_HUMAN_REQUIRED**:
  tất cả 0 interference, P6 dự kiến 134,926 kg ≤140 kg, guardrails đạt.

## 14. NÂNG CẤP Cụm liên kết khung–xích — U cradle liền & common backing bar

### 14.1 Geometry mới

- Thay 4 inner L bracket rời bằng **2 U cradle SS304 liền** (`integrated_cradle_left/right_SS304_U`),
  1 chiếc mỗi track, trải dài **X=−30…280**, hợp nhất 2 trạm X=0 và X=+250 (không còn bracket rời).
  Mỗi bên gồm: 2 pad M8 X±20 trên mặt trong frame plate; 2 lower link Y±(202…226,5), Z128…134;
  riser **3 mm** Y±(202…205), Z130…200 (do hành lang U2–belt chỉ rộng8 mm); 2 gusset web
  Y±(203,5…220,5), Z134…145; 2 top arm **5 mm** X±12, Y±(202…366), Z189…194;
  2 adapter riser Z193,5…200 bắt mặt dưới side rail; **box tie** 20×10×1,5 mm chạy X−30…280,
  Y±202…222, Z188…198 nối hai trạm thành một bệ kẹp liền.
- **Chuẩn hóa 1 cỡ bu-lông M8 A2**:
  - **8× M8 A2** xuyên pad + frame plate2 mm vào **8× weld-nut M8** mặt ngoài frame Y±(228,5…234,5),
    tại X=0/250±10, Z119, lỗ Ø9; đúng vùng vật liệu đặc Z108…130.
  - **8× M8 A2** xuyên top arm/adapter + vách đáy RHS1,5 mm + **2 common backing bar SS304 4 mm**
    (mỗi bên dài X−30…280, Y±342…366, Z201,5…205,5) + **8× nyloc M8** phía trên; lỗ Ø9 tại
    X=0/250, Y=±346/362.
  - **Không còn M6/weld-nut M6**, không còn 4 backing plate rời; tất cả là M8 A2 + nyloc/weld-nut,
    tiếp cận bằng cờ-lê/đầu tuýp M8 từ mặt dưới hộp và mặt ngoài frame; backing bar chung giúp giữ
    lực siết đồng đều, tránh móp vách RHS1,5 mm.
- Ghi chú khoan/lắp/mô-men tham chiếu: `draft/track-chassis-interface/MACHINING_HOLES_TORQUE_NOTES.md`
  (M8 A2 ≈18–25 N·m tham chiếu; M12 neo ≈60–100 N·m tham chiếu — chỉ lập SOP, `PENDING_TEST`).

### 14.2 Khe hở & vùng cấm

- **U2:** bracket min |Y|=202 so U2 max197 → **5,0 mm** (tăng từ1,5 mm); gusset min203,5 →6,5 mm;
  tie beam min202 →5 mm; đạt yêu cầu tối thiểu5 mm.
- **U3/U4:** center bay Y±168…192 → tie/riser min202 → **10,0 mm**.
- **Belt:** riser Y≤205 chạm biên trong belt ở mặt phẳng Y=205 (0 chồng thể tích; CAD 0 interference);
  tie beam đáy Z188 so belt top tại X−30≈179,5 → **8,5 mm**, tại X0≈176,7 →11,3 mm, X+250≈163,2
  →24,8 mm; top arm đáy Z189 → hở ≥9,3 mm. Giữ khe **1,2 mm Z198,8…200** (không chèn belt).
- **10 weld pad:** top arm Z189…194 so pad bottom Z202 → **8,0 mm**; common backing bar Y±342…366
  so pad Y−330…−327 → ≥12 mm; nyloc gần nhất tâm Y−346 R7,5 → mép −338,5 → **8,5 mm**.
  Không sửa ARC #30/K-factor/scraper0,5.
- **U1/U9** ngoài không còn bị quấn; E-Stop/LIFT/receiver/guard/funnel giữ nguyên khe cứng
  receiver–housing 3,0 mm; 0 interference toàn ma trận.
- **Carrier mới:** **28 part** = 2 U cradle + 2 common backing bar + 8 nyloc M8 + 8 frame bolt M8 +
  8 frame weld-nut M8; mass **2,1791 kg**, CoG(125;0;179,14) mm, bounds310×739×103,5 mm; **0 interference**.
  So bản8d4ddb9 (1,4935 kg) **+0,6856 kg**; U2 gap1,5→5 mm.

### 14.3 Giảm bù flail & bảng khối lượng cuối

- Để bù thép tăng ở cradle, tối ưu trong draft flail (giữ nguyên tính năng, nhãn `PROVISIONAL_DFM`):
  drum rỗng R36/R33→**R36/R33,5 (2,5 mm)**; bearing plate SS3046→**4 mm**; vỏ chặn belt
  SS3041,5→**1,0 mm**; chắn văng rubber6→**4 mm**; giữ motor/puly R30, tensioner POM R18, flail12 quả.
  Flail P3: **14,1542 kg** (từ15,0313 kg; **−0,8771 kg**), CoG(−672,19;45,72;141,28) mm, **0 interference**;
  so baseline P3 16,1939 → **−2,0397 kg**.
- Net so 8d4ddb9: carrier +0,6856, flail −0,8771 → **−0,1915 kg**; P6 dự kiến dư tăng từ5,074 lên**5,266 kg**.

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| 8d4ddb9 full flail CAD (tham chiếu) | 133,129 | (−130,85; −9,79; 196,30) | 48,34 / 51,66 | 6,871 |
| **Full flail CAD hiện tại** `p6_robot_full_drafts` | **132,937** | **(−125,79; −10,22; 196,93)** | **48,27 / 51,73** | **7,063** |
| **Full flail dự kiến** (allowance) | **134,734** | **(−124,61; −10,10; 197,02)** | **48,29 / 51,71** | **5,266** |
| **Alt 1 thanh cắt CAD** | **130,740** | **(−115,04; −15,34; 200,41)** | **47,40 / 52,60** | **9,260** |
| **Alt 1 thanh cắt dự kiến** | **132,537** | **(−113,98; −15,15; 200,45)** | **47,43 / 52,57** | **7,463** |

- Delta so 8d4ddb9: full flail CAD/design **−0,192 kg**; CoG CAD ΔX **+5,06 mm**, ΔY **−0,43 mm**,
  ΔZ **+0,63 mm**; split trái **−0,07 điểm %** (48,34→48,27%). Alt 1 thanh cắt tăng +0,686 kg do cradle
  nhưng vẫn nhẹ hơn flail2,197 kg; alt dự kiến dư7,463 kg.
- **Cọc A 5,9539 kg + đầu dock4,057 kg không cộng P6**; docked Cọc A full **417 part, 0 interference**.
- **Không ESCALATE_HUMAN_REQUIRED:** tất cả0 interference; P6 dự kiến134,734 kg ≤140 kg, dư5,266 kg ≥5 kg;
  guardrails đạt. Pull-out/torque/rung/kẹt bùn liên kết U cradle: `PENDING_TEST`; kết cấu/neo/cách ly:
  `UNVERIFIED_CERT`; HOLD/CLOSED giữ nguyên.

### 14.4 Artifact cập nhật

- `draft/track-chassis-interface/exports/track_chassis_carrier_draft.step/.stl` — U cradle 28 part.
- `draft/track-chassis-interface/exports/p6_robot_full_3drafts_with_carrier_draft.step/.stl`.
- `draft/rear-cutter-flail/exports/p6_robot_full_drafts.step/.stl` — full trục băm, 397 part.
- `draft/rear-cutter-flail/exports/p6_docked_post_a_full_drafts.step/.stl` — full + Cọc A, 417 part.
- `draft/rear-cutter-flail/exports/p6_robot_full_single_bar_alt_draft.step/.stl` — alt 1 thanh cắt.
- Ghi chú khoan/mô-men: `draft/track-chassis-interface/MACHINING_HOLES_TORQUE_NOTES.md`.
- Gate-check: **ALL CHECKS PASSED**; baseline diff rỗng; 4 CSV header-only; HOLD/CLOSED.

## 15. PLAN A — Thu hẹp khung gầm, liên kết trực tiếp vách trong & guard thấp

### 15.1 Model & artifact

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `narrow_frame_chassis_draft` | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 93 | 1.060×770×132 | **0** |
| `sensor_guard_low_draft` | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25×180×300 | **0** |
| `p6_robot_narrow_frame_full_drafts` | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **417** | 1.384×1.088×800 | **0** |
| `p6_docked_post_a_narrow_frame_full_drafts` | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **437** | 1.648×1.088×800 | **0** |

- Script: `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`;
  báo cáo chi tiết `draft/narrow-frame-inner-rails/CAD_REPORT.md`;
  export STEP/STL trong `draft/narrow-frame-inner-rails/exports/`.
- Gate-check mở rộng thêm 4 model Plan A: **ALL CHECKS PASSED**; toàn bộ model cũ vẫn 0 interference;
  baseline diff rỗng; 4 CSV header-only; HOLD/CLOSED.

### 15.2 Khung thu hẹp + liên kết vách trong

- Side rail mới **RHS 40×30×2.5 SS304**, trái Y=205…245, phải Y=−245…−205, Z200…230, X−500…500.
  Khoảng cách giữa hai rail trong **410 mm** (cũ ~660), rộng ngoài hai rail **490 mm** (cũ ~770);
  chiều rộng tổng robot vẫn ~1.088 mm do bánh xích/U1.
- **U2 gap:** rail mép trong Y205 so U2 max Y197 → **8 mm**; cheek riser Y202…205 so U2 → **5 mm**;
  U3/U4 center bay Y±168…192 so rail → **13 mm**; khe belt 1,2 mm Z198.8…200 giữ nguyên; 0 interference.
- **Inner-wall cheek** thay U cradle: 2 cheek/bên tại **X=−30 và X=+270**; pad X±20 trên mặt trong
  frame plate Y±(222…226.5),Z108…134; foot Y±(202…226.5),Z128…134; riser Y±(202…205),Z130…230;
  gusset dưới belt Y±(205…220.5),Z134…145.
- **Đồng bộ 16× M8 A2** (không còn M6): 8× M8 pad/frame + weld-nut M8 mặt ngoài frame;
  8× M8 xuyên riser + vách trong rail + **2 common backing bar SS304 4 mm** trong rail + 8 nyloc M8.
  Lỗ Ø9; đã cắt lỗ vách rail trong draft; backing bar X−60…300; các lỗ đều truy cập từ phía trong.
- **Cradles/weld pad:** top plate SS304 Z230…232 giữ battery/control đáy Z232; 6 battery + 4 control
  weld pad đặt lại trên mặt ngoài rail phải Y−248…−245,Z202…230; gân ngoài Y−325…−248, gân trong
  Y−205…−80; battery/control giữ nguyên vị trí; tray B1–B7 CAD 0 interference; khe thực tray–pad ≥8mm
  kiểm thực tế `PENDING_TEST`.
- **Outriggers:** front/rear outboard beams X±470…500,Y±245…385,Z200…240; front LIFT shelves
  X405…470,Y±245…385,Z235…240; rear LIFT shelves X−470…−405,Y±340…385,Z235…240 (tránh control box);
  giữ nguyên E-Stop X≈490,Y±360,Z240 và LIFT X±430,Y±360,Z240; P3/P4 mower mounts mở về Y±235…300
  tại X−540…−500, drop X−560…−540; CAD 0 interference với full/P3 flail/dock.

### 15.3 Guard trước mới — thấp, hở

- Thay `sensor_front_guard_bar` (tấm đặc X500…508,Y±90,Z300…660, **4,0435 kg**) bằng
  **`sensor_guard_low_draft`**: 2 upright SS304 X500…508,Y±(82…90),**Z300…500**; 3 crossbar
  X500…508,Y−82…82 tại Z300…306, Z397…402, Z494…500; **0,4195 kg** → giảm **3,624 kg**,
  chiều cao giảm **160 mm**.
- Bổ sung `camera_pad_support_bracket_SS304` X495…520,Y±25,Z596…600 dưới camera pad Z600…603;
  giữ nguyên camera pad; FOV/bảo vệ LiDAR/độ cứng guard hở → `PENDING_TEST`; 0 interference.

### 15.4 Khối lượng, CoG, split — delta so 7616267

| Hạng mục | kg | Ghi chú |
|---|---:|---|
| Chassis cũ | 12,6762 | thay |
| **Chassis thu hẹp mới + cheeks + outriggers + cradles** | **17,4694** | 93 part |
| U cradle cũ | 2,1791 | bỏ |
| Guard cũ | 4,0435 | thay |
| **Guard thấp mới** | **0,4195** | 6 part |
| **Net delta** | **−1,0099** | +4,7932 −2,1791 −3,6240 |

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| `7616267` full flail (tham chiếu) | 132,937 | (−125,79; −10,22; 196,93) | 48,27 / 51,73 | 7,063 |
| **Plan A full CAD** | **131,927** | **(−136,98; −8,52; 190,23)** | **48,56 / 51,44** | **8,073** |
| **Plan A dự kiến** (allowance) | **133,724** | **(−135,64; −8,42; 190,40)** | **48,57 / 51,43** | **6,276** |

- Delta vs `7616267`: CAD/design **−1,010 kg**; CoG ΔX **−11,19 mm**, ΔY **+1,70 mm**, ΔZ **−6,70 mm**;
  split trái **+0,29 điểm %** (48,27→48,56%). Dự kiến **133,724 kg ≤140**, dư **6,276 kg ≥5 kg**;
  Cọc A 5,9539 kg + dock 4,057 kg không cộng P6.
- **Không ESCALATE_HUMAN_REQUIRED:** tất cả 0 interference, P6 dự kiến133,724 kg ≤140 kg, guardrails đạt.
- **Nhãn:** `PROVISIONAL_DFM` geometry mới; `PENDING_TEST` pull-out/torque/rung/kẹt bùn, độ võng/xoắn
  khung/outrigger, FOV/guard thấp, tải đai/trục; `UNVERIFIED_CERT` kết cấu/neo/cách ly điện.
  **HOLD/CLOSED giữ nguyên.**

## 16. CẬP NHẬT THEO GÓP Ý — U2/U3/U4, tăng cheek, sàn gầm, harness/outrigger/left arm

### 16.1 Chức năng U2/U3/U4 & liên kết mới

- **U2_inner_mudflap_HDPE3_left/right:** tấm hắt bùn HDPE3 phía trong belt, ngăn bùn/đất văng từ
  bánh xích vào khoang giữa. Nay được **3 clamp U-channel SS304/bên** tại X=−300,−150,+100 kẹp mép
  trên HDPE (M5 xuyên thanh kẹp phía trên mép U2, không khoan U2), tay nối vào hanger SS304 áp vách
  trong rail mới Y205. U2 gap tới riser **≥5 mm**.
- **U3_gutter_wall_left_a/b, right_a/b + bottom:** thành/đáy máng hở thu nước-bùn khoang giữa
  Y±168…192; nay có **3 tay đỡ SS304/bên** tại X=−300,−150,+100, Y188…205,Z146…150 tựa đáy U3 Z150,
  nối hanger vách rail; không bịt máng, không chạm U2.
- **U4_crossdrain_bottom_SS304 + outlet lips:** máng ngang thu/xả cuối X150…190,Y±192,Z138…150;
  nay có **2 bracket SS304** tại X170…180 (mỗi bên) tựa mặt ngoài lip Y192,Z141…143 và bắt lên
  vách rail; tránh U2 top Z140 1 mm.
- **Không sửa hình học U2/U3/U4**; chỉ thêm liên kết mới. 0 interference toàn bộ.

### 16.2 Tăng cứng khung–xích

- **3 inner-wall cheek/bên** (6 tổng) tại X=−30 (X±20), **X=200 (X±15)**, X=270 (X±20); mỗi cheek
  2×M8 vào frame plate + 2×M8 vào vách rail → **24× M8 A2** (12+12), backing bar SS304 4 mm chung
  mỗi bên + nyloc M8; không còn M6.
- Gusset web Z134…147; pad/foot/riser giữ tiếp xúc; riser 3 mm do hành lang U2–belt chỉ còn 8 mm
  (Y197…205) — đã bù bằng thêm cheek, gusset, rail RHS40×30×2.5, common backing bar.
- **Sàn gầm:** `narrow_chassis_floor_belly_pan_SS304_0_8mm` X−470…470,Y−185…185,Z199.2…200, SS304
  0,8 mm, 4 cửa thăm Y±152; tựa đáy crossmember Z200; ≈1,21 kg; chống trượt/rung `PENDING_TEST`.

### 16.3 Reroute harness & phân tích part liên quan

- Bỏ harness/clamp cũ ở Y±360/Z290; harness mới:
  - **24V trái + IMU/RTK** (`narrow_harness_24V_left_with_IMU_RTK_branches`, OD8): bulkhead →
    X−482/Z270 → dọc **rail trái Y230,Z270** → X455 → E-Stop trái Y360/Z270→264; IMU branch
    X−482,Y0,Z270→265; RTK branch nâng **Z294** tại X−330 để vượt signal, down connector Z264.
  - **signal phải** (`narrow_harness_signal_right_OD6`, OD6): bulkhead → X−492/Z270 (trên IMU gap6)
    → **rail trái Y215,Z282** → X455 → E-Stop phải Y−360/Z282→264. Không chạy Y−225 vì rail phải bị
    battery/control chiếm; không dùng corridor Y−360 cũ vì không còn rail.
  - Clamp POM trên rail trái X=−200,50,300: 24V Y230/Z270 (R4.2…7), signal Y215/Z282 (R3.2…6);
    posts SS304 từ rail top Z230; rear clamp trái X−482,Y120,Z270, phải X−492,Y60,Z270.
    Signal và RTK đã tách cao độ; IMU/battery/control/connector 0 interference.
- **`narrow_front_outrigger_beam_left_SS304`**: outrigger phụ X470…500,Y245…385,Z200…240 bắt mặt
  ngoài rail trái Y245 và front crossmember; đỡ E-Stop trái + front LIFT shelf/gusset; harness mới ở
  X455/Y230-215 trước beam X470 nên không cản; 0 interference; kiểm mô-men/lắc thực `PENDING_TEST`.
- **P4 left arm / P3 hangers:** mower arms/drops mở về Y235…300 tại X−540…−500/X−560…−540 để bắt đầu
  sau rail mới; P4/P3/U5/U6/flail giữ nguyên, 0 interference; tải/khe thao tác `PENDING_TEST`.

### 16.4 Khối lượng & CoG mới nhất

| Hạng mục | kg | Ghi chú |
|---|---:|---|
| `narrow_frame_chassis_draft` | **18,7322** | 126 part (trước17,4694/93 part → +1,2628) |
| Harness/clamp mới | 0,2385 | trước0,2260 → +0,0125 |
| **Full CAD Plan A** | **133,202** | so Plan A trước +1,275; so7616267 +0,265 |
| **Full dự kiến** (allowance) | **134,999** | dư **5,001 kg** |

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| 7616267 full flail | 132,937 | (−125,79; −10,22; 196,93) | 48,27 / 51,73 | 7,063 |
| Plan A trước góp ý | 131,927 | (−136,98; −8,52; 190,23) | 48,56 / 51,44 | 8,073 |
| **Plan A hiện tại CAD** | **133,202** | **(−135,07; −7,08; 189,78)** | **48,80 / 51,20** | **6,798** |
| **Plan A hiện tại dự kiến** | **134,999** | **(−133,76; −7,00; 189,96)** | **48,81 / 51,19** | **5,001** |

- Delta so Plan A trước: +1,275 kg; CoG ΔX+1,91,ΔY+1,44,ΔZ−0,45 mm; split trái +0,24 điểm %.
- Delta so7616267: +0,265 kg; CoG ΔX−9,28,ΔY+3,14,ΔZ−7,15 mm; split trái +0,53 điểm %.
- Tối ưu bù: top plate cradles 2→1,5 mm SS304, floor1,0→0,8 mm, cửa thăm Y±152; vẫn đạt dư
  **5,001 kg** (sát ngưỡng 5 kg). Models: chassis126 part, full **450 part**, docked Cọc A **470 part**,
  **0 interference**; gate **ALL CHECKS PASSED**; Cọc A5,9539 kg không cộng P6.
- **Nhãn:** geometry mới `PROVISIONAL_DFM`; clamp M5 U2, pull-out/torque/rung, sàn/chống trượt,
  harness clamp/bend, outrigger, guard/FOV `PENDING_TEST`; kết cấu/neo/cách ly `UNVERIFIED_CERT`.
  **HOLD/CLOSED giữ nguyên; không ESCALATE_HUMAN_REQUIRED.**

## 17. LOWER LADDER FRAME thay inner-wall cheek

- **Lower frame SS304:** 2 side rail RHS40×30×2.5, X−330…148, Y±(146…186), Z119…149;
  4 crossmember Y±146,Z119…149 tại X rear −330…−300, mid1 −100…−70, mid2 30…60, front118…148.
- **Track arms trực tiếp:** 6 arm (3 mỗi bên) tại X=−240,0,+60: pad Y±(222…226.5),Z108…141;
  tay Y±(186…226.5),Z141…149; 12× M8 A2 + weld-nut M8 ngoài frame plate; lỗ Ø9; khe U2 top 1 mm,
  U3 bottom 1 mm; khung dừng X148, U4 X150…190 nên hở 2 mm.
- **6 trụ thép hộp:** vertical RHS SS304 30×18×2.5 tại X−240,0,60, Y±(148…166),Z149…200;
  top arm RHS Y±(148…205),Z200…215 bắt vách trong rail trên Y±205.
- **Cheek cũ:** toàn bộ `narrow_inner_wall_cheek_*`, cheek bolt/nyloc, common backing bar, frame
  weld-nut/bolt bị loại khỏi model; sàn 0,8 mm khoét 6 cửa tránh trụ; U2/U3/U4 supports giữ.
- **Model/artifact:** `narrow_frame_chassis_draft` **118 part**;
  `p6_robot_narrow_frame_full_drafts` **442 part**; `p6_docked_post_a_narrow_frame_full_drafts`
  **462 part**; **0 interference**; gate **ALL CHECKS PASSED**.

| Hạng mục | Giá trị |
|---|---:|
| Chassis trước (308bddc) | 18,7322 kg |
| **Chassis lower-frame** | **22,7905 kg** (lower frame ~5,93 kg) |
| **Full CAD** | **137,260 kg** |
| **Full dự kiến** | **139,057 kg** |
| **Dư 140 kg** | **0,943 kg** (≤140, **chưa đạt ưu tiên ≥5 kg**) |
| **CoG CAD** | **(−136,01; −6,87; 188,07) mm**; split **48,84 / 51,16%** |
| **CoG dự kiến** | **(−134,73; −6,80; 188,26) mm**; split **48,85 / 51,15%** |

- Delta so308bddc: **+4,058 kg**; CoG ΔX −0,94, ΔY +0,21, ΔZ −1,71 mm; split trái +0,04 điểm %.
- **Plan A relocation** (battery/tray/control +125, E-stop/LIFT +140, mower mount inboard) đã thử nhưng
  va chạm P5 sensor guard base/RTK/B2 stop/B1–B3 tray/control wall/flail motor guard; P4 dời vào chạm
  guard nên **chưa đưa vào commit này**. Giữ outriggers hiện tại; cần pass riêng di dời P5/tray/control,
  cắt giảm khối lượng (dư còn 0,943 kg) và cân bằng CoG.
- Lower frame/posts/arms `PROVISIONAL_DFM`; uốn/xoắn/mỏi/pull-out/torque/rung/kẹt bùn `PENDING_TEST`;
  kết cấu/neo bê tông/cách ly `UNVERIFIED_CERT`; **HOLD/CLOSED giữ nguyên**.

## 18. BỎ SÀN GẦM & GỠ GỐI U2/U3/U4

- Đã xoá `narrow_chassis_floor_belly_pan_SS304_0_8mm` khỏi code/model/export.
- Đã xoá 6× `U2_clamp_U3_support_*` + 6× `U2_clamp_bolt_M5_*` + 2× `U4_crossdrain_support_*`.
  U2 inner mudflap quay lại không có giá đỡ; U3/U4 không còn bracket (U3 bottom150 so lower rail top149
  hở 1 mm, không tiếp xúc; U4 X150…190 nằm ngoài lower frame kết thúc X148). Cần giá đỡ khác nếu
  vận hành thực → `PENDING_TEST`/chưa đủ liên kết.
- Model: chassis **103 part**, full **427 part**, docked **447 part**, **0 interference**, gate PASS.
- Khối lượng: chassis 21,2215 kg; full CAD **135,691 kg**; dự kiến **137,488 kg**, dư **2,512 kg**;
  CoG CAD (−137,47;−6,95;188,15) mm, split48,82/51,18%; dự kiến (−136,15;−6,87;188,34) mm,
  split48,84/51,16%.
- **Lower frame nhỏ hơn upper:** upper nằm trên belt Y±205…245,Z200…230,X−500…500; lower phải nằm
  trong khoang giữa Y±146…186,Z119…149,X−330…148 để tránh belt, U2, U3 và U4 (U4 X150…190,Z138…139.2).
  Không thể ngang bằng hoàn toàn; kéo dài xuống dưới U4 sẽ tăng ~2–3 kg, vượt ngân sách còn2,512 kg
  nếu chưa giảm wall/thiết kế lại. Chưa thực hiện ngang bằng trong bản này.

## 19. BỎ MUDFLAP & U-CHANNEL BẮT TRỰC TIẾP KHUNG BÁNH XÍCH

- **Bỏ:** `U1_outer_mudflap_HDPE3_left/right`, `U2_inner_mudflap_HDPE3_left/right`, 8×
  `U9_outer_flap_clip_*`. Giữ U3/U4 (máng) và U5–U8 (deflector/cover P3/scraper) — không phải mudflap.
- **Bỏ 6× `lower_frame_track_arm_left/right_1..3_SS304`** (và bolt/weld-nut cũ); thay bằng
  **6× `lower_frame_U_channel_track_left/right_1..3_SS304_60x30x5`** tại X=−235,−85,+45 (tim
  crossmember rear/mid1/mid2):
  - U-profile 60×30×5 SS304, lòng mở dưới, thân Y±(186…226.5), Z119…149; end plate Y±222…226.5
    áp mặt trong frame plate bánh xích.
  - **12× M8 A2** (2 mỗi U) + weld-nut M8 mặt ngoài frame plate; lỗ Ø9 tại X=xc±15,Z122
    trong dải vật liệu đặc Z108…130; tránh cửa sổ và lỗ sprocket.
  - U bắt đầu tại mặt ngoài lower side rail Y±186 (không xuyên qua rail), thẳng tim crossmember:
    đường lực crossmember→rail→U→M8→frame plate bánh xích; không còn cần track-arm mỏng. Muốn U bắt
    trực tiếp vào đầu crossmember mà không qua rail phải notch rail — chưa thực hiện.
- **Model:** chassis **103 part**, full **415 part**, docked **435 part**, **0 interference**, gate PASS;
  full bounds 1.384×1.075×800 mm (bỏ mudflap ngoài làm giảm 13 mm bề rộng).
- **Khối lượng:** chassis21,8775 kg; full CAD **136,347 kg**; dự kiến **138,144 kg**, dư **1,856 kg**;
  CoG CAD (−137,21;−6,92;187,91) mm, split48,83/51,17%; dự kiến (−135,90;−6,84;188,10) mm,
  split48,84/51,16%. U-channel/M8/hàn rail-U `PROVISIONAL_DFM`; torque/pull-out/rung/mỏi `PENDING_TEST`.

## 20. GIẢM WALL UPPER RAILS 2.5 → 1.5 mm (giữ hình học)

- Upper rails: `narrow_side_rail_left/right_RHS40x30x1_5_SS304`; outer envelope giữ X−500…500,
  Y±(205…245), Z200…230, RHS40×30; không khoét lỗ, không đổi vị trí cradle/outrigger/shelf/harness.
- Lý do: lower ladder frame + trụ hộp đã nhận phản lực track/va đập trực tiếp qua U-channel/M8;
  upper rails chỉ còn tải battery/control, outriggers/P4/P3 mounts, shelves, harness, trụ hộp.
- **Hiệu quả:** chassis 21,8775 → **19,9109 kg** (−1,9666); full CAD **134,380 kg**; dự kiến
  **136,177 kg** (dư **3,823 kg**); CoG CAD **(−139,22;−7,02;187,51) mm**, split **48,81/51,19%**;
  dự kiến **(−137,87;−6,94;187,72) mm**, split **48,82/51,18%**.
- Model: chassis103, full415, docked435, **0 interference**, gate PASS.
- Rủi ro: wall1.5 mỏng tại weld cradle/outrigger/P4/shelf/harness; chưa thêm doubler; FEA/static/mỏi/
  rung thực tế `PENDING_TEST`. Nếu cần doubler SS304 2 mm cục bộ, khối lượng tăng lại một phần.
  Lower frame/U-channel/guard/mudflap-removal giữ như bản 2e43218; **HOLD/CLOSED**.

## 21. THÉP CARBON MẠ KẼM CHO KHUNG GẦM

- Vật liệu `CarbonSteel_Galvanized_Zn_DX51D` (DX51D/SGCC-class carbon steel, galvanized; density
  7850 kg/m³, family mild_steel) áp dụng cho **49 part kết cấu chassis**: upper rails RHS40×30×1.5,
  upper crossmembers, lower rails/crossmembers, 6 U-channel + end plates, cradles/ribs/weld pads,
  outriggers/shelves/gussets, mower mounts, P4 pivot support, 6 box posts/top arms, U-channel track
  connections. Guard/cảm biến vẫn SS304.
- Fasteners 12× M8 + weld-nut vẫn A2/SS304 (0,1695 kg trong chassis); nhãn kết cấu `_GalvCarbon`.
- Hình học giữ nguyên; **chassis 19,7637 kg**; full CAD **134,233 kg**; dự kiến **136,030 kg**
  (dư **3,970 kg**); CoG CAD **(−139,39;−7,01;187,51) mm**, split **48,81/51,19%**; dự kiến
  **(−138,04;−6,94;187,71) mm**, split **48,82/51,18%**.
- Model chassis103/full415/docked435, **0 interference**, gate PASS. Chưa mô phỏng lớp kẽm; hàn kẽm
  cần hút khói/làm sạch/sơn phục hồi, bảo vệ ren/cạnh cắt, tránh galvanic với inox; salt-spray/coating/
  mỏi hàn `PENDING_TEST`; kết cấu/neo `UNVERIFIED_CERT`. **HOLD/CLOSED giữ nguyên**.

## 22. GIẢM UPPER MID CROSSMEMBER 3 → 2

- Bỏ `narrow_crossmember_mid_3_GalvCarbon` (X360…390) khỏi upper ladder; giữ mid_1 X−130…−100,
  mid_2 X145…175 + front/rear; lower frame giữ đủ 4 crossmember riêng.
- Model chassis **102 part**, full **414 part**, docked **434 part**, **0 interference**, gate PASS.
- Chassis **19,2327 kg** (−0,5310); full CAD **133,702 kg**; dự kiến **135,499 kg** (dư **4,501 kg**);
  CoG CAD **(−141,43;−7,04;187,41) mm**, split **48,81/51,19%**; dự kiến **(−140,05;−6,96;187,61) mm**,
  split **48,82/51,18%**.
- Giảm độ cứng xoắn upper ladder vùng X360…390; kiểm rung/xoắn/mỏi thực tế `PENDING_TEST`.
  **HOLD/CLOSED giữ nguyên**.

## 23. H-FRAME VỚI TRỤ THÉP VUÔNG RHS20×20×2.5

- Upper rails RHS40×30×1.5 GalvCarbon (Y±205…245,Z200…230,X−500…500); lower rails RHS40×30×2.5
  GalvCarbon (Y±146…186,Z119…149,X−330…148); 4 lower crossmembers; 6 U-channel GalvCarbon 60×30×5 +
  12× M8 A2/weld-nut nối lower frame trực tiếp vào inner frame plate bánh xích.
- Thay trụ hộp chữ nhật 30×18 bằng **6 trụ vuông RHS20×20×2.5** (X−240,0,+60, Y±148…168,Z149…200)
  + **6 tay vuông RHS20×20×2.5** (Y±148…205,Z200…220) bắt vách upper rail. Tổng 12 part, 0,888 kg.
- Không thể đặt trụ thẳng dưới upper rail tại Y±205…245 vì belt chiếm Y±205…385,Z~130…199; trụ nằm
  trong lòng lower rail inboard belt, tay vuông vượt đỉnh belt tại Z200…220 — đây là H-frame khả thi
  với hành lang hiện tại.
- Model chassis **102**, full **414**, docked **434**, **0 interference**, gate PASS. Chassis
  **19,0695 kg**; full CAD **133,539 kg**; dự kiến **135,336 kg** (dư **4,664 kg**); CoG CAD
  **(−141,53;−7,05;187,42) mm**, split **48,81/51,19%**; dự kiến **(−140,14;−6,97;187,62) mm**,
  split **48,82/51,18%**.
- Trụ vuông mảnh: kiểm buckling/mỏi chân hàn/xoắn/rung `PENDING_TEST`; kết cấu/neo `UNVERIFIED_CERT`.
  **HOLD/CLOSED giữ nguyên**.

## 24. WP1+WP2 — TRACK BOX FRAME + LOWER RAIL HÀN TRỰC TIẾP

- Track frame mới (thép carbon mạ kẽm): 2 long rails RHS20×40×2 X−315…335, localY±60…80,Z40…80;
  4 cross tubes RHS20×20×2 tại X−280,−100,+100,+280; weld seat RHS40×39×2 Z80…119,
  X−330…148 trùng đáy lower rail Z119; 3 seat brackets RHS30×39×2 mỗi bên.
- Lower rails H-frame RHS40×30×2.5 Y±146…186,Z119…149 **hàn trực tiếp** lên weld seat; bỏ hoàn toàn
  6 U-channel + 12 M8/weld-nut; giữ belt/wheels/scraper baseline, 6 trụ vuông RHS20×20×2.5.
- Model chassis72/full400/docked420, **0 interference**, gate PASS.
- Track pair mới 14,0914 kg (cũ8,9468, +5,1446); chassis17,6099 kg (cũ19,0695, −1,4596);
  full CAD **137,224 kg**, dự kiến **139,021 kg** (dư **0,979 kg**); CoG CAD
  **(−138,42;−6,86;183,53) mm**, split48,84/51,16%; dự kiến **(−137,10;−6,79;183,79) mm**,
  split48,85/51,15%.
- Kiểm hàn/mỏi/buckling/khe belt–box rail/bùn kẹt `PENDING_TEST`; WP3 floor bay + 2 module pin +
  nâng upper rails và WP4 flail 600 mm **chưa thực hiện**, cần pass tiếp.
  **HOLD/CLOSED giữ nguyên.**

## 25. LOWER RAIL HÀN VUÔNG GÓC TRỰC TIẾP VÀO TRACK BOX

- Lower rails Y±175…215, X−315…148, Z119…149; bỏ seat/bracket lệch; thêm weld cheek đứng 6 mm
  global Y±215…221, Z80…149, X−315…148; crossmember Y±175; trụ/tay vuông dời Y±175…195/175…205.
- U3/U4 gutter loại khỏi full (va chạm trụ vuông mới). Model chassis72/full385/docked405,
  **0 interference**, gate PASS; full CAD **137,010 kg**, dự kiến **138,807 kg** (dư **1,193 kg**);
  CoG CAD (−138,16;−6,87;183,64), split48,84/51,16%; dự kiến (−136,84;−6,80;183,89), split48,85/51,15%.
- **WP3 floor bay/2 pin module/nâng upper rails và WP4 flail 600 mm chưa làm**; HOLD/CLOSED.

## 26. TRACK 150×60×37

- Belt width150 (localY±75), pitch60, nominal 840 mm centre distance; 37 links cần tensioner take-up.
- Track box long rails localY±50…70/cross tubes−50…50/weld cheek±64…70 (khe belt 5 mm); giữ wheels/scraper
  baseline; lower rails Y±185…225, crossmembers±185, trụ/tay vuông Y±185…205.
- Model chassis72/full385/docked405, **0 interference**, gate PASS. Chassis17,6472 kg; track pair14,3135 kg;
  full CAD **136,854 kg**, dự kiến **138,651 kg** (dư **1,349 kg**); CoG CAD (−138,31;−6,88;183,76) split48,83/51,17%;
  dự kiến (−136,99;−6,80;184,01) split48,85/51,15%.
- Ground pressure +~20%; mẫu thật/guide/tensioner/mòn/kẹt bùn `PENDING_TEST`; WP3/WP4 chưa làm; HOLD/CLOSED.

## 27. GIẢM KHỐI LƯỢNG TRACK BOX / H-FRAME

- Track long rails RHS20×30×1.5; cross tubes RHS20×20×1.5; bỏ road wheel giữa X=0 (còn 2/track);
  lower rails RHS40×30×2.0; trụ/tay vuông RHS20×20×2.0. Full **381 part**, 0 interference, gate PASS.
- Chassis17,1001 kg (−0,5471); track pair11,8473 kg (−2,4662); full CAD **133,841 kg** (−3,013);
  dự kiến **135,638 kg** (dư **4,362 kg**); CoG CAD (−141,23;−7,04;186,21), split48,81/51,19%;
  dự kiến (−139,84;−6,96;186,43), split48,82/51,18%.
- Giảm wall/bỏ road wheel giữa làm tăng ứng suất, mỏi hàn và nhịp đỡ belt; FEA/uốn/xoắn/rung/độ võng
  belt `PENDING_TEST`. WP3/WP4 vẫn chưa làm; HOLD/CLOSED.

## 28. WP3a — SÀN KHOANG PIN

- `wp3_floor_bay_steel_galvanized_2_5mm`: thép mạ kẽm 2,5 mm, X−315…148,Y±185,Z149…151,5;
  3 cửa thăm X(−290…−170),(−150…−30),(−10…110),Y±140; tựa lower rails. Mass1,3838 kg.
- Chassis73/full382, **0 interference**, gate PASS; full CAD **135,225 kg**, dự kiến **137,022 kg**
  (dư **2,978 kg**); CoG CAD (−140,54;−6,97;185,84) split48,82/51,18%; dự kiến (−139,18;−6,89;186,07)
  split48,83/51,17%.
- **Chưa làm:** 2 module pin thấp, bỏ/dời battery-cradle cũ, nâng/dời upper rails/outriggers/E-stop/
  LIFT/P4/P3 mounts/sensor, giảm upper; WP4 flail600. HOLD/CLOSED.

## 29. WP3b — 2 MODULE PIN THẤP TRONG FLOOR BAY

- Bỏ battery/tray/cradle cũ right side; thêm 2 reference module X−290…110, Y−135…−10 và10…135,
  Z151,5…198, cao46,5 mm; kiểm 0 interference; chassis56/full326/docked346, gate PASS.
- Chassis15,5219 kg; full CAD **132,263 kg**, dự kiến **134,060 kg** (dư **5,940 kg**);
  CoG CAD (−147,30;−2,63;184,98) split49,55/50,45%; dự kiến (−145,82;−2,61;185,22) split49,56/50,44%.
- Module là reference volume, chưa tính mass cell/BMS thực — phải cân mẫu/cộng allowance trước khi
  tin budget. Upper rails/accessories/sensors chưa dời/giảm; WP4 chưa làm; HOLD/CLOSED.
