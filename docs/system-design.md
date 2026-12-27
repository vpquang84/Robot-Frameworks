# Thiết kế hệ thống — Robot cắt cỏ bánh xích v2 (P0)

Trạng thái: **P0–P6 — đã mở P6: assembly/BOM/export cấu hình chốt ~140 kg (xích 180×60×36, không nhôm, hộp in 3D ASA/PETG, bỏ đối trọng)**.
Tài liệu này là thiết kế khái niệm; P6 dùng geometry envelope P1/P3/P4/P5, còn chi tiết giảm khối lượng cần bản vẽ chế tạo.
Yêu cầu gốc nằm ở
[requirements.md](requirements.md).

## 1. Tóm tắt kiến trúc

Robot 2 dải xích độc lập (skid-steer), 2 motor cắt (trung tâm + tay đòn sau-trái), 1 module pin
8S LFP 100 Ah tháo nhanh, tự hành bằng RTK-GNSS + LiDAR 2D + IMU + odometry và tự về dock sạc
phía trước.

```
                         +------------------------------+
                         |  RTK-GNSS / LiDAR 2D / camera |
                         |  (cột cảm biến phía trước)     |
                         +--------------+---------------+
                                        |
   +------------------------------------+------------------------------------+
   |                         Khung gầm / sàn skid                           |
   |   +------------------+   +----------------------+   +---------------+   |
   |   | Hộp điều khiển   |   | Khoang pin thấp giữa |   | Cụm mower     |   |
   |   | IP67 + thermal   |   | 8S LFP 100 Ah        |   | trung tâm     |   |
   |   +------------------+   | rút ngang phải/nắp   |   | 600 mm*       |   |
   |                          +----------------------+   +---------------+   |
   |                                                                        |
   |  [Track trái]========================================[Track phải]       |
   |       |                     [Tay đòn sau-trái 250 mm, gập, lò xo]       |
   |       |                              \___ đầu cắt Ø300 mm (gốc cây)     |
   +------------------------------------------------------------------------+
      +X (trước)                                              -X (sau)
      * C-01: 600 mm không lọt giữa 2 xích 180 mm khi phủ bì 770 mm — xem §7
```

## 2. Bố trí và hệ tọa độ

- Gốc tại mặt đất (Z = 0), +X tiến, +Y trái, +Z lên.
- Trọng tâm mục tiêu thấp; module pin đặt thấp giữa thân; motor, hộp số, pin là khối lượng lớn ở dưới.
- Cụm mower trung tâm dưới khung gầm; tay đòn sau-trái gắn ở góc sau-trái để không vướng khoang pin.
- Dock sạc đặt trước robot; robot tiến vào dock; 220 V ở đầu lối; mái che.

### P0 — vị trí khối bao (mm)

| Khối | Khoảng X | Khoảng Y | Khoảng Z | Ghi chú |
|---|---|---|---|---|
| Track trái | −460…+460 | +205…+385 | 0…200 | Khối bao 180 mm, dài 920 mm |
| Track phải | −460…+460 | −385…−205 | 0…200 | Đối xứng |
| Sàn/khung trên | −460…+460 | −385…+385 | 200…260 | Đáy khung cách đất 200 mm |
| Bumper trước/sau | +460…+575 / −575…−460 | −385…+385 | 200…300 | Tạo phủ bì 1 150 mm |
| Pin 8S 100 Ah (placeholder) | −250…+150 | −150…+150 | 260…400 | 400 × 300 × 140 |
| Hộp điều khiển IP67 (placeholder) | −150…+150 | −150…+150 | 400…510 | Trên pin |
| Cột cảm biến + LiDAR | +380…+410 | −45…+45 | 260…950 | Đỉnh 950 mm là giả định |
| Mower trung tâm 600 mm* | −250…+250 | −300…+300 | 60…160 | **Chồng vào 2 track** (xem §7) |
| Tay đòn trái gập | −460…−280 | +200…+300 | 260…380 | Nằm trên khung, trong phủ bì |

Phủ bì P0: **1 150 × 770 × 950 mm** (X × Y × Z).

## 3. Thiết kế các hệ

### 3.1 Cụm bánh xích

**Cấu tạo:**
- 2 track frame thép tấm 4–5 mm (hoặc nhôm 6 mm), hàn/bolted; long đen; lỗ xả bùn.
- Nhông dẫn động 9 răng (bước 60 mm, đường kính bước 175,4 mm) — xác nhận với nhà cung cấp xích;
  thép 45#/40Cr, nhiệt luyện răng; hub tháo rời.
- Bánh căng trước Ø130 mm; cơ cấu căng xích có hành trình ≥30 mm; ổ bi kín.
- 3 bánh đỡ mỗi bên Ø90–100 mm; 1 bánh đổi hướng trên Ø40–50 mm; ổ bi kín 2RS; trục inox/thép mạ.
- Trục nhông trên 2 ổ bi trong track frame, nối hộp số qua khớp nối đàn hồi — **không truyền tải
  trọng của xích vào hộp số 5GU**.
- Tấm gạt bùn/wear pad thay được; chắn bùn trên; nắp ổ bi ngoài tháo nhanh để thay xích/nhông.

**Kiểm tra vòng xích:**
- Xích 180×60×36 → chu vi **2 160 mm** (giả định `36` là số mắt, bước 60 mm).
- Với nhông 9 răng (Øbước 175,4) + bánh căng Ø130: khoảng cách tâm cần ~**840 mm**;
  chiều dài cụm track ~**993 mm**.
- Mục tiêu “cụm track ~0,92 m” thiếu ~73 mm so với vòng xích 2,16 m. Đây là **C-02**; P1 phải
  giải bằng: tăng chiều dài cụm track (vẫn có thể nằm trong phủ bì 1,15 m nếu giảm bumper), đổi
  nhông/bánh căng, hoặc chọn xích khác. **Chưa chốt nhông/bánh căng cuối.**

