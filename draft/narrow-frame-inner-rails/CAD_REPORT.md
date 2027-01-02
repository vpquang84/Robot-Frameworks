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
| `narrow_frame_chassis_draft` | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 126 | 1.060×770×195 | **0** |
| `sensor_guard_low_draft` | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25×180×300 | **0** |
| `p6_robot_narrow_frame_full_drafts` | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **396** | 1.384×1.075×603 | **0** |
| `p6_docked_post_a_narrow_frame_full_drafts` | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **416** | 1.648×1.075×603 | **0** |

- Script: `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`.
- Export STEP/STL: `draft/narrow-frame-inner-rails/exports/…`; bản full + docked đã export lại từ hình học chốt GĐ2-d-2 (§36.6).
- Gate-check GĐ2-d-2 (sau rebuild nguội, commit `2c972b7`): build PASS; interference exact **0 cặp** cho cả 4 model (chi tiết §36.6, log `rebuild_gd2d.log`).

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

## 6. CẬP NHẬT THEO GÓP Ý — liên kết U2/U3/U4, tăng cheek, sàn gầm, reroute harness

### 6.1 Chức năng & liên kết mới của U2 / U3 / U4

| Part | Chức năng | Liên kết mới trong draft |
|---|---|---|
| `U2_inner_mudflap_HDPE3_left/right` | Tấm hắt bùn HDPE3 phía trong bánh xích, ngăn bùn/đất văng từ belt vào khoang giữa; hỗ trợ thoát bùn khỏi vùng kẹp/cheek | Trước đây chỉ đặt vị trí. Nay có **3 clamp U-channel SS304 mỗi bên** tại X=−300,−150,+100 (Y±194…197,Z70…140), kẹp mép trên HDPE, bắt M5 xuyên thanh kẹp phía trên mép HDPE; kẹp nối qua tay Y200…205 vào **hanger SS304** Y202…205,Z130…200 áp vách trong side rail mới Y205. Giữ U2 gap≥5 mm tới cheek/riser; không khoan/không sửa U2. |
| `U3_gutter_wall_left_a/b`, `U3_gutter_wall_right_a/b` + `U3_gutter_bottom_*` | Máng SS304 hở chạy dọc khoang giữa Y±168…192, thu gom nước/bùn; thành máng giữ dòng, đáy máng dốc/xả | Trước đây không có giá đỡ. Nay mỗi bên có **3 tay đỡ U3 SS304** tại X=−300,−150,+100, Y188…205,Z146…150, tựa dưới đáy U3 Z150 và nối cùng hanger vách rail; giữ hở với U2 top Z140 ≥5 mm; không bịt máng. |
| `U4_crossdrain_bottom_SS304` + `U4_outlet_lip_*` | Máng ngang thu/xả cuối X150…190, Y−192…192, Z138…150, nhận nước từ hai máng dọc và thoát ra sau | Trước đây không có giá đỡ. Nay có **2 bracket SS304** tại X170…180, mỗi bên: tay Y192…205,Z141…143 tựa vào mặt ngoài lip U4 Y192; hanger Y202…205,Z141…200 lên vách rail; tránh U2 top Z140 1 mm và giữ hở khe giữa. |

→ Các part U2/U3/U4 **không bị thay đổi hình học**; chỉ bổ sung liên kết mới trong draft Plan A.

### 6.2 Tăng cứng liên kết khung–xích

- Tăng từ **2 lên 3 inner-wall cheek mỗi bên** (6 tổng): X=−30 (X±20), **X=200 (X±15)**, X=270 (X±20);
  tất cả bắt 2×M8 vào frame plate và 2×M8 vào vách trong rail.
- **Tổng 24× M8 A2** (12 frame + 12 rail): weld-nut M8 mặt ngoài frame + common backing bar SS304 4 mm
  (dài X−60…300) + nyloc M8 trong rail. Không còn M6.
- Gusset web tăng chiều cao Z134…145 → **Z134…147** (vẫn dưới belt top tại X270, CAD 0 interference);
  stations/X vị trí dịch để tránh gân cradles và mid crossmember; lỗ/backing/nyloc cập nhật theo.
- **Giới hạn vật lý:** hành lang U2–belt rộng 8 mm (Y197…205) nên phần riser tại Y202…205 vẫn dày **3 mm**;
  độ cứng bù bằng thêm 1 cheek/bên, gusset cao hơn, rail RHS40×30×2.5, X-width pad 40/30 mm,
  backing bar chung. Nếu cần riser >3 mm phải nới U2 hoặc thay đổi vị trí belt — ngoài phạm vi hiện tại.

### 6.3 Sàn khung gầm mới

- `narrow_chassis_floor_belly_pan_SS304_0_8mm`: sàn/belly pan SS304 **0,8 mm**, X−470…470,
  Y−185…185, Z199.2…200; 4 cửa thăm X=(−410…−250),(−220…−60),(−20…140),(180…340), Y−152…152.
- Tựa đáy crossmember Z200; che khoang giữa phía trên U3/U4, tạo mặt sàn kín một phần, thoát nước qua
  4 cửa thăm; không chạm U2/U3/U4/belt/cheeks; CAD 0 interference.
- Khối lượng **≈1,21 kg**; cần kiểm chống trượt, kẹt bùn, rung, liên kết bulông/rivet với crossmember
  (`PENDING_TEST`; rack/đỡ đã tựa nhưng chưa có bulge chống rung).

### 6.4 Cập nhật harness & các part liên quan do khung nhỏ

- **Bỏ** harness/clamp cũ (đi Y±360/Z290 trên side rail cũ) khỏi full Plan A; **reroute mới**:
  - `narrow_harness_24V_left_with_IMU_RTK_branches` (OD8): bulkhead trái → X−482,Z270 → dọc rail trái
    tại **Y230,Z270** → X455 → branch lên E-Stop trái (Y360,Z270→264); IMU branch tại X−482,Y0
    (Z270→265); **RTK branch nâng Z294** tại X−330 để vượt cáp signal, rồi xuống connector RTK Z264.
  - `narrow_harness_signal_right_OD6` (OD6): bulkhead phải → X−492,Z270 (trên IMU, không chạm) →
    chuyển sang **rail trái Y215,Z282** (song song bên trong cáp 24V nhưng cao hơn 12 mm), chạy tới
    X455 rồi sang E-Stop phải Y−360,Z282→264. **Không đi Y−225** vì bị battery/control chiếm trên
    rail phải mới.
  - Clamps POM trên **rail trái** tại X=−200,50,300: 24V Y230/Z270 (R4.2…7), signal Y215/Z282 (R3.2…6);
    posts SS304 từ rail top Z230; rear clamp trái X−482,Y120,Z270 (post từ crossmember top240),
    rear clamp phải X−492,Y60,Z270; 0 interference.
- **`narrow_front_outrigger_beam_left_SS304`** (X470…500,Y245…385,Z200…240): phân tích lại — nó vẫn là
  outrigger phụ, **không phải rail chịu tải chính**; bắt mặt ngoài rail trái Y245 và front crossmember
  X470; đỡ E-Stop trái (base X461…514,Y340…382,Z240) và gián tiếp qua front LIFT shelf X405…470,
  gusset X430…470. Đã kiểm 0 interference với harness mới (harness ở Y230/215,Z270/282, trước beam
  X455; E-Stop branch X455 trước beam X470). Cần kiểm mô-men/lắc thực tế → `PENDING_TEST`.
- **Left arm / P4 + P3:** mower mount arms/drops mở về Y235…300 tại X−540…−500/X−560…−540 để bắt đầu
  sau rail mới; P3 deck/hangers/P4 left arm giữ nguyên; flail/U5/U6/P4 0 interference; cần kiểm khe
  thao tác/tải thực tế → `PENDING_TEST`.
- Không còn phụ thuộc U cradle cũ; battery/control/tray/guard thấp/Cọc A giữ nguyên.

### 6.5 Khối lượng & CoG sau cập nhật

| Hạng mục | kg | Ghi chú |
|---|---:|---|
| `narrow_frame_chassis_draft` (mới) | **18,7322** | 126 part; trước 17,4694 (93 part) → +1,2628 |
| Harness/clamp mới | 0,2385 | trước 0,2260 → +0,0125 |
| **Full CAD Plan A** | **133,202** | so Plan A trước +1,275 kg; so7616267 +0,265 kg |
| **Full dự kiến** (allowance) | **134,999** | dư **5,001 kg** (≥5 kg) |

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| 7616267 full flail | 132,937 | (−125,79; −10,22; 196,93) | 48,27 / 51,73 | 7,063 |
| Plan A trước góp ý | 131,927 | (−136,98; −8,52; 190,23) | 48,56 / 51,44 | 8,073 |
| **Plan A hiện tại CAD** | **133,202** | **(−135,07; −7,08; 189,78)** | **48,80 / 51,20** | **6,798** |
| **Plan A hiện tại dự kiến** | **134,999** | **(−133,76; −7,00; 189,96)** | **48,81 / 51,19** | **5,001** |

- Delta so Plan A trước: **+1,275 kg**; CoG ΔX **+1,91**, ΔY **+1,44**, ΔZ **−0,45 mm**; split trái
  **+0,24 điểm %** (48,56→48,80).
- Delta so7616267: **+0,265 kg**; CoG ΔX **−9,28**, ΔY **+3,14**, ΔZ **−7,15 mm**; split trái +0,53 điểm %.
- Đã tối ưu bù: top plate cradles SS3042→1,5 mm (giữ đáy battery/control Z232), floor 1,0→0,8 mm,
  4 cửa thăm mở Y±152; tổng vẫn đạt **dư 5,001 kg** (sát ngưỡng 5 kg).
- Models: `narrow_frame_chassis_draft` 126 part; `p6_robot_narrow_frame_full_drafts` **450 part**;
  `p6_docked_post_a_narrow_frame_full_drafts` **470 part**; tất cả **0 interference**, gate ALL PASS.
- **Nhãn:** geometry mới `PROVISIONAL_DFM`; pull-out/torque/rung, clamp M5 U2, sàn/chống trượt, harness
  clamp/bend radius, outrigger, guard/FOV → `PENDING_TEST`; kết cấu/neo bê tông/cách ly → `UNVERIFIED_CERT`.
  **HOLD/CLOSED giữ nguyên; không ESCALATE_HUMAN_REQUIRED.**

## 7. KIẾN TRÚC KHUNG DƯỚI (LOWER LADDER FRAME) — thay inner-wall cheek

### 7.1 Thay đổi hình học

- **Bỏ toàn bộ inner-wall cheek** (`narrow_inner_wall_cheek_*`, cheek bolt/nyloc, common backing bar,
  frame weld-nut/bolt) khỏi danh sách part xuất; rail trên không còn khoan lỗ cheek.
- **Thêm khung dưới dạng thang** SS304, nằm trong khoang giữa, dưới U3/U4:
  - 2 side rail dưới: `lower_frame_side_rail_left/right_RHS40x30x2_5_SS304`,
    X−330…148, Y±(146…186), Z119…149, RHS40×30×2.5.
  - 4 crossmember dưới: rear X−330…−300; mid1 X−100…−70; mid2 X30…60; front X118…148;
    Y−146…146, Z119…149, RHS wall1.5 mm.
  - **6 track-arm** (3 mỗi bên) tại X=−240, 0, +60: pad trên inner frame plate
    Y±(222…226.5), Z108…141; tay Y±(186…226.5), Z141…149; **M8×2 mỗi arm = 12× M8 A2**,
    weld-nut M8 mặt ngoài frame plate, lỗ Ø9. Track-arm nằm dưới U2 top Z140 1 mm, dưới U3 bottom150 1 mm;
    U4 crossdrain X150…190 nằm ngoài khung dưới (khung kết thúc X148, hở 2 mm) nên không cản.
  - **6 trụ thép hộp** (3 mỗi bên) tại X=−240, 0, +60: vertical RHS SS304 30×18×2.5 mm,
    Y±(148…166), Z149…200; top arm RHS Y±(148…205), Z200…215, đấu trực tiếp vách trong rail trên
    Y±205; trụ đi trong khoang giữa, tránh U3 gutter và gối đỡ U2/U3/U4.
  - Sàn gầm 0,8 mm được khoét thêm 6 cửa tránh trụ (X=xc±18, Y side 145…168).
- Upper ladder (rail trên/crossmember/cradles/outriggers/shelves/mower mounts/guard/floor) giữ hình học
  như bản 308bddc; U2/U3/U4 supports giữ nguyên; P4 vẫn dựa trên rear outrigger trái hiện tại.
- **Model:** `narrow_frame_chassis_draft` **118 part**; `p6_robot_narrow_frame_full_drafts` **442 part**;
  `p6_docked_post_a_narrow_frame_full_drafts` **462 part**; tất cả **0 interference**, gate ALL PASS.
  Bounds full 1.384×1.088×800 mm; docked 1.648×1.088×800 mm.

### 7.2 Khối lượng, CoG & giới hạn ngân sách

| Hạng mục | Giá trị |
|---|---:|
| Chassis bản 308bddc | 18,7322 kg |
| **Chassis lower-frame mới** | **22,7905 kg** (118 part; lower frame ~5,93 kg) |
| Δ chassis | **+4,0583 kg** |
| **Full CAD hiện tại** | **137,260 kg** |
| **Full dự kiến** (allowance) | **139,057 kg** |
| **Dư 140 kg** | **0,943 kg** (≤140 nhưng **không đạt ưu tiên ≥5 kg**) |
| **CoG CAD** | **(−136,01; −6,87; 188,07) mm**; split **48,84 / 51,16%** |
| **CoG dự kiến** | **(−134,73; −6,80; 188,26) mm**; split **48,85 / 51,15%** |

- Delta so bản 308bddc: **+4,058 kg**; CoG CAD ΔX −0,94, ΔY +0,21, ΔZ −1,71 mm; split trái +0,04 điểm %.
- **Không ESCALATE** theo ngưỡng cứng hiện tại (0 interference, dự kiến ≤140 kg) nhưng **dư chỉ 0,943 kg**;
  mọi bổ sung tiếp theo phải kèm giảm khối lượng. Lower frame/box posts/arms là `PROVISIONAL_DFM`;
  uốn/xoắn, mỏi, pull-out/torque, rung, kẹt bùn → `PENDING_TEST`.

### 7.3 Plan A relocation — chưa đưa vào bản commit này

- Đã thử dời battery/tray/control +125 mm vào trong, E-stop/LIFT +140 mm, mower mount/P3 hanger vào
  Y±205…245 và shelf/riser lên rail: phát sinh va chạm với **sensor guard base, RTK mast/base, B2 stop,
  B1/B3 tray pads, control box wall, U4/lower frame, flail motor mount/belt guard**; P4 dời vào sẽ chạm
  belt guard/flail. Vì vậy bản này **giữ Plan A outrigger/battery/tray hiện tại**, chỉ hoàn thành
  kiến trúc **lower frame thay cheek**. Cần một pass riêng để dời P5 sensor/RTK/tray/control và
  cân bằng lại CoG/giảm khối lượng trước khi dời E-stop/LIFT/P3/P4.
- **Không sửa baseline; HOLD/CLOSED; 4 CSV header-only.**

## 8. BỎ SÀN & GỠ CÁC GỐI U2/U3/U4 — cập nhật bản 8463be2

- **Đã loại bỏ** `narrow_chassis_floor_belly_pan_SS304_0_8mm` khỏi `chassis_parts()`; không còn sàn
  trong model/export. Các lỗ/cửa thăm và cửa tránh trụ trên sàn cũng bị xoá theo. Khoang giữa trở lại hở;
  U3/U4 lộ ra dưới; không còn tấm chắn bùn/đá phía dưới.
- **Đã gỡ toàn bộ** `U2_clamp_U3_support_left/right_1..3_SS304` và `U4_crossdrain_support_left/right_SS304`
  (cùng 6× `U2_clamp_bolt_M5_*` đi kèm): không còn trong chassis/full/docked.
- **Hệ quả cần biết:** U2 inner HDPE3 mudflap quay lại trạng thái **không có giá đỡ** trong CAD; U3 gutter
  walls/bottom không còn tay đỡ (đáy U3 Z150, đỉnh lower rail Z149 → hở 1 mm, không tiếp xúc);
  U4 crossdrain không còn bracket (U4 X150…190 nằm ngoài lower frame X−330…148).
  Nếu vận hành thực tế phải có giá đỡ khác cho U2/U3/U4 hoặc chấp nhận rụng/va đập — hiện ghi
  `PENDING_TEST` / chưa đủ liên kết để nghiệm thu.
- **Kết quả model sau khi bỏ:** `narrow_frame_chassis_draft` **103 part**;
  `p6_robot_narrow_frame_full_drafts` **427 part**; `p6_docked_post_a_narrow_frame_full_drafts` **447 part**;
  tất cả **0 interference**, gate ALL PASS.
- **Khối lượng/CoG mới:** chassis **21,2215 kg** (giảm 1,5690 kg); full CAD **135,691 kg**;
  dự kiến **137,488 kg** (dư **2,512 kg** so 140 kg; vẫn dưới ưu tiên 5 kg); CoG CAD
  **(−137,47; −6,95; 188,15) mm**, split **48,82/51,18%**; CoG dự kiến
  **(−136,15; −6,87; 188,34) mm**, split **48,84/51,16%**.

### 8.1 Vì sao lower ladder frame nhỏ hơn upper — có làm ngang bằng được không?

- Upper rails nằm **trên belt**, Y±205…245, Z200…230, dài X−500…500.
- Lower rails phải nằm **trong khoang giữa, dưới U3/U4**: Y±146…186, Z119…149, X−330…148.
  Không thể mở rộng ra Y±205…245 vì belt/bánh xích chiếm Y±205…385, Z~130…199; không thể kéo dài
  qua X150…190 vì U4 crossdrain nằm tại Z138…139.2, X150…190 (nếu kéo qua sẽ đụng trực tiếp U4).
  Lower rails cũng phải ngắn phía sau X−330 để tránh cụm track/sprocket và bảo đảm track-arm bắt vào
  dải vật liệu đặc của inner frame plate.
- **Không thể làm ngang bằng hoàn toàn cả chiều dài và chiều rộng** với cấu hình bánh xích/U2/U3/U4
  hiện tại. Có thể kéo dài lower frame thành X−500…500 nếu hạ toàn bộ xuống dưới U4 (Z107…137),
  nhưng phải kéo dài 2 rail thêm ~522 mm → tăng khoảng 2–3 kg, trong khi biên dự kiến chỉ còn 2,512 kg
  (dự kiến vượt 140 kg nếu giữ wall2.5). Muốn ngang bằng cần pass riêng: giảm wall/thép, đổi tuyến
  tránh U4, kiểm lại uốn/xoắn; chưa thực hiện trong bản này.
- **Đã xoá sàn & supports khỏi code/model**, không chỉ ẩn; các part này không còn trong export.

## 9. BỎ TOÀN BỘ MUDFLAP + THAY TRACK-ARM BẰNG SẮT U BẮT TRỰC TIẾP

### 9.1 Bỏ mudflap

- Đã lọc bỏ khỏi full/docked: `U1_outer_mudflap_HDPE3_left/right`,
  `U2_inner_mudflap_HDPE3_left/right`, toàn bộ `U9_outer_flap_clip_*` (8 clip).
  Không còn mudflap HDPE3 hay clip cản bùn phía ngoài/trong.
- Giữ lại U3 gutter, U4 crossdrain, U5 P3 guard side deflectors, U6 P3 idler access covers,
  U7 scraper downstream deflectors, U8 scraper inspection covers — đây là máng/che chắn P3,
  không phải mudflap. Nếu muốn bỏ cả U5–U8 cần xác nhận thêm.

### 9.2 Sắt U (U-channel) thay `lower_frame_track_arm_*`

- **Đã xoá toàn bộ** `lower_frame_track_arm_left_1/2/3_SS304`,
  `lower_frame_track_arm_right_1/2/3_SS304` và bolt/weld-nut cũ của chúng.
- Thay bằng **6× U-channel SS304 60×30×5 mm** (`lower_frame_U_channel_track_left/right_1..3_SS304_60x30x5`),
  bố trí tại X=−235, −85, +45 (đúng tim 3 crossmember dưới rear/mid1/mid2):
  - Thân U dài theo Y±(186…226.5), Z119…149; lòng U mở xuống dưới, dày 5 mm; đầu ngoài Y±222…226.5
    là **end plate** áp sát mặt trong frame plate bánh xích Y±226.5.
  - **2× M8 A2 mỗi U** (tổng **12× M8**) qua end plate + inner frame plate, weld-nut M8 mặt ngoài
    frame plate Y±228.5…234.5; lỗ Ø9 tại X=xc±15, Z122 — vị trí này nằm trong dải vật liệu đặc
    Z108…130, tránh cửa sổ Z56…108 và lỗ sprocket.
  - Vì lower side rail chạy liên tục tại Y146…186, U không thể xuyên qua rail; U bắt đầu tại mặt ngoài
    rail Y=186, thẳng hàng với tim crossmember (crossmember hàn vào rail, rail hàn/liên kết U).
    Đây là đường truyền lực trực tiếp **crossmember → side rail → U-channel → M8 → frame plate bánh
    xích**, không còn cần vươn track-arm mỏng. Nếu muốn U bắt trực tiếp vào đầu crossmember mà không
    qua rail, phải cắt/notch side rail tại 3 vị trí — chưa thực hiện.
  - U tại X−235/−85/+45 tránh U4 X150…190; upper box posts tại X−240,0,60 nối tiếp khung dưới lên
    upper rails.

