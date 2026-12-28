# DRAFT `narrow-frame-inner-rails` — Plan A narrowed chassis + direct inner-wall cheeks + low sensor guard

**Baseline gốc:** `eb1f63d`. **CAD đối chiếu:** `7616267` (P6 full flail/A full). **Trạng thái:**
Lô mẫu 001 **HOLD**, Gate sản xuất **CLOSED**; `git diff eb1f63d -- cad` rỗng; 4 CSV header-only.
Không sửa ARC #30 (0,203 mm), K-factor guard ring hay khe scraper baseline 0,5 mm;
không threadlock trên POM/PA6-GF.

**Nhãn:** geometry bệ/cheek/khung/guard mới = `PROVISIONAL_DFM`; pull-out, torque, rung, kẹt bùn,
độ võng rail/cheek, tải đai/trục, FOV camera = `PENDING_TEST`; kết cấu/neo bê tông/cách ly điện =
`UNVERIFIED_CERT`.

## 1. Kết quả chính

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `narrow_frame_chassis_draft` | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 93 | 1.060×770×132 | **0** |
| `sensor_guard_low_draft` | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25×180×300 | **0** |
| `p6_robot_narrow_frame_full_drafts` | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **417** | 1.384×1.088×800 | **0** |
| `p6_docked_post_a_narrow_frame_full_drafts` | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **437** | 1.648×1.088×800 | **0** |

- Script: `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`.
- Export STEP/STL: `draft/narrow-frame-inner-rails/exports/…` cho 4 model trên.
- Gate-check: **ALL CHECKS PASSED**, 0 interference toàn bộ model (bao gồm 4 model Plan A).

## 2. Khung gầm thu hẹp — Plan A

### 2.1 Side rail chính mới

- Trái **Y=205…245**, phải **Y=−245…−205**, Z=**200…230**, RHS **40×30×2.5 SS304**, X=−500…500.
- Khoảng cách giữa hai rail trong: **410 mm** (baseline ~660 mm); chiều rộng khung ngoài hai rail
  **490 mm** (baseline ~770 mm) — giảm ~280 mm. Chiều rộng tổng robot vẫn ~1.088 mm do bánh xích/U1.
- Mép trong rail Y=205 so **U2** max Y=197 → **8 mm**; rail đáy Z200 giữ nguyên cao độ so baseline,
  không chèn vào khe 1,2 mm Z198,8…200; đường chạy belt/mặt quét của rotor flail không bị cản.
- **Crossmember:** trước/sau RHS trung tâm X±470…500, Y−205…205, Z200…240; thêm 3 crossmember giữa
  tại X=(−130…−100),(160…190),(360…390), Y−205…205, Z200…228 để chống xoắn; đã tránh các gân cradles.

### 2.2 Liên kết trực tiếp qua vách trong — thay U cradle cũ

- **2 inner-wall cheek mỗi bên** tại **X=−30 và X=+270** (dịch khỏi gân cradle X20/320):
  - Pad trên mặt trong frame plate xích: X=xc±20, Y=±(222…226.5), Z108…134;
    **2× M8/bracket (8× M8)** tại X=xc±10, Z119, lỗ Ø9; **weld-nut M8** mặt ngoài frame
    Y=±(228.5…234.5), đúng dải vật liệu đặc Z108…130.
  - Foot ngắn Y=±(202…226.5), Z128…134; riser Y=±(202…205), Z130…230; gusset web
    Y=±(205…220.5), Z134…145 (dưới nhánh belt).
  - Riser bắt trực tiếp **vách trong side rail mới Y=±205, Z200…230**; đỉnh cheek lên Z230;
    **2× M8/bracket (8× M8)** trục Y tại X=xc±10, Z214; lỗ Ø9 cắt trong vách rail;
    **2 common backing bar SS304 4 mm** (1 bên/rail, X−60…300, Y=±207.5…211.5, Z204…224)
    + **8× nyloc M8** bên trong hộp rail. Tất cả **16× M8 A2** đồng bộ (8 frame + 8 rail);
    không còn M6, không còn U cradle/tie beam dài.
- **Khe hở:**
  - U2 so rail: **8 mm**; U2 so cheek riser: **5 mm**.
  - Belt: cheek riser nằm ngoài mép belt Y202…205; rail bắt đầu Y205; đáy rail Z200 giữ khe baseline;
    gusset Y≥205, Z≤145 dưới nhánh belt; CAD 0 interference.
  - U3/U4 center bay Y±168…192 so rail min |Y|205 → **13 mm**; U1/U9 ngoài giữ nguyên.
  - Receiver funnel max X542 → dock housing X545: **3,0 mm** giữ nguyên.
  - Weld pads mới trên rail phải Y−248…−245, Z202…230, 6 battery + 4 control; rib wings ngoài/
    trong; top plate Z230…232 giữ battery/box đáy Z232; tray B1–B7 CAD 0 interference; kiểm khe
    tray–weld pad ≥8 mm bằng thực tế → `PENDING_TEST`.
- **Không còn U cradle cũ** (`integrated_cradle_*`, `common_backing_bar_*` từ 7616267 không dùng
  trong Plan A); thay bằng cheek ngắn + rail mới.

### 2.3 Hệ quả kết cấu đã xử lý

