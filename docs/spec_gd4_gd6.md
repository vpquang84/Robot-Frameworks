# Đặc tả GĐ4–GĐ6 — narrow-frame prototype-ready

| Mục | Giá trị |
|---|---|
| Trạng thái | **ĐÃ DUYỆT D1–D6/E1–E4** theo @human `message:feb91692-f703-4a31-9de2-f09320c34587` lúc 2027-01-02T10:20:01+08:00; mở Task G4-1 theo workflow WIP=1 |
| Ngày soạn / duyệt | 2027-01-02 (giờ máy +07:00) |
| Người soạn | @cad-fixer (theo yêu cầu @human `message:fe6780b1-1467-4111-aa3c-486ac666baea`) |
| Baseline kỹ thuật | `0f6c21becfcda24f7be6063c1c3dcba40e277a21` (G3-V PASS) |
| Tài liệu chuẩn kèm theo | [`docs/standards/draft_gd4_gd6.md`](standards/draft_gd4_gd6.md) — cùng trạng thái đã duyệt |
| Phạm vi | GĐ4 tích hợp điện CAD → GĐ5 hoàn thiện cơ khí prototype → GĐ6 đóng gói prototype-ready; dừng trước mua vật tư/cắt/hàn/cấp điện pin/chạy flail |

> **Cách đọc nhanh:** §1 là 6 điểm cần @human duyệt; §2 là baseline đã trích xuất từ repo; §3–§5 là phạm vi từng giai đoạn; §6 là câu hỏi gửi kỹ sư/vendor. Không có thông số vendor, chứng nhận hay kết quả thử nghiệm nào được tạo ra trong tài liệu này.

## 1. Quyết định @human đã duyệt (D1–D6/E1–E4)

@human đã duyệt **D1–D6 và E1–E4** theo đúng phương án đề nghị tại `message:feb91692-f703-4a31-9de2-f09320c34587` (2027-01-02T10:20:01+08:00). Các phương án đề nghị in đậm dưới đây là quyết định có hiệu lực cho GĐ4–GĐ6; mọi thay đổi sau đó phải là change request và được @human chốt lại.

| # | Vấn đề thiếu dữ liệu | Phương án đề nghị (mặc định nếu @human chỉ nói “duyệt”) | Phương án khác & trade-off |
|---|---|---|---|
| D1 | 4 part bulkhead M12 cũ (`M12_bulkhead_body/nut_1,2`) nằm tại X −464…−450, cách vách sau hộp G3 (X=−200) **250 mm**, không nối vào hộp nào; 2 tuyến harness hiện bắt đầu từ đó | **GĐ4 gỡ 4 bulkhead cũ VÀ thay 2 tuyến harness cũ đang weighed bằng `g4_route_*` `material=None` bắt đầu tại connector hộp G3.** Manifest liệt kê đủ 4 bulkhead + 2 nhãn harness cũ; mass delta là toàn bộ phần weighed bị bỏ (xem §2.4) | (B) Giữ bulkhead cũ làm “obsolete” + thêm connector mới: còn hình học chết, dễ hiểu nhầm. (C) Giữ 2 harness cũ: phải kiểm interference/đầu nối và không đạt “tuyến bắt đầu tại connector hộp”; mass chỉ giảm phần bulkhead. (D) Kéo dài cáp “trong không khí” tới bulkhead cũ: không đạt yêu cầu tuyến chỉ vào qua connector. **Chọn A** |
| D2 | G3 có **3 ESC/driver placeholder** nhưng baseline có **4 động cơ**: 2 motor track (chưa dựng, `RESERVATION_ONLY`) + motor tay P4 + motor flail (đã dựng) | **Thêm 1 `REFERENCE_ENVELOPE` ESC thứ tư bên trong hộp G3** (vùng trống phía trên ESC1, `material=None`, chỉ là chỗ dành trước); **cấp dòng allowance riêng 0,25–0,50 kg `DESIGN_ASSUMPTION`** (không nằm trong bucket internals 1,0–2,0 của 36 part/3 ESC cũ, không nằm trong bucket 18,4–30,05); vẫn hỏi vendor xác nhận 3 hay 4 kênh, nếu không cần thì bỏ dòng allowance này | (B) Giữ 3 ESC, giả định 1 driver 2 kênh cho 2 motor track: không thêm hình học/allowance nhưng là giả định chưa kiểm. (C) ESC thứ tư ngoài hộp: tăng vỏ/che chắn, ngoài phạm vi G3. **Chọn A** |
| D3 | Hộp G3 có placeholder BMS/fuse/contactor, **đồng thời** khoang pin có `BMS sense connector`, `fuse 150A DC`, `contactor DC`, `terminal block`, 4 NTC; chưa có kiến trúc điện xác nhận | **Coi cụm khoang pin là nguồn bảo vệ pack (giữ nguyên, không sửa); các placeholder BMS/fuse/contactor trong G3 giữ nguyên hình học nhưng chưa đấu dây, chờ vendor.** Tuyến G4 lấy nguồn sau terminal block khoang pin và lấy sense từ BMS connector khoang pin; không đấu nối tiếp hai bộ bảo vệ | (B) Dời toàn bộ bảo vệ vào G3: đụng part bảo vệ/pin, trái ràng buộc. (C) Đấu nối tiếp cả hai: tăng sụt áp/nguy cơ đếm trùng, không đề nghị. **Chọn A** |
| D4 | Chưa có connector/gland thật của hộp G3; 2 connector hiện có chỉ là volume **bên trong** vách X+ (X370…398, Y10…50 và Y60…90, Z250…280) | **GĐ4 thêm connector/gland `REFERENCE_ENVELOPE` (material=None) tại 2 cửa X+ tương ứng, thêm 1 cửa điện vào đáy hộp tại X60…110,Y−20…20 (đường pin ngắn nhất), không khoét vỏ trong CAD; ghi rõ lỗ/gland thực tế là `DESIGN_ASSUMPTION` chờ vendor/DFM** | (B) Chỉ dùng cửa bên Y+ phía sau trái, tránh gland đáy: đường pin vòng dài, tránh crossmember, nhưng xa khoang pin hơn. (C) Khoét vỏ trực tiếp: làm thay đổi hình học G3, cần change request riêng. **Chọn A** |
| D5 | **Charging pad robot đã bị lọc bỏ** khỏi narrow-frame (`charging_pad_*`), trong khi dock vẫn có pogo pin tại X531…545, Y±80, Z260; robot không có mặt tiếp xúc sạc trong CAD | **Khôi phục 2 pad tiếp xúc sạc dưới dạng `REFERENCE_ENVELOPE` (material=None) đúng tọa độ baseline P5: X530…531, Y −110…−50 và +50…+110, Z250…280; thêm tuyến sạc tham chiếu tới hộp** | (B) Không khôi phục: giữ khoảng trống sạc, G6 vẫn không có đường sạc điện trên CAD. **Chọn A** |
| D6 | LiDAR 2D và body RTK cũng bị lọc khỏi narrow-frame; chỉ còn connector RTK (`X−333…−323,Y±5,Z260…264`), IMU và pad camera trên cột Z600…603 (chưa có camera trên pad) | **GĐ4 không tự thêm LiDAR/RTK/camera trên pad; giữ connector RTK/IMU hiện có làm đầu nối tham chiếu, ghi rõ khoảng trống này; hỏi vendor nếu muốn bổ sung ở G5** | (B) Thêm envelope LiDAR/RTK/camera pad trong GĐ4: rộng phạm vi, dễ tạo mass/giả định mới; chỉ làm khi @human yêu cầu. **Chọn A** |

