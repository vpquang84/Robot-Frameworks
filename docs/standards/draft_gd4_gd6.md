# Chuẩn GĐ4–GĐ6 — điện, fastener, an toàn, routing (narrow-frame)

| Mục | Giá trị |
|---|---|
| Trạng thái | **ĐÃ DUYỆT D1–D6/E1–E4** theo @human `message:feb91692-f703-4a31-9de2-f09320c34587` lúc 2027-01-02T10:20:01+08:00; khung làm việc đã duyệt, không phải chứng nhận tuân thủ |
| Ngày soạn / duyệt | 2027-01-02 (giờ máy +07:00) |
| Người soạn | @cad-fixer (theo `message:fe6780b1-1467-4111-aa3c-486ac666baea`) |
| Baseline kỹ thuật | `0f6c21becfcda24f7be6063c1c3dcba40e277a21` (G3-V PASS) |
| Đặc tả kèm theo | [`docs/spec_gd4_gd6.md`](../spec_gd4_gd6.md) — cùng trạng thái đã duyệt |
| Phạm vi áp dụng | GĐ4 (tuyến điện CAD), GĐ5 (bracket/retention/envelope/BOM/DFM/assembly), GĐ6 (đóng gói prototype-ready) |

> **Nguyên tắc thứ bậc:** `docs/requirements.md`, `docs/status-label-register.md`, `docs/system-design.md`, `docs/mechanical/p6-control-box-details.md`, `bom/p6_fasteners_threadlock.csv`, `CAD_REPORT.md` §36.6/§37 và baseline `cad/` là nguồn gốc. Tài liệu này chỉ **đề xuất cách làm nháp** cho phần chưa có baseline/vendor; khi mâu thuẫn, baseline/thông số vendor đã được @human duyệt thắng. Không có nội dung nào ở đây được trích dẫn như chứng nhận FAT/IP/PL/SIL hay kết quả thử nghiệm.

## 1. Hệ nhãn bắt buộc

| Nhãn | Ý nghĩa trong GĐ4–GĐ6 | Quy tắc kiểm |
|---|---|---|
| `MODELED_ACTUAL` | Solid có thật trong model rebuild, vật liệu gán hợp lệ theo baseline/vendor đã duyệt | Chỉ phần này được tính vào CAD weighed mass; nếu vật liệu là giả định chưa duyệt thì không gọi `MODELED_ACTUAL` |
| `REFERENCE_ENVELOPE` | Volume/centerline/connector/gland/khối đặt chỗ, **không phải** dây, tiết diện, connector hay motor thật | Bắt buộc `material=None` → CAD mass 0; nhãn `g4_*`/`g5_*`; mass nằm trong reservation/assumption, không trình bày như mass đo |
| `RESERVATION_ONLY` | Chưa dựng hình; chỉ nằm trong bucket reservation có tên | Không có CAD part; không double-count; trích đúng bucket trong `CAD_REPORT.md` §37.3 |
| `DESIGN_ASSUMPTION` / `ASSUMPTION` | Giá trị/chuẩn/đề xuất phổ thông chưa có vendor/kỹ sư xác nhận | Ghi câu hỏi + người/vai trò xác nhận; không trích như đã đo/chứng nhận |
| `PROVISIONAL_DFM` | Hình học/guidance tạm cho DFM/gia công mẫu | Không ghi đè baseline, không đóng HOLD xưởng |
| `UNVERIFIED_CERT` | Kết cấu/điện/an toàn/chứng nhận chưa được chứng minh | Không ghi PASS, không thay FEA/thử nghiệm |
| `PENDING_TEST` | Chức năng/thông số chưa có dữ liệu đo thực nghiệm | Mọi thử vật lý/rung/IP/nhiệt/FAT đều giữ nhãn này đến khi có biên bản |