### 9.3 Model & khối lượng

- Model: `narrow_frame_chassis_draft` **103 part**; `p6_robot_narrow_frame_full_drafts` **415 part**;
  `p6_docked_post_a_narrow_frame_full_drafts` **435 part**; bounds full 1.384×1.075×800 (bớt mudflap
  ngoài Y±393…396 → bề rộng giảm 13 mm); tất cả **0 interference**, gate PASS.
- Chassis **21,8775 kg** (+0,6560 kg so bản 2f4d50a); full CAD **136,347 kg**;
  dự kiến **138,144 kg**, dư **1,856 kg** (≤140 nhưng dưới ưu tiên ≥5 kg).
- CoG CAD **(−137,21; −6,92; 187,91) mm**, split **48,83/51,17%**;
  CoG dự kiến **(−135,90; −6,84; 188,10) mm**, split **48,84/51,16%**.
- 6 U-channel/12 M8 chỉ `PROVISIONAL_DFM`; torque/pull-out/rung/mỏi U và mối hàn rail-U `PENDING_TEST`.

## 10. GIẢM KẾT CẤU UPPER RAILS — giữ nguyên hình học ngoài

- **Phân tích truyền lực:** từ khi có lower ladder frame + 6 trụ hộp, phản lực bánh xích/va đập đi
  trực tiếp vào lower frame → U-channel/M8 → track frame; upper rails không còn là dầm chính chịu tải
  track. Upper rails chủ yếu chịu: battery/control + cradles (tĩnh ~23 kg + box), outriggers/P4/P3
  mower mounts, E-stop/LIFT shelves, harness clamps, crossmember/trụ hộp truyền phần tải còn lại.
- **Giảm:** 2 upper side rails đổi từ RHS40×30×**2.5** → RHS40×30×**1.5 SS304**:
  `narrow_side_rail_left/right_RHS40x30x1_5_SS304`.
  Giữ nguyên **outer envelope**: X−500…500, Y±(205…245), Z200…230, RHS40×30; không đổi vị trí,
  không khoét lỗ trên rail; tất cả cradles/outriggers/shelves/harness vẫn giữ nguyên tọa độ.
- **Khối lượng tiết kiệm:** upper rails 2×2.577 → 2×1.594 kg (ước tính theo diện tích thép);
  chassis **21,8775 → 19,9109 kg** (−**1,9666 kg**); full CAD **136,347 → 134,380 kg**;
  dự kiến **138,144 → 136,177 kg** (dư **3,823 kg** so140; vẫn dưới ưu tiên5 kg).
- CoG CAD mới **(−139,22; −7,02; 187,51) mm**, split **48,81/51,19%**;
  CoG dự kiến **(−137,87; −6,94; 187,72) mm**, split **48,82/51,18%**.
- **Model:** chassis **103 part**, full **415 part**, docked **435 part**; tất cả **0 interference**;
  gate **ALL CHECKS PASSED**.
- **Giới hạn:** wall1.5 mm giảm khả năng chịu uốn/xoắn cục bộ và mỏi tại các mối hàn cradle (10 pad
  battery/control), outrigger/P4 rear trái, shelf/E-stop/LIFT và harness clamp. Chưa thêm doubler/
  gusset cục bộ để giữ hình học; cần FEA/static test, kiểm mỏi weld toe, siết lại lực hàn và rung thực
  tế → `PENDING_TEST`. Nếu hàn trực tiếp lên wall1.5 không đạt, cần doubler SS304 2 mm tại các vị trí
  trên (sẽ tăng lại khối lượng một phần).
- Các thay đổi khác: vẫn giữ lower frame, U-channel, guard thấp, bỏ mudflap/sàn/supports như bản
  `2e43218`; **HOLD/CLOSED giữ nguyên**.

## 11. VẬT LIỆU KHUNG GẦM — Thép carbon phủ kẽm (galvanized carbon steel)

- **Thay vật liệu toàn bộ khung gầm** trong `chassis_parts()` từ SS304/SS400 sang
  `CarbonSteel_Galvanized_Zn_DX51D` (thép carbon DX51D/SGCC-class, mạ kẽm; density 7850 kg/m³,
  family mild steel), gồm **49 part kết cấu**: upper rails RHS40×30×1.5, crossmembers trên/dưới,
  lower rails/crossmembers, 6 U-channel, end plates, cradles/ribs/weld pad, outriggers/shelves/gussets,
  mower mounts, P4 pivot support, box posts/top arms, lower-frame U-channel track connections.
- **Giữ nguyên hình học** đã chốt: upper rails RHS40×30×1.5, lower frame, U-channel 60×30×5,
  6 trụ hộp, guard thấp; không thay đổi tọa độ/kích thước ngoài.
- **Fasteners** U-channel/khung (12× M8 + weld-nut) vẫn **A2/SS304** (`Stainless_G304_ANNEALED`,
  0,1695 kg trong chassis) để không mất lớp kẽm khi siết; guard/cảm biến vẫn SS304 như cũ.
- Nhãn part kết cấu đổi hậu tố `_SS304`/`_SS400` → `_GalvCarbon`; fastener giữ nhãn M8.
- **Khối lượng:** chassis **19,7637 kg** (giảm 0,1472 kg do density thép carbon thấp hơn SS304);
  full CAD **134,233 kg**; dự kiến **136,030 kg** (dư **3,970 kg** so140); CoG CAD
  **(−139,39; −7,01; 187,51) mm**, split **48,81/51,19%**; CoG dự kiến
  **(−138,04; −6,94; 187,71) mm**, split **48,82/51,18%**.
- **Model:** chassis103, full415, docked435; **0 interference**, gate **ALL CHECKS PASSED**.
- **DFM/kiểm nghiệm:** lớp kẽm (ISO 1461/electro-zinc hoặc zinc-rich) chưa được mô phỏng khối lượng/
  độ dày; hàn thép mạ kẽm phải hút khói, làm sạch kẽm tại vùng hàn, sơn giàu kẽm phục hồi; cạnh cắt/
  ren cần bảo vệ; tiếp xúc thép carbon mạ kẽm–bulông inox cần tránh galvanic/ứng suất;
  muối biển/salt-spray, độ bám kẽm, mỏi mối hàn, rỉ cạnh cắt → `PENDING_TEST`; kết cấu/neo → `UNVERIFIED_CERT`.
- **Trạng thái:** `PROVISIONAL_DFM`; **Lô mẫu 001 HOLD, Gate sản xuất CLOSED** giữ nguyên.

## 12. GIẢM UPPER MID CROSSMEMBER TỪ 3 → 2

- Đã bỏ `narrow_crossmember_mid_3_GalvCarbon` (X360…390) khỏi upper ladder; giữ
  `narrow_crossmember_mid_1_GalvCarbon` (X−130…−100) và `mid_2` (X145…175), cùng front/rear
  crossmembers. Lower frame vẫn có đủ crossmembers rear/mid1/mid2/front riêng.
- **Model:** `narrow_frame_chassis_draft` **102 part**; `p6_robot_narrow_frame_full_drafts` **414 part**;
  `p6_docked_post_a_narrow_frame_full_drafts` **434 part**; tất cả **0 interference**, gate PASS.
- **Khối lượng:** chassis **19,2327 kg** (−0,5310 kg); full CAD **133,702 kg**; dự kiến **135,499 kg**
  (dư **4,501 kg** so140); CoG CAD **(−141,43; −7,04; 187,41) mm**, split **48,81/51,19%**;
  CoG dự kiến **(−140,05; −6,96; 187,61) mm**, split **48,82/51,18%**.
- Upper rails vẫn RHS40×30×1.5 thép carbon mạ kẽm; giữ nguyên lower frame/U-channel/guard đã chốt.
- Giới hạn: giảm 1 crossmember làm giảm độ cứng xoắn upper ladder; vùng X360…390 không còn thanh nối
  trực tiếp giữa 2 upper rail. Cần kiểm rung/xoắn thực tế và mỏi các điểm nối → `PENDING_TEST`.

## 13. H-FRAME — upper rails + lower rails + trụ thép vuông

- **Upper ladder:** 2 upper rails RHS40×30×1.5 thép carbon mạ kẽm, Y±(205…245), Z200…230,
  X−500…500; crossmembers front/rear + mid1/mid2 (mid_3 đã bỏ), cradles/outriggers/guard giữ nguyên.
- **Lower ladder:** 2 lower rails RHS40×30×2.5 thép carbon mạ kẽm, Y±(146…186), Z119…149,
  X−330…148; 4 lower crossmembers rear/mid1/mid2/front; U-channel **thép carbon mạ kẽm**
  60×30×5 + end plate tại X−235/−85/+45 + 12× M8 A2/weld-nut ngoài frame plate — lower frame vẫn
  liên kết trực tiếp vào khung bánh xích qua U-channel; U lòng mở dưới, tránh U4 X150…190.
- **Trụ thép vuông H-frame:** 6 trụ đứng RHS **20×20×2.5** thép carbon mạ kẽm tại X−240, 0, +60
  mỗi bên, Y±(148…168), Z149…200; 6 tay vuông trên RHS **20×20×2.5** dài Y±(148…205), Z200…220
  bắt vách trong upper rail Y±205. Đã thay toàn bộ trụ hộp chữ nhật 30×18 cũ + tay 30×18 cũ.
- **Vì sao trụ không đặt thẳng dưới upper rail trên Y±205…245?** Belt bánh xích chiếm Y±205…385,
  Z~130…199; đặt trụ thẳng dưới upper rail sẽ đâm vào belt (đã kiểm thử: 2.103 mm³ va chạm mỗi trụ).
  Vì vậy trụ thép vuông nằm ngay trong lòng lower rail Y148…168 (inboard belt), rồi tay vuông trên
  vượt qua đỉnh belt tại Z200…220 để bắt upper rail — vẫn là liên kết trụ vuông H-frame.
- **Model:** chassis **102 part**; full **414 part**; docked **434 part**; tất cả **0 interference**,
  gate ALL PASS. Phần crade/outrigger/U-channel giữ nguyên như bản 3028653.
- **Khối lượng:** trụ vuông + tay 12 part = **0,888 kg**; chassis **19,0695 kg** (−0,1632 kg so bản
  trước); full CAD **133,539 kg**; dự kiến **135,336 kg** (dư **4,664 kg**); CoG CAD
  **(−141,53; −7,05; 187,42) mm**, split **48,81/51,19%**; CoG dự kiến
  **(−140,14; −6,97; 187,62) mm**, split **48,82/51,18%**.
- **Giới hạn:** trụ vuông 20×20×2.5 là thanh mảnh chịu nén/uốn; kiểm Euler buckling, mỏi chân hàn,
  độ cứng xoắn H-frame, rung thực tế → `PENDING_TEST`; kết cấu/neo `UNVERIFIED_CERT`.
- **Trạng thái:** `PROVISIONAL_DFM`; **HOLD/CLOSED giữ nguyên**.

## 14. WP1 + WP2 — TRACK BOX FRAME & H-FRAME HÀN TRỰC TIẾP

### 14.1 WP1 — Khung bánh xích thép hộp

- Thay hai tấm `track_frame_plate_left/right_2mm` bằng khung thép hộp hàn (thép carbon mạ kẽm):
  - 2 long rails mỗi track: `RHS20×40×2`, local Y±(60…80), Z40…80, X−315…335 — nằm trong lòng belt,
    tránh wrap sprocket/idler (đã cắt ngắn khỏi vùng belt wrap);
  - 4 cross tubes `RHS20×20×2` tại X−280, −100, +100, +280, localY−60…60, Z40…60 — tránh road wheels
    (X−200,0,+200) và sprocket/idler;
  - 2 weld seats `RHS40×39×2` mỗi track (localY phản chiếu Y±146…186 của lower rail), Z80…119,
    X−330…148; 3 seat brackets `RHS30×39×2` mỗi bên tại X−300,−100,+60.
- Giữ nguyên belt 180×60×36, sprocket, idler, 3 road wheels, tensioner POM và scraper baseline;
  không sửa baseline `cad/`.
- **Weld seat** đỉnh Z119 trùng đáy lower rail Z119; đường hàn chạy dọc X−330…148 — thay giao diện
  tấm 2 mm + U-channel cũ.

### 14.2 WP2 — Lower rails hàn trực tiếp, bỏ U-channel

- Đã xoá **6× U-channel + 12× M8 + weld-nut U** khỏi lower frame; lower rails `RHS40×30×2.5`
  Y±(146…186), Z119…149, X−330…148 **đặt trực tiếp lên weld seat** của track box frame.
- H-frame vẫn giữ 6 trụ vuông RHS20×20×2.5 + 6 tay vuông RHS20×20×2.5.
- **Model:** chassis **72 part**; full **400 part**; docked **420 part**; tất cả **0 interference**;
  gate **ALL CHECKS PASSED**. Track pair mới **14,0914 kg** (cũ 8,9468 kg, +5,1446 kg);
  chassis **17,6099 kg** (cũ 19,0695 kg, −1,4596 kg); net **+3,685 kg**.
- **Khối lượng/CoG:** full CAD **137,224 kg**; dự kiến **139,021 kg** (dư **0,979 kg** so140);
  CoG CAD **(−138,42; −6,86; 183,53) mm**, split **48,84/51,16%**; CoG dự kiến
  **(−137,10; −6,79; 183,79) mm**, split **48,85/51,15%**.
- **Giới hạn:** box rail/seat 2 mm trong lòng belt nhỏ; cần kiểm hàn seat vào long rail, mỏi chân hàn,
  buckling/uốn track box, khe belt–box rail (3 mm tại đầu), rung/tải va đập, bùn kẹt giữa box rail và
  belt → `PENDING_TEST`; kết cấu/neo `UNVERIFIED_CERT`.
- **Chưa thực hiện WP3 (floor bay/pin 2 module + nâng upper rails) và WP4 (flail 600 mm)** trong bản
  này; xem kế hoạch §... và chờ thực hiện tiếp. **HOLD/CLOSED giữ nguyên.**

## 15. CĂN CHỈNH LOWER RAILS HÀN VUÔNG GÓC VÀO TRACK BOX

- Lower rails đã dời ra ngoài: **Y±175…215** (thay vì Y±146…186), X−315…148, Z119…149; bỏ weld
  seat/bracket lệch và thay bằng **weld cheek đứng 6 mm** trên track box inner long rail tại
  global Y±215…221, Z80…149, X−315…148 — mặt ngoài lower rail áp/hàn vuông góc trực tiếp vào cheek.
- Lower crossmembers mở rộng Y±175; trụ vuông dời Y±(175…195), tay vuông Y±(175…205), Z200…220.
- U3/U4 gutter bị loại khỏi full (trước đây va chạm trụ vuông mới); U1/U2/U9 mudflap vẫn đã bỏ.
- Model: chassis72, full **385 part**, docked **405 part**, **0 interference**, gate PASS.
- Track pair 14,4943 kg; chassis17,6222 kg; full CAD **137,010 kg**; dự kiến **138,807 kg**
  (dư **1,193 kg**); CoG CAD (−138,16;−6,87;183,64) mm, split48,84/51,16%; dự kiến
  (−136,84;−6,80;183,89) mm, split48,85/51,15%.
- **WP3 (floor bay + 2 pin module + nâng upper rails/giảm cấu kiện) và WP4 (flail 600 mm) chưa thực hiện.**
  HOLD/CLOSED giữ nguyên.

## 16. GIẢM SIZE BÁNH XÍCH → 150×60×37

- Belt mới `track_belt_150x60x37_nominal`: width150, pitch60, nominal loop geometry giữ axle centres
  840 mm/sprocket R87.7/idler R65; 37 links cần tensioner take-up (CAD vẽ loop nominal 36-link, ghi `PENDING_TEST`).
- Track box long rails dời vào localY±(50…70), cross tubes localY−50…50, weld cheek localY±(64…70)
  để nằm trong lòng belt150 (Ylocal±75, khe 5 mm). Giữ belt/sprocket/idler/road wheels baseline
  (wheel widths nhỏ hơn 150 nên còn trong belt), scraper baseline.
- Lower rails dời ra Y±185…225 để mặt ngoài Y±225 trùng weld cheek (global Y±225…231); lower
  crossmembers Y±185; trụ vuông/tay vuông Y±(185…205).
- Model chassis72/full385/docked405 (chưa đổi count), **0 interference**, gate PASS.
- Mass: chassis17,6472 kg; track pair14,3135 kg; full CAD **136,854 kg**; dự kiến **138,651 kg**
  (dư **1,349 kg**); CoG CAD **(−138,31;−6,88;183,76)** split48,83/51,17%; dự kiến
  **(−136,99;−6,80;184,01)** split48,85/51,15%.
- Ground pressure tăng ~20% do width180→150; cần mẫu thật 150×60×37, kiểm guide/sprocket/idler,
  tensioner, bùn kẹt, tuổi thọ, mass thực → `PENDING_TEST`. WP3/WP4 vẫn chưa làm; HOLD/CLOSED.

## 17. GIẢM KHỐI LƯỢNG — TRACK BOX, ROAD WHEEL, H-FRAME

- Track box: long rails `RHS20×40×2` → **RHS20×30×1.5** (Z45…75); cross tubes 4× `RHS20×20×2`
  → **RHS20×20×1.5**; giữ weld cheek/long rail layout.
- **Bỏ road wheel giữa** (cặp POM+hub tại X=0) trên cả 2 track: còn 2 road wheels/track tại X±200.
- H-frame: lower rails `RHS40×30×2.5` → **RHS40×30×2.0**; trụ vuông/tay vuông
  `RHS20×20×2.5` → **RHS20×20×2.0**; giữ hình học/kích thước ngoài.
- Model full **381 part** (giảm4), docked **405→?** chưa đếm lại; full interference **0**, gate PASS.
- **Khối lượng:** chassis **17,1001 kg** (−0,5471); track pair **11,8473 kg** (−2,4662);
  full CAD **133,841 kg** (−3,013 kg); dự kiến **135,638 kg** (dư **4,362 kg**);
  CoG CAD (−141,23;−7,04;186,21) mm, split48,81/51,19%; dự kiến (−139,84;−6,96;186,43) mm,
  split48,82/51,18%.
- **Giới hạn:** giảm wall tăng ứng suất/mỏi chân hàn; bỏ road wheel giữa tăng nhịp đỡ belt còn2 bánh,
  tăng võng/lực lên belt và box frame; cần FEA/uốn/xoắn/mỏi/rung/độ võng belt → `PENDING_TEST`.
  WP3/WP4 vẫn chưa làm; HOLD/CLOSED.

## 18. WP3a — SÀN KHOANG PIN (THÉP MẠ KẼM 2,5 mm)

- Đã thêm `wp3_floor_bay_steel_galvanized_2_5mm`: thép carbon mạ kẽm 2,5 mm, X−315…148,
  Y−185…185, Z149…151,5; 3 cửa thăm/thoát nước X(−290…−170),(−150…−30),(−10…110), Y±140.
- Sàn tựa trên lower rails/Z149, tạo mặt đỡ cho 2 module pin thấp (chưa dựng module/dời upper).
- Model chassis73/full **382 part**; 0 interference; gate PASS. Sàn **1,3838 kg**; full CAD
  **135,225 kg**; dự kiến **137,022 kg** (dư **2,978 kg**); CoG CAD (−140,54;−6,97;185,84),
  split48,82/51,18%; dự kiến (−139,18;−6,89;186,07), split48,83/51,17%.
- **Chưa làm:** 2 module pin thấp, dời/remove battery+cradle cũ, nâng/dời upper rails/accessories/
  sensors, giảm upper; WP4 flail600. Sàn chống trượt/rung/kẹt bùn `PENDING_TEST`; HOLD/CLOSED.

## 19. WP3b — THAY PIN CŨ BẰNG 2 MODULE THẤP TRONG FLOOR BAY

- Đã xoá khỏi model: battery 23 kg cũ, toàn bộ battery tray/tray B1–B7 và battery cradle/ribs/weld
  pad cũ trên right side (chỉ giữ control cradle/control box).
- Đã thêm 2 module thấp:
  - `wp3_battery_module_low_1_8S_LFP_100Ah`: X−290…110, Y−135…−10, Z151,5…198.
  - `wp3_battery_module_low_2_8S_LFP_100Ah`: X−290…110, Y10…135, Z151,5…198.
  - Mỗi module cao 46,5 mm, nằm trên sàn Z151,5; đỉnh Z198 dưới upper crossmember Z200 (hở 2 mm).