**Điểm quan trọng về LIFT:** trong baseline narrow-frame, `LIFT_A1…A4` là **4 mắt nâng cơ khí** (pad + M8 eye) tại X=±430, Y=±360, Z240…277, **không phải actuator nâng động cơ cắt**. CAD hiện không có mạch/actuator LIFT. GĐ4 chỉ giữ nguyên vị trí/pad/mắt nâng và kiểm khe tuyến cáp mới so với chúng; **không bịa dây hay actuator LIFT**. Nếu ý “LIFT” là cơ cấu nâng cụm cắt (đã bỏ ở P3 fixed deck), cần change request riêng ngoài phạm vi này.

**Quy tắc mass đề nghị cho GĐ4/GĐ5:** mọi centerline/envelope/connector mới của GĐ4 để `material=None` → **CAD weighed không tăng**; D1 còn bỏ 4 bulkhead brass và 2 tuyến harness rubber đang weighed nên CAD weighed giảm (xem §2.4). Mass dây/connector vẫn nằm trong bucket reservation kế thừa **18,400–30,050 kg** (không mở bucket mới, không đụng pin allowance 22,8–24,8 kg). Riêng ESC4 nếu duyệt D2: thêm **dòng allowance tách riêng 0,25–0,50 kg** (`DESIGN_ASSUMPTION`, chưa có vendor), đưa reservation G4 dự kiến thành **23,882323–37,482323 kg**; khi có datasheet vendor thì thay bằng mass thực. Chỉ bracket/retention/fastener **thực sự modeled** ở GĐ5 mới được gán vật liệu và gọi `MODELED_ACTUAL`, đồng thời trừ đúng phần mass tương ứng khỏi bucket reservation “fastener/retention hardware” để không double-count.

## 2. Baseline đã trích xuất (số liệu và vị trí thực)

### 2.1 Hình học và mass nền tại `0f6c21b`

| Hạng mục | Giá trị thực | Nguồn |
|---|---|---|
| Model full / docked | **400 / 420 part**; chassis 126, guard 6 | `draft/narrow-frame-inner-rails/CAD_REPORT.md` §37; `rebuild_gd3.log` |
| Mass CAD full | **74,206153075 kg** (raw engine 74,20615307508537 kg) | §37.3 |
| Mass CAD docked | 84,217182775 kg (gồm dock Cọc A, không tính ngân sách robot) | G3-V verifier |
| CoG full CAD | **(−227,04; +66,06; 152,12) mm** | §37.3 |
| Pin allowance | **22,8–24,8 kg**, giữ nguyên; 8 cell block `material=None` | §37.3; yêu cầu @human |
| Reservation còn lại | **23,632323–36,982323 kg** | §37.3 |
| Dự phóng | **120,638476–135,988476 kg**; biên so 140 kg **+19,361524 / +4,011524 kg** | §37.3 |
| Kiểm chứng | G3-V PASS tại `0f6c21b`; trạng thái `UNVERIFIED_CERT` / `PENDING_TEST`; lô mẫu `HOLD`, gate sản xuất `CLOSED` | Thread `thread:7ea8792f-5f91-445e-8dd8-a9a88a11acc4` |

### 2.2 Điểm nối điện và thiết bị đang có trong CAD narrow-frame