**Không có nhãn nào đồng nghĩa “đã đạt”.** Trạng thái dự án giữ nguyên: lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`, mọi sửa đổi chỉ nằm trong draft narrow-frame, **không sửa baseline `cad/`**.

## 2. Chuẩn điện (đề xuất nháp)

### 2.1 Nguồn và bus — lấy từ baseline, không tự đổi

| Hạng mục | Giá trị baseline | Trạng thái / nguồn |
|---|---|---|
| Pin | 1 module 8S LFP 100 Ah, 25,6 V danh định, đầy 29,2 V, ~2,56 kWh | Yêu cầu đã chốt `docs/requirements.md` §4.4; CAD cell block là `material=None`, pin allowance 22,8–24,8 kg |
| Điện áp hệ thống | **24 V trực tiếp** (8S LFP) | `requirements.md` §4.4 |
| Dây nguồn chính | **6 AWG** (baseline yêu cầu) | `requirements.md` §4.4; tuyến G4 chỉ là `REFERENCE_ENVELOPE`, không gọi tiết diện thật |
| Cầu chì tổng | **80 A** (yêu cầu); CAD có placeholder `fuse 150 A DC` trong khoang pin | Mâu thuẫn tiềm ẩn cần kỹ sư chốt — xem §2.4 |
| Giắc nguồn pin | Công nghiệp, chống nước, ≥100 A | `requirements.md` §4.4; chưa có vendor |
| DC-DC | 24 V → 12 V/5 V cho máy tính/cảm biến | `requirements.md` §5; chưa có khối/model riêng |
| Cầu chì nhánh | Có, cho các nhánh tải | `requirements.md` §5; chưa có trị số/chủng loại |

### 2.2 Phương án kết nối và mass (D1–D5 trong spec)

| # | Phương án đề nghị | Phương án khác | Kết luận nháp |
|---|---|---|---|
| E-D1 | Dùng `REFERENCE_ENVELOPE` cho connector/gland/centerline G4, `material=None`; mass dây/connector vẫn trong bucket **18,400–30,050 kg** (harness/connector/camera/fastener/retention…), trừ dòng allowance ESC4 riêng nếu D2 duyệt | Gán vật liệu rubber/brass cho tuyến để “có mass” | Chọn A: không fake mass; CAD weighed không tăng do envelope; D1 còn làm giảm weighed phần bulkhead/harness cũ; pin allowance không đổi |
| E-D2 | Kết nối nguồn 24 V sau bảo vệ pack (terminal block khoang pin) → cửa điện hộp G3; không đấu nối tiếp BMS/fuse/contactor pack với placeholder G3 khi chưa có kiến trúc | Đấu cả hai bộ nối tiếp; hoặc dời bảo vệ vào G3 | Chọn A; chờ kỹ sư chốt kiến trúc bảo vệ |
| E-D3 | Tách nhóm tuyến: (a) nguồn 24 V, (b) motor công suất, (c) signal/sense/camera, (d) vòng an toàn E-stop, (e) sạc; dùng connector/gland riêng hoặc multi-pin có chia khoang | Một bó duy nhất cho tất cả | Chọn A nếu vendor không giới hạn; nếu không đủ cửa, dùng multi-pin có chia khoang và ghi rõ pinout là `DESIGN_ASSUMPTION` |
| E-D4 | Pad sạc robot khôi phục theo baseline P5 dạng `REFERENCE_ENVELOPE`, đường sạc riêng về hộp | Không có pad sạc; hoặc sạc qua giắc rời | Chọn A; điện áp/dòng/pinout chờ kỹ sư |
| E-D5 | ESC thứ tư dạng envelope dự phòng trong G3 nếu 4 motor độc lập; kèm allowance riêng **0,25–0,50 kg** `DESIGN_ASSUMPTION` (không nằm trong internals 1,0–2,0 của 3 ESC cũ) | 3 ESC với giả định 1 driver 2 kênh | Chọn A tạm; vendor xác nhận sẽ bỏ hoặc giữ; có datasheet thì thay allowance bằng mass thực |

### 2.3 Quy tắc tuyến cáp/centerline (GĐ4)

1. **Chỉ vào hộp qua volume connector/gland:** centerline dừng tại mặt ngoài connector; không có solid tuyến xuyên vỏ nhôm, shield thép, nắp hoặc bracket. Connector volume áp mặt ngoài/mặt trong, không cắt vỏ trong GĐ4.
2. **Không đi qua vùng cấm:** pin/cell/tray/end plate/gusset, flail/rotor/belt/throw guard, track/belt/bánh, khe funnel–dock, vùng kẹp bùn, cạnh sắc, nguồn nhiệt (heatsink/fan/ESC). Giữ khe tĩnh tối thiểu **5 mm** với kết cấu và **≥10 mm** với vùng nóng/chuyển động là `DESIGN_ASSUMPTION` đề nghị, chưa phải tiêu chuẩn đã duyệt; mọi khe phải đo lại bằng B-rep sau rebuild.
3. **Tách nguồn/động lực và tín hiệu:** không đi chung máng với nguồn nếu chưa có đánh giá nhiễu/EMI; bó 24 V chính và bó motor đi riêng khỏi signal/camera/E-stop nếu bố trí cho phép. Khoảng cách tách tối thiểu chưa có baseline → `DESIGN_ASSUMPTION` + câu hỏi kỹ sư.
4. **Bán kính uốn và service loop:** baseline chỉ có ghi chú tham khảo ~4×OD cho cáp dock 220 V; **không áp dụng máy móc cho cáp mới**. Mọi bán kính uốn, chiều dài service loop, vị trí/khoảng cách kẹp của GĐ4 là `DESIGN_ASSUMPTION`, cần datasheet cáp/vendor motor. P4/flail cần service loop cho chuyển động/rung — biên độ và tuổi thọ cáp là `PENDING_TEST`.
5. **Kẹp cáp:** ưu tiên tận dụng kẹp POM + trụ SS304 hiện có trên rail trái nếu tuyến mới đi đúng corridor; kẹp mới nếu cần là POM/SS304, cố định cơ khí, **không threadlock trên POM/PA6-GF**. Kẹp không được làm giảm khe tĩnh tới LIFT/E-stop/guard/track.
6. **E-stop:** đôi E-stop 2NC tại (490, ±360) giữ nguyên vị trí/pad/guard; tuyến vòng an toàn là reference, đi tách khỏi động lực nếu có thể. Không mô tả tiếp điểm thật/PL/SIL; mạch an toàn cụ thể chờ kỹ sư an toàn.
7. **Camera:** camera trước G3 giữ nguyên bracket/body/lens placeholder và hướng +X; cáp đi ngoài bracket, không xuyên bracket hoặc thân camera; uốn cong thoát sau thân camera là `DESIGN_ASSUMPTION`. Pad Z600…603 trên cột không có camera/cáp trong GĐ4 (D6).
8. **LIFT:** 4 mắt nâng là điểm cơ khí, không phải thiết bị điện; không thêm dây/actuator LIFT. Kiểm khe tuyến mới với eye LIFT ≥9–10 mm như baseline (đo lại bằng B-rep).
9. **Sạc:** robot chỉ sạc khi đã dừng cắt/gập tay đòn theo yêu cầu an toàn; pad/đường sạc tách khỏi đường động lực cắt; nguồn 220 V chỉ phía dock, không đưa 220 V vào robot. Điện áp/dòng sạc và bảo vệ là câu hỏi kỹ sư.
10. **Ghi nhãn part:** mọi tuyến `g4_route_<tên>_REFERENCE`; connector/gland `g4_conn_<tên>_REFERENCE`; envelope khác `g4_env_*`; tất cả `material=None`, trừ bracket/kẹp thực modeled ở GĐ5.

### 2.4 Câu hỏi kỹ sư bắt buộc cho điện (chưa được trả lời)

- Kiến trúc BMS/fuse/contactor/busbar/terminal: vị trí, trị số, dòng cắt, pre-charge, phối hợp bảo vệ (80 A tổng so với placeholder 150 A DC, cầu chì nhánh, DC-DC, contactor coil).
- Tiết diện/dòng cho từng nhánh (6 AWG cho nguồn chính; motor track/P4/flail; sạc; signal) — GĐ4 **không tự gán**.
- Pinout, số chân, loại connector/gland, chuẩn ren, IP, dòng/áp, vật liệu, khóa cơ khí.
- Bán kính uốn/service loop, chiều dài cáp, vị trí kẹp, chống nhiễu/EMI, nối đất/shield, bảo vệ mép sắc.
- Có được khoét lỗ trên vỏ G3/nắp/shield không; nếu có, đường kính/dung sai/gioăng/mô-men và change request tương ứng.

## 3. Chuẩn fastener và retention (đề xuất nháp)

### 3.1 Nguyên tắc lấy từ baseline

| Quy tắc baseline | Nguồn | Áp dụng GĐ4–GĐ6 |
|---|---|---|
| Ốc inox 304/A2-70 cho kết cấu ẩm; SS400/SS304 cho kết cấu; UHMWPE/POM cho chi tiết mòn | `requirements.md` §4.7; `bom/p6_fasteners_threadlock.csv` | Dùng A2-70/SS304 cho fastener bracket/kẹp mới; nhôm G3 giữ nguyên |
| **Cấm threadlock trên POM/PA6-GF/POM threads** | `status-label-register.md`; `bom/p6_fasteners_threadlock.csv`; `p6-control-box-details.md` | Chỉ khóa cơ khí/nyloc/bu lông/ren kim loại; tuyệt đối không Loctite 243 trên POM/PA6-GF |
| Threadlock loại medium (Loctite 243) chỉ trên ren kim loại không phải pivot | `bom/p6_fasteners_threadlock.csv` | `DESIGN_ASSUMPTION` cho bracket kim loại mới; không dùng cho pivot/khớp động |
| Long đen/vật liệu cách điện tại mối ghép thép–nhôm | `requirements.md` §4.5 | Bắt buộc đề xuất tại chân pad nhôm G3/nắp; kiểm ăn mòn điện hóa |
| M4×16 A2-70 + long đen cho nắp/cold plate baseline, torque 1,0–1,2 N·m ban đầu | `p6-control-box-details.md`; `bom/p6_fasteners_threadlock.csv` | Chỉ là tham khảo cho hộp G3 mới; cần thử pull-out/kiểm gasket, không khẳng định đạt |
| Fastener/threadlock allowance 0,9 kg + misc seals/inserts/consumables 0,6 kg trong baseline budget | `bom/p6_bom_mass_budget.csv` | Không tự thay đổi; mọi fastener mới modeled phải trừ vào bucket reservation “fastener/retention hardware” trong 18,400–30,050 kg |

### 3.2 Đề xuất cho bracket/retention GĐ5

| Hạng mục | Đề xuất nháp | Trạng thái |
|---|---|---|
| Vít nắp hộp G3 | A2-70/SS304 M4 phổ thông + long đen, siết qua standoff nhôm hoặc insert; số lượng/vị trí chờ CAD G5; không tự khoét nắp nếu chưa duyệt | `DESIGN_ASSUMPTION`; torque/insert pull-out `PENDING_TEST` |
| Liên kết mount pad G3 xuống upper rail/crossmember | Bu lông A2-70 M5/M6 + long đen/nyloc (hoặc ren trong pad nếu đủ dày); kiểm khe với cradle/rail trước khi thêm; không hàn lên nhôm 2 mm nếu chưa có quy trình | `DESIGN_ASSUMPTION`; FEA/kiểm rung `UNVERIFIED_CERT`/`PENDING_TEST` |
| Bracket/kệ camera | Giữ bracket SS304 5 mm hiện có; fastener A2-70 M4/M5 vào bracket/hộp; cáp camera kẹp POM hoặc đai mềm, không threadlock POM | `MODELED_ACTUAL` nếu bracket/vít thực modeled; FOV/rung `PENDING_TEST` |
| E-stop/LIFT | E-stop base SS304 bắt xuống shelf bằng M5 A2-70 + long đen/nyloc; LIFT pad/eye giữ nguyên, fastener cơ khí M8 theo baseline; không tự chế chứng nhận eye | `MODELED_ACTUAL` cho vít modeled; tải nâng/chứng nhận `UNVERIFIED_CERT`/`PENDING_TEST` |
| Kẹp harness G4 | POM/SS304 kẹp cơ khí bằng bu lông+nyloc hoặc vít vào ren kim loại; khoảng cách kẹp đề xuất 150–250 mm là `DESIGN_ASSUMPTION`; tránh kẹp làm bẹp cáp | `MODELED_ACTUAL` nếu modeled; độ bền rung/bán kính uốn `PENDING_TEST` |
| Envelope motor track/belt/motor cắt/bearing/camera | Giữ `material=None`; chỉ thêm khi có đủ tham chiếu kích thước; không lấy thể tích × density giả định làm mass thật; mass ở bucket reservation tương ứng | `REFERENCE_ENVELOPE` / `RESERVATION_ONLY` |

### 3.3 Quy tắc mass và không double-count

1. **CAD weighed** chỉ gồm solid có vật liệu hợp lệ. Envelope/centerline/connector G4, camera body/lens, cell block, placeholder internals… là `material=None` → CAD mass 0, không được báo như mass đo.
2. **Reservation nền giữ nguyên:** tổng 23,632323–36,982323 kg, gồm control-box delta 5,085573–6,085573; bảo vệ điện tử 0,14675–0,84675; bucket chung 18,400–30,050 (motor track 3,6–6,0; belt 10–14; motor cắt 0,8–1,5; bearing 0,3–0,6; camera/harness/connector/fastener/retention… phần còn lại). Pin allowance 22,8–24,8 kg tách riêng, không đổi.
3. **Khi GĐ5 thêm bracket/fastener thực modeled:** mass CAD tăng đúng phần đó; đồng thời trừ cùng phần trong bucket “fastener/retention hardware” (hoặc bucket tương ứng) để tổng dự phóng không đổi nếu vẫn trong bucket. Nếu vượt bucket high hoặc dự phóng high >140 kg: ghi overrun + đề xuất cắt giảm, dừng chờ @human, không ẩn.
4. **Khi GĐ4 gỡ 4 bulkhead cũ + thay 2 harness cũ (D1 full):** CAD weighed giảm **0,232891750 kg** = bulkhead brass 0,066117959 + harness 24 V/nhánh 0,100701404 + harness signal 0,066072387 (đều đang weighed, theo đối chiếu @verifier trên dữ liệu G3). Manifest phải liệt kê đủ 4 bulkhead + 2 nhãn harness cũ, nhãn `g4_route_*` mới và delta. Nếu giữ harness cũ: chỉ giảm 0,066117959 kg, phải kiểm interference/đầu nối và ghi rõ không đạt “tuyến bắt đầu tại connector hộp”.
5. **ESC4 (D2):** envelope `material=None` → CAD mass 0; nhưng để hardware không vô chủ, thêm dòng allowance riêng **0,25–0,50 kg** `DESIGN_ASSUMPTION` ngoài bucket internals 1,0–2,0 và ngoài bucket 18,400–30,050. Reservation G4 dự kiến **23,882323–37,482323 kg**; dự phóng cùng D1 full **120,655584–136,255584 kg**, biên **+19,344416 / +3,744416 kg**. Nếu vendor chỉ cần 3 kênh: bỏ dòng allowance; nếu vendor có mass thực: thay allowance bằng số đó; nếu high vượt 140 kg: overrun + chờ @human.
6. Mọi thay đổi mass/CoG/dự phóng phải được tính lại sau rebuild nguội; không chép số cũ cho commit mới. Các số D1/D2 ở trên là dự kiến trước rebuild, không phải mass đo G4.

## 4. Chuẩn an toàn (đề xuất nháp — không phải chứng nhận)

### 4.1 Nguyên tắc bất biến

- Lưỡi luôn được che kín; robot dừng khi mất tín hiệu/va chạm/nghiêng; phanh E-brake khi mất điện; khóa bảo trì; không cắt khi nắp mở/đang sạc (`requirements.md` §5).
- E-stop cắt động lực; đôi E-stop tại hai phía là 2NC trong danh nghĩa CAD nhưng **chưa có mạch điện thực**. Kiến trúc 2 kênh/giám sát lỗi/ngắt contactor/phanh/thời gian dừng/thử nghiệm là câu hỏi kỹ sư an toàn, **không tự nhận PL/SIL**.
- Cảm biến/bumper/LiDAR/camera bổ sung an toàn chưa có trong CAD narrow-frame (LiDAR/RTK bị lọc; camera trước là placeholder). Không tuyên bố đã có phát hiện vật cản/chứng nhận an toàn.
- Flail: vành chắn/máng xả/khóa bảo trì/cảm biến nắp/thử nghiệm an toàn vẫn `UNVERIFIED_CERT`/`PENDING_TEST`; không chạy flail, không cấp điện pin trong GĐ4–GĐ6.
- LIFT: eye M8/stud chỉ `MODELED_ACTUAL` hình học, chưa có chứng nhận tải nâng; không dùng để nâng thật khi chưa có kiểm định.

### 4.2 Đề xuất kiến trúc an toàn để kỹ sư xác nhận

| # | Phương án nháp | Trade-off | Trạng thái |
|---|---|---|---|
| S1 | Vòng E-stop 2 kênh độc lập (2NC mỗi trạm, nối chuỗi/giám sát chéo) → relay an toàn/contactor ngắt bus động lực motor track/cắt/flail; có reset thủ công | Đúng hướng tiêu chuẩn an toàn máy nhưng cần kỹ sư chọn PL/SIL, relay, giám sát chéo, kiểm lỗi | `DESIGN_ASSUMPTION` / `UNVERIFIED_CERT` |
| S2 | E-stop chỉ ngắt tín hiệu điều khiển ESC, không ngắt contactor | Rẻ/đơn giản nhưng không đảm bảo ngắt động lực khi ESC lỗi; không khuyến nghị | Chỉ ghi để so sánh |
| S3 | Chỉ 1 kênh NC + phần mềm giám sát | Không đạt khái niệm 2 kênh cho tình huống nguy hiểm; không khuyến nghị | Chỉ ghi để so sánh |

**Đề nghị chọn S1 làm mục tiêu thiết kế nháp**, nhưng không khẳng định đạt bất kỳ cấp PL/SIL nào cho đến khi kỹ sư an toàn/chứng nhận xác nhận và có test thực tế.

### 4.3 Câu hỏi an toàn mở

- Mục tiêu PL/SIL/thị trường; tiêu chuẩn viện dẫn thực tế (IEC/ISO/ANSI/UL…) do ai xác nhận?
- Sơ đồ E-stop, relay an toàn, contactor ngắt bus nào, thời gian dừng, phanh, reset, kiểm chéo lỗi, kẹp dây, LOTO.
- Bảo vệ flail: khóa cơ khí khi mở guard/nắp, cảm biến tốc độ/lưỡi, phanh khi mất điện, khoảng dừng an toàn, kiểm mòn/lỏng flail, FEA/vật liệu mối hàn.
- Kiểm nâng LIFT: tải trọng, hệ số an toàn, chứng nhận eye/stud, mô-men siết, kiểm định định kỳ.
- Test plan/bằng chứng: ai chạy, thiết bị đo, biên bản nào; cho đến lúc đó mọi mục là `PENDING_TEST`.

## 5. Chuẩn DFM / BOM / hướng dẫn lắp (đề xuất nháp)

### 5.1 DFM

- Giữ nguyên 2 điểm HOLD baseline: track frame neck 0,203 mm (ARC #30) và guard ring K-factor/springback 988,03 vs 986,4 mm; không tự sửa/xóa trong GĐ4–GĐ6.
- Vật liệu/dung sai đề xuất cho chi tiết mới: SS304/A2-70 cho ẩm, thép mạ kẽm DX51D nơi baseline dùng, nhôm G3 giữ nguyên; dung sai laser/chấn, bán kính bẻ, khe hở hàn, lớp mạ, ăn mòn điện hóa thép–nhôm, lắp ghép, lỗ bắt vít phải ghi `PROVISIONAL_DFM` + câu hỏi xưởng.
- Không tự sửa geometry baseline để “cho dễ gia công”; nếu cần sửa, tạo change request riêng kèm ảnh hưởng mass/clearance.

### 5.2 BOM sơ bộ (draft/as-planned)

- Cột tối thiểu: `item`, `part_label`, `assembly`, `qty`, `material/spec`, `process`, `mass_CAD_kg`, `reservation_low_kg`, `reservation_high_kg`, `status_label`, `source/assumption`.
- Phân biệt rõ part baseline/G3 đã cân, part G4 `REFERENCE_ENVELOPE` (mass 0 CAD), part G5 `MODELED_ACTUAL`, part `RESERVATION_ONLY`; fastener ghi qty/standard `DESIGN_ASSUMPTION`, không bịa mã vendor/chứng nhận.
- Tổng BOM phải khớp `CAD_REPORT.md` (CAD + reservation + pin allowance); không được ghi as-built.

### 5.3 Hướng dẫn lắp (draft)

- Trình tự lắp cụm track/khung → tray/pin (không cấp điện) → hộp G3 → camera/E-stop/LIFT → harness G4 → kẹp/retention G5; trình tự thực tế phụ thuộc @human/verifier duyệt.
- Access/tool/ren, mô-men siết chỉ nêu nếu có nguồn baseline/vendor; nếu đề xuất phổ thông phải ghi `DESIGN_ASSUMPTION`.
- **Không dùng threadlock trên POM/PA6-GF**; chỉ nyloc/bu lông/ren kim loại cho kẹp POM.
- Service loop/không kéo căng cáp; kiểm khe E-stop/LIFT/camera/guard; checkpoint trước khi đóng nắp/cấp điện; mọi thử vật lý `PENDING_TEST`.
- Dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail; lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`.