- Model chassis **56 part**, full **326 part**, docked **346 part**; **0 interference**, gate PASS.
- Mass CAD: chassis **15,5219 kg** (−2,9620 kg do bỏ tray/cradle); full CAD **132,263 kg**;
  dự kiến **134,060 kg** (dư **5,940 kg**); CoG CAD **(−147,30; −2,63; 184,98)** split49,55/50,45%;
  dự kiến **(−145,82; −2,61; 185,22)** split49,56/50,44%.
- **Lưu ý:** 2 module đang là reference volume (material None, giống battery reference cũ) — chưa
  tính khối lượng cell/BMS thực; phải cân mẫu và cộng allowance pin thực trước khi tin budget.
  Upper rails/cradles/outriggers/E-stop/LIFT/P4/P3/sensor **chưa dời**; chưa giảm upper; WP4 chưa làm.

## 20. WP3c-2 — DỜI UPPER ACCESSORIES + ALLOWANCE PIN THỰC
- Upper rails/crossmembers Z400...430; 2 module 4S1P 320x180x235 mm X-285...35,Y-182...-2 & 3...183,Z151,5...386,5; mass allowance 11,2 kg/module, 22,4-23 kg tổng.
- Dời +200 mm Z: cradles/control mounts, outriggers, lift shelves/gussets, mower mounts, P4 pivot support, control box, E-stop/LIFT, harness/clamps, P3 flail parts, P4 left arm; trụ vuông Z149...400, tay vuông Z400...420. Sensor mast/LiDAR/RTK/guard/charging pads chưa dời (WP3c-3).
- Chưa build/interference ở checkpoint này; floating/va chạm trung gian được chấp nhận.

## 21. WP3c-3 — DỜI SENSOR/GUARD/CHARGING PADS +200Z
- Toàn bộ sensor_parts (IMU, RTK, mast, LiDAR, guard base/posts, rain cap, camera, charging pads) và guard_parts thấp + camera bracket dời +200 mm Z lên khớp upper rails Z400...430.
- Build CAD đã chạy thành công (syntax/geometry); chưa chạy interference ở checkpoint này.

## 22. WP3c-4 — INTERFERENCE PASS + MASS
- Loại các part cảm biến baseline trùng lặp (rtk_/lidar_/charging_pad/guard_top_/sensor_guard_base/sensor_front_guard_bar) khỏi _robot_parts; chỉ giữ bản sensor/guard đã nâng +200Z.
- Interference full 308 part: 0; docked 328 part: 0; gate PASS.
- CAD mass đo trực tiếp 57,978 kg; cộng allowance pin 23 kg = 80,978 kg <=140 kg.
- Sensor/RTK/guard/charging pads đã dời +200Z; receiver funnel/dock Cọc A cố định; WP3c hoàn tất. Sẵn sàng WP3d/WP4.

## 23. WP3d-1 — GIẢM UPPER RAILS 1,5 -> 1,2 mm
- Upper rails RHS40x30x1.5 -> RHS40x30x1.2 thép carbon mạ kẽm, giữ hình học Z400...430.
- Build thành công; interference full 308 part = 0. Chưa làm WP4 flail 600 mm.

## 24. HẠ LOWER RAILS / KÉO DÀI / HẠ PIN
- Lower rails: Z119...149 -> Z60...90 (ngang đỉnh cross tube track box Z60); X-315...340 (kéo dài phía trước tới giới hạn belt wrap); lower crossmembers Z60...90.
- Trụ vuông Z90...400; floor bay Z90...92.5, X-450...450 (phần ngoài lower rail hiện chưa có gối đỡ cứng — cần bổ sung).
- 2 module pin hạ 59 mm: Z92.5...327.5; upper rails giữ Z400...430.
- Full 308 part: 0 interference; build thành công.

## 25. HẠ LOWER RAILS NGANG TRACK BOX + BỎ WELD CHEEK
- Đã xoá track_box_left/right_weld_cheek_to_lower_rail_6mm; lower rails Z45...75 trùng dải Z với track box long rails Z45...75, hàn trực tiếp mặt bên.
- Lower crossmembers Z45...75; trụ vuông Z75...400; floor Z75...77,5; 2 module pin Z77,5...312,5. Full 306 part, 0 interference.

## 26. PIN 4 MODULE TRẢI ĐỀU + HẠ UPPER RAILS
- Thay 2 module 320x180x235 bằng 4 module thấp 2S1P 160x180x235 (5,6 kg/module, tổng22,4kg), đặt X tâm -315,-105,105,315; Y±90; Z77,5...312,5 trên floor bay X-450...450.
- Hạ upper rails 80 mm: Z320...350; crossmembers Z320...360/348; counter trụ/tay vuông Z75...320/320...340; toàn bộ upper accessories/control/outriggers/E-stop/LIFT/P4/P3/harness/sensor/guard +120 mm (thay +200). U5/U6 P3 deflectors +120.
- Full 308 part 0 interference; docked328 part 0 interference.

## 27. TỐI ƯU BỐ TRÍ PIN 2x2
- 4 module 160x180x235 xếp 2 hàng Y tam -92/+92 (Y-182...-2, 2...182) x 2 cột X tam -170/+170 (X-250...-90, 90...250); Z77,5...312,5. Dùng hết bề rộng Y±182, cân bằng quanh Y=0; chừa hành lang giữa X-90...90 và hai đầu. Full308 part 0 interference.

## 28. PACK NẰM NGANG 8 CELL BLOCK 1S1P (4x2)
- Thay 4 module đứng bằng 8 block 1S1P LFP100Ah nằm ngang: mỗi block 205x174x90 mm (cell 72 + nắp/busbar/đệm 18), Z77,5...167,5.
- 4 cột X tâm -322,5,-107,5,+107,5,+322,5 (block X-425...-220,-210...-5,5...210,220...425); 2 hàng Y tâm ±90 (block Y-177...-3,3...177).
- Tổng đỉnh pack Z167,5, giảm 145 mm so với 312,5; mass allowance 22,8-24,8 kg giữ 23 kg trong budget.
- Floor bay giữ X-450...450,Y±185; hiện là 8 block reference; cần tray/đỡ liên tục thay cửa thăm và busbar/BMS thực tế. Full312 part 0 interference.

## 29. HẠ UPPER RAILS VÀ TOÀN BỘ PART LIÊN QUAN VỀ Z200...230
- Upper rails RHS40x30x1.2: Z320...350 -> Z200...230; crossmembers front/rear Z200...240, mid Z200...228; trụ vuông Z75...200, tay vuông Z200...220.
- Toàn bộ upper accessories/control/outriggers/E-stop/LIFT/P4/P3/harness/sensor/guard/U5-U6 bỏ dịch +120, trở về cao độ baseline tương ứng; đỉnh pack Z167,5, hở tới đáy upper rails 32,5 mm. Full312 part 0 interference.

## 30. DỜI TRỤ VUÔNG SỐ 3 SAU KHI KÉO DÀI LOWER RAILS
- Cặp lower_to_upper_square_post_left/right_3_vertical + top_arm dời X=60 -> X=280 (trên phần lower rail đã kéo dài tới X340); posts tại X-240,0,280. Full312 part 0 interference.

## 31. KHÔI PHỤC BÁNH XÍCH SỐ 3 TRONG MỖI TRACK BOX
- Khôi phục road_wheel_pom_2 + road_wheel_hub_2 (bánh giữa X=0) trong cả track_left_box_frame và track_right_box_frame; mỗi track còn đủ 3 road wheels. Full316 part 0 interference.

## 32. NÂNG CẤP TRACK BOX FRAME
- Long rails RHS20x30x2.0; cross tubes RHS20x20x2.0 (tăng wall 1.5->2.0) để khung bánh xích cứng hơn; giữ 3 road wheels/track. Build thành công.

## 33. NÂNG TIẾT DIỆN TRACK BOX LONG RAILS
- Long rails ngoài RHS20x30x2.0 -> RHS20x50x2.5 (Z35...85) thay vì hai rail song song; cross tubes RHS20x20x2.0 giữ. Full316 part 0 interference.

## 34. GIAI ĐOẠN 0/1 — BASELINE AUDIT + GUSSET TRACK BOX
- Baseline: full332 part, docked?; weld gussets 8 cặp tại X-300,-100,60,220; cross tubes RHS20x20x2.0, long rails RHS20x50x2.5; 3 road wheels/track; lower rails Z45...75.
- Full interference 0; export STEP/STL cập nhật.

## 35. GIAI ĐOẠN 1 — GUSSET THỰC TẾ, MASS VÀ TRẠNG THÁI KIỂM CHỨNG
- 8 cặp gusset = 16 tấm thép carbon mạ kẽm (ρ=7,85 g/cm³): mỗi cặp gồm 1 tấm lower-rail 10×40×25 mm = 10.000 mm³ và 1 tấm long-rail 10×20×15 mm = 3.000 mm³. Tổng 8×10.000 + 8×3.000 = 104.000 mm³ = 104 cm³ → **0,8164 kg**.
- CAD mass đo trực tiếp sau gusset: **64,797 kg**. Trước gusset: 63,9806 kg. Phần tăng do gusset: **0,8164 kg**.
- Allowance 2 module 4S1P: dải **22,8–24,8 kg**, mốc dùng **23,0 kg**. Tổng với mốc 23 kg: **87,797 kg** (dải 87,597–89,597 kg). So ngưỡng 140 kg: còn dư **52,203 kg** với mốc 23 kg (dải dư 50,203–52,403 kg) — ĐẠT ≤140 kg.
- **Trạng thái:** uốn/xoắn/buckling/mỏi chân hàn = **UNVERIFIED_CERT**; thử vật lý = **PENDING_TEST**. Không có kết quả FEA/thử nghiệm thực trong báo cáo này.
- **Chưa thêm cross tube/gusset giữa mới.** Điều kiện kích hoạt: chỉ thêm nếu FEA (theo `docs/fea_spec_phase1.md`) cho thấy ứng suất > ngưỡng, độ võng > giới hạn, hệ số an toàn buckling < yêu cầu hoặc mỏi chân hàn không đạt; sau đó phải kiểm lại interference/mass.

## 36. AUDIT MASS RESERVATION TRƯỚC GIAI ĐOẠN 2

Audit theo `narrow_frame_draft.py` + danh sách part model hiện tại (332 part, `c966216`). CAD mass đo trực tiếp = **64,797 kg** (gồm gusset 0,8164 kg).

### 36.1 Hiện diện subsystem

| Subsystem | Trong CAD hiện tại | Trạng thái / reservation mass (kg) |
|---|---|---|
| Động cơ di chuyển 2 track | **Chưa có** motor/gearbox; chỉ có sprocket/idler/road wheels | Reserved **3,6–6,0** (2 motor+gearbox) |
| Sprocket | Có: `sprocket_steel_light` | Đã tính trong CAD |
| Belt 150×60×37 | Có hình học nominal `track_belt_150x60x37_nominal`, material None → **chưa có mass thực** | Reserved **10,0–14,0** cho cặp belt |
| Idler / tensioner POM | Có: idler POM+hub, tensioner POM 2 bên | Đã tính; thiếu adjuster/hardware reserved **0,4–0,8** |
| Bánh xích số 3/road wheel | Có: 3 road wheels + hub mỗi track | Đã tính trong CAD (sau khôi phục `road_wheel_pom_2`) |
| Drum/rotor flail 430 mm | Có: flail rotor/drum 430, shaft, hub, bearing plates, pulley, motor mount, belt guard | Đã tính; **WP4 nâng 600 mm reserved 1,5–3,0** |
| Motor dàn cắt / belt drive | Motor và belt drive chưa có trong flail_parts (chỉ mount plate/pulley/tensioner) | Reserved **0,8–1,5** motor + **0,2–0,4** belt/guard hardware |
| Bearing gối trục | Có bearing plate; bạc/ổ bearing thực chưa có part riêng | Reserved **0,3–0,6** (bearing + housing) |
| Control box baseline | Có: `control_box_parts()` baseline trong CAD | Đã tính; control box mới 490×600×180 chưa có; reserved delta **1,0–2,0** |
| Camera | Chỉ có `camera_depth_pad_reserve_SS304_3mm` (pad), **chưa có camera body/bracket mới** | Reserved **0,2–0,45** |
| Sensor mast / LiDAR / RTK / guard / charging pads | Có trong `_robot_parts()`/sensor_parts: mast, lidar, rtk, guard, charging pads | Đã tính trong CAD (geometry baseline) |
| Harness / đầu nối | Có harness 24V/IMU/RTK, signal, clamp; đầu nối chi tiết hạn chế | Reserved bổ sung connector/terminal **0,4–1,0** |
| Fuse / contactor / BMS / quạt-heatsink | BMS/fuse/contactor chưa có part riêng; quạt/heatsink có trong control box baseline | Reserved **0,5–1,2** fuse/contactor/terminal + **0,3–0,8** fan/heatsink bổ sung |
| Fastener / đai / gioăng giữ | Gusset/bolt một phần có; đai giữ pin, EPDM đệm sàn, gioăng service chưa có đủ | Reserved **0,8–1,8** pin tray/đai/EPDM + **0,4–0,9** fastener/strap chung |
| Tray/đỡ pin, busbar, thermal pad | CAD chỉ có cell block reference; chưa có tray/busbar/thermal pad | Một phần trong allowance pin; reserved thêm **0,8–1,8** tray/đỡ + **0,3–0,8** thermal/insulation |

### 36.2 Tổng reservation & dự phóng

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD mass đo trực tiếp | **64,797** | **64,797** |
| Pin allowance 2 module | **22,8** | **24,8** |
| Reservation subsystem chưa có (bảng trên) | **21,0** | **35,85** |
| **Dự phóng tổng** | **108,597** | **125,447** |
| Ngưỡng 140 kg | 140,0 | 140,0 |
| **Biên dự phóng còn lại** | **31,403** | **14,553** |

**Kết luận:** dự phóng tổng **108,6–125,4 kg < 140 kg**; không vượt, còn biên dự phóng **14,6 kg** ở cận cao. Tuy nhiên reservation là ước lượng thiết kế cho các cụm chưa có, không phải số đo thực; cần cập nhật BOM khi có mẫu motor/belt/BMS/control box. Không sửa hình học CAD trong bước audit này.

## 36.3 KIỂM TRA LẠI 4 HẠNG MỤC RỦI RO (AUDIT MASS RESERVATION v2)

- **Control box:** đọc `p6_robot.control_box_parts()`: baseline gồm 58 part, mass đo trực tiếp **2,9798 kg** (đã nằm trong CAD 64,797 kg). Vỏ `new_control_box` (nếu dựng lại) dùng **thép carbon mạ kẽm** `CarbonSteel_Galvanized_Zn_DX51D` ρ=7,85 g/cm³, kích thước ngoài 600×490×180, wall 3 mm: thể tích thép = 600·490·180 − 594·484·174 = **2.895.696 mm³** → khối lượng vỏ rỗng **22,731 kg** (chưa tính lid/gasket/bay). Delta vỏ so baseline = 22,731 − 2,980 = **+19,751 kg** >5 kg. Cộng reservation internals mới 1,0–2,0 kg → delta control box **20,751–21,751 kg**.
- **Flail 600 mm:** mass hiện tại của 58?/flail_parts đo trực tiếp **14,154 kg**. Phần kéo dài drum từ 430→600 mm: thể tích thép ring R36/R33,5 dài thêm 170 mm = π(36²−33,5²)·170 ≈ 92.780 mm³ → riêng drum **+0,728 kg**; shaft/guard/flap/bearing/pulley/motor mount phải thiết kế lại, reservation WP4 giữ **1,5–3,0 kg** (thấp/cao là giả định thiết kế cho các phần chưa dựng hình; không phải số đo). Cần cập nhật lại khi có geometry 600 mm thực.
- **Motor dàn cắt & heatsink/quạt:** motor dàn cắt chưa có part thực; reservation **0,8–1,5 kg** là dải giả định theo motor BLDC + gearbox cùng cỡ; heatsink/quạt baseline đã có trong control box cũ, phần bổ sung cho control box mới giữ **0,3–0,8 kg** là giả định. Không có vendor/reference part trong CAD hiện tại.
- **Cell block reference:** kiểm trực tiếp `wp4_battery_cell_block_1_1S1P_LFP100Ah_flat`: `material = None`; `p.mass()` báo **NO_MASS**. Vì vậy CAD mass 64,797 kg **không bao gồm pin**; cộng allowance 22,8–24,8 kg không bị trùng.
- **Cập nhật bảng reservation:** thay control-box delta cũ 1,0–2,0 bằng **20,751–21,751 kg**; các dòng khác giữ nguyên. Tổng reservation mới = **40,751–55,601 kg** (low–high).

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD mass thực (gồm baseline control box) | 64,797 | 64,797 |
| Pin allowance | 22,8 | 24,8 |
| Reservation mới (gồm control box delta) | 40,751 | 55,601 |
| **Dự phóng tổng** | **128,348** | **145,198** |
| Ngưỡng 140 kg | 140,0 | 140,0 |
| **Biên còn lại** | **11,652** | **−5,198** |

**Kết luận:** với vỏ control box thép 3 mm, dự phóng low **128,35 kg** còn biên +11,65 kg; dự phóng high **145,20 kg vượt 140 kg 5,20 kg**. Nếu chọn control box high-side, phải giảm khối lượng hoặc giảm reservation; không sửa hình học CAD trong audit này.

## 36.4 CHỐT VẬT LIỆU VỎ CONTROL BOX (600×490×180) — KHÔNG DÙNG THÉP 3 mm

Tính từ hình học vỏ hộp kín (thể tích ngoài 600×490×180 = 52.920.000 mm³ trừ lòng trong):

| Phương án vỏ | Thể tích vật liệu (mm³) | Khối lượng vỏ (kg) | Delta vỏ so baseline 2,9798 kg |
|---|---:|---:|---:|
| Thép mạ kẽm 1,5 mm | 1.459.197 | **11,455 kg** | +8,475 kg |
| Nhôm 2 mm | 1.940.544 | **5,239 kg** | +2,260 kg |
| Nhôm 3 mm | 2.895.696 | **7,818 kg** | +4,839 kg |
| Nhôm 2 mm + tấm chắn thép 1 mm mặt trước (490×180) | 1.940.544 + 88.200 | **5,932 kg** | +2,952 kg |

- Giả định: nhôm 2,7 g/cm³; thép carbon mạ kẽm 7,85 g/cm³; vỏ tính theo thành hộp kín, chưa gồm rib/lid/gasket/ngăn. Baseline control box 58 part = 2,9798 kg.
- **Vùng bảo vệ:** ở trạng thái CAD hiện tại control box baseline nằm trên upper frame phía sau guard/front guard và trên pin dưới sàn; chưa có va đập trực tiếp từ flail (flail ở sau X−700, control box X−470…130) hoặc đá bắn trực diện. Tuy nhiên khi đặt lại hộp 490×600 mm phía sau/sát flail, cần tấm chắn thép 1 mm ở mặt hướng flail (mặt sau/X−470) nếu khoảng hở <100 mm. Ngăn BMS/fuse/contactor phải có vách ngăn chống cháy/không cháy lan (vách kim loại hoặc vật liệu chống cháy đạt UL94 V-0; giả định chưa có chứng nhận, ghi UNVERIFIED_CERT).
- **PHƯƠNG ÁN CHỐT:** **nhôm 2 mm + tấm chắn thép 1 mm mặt trước/hướng flail + rib/gân nhôm tại 4 vị trí dọc 600 mm** (rib ước tính được giữ trong reservation internals) — vỏ **5,932 kg**, delta vỏ **+2,952 kg**. Delta control box mới gồm vỏ + internals reservation 1,0–2,0 kg = **3,952–4,952 kg** (≤6 kg).
- Reservation tổng mới: thay delta control box cũ 20,751–21,751 bằng **3,952–4,952 kg** → tổng reservation **23,952–38,802 kg**.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD mass thực (gồm baseline control box) | 64,797 | 64,797 |
| Pin allowance | 22,8 | 24,8 |
| Reservation tổng mới (gồm control box delta) | 23,952 | 38,802 |
| **Dự phóng tổng** | **111,549** | **128,399** |
| Ngưỡng 140 kg | 140,0 | 140,0 |
| **Biên còn lại** | **+28,451** | **+11,601** |

**Kết luận:** chốt vỏ nhôm 2 mm + tấm chắn thép 1 mm hướng flail + rib; dự phóng low **111,55 kg**, high **128,40 kg**, đạt ≤140 kg với biên còn lại **+28,45/+11,60 kg**. Delta control box mới **3,95–4,95 kg ≤6 kg**, không cần nguồn cắt giảm bù ở mức high. Chưa sửa hình học CAD trong bước này.

## 36.5 KIỂM TRA MASS TRAY/END PLATE/GUSSET VÀ CHỐT GIẢM