| Cụm | Vị trí / nhãn thực | Trạng thái dữ liệu |
|---|---|---|
| Hộp G3 | Vỏ nhôm 2 mm X−200…400, Y−385…105, Z233…413; nắp Z411…413; shield thép X−201…−200 | `MODELED_ACTUAL` (đã cân trong 74,206153075 kg) |
| Connector trong hộp G3 | Vách trong X+ X370…398: power `Y10…50`, signal `Y60…90`, cùng Z250…280; nhãn `g3_connector_power_placeholder`, `g3_connector_signal_placeholder` | `REFERENCE_ENVELOPE` hiện hữu, `material=None` |
| ESC/driver trong G3 | 3 khối X−188…−88, Z235…285, Y −370…−250 / −240…−120 / −110…20; nhãn `g3_esc_driver_module_1..3_placeholder` | `REFERENCE_ENVELOPE`, `material=None` |
| PC / BMS / fuse / contactor / tản nhiệt trong G3 | PC X−70…70,Y−360…−220,Z235…275; BMS X−70…50,Y−200…−100,Z235…275; fuse X−50…10,Y−80…−30,Z235…260; contactor X20…80,Y−80…−30,Z235…270; heatsink base X100…360,Y−360…−160,Z235…240 + 20 fin tới Z270; 2 quạt Ø70 trục X tại X365…390, (Y−300/Z290) và (Y−220/Z290) | `REFERENCE_ENVELOPE`, `material=None`; xem D3 |
| Khoang pin thấp | 8 cell block 1S1P LFP100Ah phẳng, X−425…425, Y±3…177, Z81.5…171.5; tray 1,0 mm + end plate 3 mm giữ nguyên | Cell `material=None`; tray/endplate `MODELED_ACTUAL` |
| Busbar / terminal khoang pin | 6 busbar series + 2 terminal bar Cu20×3 tại Z172…175: terminal âm X−400…−360,Y−120…−60; dương X360…400,Y60…120 | `MODELED_ACTUAL` (Cu) |
| Bảo vệ trong khoang pin | BMS sense connector X−30…50,Y±30,Z172…190; fuse 150 A DC X−120…−60,Y±25,Z172…195; contactor DC X−70…−10,Y33…83,Z172…195; terminal block X60…110,Y±25,Z172…190; 4 NTC tại X −300/−130/+120/+300,Y±8,Z172…176 | Các volume bảo vệ `material=None`; terminal block đã cân; **không được dời** |
| Tuyến harness hiện có | `narrow_harness_24V_left_with_IMU_RTK_branches` (OD8, gồm nhánh IMU/RTK) bắt đầu tại (−464,−170,300); `narrow_harness_signal_right_OD6` bắt đầu tại (−464,−130,300); kẹp POM + trụ SS304 tại rail trái X−200/50/300, Y230/215 | Đã có trong CAD/mass; nhưng điểm đầu tại bulkhead cũ, xem D1 |
| Bulkhead M12 cũ | `M12_bulkhead_body_1/2` + `nut_1/2` tại X−464…−450, Y−170/−130, Z300; đã bị đổi nhãn `wp3c_raised_...` khi lắp | **Không nối với hộp G3 X−200…400** → khoảng trống cần xử lý GĐ4 |
| IMU | Datum pad + module X−505…−465,Y±20,Z246…261; connector M8 `Z261…265` tại X−482,Y0 | `MODELED_ACTUAL`; nhánh harness hiện có |
| RTK | Chỉ còn connector `RTK_M12_connector_P67` X−333…−323,Y−5…5,Z260…264 | Volume tham chiếu; không có body/mast RTK (D6) |
| Camera trước G3 | Bracket SS304 X400…405,Y−60…20,Z300…360; body placeholder X405…435,Y−55…15,Z310…350; lens Ø24 trục X X435…447, tâm (Y−20,Z330), hướng +X | Bracket `MODELED_ACTUAL`; body/lens `REFERENCE_ENVELOPE`, `material=None`; **chưa có tuyến cáp** |
| Camera pad trên cột | Pad SS304 X508…520,Y−25…25,Z600…603; bracket đỡ X495…520,Y±25,Z596…600; mast G3 chạm mặt dưới Z596 | Pad/bracket/mast `MODELED_ACTUAL`; chưa có camera/cáp trên pad (D6) |
| E-stop đôi | 2 trạm tại tâm (490, +360) và (490, −360), base Z240…243, mushroom Ø40 (nhãn `2NC`), khối connector POM X455…461,Y±(352…368), Z252…264 | `MODELED_ACTUAL`; tuyến hiện có kết thúc tại X455, Y±360, Z264; **chưa có mạch an toàn thực** |
| LIFT | `LIFT_A1..A4` pad SS304 40×40 tại (±430, ±360), Z240…243; M8 stud + eye torus tới Z277 | `MODELED_ACTUAL`; chỉ là điểm nâng, không phải actuator |
| Motor tay P4 | Compound `wp3c_raised_p4_left_arm` X−837.5…−460,Y330…690,Z40…378; thân BLDC bên trong là `mower_motor_body` (theo `p4_light_params.py`: tâm làm việc X≈−679.49,Y≈530, thân Z278…378) | `MODELED_ACTUAL`; **chưa có connector/tuyến cáp** |
| Motor flail | `wp3c_raised_flail_motor_body_ring` X−640…−560,Y145…235,Z226…306 (trục Y), tâm X−600,Z266; pulley/belt/guard liền kề | `MODELED_ACTUAL`; **chưa có connector/tuyến cáp** |
| Motor track | **Không có part motor trong CAD**; chỉ có sprocket/idler/bánh/belt nominal | `RESERVATION_ONLY` — bucket motor track 3,6–6,0 kg; xem D2 |
| Belt track | `track_belt_150x60x37_nominal` (mỗi bên) `material=None`; mass nằm trong bucket belt 10–14 kg | `REFERENCE_ENVELOPE` hiện hữu / `RESERVATION_ONLY` |
| Charging pad robot | **Không có trong CAD** (bị lọc bởi từ khóa `charging_pad`); dock có pogo pin X531…545,Y±80,Z260 | Khoảng trống cần xử lý GĐ4 (D5) |

### 2.3 Khoảng trống baseline → phạm vi GĐ4

1. Hai đầu tuyến harness hiện có nằm ở bulkhead M12 cũ, **cách hộp G3 250 mm**; không có đường vào hộp.
2. Connector trong hộp G3 chỉ là volume bên trong vách X+; **không có gland/connector mặt ngoài**, không có tuyến nối tới pin, motor, camera.
3. Camera trước G3, motor P4, motor flail **chưa có tuyến cáp/connector**; E-stop có tuyến vật lý tới khối connector nhưng chưa có mạch an toàn 2 kênh được kiểm.
4. Khoang pin có terminal block, BMS sense, fuse, contactor, NTC nhưng **không có tuyến ra hộp G3**; BMS/fuse/contactor trùng tên với placeholder trong G3 (D3).
5. Không có charging pad robot và tuyến sạc; không có motor track trong CAD; chỉ có 3 ESC placeholder cho 4 motor (D2, D5).
6. Không có LiDAR/RTK body; chỉ còn connector RTK làm tham chiếu (D6).

### 2.4 Kế toán mass D1/D2 — bổ sung theo rà soát @verifier (số dự kiến, chưa phải số đo G4)

@verifier đã đối chiếu dữ liệu part G3 và chỉ ra 2 khoản phải ghi rõ ngay khi triển khai G4-1 (không đổi bản chất quyết định D1/D2):

| Khoản weighed bị bỏ nếu D1 chọn thay đủ | Nhãn thực tế | Vật liệu | Mass (kg) |
|---|---|---|---:|
| 4 bulkhead M12 cũ | `M12_bulkhead_body_1/2` + `M12_bulkhead_nut_1/2` | Brass | 0,066117959 |
| Tuyến harness 24 V + nhánh IMU/RTK cũ | `wp3c_raised_narrow_harness_24V_left_with_IMU_RTK_branches` | Rubber | 0,100701404 |
| Tuyến harness signal phải cũ | `wp3c_raised_narrow_harness_signal_right_OD6` | Rubber | 0,066072387 |
| **Tổng giảm CAD weighed tối đa khi bỏ cả 4 bulkhead + 2 harness cũ** | | | **0,232891750** |

- Nếu G4 thay 2 tuyến cũ bằng `g4_route_*` `material=None`, CAD weighed giảm **0,232891750 kg** (không phải chỉ 0,066118 kg của 4 bulkhead). Manifest phải có đủ 4 nhãn bulkhead + 2 nhãn harness cũ, nhãn mới và delta. Nếu giữ harness cũ thì phải ghi rõ, kiểm interference/đầu nối, nhưng khi đó **không đạt** “tuyến bắt đầu tại connector hộp” và mass chỉ giảm 0,066117959 kg.
- ESC4: envelope `material=None` → CAD mass 0; nhưng nếu vendor xác nhận cần 4 kênh thì đây là hardware thật. Bucket internals **1,0–2,0 kg** chỉ giải trình cho 36 part/3 ESC; bucket **18,400–30,050 kg** chưa có dòng ESC4. Vì vậy D2 kèm **allowance riêng 0,25–0,50 kg** (`DESIGN_ASSUMPTION`, chờ datasheet vendor; nếu vendor nói chỉ 3 kênh thì bỏ dòng này). Allowance này không nằm trong 1,0–2,0 kg và không nằm trong 18,4–30,05 kg.

