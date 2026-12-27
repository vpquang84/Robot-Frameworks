# Robot-Frameworks — Robot cắt cỏ bánh xích v2

Repo thiết kế **robot cắt cỏ bánh xích mới** (robot-v2). Robot `claw_robot` cũ đã được lưu ở
nhánh/tag `legacy-robot`; chỉ môi trường mô phỏng được giữ lại trong `sim/`.

## Trạng thái

- **Yêu cầu:** đã chốt baseline ngày 2026-12-25 — xem [docs/requirements.md](docs/requirements.md).
- **Thiết kế hệ thống:** P0–P6 — xem [docs/system-design.md](docs/system-design.md).
- **P1–P2:** track unit 1 017 × 180 × 198,8 mm; assembly P1+P2 1 370 × 770 × 800 mm; 0 cặp chồng.
- **P3 — dàn cắt sau:** đã dựng 2 trạng thái hạ/nâng; P3 hạ **58 part, 0 cặp chồng**; context
  P1+P2 hạ/nâng **0 cặp chồng**; bounds robot hạ 1 370 × 770 × 380 mm, nâng 1 373 × 770 × 448 mm.
  Khối lượng CAD P3 **37,70 kg**; nhóm deck 28,88 kg. Chi tiết:
  [docs/mechanical/p3-rear-mower-deck.md](docs/mechanical/p3-rear-mower-deck.md).
- **C-01…C-07 đã chốt.** Còn mở: vùng quét P3 thực 580 mm (2×Ø300 − 20 mm) so với yêu cầu
  600 mm; datasheet motor/actuator/ổ bi; FEA/động lực; kiểm hành trình trung gian; C-08/C-09.
- **P4 — tay đòn cắt gốc sau-trái:** đã dựng 2 trạng thái làm việc/lò xo nhả; P4 + context
  P1+P2+P3+trụ cây: **0 cặp chồng khối**; quét trung gian 5 mốc cũng 0. Pivot Ø12, hành trình
  nhả 20 mm (khe 16 mm tới bánh tỳ P3). P4 19,98 kg CAD; P3+P4 57,68 kg CAD. Chi tiết:
  [docs/mechanical/p4-rear-left-arm.md](docs/mechanical/p4-rear-left-arm.md).
- **Cân bằng & P5:** đã chuyển pin 8S LFP 100 Ah IP67 (23 kg) sang phải/trước, hộp điều khiển
  IP67 (8 kg) sang phải, thêm đối trọng mỏng 8 kg; **tổng 210,77 kg, CoG (−155,3; +6,8; 199,1) mm**
  — vượt mục tiêu 95–105 kg ~2 lần, cần quyết định. Xem [docs/balance-mass-cog.md](docs/balance-mass-cog.md).
- **P5 — dock sạc mũi trước + LiDAR 2D/RTK/guard:** `p5_robot` 141 part, `p5_dock` 14 part,
  `p5_docked` 155 part — **0 cặp chồng khối**. LiDAR z=700, guard cage dưới mặt quét, nắp mưa;
  RTK cần gập đỉnh 800; dock có pogo pin, pad sạc, mái che, bộ sạc 220 V. Chi tiết:
  [docs/mechanical/p5-dock-sensors.md](docs/mechanical/p5-dock-sensors.md).
- **Audit khối lượng & mục tiêu 70–80 kg:** [docs/mass-audit-reduction.md](docs/mass-audit-reduction.md)
  + CSV trong `bom/`. Hiện 202,77 kg không đối trọng; **không thể 70–80 kg** nếu giữ xích
  180×60×36, pin 8S LFP 100 Ah 23 kg và P3/P4 59 kg. Cần chốt 3 trade-off: T1 xích/track nhẹ,
  T2 pin ~14 kg thấp/trong khung, T3 còn 2 BLDC + P3/P4 nhôm nhẹ. 80 kg là stretch; 70 kg
  không khả thi nếu giữ P4. CAD hiện có **3 mower BLDC**, không phải 2.
- **Kiểm tra cấu hình chốt 90 kg (xích 180×60×36, không nhôm, hộp in 3D ASA/PETG, bỏ đối trọng):**
  [docs/mass-audit-90kg.md](docs/mass-audit-90kg.md) — **KHÔNG ĐẠT**: không nhôm +15,6 kg; kịch bản
  thép tối ưu ~174,5 kg, lower-bound cực đoan ~141 kg; 90 kg chỉ khả thi nếu nới ràng buộc
  xích/pin/mower. Sau đó người dùng chốt nâng mục tiêu lên ~140 kg và mở P6 (mục dưới).