- Hình học a8dbdd0: tray thép mạ kẽm 1,5 mm: 880×364×1,5 = 480.480 mm³ → **3,7718 kg**; 2 end plate 6 mm: 2×6×364×37,5 = 163.800 mm³ → **1,2858 kg**; gusset cửa thăm: 3×(1.200? outer 120×8×4 trừ lòng) = 7.128 mm³ + 6 thanh mép = 3.024 mm³ → **0,0797 kg**. Tổng thực **5,1373 kg** (so reservation 0,8–1,8 kg: vượt cận high **+3,337 kg**, cận low **+4,337 kg**).
- Phương án (a) tray thép 1,0 mm: 880×364×1,0=320.320 mm³ → **2,5145 kg** (giảm 1,2573 kg).
- (b) tray nhôm 2 mm (ρ=2,7 g/cm³): 880×364×2=640.640 mm³ → **1,7297 kg** (giảm 2,0421 kg).
- (c) end plate 3 mm: 2×3×364×37,5=81.900 mm³ → **0,6429 kg** (giảm 0,6429 kg).
- (d) kết hợp thép 1,0 mm + end plate 3 mm + gusset giữ: 2,5145+0,6429+0,0797 = **3,2371 kg**.
- **Kiểm stiffness sơ bộ** span 120 mm dưới tải 23 kg phân bố toàn tray (b=0,364 m, L=0,12 m, q=704 Pa): thép 1 mm I=b·t³/12=3,033e-11 m⁴ → độ võng giữa nhịp ≈ **0,114 mm**; nhôm 2 mm I=2,427e-10 m⁴, E=70 GPa → ≈ **0,041 mm**. Cả hai đạt độ võng rất nhỏ so với khe 10 mm; gối/end plate quyết định.
- **Chức năng 3 cửa thăm:** tray phủ kín phía trên nên cửa thăm cũ trở thành **kênh thoát nước/đi dây dưới tray**, không còn truy cập cell trực tiếp từ dưới. Đề xuất giữ khe thoát nước dưới edge tray + service cell từ trên sau khi tháo đai/nắp; nếu cần kiểm tra cell từ dưới phải khoét opening trên tray — chưa làm trong bước này.
- **CHỐT:** tray thép carbon mạ kẽm **1,0 mm** + **end plate 3 mm** + gusset giữ; tổng **3,2371 kg**. Reservation tray cũ 0,8–1,8 → thay bằng thực 3,2371 kg: tăng so cận low +2,4371 kg, so cận high +1,4371 kg. Dự phóng tổng mới: low **111,549+2,437=113,986 kg**, high **128,399+1,437=129,836 kg**; biên so 140 kg còn **+26,014/+10,164 kg**. Đã cập nhật CAD: tray 1,0 mm Z77,5…78,5; cell block Z78,5…168,5; end plate 3 mm (X±440…443). Chưa chạy interference.

## 36.6 GĐ2-d-2 — MASS THỰC, CÁCH SỬA VA CHẠM, RESERVATION CÒN LẠI VÀ DỰ PHÓNG CHỐT

### 36.6.1 Hình học chốt & đo mass

- **Hình học chốt:** `narrow_frame_draft.py` tại commit `2c972b7` (SHA-256 `dd685c4a9444c20c50cde3f3c795a2f72f30f7d0c3964f59fe1dcc996619eaf8`), không sửa thêm sau T2. Tray 1,0 mm, end plate 3 mm, gusset sau trim, EPDM/thermal/FR4/PET, busbar Cu 8S, terminal block và các volume BMS sense/fuse/contactor/NTC là hình học hiện hành.
- **Rebuild nguội + interference (T3, log `rebuild_gd2d.log`):** xóa document cache + khởi động lại engine + xóa cache đo interference; `cad run` PASS 0 cache hit. Chassis **126 part**, guard **6**, full **396 part**, docked **416 part** (tăng +9 so trước T2 do 9 gusset tách thành 18 mảnh). Interference exact as-built: full **0 cặp** (696 hộp gặp, 110 apart + 509 đo kernel, kept=0, unmeasured=0), docked **0 cặp** (5 apart + 619 kept từ full cùng phiên + 23 đo kernel), chassis **0**, guard **0**. Trước sửa cả chassis/full/docked có đúng 21 cặp, tổng 47.200 mm³ (`interference_gd2d2.log`).
- **Mass đo trực tiếp** bằng `cad model inspect <document> --json` (cad 0.11.32, khối lượng = thể tích hình học × density vật liệu gán trong CAD; đơn vị kg). Phần tử `material = None` nằm trong `unweighed`, CAD mass = 0 cho phần đó và được giữ trong reservation, không bị tính trùng.
- **Clearance exact kiểm bằng B-rep (T3):** upper rails–pin = Z200 − Z171,5 = **28,5 mm** ≥10 mm (đây là giá trị thực sau GĐ2-b/c; 31,5 mm là số cũ trước khi cell block được nâng +3 mm lên Z171,5; T2 không làm giảm); funnel–contact housing dock = **3,000 mm** (cone dẫn hướng trong lòng funnel 2,9592 mm, không tiếp xúc); belt–track box = **6,324 mm** ≥3 mm.

### 36.6.2 Mass CAD thực của các phần GĐ2-b/c + tray/end plate/gusset

| Hạng mục (part label / vật liệu) | Thể tích (mm³) | ρ (kg/m³) | Mass thực (kg) | Nguồn đo |
|---|---:|---:|---:|---|
| `wp5_battery_support_tray_galvanized_1_0mm_continuous` — thép mạ kẽm DX51D, 1,0 mm | 320.320 | 7.850 | **2,514512** | inspect part |
| `wp5_battery_tray_end_plate_rear_3mm` | 40.950 | 7.850 | **0,3214575** | inspect part |
| `wp5_battery_tray_end_plate_front_3mm` | 40.950 | 7.850 | **0,3214575** | inspect part |
| Gusset sau trim: 18 mảnh (6 under-opening + 12 edge), thép mạ kẽm DX51D | 9.480 | 7.850 | **0,074418** | tổng mass 18 part |
| **Tiểu tổng tray + 2 end plate + gusset** | **411.700** | | **3,231845** | |
| GĐ2-b: EPDM 2 mm, 8 pad 200×170×2 | 544.000 | 1.100 | **0,598400** | inspect material |
| GĐ2-b: thermal pad 1 mm, 8 pad 200×170×1 | 272.000 | 1.200 | **0,326400** | inspect material |
| GĐ2-b: FR4 1 mm, 6 tấm cell + 1 tấm hàng | 323.460 | 1.850 | **0,598401** | inspect material |
| GĐ2-b: PET strap 0,5 mm, 4 đai 20×354×0,5 | 14.160 | 1.400 | **0,019824** | inspect material |
| GĐ2-c: Cu busbar 20×3 mm, 6 series + 2 terminal (8 part) | 21.960 | 8.900 | **0,195444** | inspect material |
| GĐ2-c: `wp5c_terminal_block_volume` 50×50×18 — thép mạ kẽm DX51D (không phải SS304 như ghi tạm cũ) | 45.000 | 7.850 | **0,353250** | inspect part |
| **Tiểu tổng GĐ2-b/c đã cân** | **1.220.580** | | **2,091719** | |

- **Mass GĐ2-b/c thực = 2,091719 kg** (bản tạm trước đây ghi 2,1747 kg do thermal tính nhầm 0,4080 thay vì 0,3264, Cu dùng ρ8,96 và terminal rounded; chênh −0,082981 kg). So reservation cũ 0,8–2,0 kg cho bucket này: vượt **+1,291719 kg** so cận low và **+0,091719 kg** so cận high.
- **BMS sense connector, fuse 150A DC, contactor DC, 4 NTC:** `material = None`, `unweighed` — **chưa có mass thực, CAD mass = 0**; chỉ là volume reference. Không lấy thể tích × density giả định làm mass thật. Phần mass chưa biết của các part này nằm trong reservation còn lại (§36.6.4). Cell block 8S cũng `material = None`, chỉ nằm trong pin allowance 22,8–24,8 kg, không nằm trong CAD mass.
- **Gusset sau trim:** trước T2 gusset Z75…79 chiếm 13.056 mm³ → 0,102490 kg; sau khi trim/tách còn 9.480 mm³ → **0,074418 kg** (giảm 3.576 mm³ = **0,028072 kg**). Tray + end plate + gusset thực = **3,231845 kg** (ước tính tạm §36.5 là 3,2371 kg; lệch −0,005255 kg do gusset cũ chưa trim).
- **Tổng mass thêm thực so baseline pre-GĐ2 = 3,231845 + 2,091719 = 5,323564 kg.**

**CAD mass chốt (đo trực tiếp sau rebuild nguội):**

| Model | Part | Mass CAD (kg) | Ghi chú |
|---|---:|---:|---|
| `narrow_frame_chassis_draft` | 126 | 26,686036 | chassis + pin tray/end plate/gusset + hardware GĐ2-b/c |
| `sensor_guard_low_draft` | 6 | 0,419529 | guard thép SS304 |
| `p6_robot_narrow_frame_full_drafts` | **396** | **70,120580** | **robot full — dùng cho ngân sách mass** |
| `p6_docked_post_a_narrow_frame_full_drafts` | **416** | 80,131610 | robot + dock Cọc A; phần dock/trạng thái ghép nặng 10,011030 kg, không tính vào ngân sách robot |

- Đối chiếu: baseline trước GĐ2 (báo cáo cũ) 64,797 kg + tray/endplate/gusset 3,231845 + GĐ2-b/c 2,091719 = **70,120580 kg**, khớp tuyệt đối mass engine đo (`64,797016 + 3,231845 + 2,091719`). Mass full thực tăng **+5,3236 kg** so 64,797 kg; thấp hơn con số tạm cũ (64,797+3,2371+2,1747=70,2088 kg) 0,0882 kg.
- `unweighed` trong full có 48 part (gồm 8 cell block, BMS sense, fuse, contactor, 4 NTC, 2 track belt nominal, cùng các part control-box baseline chưa gán vật liệu); các part này không đóng góp vào 70,120580 kg.

### 36.6.3 Cách sửa 21 cặp va chạm (T2, commit `2c972b7`)

- **Nhóm A — gusset × floor/tray (18 cặp):** không xóa gusset nào; 9 gusset được trim/tách thành 18 mảnh và hạ xuống dưới sàn, Z71…75 (đỉnh Z75 tiếp xúc mặt dưới floor Z75; không còn xuyên floor Z75…77,5 hay tray Z77,5…78,5). Đoạn X mới: cửa 1 `[-290,-252] + [-218,-170]`; cửa 2 `[-150,-102] + [-68,-30]`; cửa 3 `[-10,28] + [62,110]`; under-opening Y±4, edge gusset Y±(178…182). Chừa **2 mm** tới lower crossmember (rear X−250…−220, mid_1 X−100…−70, mid_2 X30…60) và **3 mm** từ edge gusset tới lower side rail Y±(185…225). Tray/floor/end plate/cell/upper rails giữ nguyên; không dời tray, không thu nhỏ cell. Gusset giảm 3.576 mm³ ≈ 0,028072 kg.
- **Nhóm B — BMS connector × contactor (1 cặp):** contactor DC `(-60…0, -25…25, 172…195)` → `(-70…-10, 33…83, 172…195)`, dời (−10,+58) mm = 58,86 mm ≥5 mm; cách BMS 3 mm (Y), fuse 8 mm (Y), busbar series hàng +90 (X−4…2) 6 mm theo X. BMS sense connector `(-40…40, -30…30, 172…190)` → `(-30…50, -30…30, 172…190)`, dời +10 mm X ≥5 mm; cách terminal block 10 mm, fuse 30 mm.
- **Nhóm C — NTC × fuse/terminal (2 cặp):** `NTC_2` tâm X −100 → −130 (dời −30 mm), bbox X `[-134,-126]`, Y±8, Z172…176 → cách fuse `X[-120,-60]` **6 mm** ≥3 mm. `NTC_3` tâm X 100 → 120 (dời +20 mm), bbox X `[116,124]`, Y±8, Z172…176 → cách terminal block `X[60,110]` **6 mm** ≥3 mm. `NTC_1` (−300), `NTC_4` (300) giữ nguyên; NTC vẫn sát cell/busbar (đáy Z172, đỉnh cell Z171,5 → 0,5 mm).
- **Nhóm D — còn lại:** 0 cặp. Không thu nhỏ/xóa part kết cấu nào (ngoài việc trim/tách gusset được phép); linh kiện bảo vệ nhỏ được dời thay vì sửa tray/cell.
- **Kết quả:** chassis/full/docked từ 21 cặp / 47.200 mm³ → **0 cặp**; full 396 part >332, docked 416 part >352; tất cả 43 part GĐ2-b/c hiện diện. Chi tiết log: `interference_gd2d2.log` (trước sửa), `rebuild_gd2d.log` (sau sửa, nguội hoàn toàn).

### 36.6.4 Reservation còn lại & dự phóng mass so 140 kg

Đối chiếu reservation từ §36.4 (sau khi chốt vỏ control box nhôm 2 mm + tấm chắn thép 1 mm + rib): tổng reservation **23,952–38,802 kg**, trong đó đã có control-box delta mới và còn chứa bucket tray 0,8–1,8 kg cùng bucket GĐ2-b/c 0,8–2,0 kg. Nay các bucket đó đã có mass thực trong CAD nên loại khỏi reservation để không double-count:

| Bước đối chiếu reservation | Low (kg) | High (kg) |
|---|---:|---:|
| Tổng reservation sau chốt control box (§36.4) | 23,952 | 38,802 |
| Trừ bucket tray/đỡ pin 0,8–1,8 (đã thực tế hóa: tray + end plate + gusset = 3,231845 kg trong CAD) | −0,800 | −1,800 |
| Trừ bucket GĐ2-b/c cũ 0,8–2,0 = fuse/contactor/terminal 0,5–1,2 + thermal/insulation 0,3–0,8 (đã thực tế hóa: EPDM/thermal/FR4/PET/Cu/terminal = 2,091719 kg trong CAD) | −0,800 | −2,000 |
| Cộng lại reservation cho phần điện tử bảo vệ **chưa có mass** (BMS sense + fuse 150A + contactor DC + 4 NTC) = allowance cũ 0,5–1,2 trừ terminal block đã cân 0,353250 | +0,14675 | +0,84675 |
| **Reservation còn lại** | **22,49875** | **35,84875** |

Phân rã reservation còn lại (dùng cho dự phóng):

| Nhóm reservation còn lại | Low (kg) | High (kg) |
|---|---:|---:|
| Delta control box mới (vỏ nhôm 2 mm + tấm chắn thép 1 mm + rib/lid/gasket/internals §36.4) | 3,952 | 4,952 |
| Điện tử bảo vệ chưa gán vật liệu: BMS sense, fuse 150 A DC, contactor DC, 4 NTC | 0,14675 | 0,84675 |
| Hạng mục chưa dựng/chưa có mass còn lại (motor track, belt, WP4 600 mm, motor cắt, bearing, camera, harness/connector, fan/heatsink bổ sung, fastener/đai/retention hardware, hardware tray chưa mô hình…) | 18,400 | 30,050 |
| **Tổng reservation còn lại** | **22,49875** | **35,84875** |

Các dòng đã loại khỏi reservation: tray + end plate + gusset (thực 3,231845 kg), EPDM/thermal/FR4/PET/Cu busbar/terminal block (thực 2,091719 kg), phần terminal block trong allowance cũ (thực 0,353250 kg). Pin allowance 22,8–24,8 kg vẫn tách riêng vì 8 cell block `material = None`; không cộng CAD mass cho cell.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| **CAD mass thực full robot (đo trực tiếp, 396 part)** | **70,120580** | **70,120580** |
| Pin allowance 8S (cell block chưa có mass vật liệu) | 22,800 | 24,800 |
| **Reservation còn lại** (bảng trên) | **22,49875** | **35,84875** |
| **Dự phóng tổng** | **115,419330** | **130,769330** |
| Ngưỡng 140 kg | 140,000 | 140,000 |
| **Biên còn lại so 140 kg** | **+24,580670** | **+9,230670** |

**Kết luận dự phóng:** low **115,419 kg**, high **130,769 kg**, cả hai <140 kg; biên còn lại **+24,581 kg (low) / +9,231 kg (high)**. Cận high còn dưới 10 kg nên vẫn là vùng cần theo dõi khi có mass vendor thực (belt 150×60×37 đang reserved 10–14 kg, motor track 3,6–6,0 kg, WP4 1,5–3,0 kg). So bản tạm cũ (115,361–130,011 kg): low +0,058 kg, high +0,759 kg — do CAD mass thực chốt 70,120580 kg thay vì ước tính, đồng thời cộng lại reservation 0,14675–0,84675 kg cho BMS/fuse/contactor/NTC chưa có mass; không double-count vì phần terminal block đã trừ khỏi reservation. Nếu BMS/fuse/contactor/NTC được gán mass thực sau này, chỉ thay thế đúng phần reservation 0,14675–0,84675 kg còn lại.

### 36.6.5 Trạng thái kiểm chứng & rủi ro (bắt buộc ghi rõ)

- **Mỏi tray tại mép cửa thăm** (tray thép mạ kẽm 1,0 mm, vùng mép cửa thăm + gusset hàn sau trim): **UNVERIFIED_CERT** — chưa có FEA/mỏi, chưa có thử rung/tải, chưa có chứng nhận; cần phân tích mỏi uốn/kéo và mối hàn tại mép cửa thăm (3 vị trí X−290…−170, −150…−30, −10…110) và vùng gusset hạ Z71…75.
- **Ăn mòn tray thép mạ kẽm 1,0 mm:** chưa có chứng nhận tuổi thọ/độ bền ăn mòn; **cần service interval** kiểm tra ăn mòn/lớp mạ kẽm định kỳ và thay tray khi cần (chưa chốt chu kỳ vì cần thử nghiệm môi trường thực tế).
- **FEA Giai đoạn 1:** **UNVERIFIED_CERT** — chưa có kết quả FEA đạt cho khung/tray/gusset; các đánh giá stiffness trong §36.5 chỉ là sơ bộ, không thay thế FEA/chứng nhận.
- **Thử vật lý:** **PENDING_TEST** — chưa có thử tải/rung/mỏi/va đập/ăn mòn thực; mọi kết luận mass/interference/clearance ở đây là bằng chứng CAD exact B-rep, không phải chứng nhận kết cấu.
- Các trạng thái khác giữ nguyên: uốn/xoắn/buckling/mối hàn = **UNVERIFIED_CERT**; kết cấu/neo/cách ly điện = **UNVERIFIED_CERT**; thử vật lý = **PENDING_TEST**. Geometry mới vẫn là `PROVISIONAL_DFM`; Lô mẫu 001 **HOLD**, Gate sản xuất **CLOSED**.

### 36.6.6 Export STEP/STL & log (GĐ2-d-2)

- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.step` — 5.695.157 bytes; kiểm lại bằng `cad step inspect`: **396 part**, bounds 1.384×1.075×603 mm, materials **70,12 kg**.
- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.stl` — 3.545.084 bytes, binary STL **70.900 tam giác**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.step` — 6.061.910 bytes; kiểm lại: **416 part**, bounds 1.648×1.075×603 mm, materials **80,13 kg**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.stl` — 3.787.884 bytes, binary STL **75.756 tam giác**.
- Log: `rebuild_gd2d.log` (T3 rebuild nguội + interference 0 + clearances), `interference_gd2d2.log` (T1 log 21 cặp trước sửa); script `cad/narrow_frame_draft.py` commit `2c972b7`.

## 37. GĐ3 — CONTROL BOX NHÔM 2 mm + TẤM CHẮN THÉP 1 mm + RIB + CAMERA BRACKET

> Mục này **thay thế** dòng "Delta control box mới" và bảng dự phóng trong §36.6.4 kể từ GĐ3. Baseline lịch sử §36.6 (70,120580 kg tại `0a46f4e`) giữ nguyên làm mốc T0.

### 37.1 Hình học GĐ3 & phạm vi thay đổi

