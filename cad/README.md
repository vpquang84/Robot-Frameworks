# CAD — text-to-cad (build123d)

Công cụ: `cad` CLI 0.11.30. Mỗi model là một hàm Python trả về shape build123d; xem
`cad/assemblies/p0_envelope.py` làm ví dụ.

## Cấu trúc

```
cad/
  parts/        # P1–P6: part theo nhóm (chassis, track, mower, battery, dock...)
  assemblies/   # P0 envelope; sau này robot_assembly.py, dock.py
  checks/       # script kiểm tra/kích thước/va chạm (nếu cần)
  exports/      # PNG/STEP/STL/DXF xuất khi được yêu cầu
```

## Chạy P0

```powershell
cad run cad/assemblies/p0_envelope.py
cad model inspect 7811dd19-ffc0-56a0-9437-320abec53e40
cad model interference 7811dd19-ffc0-56a0-9437-320abec53e40
```

Model P0 dùng đúng các giá trị đã chốt (phủ bì 1 150 × 770 mm, track 180×60×36, track unit 920 mm,
mower trung tâm 600 mm, khối lượng mục tiêu 95–105 kg) và **cố ý** cho thấy xung đột C-01:
cụm mower 600 mm chồng vào 2 track 180 mm khi phủ bì chỉ 770 mm. `cad model interference` báo
2 cặp chồng, 4,75 L mỗi bên; không có cặp chồng ngoài ý muốn khác.

## P1 — cụm track

```powershell
$env:PYTHONPATH = "$PWD\cad\parts"
cad run cad/assemblies/track_unit.py
cad model interference 6ce0e000-2bc5-5503-ada0-c3fab0e6c2d9
```

- Kết quả: **1 017 × 180 × 198,8 mm**; 10 part; 0 cặp chồng.
- Khoảng cách tâm nhông 9 răng (Øbước 175,4 mm) – bánh căng Ø130 mm = 840 mm; vòng xích pitch
  2 160 mm (36 × 60).
- Xích mô hình gồm đáy phẳng, nhánh trên xiên, 2 vòng ôm; đã fuse thành một solid. Răng nhông,
  mấu dẫn hướng/dẫn động, ổ bi, cơ cấu căng xích chi tiết còn ở P1.2.
- Ảnh: `cad/exports/p1_track_unit.png`.

## P2 — khung, pin, mower sau, cảm biến

```powershell
$env:PYTHONPATH = "$PWD\cad\parts"
cad run cad/assemblies/p1p2_robot.py
cad model interference 4c7bb141-7552-5edf-b7aa-bafc4a03bb40
```

- Kết quả: **1 370 × 770 × 800 mm**, 37 part; **0 cặp chồng khối**.
- C-01 đã xử lý: mower deck 600 mm nằm sau đuôi xích (X −840…−540 mm; đuôi xích −519,7 mm),
  không còn chồng với track.
- Pin khối bao 400 × 300 × 140 mm (8S LFP 100 Ah); LiDAR tâm z = 700 mm; RTK cần gập đỉnh 800 mm.
- **C-10:** tổng dài thực tế 1 370 mm > mục tiêu ~1 200 mm; cần chốt trước P3.
- Ảnh: `cad/exports/p1p2_robot.png`, `cad/exports/p1p2_robot_side.png`.

## P3 — dàn cắt sau (Rear Mower Deck)

```powershell
$env:PYTHONPATH = "$PWD\cad\parts;$PWD\cad\assemblies"
cad run cad/assemblies/p3_rear_deck.py
cad model interference dccffccc-3873-51b9-932d-79dd2466f9d2   # P3 hạ
cad model interference 2ab335a4-b586-5eef-8271-79259c4b6e8f   # P3 nâng
cad model interference ec03785e-48fb-5cc0-ba1c-80c353e71651   # context hạ
cad model interference 34acedde-afb4-5016-bbb6-d76d689fbb8f   # context nâng
cad run cad/checks/p3_mass_cog.py
cad run cad/parts/p3_drawings.py
```

- P3 hạ/nâng: 58 part, **0 cặp chồng**; context P1+P2 hạ/nâng: 89 part, **0 cặp chồng**.
- Bounds P3 hạ 480×715×380 mm; nâng 482,9×715×338 mm (Z 110…448).
- Context hạ 1 370×770×380 mm; nâng 1 373×770×448 mm.
- 2 đĩa Ø300 lệch cao độ 18 mm, chồng mép 20 mm → vùng quét 580 mm; deck 600 mm.
- 4-bar thanh 200 mm, pivot chassis X −550 Z 170/230; deck dịch (−2,86; 0; +110) mm khi nâng.
- Actuator 24 V, chọn 1 000 N, hành trình 120 mm, rút thực 69,7 mm; tháp có rãnh 60×14 mm.
- Khối lượng CAD 37,70 kg (deck group 28,88 kg); CoG deck hạ (−674,4; 0; 151,9) mm; nâng
  (−677,2; 0; 261,9) mm; mô-men tĩnh ~35,2/36,1 N·m; lực actuator tĩnh ~299/283 N.