## 6. Kiểm chứng, bằng chứng và gate

1. **G4-V/G5-V/G6-V** do @verifier kiểm độc lập theo checklist `message:86c41359-d023-4769-b04c-0b79a3659887`; @cad-fixer không tự accept. GĐ sau chỉ mở khi gate trước PASS trên ledger.
2. Mỗi vòng: commit nhỏ + push; @verifier rebuild nguội worktree sạch, engine/state/cache/port cách ly, `misses>0, hits=0`; interference exact B-rep full + docked: `findings=[]`, `overlaps=[]`, `unmeasured=[]`, `partial=false`; full `kept=0`; docked `kept` chỉ từ full cùng phiên.
3. Hồ sơ phải có: manifest part thêm/bỏ/đổi tên; mass/CoG engine + leaf; delta so `0f6c21b`; reservation/pin allowance/dự phóng; bảo toàn gusset/tray/end plate/gusset GĐ2/cell block/rails/floor bay/funnel-dock/guard/belt-track box/camera pad-bracket; export STEP/STL full+docked khớp commit.
4. Không nhận envelope là dây/connector thật; không nhận FEA tĩnh cũ là chứng nhận mỏi; không tạo CSV test giả; mọi trạng thái `UNVERIFIED_CERT`/`PENDING_TEST`/`PROVISIONAL_DFM`/`HOLD`/`CLOSED` giữ nguyên.
5. Nếu có FAIL: dừng phase, trả bằng chứng chặn cho @cad-fixer; không nhảy phase, không tự sửa tài liệu của verifier.

