# DRAFT branch `draft/modular-battery-cog` — P6 modular battery tray & CoG trim

**Baseline CAD:** `eb1f63d`; **hồ sơ:** `f785ed7` / hiện tại chỉ tài liệu; **không sửa CAD/STEP/STL gốc**.
**Trạng thái:** `DRAFT_BRANCH`; mọi kích thước/khối lượng mới là **`PROVISIONAL_DFM`**; giữ pin/khóa/nhiệt
là **`PENDING_TEST`**; chưa có chứng nhận khóa/pin → **`UNVERIFIED_CERT`**. Gate sản xuất **CLOSED**;
lô mẫu 001 **HOLD**. Không thay đổi 2 điểm DFM hay khe scraper baseline 0,5 mm.

## 1. Khay pin mô-đun & chống rung (draft, chưa có CAD)

Baseline battery: **X −105…+415, Y −325…−85, Z 232…452** (520×240×220 mm), 23 kg, 8S LFP 100 Ah IP67;
tâm baseline xấp xỉ **(155; −205; 342)** mm. Baseline đỡ pin bằng 6 gân/cradle bên phải, gồm 6 weld pad
`battery_rib_weld_pad_1…6__WELD_FAT80_fillet3mm` tại X −80,20,120,220,320,410; Y −330…−327; Z 202…232.

| Mã | Hạng mục | Vị trí / kết cấu | Vật liệu | KL ước tính | Nhãn |
|---|---|---|---:|---:|---|
| B1 | Base tray | đáy 1,5 mm, X −108…+418, Y −326…−84, Z 232…233,5; khoét lỗ thoát nước/thông hơi ~20–25% diện tích, không che weld pad | SS304 1,5 mm, gập mép 8 mm | 1,35 kg | `PROVISIONAL_DFM` |
| B2 | Side/Y stops | 4–6 chặn POM/PA6-GF (hoặc SS304 bọc EPDM), chặn X/Y; khe tháo pin 5–8 mm; không dùng threadlock trên POM | POM/PA6-GF + EPDM | 0,18 kg | `PROVISIONAL_DFM` |
| B3 | Vibration pads | 4–6 đệm EPDM 40×40×8 mm (Shore A 40–60), nén 10–20%; đặt trên đỉnh gân/cradle, cách weld pad ≥8 mm | EPDM | 0,06 kg | `PROVISIONAL_DFM`; tần số `PENDING_TEST` |
| B4 | Quick-release latches + secondary lock | 2 khóa over-center SS304 có khóa phụ R-clip/lanyard; chịu tải kéo/thả pin; không tự mở khi rung | SS304 + A2 pin/lanyard | 0,38 kg | `PROVISIONAL_DFM`; tải `PENDING_TEST` |
| B5 | Cable guide + connector restraint | máng/chặn cáp 24 V/sensor gần đầu pin, uốn ≥4×OD; tách khỏi 220 V dock và heatsink hộp | PA6-GF/POM + kẹp SS304 | 0,10 kg | `PROVISIONAL_DFM` |
| B6 | Fasteners/retention | vít M5/M6 A2, washer, rivet-nut vào cradle; threadlock **chỉ trên ren kim loại** | A2-70/SS304 | 0,28 kg | `PROVISIONAL_DFM` |
| B7 | Stiffeners / brackets | 2 thanh chống uốn mỏng SS304 2 mm hoặc liên kết vào cradle baseline; kiểm tra không đè weld pad | SS304 | 0,15 kg | `PROVISIONAL_DFM` |
| **Tổng khay** |  |  |  | **2,50 kg** | **PROVISIONAL_DFM** |

### Chức năng & lắp đặt

- Pin đặt lên B3 EPDM trên đỉnh gân/cradle (không tỳ trực tiếp lên weld pad); B1 base chỉ đỡ/ràng buộc, có
  lỗ thoát nước và khe thoát nhiệt; không bọc kín pin. B2 chặn trượt X/Y; B4 khóa trên xuống Z + khóa phụ.
- **Tháo/lắp nhanh an toàn:** mở 2 latch → rút thẳng pin lên trên; latch có khóa phụ R-clip; sau khi siết phải
  kiểm kéo/tay không tự mở. Không tháo pin khi đang cấp điện; quy trình LOTO/ngắt DC trước tháo.
- **Thông gió/nhiệt:** giữ lỗ thoát khí pin IP67; base có khe hở; không che lỗ thở; nhiệt pin và nhiệt hộp
  tách biệt; đặt nhiệt kế thử ở tải liên tục. Khoảng cách tới hộp/heatsink/fan ≥30 mm cho cáp (hộp nằm
  X −450…−190; pin X −105…+415; khe X 85 mm, không có tiếp xúc).
- **Cáp:** đi gần **rear crossmember/left side rail** (như branch sensor) hoặc máng B5; không qua fan/heatsink
  hộp, không đi vào khe 220 V dock; đầu nối M12/IP67; strain relief; bend ≥4×OD. Không dùng Loctite trên POM.