| Hạng mục dự kiến cho G4 (nếu D1 full + D2) | Low (kg) | High (kg) |
|---|---:|---:|
| CAD weighed full (74,206153075 − 0,232891750) | 73,973261 | 73,973261 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Dòng allowance ESC4 mới (`DESIGN_ASSUMPTION`) | 0,250 | 0,500 |
| **Reservation G4 dự kiến** | **23,882323** | **37,482323** |
| **Dự phóng tổng G4 dự kiến** | **120,655584** | **136,255584** |
| Ngưỡng 140 kg | 140,000 | 140,000 |
| **Biên còn lại dự kiến** | **+19,344416** | **+3,744416** |

Đây là **số dự kiến trước rebuild**, không thay thế mass/CoG đo tại G4; mọi số cuối phải đo lại sau rebuild nguội. Nếu vendor không cần ESC4 thì bỏ dòng allowance 0,25–0,50 kg (forecast giảm tương ứng); nếu mass ESC4 vượt 0,50 kg hoặc high vượt 140 kg thì ghi overrun + đề xuất cắt giảm, dừng chờ @human, không ẩn.

## 3. Đặc tả GĐ4 — Tích hợp điện mức CAD

### 3.1 Mục tiêu và giới hạn

- Dựng **tuyến centerline + connector/enclosure volume** cho mạng điện 24 V/điều khiển/cảm biến trên narrow-frame, gồm camera trước, E-stop đôi, IMU/RTK branch hiện có, motor P4/flail, motor track (tham chiếu), BMS sense/NTC và tuyến sạc.
- **Không** sửa hình học bảo vệ: 8 cell block, tray 1,0 mm, end plate 3 mm, gusset GĐ1/GĐ2, busbar, BMS sense, fuse 150 A, contactor DC, terminal block, 4 NTC, upper/lower rails, floor bay, funnel/dock, guard thấp, camera pad/bracket, E-stop/LIFT pad. Không sửa baseline `cad/`.
- Mọi connector/gland mới là `REFERENCE_ENVELOPE`, `material=None`; không tuyên bố là loại/tiết diện/dòng định mức thật. Không fake dây, gauge, ampacity, IP rating hay pinout.
- Mọi part mới có nhãn `g4_*`, ghi manifest: loại (route centerline / connector / envelope / clamp), status label, nguồn baseline hoặc `DESIGN_ASSUMPTION`, mass = 0 (CAD) và bucket reservation tương ứng.
- Không khoét vỏ/nắp/shield G3 trong GĐ4; connector volume chỉ áp mặt ngoài và mặt trong. Việc khoét lỗ, gioăng, siết gland, IP67 là `DESIGN_ASSUMPTION` → DFM/`PENDING_TEST` ở GĐ5/GĐ6.
- Không đụng pin/part bảo vệ; mọi câu hỏi điện (BMS, fuse, contactor, busbar, tiết diện, pinout) đưa vào §6 và `docs/standards/draft_gd4_gd6.md`.

### 3.2 Kiến trúc tuyến tham chiếu đề nghị (D1–D5)

Ký hiệu: `R` = route centerline `REFERENCE_ENVELOPE`, `C` = connector/gland `REFERENCE_ENVELOPE`, tất cả `material=None`, trục bẻ góc theo kiểu trực giao/đa tuyến như baseline; bán kính uốn/service loop chỉ là `DESIGN_ASSUMPTION`, chưa phải khả năng cáp thực.

| Nhánh | Từ → đến (tham chiếu baseline) | Ghi chú / ràng buộc |
|---|---|---|
| `g4_route_pack_main_*` | Terminal block khoang pin (X60…110,Y±25,Z172…190) → `C` điện vào đáy hộp G3 (đề xuất X60…110,Y−20…20,Z226…233 ngoài + Z235…250 trong) | Đường ngắn nhất, cột trống dưới đáy hộp tại X85; không cắt vỏ; gland đáy là giả định cần vendor/DFM. Không lấy điện trước fuse/contactor pack |
| `g4_route_pack_sense_*` | BMS sense connector X−30…50,Y±30,Z172…190 + 4 NTC → `C` signal hộp G3 | Tuyến sense tham chiếu; không đổi vị trí BMS/fuse/contactor/NTC; chưa khẳng định pinout hay chiều dây |
| `g4_route_charge_*` | 2 pad sạc tham chiếu X530…531,Y−110…−50 / +50…110,Z250…280 → hộp G3 (qua cửa sạc riêng/đáy hộp) | Khôi phục pad theo P5; pogo dock tại X531…545,Y±80,Z260; nguồn sạc 220 V phía dock tách khỏi tuyến robot; điện áp/dòng sạc chờ kỹ sư |
| `g4_route_trunk_left_*` | `C` signal/power mặt X+ hộp G3 → corridor rail trái hiện có (X300/50/−200,Y230,Z270) → nhánh E-stop trái, IMU, RTK | Thay đoạn “treo” từ bulkhead cũ; giữ kẹp POM/trụ SS304 hiện có nếu còn đúng tuyến; kiểm khe với LIFT và E-stop |
| `g4_route_trunk_right_*` | `C` signal mặt X+ hộp G3 → corridor rail trái Y215/Z282 (hoặc phương án tách phải nếu tuyến mới đủ khe) → E-stop phải | Baseline đặt signal phải trên rail trái vì rail phải bị hộp/pin chiếm; giữ nguyên logic nếu kiểm khe đạt |
| `g4_route_estop_left/right_*` | Từ trunk trái → khối connector E-stop trái/phải tại X455, Y±360, Z264 | Chỉ là tuyến tham chiếu cho vòng an toàn 2 kênh; không khẳng định PL/SIL hay tiếp điểm thật; giữ nguyên vị trí E-stop/U-guard |
| `g4_route_imu_*` | Nhánh từ trunk trái → connector IMU M8 tại (−482,0,265) | Giữ nguyên module/pad IMU; kiểm khe cáp với đỉnh eye LIFT ≥9–10 mm như baseline (đo lại khi rebuild) |
| `g4_route_rtk_*` | Nhánh từ trunk trái → connector RTK tại (−330,0,264), đi trên cáp signal tại Z294 như baseline | Chỉ tới connector; không thêm body/mast RTK (D6) |
| `g4_route_camera_front_*` | Camera body/tuyến ra sau thân tại X≈405,Y≈−20,Z≈330 → `C` signal ngoài mặt X+ hộp G3 (X400…414,Y60…90,Z250…280) | Đi ngoài bracket, không xuyên bracket X400…405; service loop/bán kính uốn là `DESIGN_ASSUMPTION`; camera body/lens vẫn placeholder |
| `g4_route_motor_flail_*` | ESC output hộp G3 → vùng motor flail X−640…−560,Y145…235,Z226…306 (tâm X−600,Z266) | Tránh belt/throw guard Y262…264 và rotor; connector motor flail là `C` tham chiếu chờ vendor; không khẳng định vị trí connector thật |
| `g4_route_motor_p4_*` | ESC output hộp G3 → vùng motor P4 (tâm làm việc X≈−679.5,Y≈530,Z278…378) | Cần service loop cho tay P4 quay quanh pivot (−506,350,220); biên độ quay/chịu uốn là `PENDING_TEST`; chưa khẳng định connector thật |
| `g4_route_track_drive_L/R_*` | ESC output hộp G3 → `C` tham chiếu gần vùng motor track (gần sprocket X−420, hai bên track) | Motor track **chưa có CAD** — `RESERVATION_ONLY`; connector/vị trí chỉ là `DESIGN_ASSUMPTION`, không tạo mass thật; chờ vendor motor/gearbox |
| `g4_conn_esc4_reserve` | ESC thứ tư đề xuất trong hộp G3, vùng X−188…−88,Y−360…−240,Z300…350 (trên ESC1) | `REFERENCE_ENVELOPE`, `material=None`; chỉ tồn tại nếu D2 chọn 4 kênh; kiểm interference với nắp/standoff/PC/fan trước khi chốt |
| `g4_conn_box_power_in` / `signal_out` / `charge_in` | Volume ngoài + trong tại đáy/X+ hộp G3; kích thước tham chiếu | Không xuyên vỏ; không đục lỗ CAD; kích thước/ren/gioăng chờ vendor; có thể dùng 1 connector multi-pin thay nhiều cửa nếu vendor xác nhận |

