# P5 — Dock sạc mũi trước, LiDAR 2D / RTK và bảo vệ cảm biến

Trạng thái: **P5 CAD đã dựng, kiểm tra với robot ở trạng thái docked: 0 cặp chồng khối**.
P5 dùng layout cân bằng mới (pin phải/trước, hộp điều khiển phải, đối trọng 8 kg); P1/P2/P3/P4
giữ nguyên hình học, chỉ P4 có cập nhật chốt Ø12 và hành trình nhả 20 mm.

## 1. Kết quả chính

| Hạng mục | Kết quả |
|---|---|
| Model robot P5 | `cad/assemblies/p5_dock_sensors.py::p5_robot` — id `ded5aa87-9329-5324-bfc5-5932181d9900` |
| Model dock | `...::p5_dock` — id `aa34f9f4-0ac7-589b-adc0-aabc8ca05ddd` |
| Model docked | `...::p5_docked` — id `19d60b1c-2594-5951-816f-d72651fff043` |
| Bounds robot P5 | **1 380 × 1 075 × 800 mm** (X −840…+540; Y −385…+690; Z 0…800) |
| Bounds dock | **329 × 920 × 820 mm** (X 531…860; Y −460…+460; Z 0…820) |
| Bounds docked | **1 700 × 1 150 × 820 mm** (X −840…+860) |
| Interference p5_robot | **OK — 0 cặp chồng khối** (141 part) |
| Interference p5_dock | **OK — 0 cặp chồng khối** (14 part) |
| Interference p5_docked | **OK — 0 cặp chồng khối** (155 part) |

Chiều rộng robot 1 075 mm là do tay đòn P4 đang ở trạng thái làm việc (đầu cắt trái tới Y +690);
track và thân vẫn trong phủ bì 770 mm. Gập vận chuyển P4 vẫn thuộc backlog sau P5.

## 2. Dock sạc mũi trước

| Part | Kích thước / vị trí |
|---|---|
| Đế dock | X 545…860, Y ±450, Z 0…25 mm; thép |
| Tường tiếp điểm | X 545…565, Y ±160, Z 25…340 mm; inox 304 |
| Pogo pin (2) | trục X, Ø20, X 531…545, Y ±80, Z 260; đầu pin chạm pad robot tại X=531 |
| Pad sạc robot (2) | X 530…531, Y −110…−50 và +50…+110, Z 250…280; gắn trên mặt trước bumper P2 |
| Máng dẫn hướng | X 565…760, Y ±(410…430), Z 25…100 mm; hai bên |
| Cột mái (4) | X 580/820, Y ±(430…450), Z 25…800 mm |
| Mái che | X 550…860, Y ±460, Z 800…820 mm; nhôm |
| Hộp sạc IP67 | X 650…830, Y −370…−70, Z 25…400 mm; nhôm |
| Đầu vào 220 V | X 830…850, Y −330…−230, Z 220…300 mm; gắn cạnh hộp sạc |
| IR/LED beacon | X 545…565, Y ±40, Z 340…375 mm |

- Robot tiến mũi vào dock; bumper trước X=530 chạm vùng tiếp điểm X=531; base dock bắt đầu X=545,
  cách bumper 15 mm; pogo pin bắc qua khe 531…545.
- Mái dock Z 800…820; robot cao nhất 800 mm tại cần RTK (X=−300, phía sau), nên mái không va.
- LiDAR/guard phía trước robot cao tối đa 744 mm, X≤540; dock bắt đầu X=545 (trừ pins X 531…545
  ở Z 260) — không va.
- Dock rộng 920 mm (Y ±460); robot track rộng 770 mm; P4 working trái rộng tới Y +690 nhưng nằm
  sau (X < −460), không vào vùng dock.
- Dock dùng nguồn 220 V đầu lối, có mái che; bộ sạc 8S LFP CC/CV phải được chọn theo datasheet
  pin (chưa chốt công suất sạc).

## 3. LiDAR 2D, RTK và bảo vệ cảm biến

### LiDAR 2D

- Tâm LiDAR **Z = 700 mm** (dưới tán 850 mm), hộp 90×90×70 mm → Z 665…735, X 435…525, Y ±45.
- Cột LiDAR 30×30 mm từ Z 250…665, đặt trên đế guard X 420…500, Y ±96, Z 240…250 (bắt lên
  crossmember trước P2/X 460…500, Z 200…240).
- **Guard cage** phía dưới mặt quét: 4 cột 12×12 tại (X 425/493, Y ±90), Z 250…648; khung trên
  Z 648…660; thanh chắn trước X 500…508, Y ±90, Z 300…660; thanh ngang trước chia đôi để chừa
  khe cho cột LiDAR.