- **Tải giữ dự kiến `PROVISIONAL_DFM`:** pin 23 kg → 225,6 N; đề xuất kiểm kéo/thả 4g theo trục X/Y/Z
  (~900 N) và thử rung; latch/base phải có proof test; **chưa có kết quả → `PENDING_TEST`**. Không dùng
  tính toán này như chứng nhận giữ tải.

## 2. Kịch bản cân chỉnh CoG

Baseline: **M₀ = 127,67 kg**, **CoG y₀ = −11,6 mm**, x₀ = −145,6, z₀ = 194,7 mm; split **48,04% trái / 51,96% phải**
(gauge 590 mm; `left% = 50 + y/590×100`). Trần **140 kg**, phần dư **12,33 kg**.
Trong kịch bản dưới đây, khay B1–B7 **+2,50 kg** đặt tại tâm **(155; −205; 240)** mm; mọi số là
**`PROVISIONAL_DFM`** và phải cân lại khi có CAD/mẫu.

Công thức xấp xỉ (bỏ qua thay đổi nhỏ z/x):

`y_new = (M₀·y₀ + Σmᵢ·yᵢ) / (M₀ + Σmᵢ)`

Để trả về y=−11,6 mm: thêm khối lượng bù `m_trim` tại vị trí `y_trim`, hoặc dịch pin/khay trong khay.

| Kịch bản | Tổng M (kg) | CoG y chưa bù | Split trái/phải | Bù đề xuất (vị trí) | Kết quả / ghi chú |
|---|---:|---:|---|---|---|
| Baseline (không khay, không trim) | 127,67 | −11,6 mm | 48,04 / 51,96 | — | Đối chiếu chuẩn |
| Chỉ thêm khay 2,5 kg tại y=−205 | 130,17 | **−15,31 mm** | 47,40 / 52,60 | **+1,55 kg tại y=+300** (trái, ví dụ junction/E-stop/trim thật) → y=−11,6 | Tổng 131,72 kg; còn 8,28 kg dư; không dùng đối trọng chì; mass bù phải là hạng mục thật hoặc được duyệt |
| Pin **20 kg** (thay 23) + khay 2,5 kg | 127,17 | −10,84 mm | 48,16 / 51,84 | **+0,34 kg tại y=−300** (phải) → y=−11,6 | Không thể dịch pin phải quá ~5 mm do cradle Y −330…−80; cần trim phải hoặc chấp nhận split 48,16/51,84 |
| Pin **25 kg** (thêm 2) + khay 2,5 kg | 132,17 | −18,18 mm | 46,92 / 53,08 | **+2,79 kg tại y=+300** (trái) → y=−11,6 | Tổng 134,96 kg; còn 5,04 kg dư; kiểm latch/tải pin 25 kg |
| Thêm cảm biến **+2 kg tại y=+100** + khay | 132,17 | −13,57 mm | 47,70 / 52,30 | **+0,90 kg tại y=−300** (phải) → y=−11,6 | Sensor lệch trái làm giảm right-heavy; bù phải; kiểm tra vị trí trim |
| Thêm cảm biến **+4 kg tại y=+100** + khay | 134,17 | −11,88 mm | 47,99 / 52,01 | **+0,13 kg tại y=−300** → gần −11,6 | Gần đúng; còn 5,83 kg dư; nếu 4 kg là tái phân bổ P5 thì không cộng thêm 4 kg |
| Thêm cảm biến **+2 kg tại y=−100** + khay | 132,17 | −16,60 mm | 47,19 / 52,81 | **+2,12 kg tại y=+300** (trái) → y=−11,6 | Sensor lệch phải làm nặng right hơn; bù trái |

### Cách chỉnh trong biên độ 12,33 kg

- **Không dịch pin/khay ra ngoài cradle**: pin rộng 240 mm, cradle/rib Y −330…−80 → tâm pin chỉ dịch an toàn
  khoảng **±5 mm** (từ −205). Dịch xa hơn sẽ đè lên side rail phải (Y −330…−385, Z 200…240) hoặc vượt đỡ.
  Vì vậy các kịch bản trên dùng **trim thật ở phía trái/phải** (junction box, E-stop/harness, đệm cản thực)
  thay vì trượt pin quá giới hạn; nếu muốn dịch pin ±10…20 mm phải làm **tray cantilever/bracket mới** và
  kiểm va chạm với side rail/weld pad trước.
- Nếu thêm **4 kg cảm biến** là tái phân bổ dòng P5 4,0 kg baseline thì **không cộng 4 kg** vào tổng; khi đó
  chỉ còn khay 2,5 kg + trim 1,55 kg = **4,05 kg**, tổng 131,72 kg, còn **8,28 kg** dư. Nếu 4 kg là phụ kiện
  mới hoàn toàn, cộng thêm 4 kg → 135,72 kg (vẫn ≤140) nhưng phải cân/duyệt lại.
- Mọi vị trí trim phải là khối lượng **thực, có mục đích** (không thêm đối trọng chì tùy tiện); khối lượng
  trim phải được đưa vào BOM và kiểm va chạm. Các con số trên là `PROVISIONAL_DFM`, chưa phải as-built.

