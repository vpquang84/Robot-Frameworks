# Kiểm tra cấu hình chốt trước P6 — mục tiêu ~90 kg, xích 180×60×36, không nhôm

Trạng thái: **KHÔNG ĐẠT mục tiêu 90 kg với các ràng buộc đã chốt.** Đây là báo cáo chặn
(gate) trước P6; chưa thể cập nhật CAD P6/0 interference cho layout mới vì cấu hình chưa
khả thi về khối lượng.

## 1. Ràng buộc đã chốt

- Xích cao su **180×60×36 giữ nguyên** (2 xích; mỗi xích 16,2–21,3 kg, budget 18,5 kg/cái → 37 kg).
- Mục tiêu tổng **~90 kg**; **bỏ hoàn toàn đối trọng 8 kg**.
- **Không nhôm** cho kết cấu/vỏ chính: SS400 / inox 304 tối ưu độ dày & gân.
- Hộp điều khiển **nhựa in 3D ASA/PETG**, có insert ren + gioăng, tản nhiệt riêng cho driver/ESC.
- Đặt lại pin + hộp điều khiển thấp/trong khung; CoG Y gần 0 khi không có đối trọng.
- Trước P6: cập nhật bảng khối lượng từng part, kiểm tra phanh/lực kéo 90 kg và 0 interference.

## 2. Ảnh hưởng của “không nhôm” và hộp in 3D

### 2.1 Phạt khối lượng do bỏ nhôm (CAD hiện tại)

Trong P5 robot có **32 leaf part bằng Alu_G6061_T6**, tổng **8,166 kg**:

- P3: spindle housing 2×0,870; motor pulley 2×0,110; spindle pulley 2×0,102; standoff 4×0,024.
- P4: spindle bearing housing 1,221; pulley 0,212; standoff 0,02.
- P5: front guard bar 1,400; LiDAR mast 1,009; guard base 0,415; RTK tubes/base 0,523;
  rain cap 0,311; guard posts/rails ~1,0; còn lại là standoff/pulley nhỏ.

Thay cùng hình học bằng thép (tỷ lệ 7,85/2,70 = 2,907) làm tăng **+15,58 kg** trên P5 robot.
Nếu chỉ thay các chi tiết “kết cấu/vỏ chính” và giữ pulley/standoff nhôm, mức phạt vẫn
khoảng **+14 kg**. Vì vậy “không nhôm” làm mục tiêu 90 kg khó hơn ~15 kg so với bản nhôm.

Bảng từng part đã bổ sung cột **steel_equivalent_kg**:
[bom/cad_part_masses_90kg_no_alu.csv](../bom/cad_part_masses_90kg_no_alu.csv).

### 2.2 Hộp điều khiển in 3D ASA/PETG

- Vỏ in 3D ASA/PETG + insert ren + gioăng + fastener: ước **0,8–1,2 kg** (thay vỏ nhôm rỗng ~3 kg).
- Driver/ESC + máy tính + connector: ~3,5–4,0 kg (cần thu gọn bố trí).
- Tản nhiệt riêng: cold plate + ống dẫn khí + quạt + tản nhiệt: ~0,6–1,0 kg.
- **Tổng hộp mới dự kiến 5,5–6,5 kg**, dùng 5,8 kg trong bảng; so với BOM cũ 8 kg giảm ~2,2 kg.
- Vật liệu: ASA/PETG không đạt IP67 nếu chỉ in thường; cần gioăng, insert ren, vít, keo/chống nước,
  van thở kín; nhiệt độ vận hành driver/ESC phải được dẫn ra ngoài qua cold plate + quạt/ống dẫn,
  vì nhựa in dẫn nhiệt kém (PETG ~0,2–0,3 W/m·K, ASA ~0,15–0,2 W/m·K). Không đặt driver trong
  khoang kín không có đường thoát nhiệt.

## 3. Vì sao 90 kg bất khả thi với xích 180×60×36 + pin 23 kg + P3/P4

### 3.1 Chặn cứng

- Chỉ riêng xích 180×60×36: **37,0 kg** (tối thiểu trong dải listing 32,4 kg) — đã chiếm 41% mục tiêu 90 kg.
- Pin 8S LFP 100 Ah IP67: **23,0 kg** — cộng xích = **60,0 kg**.
- Còn lại cho khung, P3, P4, motor di chuyển, hộp điều khiển, sensor, harness, tray: **30 kg**.
  P3+P4 hiện tại đã **59,2 kg**; ngay cả khi làm thép tối ưu còn 32–42 kg (chưa kể khung/drive).
- Vì vậy **90 kg không thể đạt** nếu vẫn giữ xích 180×60×36 + pin 23 kg + P3/P4.

### 3.2 Các kịch bản khối lượng (ước tính kỹ thuật)