**Vật liệu/chống nước:** trục và ốc inox 304; ổ bi kín; mỡ chịu nước; lỗ xả bùn; sơn phủ track
frame; bảo dưỡng căng xích định kỳ.

### 3.2 Khung gầm, khoảng sáng gầm và nền sình

- Yêu cầu: khoảng sáng gầm **≥130 mm**. P0 đặt **200 mm** (đáy khung) để dự trù lún **30–50 mm**
  (yêu cầu mới của môi trường) → khoảng sáng hiệu dụng còn **150–170 mm**.
- Áp lực mặt đất (ước tính với chiều dài tiếp xúc ~0,80 m):

| Khối lượng | Diện tích tiếp xúc (2×0,18×0,80 m) | Áp lực |
|---:|---:|---:|
| 95 kg | 0,288 m² | 3,24 kPa |
| 100 kg | 0,288 m² | 3,41 kPa |
| 105 kg | 0,288 m² | 3,58 kPa |

- Nền sình nhẹ lún 3–5 cm; P0 chưa mô phỏng đất mềm (xem C-07).
- Khung: dầm dọc/ngang thép SS400 hoặc inox 304 3–5 mm, cắt laser + gấp + hàn/bolted; sàn skid
  3 mm tháo rời, bo tròn, lỗ xả bùn; khoang pin thấp giữa; hộp điều khiển phía trên; bumper trước/sau.
- Điểm nâng: 4 mắt/thanh; bảo dưỡng: tháo sàn skid, tháo track unit, tháo mower.

### 3.3 Truyền động và phanh

- 2 × motor DC công nghiệp 24 V 250 W, khung 90 mm; hộp 5GU 1/50, **~36 rpm**; cốt ra Ø15 mm có
  rãnh cavet, mặt bích 90×90 mm; **phanh điện từ E-brake**.
- Với nhông 9 răng (bán kính bước 0,0877 m):
  - Tốc độ xích: `36/60 × π × 0,1754 = 0,331 m/s`.
  - 2 giờ chạy liên tục ≈ 2,38 km (chưa kể quay đầu).
  - Nếu motor 250 W @ 1800 rpm: mô-men motor ≈ 1,33 N·m; qua 1/50, hiệu suất ~0,8 → **≈53 N·m**
    tại nhông; lực kéo mỗi xích ≈ 604 N (bị giới hạn bởi bám).
  - Dòng motor mỗi bên ≈ 250/24 ≈ 10,4 A (chưa kể tổn thất/khởi động).
- **Lưu ý thiết kế:** trục ra Ø15 mm của 5GU phải được đỡ bằng gối ổ bi ngoài; không cho tải
  hướng kính của xích tác động trực tiếp lên hộp số. Phanh phải giữ được robot trên dốc khi mất điện.
- Nguồn: 24 V trực tiếp; dây 6 AWG; cầu chì tổng 80 A; connector ≥100 A; cầu chì nhánh cho 2
  driver di chuyển, 2 ESC cắt, actuator gập, hộp điều khiển.

### 3.4 Cụm cắt trung tâm

- 1 motor BLDC 24 V 400–500 W, 3 000 rpm, mặt bích 80/86 mm, IP65; truyền đai răng sang trục
  chính trên 2 ổ bi; đĩa cắt **~Ø300 mm** loại dao văng.
- Vùng cắt yêu cầu **±0,30 m (600 mm)**. Nếu chỉ 1 đĩa Ø300 thì vùng cắt chỉ 300 mm → **C-03**:
  cần 2 đĩa Ø300 cùng motor/đai, đĩa Ø600, cơ cấu quét ngang, hoặc giảm vùng cắt công bố.
- Deck nằm dưới khung, giữa 2 xích; có vành chắn kín, con lăn/skid chống cắt đất, điều chỉnh
  chiều cao 2–3 mức, tháo rời 4 bulông + giắc nhanh; máng xả cỏ hướng sau, không thổi vào xích.
- **C-01:** với xích 180 mm và phủ bì 0,77 m, khe giữa 2 xích chỉ 410 mm; deck 600 mm sẽ chồng
  vào 2 xích. P0 đã xác nhận chồng **4,75 L mỗi bên**. Phương án đề xuất: tăng phủ bì lên
  ~0,98–1,00 m (vẫn lọt lối 1,38 m) hoặc giảm vùng cắt/đặt deck trước-sau xích.

### 3.5 Tay đòn cắt sau-trái

- Bản lề ở góc sau-trái; tay đòn **250 mm**; đầu cắt Ø300 mm dao văng; motor BLDC 24 V 400–500 W
  (hoặc motor riêng phù hợp); truyền đai; cơ cấu gập để vận chuyển; lò xo hồi vị đưa arm về vị trí
  làm việc.
- Đầu cắt đặt **sau đuôi dải xích trái** (X < −460 mm) để không va với xích; trong vận chuyển
  gập vào trong phủ bì 0,77 m.
- Con lăn/vành chắn tiếp xúc thân cây trước; lưỡi lùi vào trong so với guard để không cắt thân.
  Lò xo cho phép arm nhả khi gặp cọc/đá; hành trình nhả và vị trí bản lề là **C-05** — cần tính
  với thân cây Ø0,12 m và khoảng cách hàng 1,5 m.
- Cảm biến: công tắc hành trình gập; cảm biến góc/dòng motor; có thể thêm siêu âm/ToF.
- 2 lượt/lối: lượt đi cắt hàng bên trái (tay đòn), lượt về cắt hàng bên phải (robot quay đầu,
  tay đòn ở phía đối diện hàng). Cụm trung tâm cắt dải giữa lối.