## 7. Bảng quyết định đã duyệt (D1–D6/E1–E4)

| Mã | Nội dung cần duyệt | Mặc định nếu @human chỉ nói “duyệt” |
|---|---|---|
| D1 | Gỡ 4 bulkhead M12 cũ + thay 2 harness cũ bằng tuyến connector hộp G3; giảm weighed tối đa 0,232891750 kg | Đồng ý |
| D2 | Thêm ESC thứ tư dạng `REFERENCE_ENVELOPE` trong G3 + allowance riêng 0,25–0,50 kg `DESIGN_ASSUMPTION` | Đồng ý (chờ vendor xác nhận 3 hay 4 kênh) |
| D3 | Khoang pin giữ bảo vệ pack; placeholder BMS/fuse/contactor G3 chưa đấu dây | Đồng ý |
| D4 | Cửa X+ cho power/signal hiện có + cửa đáy cho nguồn pin, không khoét vỏ CAD | Đồng ý |
| D5 | Khôi phục 2 pad sạc robot dạng `REFERENCE_ENVELOPE` | Đồng ý |
| D6 | Không thêm LiDAR/RTK/camera pad trong GĐ4 | Đồng ý; nêu nếu muốn bổ sung |
| E1–E4 | Fastener/kẹp phổ thông `DESIGN_ASSUMPTION`; envelope `material=None`; trừ reservation khi modeled | Đồng ý |