- **File mới:** `draft/narrow-frame-inner-rails/cad/narrow_frame_control_box_g3.py` (hàm `g3_control_box_parts()`, 62 part nhãn `g3_*`).
- **File sửa:** `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py` — chỉ thay vòng lặp thêm lại control box baseline trong `_base_robot()` bằng `g3_control_box_parts()`; 58 nhãn baseline vẫn nằm trong `skip`. **Không sửa baseline `cad/`.**
- **Hộp mới:** vỏ nhôm 2 mm `Alu_G6061_T6` ngoài 600×490×180 mm: X −200…400, Y −385…105, Z 233…413. Đáy Z233…235; 4 vách Z235…410 (dày 2 mm); gioăng silicone 4 cạnh Z410…411 (`material=None`, chưa cân); nắp nhôm 2 mm Z411…413. Không còn vỏ ASA/PETG, cold plate, heatsink/fan/guard, insert/breather/gland của baseline.
- **Tấm chắn thép mạ kẽm 1 mm** `CarbonSteel_Galvanized_Zn_DX51D` trên mặt hướng flail X−: X −201…−200, Y −385…105, Z 233…413.
- **4 rib nhôm ngoài** 3×10×596 mm trên nắp: X −198…398, Z 413…423, tâm Y = −330; −185; −40; +60.
- **5 mount pad thép mạ kẽm:** 3 pad trên upper right rail (Y −242…−208, Z230…233, X −170…−130 / 80…120 / 350…390; pad 1 bắt đầu X−170 để tránh cradle kết thúc X−180) + 2 pad trên crossmember mid-1/mid-2 (Z228…233, X −125…−105 / 150…170, Y −180…−120).
- **6 standoff nhôm Ø8×176 mm** (Z235…411, Y70, X −180/−70/40/150/260/350) từ đáy vỏ tới mặt dưới nắp.
- **Mast camera pad SS304** (1 part fused): chân X340…390,Y±20,Z413…416 trên nắp; thân X384…390,Y±15,Z416…596; tay X384…520,Y±15,Z592…596. Đỉnh Z596.0 tiếp xúc mặt dưới `camera_pad_support_bracket_SS304` (X495…520,Y±25,Z596…600). Vùng tiếp xúc thực của tay mast (X384…520,Y±15) với bracket là **X 25 mm × Y 30 mm = 750 mm²**; chân mast Y±20 chỉ ở Z413…416 nên không tới bracket. **Camera pad Z600…603 và bracket hiện có giữ nguyên.**
- **Camera phía trước mới:** bracket thép SS304 5 mm X400…405,Y−60…20,Z300…360 bắt mặt X+ hộp; thân camera placeholder X405…435,Y−55…15,Z310…350; lens placeholder Ø24 trục X, X435…447, tâm Y−20,Z330, hướng +X (front). Thân/lens `material=None` — chưa cân, nằm trong reservation camera chung.
- **Bố trí trong hộp (placeholder `material=None`, chưa cân — minh họa layout, không phải mass thật):** 3 ESC/driver X−188…−88, Z235…285, Y −370…−250 / −240…−120 / −110…20; PC/controller X−70…70,Y−360…−220,Z235…275; BMS X−70…50,Y−200…−100,Z235…275; fuse X−50…10,Y−80…−30,Z235…260; contactor X20…80,Y−80…−30,Z235…270; heatsink base X100…360,Y−360…−160,Z235…240 + 20 fin 3 mm Z240…270; 2 quạt Ø70 trục X X365…390 tại (Y−300,Z290) và (Y−220,Z290); 2 connector trên vách trong X+ X370…398, Y10…50 và Y60…90, Z250…280.
- **Không thay đổi:** gusset GĐ1, tray 1,0 mm, end plate 3 mm, gusset tray GĐ2, 8 cell block, upper/lower rails, floor bay, receiver funnel/dock, guard thấp, camera pad/bracket, harness. Bằng chứng: so 312 bbox trước GĐ3 và 316 bbox sau GĐ3 — đúng 58 part control box baseline bị bỏ, đúng 62 part `g3_*` được thêm, **254 part còn lại có 0 thay đổi bounding box** (dung sai so khớp 1e-6 mm).

### 37.2 Rebuild nguội, part count và interference exact

- **Invalidate cache:** `cad delete` đúng 4 document; `cad server stop/start`; move thư mục cache `~/.cache/cad/interference` ra ngoài repo trước khi đo (không còn cache cặp).
- **Rebuild nguội `cad run`:** exit 0, 28,26 s; cả 4 model **0 cache hit** (chassis 1540 misses/0 hits; guard 25/0; full 5780/0; docked 3858/0). Chi tiết `rebuild_gd3.log`.
- **Part count:** chassis **126** (không đổi), guard **6** (không đổi), full **400** (396 − 58 + 62), docked **420** (416 − 58 + 62). Tăng +4 part mỗi model; full >396, docked >416.
- **Interference exact as-built** (`cad model interference <id> --json`, ngưỡng 0,001 mm³, sau rebuild nguội + cache đo trống):
  - Full 400 part: boxes_meet 727 / distinct 653 / apart 177 / kept **0** / measured kernel **476** / **overlaps 0** / unmeasured 0 / partial false → **OK** (11,83 s).
  - Docked 420 part: boxes_meet 755 / distinct 681 / apart 5 / kept 653 (từ full cùng phiên) / measured kernel 23 / **overlaps 0** / unmeasured 0 / partial false → **OK** (7,59 s).
- Các tiếp xúc mặt biên (standoff–đáy/nắp, mast–bracket Z596, pad–rail/crossmember–đáy hộp) có thể tích giao = 0 nên không phải interference.

### 37.3 Mass CAD thực, CoG và reservation (không double-count)

**Mass GĐ3 đã cân trong CAD (24 part có vật liệu):**

| Nhóm G3 (part label / vật liệu) | Part | Thể tích (mm³) | ρ (kg/m³) | Mass thực (kg) |
|---|---:|---:|---:|---:|
| Vỏ nhôm: đáy + 4 vách `g3_box_shell_*_Alu_2mm` | 5 | 1.348.200,0 | 2700 | **3,640140** |
| Nắp `g3_box_lid_Alu_2mm` | 1 | 588.000,0 | 2700 | **1,587600** |
| 4 rib `g3_box_top_rib_*_Alu_3x10` | 4 | 71.520,0 | 2700 | **0,193104** |
| 6 standoff `g3_box_standoff_*_Alu_D8` | 6 | 53.080,3 | 2700 | **0,143317** |
| Tấm chắn `g3_box_flail_shield_GalvCarbon_1mm` | 1 | 88.200,0 | 7850 | **0,692370** |
| 5 mount pad `g3_box_mount_pad_*_GalvCarbon` | 5 | 24.240,0 | 7850 | **0,190284** |
| Mast `g3_camera_pad_mast_SS304` | 1 | 54.000,0 | 7930 | **0,428220** |
| Bracket camera `g3_camera_front_bracket_plate_SS304_5mm` | 1 | 24.000,0 | 7930 | **0,190320** |
| **Tổng GĐ3 đã cân** | **24** | | | **7,065354944** |

- Đối chiếu vật liệu từ `cad model inspect`: phần `g3_*` gồm Alu 5,564160944 kg (16 part) + DX51D 0,882654 kg (6 part) + SS304 0,618540 kg (2 part) = **7,065354944 kg**.
- **38 part `g3_*` `material=None` (unweighed, CAD mass = 0):** 4 gioăng silicone; thân + lens camera placeholder; 3 ESC/driver, PC, BMS, fuse, contactor, heatsink base + 20 fin, 2 quạt, 2 connector placeholder. Không lấy thể tích × density giả định làm mass thật; các phần này nằm trong reservation bên dưới.
- **Mass control box baseline bị thay thế (đã nằm trong 70,120580 kg):** 2,979781869 kg (suy ra từ chênh lệch CAD: 7,065354944 − 4,085573075).
- **Mass CAD full mới:** **74,206153075 kg** (was 70,120580 kg) → **+4,085573075 kg** thực tăng do thay control box. Docked: **84,22 kg** (gồm dock Cọc A, không tính ngân sách robot).
- **Ghi chú làm tròn (số raw của engine):** baseline T0 đo lại **70,12058033985137 kg**; delta raw **+4,085572735 kg**; 58 part control box baseline bỏ weighed **2,979782208 kg**. Các số 2,979781869 kg và +4,085573075 kg ở trên là kết quả tính từ trung gian đã làm tròn 9 chữ số; lệch **0,00000034 kg (0,34 mg)** so số raw, không ảnh hưởng reservation/dự phóng (giữ nguyên 23,632323–36,982323 kg và 120,638476–135,988476 kg).
- **CoG full CAD mới (tổng lực khối từng leaf có vật liệu, khớp tổng mass engine 74,206153075 kg):** **(−227,04; +66,06; 152,12) mm**. GĐ3 (7,065354944 kg) có CoG riêng **(+96,03; −124,87; +335,18) mm**.
- **BOM GĐ3:** `draft/narrow-frame-inner-rails/g3_control_box_bom.csv` — 62 dòng part, ghi rõ part nào WEIGHED trong CAD, part nào UNWEIGHED thuộc reservation.

**Cập nhật reservation (thay dòng control box trong §36.6.4):**

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| Delta control box GĐ3: mass CAD thực tăng (+4,085573) + internals chưa cân 1,0–2,0 (ESC/drivers, PC, BMS, fuse, contactor, heatsink/quạt, connector, gioăng) | **5,085573** | **6,085573** |
| Điện tử bảo vệ chưa gán vật liệu: BMS sense, fuse 150 A DC, contactor DC, 4 NTC (giữ §36.6.4) | 0,14675 | 0,84675 |
| Hạng mục chưa dựng/chưa có mass còn lại (motor track, belt, WP4 600 mm, motor cắt, bearing, camera body/lens, harness/connector, fan/heatsink bổ sung, fastener/đai/retention hardware, hardware tray chưa mô hình…) — giữ nguyên §36.6.4 | 18,400 | 30,050 |
| **Tổng reservation còn lại** | **23,632323** | **36,982323** |

- Các phần GĐ3 đã cân (nắp, rib, mount pad, mast, bracket camera, standoff) đã nằm trong 74,206153 kg CAD nên **không** còn trong reservation. Reservation internals 1,0–2,0 chỉ cho **36 part `g3_*` `material=None` không phải camera** (4 gioăng + 3 ESC + PC + BMS + fuse + contactor + heatsink base + 20 fin + 2 quạt + 2 connector, theo dòng hạng mục ở bảng trên); **2 part camera body/lens còn lại thuộc dòng "camera" chung trong bucket 18,400–30,050 kế thừa §36.6.4, không cộng lần nữa.** Tổng 38 part `material=None` = 36 part internals + 2 part camera. Pin allowance 22,8–24,8 kg giữ nguyên, không cộng CAD mass cho 8 cell block.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| **CAD mass thực full robot (đo trực tiếp, 400 part)** | **74,206153** | **74,206153** |
| Pin allowance 8S (cell block chưa có mass vật liệu) | 22,800 | 24,800 |
| **Reservation còn lại** (bảng trên) | **23,632323** | **36,982323** |
| **Dự phóng tổng** | **120,638476** | **135,988476** |
| Ngưỡng 140 kg | 140,000 | 140,000 |
| **Biên còn lại so 140 kg** | **+19,361524** | **+4,011524** |

**Kết luận dự phóng:** low **120,638 kg**, high **135,988 kg**, cả hai <140 kg; biên còn lại **+19,362 kg (low) / +4,012 kg (high)**. So §36.6.4 (115,419–130,769 kg) tăng **+5,219 kg** ở cả hai cận do CAD thực tăng +4,085573 kg và reservation control box tăng +1,133573 kg. Cận high chỉ còn **4,01 kg** — vùng rủi ro cao; nếu mass vendor thực của belt 150×60×37 (đang reserved 10–14 kg), motor track (3,6–6,0 kg), WP4 (1,5–3,0 kg) hoặc internals vượt cận high thì dự phóng có thể vượt 140 kg và phải ghi overrun + đề xuất giảm, không âm thầm bỏ qua. Reservation 1,0–2,0 kg cho internals là ước lượng thiết kế, chưa phải BOM vendor.

### 37.4 Clearance, bảo toàn và trạng thái kiểm chứng

- **Upper rails–pin:** đáy upper rails Z200 − đỉnh cell block Z171,5 = **28,5 mm ≥ 10 mm** (không dời tray/thu nhỏ cell).
- **Funnel–dock / belt–track box:** part liên quan không đổi hình học/bounding box so T0; giá trị exact theo §36.6.1 là **3,000 mm** và **6,324 mm**, không bị GĐ3 làm giảm.
- **Camera pad/bracket:** `camera_pad_support_bracket_SS304` X495…520,Y±25,Z596…600 và pad X508…520,Y±25,Z600…603 giữ nguyên; mast chạm mặt dưới bracket tại Z596 (không xuyên); camera trước mới nằm tại X400…447, Y−60…20, Z300…360 hướng +X, không chạm guard thấp (upright X500…508) hay E-stop/LIFT.
- **Trạng thái bắt buộc:** hình học/mass/CoG/interference/clearance trên là bằng chứng CAD exact B-rep. Độ bền vỏ nhôm 2 mm, tấm chắn thép 1 mm, rib, standoff, mast/bracket camera, tản nhiệt, độ kín IP67/IP68, ăn mòn, FOV/che khuất camera, rung/va đập = **UNVERIFIED_CERT** (chưa FEA/chứng nhận). Thử nghiệm vật lý = **PENDING_TEST**. Hình học mới = `PROVISIONAL_DFM`; Lô mẫu 001 vẫn **HOLD**, Gate sản xuất **CLOSED**.
- **Gate G3-V:** do @verifier rebuild nguội và kiểm độc lập; @cad-fixer không tự chấp nhận gate.

### 37.5 Export STEP/STL & log (GĐ3)

- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.step` — 5.861.270 bytes; `cad step inspect`: **400 part** (222 distinct), bounds 1.384×1.075×603 mm, materials **74,21 kg**.
- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.stl` — 3.369.484 bytes, binary STL **67.388 tam giác**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.step` — 6.228.005 bytes; `cad step inspect`: **420 part** (236 distinct), bounds 1.648×1.075×603 mm, materials **84,22 kg**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.stl` — 3.612.284 bytes, binary STL **72.244 tam giác**.
- Log đầy đủ: `draft/narrow-frame-inner-rails/rebuild_gd3.log`; BOM: `draft/narrow-frame-inner-rails/g3_control_box_bom.csv`; code: `cad/narrow_frame_control_box_g3.py` + `cad/narrow_frame_draft.py`.

## 38. GĐ4 — TÍCH HỢP ĐIỆN MỨC CAD: CONNECTOR/GLAND, REFERENCE ROUTE, ESC4, CHARGING PAD

### 38.1 Phạm vi D1–D6/E1–E4 và file thay đổi

- **Phạm vi đã duyệt:** @human duyệt D1–D6/E1–E4 tại `message:feb91692-f703-4a31-9de2-f09320c34587` (2027-01-02); đặc tả/chuẩn chuyển sang ĐÃ DUYỆT tại commit `b1cd2a3`. Nền kỹ thuật vẫn là G3-V PASS tại `0f6c21b`; mục này ghi nhận thi công **G4-2** (sau G4-V FAIL tại `HEAD 90e88b6` / nội dung G4-1 `592e989`), **không phải G4-V PASS**.
- **G4-2 — sửa blocker G4-V FAIL:** báo cáo độc lập @verifier `message:e538cb93-6285-4d96-889d-7dd56cff0bb4` (Thread `thread:76d9e307-7a77-4c21-bac8-539c80cefc62`, 13:50:20) kết luận G4-V **FAIL** chỉ vì hồ sơ/disclosure clamp và tên bracket camera; rebuild nguội, exact interference, mass/CoG, part/nhãn, export đều ĐẠT. Blocker: `g4_route_trunk_left_24v` (r4) chạy X=−482,Y0…230,Z270 (bao hình X−486…−478) **chạm mặt +X** `wp3c_raised_narrow_clamp_rear_2_POM` (X−498…−486,Y56…64,Z264…276) tại **X=−486, khoảng cách 0,000000 mm** (thể tích giao 0 nhưng không phải “không đi qua”). G4-2 **reroute** tuyến trái: giữ đoạn qua `rear_clamp_1` tại X−482/Y120, nhưng từ Y70 jog +X sang X=−480 cho đoạn Y0…70, IMU kết thúc tại (−480;0;265); không sửa part nào khác. Đồng thời sửa tên part bracket được đo trong §38.4/manifest thành `g3_camera_front_bracket_plate_SS304_5mm`. G4-V vẫn **PENDING** cho đến khi @verifier kiểm độc lập lại.
- **D1:** loại khỏi assembly narrow-frame 4 bulkhead M12 cũ (`wp3c_raised_M12_bulkhead_body_1/2`, `nut_1/2`) và 2 harness cũ đang được cân (`wp3c_raised_narrow_harness_24V_left_with_IMU_RTK_branches`, `wp3c_raised_narrow_harness_signal_right_OD6`); thay bằng các part `g4_route_*` `material=None` bắt đầu tại connector hộp G3. Không sửa/xóa baseline `cad/` hay module nguồn cũ; chỉ bỏ khỏi lắp ghép trong `narrow_frame_draft.py`.
- **D2:** thêm envelope ESC4 `g4_conn_esc4_reserve` trong G3 X−188…−88, Y−360…−240, Z300…350, `material=None`; giữ allowance riêng 0,250–0,500 kg `DESIGN_ASSUMPTION` ngoài internals 1,000–2,000 kg và ngoài bucket chung 18,400–30,050 kg. Ngã 3 hay 4 kênh vẫn chờ vendor xác nhận.
- **D3:** giữ nguyên toàn bộ bảo vệ pack (8 cell block, tray 1,0 mm, end plate 3 mm, gusset, busbar, BMS sense, fuse 150 A, contactor DC, terminal block, 4 NTC); thêm tuyến tham chiếu từ terminal block/BMS sense/NTC tới cửa đáy G3; không tạo bảo vệ nối tiếp thứ hai.
- **D4:** thêm connector/gland tham chiếu tại 2 cửa X+ (power X400…414,Y10…50,Z250…280; signal X400…414,Y60…90,Z250…280) và cửa đáy (ngoài X60…110,Y−20…20,Z226…233; trong Z235…250); không khoét vỏ/nắp/shield. Bổ sung cửa sạc riêng `g4_conn_box_charge_in` X400…414,Y−120…−80,Z250…280 trên mặt X+ trống dưới bracket camera — đây là **độ lệch/giả định thiết kế** cần kỹ sư/vendor xác nhận.
- **D5:** thêm 2 pad sạc robot `g4_charging_pad_robot_left/right` dày 1 mm tại X530…531, Y+50…110 / Y−110…−50, Z250…280 và cây tuyến sạc tham chiếu tới `charge_in`; pad tiếp xúc **mặt** với pogo dock tại X531, không xuyên thể tích (xác nhận bằng exact interference docked).
- **D6:** không thêm hạ tầng LiDAR/RTK/camera pad; giữ nguyên connector IMU/RTK hiện có, E-stop, LIFT, camera pad/bracket/mast và camera placeholder.
- **File code:** thêm `draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py` (20 part top-level `g4_*`, tất cả `material=None`); sửa `_base_robot()` trong `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py` để loại đúng 6 part D1 và append `g4_electrical_parts()` vào cả full/docked. Không sửa file nào trong `cad/` baseline.
- **Manifest:** `draft/narrow-frame-inner-rails/g4_electrical_manifest.csv` — 30 dòng dữ liệu: 6 part gỡ, 1 subtotal gỡ, 20 part thêm, 1 subtotal thêm, 1 dòng allowance ESC4, 1 ghi chú clamp giữ nguyên. Cột `cad_mass_kg` của 6 part gỡ dùng số engine 15 chữ số; tổng khớp **0,232891750078642 kg**.

### 38.2 Rebuild nguội, part count và interference exact

- **Invalidate cache cuối (G4-2):** chuyển `C:\Users\quang.vo\.cache\cad\interference` sang backup `%TEMP%\g4_interference_cache_backup_20270102_125430`; `cad delete` 4 document; `cad server stop/start`; rebuild toàn bộ từ đầu. Log: `%TEMP%\g4_rebuild_final.log` (chép vào `rebuild_g4.log`); tổng thời gian **73,16 s**, exit 0.

| Model | Document ID | Part | Bounds (mm) | Cache (nguội) | Thời gian build |
|---|---|---:|---|---|---:|
| narrow_frame_chassis_draft | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 126 | 1.060 × 770 × 195 | 1 run; **1.540 misses, 0 hits** | 18,89 s (cold) |
| sensor_guard_low_draft | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25 × 180 × 300 | 1 run; **25 misses, 0 hits** | 0,35 s (warm trong phiên) |
| p6_robot_narrow_frame_full_drafts | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **414** | 1.384 × 1.075 × 603 | 15 bodies run; **6.199 misses, 0 hits** | 31,55 s |
| p6_docked_post_a_narrow_frame_full_drafts | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **434** | 1.648 × 1.075 × 603 | 1 run + 14 replayed; **4.277 misses, 0 hits** | 20,33 s |

- **Đối chiếu part:** top-level cũ 316 → mới 330 (+20 thêm, −6 gỡ, **0 part cũ đổi hình học/bounding box**); full 400 → **414**, docked 420 → **434**. 20 part `g4_*` đúng danh sách manifest; 6 part bị gỡ đúng nhãn D1; `REMOVED_EXACT True`; khối lượng 6 part cũ nếu còn xuất hiện trong top-level = 0,000000000000 kg.
- **Exact interference B-rep, pose `as built`, sau rebuild nguội + cache đo trống, chạy full rồi docked trong cùng phiên:**

| Model | Part | boxes_meet | distinct | apart | kept từ full cùng phiên | measured (kernel) | overlaps | fits | unmeasured | partial | Thời gian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Full | 414 | 867 | 793 | 300 | 0 | 493 | **0** | 0 | **0** | false | 16,95 s |
| Docked | 434 | 899 | 825 | 5 | 793 | 27 | **0** | 0 | **0** | false | 11,0 s |

