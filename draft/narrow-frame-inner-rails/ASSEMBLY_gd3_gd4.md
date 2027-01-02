# Hướng dẫn lắp GĐ3–GĐ5 — narrow-frame prototype-ready (bản nháp / as-planned)

> Trạng thái: **`PENDING_TEST`** — quy trình nháp cho prototype, chưa được xưởng/verifier phê duyệt, không phải as-built. Torque/ren/insert/standard part chỉ là **`DESIGN_ASSUMPTION`** trừ khi trích nguồn baseline; không có chứng nhận an toàn/FEA/thử vật lý. **Dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail.** Lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`.
>
> **Đính chính G5-2 (2027-01-02):** long đen nắp M4 trong CAD là **OD9/ID4,4 × 0,8** (bản G5-1 ghi nhầm ID2,2); làm rõ long đen bracket camera ở X405,0–405,8 và đầu vít ở X405,8–409,3. Không đổi geometry/export; xem `CAD_REPORT.md` §40.

## 1. An toàn và điều kiện tiên quyết

- Không lắp pin thật, không cấp điện, không chạy motor/flail trong GĐ5/GĐ6.
- Kiểm CAD/commit đúng bản phát hành: `CAD_REPORT.md` §37 (G3), §38 (G4-2), §39 (G5-1); export STEP/STL full+docked khớp commit.
- Không dùng dung môi/threadlock trên POM/PA6-GF. Không hàn lên POM/PA6-GF mỏng. Chỉ khóa cơ khí bằng nyloc/bu lông/ren kim loại; threadlock medium (Loctite 243 hoặc tương đương) chỉ trên ren kim loại không phải pivot, và chỉ khi được duyệt.
- Dụng cụ cần (đề xuất): hex key cho socket head M3/M4/M5, tuýp/lực kế mô-men nhỏ, kìm, đồng hồ khe, marker kiểm dấu siết, đồ gá mềm/orbital cho cáp.
- Kiểm tra tất cả cạnh cắt/bavia trước khi lắp; đeo găng khi xử lý tấm mỏng.

## 2. Bản đồ retention G5 (hardware mới modeled)

| Nhóm | Hardware G5 | Vị trí / vị trí chạm mặt | Ghi chú lắp |
|---|---|---|---|
| Nắp hộp G3 | 6 × M4 A2-70 socket head + long đen OD9/ID4,4 × 0,8 (12 part) | Trên nắp Z413, tâm Y=70, X=−180,−70,40,150,260,350 (đồng trục 6 standoff) | Long đen chạm mặt nắp; đầu vít D7 × 3,5 phía trên. Cụm hardware nắp còn cách rib4 4,0 mm (gần hơn mast 45,5 mm). Không có lỗ/ren modeled — xem mục 6 |
| Bracket camera trước | 4 × M4 A2-70 + long đen OD9/ID4,4 × 0,8 (8 part) | Mặt X+ bracket tại X405, (Y,Z)=(−52,305),(12,305),(−52,355),(12,355) | Ngoài đường bao thân camera; long đen X405,0–405,8; đầu vít X405,8–409,3; cả cụm nhô tới X409,3 |
| Chân mast camera | 4 × M4 A2-70 + long đen OD9/ID4,4 × 0,8 (8 part) | Trên mặt foot Z416, (X,Y)=(350,±12),(368,±12) | Tránh riser X384..390 và rib nắp |
| Depth pad camera | 2 × M4 A2-70 + long đen OD9/ID4,4 × 0,8 (4 part) | Trên pad Z603, (X,Y)=(514,±19) | Vít nhô lên Z607,3; không dùng làm điểm tì tải |
| Chân E-stop trái/phải | 4 × M3 A2-70 + long đen OD6/ID3,4 × 0,5 (8 part) | Dải X=466,5, Y=±352 và ±368 trên base Z243 | Khe 0,5 mm mỗi bên giữa Uguard_rear (X≤463) và mushroom (X≥470); chỉ là hardware phụ trợ |
| Pad LIFT A1–A4 | 16 × M5 A2-70 + long đen OD10/ID5,5 × 0,8 (32 part) | Trên 4 pad Z243, lưới ±14 mm X / ±12 mm Y quanh tâm mỗi pad | Ngoài đường bao eye (X±14,Y±4); không chạm eye; không chứng nhận tải nâng |
| Pad mount hộp G3 | 3 × M5 A2-70 + long đen OD10/ID5,5 × 0,8 (6 part) | Trên sàn trong hộp Z235 tại (X,Y)=(90,−225) [rail_2], (375,−225) [rail_3], (160,−135) [crossmember_2] | Đầu vít phía trong hộp, đồng trục pad; shank đi xuống pad/khung không modeled |

Tổng G5: **78 part modeled**, mass CAD **0,061096827798 kg**, trừ trong bucket chung hardware/retention (18,400–30,050 kg). Hai pad `rail_1`, `crossmember_1` bị placeholder nội thất che nên **chưa có fastener modeled** — open item, không tự dời/xóa placeholder.

## 3. Trình tự lắp đề xuất

1. **Kiểm nhận part và vệ sinh:** đối chiếu nhãn/part với `gd3_gd4_bom.csv`; kiểm vỏ G3, nắp, gasket, rib, standoff, mount pad; kiểm mast/bracket/pad camera; E-stop/LIFT; clamp POM/SS304; hardware G5 theo `g5_mechanical_manifest.csv`. Không lắp part `REFERENCE_ENVELOPE`/`RESERVATION_ONLY` như vật thật.
2. **Cụm khung/track:** giữ nguyên track frame, lower rails/floor bay, cradle, receiver funnel/dock, guard ring/belt guard theo baseline GĐ1–G3. Không sửa neck 0,203 mm hay guard ring HOLD. Kiểm khe upper rail–cell ≥10 mm (CAD hiện 28,500 mm tại thời điểm đo) và funnel–dock/belt–track box.
3. **Tray/pin (không cấp điện):** lắp tray 1,0 mm, end plate 3 mm, gusset, cell block, busbar/BMS sense/fuse/contactor/terminal/NTC theo G3; không cấp điện, không đấu dây thật; giữ pin allowance riêng.
4. **Hộp G3 lên khung:** đặt 5 mount pad lên rail/crossmember; kiểm pad không kênh, không cắt vào placeholder. Với 3 pad tiếp cận được (`rail_2`, `rail_3`, `crossmember_2`), đặt long đen + đầu vít M5 G5 phía sàn trong hộp Z235; siết tay trước, kiểm ren/insert thực tế (chưa modeled). Hai pad còn lại chờ quyết định change request — không tự khoan/dời.
5. **Lắp thiết bị trong hộp G3:** heatsink/fan/ESC/PC/BMS/fuse/contactor/connector placeholders theo layout; không có mass thật cho placeholder. Gá shield mặt X− và kiểm khe với vỏ nhôm.
6. **Đậy nắp hộp G3:** đặt gasket silicone đúng rãnh; đặt nắp 2 mm; lắp 6 long đen + vít M4 G5 tại 6 standoff (Y=70). Siết theo thứ tự chéo (1-4-2-5-3-6) từng bước nhẹ; **torque đề xuất tạm 1,0–1,2 N·m** chỉ tham khảo baseline M4 A2-70 + long đen cho nắp/cold plate (ghi `DESIGN_ASSUMPTION`, phải xác nhận với insert/nhôm và thử pull-out). Không dùng threadlock trên nhôm/POM nếu chưa có insert/duyệt.
7. **Camera:** giữ nguyên bracket SS304 5 mm, mast SS304, depth pad SS304 3 mm, camera body/lens placeholder. Lắp 4 vít M4 G5 trên mặt bracket tại 4 góc ngoài thân camera; 4 vít M4 G5 trên foot mast Z416 (tránh riser/rib); 2 vít M4 G5 trên pad Z603. Torque đề xuất tạm 0,8–1,0 N·m cho M4 vào inox (`DESIGN_ASSUMPTION`); kiểm khe vít–thân camera và không cản FOV. Chưa kiểm rung/FOV/chống nước.
8. **E-stop trái/phải:** giữ base SS304, Uguard, mushroom D40 2NC, connector POM. Lắp 2 vít M3 G5 mỗi bên vào dải X=466,5, Y=±352/±368 trên base Z243 (long đen OD6 sát khe 0,5 mm mỗi bên). Torque tạm 0,4–0,6 N·m (`DESIGN_ASSUMPTION`). Liên kết chính của base xuống khung/ren chịu lực chưa modeled — cần thiết kế/xác nhận trước khi dùng thật.
9. **LIFT A1–A4:** giữ pad SS304 + eye M8 D-ring; lắp 4 vít M5 G5/pad tại lưới ±14 mm/±12 mm quanh tâm pad, ngoài đường bao eye. Torque tạm 2,0–3,0 N·m (`DESIGN_ASSUMPTION`); không dùng eye/pad để nâng thật nếu chưa kiểm định tải; không chứng nhận an toàn.
10. **Harness G4 và clamp:** giữ nguyên tuyến G4-2 đã G4-V PASS (trái qua 3 clamp trái + rear_clamp_1, khe rear_clamp_2 2,000000 mm; phải min 131,000000 mm; trunk–LIFT 10,021 mm; Uguard 1,000 mm; E-stop/IMU/RTK/camera chạm mặt chủ đích). Không tự đổi tuyến. Kiểm clamp POM/SS304 baseline: không threadlock POM, chỉ nyloc/bu lông/ren kim loại; không kẹp bẹp cáp; châm service loop mềm. Chưa có clamp mới cho trunk phải/camera — open item.
11. **Kiểm tra cuối trước đóng gói:** kiểm dấu siết, khe camera/E-stop/LIFT/guard, không có vật lạ trong hộp, không cấp điện. Chụp ảnh/biên bản kiểm (khi có thử thực tế) và ghi `PENDING_TEST`.

## 4. Mô-men siết tham khảo (`DESIGN_ASSUMPTION`)

| Nhóm | Cỡ | Torque đề xuất tạm | Nguồn/ghi chú |
|---|---|---|---|
| Vít nắp G3 | M4 A2-70 | 1,0–1,2 N·m ban đầu | Tham khảo baseline `p6-control-box-details.md`/`bom/p6_fasteners_threadlock.csv` cho M4×16 A2-70 + long đen; **không khẳng định đạt** cho standoff nhôm G3; thử pull-out |
| Bracket/mast/pad camera | M4 A2-70 | 0,8–1,0 N·m | Đề xuất phổ thông `DESIGN_ASSUMPTION`; ren/nut/insert thực tế chưa modeled |
| E-stop phụ trợ | M3 A2-70 | 0,4–0,6 N·m | Đề xuất `DESIGN_ASSUMPTION`; không thay thế bulông chính |
| LIFT pad | M5 A2-70 | 2,0–3,0 N·m | Đề xuất `DESIGN_ASSUMPTION`; không chứng nhận tải nâng |
| Pad hộp G3 | M5 A2-70 | 2,0–3,0 N·m | Đề xuất `DESIGN_ASSUMPTION`; ren/insert chưa modeled |
| Clamp POM/SS304 | theo baseline | Chỉ siết tay/vừa đủ, khóa nyloc | Không threadlock POM/PA6-GF; kiểm bẹp cáp |

Mọi torque trên phải được xưởng/kỹ sư xác nhận bằng thử pull-out/mô-men thực tế trước khi dùng; không có trong CAD chứng nhận nào.

## 5. Checkpoint trước khi đóng nắp/cấp điện

- [ ] Đúng commit/export; đủ nhãn `g5_*` 78 part và không thiếu part baseline/G3/G4.
- [ ] 6 vít nắp G3 + long đen đã lắp đủ, có dấu siết; gasket không kẹp lệch.
- [ ] 4 vít bracket camera + 4 vít mast foot + 2 vít pad camera đủ; không cản thân/lens; khe thân camera–vít kiểm bằng mắt/khe.
- [ ] 4 vít E-stop phụ trợ đủ; Uguard/mushroom/connector không bị biến dạng; tuyến G4 không bị kéo căng.
- [ ] 16 vít LIFT pad đủ, ngoài đường bao eye; không dùng eye để nâng thật.
- [ ] 3 vít pad hộp G3 tiếp cận được đã lắp; 2 pad còn lại ghi open item, không tự khoan.
- [ ] Clamp POM/SS304 không nứt, không threadlock POM, cáp có service loop, không cắt sắc cạnh.
- [ ] Không có pin/cấp điện/flail; 2 điểm HOLD baseline còn nguyên; nhãn `UNVERIFIED_CERT`/`PENDING_TEST`/`PROVISIONAL_DFM`/`HOLD`/`CLOSED` được giữ.

## 6. Giới hạn của CAD G5-1 (phải đọc trước khi lắp thật)

- Chỉ modeled **đầu vít + long đen bên ngoài**; **không** modeled shank/ren/lỗ/nut/insert. Vì vậy CAD chưa chứng minh ren ăn được, chiều dài vít đủ, hay lắp lực đúng; các phần đó vẫn trong reservation hardware/retention và `PENDING_TEST`.
- Không modeled độ dày/vát cạnh/lớp phủ/ăn mòn; không có FEA, rung, uốn cáp, IP, tải LIFT, chứng nhận an toàn.
- Hai pad hộp G3 (`rail_1`, `crossmember_1`) bị placeholder che, chưa có fastener; trunk phải/camera chưa có clamp mới; E-stop base chưa có liên kết chính xuống khung. Đây là các open item trong `g5_mechanical_manifest.csv`, cần quyết định thiết kế/change request trước khi sản xuất.
- Không sửa baseline `cad/`, G3, G4-2; mọi thay đổi hình học sau G5 phải qua change request và gate lại.

## 7. Trạng thái đóng gói GĐ6-1

- GĐ6-1 chỉ đóng gói prototype-ready trên nguyên trạng CAD G5-1; không sửa code CAD, baseline `cad/`, geometry, CSV manifest/BOM hay nội dung lắp §1–§6. Bằng chứng rebuild nguội cuối, exact interference full+docked 0, clearance, mass/CoG và export STEP/STL nằm tại `CAD_REPORT.md` §41 và `rebuild_g6.log`.
- Hướng dẫn lắp này vẫn là bản nháp G5-2 đã đính chính: long đen nắp M4 **OD9/ID4,4×0,8**; bracket camera tách **long đen X405,0–405,8 / đầu vít X405,8–409,3**; khe cụm nắp tới rib4 **4,000000 mm** (gần hơn mast 45,5 mm). Không đổi torque giả định, bản đồ retention, 11 bước lắp hay checkpoint.
- Vẫn **`PENDING_TEST`**, chưa kiểm vật lý; không threadlock POM/PA6-GF; không dùng eye/pad LIFT để nâng thật khi chưa kiểm định tải. Các giới hạn shank/ren/lỗ/nut/insert chưa modeled, 2 pad hộp bị che, clamp trunk phải/camera và liên kết chính base E-stop vẫn là open item. Mọi thay đổi hình học sau G5 phải qua change request và gate lại.
- Dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail; lô mẫu 001 `HOLD`, gate sản xuất `CLOSED`. G6-V chưa PASS; @cad-fixer không tự accept gate.
