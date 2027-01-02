# DFM GĐ3–GĐ5 — narrow-frame prototype-ready (bản nháp / as-planned)

> Trạng thái: **`PROVISIONAL_DFM`** — đánh giá của @cad-fixer từ CAD draft, **chưa được xưởng duyệt**, không phải DFM as-built, không thay thế bản vẽ dung sai/chứng nhận. Mọi câu hỏi xưởng/vendor bên dưới là **câu hỏi mở**. Không dùng tài liệu này để mua vật tư, cắt/hàn thật, cấp điện pin hay chạy flail.

## 1. Phạm vi và nguyên tắc bất biến

- Đối tượng: các part đã modeled trong narrow-frame GĐ3 + GĐ4 + hardware GĐ5 (`g5_*`). Baseline `cad/` không sửa; geometry G3/G4-2 không sửa trong G5-1.
- Giữ nguyên **2 điểm HOLD baseline**:
  1. Track frame neck **0,203 mm** (ARC #30) — chưa có quyết định sửa/thay; giữ HOLD.
  2. Guard ring **K-factor/springback 988,03 vs 986,4 mm** — chưa có thử uốn/compensation; giữ HOLD.
- Không thu nhỏ/thay part bảo vệ: upper/lower rails, floor bay, cradle, receiver funnel/dock, belt guard, track frame, guard ring, cell block, tray 1,0 mm, end plate 3 mm, gusset GĐ1/GĐ2.
- Không hàn lên POM/PA6-GF mỏng; **không dùng threadlock (Loctite 243 hoặc tương đương) trên ren POM/PA6-GF**. Chỉ khóa cơ khí bằng nyloc/bu lông/ren kim loại; threadlock medium chỉ trên ren kim loại không phải pivot, nếu sau này được duyệt.
- Không tuyên bố FEA, thử rung/uốn, chứng nhận an toàn, IP, tải nâng. Các mục này là `UNVERIFIED_CERT` / `PENDING_TEST`.

## 2. Vật liệu và lớp bảo vệ

| Nhóm | Vật liệu theo CAD | DFM / rủi ro | Câu hỏi xưởng |
|---|---|---|---|
| Vỏ/nắp/rib/standoff hộp G3 | Alu G6061-T6 (`Alu_G6061_T6`), 2 mm vỏ/nắp, rib 3×10, standoff D8 | Dễ xước, biến dạng khi siết quá lực; tiếp xúc thép–nhôm cần long đen/cách điện | Dung sai cắt laser/chấn, bán kính góc, lớp anodize/hóa chất, có cần insert ren cho nắp không? |
| Mount pad G3 | Thép carbon mạ kẽm DX51D 3/5 mm | Ghép thép–nhôm với đáy hộp; ăn mòn điện hóa nếu ẩm | Có cần long đen cách điện/băng keo hoặc lớp sơn cách ly tại pad–nhôm? |
| Shield mặt X− hộp G3 | Thép carbon mạ kẽm 1 mm | Biên dạng/ăn mòn sát đường cắt; khe hở với vỏ nhôm | Dung sai gấp, cách cố định shield (hiện chỉ mô hình khối, chưa có fastener riêng) |
| Camera mast/bracket/pad | SS304 (mast, bracket 5 mm, depth pad 3 mm) | Hàn mast (foot+riser+arm) dày 3–4 mm; co rút hàn làm lệch pad Z600 | Quy trình hàn TIG, đồ gá, kiểm phẳng pad sau hàn (đang `PROVISIONAL_DFM`) |
| G4 connector/route/pad | `material=None` — envelope tham chiếu | Không phải chi tiết gia công trong GĐ4/5; không lấy thể tích làm mass thật | Chỉ gia công khi có connector/cable thật và pinout từ vendor |
| Fastener G5 | A2-70/SS304 (density 7930 kg/m³), screw head + long đen ngoài | Chỉ modeled đầu vít + long đen; **không** modeled shank/ren/nut/insert; chưa có lỗ thật | Cỡ ren, chiều dài vít, loại đầu, insert/nut, mô-men siết, pull-out, khóa ren |
| Clamp POM + trụ SS304 | POM (baseline) + SS304 post | Không threadlock POM; kẹp quá mạnh làm bẹp cáp; chịu nhiệt POM thấp | Khe kẹp thực, bán kính uốn cáp, lực kẹp, tuổi thọ rung |
| Belt/track motor/bearing/camera body-lens | `REFERENCE_ENVELOPE`/`RESERVATION_ONLY`, `material=None` | Không có CAD vendor; không bịa hình học/mass | Kích thước, mass, vị trí connector thực tế của vendor |

## 3. Đặc điểm DFM theo cụm

### 3.1 Hộp điều khiển G3
- Vỏ 2 mm nhôm, 5 tấm (đáy + 4 thành) + gasket silicone + nắp 2 mm; các tấm chỉ **chạm mặt** trong CAD, chưa có mối hàn/keo/tán/bản lề. Cần xưởng chọn phương án liên kết vỏ (hàn TIG, tán, keo kết cấu?) và kiểm kín nước; CAD không mô hình mối hàn.
- 6 standoff nhôm D8 nằm giữa đáy và nắp, chịu 6 vít nắp M4 G5 đặt đồng trục phía trên. Long đen nắp M4 trong CAD là **OD9/ID4,4 × 0,8** (bản G5-1 ghi nhầm ID2,2; đính chính G5-2). Chiều dày thành standoff/ren trong cần kiểm pull-out; nếu nhôm mỏng phải dùng insert ren.
- 4 rib trên nắp dày 3 mm cao 10 mm: biên dạng dài 596 mm, dễ cong khi chấn/hàn; câu hỏi access hàn và thứ tự hàn để không cong nắp.
- 5 mount pad galv Carbon 3/5 mm: hiện là khối hộp, chưa có lỗ. Hai pad `rail_1`, `crossmember_1` bị placeholder nội thất che phía trên nên **chưa modeled fastener** (xem `g5_mechanical_manifest.csv`); không dời/xóa placeholder trong G5.
- Shield 1 mm DX51D trên mặt X−: cần kiểm khe hở với vỏ nhôm và biện pháp chống ăn mòn điện hóa; chưa có fastener riêng trong CAD.

### 3.2 Camera bracket/mast/pad
- Mast SS304 là part fused (foot X340..390, riser X384..390, arm tới X520, dày 3–4 mm) chạm mặt dưới bracket tại Z596. Hàn/ghi chú: cần đồ gá giữ vuông góc riser–arm; kiểm phẳng mặt foot Z416 và mặt đỡ pad.
- Bracket trước SS304 5 mm đặt trên mặt X+ hộp; 4 vít M4 G5 nằm ở 4 góc ngoài đường bao thân camera, không cắt vào body/lens. Long đen OD9/ID4,4 × 0,8 ở X405,0–405,8; đầu vít ở X405,8–409,3; cả cụm nhô tới X409,3. Kiểm khe với thân camera (body bắt đầu X405 nhưng chỉ trong Z310..350).
- Depth pad SS304 3 mm (baseline `wp3c_raised_camera_depth_pad_reserve_SS304_3mm`) được giữ; 2 vít M4 G5 trên mặt trên Z603. Vít nhô lên Z607,3 — **không** dùng làm điểm tì tải; đây là hardware retention.
- Camera body/lens vẫn là placeholder `material=None`; chưa có FOV/rung/chống nước.

### 3.3 E-stop
- Base SS304 3 mm + Uguard 2 mm + mushroom D40/2NC + connector POM là baseline, giữ nguyên. Dải trống trên base giữa Uguard_rear (X461..463) và mushroom (X470..510) rộng 7 mm (X463..470).
- G5 đặt 4 vít M3/đệm OD6 (2 mỗi base) trong dải này; đầu vít D5,5 × 3, đệm OD6 × 0,5 — khe mỗi bên 0,5 mm. **Đây là hardware phụ trợ nhỏ**, không thay thế bulông liên kết chính của base xuống khung; liên kết chính/ren chịu lực còn là câu hỏi thiết kế (chưa modeled).
- Không thay đổi vị trí/kích thước mushroom, Uguard, connector; tuyến G4 chạm mặt connector POM tại đỉnh 0,000 mm chủ đích.

### 3.4 LIFT
- 4 pad SS304 3 mm A1–A4 + 4 eye M8 D-ring là baseline, giữ nguyên; không chứng nhận tải nâng.
- Mỗi pad có 4 vít M5/đệm OD10 G5 ở lưới ±14 mm theo X, ±12 mm theo Y quanh tâm pad, nằm ngoài đường bao eye (eye X±14, Y±4) và trong biên 40×40. Đầu vít D8,5 × 3,5. Không cắt vào eye/pad; chỉ chạm mặt trên pad Z243.
- Chưa có kiểm kéo/nhổ, chứng nhận eye/stud, mô-men siết; `UNVERIFIED_CERT`/`PENDING_TEST`.

### 3.5 Clamp harness POM/SS304
- 8 POM clamp + 8 trụ SS304 là hardware baseline đã modeled/weighed, giữ nguyên; không tháo/sửa/dời. Tuyến trái G4-2 đi qua 3 clamp trái + `rear_clamp_1` (khe POM 0,200000 mm); `rear_clamp_2` có khe dương 2,000000 mm (jog +X tại Y70); trunk phải min 131,000000 mm tới 16 part clamp.
- **Không dùng threadlock trên POM**. Cơ cấu khóa thực (nyloc/bu lông/ren kim loại) và lực kẹp chưa modeled; service loop/rung là `PENDING_TEST`.
- Chưa có clamp mới cho trunk phải và tuyến camera (giữ tuyến G4 đã PASS, không tự đổi); ghi open item trong manifest G5.

### 3.6 Envelope còn lại
- Motor track ×2, belt, motor cắt, bearing, camera body/lens, connector G4: `REFERENCE_ENVELOPE`/`RESERVATION_ONLY`, `material=None`; không có geometric DFM chi tiết vì thiếu dữ liệu vendor. Mass nằm trong bucket reservation, không phải CAD weighed.

## 4. Dung sai đề xuất (đều `PROVISIONAL_DFM`, chưa xưởng duyệt)

| Hạng mục | Đề xuất nháp | Ghi chú |
|---|---|---|
| Cắt laser tấm nhôm/thép | ±0,2 mm kích thước thường; ±0,1 mm lỗ/vị trí lỗ | Chưa có lỗ thật trên CAD baseline; chỉ áp dụng khi phát hành bản vẽ gia công |
| Chấn tấm | ±0,5° góc; ±0,5 mm kích thước gấp | Guard ring/track neck vẫn HOLD baseline |
| Vị trí lỗ fastener G5 | ±0,2 mm so với tâm standoff/pad | CAD chỉ modeled đầu vít tại vị trí lý thuyết; cần đồ gá hoặc lỗ định vị |
| Phẳng pad camera sau hàn | ≤0,3 mm trên 40×40 mm (đề xuất) | Cần kiểm thực tế; chưa có thử |
| Mối ghép gasket/nắp | Khe nén gasket theo vendor | Chưa chọn vật liệu/độ dày gasket thực |
| Độ nhẵn/bo rìa | Bo rìa cạnh cắt tay; không sửa kết cấu chịu lực | Áp dụng khi có bản vẽ xưởng |

## 5. Điểm HOLD baseline và việc phải giữ

- Track frame neck 0,203 mm (ARC #30): giữ nguyên, không tự tăng/giảm.
- Guard ring K-factor/springback: giữ nguyên; không tự bù springback.
- Không sửa `cad/` baseline; mọi thay đổi hình học sau G5 phải qua change request riêng, kèm đánh giá mass/clearance/interference và gate lại.
- Các nhãn chất lượng giữ nguyên: `UNVERIFIED_CERT`, `PENDING_TEST`, `PROVISIONAL_DFM`, lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`.

## 6. Câu hỏi mở gửi xưởng/kỹ sư

1. Vỏ hộp G3: hàn TIG hay tán/keo? Kiểm kín nước/IP thế nào? Có cần insert ren cho 6 vít nắp không?
2. Có cần lớp cách điện/long đen cách điện tại ghép thép mạ kẽm–nhôm và SS304–nhôm không?
3. Mast camera: đồ gá hàn, dung sai phẳng pad, xử lý ứng suất sau hàn?
4. Cỡ/chiều dài vít G5 thực (M3/M4/M5), loại đầu, ren/nut/insert, mô-men siết và quy trình khóa ren; không threadlock POM/PA6-GF.
5. Phương án cố định thực cho 2 pad G3 bị che (`rail_1`, `crossmember_1`) và cho trunk phải/tuyến camera G4.
6. Có cần sơn phủ/mạ/anodize cho nhôm G3, thép mạ kẽm, inox A2-70/SS304? Tiêu chuẩn ăn mòn nào?
7. Kế hoạch đo/kiểm: pull-out ren, mô-men siết, rung, uốn cáp, tải LIFT, FOV camera — ai làm, thiết bị nào, biên bản nào?
8. Có cần sửa 2 điểm HOLD baseline không, hay giữ nguyên cho prototype và ghi thành rủi ro?

## 7. Trạng thái đóng gói GĐ6-1 (chỉ hồ sơ, không đổi geometry/DFM)

- GĐ6-1 đóng gói prototype-ready trên nguyên trạng CAD G5-1; không sửa code CAD, baseline `cad/`, geometry G3/G4-2/G5 hay CSV manifest/BOM. Rebuild nguội cuối, exact interference full+docked 0 và `cad step inspect` được ghi tại `CAD_REPORT.md` §41 và `rebuild_g6.log`.
- Toàn bộ nội dung DFM §1–§6 và bản đính chính G5-2 (long đen nắp M4 **OD9/ID4,4×0,8**; bracket camera long đen X405,0–405,8 / đầu vít X405,8–409,3; khe cụm nắp tới rib4 **4,000000 mm**) vẫn hiệu lực nguyên trạng. Kiểm lại CSV: `g5_mechanical_manifest.csv` 97 dòng / 11 cột, `gd3_gd4_bom.csv` 498 dòng / 11 cột, `g4_electrical_manifest.csv` 30 dòng / 10 cột; tổng G5 0,061096827797765 kg và tổng part BOM 74,034358152804444 kg khớp model full 74,034358152805 kg.
- Trạng thái DFM vẫn **`PROVISIONAL_DFM`**, chưa xưởng duyệt; giữ 2 điểm HOLD baseline (track frame neck 0,203 mm ARC #30; guard ring K-factor/springback 988,03 vs 986,4 mm). Không FEA/thử vật lý/chứng nhận. Dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail; lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`.