- Kết luận exact interference: **full OK — 0 cặp chia sẻ thể tích; docked OK — 0 cặp chia sẻ thể tích, không cặp nào bị bỏ qua/không đo được** (`measured_in = engine`, `min_volume = 0.001 mm³`, `fits = []`). Các cặp kept của docked là kết quả full trong cùng phiên nguội, không phải cache cũ.

### 38.3 Mass CAD thực, CoG, delta và reservation/dự phóng

- **Engine `cad model inspect --json`:** full mass **73,973261325007 kg** (raw 73,97326132500672), 414 part, bounds 1.383,5 × 1.075 × 603 mm, unweighed 75, inverted 0. Docked mass **83,984291025033 kg** (raw 83,98429102503276), 434 part, bounds 1.647,5 × 1.075 × 603 mm, unweighed 76, inverted 0.
- **Leaf aggregation:** full mass **73,973261325007 kg**, CoG **(−227,189223; +66,100559; +151,713275) mm**, 339 leaf có vật liệu. Khối G3 = **7,065354943583 kg** (không đổi so G3), khối G4 = **0,000000000000 kg**, danh sách leaf weighed của G4 rỗng.
- **Baseline G3 tại `0f6c21b`:** mass 74,20615307508537 kg; CoG (−227,036942; +66,059609; +152,123700) mm; docked 84,2171827751114 kg. **Delta G4:** mass **−0,232891750079 kg** (đúng bằng 4 bulkhead 0,066117958987 + 2 harness 0,166773791091); CoG **(−0,152281; +0,040950; −0,410425) mm**; docked delta −0,232891750079 kg.
- **Reservation:** nền 23,632323–36,982323 kg giữ nguyên; cộng allowance ESC4 riêng 0,250–0,500 kg (không nằm trong CAD, không nằm trong internals 1,000–2,000 kg, không nằm trong bucket chung 18,400–30,050 kg) → reservation G4 **23,882323–37,482323 kg**. Pin allowance 8S **22,800–24,800 kg** giữ nguyên, tách riêng, không double-count.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD weighed full (đo thực) | 73,973261325 | 73,973261325 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`) | 0,250 | 0,500 |
| **Reservation G4** | **23,882323** | **37,482323** |
| **Dự phóng tổng G4** | **120,655584** | **136,255584** |
| Ngưỡng 140 kg | 140,000 | 140,000 |
| **Biên còn lại so 140 kg** | **+19,344416** | **+3,744416** |

- Low chính xác 120,655584325 kg → **120,655584 kg**; high 136,255584325 kg → **136,255584 kg**; biên +19,344415675 / +3,744415675 kg. So G3: low +0,017108325 kg, high +0,267108325 kg. **Không overrun.** Nếu vendor xác nhận chỉ 3 kênh thì bỏ allowance ESC4; nếu ESC4 thực >0,500 kg hoặc high >140 kg thì ghi overrun, đề xuất cắt giảm và chờ @human, không ẩn.

### 38.4 Clearance, bảo toàn và trạng thái kiểm chứng

- **Top-level diff:** 316 part nền giữ nguyên, `changed = []`; G3 mass khớp tuyệt đối; baseline `cad/` không sửa. Do đó các bảo vệ và khe cũ không bị thay đổi: upper rail–cell **28,500000 mm**; funnel–dock **3,000 mm** và belt–track box **6,324 mm** theo G3-V baseline (không đo lại vì các part liên quan không đổi hình học/bounding box). Camera pad `[508,−25,600 → 520,25,603]`, bracket `[495,−25,596 → 520,25,600]`, mast `[340,−20,413 → 520,20,596]`, camera body `[405,−55,310 → 435,15,350]`, lens `[435,−32,318 → 447,−8,342]` giữ nguyên; mast chạm mặt dưới bracket tại Z596.
- **Exact B-rep distance các tuyến mới (mm):** motor tree vs track_left_box_frame **10,100**; vs track_right_box_frame **10,100**; vs vỏ/nắp/rib G3 **6,000**; vs cánh tay P4 **45,478**. Connector P4 ref vs khối cánh tay P4 thực **20,506** (nằm lơ lửng trong vùng làm việc P4, không phải mount kết cấu — giả định). Flail ref vs cánh tay P4 130,798; track L ref 54,231; track R ref 601,116.
- **LIFT/E-stop/camera:** trunk trái 24 V vs LIFT pads/eyes **10,021** (gần nhất `LIFT_A1_M8_eye_Dring`); trunk phải signal vs LIFT **10,021** (`LIFT_A2_M8_eye_Dring`); motor tree vs LIFT **24,500** (`LIFT_A4_pad_SS304_3mm_40x40`); charge tree vs LIFT **237,601**; camera route vs LIFT **253,925**. Hai trunk vs `Uguard_rear` tương ứng **1,000000 mm** mỗi bên. Đầu cuối trunk trái/phải chạm **mặt trên** khối connector E-stop POM tại (X457,Y+360,Z264) và (X457,Y−360,Z264): khoảng cách **0,000000 mm** có chủ đích, không xuyên thể tích. Camera route bắt đầu chạm mặt +Y thân camera tại (420,15,330): **0,000 mm** chủ đích; vs **`g3_camera_front_bracket_plate_SS304_5mm`** (X400…405) **12,500 mm**; vs lens **26,177 mm**. `camera_pad_support_bracket_SS304` (X495…520,Z596…600) là part khác, không được dùng làm số đo bracket ở đây.
- **Pad–pogo:** pogo pins 1–4 của dock tại X531…545, Y(−85…−71)/(−65…−51)/(51…65)/(71…85), Z258…272; hai pad robot X530…531 chạm mặt đầu pogo tại X531. Exact interference docked **0 overlap**, xác nhận tiếp xúc mặt không xuyên thể tích; không có hạ tầng LiDAR/RTK/camera pad mới.
- **Clamp baseline (G4-2 reroute):** giữ nguyên 8 POM + 8 trụ SS304. Tuyến trái đi qua 3 clamp trái (X−200/50/300,Y230,Z270) và `rear_clamp_1` tại X−482/Y120 với khe exact **0,200000 mm** tới POM và **3,000000 mm** tới trụ SS304. Tại `rear_clamp_2` (X−498…−486,Y56…64,Z264…276), tuyến jog +X sang X=−480 từ Y70 nên bao hình r4 (X−484…−476) **cách mặt +X POM 2,000000 mm** và **cách trụ SS304 6,816654 mm** — khe dương, không đi qua, không tiếp xúc (số G4-1 cũ là 0,000000 mm tangent tại X−486; đã sửa). Các clamp phải 1–3 và `rear_clamp_2` được giữ baseline nhưng không bị tuyến phải đi qua; khoảng cách nhỏ nhất của trunk phải tới toàn bộ 16 part clamp là **131,000000 mm** (`right_clamp_3_POM`). Việc chọn/bố trí clamp thực và service loop là `DESIGN_ASSUMPTION`/`PENDING_TEST` ở GĐ5.
- **Trạng thái bắt buộc:** mọi số trên là bằng chứng CAD exact B-rep, không phải FEA/thử nghiệm. 20 part G4 đều `REFERENCE_ENVELOPE`/`DESIGN_ASSUMPTION`, `material=None`, không tuyên bố gauge/ampacity/vendor/pinout/IP. Độ bền, tản nhiệt, IP, bán kính uốn, khả năng đi dây thực, tương thích điện từ, phối hợp bảo vệ = **UNVERIFIED_CERT**; thử nghiệm vật lý/thử uốn/rung = **PENDING_TEST**; hình học mới = `PROVISIONAL_DFM`; lô mẫu 001 **HOLD**, gate sản xuất **CLOSED**. **G4-V tại `90e88b6`/`592e989` đã FAIL (chỉ blocker hồ sơ clamp/bracket); G4-2 đã sửa và đang chờ @verifier kiểm độc lập lại; @cad-fixer không tự chấp nhận gate và không tuyên bố G4-V PASS.**

### 38.5 Export STEP/STL & log (GĐ4)

- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.step` — **6.667.123 bytes**; `cad step inspect`: **414 part** (234 distinct), bounds 1.383,5×1.075×603 mm, mass **73,973261325011 kg**, unweighed 75, inverted 0.
- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.stl` — **3.551.634 bytes**, binary STL **71.031 tam giác**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.step` — **7.034.411 bytes**; `cad step inspect`: **434 part** (248 distinct), bounds 1.647,5×1.075×603 mm, mass **83,984291025037 kg**, unweighed 76, inverted 0.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.stl` — **3.794.434 bytes**, binary STL **75.887 tam giác**.
- Các export trên được ghi lại từ document cuối của phiên rebuild nguội G4-2 (sau reroute), không phải file G4-1.
- Log đầy đủ: `draft/narrow-frame-inner-rails/rebuild_g4.log`; manifest: `draft/narrow-frame-inner-rails/g4_electrical_manifest.csv`; code: `draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py` + `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`.

### 38.6 Giả định mở và câu hỏi cần kỹ sư/vendor xác nhận

1. **Cửa sạc riêng X+ `charge_in`:** D5 yêu cầu tuyến sạc về hộp; vị trí Y−120…−80 trên mặt X+ được chọn vì vùng signal/camera đã chiếm. Cần xác nhận cửa sạc riêng hay gộp connector multi-pin; chưa có thiết kế lỗ/gioăng/IP.
2. **Connector motor P4/flail/track:** vị trí là `DESIGN_ASSUMPTION`; P4 ref hiện cách khối cánh tay thực 20,506 mm, chỉ là envelope vùng làm việc, không phải mount. Track motor chưa có CAD (`RESERVATION_ONLY`). Cần vendor chốt connector, vị trí, kích thước, dòng/điện áp.
3. **NTC/BMS sense:** tuyến 4 NTC là một leaf fused, kết thúc tại mặt BMS connector; ánh xạ kênh/pinout/chân không được khẳng định. Cần kỹ sư điện xác nhận.
4. **Bán kính uốn, service loop, tiết diện/dòng thực:** các tuyến là centerline trực giao bán kính tham chiếu; chưa phải cáp thật. Cần thử uốn/rung và chọn cáp sau khi có tải.
5. **Cửa X+ signal dùng chung:** camera route và trunk phải signal cùng kết thúc tại envelope `g4_conn_box_signal_out`; cần xác nhận one multi-pin hay tách cửa. Chưa có pinout.
6. **ESC4:** envelope chỉ tồn tại nếu vendor xác nhận 4 kênh; allowance riêng 0,250–0,500 kg có thể bỏ nếu 3 kênh. Nếu mass thực >0,500 kg hoặc high >140 kg phải ghi overrun và chờ @human.
7. **Clamp/thực thi cơ khí:** tuyến trái đi qua 3 clamp trái + `rear_clamp_1` (khe POM 0,200000 mm) và có khe dương 2,000000 mm tới `rear_clamp_2` POM; clamp phải 1–3 và `rear_clamp_2` không bị tuyến phải đi qua (min 131,000000 mm). Cần GĐ5 quyết định giữ/bỏ/dời clamp thực và service loop, không tự ý xóa trong GĐ4.
8. **Bảo vệ điện:** GĐ4 không thay đổi fuse/contactor/BMS/busbar và không tạo bảo vệ nối tiếp thứ hai; phối hợp bảo vệ, tiết diện, dòng sạc, tiêu chuẩn an toàn vẫn là câu hỏi mở cho kỹ sư điện và các gate sau.

## 39. GĐ5-1 — HOÀN THIỆN CƠ KHÍ PROTOTYPE PHẦN 1: FASTENER/RETENTION A2-70 THỰC MODELED + MANIFEST/BOM/DFM/ASSEMBLY

### 39.1 Điều kiện vào, phạm vi và file thay đổi

- **Điều kiện vào:** G4-V **PASS** tại `HEAD = origin/main = 1c5bc20193f28fb486d019ccc1fa428437d6143a` / nội dung kỹ thuật `f46e41cc1a94790d33d5195964440cebd20952a7` (báo cáo độc lập @verifier `message:2b42fc43-6f3d-431d-869f-3f925ed13292`, Thread `thread:cd0cc79e-d59c-4da2-8d41-cbce41bb6eb2`, 2027-01-02 14:15:40; Task #12 đã được @human accept). Mục này ghi nhận thi công **G5-1**, **không phải G5-V PASS**.
- **Phạm vi đã duyệt:** `docs/spec_gd4_gd6.md` §4 (GĐ5) và `docs/standards/draft_gd4_gd6.md` §3/§5, theo D1–D6/E1–E4 đã duyệt. Không sửa/xóa baseline `cad/`; không sửa geometry G3 hoặc G4-2 (đặc biệt tuyến G4 đã PASS, clamp POM/SS304, camera pad/bracket/mast, E-stop/LIFT).
- **File code mới:** `draft/narrow-frame-inner-rails/cad/narrow_frame_mech_g5.py` — 78 part `g5_*` bằng A2-70 stainless thật (`A2_70_Stainless_Steel`, density **7930 kg/m³**, `MODELED_ACTUAL`), mỗi part là một leaf được cân. Sửa `_base_robot()` trong `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py` chỉ để `parts.extend(g5_mechanical_parts())` sau G4, trước underbody; không đổi bất kỳ part cũ nào.
- **Giới hạn modeled công khai:** chỉ modeled **đầu vít (socket head) + long đen bên ngoài** tại vị trí tiếp cận được. **Không** modeled shank/ren/lỗ/nut/insert vì sẽ xuyên qua solid hiện có hoặc cần lỗ chưa có trong baseline CAD; các phần đó vẫn nằm trong bucket reservation hardware/retention và là `PENDING_TEST`. Không khoét lỗ, không dời/xóa placeholder, không bịa vật liệu.
- **Hồ sơ mới:** `g5_mechanical_manifest.csv` (97 dòng: 78 part modeled + subtotal + 8 dòng retained + 10 dòng open/reservation), `gd3_gd4_bom.csv` (492 dòng part occurrence + 6 dòng tổng hợp, draft/as-planned), `DFM_gd3_gd4.md`, `ASSEMBLY_gd3_gd4.md`, `rebuild_g5.log`; cập nhật `docs/WORKFLOW_STATUS.md`.

### 39.2 Hardware G5 đã modeled (78 part, A2-70)

| Nhóm | Số part | Vị trí chạm mặt | Mass CAD (kg) | Ghi chú |
|---|---:|---|---:|---|
| Vít + long đen nắp hộp G3 | 12 (6 × M4 + 6 long đen OD9×0,8) | Nắp Z413, Y70, X=−180/−70/40/150/260/350 — đồng trục 6 standoff G3 | 0,008251577642 | Đầu vít D7×3,5; không chạm rib/mast (khe tới mast 45,5 mm) |
| Vít + long đen bracket camera trước | 8 (4 × M4) | Mặt X405, (Y,Z)=(−52,305),(12,305),(−52,355),(12,355) | 0,005501051761 | Ngoài đường bao thân camera; khe tới body 0,500 mm, tới lens 35,929 mm |
| Vít + long đen chân mast camera | 8 (4 × M4) | Mặt foot Z416, (X,Y)=(350,±12),(368,±12) | 0,005501051761 | Cách riser; khe tới rib3 22,000 mm |
| Vít + long đen depth pad camera | 4 (2 × M4) | Mặt pad Z603, (X,Y)=(514,±19) | 0,002750525881 | Vít nhô lên Z607,3; pad/bracket/mast giữ nguyên |
| Vít + long đen chân E-stop trái/phải | 8 (4 × M3) | Base Z243, X466,5, Y=±352/±368 | 0,002565274079 | Long đen OD6×0,5/đầu D5,5×3 trong dải trống 7 mm X463..470; khe Uguard_rear 0,500 mm mỗi bên; chỉ là hardware phụ trợ, không thay bulông chính |
| Vít + long đen pad LIFT A1–A4 | 32 (16 × M5) | 4 pad Z243, lưới ±14 mm X / ±12 mm Y quanh tâm mỗi pad | 0,030759870884 | Ngoài đường bao eye (khe tới eye 9,024873 mm mỗi pad); không chứng nhận tải nâng |
| Vít + long đen neo pad hộp G3 | 6 (3 × M5) | Sàn trong hộp Z235 tại (90,−225) rail_2, (375,−225) rail_3, (160,−135) crossmember_2 | 0,005767475791 | Đầu vít D8,5×3,5 trên long đen OD10; khe tới heatsink base 5,000 mm, tới ESC4 reserve 184,643 mm |
| **Tổng G5 modeled** | **78** | | **0,061096827798** | Tất cả `MODELED_ACTUAL`, weighed leaf |

- **Retained (không sửa, không tính lại mass G5):** 6 standoff nhôm + nắp/vỏ/rib/gasket G3; mast SS304, bracket trước SS304 5 mm, depth pad SS304 3 mm; 2 base SS304 + Uguard + mushroom + connector POM E-stop; 4 pad SS304 + 4 eye M8 LIFT; 8 POM clamp + 8 trụ SS304 baseline. G3 mass vẫn **7,065354943583 kg**; G4 mass vẫn **0**.
- **Open items đã công bố (không bịa geometry):** (1) fastener cho `g3_box_mount_pad_rail_1` và `crossmember_1` chưa modeled vì placeholder nội thất (`g3_esc_driver_module_1/2`) che phía trên — không dời/xóa placeholder; (2) shank/ren/nut/insert của mọi vít G5 chưa modeled, còn trong reservation; (3) chưa có clamp mới cho trunk phải và tuyến camera — giữ nguyên tuyến G4 đã PASS; (4) motor track ×2, belt, motor cắt, bearing, camera body/lens, connector G4 giữ `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` `material=None`, không bịa hình học/mass.
- **Threadlock/clamp:** không dùng threadlock trên POM/PA6-GF; clamp POM chỉ khóa cơ khí/nyloc/bu lông/ren kim loại. Không sửa clamp, không siết lại tuyến G4.

### 39.3 Rebuild nguội, part count, exact interference và kiểm tra tiếp xúc

- **Invalidate cache cuối:** chuyển `C:\Users\quang.vo\.cache\cad\interference` sang backup `%TEMP%\g5_interference_cache_backup_20270102_132154`; `cad delete` 4 document; `cad server stop/start`; rebuild toàn bộ từ đầu. Log nguồn `%TEMP%\g5_rebuild_final.log`; exit 0, tổng **39,14 s**, **0 cache hits**.

| Model | Document ID | Part | Bounds (mm) | Cache (nguội) | Thời gian build |
|---|---|---:|---|---|---:|
| narrow_frame_chassis_draft | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 126 | 1.060 × 770 × 195 | 1 run; **1.540 misses, 0 hits** | 9,81 s (cold) |
| sensor_guard_low_draft | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25 × 180 × 300 | 1 run; **25 misses, 0 hits** | 0,15 s (warm trong phiên) |
| p6_robot_narrow_frame_full_drafts | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **492** | 1.384 × 1.075 × **607,3** | 15 bodies run; **6.597 misses, 0 hits** | 16,88 s |
| p6_docked_post_a_narrow_frame_full_drafts | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **512** | 1.648 × 1.075 × **607,3** | 1 run + 14 replayed; **4.675 misses, 0 hits** | 11,39 s |

- **Top-level diff so G4-2:** old 330 → new 408 (**+78 thêm, 0 gỡ, 0 đổi** `changed=[]`); tất cả 78 nhãn thêm đều `g5_*`, đúng danh sách manifest. Engine: full 414 → **492**, docked 434 → **512**. Toàn bộ 414 part G4-2 giữ nguyên hình học/bounding box; **chỉ 78 leaf mới được cân thêm**. Bounds Z tăng 603 → 607,3 mm do đầu vít M4 trên depth pad camera (Z603..607,3).
- **Exact interference B-rep, pose `as built`, sau rebuild nguội + cache đo trống, chạy full rồi docked cùng phiên:**

| Model | Part | boxes_meet | distinct | apart | kept từ full cùng phiên | measured (kernel) | overlaps | fits | unmeasured | partial | Thời gian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Full | 492 | 1.007 | 885 | 362 | 0 | 523 | **0** | 0 | **0** | false | 18,36 s |
| Docked | 512 | 1.039 | 917 | 5 | 885 | 27 | **0** | 0 | **0** | false | 7,8 s |

- **Kết luận exact interference:** **full OK — 0 cặp chia sẻ thể tích; docked OK — 0 cặp chia sẻ thể tích, không cặp nào bị bỏ qua/không đo được** (`measured_in = engine`, `min_volume = 0,001 mm³`, `fits = []`, `overlaps = []`, `unmeasured = []`, `partial = false`). Các cặp kept của docked là kết quả full trong cùng phiên nguội, không phải cache cũ.
- **Kiểm tra tiếp xúc/khoảng cách G5 (exact B-rep, mm):** long đen chạm mặt đích 0,000 chủ đích (nắp Z413, bracket X405, foot mast Z416, pad camera Z603, base E-stop Z243, pad LIFT Z243, sàn hộp Z235). Khoảng cách tới part lân cận: bracket camera vs thân camera **0,500** / lens **35,929**; mast foot vs rib nắp **22,000**; nắp vs mast **45,500**; E-stop vs `Uguard_rear` **0,500** mỗi bên / vs mushroom **11,824** (theo bề mặt trụ thực); LIFT A1–A4 vs eye **9,024873** mỗi pad; box anchor vs heatsink base **5,000** / vs ESC4 reserve **184,643**. Không có xuyên thể tích (exact interference ở trên xác nhận 0).

### 39.4 Mass CAD thực, CoG, delta và reservation/dự phóng sau G5-1

- **Engine `cad model inspect --json`:** full mass **74,034358152805 kg** (raw 74,0343581528045), **492 part**, bounds 1.383,5 × 1.075 × **607,3** mm, unweighed 75, inverted 0. Docked mass **84,045387852831 kg**, **512 part**, bounds 1.647,5 × 1.075 × **607,3** mm, unweighed 76, inverted 0.
- **Leaf aggregation:** full mass **74,034358152805 kg**, CoG **(−226,883106; +66,037134; +151,841218) mm** (raw −226,88310595770736; +66,03713437983953; +151,84121753407047), **417 leaf có vật liệu** (339 G4-2 + 78 g5). G3 = **7,065354943583 kg**; G4 = **0,000000000000 kg**; G5 = **0,061096827798 kg** (tổng 78 leaf khớp tuyệt đối).
- **Delta so G4-2 (`1c5bc20`/`f46e41c`):** mass **+0,061096827798 kg** (đúng G5 modeled; 414 occurrence cũ không đổi); CoG **(+0,306117; −0,063425; +0,127943) mm**; docked mass +0,061096827798 kg. Delta so G3 `0f6c21b`: mass −0,171794922281 kg (G4-2 −0,232891750079 + G5 +0,061096827798); CoG G5 so G3 = (+0,153836; −0,022475; −0,282482) mm.
- **Reservation:** nền **23,632323–36,982323 kg** giữ nguyên; allowance ESC4 riêng **0,250–0,500 kg** giữ nguyên → reservation G5 **23,882323–37,482323 kg** (không đổi tổng vì mass G5 **0,061096828 kg** được trừ trong bucket chung hardware/retention thuộc 18,400–30,050 kg). Pin allowance 8S **22,800–24,800 kg** giữ nguyên, tách riêng, không double-count. Trong bucket chung, phần còn lại cho camera/harness/connector/fastener/retention giảm đúng 0,061096828 kg CAD weighed.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD weighed full (đo thực, G5-1) | 74,034358153 | 74,034358153 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`) | 0,250 | 0,500 |
| **Reservation G5** | **23,882323** | **37,482323** |
| **Dự phóng tổng G5** | **120,716681** | **136,316681** |
| Ngưỡng 140 kg | 140,000 | 140,000 |
| **Biên còn lại so 140 kg** | **+19,283319** | **+3,683319** |