### 3.6 Pin, BMS, khoang pin và dock

**Pin (đã chốt):**
- 1 module **8S LFP 100 Ah** = 25,6 V danh định, đầy 29,2 V, **2,56 kWh**.
- Vỏ nhôm kín **IP67**; gioăng silicone; van cân bằng áp suất **IP68**; BMS áp mặt lưng vào thành
  vỏ nhôm; giắc nguồn chống nước **≥100 A**; cầu chì; tay kéo/khoá/ray trượt.
- Khoang thấp giữa thân; rút ngang bên phải hoặc mở nắp trên; không vướng tay đòn sau-trái.

**Kiểm tra 2 giờ (C-04):**

| Tải phía pin (giả định) | Năng lượng 2 h | Thời gian với 2,30 kWh khả dụng |
|---:|---:|---:|
| 1 000 W | 2,00 kWh | 2,30 h |
| 1 150 W | 2,30 kWh | 2,00 h |
| 1 300 W (2×400 W cắt + 2×250 W di chuyển) | 2,60 kWh | 1,77 h |
| 1 500 W (2×500 W cắt + 2×250 W di chuyển) | 3,00 kWh | 1,54 h |

Do đó **2 giờ chỉ đạt nếu tải trung bình ≤ ~1 150 W** (hoặc pin lớn hơn). Cần đo dòng motor
thực tế khi cắt cỏ; không dùng tải định mức đồng thời làm cam kết 2 h.

**Dock sạc:**
- Dock mũi trước; 220 V đầu lối; mái che; phễu/thanh dẫn hướng; tiếp điểm sạc lò xo; bộ sạc
  CC/CV 8S LFP ≤29,2 V; LED/IR/marker; nút E-stop; cảm biến nước.
- Robot tự về khi SoC thấp (ngưỡng cần chốt, đề xuất ~20–25%) hoặc theo lịch; trước khi dock:
  tắt mower, gập tay đòn; vào dock chậm; sạc qua BMS; không cắt cỏ khi đang sạc.

### 3.7 Điều khiển, điện và cảm biến

- Hộp điều khiển nhôm đúc **IP67**; driver/ESC áp đáy hộp qua thermal pad; cable gland IP68/giắc
  tròn chống nước; tách khỏi khoang pin.
- Bus 24 V; 2 driver di chuyển (có phanh), 2 ESC/BLDC cắt, driver actuator gập; BMS; DC-DC 24→12/5 V;
  cầu chì tổng 80 A + cầu chì nhánh; E-stop; contactor/anti-spark.
- Máy tính chính (ROS 2) + MCU an toàn; IMU; encoder motor; LiDAR 2D; RTK-GNSS rover + base station;
  camera (đề xuất); siêu âm/ToF; bumper; giám sát từ xa (Wi-Fi/4G tùy chọn).
- Bố trí: LiDAR 2D trên cột phía trước; RTK trên cột; IMU gần tâm; antenna; giắc USB/Ethernet
  chống nước.
- **C-06:** chiều cao cột/đỉnh LiDAR chưa chốt; tán cây z = 0,85 m. P0 dùng đỉnh 0,95 m để minh hoạ.

### 3.8 An toàn, DFM/DFA, bảo dưỡng

- Vành chắn lưỡi kín 360°, dao văng; máng xả cỏ; khe hở kiểm tra; khoá bảo trì; E-stop; phanh
  E-brake; cảm biến nghiêng/lật; interlock nắp bảo vệ/đang sạc; chống nước IP.
- Thép SS400 (sơn tĩnh điện) hoặc inox 304; laser cut + chấn + hàn + bulông; hạn chế đúc.
  Ốc inox 304, long đen cách điện; bảo dưỡng: căng xích, ổ bi, lưỡi, vệ sinh bùn, van thông hơi.
- Module hóa: track unit, mower trung tâm, tay đòn, nguồn pin, hộp điều khiển, cột cảm biến,
  dock — mỗi module tháo bằng bulông + giắc nhanh.

## 4. Danh sách part/assembly dự kiến

| Assembly | Part chính (P1–P6) |
|---|---|
| **ASM-01 Khung gầm** | `P-CH-01` khung chính; `P-CH-02` sàn skid; `P-CH-03` ray/khay pin + khoá; `P-CH-04` hộp điều khiển + nắp; `P-CH-05` cột cảm biến; `P-CH-06` giá treo mower; `P-CH-07` bản lề tay đòn; `P-CH-08` bumper trước/sau; `P-CH-09` điểm nâng; `P-CH-10` bản tiếp điểm sạc |
| **ASM-02 Track L/R** | `P-TR-01` track frame; `P-TR-02` nhông; `P-TR-03` trục + gối ổ bi; `P-TR-04` bánh căng; `P-TR-05` căng xích; `P-TR-06` bánh đỡ; `P-TR-07` bánh đổi hướng; `P-TR-08` gạt bùn/wear pad; `P-TR-09` xích mua; `P-TR-10` chắn bùn; `P-TR-11` giá motor/5GU; `P-TR-12` nắp ổ bi |
| **ASM-03 Mower trung tâm** | `P-MC-01` deck/vỏ; `P-MC-02` trục chính; `P-MC-03` đĩa/dao; `P-MC-04` vành chắn; `P-MC-05` giá motor + truyền đai; `P-MC-06` skid/roller; `P-MC-07` chỉnh cao; `P-MC-08` khoá/nâng; `P-MC-09` máng xả |
| **ASM-04 Tay đòn trái** | `P-AR-01` giá bản lề; `P-AR-02` tay đòn 250 mm; `P-AR-03` actuator gập; `P-AR-04` lò xo/khớp nhả; `P-AR-05` cổ tay/đầu cắt; `P-AR-06` vành/con lăn chạm cây; `P-AR-07` trục/đĩa; `P-AR-08` motor; `P-AR-09` khoá vận chuyển; `P-AR-10` công tắc/cảm biến |
| **ASM-05 Pin** | `P-BT-01` vỏ hộp IP67; `P-BT-02` cụm cell/holder/busbar; `P-BT-03` BMS; `P-BT-04` giắc ≥100 A; `P-BT-05` tay kéo/khoá/ray; `P-BT-06` van IP68/tấm nhiệt; `P-BT-07` cầu chì/contactor |
| **ASM-06 Điện/cảm biến** | Hộp IP67, driver/ESC, máy tính, MCU, LiDAR, RTK, IMU, camera, siêu âm/ToF, E-stop |
| **ASM-07 Dock** | Đế, phễu dẫn hướng, tiếp điểm, bộ sạc, mái che, đèn/IR, E-stop |