**Kiểm tra sơ bộ D4/D5 theo dữ liệu G3:** envelope cửa đáy đề xuất (X60…110, Y−20…20, Z226…233 ngoài; vùng Z190…226) và 2 pad sạc (X530…531, Y−110…−50 / +50…110, Z250…280) **không giao solid nào** trong dữ liệu part đo G3. Pad sạc X530…531 tiếp xúc **mặt** với pogo dock bắt đầu tại X531 — đây là tiếp xúc có chủ đích, không phải xuyên thể tích; phải xác nhận lại bằng exact interference docked ở G4-V (nếu kernel báo overlap thể tích thì xử lý như lỗi hình học/điều chỉnh reference, không bỏ qua).

**Nguyên tắc tuyến:** chỉ đi trong không gian tự do; không xuyên vỏ/nắp/shield, flail/belt/throw guard, track, pin/cell/tray; tránh nguồn nhiệt (heatsink/fan/ESC) và vùng kẹp bùn; ưu tiên corridor rail trái hiện có; nếu tuyến mới đi qua vách phải dừng tại volume connector/gland (không có solid tuyến xuyên vách). Các vị trí cửa/đường đi chính xác sẽ được @cad-fixer chốt trong G4-1 sau khi kiểm B-rep; bảng trên là **đề xuất kiến trúc**, mọi thay đổi so với bảng phải ghi trong manifest/báo cáo.

### 3.3 Phạm vi công việc G4-1 (đề xuất Task đầu tiên, mở sau khi @human duyệt)

1. Tạo module draft riêng `draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py` (không sửa baseline `cad/`; hạn chế sửa `narrow_frame_draft.py`, chỉ thêm import/lắp ghép tương tự G3).
2. Hiện thực D1–D5 đã duyệt: gỡ 4 bulkhead cũ và thay 2 tuyến harness cũ đang weighed bằng `g4_route_*` `material=None` (không xóa khỏi baseline/draft gốc; chỉ không lắp vào assembly narrow-frame, ghi manifest đủ nhãn cũ + mới), thêm connector/gland/route reference, pad sạc tham chiếu, ESC4 reserve (nếu duyệt D2).
3. Ghi manifest `g4_electrical_manifest.csv` (mọi part mới/bỏ/đổi tên, nhãn, loại, status, nguồn baseline/assumption, mass CAD, bucket reservation) và cập nhật `CAD_REPORT.md` mục GĐ4 (không ghi đè §37 lịch sử).
4. Rebuild nguội (invalidate cache, 0 hits), interference exact full + docked = 0, mass/CoG/delta so `0f6c21b`, kiểm khe E-stop/LIFT/camera/upper rails–pin/funnel–dock/belt–track box; xuất lại STEP/STL full + docked; commit nhỏ + push; bàn giao @verifier G4-V (không tự accept).
5. G4-2/G4-3 (nếu cần) chỉ là các vòng sửa theo G4-V hoặc hoàn thiện báo cáo/manifest; không mở sang GĐ5 khi G4-V chưa PASS.

### 3.4 Tiêu chí chấp nhận G4-V (đối chiếu checklist @verifier)

- `HEAD = origin/main`, worktree sạch; @verifier tự rebuild nguội cách ly, `misses>0, hits=0`.
- Interference exact B-rep full + docked: `findings=[]`, `overlaps=[]`, `unmeasured=[]`, `partial=false`; full `kept=0`; docked `kept` chỉ từ full cùng phiên.
- Manifest đầy đủ; mọi part mới có nhãn `g4_*`; 4 bulkhead cũ và 2 tuyến harness cũ được khai báo rõ bỏ/thay; part bảo vệ/baseline không đổi (đối chiếu `0f6c21b`).
- Mass CAD weighed **không tăng** do envelope `material=None`; ghi rõ delta (tối đa giảm 0,232891750 kg nếu bỏ đủ 4 bulkhead + 2 harness cũ); ESC4 allowance 0,25–0,50 kg tách riêng, không double-count; pin allowance 22,8–24,8 kg giữ nguyên và dự phóng được tính lại minh bạch.
- Clearance bảo toàn: upper rails–cell 28,5 mm ≥10; funnel–contact 3,000 mm; belt–track box 6,324 mm; camera pad/bracket Z596…603 không đổi; mast không xuyên bracket; E-stop/LIFT pad/eye không đổi; camera trước vẫn hướng +X.
- Export STEP/STL full+docked khớp commit; báo cáo §GĐ4, manifest, BOM cập nhật khớp; trạng thái `UNVERIFIED_CERT`/`PENDING_TEST`/`PROVISIONAL_DFM`/`HOLD`/`CLOSED` còn nguyên; không fake FEA/test.