## 3. Ràng buộc fastener/vật liệu

- Fasteners/threadlock và misc seals/inserts/consumables **tách riêng** trong BOM; allowance hiện tại lần lượt
  **0,9 kg** và **0,6 kg** (`bom/p6_bom_mass_budget.csv`, `bom/p6_fasteners_threadlock.csv`).
- **CẤM Loctite 243/threadlock trên ren hoặc chi tiết POM/PA6-GF**; B2 chặn/kẹp POM, B5 máng dùng nyloc,
  bu lông, clip hoặc ren kim loại. Loctite chỉ trên ren kim loại (vít/eye/rivet-nut A2/SS304).
- Pin 23 kg IP67; không khoan/thủng vỏ pin; không chèn vật kim loại giữa pin và base; EPDM/PA6-GF tiếp xúc
  cạnh pin; kiểm tương thích vật liệu.
- Tất cả tham số khối lượng/CoG/latch/đệm là **`PROVISIONAL_DFM`**; độ bền giữ pin, dao động, nhiệt là
  **`PENDING_TEST`**; chưa có chứng nhận → **`UNVERIFIED_CERT`**.

## 4. Checklist interference/clearance với `battery_rib_weld_pad_1…6`

Pad baseline: label `battery_rib_weld_pad_i__WELD_FAT80_fillet3mm`, X center = **−80, +20, +120, +220, +320, +410**;
Y −330…−327; Z 202…232; rộng X ±6 mm. Không được đặt tải/ma sát lên weld pad hoặc chân hàn; pad EPDM/stop
phải cách mép weld pad ≥8 mm.

| Pad | X center (mm) | X vùng cần tránh (mm) | Kiểm tra với khay/đệm/stop | Yêu cầu |
|---:|---:|---|---|---|
| 1 | −80 | −86…−74 | B1 base/B3 pad/B2 stop | không chồng; ≥8 mm từ weld pad/chân hàn; tải đặt trên đỉnh gân Y −320…−90 |
| 2 | +20 | +14…+26 | như trên | như trên |
| 3 | +120 | +114…+126 | như trên | như trên |
| 4 | +220 | +214…+226 | như trên | như trên |
| 5 | +320 | +314…+326 | như trên | như trên |
| 6 | +410 | +404…+416 | B1 base cạnh sau +418, latch/stop | ≥8 mm; kiểm mép sau pin/khay không đè pad; cable guide B5 không chạm |

Kiểm thêm:

- Pin baseline X −105…+415, Y −325…−85, Z 232…452; khay B1 X −108…+418, Y −326…−84, Z 232…233,5; khe pin/khay
  và cradle; không chồng với box X −450…−190 (khe X 82 mm), P3 deck X −840…−540, P4, track/rail side phải
  Y −330…−385, Z 200…240 (đặc biệt nếu trượt tray/pin sang phải >5 mm).
- B4 latch tay vận hành không vướng E-stop/lift hook branch sensor nếu kết hợp; B5 cáp không chạy qua fan/heat
  sink hộp (Z 354…402) hoặc vùng 220 V dock (X 820…890,Y −610,Z140).
- B1 lỗ thoát nước không bị EPDM/đệm bít; nước không đọng dưới pin; kiểm với branch underbody.
- Khi pin thay đổi khối lượng/kích thước (20/25 kg): kiểm lại 6 pad, latch, đệm, khe X 82 mm và không vượt
  bounds/chiều cao 800 mm. Chưa có CAD branch → **0 interference trên baseline không chứng minh cho branch**.

## 5. Điều kiện nghiệm thu trước khi đưa vào Lô mẫu 001

1. Tạo CAD branch riêng (không ghi đè `eb1f63d`), kiểm interference với battery_rib_weld_pad_1…6, cradle,
   box, track/rail, P3/P4, sensor/E-stop nếu kết hợp; 0 interference mới đạt.
2. Xác nhận khối lượng/CoG thực tế của khay, đệm, latch, trim; cập nhật BOM fastener/misc tách riêng; tổng
   ≤140 kg. Chưa có as-built → giữ `PROVISIONAL_DFM`.
3. Thử giữ pin: kéo/thả 4g theo X/Y/Z, rung, mở latch có khóa phụ; không nới/tuột/nứt; ghi biên bản.
4. Thử nhiệt pin/hộp, khe thoát khí, nước đọng; không che van thở pin; cáp không quá nhiệt/cọ.
5. DFM xưởng duyệt bản vẽ khay/gập mép; xác nhận **không threadlock trên POM/PA6-GF**, không sửa 2 điểm DFM
   (neck 0,203 mm, K-factor guard ring), không đổi khe scraper CAD 0,5 mm.
6. Chỉ khi có đủ biên bản trên mới xét đưa vào Lô mẫu 001; **gate sản xuất vẫn CLOSED cho đến khi đủ điều kiện
   toàn hệ thống** (4 CSV a–d, FAT-class mối hàn, DFM xưởng). Hiện branch không được đưa vào baseline.