## 5. Link/joint dự kiến cho ROS 2 (chốt sau P1–P5)

| Link | Parent | Joint | Loại/DOF | Ghi chú |
|---|---|---|---|---|
| `base_link` | world | fixed | — | root |
| `track_frame_left/right` | base_link | fixed (hoặc revolute ±5°) | 0–1 | track frame, bánh căng, bánh đỡ |
| `sprocket_left/right` | track_frame | continuous | 1 | trục Y; motor 250 W |
| `idler_left/right` | track_frame | continuous | 1 | bị động |
| `road_wheel_*` | track_frame | continuous | 1 | bị động |
| `track_left/right` | track_frame | fixed | 0 | xích là link visual; mô hình động lực chọn sau (tracked-vehicle plugin hoặc tương đương) |
| `mower_center_deck` | base_link | prismatic Z | 0–1 | nâng/hạ/lock |
| `mower_center_spindle` | deck | continuous Z | 1 | motor cắt trung tâm |
| `mower_arm_base` | base_link | revolute Z | 1 | gập |
| `mower_arm_breakaway` | arm base | revolute Z + spring | 1 passive | nhả gốc cây/cọc |
| `mower_arm_head_yaw` | arm | revolute Z | 1 | bám thân cây (nếu cần) |
| `mower_head_spindle` | head | continuous Z | 1 | motor cắt tay đòn |
| `battery_module` | base_link | fixed (khi khoá) / prismatic X khi tháo | 0–1 | tháo nhanh |
| `lidar_mast` | base_link | fixed | 0 | LiDAR/RTK/camera |
| `dock_contacts` | dock | prismatic/spring | 1 | dock là model riêng |

## 6. Kế hoạch CAD text-to-cad

**Công cụ:** `cad` CLI 0.11.30 (build123d); mỗi part là một model; assembly gọi shape các part;
tham số ở đầu model bằng `model.param`; kiểm tra bằng `cad model inspect`, `snapshot`, `interference`,
`ranges`, `dfm`; xuất STEP/STL/DXF/GLB ở bước export.

**Thứ tự:**

| Giai đoạn | Nội dung | Kiểm tra |
|---|---|---|
| **P0** ✅ | Khối bao robot; vị trí track, khung, pin, hộp điều khiển, mower, tay đòn, cột cảm biến | Bao hình, va chạm — đã chạy |
| **P1** | Cụm track chi tiết: track frame, nhông 9T, bánh căng Ø130, căng xích, bánh đỡ; giải C-02 | Vòng xích 2 160 mm khớp; ăn khớp nhông; hành trình căng; tháo xích |
| **P2** | Khung gầm, khoang pin, ray/trượt, hộp điều khiển; giải C-01 (chốt bề rộng) | Tháo pin, khe hở, khối lượng/CoG, DFM |
| **P3** | Mower trung tâm; giải C-03 (600 mm vs Ø300) | Khe lưỡi–vành–xích, chiều cao cắt, tháo deck |
| **P4** | Tay đòn sau-trái: bản lề, gập, lò xo, guard/con lăn, đầu cắt; giải C-05 | `ranges` góc gập/nhả; interference ở làm việc/gập/bảo trì; khe thân cây |
| **P5** | Cột cảm biến, bumper, dock; giải C-06 | Bao hình, va chạm, IP/tháo lắp |
| **P6** | Assembly tổng, mass properties, BOM, bản vẽ, export | Kiểm tra cuối, bàn giao ROS 2/URDF |

## 7. Kết quả CAD P0

**Model:** `cad/assemblies/p0_envelope.py::p0_envelope`
**ID:** `7811dd19-ffc0-56a0-9437-320abec53e40`
**View:** http://127.0.0.1:3245/7811dd19-ffc0-56a0-9437-320abec53e40?token=32503680000.hLSyzLu1crNN1b0PZC675GvPNvTX7DRxPkCe5CAXHMw

**Kết quả đo:**

| Chỉ số | Kết quả |
|---|---|
| Bounds | **1 150 × 770 × 950 mm** |
| Số part | 11 (9 distinct) |
| Volume khối bao | 186 439 000 mm³ |
| Khoảng sáng gầm (đặt trong P0) | 200 mm |
| Track unit | 920 × 180 × 200 mm mỗi bên |
| Cụm cắt trung tâm | 600 mm (đang xung đột) |
| Tham số | overall_length 1150; overall_width 770; overall_height 950; track_unit_length 920; track_width 180; track_height 200; centre_mower_swath 600; ground_clearance 200 |

**Interference (exact, `cad model interference`):**

| Cặp | Thể tích chồng | Kết luận |
|---|---:|---|
| `track_left_envelope` ↔ `mower_center_deck_600_CONFLICT` | 4 750 000 mm³ | **C-01** — bề rộng 0,77 m không đủ cho deck 600 mm |
| `track_right_envelope` ↔ `mower_center_deck_600_CONFLICT` | 4 750 000 mm³ | **C-01** |