- **P6 — cấu hình chốt ~140 kg (đã mở):** [docs/mechanical/p6-assembly.md](docs/mechanical/p6-assembly.md).
  `p6_robot` 234 part / `p6_dock` 13 part (bỏ cột+mái, tủ sạc sang hông; có cáp 220 V drip loop) / `p6_docked` 247 part — **0 cặp chồng khối**; BOM/cân lại **127,67 kg**
  (bỏ đối trọng); CoG mục tiêu (−145,6; **−11,6**; 194,7) mm; chia tải 48,04/51,96%;
  áp lực đất **4,35 kPa**; lực kéo 438,4–626,2 N; phanh 9,54 N·m/xích ở 10°, 14,21 N·m/xích ở 15°.
  Khung P6 thành mỏng/gân 12,68 kg CAD (50 part, root doublers + 10 weld pad 3 mm); **FEA 3g hậu-pad
  6 mm: 90,43 MPa, SF 2,764, võng 0,243 mm** (trước pad 5,5 mm: 90,68 MPa/SF 2,757) — đạt SF ≥2 tại 3g;
  chưa fatigue/impact/self-weight/modal. **P3 light fixed deck + tensioner 16,19 kg CAD / 16,88 BOM (1 BLDC, 2 discs,
  2 belts; bỏ lift/actuator/anti-scalp); P4 light 10,37 kg CAD / 11,2 BOM; track unit light 4,473 kg/unit,
  17 part (12 rãnh relief + POM scraper), 8,946 kg/cặp — 0 interference**. Hộp ASA/PETG chi tiết 47 part,
  ước thực 6,47 kg (gasket stop, insert M4, baffle quạt/van thở, cable gland M16, cold plate 3 mm, heatsink fin, 2 quạt + nắp chắn Ø90); đã xuất
  `P6_robot.step/.stl`, `P6_dock.step/.stl`, `P6_docked.step/.stl`.

## Cấu trúc repo

| Đường dẫn | Nội dung |
|---|---|
| `docs/requirements.md` | Yêu cầu đã chốt, thông số, tiêu chí nghiệm thu, các điểm cần quyết định |
| `docs/system-design.md` | Kiến trúc, thiết kế hệ, part/link plan, CAD plan, kết quả P0 |
| `docs/mechanical/`, `docs/electrical/`, `docs/navigation/`, `docs/decisions/` | Tài liệu chi tiết theo nhóm (bổ sung dần) |
| `cad/assemblies/p0_envelope.py` | Khối bao CAD P0 (text-to-cad/build123d) |
| `cad/parts/` | Part model theo nhóm (P1–P6, bổ sung dần) |
| `cad/exports/` | Ảnh/model xuất (STEP/STL/DXF/GLB/PNG) |
| `sim/` | Môi trường mô phỏng được giữ lại: world, model môi trường, script sinh world, tài liệu |
| `scripts/` | `sync.ps1`, helper WSL (`build-wsl.sh`, `launch-wsl.sh`, `setup-wsl-link.sh`) |
| `bom/`, `electrical/`, `firmware/`, `tests/` | BOM, sơ đồ/dây, firmware, kiểm tra (bổ sung dần) |

## Công cụ

- CAD: **text-to-cad** (`cad` CLI 0.11.30, build123d). Xem [cad/README.md](cad/README.md).
- Mô phỏng (khi dựng lại ROS 2): ROS 2 Jazzy + Gazebo Harmonic, WSL2 Ubuntu 24.04 (các helper WSL
  được giữ lại; `launch-wsl.sh` sẽ cập nhật cho package mới).

## Nhánh/tag legacy

- `legacy-robot` (branch + annotated tag) trỏ tới commit `3a703d7`: toàn bộ robot cũ, URDF/mesh/
  mô phỏng cũ và tài liệu cũ vẫn xem lại được.
- `main`: robot-v2; các file robot cũ đã xoá khỏi cây làm việc nhưng còn trong lịch sử/nhánh legacy.

## Nguyên tắc

- Không kế thừa URDF/link/frame/part của robot cũ.
- Mọi kết luận hình học dựa trên số đo CAD; không suy từ ảnh.
- Thông số chưa chốt ghi rõ là TBD/giả định; không biến giả định thành yêu cầu.
- Trước khi thêm part chi tiết, xử lý các điểm C-01…C-07 trong tài liệu yêu cầu.