- Xuất: `P3_rear_mower_deck_lower.step/.stl`, `P3_rear_mower_deck_raised.step/.stl`,
  `P3_deck_top_plate.dxf`, `P3_adapter_plate.dxf`, `P3_deck_pivot_bracket.dxf`,
  `P3_deck_side_skirt.dxf`, `P3_mount_pin_section.dxf` (bản vẽ 2:1, không phải cut file).
- Chi tiết: `docs/mechanical/p3-rear-mower-deck.md`.

## P4 — tay đòn cắt gốc sau-trái

```powershell
$env:PYTHONPATH = "$PWD\cad\parts;$PWD\cad\assemblies"
cad run cad/assemblies/p4_left_arm.py
cad model interference 56f64697-e757-5f8d-a83c-35f60cc2f7a0   # P4 làm việc
cad model interference 52eed0dd-756e-5ec0-a3f0-4481d4255c3b   # P4 lò xo nhả
cad model interference e01a9cbf-8f4b-5c75-bc5a-21cac2d782ce   # context làm việc
cad model interference 35916602-379c-5416-8ebf-dbe247d9be35   # context nhả
cad run cad/checks/p4_mass_cog.py
```

- Pivot (−506; 350; 220) mm; tay đòn 250 mm; đầu cắt làm việc (−679,5; 530), nhả (−706; 500).
- Vòng chắn r158/155; con lăn Ø24 lệch 148 mm → mép ngoài 160 mm; lưỡi Ø300 r150 ngoài cùng 680 mm.
- Lò xo xoắn 5 vòng quanh pivot; hành trình nhả 30 mm (bị P3 anti-scalp wheel/link giới hạn).
- P4 19,96 kg; CoG làm việc (−658,2; 525,4; 163,5) mm; P3+P4 57,66 kg, Y +221,5 mm.
- Xuất: `P4_left_arm_working.step/.stl`, `P4_left_arm_retracted.step/.stl`.
- Chi tiết: `docs/mechanical/p4-rear-left-arm.md`.

### P4 cập nhật (trước P5)

- Pivot đổi sang chốt tiêu chuẩn **Ø12** (lỗ Ø12,2); tay đòn/tấm trên cập nhật.
- Hành trình lò xo nhả giảm còn **20 mm**; khe tới bánh tỳ P3 = **16 mm** (loại phương án 6 mm).
- Quét trung gian 5 mốc 0/5/10/15/20 mm: `p4_context_mid_05/_10/_15` — **0 va chạm**.

## Cân bằng tổng & P5

```powershell
python cad/checks/balance_calc.py
$env:PYTHONPATH = "$PWD\cad\parts;$PWD\cad\assemblies"
cad run cad/assemblies/p5_dock_sensors.py
cad model interference ded5aa87-9329-5324-bfc5-5932181d9900   # p5_robot
cad model interference aa34f9f4-0ac7-589b-adc0-aabc8ca05ddd   # p5_dock
cad model interference 19d60b1c-2594-5951-816f-d72651fff043   # p5_docked
```

- Tổng **210,77 kg**, CoG (−155,3; +6,8; 199,1) mm; pin 23 kg dịch phải/trước; hộp điều khiển
  8 kg phải; đối trọng phải 8 kg; khay phải 3,4 kg. Chi tiết: `docs/balance-mass-cog.md`.
- P5 robot 141 part / dock 14 part / docked 155 part: **0 cặp chồng khối**.
- LiDAR 2D z=700, guard cage dưới mặt quét, nắp mưa; RTK folding top 800; dock mũi trước có
  pogo pin, pad sạc, mái che, bộ sạc 220 V.
- Xuất: `P5_robot.step/.stl`, `P5_dock.step/.stl`, `P5_docked.step/.stl`.

## Lưu ý trước P1

- Giải C-01 (bề rộng) và C-02 (vòng xích 2 160 mm vs track unit 0,92 m) trước khi dựng track/khung.
- Giải C-03 (600 mm vs đĩa Ø300) trước khi dựng mower.
- Không dùng khối bao P0 làm bản vẽ chế tạo; P0 chỉ chốt phủ bì/vị trí khái niệm.