Không còn cặp chồng ngoài ý muốn khác (sau khi đưa tay đòn gập lên mặt khung). Đây là **chồng khối
bao khái niệm**, chưa phải kiểm tra chi tiết; các cặp này là bằng chứng cần chốt lại bề rộng hoặc
kích thước mower trước P1/P3.

**Ảnh:** `cad/exports/p0_envelope.png`, `cad/exports/p0_envelope_top.png`.

**Cập nhật sau khi chốt C-01 → C-07:** P0 dùng đỉnh cột 950 mm làm giả định; C-06 đã chốt
LiDAR 2D ở z = 0,70 m và RTK trên cần gập (P2 dùng đỉnh RTK 800 mm). P0 giữ nguyên làm mốc
lịch sử; các mô hình P1/P2 dùng giá trị đã chốt.

### 7.1 P1 — cụm track (đã dựng)

**Model:** `cad/assemblies/track_unit.py::track_unit`
**ID:** `6ce0e000-2bc5-5503-ada0-c3fab0e6c2d9`

| Hạng mục | Kết quả đo |
|---|---|
| Bounds | **1 017 × 180 × 198,8 mm** (X −519,7…+497,0 mm; Z 0…198,8 mm) |
| Số part | 10 (track belt, track frame, sprocket, idler, 3 road wheels, 2 tensioners) |
| Khoảng cách tâm nhông–bánh căng | 840 mm |
| Nhông | 9 răng, đường kính bước 175,4 mm (mô hình dùng đĩa bước Ø175,4 − 0,3 mm khe; răng sẽ chi tiết ở P1.2) |
| Bánh căng | Ø130 mm |
| Bánh đỡ | 3 × Ø100 mm, trục Y |
| Vòng xích | chu vi pitch 2 160 mm (36 × 60 mm); mô hình gồm đáy phẳng, nhánh trên xiên, 2 vòng ôm; đã fuse thành 1 solid |
| Khe hở nội bộ | `cad model interference`: **OK — không cặp nào chồng khối** (10 part) |
| Còn thiếu / P1.2 | răng nhông và mấu dẫn hướng/dẫn động thực tế của xích; bạc/ổ bi; ốc; cơ cấu căng xích cụ thể; bản vẽ xích từ nhà cung cấp |

**Ảnh:** `cad/exports/p1_track_unit.png`.

**Ảnh hưởng C-02:** mục tiêu “cụm track ~0,99 m” khớp với vòng pitch (993 mm); vỏ xích ngoài
đo được 1 017 mm. Cụm track dài hơn mục tiêu 0,92 m cũ ~77 mm; đã chấp nhận trong C-02.

### 7.2 P2 — khung, khoang pin, mower sau, cảm biến (đã dựng)

**Model tổng hợp:** `cad/assemblies/p1p2_robot.py::p1p2_robot`
**ID:** `4c7bb141-7552-5edf-b7aa-bafc4a03bb40`

| Hạng mục | Kết quả đo |
|---|---|
| Bounds | **1 370 × 770 × 800 mm** (X −840…+530 mm; Y ±385 mm; Z 0…800 mm) |
| Số part | 37 (20 distinct) — hai track unit, chassis frame, battery, rear mower deck placeholder, sensor mast |
| Track | 2 × track unit (P1), outer width 770 mm, centre distance 590 mm; track trái/phải cách nhau 410 mm ở khe trong |
| Khung | Side rails Y ±(330…385), Z 200…240; 3 crossmember; battery tray Z 240…250; rear mower mount arms/drops; front bumper X 500…530 |
| Pin | 400 × 300 × 140 mm; X −250…+150; Y ±150; Z 250…390 (thể tích bao 16,8 L) |
| Mower sau | deck placeholder 600 × 300 × 100 mm; X −840…−540; Y ±300; Z 60…160; **nằm sau đuôi xích** (track rear −519,7) |
| Cảm biến | LiDAR tâm z = 700 mm (đỉnh 735); RTK cần gập đỉnh 800 mm |
| Interference | **OK — 0 cặp chồng khối** (37 part) → C-01 đã được xử lý |
| Khoảng sáng gầm | đáy khung Z 200 mm (yêu cầu ≥130); sàn skid chưa dựng |
| Khối lượng | **chưa đánh giá** — part đang là khối bao/khối đặc; chưa gán vật liệu, chưa cóbản vẽ chế tạo. Mục tiêu 95–105 kg cần tính lại khi có chi tiết/độ dày thực. |

**Ảnh:** `cad/exports/p1p2_robot.png`, `cad/exports/p1p2_robot_side.png`.

**C-10 — chiều dài tổng:** 1 370 mm > mục tiêu ~1 200 mm. Nguyên nhân: track ngoài 1 017 mm +
deck sau cần sâu ≥300 mm + bumper trước 30 mm + nối. Nếu giữ deck 600 mm (2 đĩa Ø300) treo sau
xích thì không thể đạt 1 200 mm. Cần chọn: (a) chấp nhận ~1 330–1 370 mm (chiều rộng vẫn 770 mm,
lọt lối 1,38 m; ảnh hưởng chiều dài quay đầu/headland); (b) giảm chiều sâu deck/xếp đĩa khác;
(c) giảm cụm track. Chưa chốt trước P3.

### 7.3 P3 — dàn cắt sau (đã dựng)

Chi tiết đầy đủ ở [mechanical/p3-rear-mower-deck.md](mechanical/p3-rear-mower-deck.md).