Xem [bom/mass_90kg_feasibility.csv](../bom/mass_90kg_feasibility.csv).

| Kịch bản | Xích | Battery | P3+P4 (thép) | Khung+drive+box+sensor+harness+misc | Tổng |
|---|---:|---:|---:|---:|---:|
| **Hiện tại, bỏ nhôm, hộp in 3D** | 37,0 + 28,2 track unit | 23,0 | 42,7 + 23,6 | 30,4 + 8 + 5,8 + 8 + 3 + 2 | **≈211,7 kg** |
| **Thép tối ưu thực tế** | 37,0 + 22,0 | 23,0 | 32,0 + 18,0 | 20,0 + 7 + 5,5 + 6 + 2 + 2 | **≈174,5 kg** |
| **Cắt cực đoan (lower bound)** | 37,0 + 14,0 | 23,0 | 24,0 + 12,0 | 14,0 + 5 + 4,5 + 4 + 1,5 + 2 | **≈141,0 kg** |
| **Mục tiêu** | 37,0 | 23,0 | — | — | **90,0 kg** |

- Ngay cả lower-bound cực đoan (track unit 14 kg, P3 24 kg, P4 12 kg, khung 14 kg, hộp 4,5 kg,
  sensor 4 kg) vẫn **~141 kg**, vượt 90 kg **51 kg**.
- Nếu đổi pin 23→14 kg (T2 cũ) thì lower-bound còn ~132 kg; bỏ P4 còn ~120 kg; vẫn không thể 90 kg.
- Vì vậy **phải nới một trong các ràng buộc**: xích nhẹ hơn, bỏ P4/một đầu cắt, hoặc nâng mục tiêu
  lên ~140–175 kg. Riêng “không nhôm” không thể bù được khoảng trống này.

## 4. Layout pin + hộp điều khiển thấp/trong khung

### 4.1 Với pin 23 kg 520×240×220 mm

- Khay cũ P2: Z 240–250, X −300…200, Y ±200; crossmember giữa P2: X −30…30, Z 200–240, Y ±330.
- Pin 23 kg cao 220 mm:
  - Nếu đặt dưới khay cũ: để không chạm crossmember (đỉnh 240) phải có đáy ≤ 20 mm →
    **khoảng sáng gầm chỉ ~20 mm**, mất yêu cầu ≥130 mm và rất dễ chạm đất/bùn.
  - Nếu đặt trên khay cũ: đáy ≥250 mm → đỉnh ≥470 mm → **vẫn nhô cao như hiện tại** (Z 253–473).
  - Muốn pin 23 kg nằm thấp trong khung mà vẫn sáng gầm 130 mm phải **cắt/bo crossmember giữa và khay cũ**,
    hạ cradle mới; làm yếu khung thép và cần FEA lại. Chưa thể chốt an toàn chỉ bằng dịch chuyển.
- Kết luận: **không thể vừa giữ pack 23 kg vừa đặt thấp/trong khung với khoảng sáng gầm hiện tại**
  nếu không thiết kế lại khung/crossmember. Muốn layout thấp gọn phải giảm chiều cao pack
  (ví dụ pack ~350×230×130–170 mm, khối lượng ~12–16 kg) — đây lại là thay đổi pin (trade-off T2).

### 4.2 Hộp điều khiển in 3D

- Hộp 3D 300×220×140 mm có thể đặt trong khoang giữa nếu pin được thu gọn/đặt lệch; hộp cần
  cold plate + quạt + ống dẫn khí vào/ra, gioăng, insert ren.
- Nếu giữ pin 23 kg cao 220 mm chiếm khoang giữa, hộp 3D phải nằm trên/cạnh hoặc trên mạn phải;
  khi đó lại cao hoặc không đủ chỗ. Cần chốt kích thước pack trước.

### 4.3 Cân bằng CoG Y khi bỏ đối trọng

- Baseline P5 không đối trọng: **202,77 kg, CoG Y ≈ +21,8 mm** (pin Y −240, hộp Y −270).
- Nếu đưa pin/hộp vào khoang giữa (Y ≈ −80) mà vẫn giữ P3 38,3/P4 20,8: CoG Y ước **+50–56 mm**
  (lệch trái nặng hơn vì mất mô-men bù bên phải). **Không đạt “gần 0”.**
- Chỉ khi P3/P4 được giảm mạnh (ví dụ P3 ~14 kg, P4 ~6 kg như kịch bản 80 kg) mới có thể tự cân bằng
  CoG Y ~+6 mm với pin thấp/trong khung; nhưng khi đó tổng vẫn ~150 kg nếu giữ xích 180×60×36.