- **Battery/control cradles:** top plate mới Z230…232 cho battery/control; 10 gân/weld pad mới trên
  rail phải; giữ nguyên vị trí battery 23 kg và control box; battery raised 243.5 không đổi.
- **E-Stop đôi / LIFT:** giữ nguyên tọa độ X≈490,Y±360,Z240 và X±430,Y±360,Z240; thêm outrigger
  beams/nâng đỡ mới:
  - Front/rear outboard beams X±(470…500), Y±(245…385), Z200…240 (RHS SS304 1.5 mm);
  - Front LIFT shelves X405…470,Y±(245…385), Z235…240; rear LIFT shelves X−470…−405,
    Y±(340…385), Z235…240 (tránh control box Y−335); gussets SS3045 mm.
  - E-stop bases/LIFT pads Z240…243 touch shelves top Z240; CAD 0 interference; thao tác và móc cẩu
    giữ nguyên, thử thực tế `PENDING_TEST`.
- **P3/P4 mower mounts:** mower arms/drops cũ Y±250…300 được mở rộng về Y±235…300 tại X−540…−500/
  X−560…−540 để bắt vào đầu sau rail mới; P3 flail/U5/U6/P4 CAD 0 interference.
- **P4/crossmember/hangers:** giữ hình học P4 left arm, P3 deck hangers, flail; thùng điều khiển,
  battery, tray, U1–U9… giữ nguyên; full 0 interference.

## 3. Thay `sensor_front_guard_bar` bằng guard thấp, mở

- Baseline: `sensor_front_guard_bar` là tấm đặc X500…508, Y−90…90, **Z300…660** (cao360 mm),
  khối lượng **4,0435 kg** (thép sau khi đổi vật liệu từ nhôm).
- Mới: **`sensor_guard_low_draft`** — 6 part SS304, khung hở:
  - 2 upright SS304 X500…508, Y±(82…90), **Z300…500** (giảm chiều cao **160 mm**);
  - 3 crossbar ngang X500…508, Y−82…82, tại Z300…306, Z397…402, Z494…500;
  - Tổng khối lượng **0,4195 kg** → **giảm 3,624 kg** so guard cũ;
  - `camera_pad_support_bracket_SS304`: X495…520, Y±25, Z596…600 nằm dưới camera pad
    X508…520/Z600…603; pad giữ nguyên vị trí; FOV camera `PENDING_TEST`.
- Không chạm guard posts/top rails/LiDAR/rain cap/charging pads/E-stop/receiver funnel/flail;
  0 interference trong full và docked Cọc A.
- Guard thấp hở hơn: cần kiểm bảo vệ LiDAR/ống/vật văng và FOV, độ cứng khung hở → `PENDING_TEST`.

## 4. Khối lượng, CoG, split & delta so `7616267`

**Thay đổi thành phần:**

| Hạng mục | Khối lượng (kg) | Ghi chú |
|---|---:|---|
| Chassis cũ (`p6_chassis_thin`) | 12,6762 | bị thay |
| Chassis thu hẹp mới + cheeks + outriggers + cradles | **17,4694** | `narrow_frame_chassis_draft`, 93 part |
| U cradle cũ | 2,1791 | bỏ khỏi Plan A |
| Guard cũ | 4,0435 | bị thay |
| Guard thấp mới | **0,4195** | 6 part SS304 |

→ chassis +4,7932 kg; bỏ U cradle −2,1791 kg; guard −3,6240 kg → **net −1,0099 kg**.

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| `7616267` full flail (tham chiếu) | 132,937 | (−125,79; −10,22; 196,93) | 48,27 / 51,73 | 7,063 |
| **Plan A full CAD** | **131,927** | **(−136,98; −8,52; 190,23)** | **48,56 / 51,44** | **8,073** |
| **Plan A dự kiến** (allowance) | **133,724** | **(−135,64; −8,42; 190,40)** | **48,57 / 51,43** | **6,276** |

- Delta so `7616267`: CAD/design **−1,010 kg**; CoG **ΔX −11,19 mm** (về sau), **ΔY +1,70 mm**
  (bớt lệch phải), **ΔZ −6,70 mm** (thấp hơn do guard thấp/khung mới); split trái **+0,29 điểm %**
  (48,27→48,56%). Dự kiến dư **6,276 kg** ≥5 kg; Cọc A 5,9539 kg + dock 4,057 kg **không cộng P6**.

## 5. Giới hạn & việc phải kiểm thực tế

- `PROVISIONAL_DFM`: toàn bộ rail RHS40×30×2.5, crossmembers, outriggers, cradles top plate/ribs,
  weld pads mới, cheek SS304, common backing bars, guard thấp.
- `PENDING_TEST`: pull-out M8/weld-nut M8; torque 16× M8; rung/kẹt bùn U2–rail/cheek; độ võng/xoắn
  khung mới & outrigger E-stop/LIFT; FOV camera/LiDAR với guard thấp; tải đai/trục flail; tray–weld pad
  clearance; P3/P4 mount; thao tác E-stop/LIFT.
- `UNVERIFIED_CERT`: kết cấu/neo bê tông Cọc A, cách ly 220 V/DC, nối đất/dòng rò, chứng nhận tải.
- **Không sửa baseline `eb1f63d`; không đóng HOLD/CLOSED; 4 CSV header-only.**