| Hạng mục | Kết quả |
|---|---|
| Model P3 hạ / nâng | `p3_rear_deck_lower` id `dccffccc-3873-51b9-932d-79dd2466f9d2`; `p3_rear_deck_raised` id `2ab335a4-b586-5eef-8271-79259c4b6e8f` |
| Context P1+P2 hạ / nâng | `p3_context_lower` id `ec03785e-48fb-5cc0-ba1c-80c353e71651`; `p3_context_raised` id `34acedde-afb4-5016-bbb6-d76d689fbb8f` |
| Bounds P3 hạ | 480 × 715 × 380 mm; X −840…−360; Y −339…+376; Z 0…380 |
| Bounds P3 nâng | 482,9 × 715 × 338 mm; X −842,9…−360; Z 110…448 |
| Bounds context hạ / nâng | 1 370 × 770 × 380 mm / 1 373 × 770 × 448 mm |
| Interference | P3 hạ/nâng: 0; context hạ/nâng: **0 cặp chồng** (89 part) |
| Bộ cắt | 2 đĩa Ø300 lệch cao độ 18 mm (Z 55 / 73), chồng mép 20 mm → vùng quét 580 mm; 2 motor BLDC 24 V 400–500 W trên deck; 2 đai răng 1:1; trục dao Ø20 trên housing Ø90 |
| Nâng hạ | 4 thanh song song dài 200 mm; pivot chassis X −550, Z 170/230; deck dịch (−2,86; 0; +110) mm khi nâng; deck hạ đáy 40, nâng đáy 150 |
| Actuator | 24 V, chọn 1 000 N, hành trình 120 mm; rút thực 69,7 mm; tháp có rãnh 60 × 14 mm cho floating |
| Bánh tỳ | 2 × Ø80 × 30 mm ở X −800, Y ±321; đáy 0 khi hạ, 110 khi nâng |
| Khối lượng CAD | **37,70 kg** tổng P3; nhóm deck **28,88 kg** |
| CoG nhóm deck | hạ (−674,4; 0; 151,9) mm; nâng (−677,2; 0; 261,9) mm |
| CoG toàn P3 | (−634,6; 60,6; 184,0) mm |
| Mô-men tĩnh nhóm deck | 35,2 N·m hạ / 36,1 N·m nâng; lực actuator tĩnh ~299 / 283 N |
| Xuất | STEP/STL hạ + nâng; 4 DXF flat pattern; 1 DXF section 2:1 (REF/CENTER/NOTE, không phải cut file) |

**Lưu ý P3:** khối lượng là CAD với vật liệu gán (motor/actuator là vỏ thép xấp xỉ); chưa FEA,
chưa kiểm đường trung gian, chưa kiểm rung/va đập. Vùng quét 2×Ø300 − 20 = 580 mm (deck 600 mm).
Các góc trước deck được khoét 20 × 50 mm để tránh drop gá P2 khi nâng. P3 giữ tổng dài 1 370 mm
ở trạng thái hạ; nâng dài 1 372,9 mm do deck dịch sau 2,86 mm.

### 7.4 P4 — tay đòn cắt gốc sau-trái (đã dựng)

Chi tiết ở [mechanical/p4-rear-left-arm.md](mechanical/p4-rear-left-arm.md).

| Hạng mục | Kết quả |
|---|---|
| Model P4 làm việc / lò xo nhả | `p4_arm_working` id `56f64697-e757-5f8d-a83c-35f60cc2f7a0`; `p4_arm_retracted` id `52eed0dd-756e-5ec0-a3f0-4481d4255c3b` |
| Context P1+P2+P3+trụ cây | `p4_context_working` id `e01a9cbf-8f4b-5c75-bc5a-21cac2d782ce`; `p4_context_retracted` id `35916602-379c-5416-8ebf-dbe247d9be35` |
| Bounds P4 làm việc / nhả | 377,5×360×338 mm / 396,1×340×338 mm |
| Context làm việc / nhả | 1 370×1 195×550 mm / 1 386×1 215×550 mm (có trụ cây tham chiếu) |
| Pivot / tay đòn | (−506; +350; 220) mm; tay đòn 250 mm; đầu cắt làm việc H=(−679,5; +530), nhả H=(−706; +500) |
| Guard / con lăn | Vòng 304 ngoài Ø316, trong Ø310 (r 158/155), Z 40…110; con lăn Ø24×50 đặt lệch 148 mm, mép ngoài 160 mm; lưỡi Ø300 (r 150) ngoài cùng 10 mm trong con lăn |
| Nhả | Tay đòn quay ~6,3°; đầu cắt vào 20 mm theo Y, lùi 18,6 mm theo X; khe 16 mm tới bánh tỳ P3; đã kiểm 5 mốc 0/5/10/15/20 mm, 0 va chạm |
| Lò xo | 5 vòng xoắn quanh pivot (mô hình CAD rất nhẹ, chưa phải lò xo thực) |
| Motor/đai | BLDC 24 V 400–500 W, flange 86; đai răng 1:1; pulley Ø60; đĩa Ø300 ở Z 60 |
| Interference | P4 làm việc/nhả: **0**; context P1+P2+P3+trụ cây làm việc/nhả: **0** (119 part) |
| Khối lượng CAD P4 | **19,98 kg** (datasheet-adjusted 20,845 kg); CoG làm việc (−658,0; 525,3; 163,6) mm; nhả (−675,9; 506,0; 163,6) mm |
| P3+P4 CAD | **57,68 kg**, CoG (−642,7; **+221,6**; 176,9) mm — sẽ được bù bằng pin/hộp điện phải + đối trọng 8 kg ở P5 |
| Xuất | `P4_left_arm_working.step/.stl`, `P4_left_arm_retracted.step/.stl` |

**P4 sau rà soát:** đã chuyển pivot tiêu chuẩn **Ø12** (lỗ Ø12,2), kiểm quét 5 mốc trung gian
0/5/10/15/20 mm đều 0 va chạm; giảm hành trình nhả còn 20 mm để có **16 mm** khe bùn tới bánh tỳ
P3 (khe 6 mm cũ bị loại). Chưa có cơ cấu gập vận chuyển (backlog sau P5), chưa FEA, chưa chọn
lò xo thực/ổ bi/đai.