- Low chính xác 120,716681152804 kg → **120,716681 kg**; high 136,316681152805 kg → **136,316681 kg**; biên +19,283319 / +3,683319 kg. **Không overrun.** So G4-2: low +0,061096828 kg, high +0,061096828 kg. Nếu ESC4 thực >0,500 kg hoặc high >140 kg phải ghi overrun, đề xuất cắt giảm và chờ @human.

### 39.5 Export STEP/STL & log (G5-1)

- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.step` — **6.793.150 bytes**; `cad step inspect`: **492 part** (242 distinct), bounds 1.383,5×1.075×**607,3** mm, mass **74,034358152809 kg**, unweighed 75, inverted 0.
- `draft/narrow-frame-inner-rails/exports/p6_robot_narrow_frame_full_drafts.stl` — **4.657.434 bytes**, binary STL **93.147 tam giác**.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.step` — **7.098.783 bytes**; `cad step inspect`: **512 part** (255 distinct), bounds 1.647,5×1.075×**607,3** mm, mass **84,045387852835 kg**, unweighed 76, inverted 0.
- `draft/narrow-frame-inner-rails/exports/p6_docked_post_a_narrow_frame_full_drafts.stl` — **4.900.234 bytes**, binary STL **98.003 tam giác**.
- Các export trên được ghi từ đúng document cuối của phiên rebuild nguội G5-1; log đầy đủ `draft/narrow-frame-inner-rails/rebuild_g5.log`; manifest `g5_mechanical_manifest.csv`; BOM `gd3_gd4_bom.csv`; DFM `DFM_gd3_gd4.md`; assembly `ASSEMBLY_gd3_gd4.md`.

### 39.6 Giả định mở, DFM/assembly và trạng thái kiểm chứng G5