## 4. Đặc tả GĐ5 — Hoàn thiện cơ khí prototype

### 4.1 Mục tiêu

- Bổ sung bracket/retention thực tế cho các part đã modeled (hộp G3, nắp, camera bracket/mast, E-stop/LIFT, kẹp harness G4, cụm pin/tray hiện có nếu thiếu fastener) và envelope `REFERENCE_ENVELOPE` cho phần còn trong reservation (motor track, belt, motor cắt, bearing, camera body/lens…).
- Tạo **BOM sơ bộ + DFM + hướng dẫn lắp riêng cho hình học GĐ3/GĐ4**; không sửa/đè 2 điểm HOLD baseline (neck 0,203 mm; K-factor guard ring) hay DFM baseline.
- Không sửa/thu nhỏ part bảo vệ; không hàn lên POM/PA6-GF mỏng; không dùng threadlock trên POM/PA6-GF.

### 4.2 Phạm vi đề nghị (G5-1..G5-3)

| Nhóm | Nội dung đề nghị | Nhãn / mass |
|---|---|---|
| Retention hộp G3 | Bao gồm: 6 standoff nhôm hiện có; bổ sung bu lông/nắp/long đen (vít nắp, long đen, đai ốc) và liên kết 5 mount pad xuống rail/crossmember nếu chưa có fastener; kiểm tra lỗ/khoảng hở trước khi thêm | Bracket/fastener thực modeled = `MODELED_ACTUAL` (vật liệu A2-70/SS304, nhôm G3 giữ nguyên); mass mới trừ vào bucket “fastener/retention hardware” trong 18,400–30,050 kg |
| Retention camera/E-stop/LIFT | Vít/đai ốc cố định bracket camera trước, bracket đỡ pad camera, chân E-stop, mắt nâng LIFT (nếu thiếu); giữ nguyên pad/mắt/vị trí | `MODELED_ACTUAL` nếu thực modeled; torque/ren/certificate là `DESIGN_ASSUMPTION`/`UNVERIFIED_CERT` |
| Retention harness G4 | Kẹp POM/SS304, đai giữ cáp, khoảng cách kẹp, service loop; không thay đổi tuyến G4 đã PASS nếu không có lý do | Kẹp thực modeled = `MODELED_ACTUAL`; mass trừ bucket hardware; kẹp POM không threadlock |
| Envelope motor track ×2 | Khối `REFERENCE_ENVELOPE` `material=None` tại vùng motor track/gearbox khi có đủ dữ liệu vendor; chưa có thì chỉ khai báo `RESERVATION_ONLY` trong manifest, không bịa hình học | Mass giữ bucket motor track 3,6–6,0 kg |
| Envelope belt/track | Belt nominal hiện có đã `material=None`; G5 rà nhãn `REFERENCE_ENVELOPE`/`RESERVATION_ONLY`, không tạo mass ảo | Bucket belt 10–14 kg giữ nguyên |
| Envelope motor cắt/bearing/camera | Chỉ thêm/chuẩn hóa envelope khi baseline chưa có hoặc chưa đủ; thân/lens camera tiếp tục `REFERENCE_ENVELOPE`, `material=None`; bearing/vòng bi và motor cắt chờ vendor | Motor cắt 0,8–1,5 kg; bearing 0,3–0,6 kg; camera trong bucket chung 18,400–30,050 — không double-count |
| BOM sơ bộ | File mới trong `draft/narrow-frame-inner-rails/` (ví dụ `gd3_gd4_bom.csv`): mọi part baseline/G3/G4/G5, vật liệu, mass hoặc reservation, fastener qty/standard assumption, ghi rõ draft/as-planned | Không phải as-built; mass CAD và reservation tách cột |
| DFM | File mới `DFM_gd3_gd4.md`: vật liệu/độ dày/bend relief/weld access/galvanic/coating/tolerance; giữ HOLD baseline; nêu câu hỏi xưởng | `PROVISIONAL_DFM`; không fake xưởng duyệt |
| Hướng dẫn lắp | File mới `ASSEMBLY_gd3_gd4.md`: trình tự, access, torque chỉ nêu nếu có nguồn hoặc `DESIGN_ASSUMPTION`; không threadlock trên POM/PA6-GF; service loop harness, E-stop/LIFT/camera; checkpoint kiểm tra | `PENDING_TEST` cho mọi thử vật lý |

### 4.3 Phương án retention đề nghị cho @human duyệt nhanh

| # | Vấn đề | Phương án đề nghị | Trade-off |
|---|---|---|---|
| E1 | Chưa có fastener cho nắp hộp G3 và mount pad | **Dùng vít A2-70/SS304 phổ thông theo cỡ baseline (M4 cho nắp/insert, M5/M6 cho pad/rail) + long đen/nyloc; ghi `DESIGN_ASSUMPTION` vì chưa có vendor; không threadlock trên POM/PA6-GF; chỉ threadlock ren kim loại** | Cần thử pull-out/ren/IP67 sau lắp; không khẳng định torque thật |
| E2 | Kẹp harness G4 | **POM hoặc SS304 kẹp cơ khí bằng bu lông/nyloc lên rail/outrigger, không dùng threadlock trên POM; khoảng kẹp 150–250 mm là `DESIGN_ASSUMPTION`** | Cần kiểm rung/lỏng/bán kính uốn thực tế; mass trừ bucket hardware |
| E3 | Envelope motor track/belt/motor cắt/bearing | **Không bịa hình học nếu thiếu dữ liệu vendor; dùng `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` có tên và trích đúng bucket** | Dự phóng G4 dự kiến high ~136,256 kg sau D1 full + allowance ESC4, biên +3,744 kg; nếu vendor vượt bucket phải báo overrun chờ @human, không ẩn |
| E4 | Vật liệu bracket mới | **A2-70/SS304 phổ thông cho bracket ẩm; nhôm G3 giữ nguyên; long đen/vật liệu cách điện tại ghép thép–nhôm** | Chưa có chứng nhận ăn mòn/độ bền; `UNVERIFIED_CERT` |

### 4.4 Tiêu chí chấp nhận G5-V