### 7.5 P5 — dock sạc mũi trước, LiDAR/RTK, bảo vệ cảm biến & layout cân bằng

Chi tiết ở [mechanical/p5-dock-sensors.md](mechanical/p5-dock-sensors.md) và
[balance-mass-cog.md](balance-mass-cog.md).

| Hạng mục | Kết quả |
|---|---|
| Model P5 robot / dock / docked | `p5_robot` id `ded5aa87-9329-5324-bfc5-5932181d9900`; `p5_dock` id `aa34f9f4-0ac7-589b-adc0-aabc8ca05ddd`; `p5_docked` id `19d60b1c-2594-5951-816f-d72651fff043` |
| Bounds robot / dock / docked | 1 380×1 075×800 mm / 329×920×820 mm / 1 700×1 150×820 mm |
| Interference | p5_robot 141 part: **0**; p5_dock 14 part: **0**; p5_docked 155 part: **0** |
| Layout cân bằng | Pin 8S LFP 100 Ah IP67 23 kg: 520×240×220 mm, tâm (235; −240; 363); hộp điều khiển IP67 8 kg: 300×220×150, tâm (−180; −270; 328); khay phải 3,4 kg; đối trọng thép 400×25×102 **8 kg** sát mạn phải |
| Khối lượng/CoG tổng | **210,77 kg**; CoG **(−155,3; +6,8; 199,1) mm**; chia tải trái/phải 51,2%/48,8% |
| LiDAR | LiDAR 2D tâm Z=700 (đỉnh 735); guard cage dưới mặt quét, đỉnh 660; nắp mưa Z 738…744 |
| RTK | Cần gập đàn hồi tại X=−300, Y=0; ống Ø16, khớp gập Z=520, antenna Z 780…800 |
| Dock | Đế X 545…860; tường tiếp điểm X 545…565, Y ±160; pogo pin X 531…545, Y ±80, Z=260; pad robot X 530…531; mái Z 800…820; sạc IP67 X 650…830 |

**Cảnh báo khối lượng:** với khối lượng datasheet (motor 86 mm 2,9 kg/cái, pin 23 kg, actuator 1,2 kg,
hộp điều khiển 8 kg) và xích 18,5 kg/cái, tổng là **210,8 kg**, vượt mục tiêu 95–105 kg ~2 lần.
Cân bằng Y đạt +6,8 mm nhờ dịch pin/hộp điện phải + đối trọng 8 kg; nhưng phải chốt lại mục tiêu
khối lượng hoặc thay đổi xích/P3/P4/pin. Chi tiết nguồn và bảng đầy đủ ở `balance-mass-cog.md`.

### 7.6 P6 — cấu hình chốt ~140 kg, assembly/BOM/export (đã mở)

Chi tiết ở [mechanical/p6-assembly.md](mechanical/p6-assembly.md). Sau khi kiểm tra 70–80 kg
và 90 kg đều không đạt với xích 180×60×36 + pin 23 kg + thép, người dùng chốt nâng mục tiêu lên
~140 kg, giữ xích 180×60×36, pin 8S LFP 100 Ah IP67 23 kg, không nhôm, hộp in 3D ASA/PETG,
bỏ đối trọng 8 kg.

| Hạng mục | Kết quả |
|---|---|
| Model | `p6_robot` id `1dd71836-ae33-519f-b86b-38218ee273d3` (234 part); `p6_dock` id `70f10c5c-1a10-5fdb-9623-c49ff5353578` (13 part); `p6_docked` id `2fdf1fad-5be9-5ced-8a39-3c31f4a436a5` (247 part) |
| Bounds | robot 1 380×1 075×800 mm; dock 289×1 170×325 mm (roofless); docked 1 660×1 410×800 mm |
| Interference | `p6_robot` **0**; `p6_dock` **0**; `p6_docked` **0** |
| BOM/cân lại | **127,67 kg** (dưới trần 12,33): xích 37, **track light 8,946**, drive 6, **khung+weld pad 12,68**, **P3 light fixed deck + tensioner 16,88 (CAD 16,19 + motor 0,69)**, **P4 light 11,2**, pin 23, **hộp 3D 6,47**, sensor/harness 4, fasteners/threadlock 0,9, misc 0,6 |
| Layout mới | Pin X −105…415, Y −325…−85, **Z 232…452**; hộp 3D chi tiết X −450…−190, Y −325…−85, Z 232…352 + cold plate 3 mm/heatsink base 3 mm + 15 fins + 2 quạt Ø70 + nắp chắn Ø90 tới Z 402; bỏ crossmember giữa P2 + khay cũ; **khung `p6_chassis_thin` 50 part / 12,68 kg** (RHS 1,5 mm + 10 gân ngang 5×30 mm + 20 root doublers + 10 weld pad 3 mm + mount rỗng); P4 light 10,37 CAD; track light 4,47/unit |
| Cân bằng mục tiêu | CoG (−145,6; **−11,6**; **194,7**) mm; chia tải 48,04%/51,96% |
| FEA 3g khung+cradle | **Hậu-weld-pad (50 part):** 6 mm mesh, 144.313 tét; tải pin 23 kg + hộp 6,4 kg (865,242 N); peak **90,43 MPa** tại (223; −330; 232), **SF 2,764**; võng **0,243 mm**; stress check passes. Trước pad: 5,5 mm 90,68 MPa/SF 2,757 (võng 0,248); 6 mm/4,5 kg 90,89 MPa; 5 mm crash. Chưa fatigue/vibration/impact/self-weight; sơ bộ 5g ~151 MPa (SF 1,65); chưa modal. [report](../analysis/p6_chassis_3g/report.md) |
| Hộp ASA/PETG | `p6_control_box_detailed` **58 part**, 0 interference: gasket compression stops, 4 brass M4 inserts Ø4.9×10, fan drip baffle rings, POM breather hood, M16 cable gland tại (−225;−325;270), cold plate 3 mm, 15 fins, 2 quạt Ø70, nắp Ø90; ước thực **6,47 kg**. Chi tiết: [p6-control-box-details.md](mechanical/p6-control-box-details.md) |
| Địa kỹ thuật 140 kg | Áp lực **4,77 kPa**; lực kéo 480,7–686,7 N; dốc 10° cần 408,4 N, dốc 15° cần 525,3 N; phanh giữ dốc 10° 10,46 N·m/xích, 15° 15,59 N·m/xích |
| Vật liệu | P6 robot 0 leaf nhôm; P3/P4/sensor Alu được gán lại thép; hộp ASA/PETG + tản nhiệt thép riêng |
| Dock | **Bỏ toàn bộ cột + mái**; bệ tiếp điểm thấp Z 0…300; guide sát đất Z 25…70; pogo pin giữ; tủ sạc IP67 220 V bên hông phải X 600…800, Y −720…−460, Z 0…300 (dưới mặt quét LiDAR 700); dock không nhôm |
| Xuất | `P6_robot.step/.stl`, `P6_dock.step/.stl`, `P6_docked.step/.stl`; BOM `bom/p6_bom_mass_budget.csv` |