- **Torque/ren/insert/nut/threadlock:** chỉ là `DESIGN_ASSUMPTION`/`PENDING_TEST`; không khẳng định torque đạt, pull-out đạt, ren ăn được hay IP. Không threadlock trên POM/PA6-GF. Mọi thử vật lý (pull-out, rung, uốn cáp, tải LIFT, FOV camera) = `PENDING_TEST`.
- **DFM:** giữ nguyên 2 điểm HOLD baseline (track frame neck **0,203 mm** ARC #30; guard ring K-factor/springback **988,03 vs 986,4 mm**); không sửa geometry baseline để “cho dễ gia công”; `PROVISIONAL_DFM` chưa xưởng duyệt. Xem `DFM_gd3_gd4.md`.
- **Assembly:** trình tự nháp khung/track → tray/pin (không cấp điện) → hộp G3/pad → thiết bị trong hộp → nắp + 6 vít M4 → camera (4+4+2 vít M4) → E-stop (4 vít M3) → LIFT (16 vít M5) → harness G4/clamp (không đổi tuyến) → checkpoint. Xem `ASSEMBLY_gd3_gd4.md`.
- **Nhãn bắt buộc:** 78 part G5 = `MODELED_ACTUAL` (chỉ đầu vít + long đen ngoài); envelope/placeholder = `REFERENCE_ENVELOPE`/`RESERVATION_ONLY`, `material=None`; kết cấu/điện/chứng nhận = `UNVERIFIED_CERT`; thử nghiệm = `PENDING_TEST`; DFM = `PROVISIONAL_DFM`; lô mẫu 001 **HOLD**; gate sản xuất **CLOSED**. Không FEA/thử vật lý/chứng nhận. **G5-V đang chờ @verifier kiểm độc lập; @cad-fixer không tự chấp nhận gate.**

## 40. GĐ5-2 — ĐÍNH CHÍNH HỒ SƠ G5 THEO G5-V FAIL (CHỈ TÀI LIỆU, KHÔNG ĐỔI CAD/EXPORT)

### 40.1 Điều kiện vào và phạm vi sửa

- **Điều kiện vào:** G5-V tại `HEAD = origin/main = ff378cbd30692397b2ba7a7d6a3ff800cf49dec0` / nội dung kỹ thuật G5-1 `cc85675fa8ee476d91679628638a15bad1b07010` kết luận **FAIL chỉ vì hồ sơ hướng dẫn lắp** (báo cáo @verifier `message:5101919a-08ef-4a77-a7fd-5624ce083b31`, Thread `thread:c26d359d-529d-48d2-94ad-4b1110c7c66a`, 2027-01-02 15:04:15 +08; Task G5-V thay thế #14). Phần CAD/rebuild/interference/mass/clearance/export và manifest/BOM đều được @verifier xác nhận đạt khi tự chạy lại; **không có blocker hình học để sửa**.
- **Blocker hồ sơ:** `ASSEMBLY_gd3_gd4.md` dòng 17 ghi long đen nắp M4 là OD9/ID2,2 × 0,8, trong khi CAD thực là **OD9/ID4,4 × 0,8**; kèm theo câu “long đen/đầu vít nhô ra X405,8–409,3” ở dòng 18 và `DFM_gd3_gd4.md` dòng 39 dễ hiểu sai là long đen nằm trong dải đó. Đây là nội dung thợ dùng để nhận/lắp part nên phải sửa cho khớp model.
- **Phạm vi G5-2:** chỉ sửa `ASSEMBLY_gd3_gd4.md`, `DFM_gd3_gd4.md`, bổ sung mục §40 này vào `CAD_REPORT.md` và cập nhật `docs/WORKFLOW_STATUS.md`. **Không sửa** code CAD, `narrow_frame_mech_g5.py`, `narrow_frame_draft.py`, baseline `cad/`, geometry G3/G4-2/G5, manifest, BOM, log hay bất kỳ file export STEP/STL nào. Không đổi nhãn, reservation, HOLD/stop conditions. Không cần rebuild/export lại vì model không đổi; @verifier sẽ kiểm diff hồ sơ và chạy lại phần cần thiết trước khi G5-V PASS.

### 40.2 Đối chiếu số đo CAD và nội dung đính chính

- **Long đen M4 (nắp G3, bracket camera, chân mast, depth pad):** `narrow_frame_mech_g5.py` gọi `_washer_z(..., 4.5, 2.2, 0.8)` / `_washer_x(405.0, ..., 4.5, 2.2, 0.8)`. Hai tham số `4.5` và `2.2` là **bán kính ngoài/bán kính trong** (mm), không phải đường kính; vì vậy CAD là **OD9/ID4,4 × 0,8**. Thể tích một long đen = π(4,5² − 2,2²) × 0,8 = **38,729554 mm³**, khớp leaf @verifier xác nhận. Hướng dẫn lắp G5-2 đã sửa thành OD9/ID4,4 × 0,8 cho nắp và ghi cùng cỡ cho các nhóm M4 còn lại (trước chỉ ghi OD9).
- **Các cỡ long đen khác đã đối chiếu đúng:** M3 E-stop `_washer_z(..., 3.0, 1.7, 0.5)` → OD6/ID3,4 × 0,5; M5 LIFT và neo hộp `_washer_z(..., 5.0, 2.75, 0.8)` → OD10/ID5,5 × 0,8. Hướng dẫn lắp đã ghi rõ ID cho cả neo hộp.
- **Bracket camera trước:** `_washer_x(405.0, cy, cz, 4.5, 2.2, 0.8)` cho long đen **X405,0–405,8**; đầu vít bắt đầu tại X405,8, dày 3,5 mm → **X405,8–409,3**; cả cụm nhô tới **X409,3**. `ASSEMBLY_gd3_gd4.md` và `DFM_gd3_gd4.md` đã tách rõ hai dải X này.
- **Ghi chú không chặn — khe nhỏ nhất của cụm nắp:** kiểm lại B-rep từ code hiện có (`_base_robot() + chassis_parts() + guard_parts()`): `g5_lid_*` vs `g3_box_top_rib_4_Alu_3x10` min **4,000000 mm** (tại long đen, `g5_lid_washer_1_M4_A2`); tới `g3_camera_pad_mast_SS304` **45,500000 mm**; rib1/2/3 lần lượt 394/249/104 mm. Vì vậy câu “khe tới mast 45,5 mm” chỉ đúng cho cặp nắp–mast, không phải khe nhỏ nhất; hướng dẫn lắp G5-2 đã ghi rõ rib4 gần hơn. Đây chỉ là bổ sung minh bạch, không sửa §39 cũ và không phải blocker.
- **Kết quả xác nhận G5-V trước đó (giữ làm lịch sử):** @verifier đã tự chạy lại diff, rebuild nguội cách ly 0 cache hit (full 492 / docked 512 part), exact interference cùng phiên (full 523 measured / docked 27 measured, 0 overlap/fits/unmeasured, partial false), mass full 74,0343581528045 kg / docked 84,04538785283053 kg, CoG (−226,883106; +66,037134; +151,841218) mm, clearance/39 long đen chạm mặt đỡ chủ ý 0,000 mm, export STL byte-identical khi tái xuất, STEP khớp mass/volume/bounds/vật liệu/số part và manifest/BOM/reservation khớp model. Các số này **không thay đổi** trong G5-2.

### 40.3 Trạng thái sau G5-2

- **Chỉ hồ sơ thay đổi:** 4 file Markdown (`ASSEMBLY_gd3_gd4.md`, `DFM_gd3_gd4.md`, `CAD_REPORT.md`, `docs/WORKFLOW_STATUS.md`); `git diff` với `ff378cb` đối với code `draft/**/cad`, baseline `cad/`, export, CSV manifest/BOM và log phải rỗng. @verifier kiểm diff hồ sơ và xác nhận lại trước khi kết luận G5-V.
- **Giữ nguyên:** 78 part `g5_*` A2-70, mass/CoG, reservation 23,882323–37,482323 kg, dự phóng 120,716681–136,316681 kg (biên +19,283319 / +3,683319 kg), 2 điểm HOLD baseline (neck 0,203 mm ARC #30; guard ring K-factor 988,03 vs 986,4 mm), các giới hạn shank/ren/nut/insert, 2 pad bị che, clamp phải/camera, E-stop liên kết chính. Nhãn `UNVERIFIED_CERT`/`PENDING_TEST`/`PROVISIONAL_DFM`/`HOLD`/`CLOSED` giữ nguyên; không FEA/thử vật lý.
- **G5-V vẫn PENDING kiểm lại; G6-1 chưa mở.** @cad-fixer không tự chấp nhận gate; GĐ6 vẫn dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail.

## 41. GĐ6-1 — ĐÓNG GÓI PROTOTYPE-READY: REBUILD NGUỘI CUỐI, EXACT INTERFERENCE, BẢO TOÀN, MASS/CoG/CLEARANCE, EXPORT VÀ BÀN GIAO G6-V

### 41.1 Điều kiện vào, phạm vi và trạng thái

- **Điều kiện vào đã thỏa:** G4-V PASS tại `HEAD = 1c5bc20193f28fb486d019ccc1fa428437d6143a` / nội dung kỹ thuật `f46e41cc1a94790d33d5195964440cebd20952a7`; G5-V PASS tại `HEAD = origin/main = 02703397a48c1b60de1dbd10b0a7f6a09cfcd550` (nội dung CAD G5-1 `cc85675fa8ee476d91679628638a15bad1b07010`, hồ sơ đính chính G5-2 `f04a432f9c2c45d8890e3aca077ee8d4ff3f8de1`). Báo cáo G5-V của @verifier: `message:50b73090-f096-4341-888e-2d6bb65e669d` lúc 2027-01-02 15:08:20 +08, Thread `thread:e7193e31-acae-471a-bd86-1fd9d2919e36`, Task G5-V thay thế #16 `in_review` chờ @human accept; G5-1 #13 và G5-2 #15 được accept lúc 15:08:23–24 +08.
- **Đặc tả/chuẩn:** `docs/spec_gd4_gd6.md` §5 và `docs/standards/draft_gd4_gd6.md` §5/§6 đã được duyệt tại `b1cd2a3`; D1–D6/E1–E4 được @human duyệt tại `message:feb91692-f703-4a31-9de2-f09320c34587`. G6-1 là **đóng gói prototype-ready**, không phải thiết kế lại, không mở change request hình học.
- **Phạm vi thực hiện:** G6-1 Task #17 `task:d637e70b-896a-47a4-a627-cda1f27dd86d`, Thread `thread:72855fee-83e9-4671-a29c-8b65da135ee6`, accountable @verifier; @cad-fixer mở/claim lúc 15:08:32–36 +08. Chỉ đo, kiểm, xuất lại từ đúng model G5-1, lưu log, bổ sung báo cáo và cập nhật tài liệu/dashboard. **Không sửa** code CAD `draft/**/cad`, baseline `cad/`, geometry G3/G4-2/G5, CSV manifest/BOM hay nhãn kỹ thuật. Hai file STEP được ghi lại vì xuất từ phiên rebuild nguội cuối; hai file STL tái xuất byte-identical (không ghi đĩa).
- **Trạng thái:** hồ sơ G6-1 kỹ thuật hoàn tất và bàn giao @verifier; **G6-V chưa PASS, @cad-fixer không tự chấp nhận gate.** Đây là CAD đã kiểm tra để đóng gói prototype, **không phải chứng nhận/sản xuất**. Nhãn giữ nguyên: `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM`; lô mẫu 001 `HOLD`; gate sản xuất `CLOSED`.

### 41.2 Rebuild nguội đúng commit cuối

- **Invalidate cache trước khi rebuild:** dừng CAD server, chuyển `C:\Users\quang.vo\.cache\cad\interference` sang backup `%TEMP%\g6_interference_cache_backup_20270102_140854`, xóa 4 document cũ (`5a5338ef…`, `4957babc…`, `4b4b8f09…`, `0c5522fb…`), khởi động lại server rồi chạy `cad run draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py` với `PYTHONPATH` đầy đủ các draft liên quan. Log nguồn `%TEMP%\g6_rebuild_final.log`; bản lưu trong repo: `rebuild_g6.log`.
- **Kết quả:** exit 0, tổng **29,65 s**, **0 cache hits** trên cả 4 model; không dùng cache interference cũ.

| Model | Document ID | Part | Bounds (mm) | Cache trong phiên nguội | Thời gian |
|---|---|---:|---|---|---:|
| `narrow_frame_chassis_draft` | `5a5338ef-35e1-5994-8a24-4a63923df5be` | 126 | 1.060 × 770 × 195 | 1 run; 1540 misses, 0 hits | 6,81 s (cold) |
| `sensor_guard_low_draft` | `4957babc-7c3e-5631-8fa8-1b7299c1002a` | 6 | 25 × 180 × 300 | 1 run; 25 misses, 0 hits | 0,14 s (warm trong phiên) |
| `p6_robot_narrow_frame_full_drafts` | `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36` | **492** | 1.384 × 1.075 × 607,3 | 15 bodies run; 6597 misses, 0 hits | 12,54 s (warm trong phiên) |
| `p6_docked_post_a_narrow_frame_full_drafts` | `0c5522fb-3a06-519f-b39b-4788ca8dde1b` | **512** | 1.648 × 1.075 × 607,3 | 1 run + 14 replayed; 4675 misses, 0 hits | 9,06 s (warm trong phiên) |

- “Warm” ở đây là các model sau dùng lại phần đã dựng **trong chính phiên server mới**; cả bốn model đều có misses > 0 và hits = 0, không có cache từ trước. `cad` 0.11.32 (build123d 0.13.0 / OCP 8.0.1.2.0).

### 41.3 Exact interference full + docked — cùng phiên nguội

- Chạy `cad model interference <id> --json` lần lượt **full rồi docked** ngay sau rebuild, `min_volume 0.001 mm³`, pose “as built”; docked `kept = 885` là cặp đã đo ở full **cùng phiên**, không phải cache cũ. Log nguồn `%TEMP%\g6_interf_full_final.json`, `%TEMP%\g6_interf_docked_final.json`.

| Model | Part | boxes_meet | distinct | apart | kept | measured | overlaps | fits | unmeasured | partial | engine |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| full | 492 | 1007 | 885 | 362 | 0 | 523 | **0** | **0** | **0** | false | 13,18 s |
| docked | 512 | 1039 | 917 | 5 | 885 | 27 | **0** | **0** | **0** | false | 8,85 s |

- Kết luận engine: `OK p6_robot_narrow_frame_full_drafts: no two parts share volume` và `OK p6_docked_post_a_narrow_frame_full_drafts: no two parts share volume`; `findings=[]`, `overlaps=[]`, `fits=[]`, `unmeasured=[]`, `measured_in="engine"`, `resolved={"poses":[],"fits":[],"min_volume":0.001}`. Thời gian tường: full 15,91 s, docked 10,25 s.
- Các khoảng cách `0,000000 mm` được nêu ở §41.5 là **mặt chạm chủ đích (face contact)** giữa các solid rời, không phải giao thể tích; exact interference xác nhận 0 overlap trên toàn bộ 492/512 part.

### 41.4 Bảo toàn, mass/CoG cuối, reservation và pin allowance

**Bảo toàn so baseline G3 `0f6c21becfcda24f7be6063c1c3dcba40e277a21` (top-level labels):**

- `old=316 → new=408`; **thêm 98** = 20 `g4_*` + 78 `g5_*`, không có label nào khác; **bỏ 6**; **thay đổi 0**.
- 6 label top-level bị bỏ (thay bằng tuyến reference G4, đúng lịch sử D1): `wp3c_raised_M12_bulkhead_body_1`, `wp3c_raised_M12_bulkhead_body_2`, `wp3c_raised_M12_bulkhead_nut_1`, `wp3c_raised_M12_bulkhead_nut_2`, `wp3c_raised_narrow_harness_24V_left_with_IMU_RTK_branches`, `wp3c_raised_narrow_harness_signal_right_OD6`.
- So snapshot G4-2: `330 → 408`, thêm 78 (tất cả `g5_*`), bỏ 0, đổi 0. **Leaf diff so snapshot G5: 492/492, thêm 0, bỏ 0, đổi 0** (vật liệu, density, volume, mass, bbox). Baseline `cad/` không bị sửa.

**Mass/CoG từ `cad model inspect` + tổng hợp leaf (file `%TEMP%\g6_measure_summary.json`, script `%TEMP%\g6_measure.py`):**

| Đại lượng | Full | Docked |
|---|---:|---:|
| Occurrences / distinct | 492 / 242 | 512 / 256 |
| CAD mass (kg) | **74,0343581528045** | **84,04538785283053** |
| Volume (mm³) | 53.557.674,25486517 | 54.889.155,233337864 |
| Bounds (mm) | 1.383,5 × 1.075 × 607,3 | 1.647,5 × 1.075 × 607,3 |
| Unweighed / inverted | 75 / 0 | 76 / 0 |
| Weighed leaves (full) | 417 | — |
| CoG full (mm) | **(−226,883106; +66,037134; +151,841218)** | — |

- Nhóm mass: G3 7,065354943583 kg; G4 0,000000000000 kg; G5 0,061096827798 kg (78 leaf, min 0,000076108695 / max 0,001574957955 kg).
- Delta so G4-2: mass full **+0,061096827798 kg**, CoG **(+0,306117; −0,063425; +0,127943) mm**. Delta so G3: mass **−0,171794922281 kg**, CoG **(+0,153836; −0,022475; −0,282482) mm**. Các delta và tổng mass trùng khớp G5-1/G5-2; không phát sinh thay đổi geometry.
- **Không double-count:** 78 part G5 đã được trừ bên trong bucket chung hardware/retention 18,400–30,050 kg; pin allowance 22,800–24,800 kg vẫn tách riêng; allowance ESC4 0,250–0,500 kg vẫn là `DESIGN_ASSUMPTION` riêng ngoài CAD/bucket.

| Hạng mục | Low (kg) | High (kg) |
|---|---:|---:|
| CAD weighed full | 74,034358153 | 74,034358153 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`) | 0,250 | 0,500 |
| **Reservation G6** | **23,882323** | **37,482323** |
| **Dự phóng tổng G6** | **120,716681** | **136,316681** |
| **Biên còn lại so 140 kg** | **+19,283319** | **+3,683319** |

- Low chính xác 120,716681152804 kg; high 136,316681152805 kg; **không overrun 140 kg**. Nếu ESC4 thực >0,500 kg hoặc high vượt 140 kg, phải ghi overrun, đề xuất cắt giảm và chờ @human; nếu vendor xác nhận chỉ 3 kênh thì bỏ allowance ESC4.

### 41.5 Clearance và tiếp xúc cuối (B-rep exact)

Nguồn `%TEMP%\g6_clearance_check_out.txt` (`cad run %TEMP%\g6_clearance_check.py`, exit 0, 25,85 s) đo từ đúng model rebuild; các số G5 giữ nguyên được kiểm lại từ `%TEMP%\g5_clearance_check_out.txt` và `g5_lid_*` vs rib4 tại G5-2.

| Hạng mục kiểm | Cặp đo | Kết quả cuối | Đánh giá |
|---|---|---:|---|
| **Upper rails – pin** | `narrow_side_rail_left/right_RHS40x30x1_2_GalvCarbon` (Z200–230) vs 8 cell block (max top Z171,5) | **28,500000 mm** (Z: 200 − 171,5) | Đạt ≥10 mm; vật liệu pin không bị dời |
| **Funnel – dock** | `receiver_funnel_left_SS304_D72x44` vs `contact_housing_left_PA6`; bên phải tương tự | **3,000000 mm** mỗi bên | Giữ baseline; không chạm housing |
| Funnel – dock (lân cận) | Funnel trái → `cone_guide_pin_2_SS304_L36`; funnel phải → `cone_guide_pin_1_SS304_L36` | 2,959181771 mm mỗi bên | Không tiếp xúc; gần hơn housing một chút |
| **Belt – track box** | `track_belt_150x60x37_nominal` trái/phải vs 14 frame leaf mỗi bên | **6,324007 mm** mỗi bên — **tie** tại cả `track_box_*_long_rail_inner_RHS20x50x2_5_GalvCarbon` và `track_box_*_long_rail_outer_RHS20x50x2_5_GalvCarbon` (số đo độc lập G6-V xác nhận tie; script G6-1 trả về inner trước) | Đạt (baseline yêu cầu ≥3 mm) |
| **Camera pad – support bracket** | `wp3c_raised_camera_depth_pad_reserve_SS304_3mm` vs `camera_pad_support_bracket_SS304` | 0,000000 mm (X508–520/Z600–603 vs X495–520/Z596–600) | Mặt chạm chủ đích; không overlap |
| Camera mast – support bracket | `g3_camera_pad_mast_SS304` vs support bracket / ngược lại | 0,000000 mm | Mặt chạm chủ đích tại Z596 |
| **Camera front bracket – body** | `g3_camera_front_bracket_plate_SS304_5mm` (X400–405) vs body placeholder (X405–435) | 0,000000 mm tại X405 | Mặt chạm chủ đích; lens X435–447 |
| Camera G4 route – front bracket | `g4_route_camera_front` vs `g3_camera_front_bracket_plate_SS304_5mm` | 12,500000 mm | Dương |
| Camera G4 route – body / lens | vs body placeholder / lens placeholder D24 | 0,000000 mm (mặt đầu chủ đích) / 26,177280 mm | Đầu tuyến chạm mặt đích; không chạm lens |
| Camera G5 bracket hardware – body / lens | 8 part `g5_cam_bracket_*` vs body / lens | **0,500000 mm** / **35,929037 mm** | Dương; không cản body/lens |
| **Camera +X** | Long đen bracket X405,0–405,8; đầu vít X405,8–409,3; **max X = 409,300000 mm** | **409,300000 mm** | Thấp hơn mặt trước body X435 và lens X447; không nhô qua lens |
| **E-stop G5 – Uguard / mushroom** | Cụm trái/phải `g5_estop_*` vs `Uguard_rear` tương ứng / mushroom D40 2NC | **0,500000 mm** mỗi bên / **11,824383 mm** mỗi bên | Dương; không cản nút/mushroom |
| **LIFT G5 – eye** | `g5_lift_A1..A4_*` (8 part/pad) vs `LIFT_A*_M8_eye_Dring` | **9,024873 mm** mỗi pad | Dương; hardware nằm ngoài đường bao eye |
| **G4 trunk – LIFT** | `g4_route_trunk_left_24v` / `g4_route_trunk_right_signal` vs pads+eyes LIFT | **10,020824 mm** mỗi tuyến (A1/A2 eye) | Dương |
| Motor / charge / camera route – LIFT | Motor tree vs LIFT; charge tree vs LIFT; camera route vs LIFT | 24,500000 / 237,601330 / 253,925428 mm | Dương |
| **G4 trunk – E-stop** | Trunk trái/phải vs Uguard_rear của E-stop tương ứng; vs connector block POM | **1,000000 mm** mỗi bên; **0,000000 mm** | 0 là mặt đầu chủ đích tại connector, không overlap |
| **Clamp harness** | Trunk trái vs 16 part clamp (POM + post); trunk phải vs 16 part clamp | **0,200000 mm** (`narrow_clamp_left_1_POM`); **131,000000 mm** (`narrow_clamp_right_3_POM`) | Giữ reroute G4-2 đã PASS |
| Clamp rear_2 | Trunk trái vs `narrow_clamp_rear_2_POM`; vs `_SS304_post` | **2,000000 mm**; 6,816654 mm | Dương, đúng G4-2/G5-V |
| G5 lid hardware – rib4 / mast | `g5_lid_*` vs `g3_box_top_rib_4_Alu_3x10` / `g3_camera_pad_mast_SS304` | **4,000000 mm** (tại washer) / 45,500000 mm | Khe nhỏ nhất cụm nắp là rib4, khớp G5-2 |
| G5 mast foot – rib3 | `g5_mast_foot_*` vs `g3_box_top_rib_3_Alu_3x10` | 22,000000 mm | Dương |
| G5 box anchor – heatsink / ESC4 | `g5_box_anchor_*` vs heatsink base / `g4_conn_esc4_reserve` | 5,000000 mm / 184,643413 mm | Dương |

- Tất cả khoảng cách trên là khoảng cách B-rep exact; `0,000000 mm` chỉ xuất hiện ở các mặt chạm thiết kế (pad–bracket, bracket–mast, bracket–body, đầu tuyến–body/connector) và exact interference vẫn 0 overlap. Không có kết luận FEA, mỏi, rung, biến dạng nhiệt hay IP từ các số hình học này.

### 41.6 BOM / manifest / DFM / assembly khớp model cuối

- **Không thay đổi CSV** vì geometry G3/G4/G5 không đổi. Kiểm lại bằng script (`g5_validate_csv.py`):
  - `g5_mechanical_manifest.csv`: **97 dòng dữ liệu / 11 cột**, không dòng lỗi cột; 78 dòng `added_modeled` = **0,061096827797765 kg**, khớp tổng G5 CAD 0,061096827798 kg; còn lại 1 subtotal + 8 retained G4-2 + 10 open/reservation.
  - `gd3_gd4_bom.csv`: **498 dòng dữ liệu / 11 cột**, không dòng lỗi cột; 492 dòng part P001…P492 tổng **74,034358152804444 kg** + 6 dòng tổng hợp; khớp CAD full 74,034358152805 kg và 492 occurrence.
  - `g4_electrical_manifest.csv`: **30 dòng / 10 cột**, không lỗi cột; 20 part `g4_*` `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` `material=None`, allowance ESC4 riêng.
- **Nhãn vật liệu/khối lượng:** 78 part G5 = `MODELED_ACTUAL`, A2-70 (`A2_70_Stainless_Steel`, density 7930 kg/m³, 78 part trong cả STEP full và docked); chỉ gồm đầu vít + long đen ngoài. Envelope/placeholder không khối lượng = `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` (`material=None`), nằm trong reservation; unweighed full 75 / docked 76, inverted 0. Không đổi cách ghi nhãn.
- **DFM:** `DFM_gd3_gd4.md` giữ nguyên nội dung G5 đã đính chính (long đen nắp M4 OD9/ID4,4×0,8; dải X bracket 405,0–405,8 / 405,8–409,3; khe rib4 4,0 mm); bổ sung mục trạng thái G6-1 tham chiếu §41. Vẫn `PROVISIONAL_DFM`, giữ 2 điểm HOLD baseline (track frame neck 0,203 mm ARC #30; guard ring K-factor/springback 988,03 vs 986,4 mm), chưa xưởng duyệt.
- **Assembly:** `ASSEMBLY_gd3_gd4.md` giữ nguyên 11 bước lắp, bản đồ retention, torque `DESIGN_ASSUMPTION`, checkpoint và giới hạn G5; bổ sung mục trạng thái G6-1 tham chiếu §41. Vẫn `PENDING_TEST`, không threadlock POM/PA6-GF, không dùng eye/pad LIFT để nâng thật khi chưa kiểm định.

### 41.7 Export STEP/STL full + docked từ model rebuild

- Xuất từ đúng document cuối của phiên rebuild nguội G6: full `4b4b8f09-0e62-5ccd-9633-3ed45e14aa36`; docked `0c5522fb-3a06-519f-b39b-4788ca8dde1b`. Kết quả: 4 lệnh export exit 0; STEP ghi đĩa, STL `written:false` vì đã byte-identical. Kiểm tra STEP bằng `cad step inspect --json`; số tam giác đọc trực tiếp header binary STL (`84 + 50×N` bytes khớp kích thước file).

| File (`draft/narrow-frame-inner-rails/exports/`) | Bytes | SHA-256 | `cad step inspect` / STL |
|---|---:|---|---|
| `p6_robot_narrow_frame_full_drafts.step` | **6.793.150** | `3FACD5D3FE2215F00A7793097CC35A59F3974A574F8C1282C431B47959338F7E` | 492 occ / 242 distinct; bounds 1.383,5×1.075×607,3; volume 53.557.674,25493798 mm³; mass **74,03435815280875 kg**; unweighed 75; inverted 0; 14 vật liệu; `A2_70_Stainless_Steel` 78 part @7930 |
| `p6_robot_narrow_frame_full_drafts.stl` | **4.657.434** | `4997570916ACE6A0D2DF21EC0BDE49852006C34CC3D198247507ED1E933B7F28` | **93.147 tam giác**; không đổi, byte-identical |
| `p6_docked_post_a_narrow_frame_full_drafts.step` | **7.160.448** | `BF5E6123709A20EB10BFB6E554E8627EBD2044A11B48888C80A15BDAD5F51CA0` | 512 occ / **256 distinct**; bounds 1.647,5×1.075×607,3; volume 54.889.155,23341065 mm³; mass **84,04538785283476 kg**; unweighed 76; inverted 0; 16 vật liệu; `A2_70_Stainless_Steel` 78 part @7930 |
| `p6_docked_post_a_narrow_frame_full_drafts.stl` | **4.900.234** | `2A5DD5B26552EE9ED63ED458D12A9CB6084769AEAD92B2A614ED351148E7DB95` | **98.003 tam giác**; không đổi, byte-identical |

- **Đối chiếu metadata:** STEP full khớp model inspect về occurrences, bounds, mass (sai khác làm tròn serialization ~4×10⁻¹² kg), unweighed, inverted, vật liệu. STEP docked khớp occurrences 512, bounds, mass, unweighed 76, inverted 0, 16 vật liệu (gồm 2 vật liệu dock: `Nylon_PA12`, `Brass_C360_HALF_HARD`).
- **Minh bạch thay đổi file xuất so G5-1:** full STEP cùng kích thước 6.793.150 B nhưng **hash đổi** (`DCD600F3…` → `3FACD5D3…`); docked STEP tăng từ 7.098.783 B lên **7.160.448 B** (+61.665 B, hash `0DC88063…` → `BF5E6123…`) do `cad step inspect` ghi nhận **distinct 256 thay vì 255** dù occurrences vẫn 512, mass/volume/bounds/vật liệu không đổi. Đây là biến thiên tuần tự hóa/dedup shape của writer STEP khi xuất từ phiên nguội mới (đã từng xảy ra chiều ngược lại giữa các lần xuất G5: 242 vs 241 distinct), **không phải thay đổi geometry**: leaf diff 492/492 bằng 0, mass/CoG trùng G5, cả hai STL byte-identical và tái xuất không ghi đĩa. G6-V cần kiểm độc lập lại STEP/STL và xác nhận điểm này; không ẩn khác biệt blob.

### 41.8 Câu hỏi mở cần kỹ sư/vendor xác nhận (không chặn việc kiểm G6-V)

> Đây là các câu hỏi **mở**, không phải thông số đã chốt; danh sách đầy đủ ở `docs/spec_gd4_gd6.md` §6. Chưa có trả lời văn bản/datasheet mã–phiên bản nào; mọi xác nhận phải cập nhật lại spec/BOM/reservation qua change control.

1. **Pin / BMS / fuse / contactor / busbar / sạc (kỹ sư điện + vendor pin):** kiến trúc bảo vệ thực (BMS, fuse tổng 80 A theo yêu cầu hay fuse 150 A DC placeholder, contactor DC, fuse nhánh, pre-charge/anti-spark); bộ nào trong pack, bộ nào trong hộp G3; connector sense BMS và 4 NTC (loại, số chân, vị trí, chiều dài); dòng/điện áp/loại fuse và contactor, coil 24 V hay khác, tổn thất nhiệt, khoảng cách cách ly; busbar/terminal tiết diện, mạ, mô-men, lực tiếp xúc, terminal hiện tại có đủ 100 A không; giắc pin ≥100 A (mã, IP, chu kỳ cắm, rãnh cáp) và tiết diện/sụt áp 6 AWG; phương án sạc pad D5 hay giắc riêng, CC/CV 8S LFP ≤29,2 V, bảo vệ đảo cực/quá áp/nhiệt, relay/contactor sạc; DC-DC 24→12/5 V công suất/cầu chì/vị trí.
2. **Motor / ESC / hộp điều khiển (vendor motor/ESC + kỹ sư điều khiển):** dòng liên tục/đỉnh, nhiệt, envelope và vị trí connector thực của motor track ×2, motor cắt, belt/hộp số; xác nhận **ESC4 hay chỉ 3 kênh** (nếu 3 thì bỏ allowance ESC4 0,250–0,500 kg); vị trí/đường đi motor phase và cảm biến; nhiệt trở/heatsink và thông gió; nắp hộp G3, gasket, insert/lỗ thoát; ánh xạ kênh NTC/BMS; cửa `charge_in` riêng X+ (D5) và bố trí đấu dây trong hộp.
3. **Connector / gland / cách điện / sạc (vendor connector + kỹ sư điện):** mã connector/gland thực, IP67, đường kính cắt lỗ, gasket/locknut, mô-men siết, strain relief; một hay nhiều cửa signal; vị trí và hướng cắm motor P4/flail/track; bán kính uốn và service loop; tách cách ly 220 V/DC, nối đất/dòng rò; vật liệu/mạ/ăn mòn điện hóa thép–nhôm/SS–nhôm; có cần long đen/đệm cách điện không.
4. **Routing / cơ khí / FEA (kỹ sư cơ khí + xưởng):** phương án cố định thực cho 2 pad hộp `rail_1`/`crossmember_1` bị placeholder che (G5 chưa có fastener, không tự khoan); clamp mới cho trunk phải và tuyến camera; liên kết kết cấu chính của base E-stop xuống khung; kiểm tra uốn/rung/mỏi của tuyến và clamp, không siết bẹp cáp, không threadlock POM/PA6-GF; ren/insert/nut/shank/chiều dài vít thực, torque và pull-out/rung cho M3/M4/M5; độ bền weld/mast/track box, FEA hàn–kết cấu, giữ 2 điểm HOLD (neck 0,203 mm ARC #30; guard ring K-factor 988,03 vs 986,4 mm); quy trình laser/chấn/hàn/TIG, dung sai, phẳng pad, lớp phủ/anodize/mạ, kiểm mối ghép tray/pin và khe upper rails–pin ≥10 mm khi có tải.
5. **An toàn flail / E-stop / vận hành / kiểm định (kỹ sư an toàn + vendor thiết bị):** chuỗi an toàn thực (khóa cơ khí khi mở guard/nắp, cảm biến tốc độ/lưỡi, phanh khi mất điện, khoảng dừng an toàn, nối E-stop 2NC vào mạch nào, kiểm tra chức năng định kỳ); kiểm mòn/lỏng/lực ly tâm flail, vật liệu/mối hàn guard/trục; chứng nhận eye/stud M8, tải nâng LIFT, hệ số an toàn, kiểm định định kỳ — **không dùng eye/pad để nâng thật khi chưa kiểm định**; test plan (ai chạy, thiết bị đo, biên bản, tiêu chí đạt) cho pull-out, torque, rung, uốn cáp, IP, tải LIFT, E-stop, FEA/thử flail; mọi kết quả cho đến lúc đó là `PENDING_TEST`.
6. **Camera / LiDAR / RTK (vendor cảm biến + kỹ sư tự động hóa):** envelope, ống kính, connector và cable thực của camera; FOV có bị bracket/hood/guard che không, rung/ẩm/bụi và phương án gá; vị trí thực và tuyến service loop của LiDAR/RTK sau khi 2 harness G3 cũ được thay bằng reference route G4; cắt lỗ/kín nước, connector, hiệu chuẩn và EMI. Các envelope này hiện `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` (`material=None`), chưa có DFM chi tiết.

### 41.9 Kết luận GĐ6-1, giới hạn và việc kế tiếp

- **Đã kiểm bằng CAD:** rebuild nguội đúng commit cuối (0 cache hits), exact interference full+docked 0 overlap/fits/unmeasured, bảo toàn baseline G3/G4/G5, mass/CoG cuối, reservation + pin allowance + allowance ESC4 minh bạch, low/high 120,716681–136,316681 kg ≤140 kg, clearance các điểm yêu cầu, export STEP/STL full+docked và `cad step inspect`, manifest/BOM/DFM/assembly khớp model; log nguồn `rebuild_g6.log`; báo cáo này §41 (giữ §37/§38/§39/§40).
- **Không tuyên bố:** không FEA, không thử vật lý, không chứng nhận kết cấu/điện/an toàn/IP, không xác nhận ren/torque/pull-out, không kiểm tra FOV/rung thực, không phê duyệt dung sai/xưởng. Các phần đó vẫn `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM`.
- **Điểm mở phải theo dõi:** shank/ren/lỗ/nut/insert của fastener G5 chưa modeled (chỉ đầu vít + long đen ngoài); 2 pad hộp bị che chưa có fastener; chưa có clamp mới trunk phải/camera; E-stop base chưa có liên kết chính xuống khung; envelope motor/belt/camera/connector còn `material=None`; 2 điểm HOLD baseline còn nguyên. Các điểm này không được tự sửa trong G6-1; nếu cần thay đổi hình học phải mở change request và gate lại.
- **Trạng thái gate/handoff:** G6-1 kỹ thuật hoàn tất, commit nhỏ + push sau khi cập nhật tài liệu/dashboard; **G6-V do @verifier mở/claim và kiểm độc lập, chưa PASS**; @cad-fixer không tự accept. Sau handoff không giữ Claim nào và dừng cho đến khi có kết luận gate.
- **Dừng bắt buộc:** không mua vật tư, không cắt/hàn, không cấp điện pin, không chạy flail; lô mẫu 001 vẫn `HOLD`, gate sản xuất vẫn `CLOSED` cho đến khi các xác nhận kỹ sư/vendor và thử nghiệm thực tế được hoàn tất theo quy trình.
