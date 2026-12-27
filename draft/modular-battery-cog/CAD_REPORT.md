# DRAFT battery tray B1–B7 — CAD / interference / CoG report

**Branch:** `draft/modular-battery-cog` — **không ghi đè P6_robot/STEP/STL gốc `eb1f63d`**.
**Nhãn:** `DRAFT_BRANCH` / `PROVISIONAL_DFM` — mọi kích thước/khối lượng dưới đây là thiết kế draft,
chưa có mẫu đo, chưa phải as-built. Gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**; không thay đổi 2 điểm DFM
(neck 0,203 mm; K-factor guard ring), khe scraper baseline 0,5 mm, hay bất kỳ file CAD/STEP/STL gốc.

## 1. File CAD draft & model ID

- Script: `draft/modular-battery-cog/cad/battery_tray_draft.py`
- `battery_tray_draft` ID **`d6b91a10-b7e4-574d-967c-beb5e6638e15`** — chỉ khay B1–B7: **38 part**, bounds 552×277×38 mm, **2,485 kg**.
- `battery_tray_assembly_draft` ID **`6822a278-15ea-5ee2-af4b-63ceb5260367`** — khay + pin 23 kg reference + `p6_chassis_thin` reference: 89 part, 0 interference.
- `p6_robot_with_battery_tray_draft` ID **`224b95cc-d3ec-557c-a355-1d143d6cec15`** — bản draft riêng toàn P6 (thay battery reference bằng battery nâng + khay; các part P6 khác giữ nguyên): **272 part**, bounds 1.382×1.075×800 mm, **0 interference**.
- Export draft (chỉ trong thư mục draft): `draft/modular-battery-cog/exports/battery_tray_draft.step/.stl`, `p6_robot_with_battery_tray_draft.step/.stl`.
- **Không có file nào trong `cad/` hoặc `cad/exports/` gốc bị sửa.**

## 2. Hình học & khối lượng (PROVISIONAL_DFM)

Thiết kế thực tế dùng **đệm EPDM 10 mm** trên đỉnh 6 gân (Z232→242), rồi base B1 1,5 mm (Z242→243.5),
pin 23 kg đặt trên base → pin **Z 243.5…463.5** (nâng 11,5 mm so với baseline), tâm pin X=155, **Y=−205**.
Hướng này giữ toàn bộ đáy base **≥8 mm trên đỉnh weld pad (Z232)** và chỉ truyền tải xuống gân qua đệm trong dải Y −230…−180.

| Mã | Part | Vật liệu | Vị trí / kích thước chính (mm) | KL CAD (kg) | Nhãn |
|---|---|---|---|---:|---|
| B1 | Base tray | SS304 1,5 mm | X −120…430, Y −340…−70, Z 242…243.5; có 8 lỗ thoát 36×6; cắt góc X418…430/Y −112…−70 để tránh `sensor_guard_base` P5 | 1,415 (xấp xỉ) | `PROVISIONAL_DFM` |
| B3 | EPDM pads ×6 | EPDM | 10×50×10; X tâm −80,20,120,220,320,410; Y −230…−180; Z 232…242 — trên đỉnh gân, trong dải Y −320…−90 | 0,036 | `PROVISIONAL_DFM` |
| B2 | Stops ×6 | POM | X-end: X −120…−105 & 415…430, Y −300…−120; Y-side ×4: Y −340…−325 & −85…−70, X −75…−35 & 345…385; Z 243.5…270 | 0,291 | `PROVISIONAL_DFM` |
| B4 | Over-centre latch bodies ×2 (simplified) | SS304 + mild steel | Y −339…−326, X 15…65 & 275…325, Z 243.5…260; outside battery; actual strap/hook là DFM detail | 0,115 (xấp xỉ) | `PROVISIONAL_DFM` |
| B5 | Cable guide | PA6 | X 390…415, Y −85…−70, Z 243.5…253.5 | 0,006 | `PROVISIONAL_DFM` |
| B6 | M6 bolt head/washer ×8 (representative) | SS304 | 8 vị trí trên margin base; không vào footprint pin | 0,080 (xấp xỉ) | `PROVISIONAL_DFM` |
| B7 | Stiffener bars ×2 | SS304 | X −120…430, Y −306…−289 & −123…−106, Z 240…242; under base, không chạm gân/weld pad | 0,293 (xấp xỉ) | `PROVISIONAL_DFM` |
| **Tổng** |  |  |  | **2,485 kg** | CAD thực của draft; mục tiêu 2,50 kg |

Ghi chú: B4 latch trong CAD draft là **hình học đại diện** (body/lever/hook) để kiểm tra chỗ ở, chưa phải
cơ cấu over-centre hoàn chỉnh; cơ cấu latch/strap thật phải được chi tiết hóa + proof test trước khi dùng.

## 3. Kiểm tra interference / clearance

### Kết quả CAD

- `battery_tray_draft` (38 part): **0 interference** (không có hai part dùng chung thể tích).
- `battery_tray_assembly_draft` (khay + pin reference + `p6_chassis_thin`): **0 interference**.
- `p6_robot_with_battery_tray_draft` (272 part toàn P6 draft): **0 interference**.

### Clearance quanh 6 weld pad `battery_rib_weld_pad_1..6`

Weld pad baseline: X tâm **−80, +20, +120, +220, +320, +410**, rộng X ±6 mm, Y **−330…−327**, Z **202…232**.