- Tóm lại: **không thể vừa giữ P4/P3 hiện tại, vừa bỏ đối trọng, vừa hạ pin/hộp vào giữa để CoG Y ≈ 0.**
  T3 (giảm mạnh P3/P4) vẫn là bắt buộc để cân bằng.

## 5. Kiểm tra phanh / lực kéo cho 90 kg (nếu giả định mass = 90 kg)

Tính tĩnh:

- Trọng lượng: 90 × 9,81 = **882,9 N**.
- Xích 180 mm × 0,8 m tiếp xúc × 2: diện tích **0,288 m²** → áp lực **3,07 kPa**
  (so với 210 kg ≈ 7,15 kPa). Tốt cho sình nếu thực sự 90 kg.
- μ sình ướt/cỏ 0,35–0,50 → lực kéo tối đa **309–441 N**.
- Lên dốc 10°: 153,3 N dốc + 70,6 N cản lăn (Crr 0,08) + 60 N lực cắt = **284 N**.
  - μ=0,35: dư 25 N (8%) — sát giới hạn; **khuyến nghị ≤8–10° trên sình ướt**.
  - μ=0,45: dư 113 N — ổn.
- Lên dốc 15°: 228,5 + 70,6 + 60 = **359 N** → μ=0,35 không đủ; μ=0,45 vừa đủ. Chỉ nên đi dốc
  15° trên nền khô/cỏ ngắn, không cắt.
- **Phanh giữ dốc:** 10° cần 153,3 N tổng → 76,7 N/xích → mô-men nhông (r 0,0877 m) ≈
  **6,72 N·m/xích**; 15° → 114,3 N/xích → **10,0 N·m/xích**. E-brake nên ≥1,5–2× →
  khoảng **10–13 N·m/xích (10°)** và **15–20 N·m/xích (15°)**; cần datasheet phanh 5GU.
- Với 2×250 W + 5GU 1/50: ~53 N·m/xích → ~604 N/xích, lớn hơn giới hạn bám; **bị giới hạn bởi bám**.
  Nếu giảm motor/gearbox để giảm kg, phải kiểm lại mô-men dốc + cắt.

**Cảnh báo:** 90 kg chỉ là giả định. Kịch bản thực tế với xích 180×60×36 + pin 23 kg + thép là
~141–175 kg; khi đó áp lực đất **4,8–6,0 kPa** và lực kéo dốc xấu hơn nhiều so với bảng 90 kg.

## 6. Trạng thái 0 interference & cổng P6

- **P5 hiện tại** (layout cũ có đối trọng 8 kg, pin/hộp cao): `p5_robot` 141 part, `p5_dock` 14 part,
  `p5_docked` 155 part — **0 cặp chồng khối** (đã kiểm ở commit `51454cb`).
- **Layout mới** (bỏ đối trọng, pin/hộp thấp trong khung, hộp in 3D, không nhôm): **chưa dựng CAD**
  vì khối lượng không đạt và gói pin 23 kg không nằm thấp trong khung mà giữ sáng gầm 130 mm.
  Vì vậy **chưa thể xác nhận 0 interference cho cấu hình mới**; không đủ điều kiện vào P6.
- Muốn mở cổng P6 cần chốt một trong các hướng:
  1. **Nâng mục tiêu khối lượng** lên ~140–175 kg (giữ xích, pin 23 kg, thép, có thể giữ P3/P4),
     hoặc
  2. **Đổi xích/track nhẹ hơn** (phá ràng buộc giữ xích 180×60×36) để tiến về 90–110 kg, hoặc
  3. **Giữ 180×60×36 nhưng bỏ P4/một đầu cắt + giảm pin còn ~12–14 kg + tối ưu thép cực đoan**
     — may ra ~105–120 kg, **vẫn không thể 90 kg**.

## 7. Kết luận

- **Không thể chốt cấu hình ~90 kg** với xích 180×60×36 + pin 23 kg + P3/P4 thép; lower-bound
  ước tính ~141 kg.
- **Không nhôm** làm tăng thêm ~15,6 kg nếu giữ hình học hiện tại; hộp in 3D chỉ bù ~2,2 kg.
- **Pin 23 kg** không thể đặt thấp/trong khung mà giữ sáng gầm 130 mm nếu không làm lại crossmember/khay.
- **Bỏ đối trọng** làm CoG Y xấu đi nếu vẫn giữ P3/P4; T3 (giảm mạnh P3/P4) vẫn cần cho cân bằng.
- Phanh/lực kéo 90 kg: khả thi trên giấy (3,07 kPa, kéo 309–441 N, phanh ~6,7 N·m/xích ở 10°),
  nhưng khối lượng thực tế không đạt 90 kg.
- **Chưa làm P6.** Cần người dùng chốt nới ràng buộc (khối lượng/xích/pin/mower) trước khi dựng CAD
  layout mới và kiểm 0 interference.