- Có manifest bracket/retention/envelope/fastener đầy đủ: nhãn, status, nguồn, part được giữ, cơ sở vật liệu/density, xử lý mass.
- Bracket/fastener thực modeled + gán vật liệu gọi `MODELED_ACTUAL`; envelope `material=None`; không sửa/thu nhỏ part bảo vệ; không hàn lên POM/PA6-GF mỏng.
- Bản đồ retention: part nào được giữ bởi bracket/gì, part nào còn thiếu/assumption; không tuyên bố đã kiểm vật lý.
- Mass: CAD weighed chỉ tăng do bracket/fastener thực modeled; trừ đúng bucket reservation tương ứng, ghi rõ; giữ pin allowance; tính lại low/high ≤140; nếu vượt 140 phải dừng xin @human, không ẩn.
- BOM/DFM/assembly sơ bộ khớp nhau và khớp model; HOLD baseline còn nguyên; G5-V chỉ PASS sau kiểm độc lập.

## 5. Đặc tả GĐ6 — Đóng gói prototype-ready

### 5.1 Điều kiện vào

- **G4-V và G5-V đã PASS trên ledger** tại đúng commit; spec/standard phản ánh phương án @human đã chọn + mọi assumption; không nhảy phase.
- Không có thay đổi CAD/geometry ngoài phạm vi đã duyệt; mọi thay đổi sau G5 phải qua change request.

### 5.2 Công việc đóng gói (G6-1..G6-2)

1. Rebuild nguội đúng commit cuối; exact interference B-rep full + docked = 0; diff bảo toàn so `0f6c21b`; đo lại clearance và mass/CoG cuối; kiểm tra upper rails–pin ≥10 mm, funnel–dock, belt–track box, camera pad/bracket, E-stop/LIFT, camera +X.
2. Xuất STEP/STL full + docked từ model rebuild; đối chiếu kích thước, số tam giác, `cad step inspect` (occurrences, mass, bounds, materials, unweighed, inverted); lưu log rebuild cuối.
3. Hoàn thiện báo cáo tổng hợp GĐ6 (nối tiếp `CAD_REPORT.md`, không ghi đè lịch sử): mass/CoG cuối, reservation + pin allowance minh bạch, low/high ≤140 hoặc overrun có đề xuất cắt giảm chờ @human; BOM/DFM/hướng dẫn lắp khớp nhau.
4. Danh sách câu hỏi kỹ sư/vendor còn mở: pin/BMS/fuse/contactor/busbar, FEA hàn/kết cấu, an toàn flail, kênh ESC/motor, connector/gland/IP, camera/LiDAR/RTK, sạc.
5. Báo cáo phải nói rõ: **hồ sơ prototype-ready đã kiểm CAD, không phải chứng nhận/sản xuất**; giữ `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM` / lô `HOLD` / gate `CLOSED`.
6. Bàn giao @verifier G6-V; **dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail**.

### 5.3 Tiêu chí chấp nhận G6-V

Theo checklist @verifier `message:86c41359-d023-4769-b04c-0b79a3659887`: G4-V/G5-V PASS; rebuild nguội; interference 0; diff bảo toàn; mass/CoG/reservation/pin allowance minh bạch; export khớp commit; báo cáo/BOM/DFM/assembly/spec/standard khớp; đủ câu hỏi kỹ sư/vendor; trạng thái và stop conditions còn nguyên; không fake FEA/test.

## 6. Danh sách câu hỏi cần kỹ sư/vendor xác nhận

> Tất cả mục dưới đây là **câu hỏi mở**, không phải thông số đã chốt. Câu trả lời phải bằng văn bản/datasheet có mã sản phẩm và phiên bản; khi có, cập nhật spec/standard + BOM + mass reservation.

### 6.1 Pin / BMS / fuse / contactor / busbar (kỹ sư điện + vendor pin)

1. Kiến trúc bảo vệ thực: BMS, fuse tổng 80 A (requirements §4.4) hay fuse 150 A DC trong khoang pin (CAD placeholder), contactor DC, cầu chì nhánh, pre-charge/anti-spark? Bộ nào nằm trong pack, bộ nào trong hộp G3?
2. BMS sense connector và 4 NTC: loại connector, số chân, vị trí cắm thật, chiều dài/dây sense; có cần module BMS riêng trong hộp G3 không (D3)?
3. Fuse/contactor: dòng định mức, điện áp DC, loại (AC/DC), kích thước thật, tổn thất nhiệt, khoảng cách cách ly, vị trí lắp và hướng đấu; contactor coil 24 V hay khác?
4. Busbar/terminal: tiết diện, vật liệu, mạ, mô-men siết, lực tiếp xúc, nhiệt độ cho phép; terminal block hiện tại có đủ 100 A không?
5. Giắc nguồn pin ≥100 A: mã connector, IP, nhiệt độ, chu kỳ cắm, vị trí/rãnh cáp; tuyến terminal block → hộp G3 dùng 6 AWG (baseline) hay tiết diện khác? Sụt áp cho phép?
6. Nguồn sạc: pad tiếp xúc (D5) hay giắc sạc riêng? Điện áp/dòng sạc CC/CV 8S LFP ≤29,2 V; bảo vệ đảo cực, quá áp, nhiệt; có cần contactor/relay sạc riêng không?
7. DC-DC 24→12/5 V: công suất, cầu chì nhánh, vị trí trong hộp G3; nguồn cho PC/sensor/camera/E-stop?
8. Yêu cầu cách điện, nối đất, chống ăn mòn điện hóa thép–nhôm, dòng rò, cầu chì bảo vệ dây (ampacity) theo tiêu chuẩn nào?

### 6.2 Motor / ESC / hộp điều khiển (vendor motor/ESC + kỹ sư điều khiển)

1. Số motor thực: 2 motor track + P4 + flail = 4 kênh? Có motor nào dùng chung driver 2 kênh không? Xác nhận D2 (3 hay 4 ESC).
2. Motor track: mã, công suất 250 W, điện áp 24 V, dòng đỉnh/liên tục, khung/gearbox, kích thước envelope, vị trí gắn, đầu connector, phanh điện từ; mass thật (bucket 3,6–6,0 kg).
3. Motor P4/flail: mã, dòng, connector, chiều dài cáp, bán kính uốn; motor P4 quay bao nhiêu độ, cần service loop/drag chain hay cáp mềm? Flail rung/va đập và bảo vệ cáp thế nào?
4. ESC/driver: kích thước, công suất, dòng, tản nhiệt (heatsink/fan/quạt trong G3 có đủ không), vị trí đặt, hướng gió, IP, EMI; 3 hay 4 khối?
5. PC/controller: công suất, nguồn vào, cổng camera/E-stop/IMU/RTK/CAN/Ethernet, vị trí connector thật so với placeholder G3; có cần thêm USB/service port?
6. Nhiệt: nhiệt độ vận hành ESC/PC/BMS, heatsink/fan lưu lượng, khoảng hở nhiệt; hiện chỉ là `UNVERIFIED_CERT`/`PENDING_TEST`.

### 6.3 Connector / gland / cách điện / sạc (vendor connector + kỹ sư điện)

