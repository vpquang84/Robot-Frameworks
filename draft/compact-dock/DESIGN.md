# DRAFT `compact-dock` — Compact Contact Dock for P6

**Baseline CAD gốc:** `eb1f63d` (không sửa). **Draft nền để kiểm tra docked:**
`p6_robot_full_3drafts` (364 part, 0 interference, từ `47b2821`). **Trạng thái:**
`DRAFT_BRANCH` — **Lô mẫu 001 HOLD; Gate sản xuất CLOSED**; không sửa 2 điểm DFM
(`ARC #30` neck 0,203 mm; guard-ring K-factor) hay khe scraper baseline 0,5 mm.

Geometry mới: **`PROVISIONAL_DFM`**. Độ mài mòn pogo/tiếp điểm, nước mưa/ngâm, tự định tâm
cone, lực giữ cáp: **`PENDING_TEST`**. Không có dữ liệu đo giả.

## 1. Mục tiêu & kết quả bao

| Hạng mục | Baseline dock cũ | Compact dock draft |
|---|---:|---:|
| Bounds X×Y×Z | 363×1.170×325 mm | **200×280×280 mm** |
| Thể tích bao | 138,03×10⁶ mm³ | 15,68×10⁶ mm³ |
| Giảm thể tích bao | — | **88,6%** (>75%) |
| Số part | 13 | **15** |
| Ray dẫn hướng sàn Y±400…430 | Có | **Không** |
| Tủ nguồn 220 V trên dock | Có | **Không** — nguồn 220→29,2 V DC đặt rời ở tủ cố định |
| Đầu vào | 220 V AC | Chỉ **29,2 V DC** qua gland IP67 phía sau |

Vị trí: X **531…731**, Y **−140…140**, Z **0…280** mm. Mũi pogo chạm robot pad tại
X=531 (pad robot X530…531). Khối lượng CAD dock **2,997 kg** (chỉ dock; không cộng vào P6 robot).

## 2. Tiếp điểm & cao độ — xung đột baseline phải ghi nhận

- Robot pads baseline (`charging_pad_left/right`): X **530…531**, Y **−110…−50** và **50…110**,
  Z **250…280** mm. Đây là geometry gốc `eb1f63d`, không được sửa.
- Yêu cầu đặt mặt tiếp xúc ở Z≈220–250 mm **không thể tiếp xúc đồng thời với pad Z250…280**
  nếu không hạ pad robot hoặc làm lại bumper. Vì vậy compact dock giữ tương thích baseline:
  - 4 pogo pin D14 (2 mỗi pad), trục X, **X531…545**, Y **−90, −70, +70, +90**, tâm **Z=265**,
    đầu pin chạm mặt pad X=531; đỉnh pin Z=272, nằm trong pad Z250…280.
  - Chiều dài/thân pin **14 mm** → hành trình tối đa ≥12 mm theo yêu cầu; hành trình thực/spring
    rate/lực tiếp xúc **chưa đo → `PENDING_TEST`**.
  - Housing PA6: X545…567, Y±(45…115), **Z220…272** — phần thân dưới xuống **Z220** để che bùn
    và nước; tiếp điểm vẫn ở Z265 vì pad baseline.
  - **Nếu muốn tiếp điểm thấp Z220–250**, cần một draft robot mới hạ `charging_pad_*` xuống
    Z220–250 và bổ sung chống bùn cho pad; không làm trong nhánh dock này.

## 3. Mái che 15° & chống nước

- `sloped_rain_hood_15deg_SS304_with_supports`: tấm SS304 1,5 mm, rộng Y±130, phủ X≈531,7…553,7,
  dốc **15°**, đỉnh cao nhất <280 mm; đáy trước ~Z272,5, phía sau ~Z278, phía trên pogo
  (đỉnh pin Z272). Hai trụ đỡ Ø8 SS304 hợp nhất vào cùng part (fuse) để không chồng khối.
- Hood che mưa rơi nhưng **chưa chứng minh IP**: cần thử phun mưa/nghiêng, thoát nước, không
  cầu nước vào pogo/housing → **`PENDING_TEST`**.
- Housing PA6 kín mặt sau, pogo có vòng/housing che; chưa có seal/ống thoát nước trong CAD.

## 4. Cone guide pins & tự định tâm — giới hạn giao diện

- Đã dựng **2 cone guide pins SS304** tại **Y=±125, Z=265**, trục X, đầu nhỏ ở X=531 (R4), đáy ở
  X=567 (R10), dài 36 mm; nằm ngoài pads Y±50…110 và trong Y±140.
- **Ràng buộc baseline:** robot `eb1f63d` **không có lỗ/chậu nhận cone** trên mặt trước; pad
  charger chỉ dày 1 mm (X530…531). Một cặp cone nhô ra sẽ không tự định tâm nếu không có
  **receiver cup/funnel** phía robot.
- Đề xuất receiver phía robot (cần một draft robot riêng, chưa làm): 2 chậu nhận hình phễu
  miệng ≥ **70×40 mm** (đủ bắt ±30 mm Y và ±15 mm Z) giảm dần về lỗ cône, gắn chắc vào khung/
  bumper trước chịu lực dọc trục. Dock-side cone pins một mình **chưa đáp ứng chức năng tự định
  tâm ±30 mm Y/±15 mm Z** → **`PENDING_TEST` / giao diện robot còn thiếu**.
- Cone pins hiện không chứng minh dẫn hướng khi lùi vào dock; cần thử cơ khí với receiver thật.

## 5. IR beacon & gland DC

- **IR beacon nhỏ gọn** `ir_beacon_top_Z280`: X570…590, Y±15, Z260…280 (đỉnh ≤280), gắn trên
  đỉnh tháp; cần kiểm tầm nhìn từ robot/camera và che nắng mưa → `PENDING_TEST`.
- **Gland DC 29,2 V** phía sau tháp tại X=570, Y=0, Z=80: thân đồng thau R8 kéo ra X570…588,
  locknut R12, cáp stub rubber Ø10 ra X650; **chỉ điện áp thấp 29,2 V DC** từ bộ nguồn 220 V
  đặt rời ở tủ cố định. Không có 220 V trên dock.
- Gland IP67/nuớc vào/độ bền cáp, bán kính uốn, strain relief: **`PENDING_TEST`**.

## 6. Vật liệu & ren

- Base SS304 2 mm; tower SS304 3 mm; hood/cone/support SS304; housing PA6/POM; pogo brass/copper
  alloy; beacon ABS/nhựa; cáp rubber. **Không nhôm.**
- **KHÔNG dùng threadlock (Loctite 243) trên POM/PA6-GF**; pogo/housing/kẹp dùng khóa cơ khí,
  nyloc, chốt hoặc ren kim loại; vít SS304/A2. Gland kim loại có thể dùng threadlock trên ren kim loại
  nếu quy trình duyệt.

## 7. Giới hạn & việc còn mở

1. **P6 baseline không có liên kết cơ khí giữa khung gầm và track_unit_light** — xem
   `CAD_REPORT.md §5`; cần xử lý ở nhánh riêng trước khi tin vào tải tiếp điểm.
2. Robot-side cone receiver chưa có; tự định tâm ±30/±15 mm chưa đạt về mặt giao diện.
3. Cao độ tiếp điểm Z265 thay vì 220–250 do pad baseline Z250–280; cần quyết định thiết kế.
4. Chưa thử mài mòn pogo/tiếp điểm, lực tiếp xúc, rung khi sạc, nước mưa/IP, nhiệt pogo, vật liệu.
5. Gate sản xuất vẫn **CLOSED**, Lô mẫu 001 **HOLD**; không sửa CAD gốc.