**@human đã duyệt D1–D6/E1–E4** tại `message:feb91692-f703-4a31-9de2-f09320c34587` (2027-01-02T10:20:01+08:00). @cad-fixer cập nhật trạng thái 2 file thành “đã duyệt”, mở Task G4-1 (project owner), claim và triển khai theo WIP=1; @verifier mở Task gate thay thế và kiểm G4-V độc lập trước khi sang GĐ5.

---

**Tài liệu tham chiếu baseline (không sửa):** `docs/requirements.md` §4.4–§4.7, §5; `docs/status-label-register.md`; `docs/system-design.md` §3.7–§3.8; `docs/mechanical/p6-control-box-details.md`; `docs/mechanical/p6-assembly.md`; `bom/p6_fasteners_threadlock.csv`; `bom/p6_bom_mass_budget.csv`; `draft/narrow-frame-inner-rails/CAD_REPORT.md` §36.6, §37; `draft/narrow-frame-inner-rails/rebuild_gd3.log`; `draft/narrow-frame-inner-rails/g3_control_box_bom.csv`; `draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`; `draft/narrow-frame-inner-rails/cad/narrow_frame_control_box_g3.py`; `draft/sensor-harness-estop/cad/sensor_estop_draft.py`; `cad/parts/p6_control_box.py`; `cad/assemblies/p6_robot.py`; `cad/parts/p4_light_params.py`; `draft/rear-cutter-flail/cad/rear_cutter_flail_draft.py`.