1. Chọn connector/gland cho D4: chuẩn ren (M12/M16/M20…), số chân, dòng/áp, IP67/IP68, vật liệu (kim loại/nhựa), khóa cơ khí; có cần tách riêng power/signal/safety/charge không?
2. Cửa điện đáy hộp G3 (D4) có chấp nhận gland hướng xuống dưới không? Rủi ro nước/bùn, cần máng che hay đổi sang cửa bên?
3. Vị trí/kích thước lỗ khoét trên vỏ nhôm G3 và nắp: đường kính, dung sai, gioăng, vòng chống xoay, mô-men siết; có cần change request sửa module G3 không?
4. Đầu nối trong hộp G3 (X+ X370…398) hiện chỉ là volume; cần thay bằng connector thật hay giữ làm terminal block? Pinout sơ bộ cho power/signal/safety/camera/charge?
5. Cách ly tín hiệu an toàn với động lực, chống nhiễu EMI, nối đất shield, dây bọc/sống luồn, bảo vệ mép sắc; tiêu chuẩn nào được yêu cầu?
6. IP67/IP68: phương pháp test, áp suất/thời gian, nhiệt độ, rung; ai cấp biên bản?

### 6.4 Routing / cơ khí / FEA hàn–kết cấu (kỹ sư cơ khí + xưởng)

1. Bán kính uốn tối thiểu thực của cáp nguồn 6 AWG, cáp motor, cáp camera, cáp E-stop/signal; có cần bán kính ≥4×OD (baseline dock 220 V) hay theo datasheet cáp? Service loop P4/arm/flail bao nhiêu?
2. Điểm kẹp cáp: khoảng cách, vật liệu kẹp POM/SS304, mô-men siết, chống mài mòn, chống rung; có cần đệm cao su/lồng chống xoắn không?
3. Tuyến cáp tránh flail/belt/rotor/track/bùn thế nào; cần guard riêng, máng cáp, ống lồng hoặc cố định lên phần đứng yên? P4/flail rung bao nhiêu?
4. Kiểm khe tĩnh: tuyến mới với E-stop/LIFT/camera/guard/funnel/dock/pin; mục tiêu bao nhiêu mm là đủ (đề nghị tối thiểu 5 mm tĩnh, ≥10 mm với vùng nóng/chuyển động là `DESIGN_ASSUMPTION`, chờ xác nhận)?
5. FEA hàn/kết cấu: các mối hàn khung/tray/gusset/outrigger/P4 mount nào cần FEA mỏi/tĩnh? Tải trọng, chu kỳ, hệ số an toàn, tiêu chí chấp nhận? Baseline chỉ có FEA tĩnh 3g cũ, không phải chứng nhận; không được trích như đã đạt.
6. Vật liệu/DFM: dung sai laser/chấn, bán kính bẻ, khe hở hàn, lớp mạ kẽm, ăn mòn điện hóa, dung sai lỗ bắt vít; có giữ HOLD neck 0,203 mm / K-factor guard ring không?
7. Fastener: vật liệu A2-70/SS304, lớp hoàn thiện, kích thước M4/M5/M6/M8, mô-men siết, khóa ren (nyloc/threadlock trên kim loại; **cấm threadlock trên POM/PA6-GF**), chống tự tháo do rung; nhà cung cấp/chứng nhận?
8. Camera: FOV/che khuất, rung, IP, kích thước/vendor body/lens, vị trí connector/cáp; pad trên cột Z600…603 có dùng không? G4 chỉ là placeholder.

### 6.5 An toàn flail / E-stop / vận hành (kỹ sư an toàn + vendor thiết bị)

1. E-stop đôi 2NC: kiến trúc mạch an toàn (2 kênh, dual-channel monitoring, relay/contactor ngắt động lực), cấp độ hiệu năng PL/SIL mục tiêu, thời gian dừng, reset, kiểm chéo lỗi; hiện CAD chỉ có vỏ/khối connector, **chưa có mạch**.
2. Có cần E-stop thứ ba trên remote/dock hay không? E-stop cắt động lực motor nào (track/cắt/flail), có giữ phanh không?
3. Flail: vành chắn, máng xả, khóa bảo trì, cảm biến lưỡi/nắp, chống mở khi quay; FEA/vật liệu/độ bền mối hàn; vùng cấm và khoảng cách an toàn; tiêu chuẩn nào cần?
4. LIFT: 4 eye M8 chịu tải bao nhiêu, hệ số an toàn, chứng nhận eye/stud, mô-men siết, kiểm tra định kỳ; có cần cơ cấu khóa khi nâng không?
5. Chế độ bảo trì/LOTO, bảo vệ quá tải, phát hiện va chạm/nghiêng/mất tín hiệu, dừng khẩn cấp khi sạc; các yêu cầu này đang `UNVERIFIED_CERT`/`PENDING_TEST`.
6. Tiêu chuẩn viện dẫn (ví dụ IEC/ISO/ANSI) nào thực sự áp dụng cho thị trường mục tiêu? Team không tự tuyên bố tuân thủ; cần kỹ sư an toàn/chứng nhận xác nhận.

### 6.6 Câu hỏi chốt cho @human (chỉ cần trả lời ngắn)

1. Duyệt D1–D6 như phương án đề nghị, hay đổi phương án nào?
2. Duyệt E1–E4 cho GĐ5 (fastener/kẹp phổ thông `DESIGN_ASSUMPTION`, envelope giữ `material=None`, trừ reservation khi modeled)?
3. Xác nhận GĐ4 chỉ làm D1–D5 và để LiDAR/RTK/body ngoài phạm vi (D6), hay muốn bổ sung envelope LiDAR/RTK/camera pad ngay?
4. Sau khi duyệt, @cad-fixer mở Task G4-1 và bắt đầu triển khai; @verifier kiểm G4-V trước khi sang GĐ5.

---

**Truy vết nguồn:** `draft/narrow-frame-inner-rails/CAD_REPORT.md` §37 (GĐ3), §36.6 (GĐ2-d-2); `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`; `draft/narrow-frame-inner-rails/cad/narrow_frame_control_box_g3.py`; `draft/sensor-harness-estop/cad/sensor_estop_draft.py`; `cad/parts/p6_control_box.py`; `cad/assemblies/p6_robot.py`; `cad/parts/p4_light_params.py`; `draft/rear-cutter-flail/cad/rear_cutter_flail_draft.py`; `docs/requirements.md` §4.4–§4.7, §5; `docs/system-design.md` §3.7–§3.8; `bom/p6_fasteners_threadlock.csv`; `docs/mechanical/p6-control-box-details.md`; `docs/status-label-register.md`.