**Lưu ý P6:** P3 light (fixed deck + tensioner/idler, CAD 16,19 kg/BOM 16,88 kg), P4 light (CAD 10,37/BOM 11,2 kg) và
track unit light (4,473 kg/unit → 8,946 kg/cặp, 17 part/unit, có 12 rãnh relief + POM scraper) đã dựng chi tiết và tích hợp 0 interference.
**P3 light đã bỏ 4-bar lift/actuator tower/actuator/anti-scalp wheels** — cần xác nhận có chấp nhận
fixed deck; nếu cần lift phải làm lại P3 lift. FEA hậu-weld-pad/modal vẫn còn mở.

## 8. Dọn repo và cấu trúc mới

### 8.1 Đã thực hiện (2026-12-25)

- Tạo nhánh `legacy-robot` và tag annotated `legacy-robot` tại commit `3a703d7` (robot cũ).
- Làm việc trên `main`; xoá mô hình/robot cũ, giữ môi trường mô phỏng.
- Giữ: `sim/worlds/*` (world + model môi trường), `sim/scripts/gen_orchard_world.py`,
  `sim/docs/ORCHARD-LAYOUT.md`, `sim/docs/WORLD.md`, ảnh orchard; `scripts/sync.ps1`;
  helper WSL `scripts/build-wsl.sh`, `scripts/launch-wsl.sh`, `scripts/setup-wsl-link.sh`;
  `.gitignore`, `.gitattributes`.
- Xoá: toàn bộ `ros2_ws/` cũ (URDF/mesh/launch/script robot cũ), `design_feedback/`,
  tài liệu robot cũ, script mow/sim cũ, ảnh robot cũ, `cad/vibecad/*.FCStd` cũ.
- Cập nhật đường dẫn `sim/scripts/gen_orchard_world.py` sang `sim/worlds`.

### 8.2 Cấu trúc repo

```
Robot-Frameworks/
├─ README.md
├─ docs/
│  ├─ requirements.md
│  ├─ system-design.md
│  ├─ mechanical/
│  ├─ electrical/
│  ├─ navigation/
│  └─ decisions/
├─ cad/
│  ├─ assemblies/p0_envelope.py
│  ├─ parts/
│  ├─ checks/
│  └─ exports/
├─ sim/
│  ├─ worlds/
│  ├─ scripts/gen_orchard_world.py
│  └─ docs/
├─ scripts/ (sync.ps1 + helper WSL)
├─ bom/
├─ electrical/
├─ firmware/
└─ tests/
```

### 8.3 Lưu ý môi trường mô phỏng

World hiện có vẫn là môi trường legacy (4 m/hàng, chưa mô phỏng nền sình/mương 1,5 m). Cần cập
nhật `sim` trong bước riêng (C-07) để khớp yêu cầu mới. Không dùng world cũ để nghiệm thu robot v2.

## 9. Bước tiếp theo

1. **P3/P4/P5/P6 đã dựng**; P6 mở với mục tiêu **~140 kg**, xích 180×60×36, không nhôm, hộp in 3D
   ASA/PETG, bỏ đối trọng; dock P6 đã bỏ cột/mái, hạ bệ tiếp điểm, tủ sạc sang hông; 0 interference
   robot/dock/docked (9/151 part); BOM ngân sách 140,0 kg; CoG mục tiêu (−154,1; +5,6; 185,0) mm.
2. **Chi tiết hóa P6:** P3 1 motor kéo 2 trục (24 kg), P4 thép 12 kg (giữ Ø12/nhả 20 mm), track unit
   thép 14 kg, hộp 3D có vách/insert/gioăng/cold plate/fan thực; FEA khung P6 (đã bỏ crossmember giữa)
   và cradle treo pin 23 kg + hộp 4,5 kg mạn phải.
3. **Kiểm tra kỹ thuật trước sản xuất:** datasheet motor/gearbox/E-brake (mô-men phanh 10,5–15,6 N·m/xích),
   nhiệt driver/ESC, IP67/IP68, rung/ồn, thử tải cắt và kéo trên sình; cân lại CAD mass thực tế so với
   ngân sách 140 kg.
4. Backlog: cơ cấu gập vận chuyển P4, RTK gập động, mạch sạc dock, world mô phỏng lưới 1,5×1,5,
   mương 0,8×0,8, nền sình (C-07); BOM electrical chính thức.