| Vùng khay | Quan hệ với weld pad | Clearance tối thiểu |
|---|---|---:|
| B1 base (Z 242…243.5) | Nằm trên toàn bộ weld pad theo X/Y; không chạm | **10,0 mm theo Z** (242−232) |
| B7 stiffener (Z 240…242) | Không nằm trên weld pad; Y gần nhất −306/−327 hoặc −106/−327 | **8,0 mm theo Z** (240−232) + ≥**21 mm** theo Y; không chạm |
| B2/B4 (đáy Z 243.5) | Ở ngoài/Mép pin; không chạm pad | **11,5 mm theo Z** |
| B3 EPDM pads | Y −230…−180, cách xa weld pad Y −330…−327 | **≥97 mm theo Y**; không chạm |
| B5/B6 | Trên base top hoặc margin; không vào pad | ≥11,5 mm |

→ **Mọi part khay cách weld pad ≥8 mm** (vertical tối thiểu 8,0 mm tại B7; base 10,0 mm); **không đè/chà/nạp lực
vào weld pad hay chân hàn**. Kết quả 0 interference toàn P6 draft xác nhận không có chồng thể tích.

### Load path / van thở / LOTO

- **Tải pin** đi qua B1 base → **B3 EPDM pads (6 điểm)** → **đỉnh 6 gân** ở Y **−230…−180** (nằm trong dải yêu cầu
  **−320…−90**), X tâm −80…410. B7 bars ở Z 240…242 không chạm đỉnh gân (cách 8 mm); B1 bottom Z242 không
  chạm gân ngoài vùng pads.
- **Không đè chân hàn:** đệm/pads không nằm trên weld pad (Y −330…−327); base nằm trên với clearance 10 mm.
- **Van thở pin:** tray không bọc mặt trên/hai bên; base có 8 lỗ thoát; pin reference block không có hình học van
  thở nên **vị trí/che van thở chưa thể xác nhận chỉ bằng CAD** → **`PENDING_TEST`**: kiểm van thở thực tế của
  pin 8S LFP 100Ah, xác nhận không bị base/pads/đệm che; nếu van ở đáy, cần relocate/raise.
- **LOTO/latch:** 2 latch đặt tại Y −339…−326, X 15…65 & 275…325, **ngoài pin**, trên mặt phải; không bị box
  (X −450…−190) hay P3/P4 che; nhưng thao tác tay từ bên phải cần kiểm khoảng hở với side rail/track và với
  track_unit_light (Z 200…240, Y −385…−330). B5 guide ở X390…415/Y −85…−70 không che latch. **LOTO/latch thực tế
  phải thử tay + khóa phụ** → `PENDING_TEST`.
- **P5 sensor guard:** đã cắt góc B1 X418…430/Y −112…−70 để tránh `sensor_guard_base` X420…500/Y −96…96/Z240…250;
  B5 dời vào X390…415/Y −85…−70; kiểm 0 interference đã đạt. Cần xác nhận khe hở thao tác/lắp cảm biến thực tế.
- **Battery reference** Z 243.5…463.5, top 463.5 < 800 mm; không vượt bounds; box/heatsink Z≤402 không bị pin che;
  cần kiểm khe cáp/đầu nối thực tế.

## 4. CoG mới — đối chiếu baseline

Baseline P6 (`eb1f63d`): **127,67 kg**, CoG **(−145,6; −11,6; 194,7) mm**, split **48,04% trái / 51,96% phải**.
Thay pin reference 23 kg từ z tâm 342 → 353.5 (+11,5 mm; cùng x=155, y=−205) và thêm khay **2,485 kg**,
CoG khay từ CAD **(154,46; −209,91; 244,35) mm**:

| Hạng mục | Giá trị | Nhãn |
|---|---:|---|
| Tổng khối lượng draft P6 | **130,155 kg** (127,67 + 2,485) | `PROVISIONAL_DFM` |
| CoG mới (tính từ baseline + pin nâng + khay) | **(−139,87; −15,39; 197,68) mm** | `PROVISIONAL_DFM` |
| Split trái/phải mới (gauge 590) | **47,39% / 52,61%** | `PROVISIONAL_DFM` |
| So baseline | Δy = **−3,79 mm** (lệch phải thêm); split lệch **−0,65 điểm %** bên trái | `PROVISIONAL_DFM` |

→ Khay 2,485 kg đặt lệch phải (y≈−210) làm CoG chuyển sang phải; nếu muốn giữ đúng 48,04/51,96 cần **trim trái
khoảng 1,55 kg tại y≈+300** (xem `DESIGN.md §2`) hoặc bố trí lại khối lượng; **chưa thêm trim vào CAD draft này**.
Tổng 130,155 kg vẫn ≤140 kg, còn **9,845 kg** dư.

## 5. Kết luận & giới hạn

- Draft CAD B1–B7 đã dựng riêng; **0 interference** với tray, chassis/battery reference và toàn P6 draft 272 part.
- Weld-pad clearance ≥8 mm; tải đặt trên đỉnh gân Y −230…−180 (trong −320…−90); **không đè weld pad**.
- CoG mới **(−139,87; −15,39; 197,68) mm**, split **47,39/52,61%**; cần trim trái ~1,55 kg để về baseline split.
- Tất cả là **`PROVISIONAL_DFM`**; chưa có vật liệu/mẫu thử, latch/strap thật chưa chi tiết, van thở pin/LOTO
  thực tế chưa xác nhận, không có test rung/kéo/tải; **không đóng gate, không đưa vào Lô mẫu 001**, baseline
  `eb1f63d` và gate **CLOSED/HOLD** giữ nguyên.