- **Mặt quét Z=700 nằm trên toàn bộ guard cage (đỉnh 660)** → không bị che; nắp mưa Z 738…744
  (X 420…540, Y ±80) nằm trên LiDAR (đỉnh 735), che mưa trực tiếp mà không cắt mặt quét ngang.
- P5 dùng nhôm cho guard/cột để giảm khối lượng; cần kiểm độ cứng/rung khi chạy.

### RTK

- Cần gập đàn hồi ở **X = −300, Y = 0**; đế X −330…−270, Y ±50, Z 250…260; ống dưới Ø16
  Z 260…520; khớp gập trục Y tại Z 520; ống trên Ø16 Z 520…780; antenna 60×60×20, Z 780…800.
- Cần đang ở trạng thái **dựng đứng**; khớp gập chưa được mô hình hoá động (chưa có góc gập).
- RTK top 800 mm; nằm sau P5 sensor, không va dock roof (X 550…860) hay P3/P4.

### Pad sạc và giao diện dock

- Hai pad đồng ở mặt trước bumper (X=530…531), Y ±(50…110), Z 250…280; pogo pin dock chạm tại
  X=531; không chồng thể tích.
- Cần bổ sung: điện trở tiếp xúc, dòng sạc, nhiệt, chống nước IP, pad spring travel, dẫn hướng
  cuối, cảm biến dock, interlock sạc.

## 4. Layout cân bằng đã đưa vào P5

| Khối | Vị trí P5 | Ghi chú |
|---|---|---|
| Pin 8S LFP 100 Ah IP67 | 520×240×220; X −25…495; Y −360…−120; Z 253…473 | 23 kg; dịch phải/trước |
| Hộp điều khiển IP67 | 300×220×150; X −330…−30; Y −380…−160; Z 253…403 | 8 kg; phải/phía sau |
| Khay pin phải | X −50…500; Y −385…−120; Z 250…253; thép 3 mm | 3,4 kg; nằm trên khay cũ P2 |
| Đối trọng phải | X −25…375; Y −385…−360; Z 253…355; thép 400×25×102 | 8 kg; dải mỏng sát mạn phải |
| P5 sensor/guard | 6 kg ước tính | LiDAR/RTK/guard |

- Tổng khối lượng/CoG: xem [balance-mass-cog.md](../balance-mass-cog.md): **210,77 kg**;
  CoG **(−155,3; +6,8; 199,1) mm**; chia tải trái/phải 51,2%/48,8%.
- **Khối lượng vượt mục tiêu 95–105 kg khoảng 2 lần**; cần quyết định lại mục tiêu hoặc giảm
  xích/P3/P4/pin. P5 không làm tăng thêm khối lượng đáng kể ngoài sensor/guard 6 kg.

## 5. Kiểm tra va chạm và giới hạn

- `cad model interference` p5_robot: 0; p5_dock: 0; p5_docked: 0.
- Đã kiểm robot ở trạng thái P4 làm việc; chưa kiểm P4 lò xo nhả trong P5 (P4 nhả đã kiểm riêng
  với P1/P2/P3, không liên quan dock/sensor).
- Chưa kiểm P5 với P4 gập vận chuyển (backlog).
- Dock/pogo chỉ là hình học; chưa thiết kế mạch sạc, dòng sạc, cách điện, tiếp địa, chống sét,
  thoát nước, bù nhiệt, IP thực tế.
- Guard LiDAR dùng khối đặc/nhôm dày trong CAD; cần làm mỏng/kết cấu lại, kiểm che khuất quét
  (đặc biệt thanh chắn trước X 500…508, Z 300…660) và rung.
- Chưa mô hình hoá bề mặt kính/window LiDAR, camera, siêu âm; chưa có optics.
- RTK folding chỉ dựng thẳng; chưa có lò xo/khớp gập động.
- P5 giữ nguyên P3/P4 cũ; các kiểm tra P3/P4 vẫn áp dụng.

## 6. File xuất

| File | Nội dung |
|---|---|
| `cad/exports/P5_robot.step` / `.stl` | Robot P5 đầy đủ (P1+P2+P3+P4 + layout cân bằng + sensor/guard) |
| `cad/exports/P5_dock.step` / `.stl` | Dock sạc mũi trước |
| `cad/exports/P5_docked.step` / `.stl` | Robot P5 + dock ở trạng thái docked |

Ảnh: `cad/exports/p5_robot.png`, `p5_robot_top.png`, `p5_dock.png`, `p5_docked.png`,
`p5_docked_top.png`.
