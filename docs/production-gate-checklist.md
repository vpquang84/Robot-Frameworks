# Checklist xưởng / test rig trước khi cấp gate sản xuất (P6)

Trạng thái: **CHƯA CẤP GATE**. P3 light fixed deck đã được chấp nhận tạm thời; P3 lift vào backlog.
Tài liệu tổng hợp các hạng mục đã có và còn thiếu.

## 1. BOM / STEP / DXF

| Hạng mục | Trạng thái |
|---|---|
| BOM mass/CoG | `bom/p6_bom_mass_budget.csv`, `p6_balance_check.csv`, `p6_traction_check.csv` — P3/P4/track light; tổng 127,67 kg, CoG (-145,6; -11,6; 194,7) mm; fastener/threadlock tách riêng `bom/p6_fasteners_threadlock.csv` |
| Gói DFM | **ĐÃ LẬP** (`DFM/`): 5 DXF + `README.md`, `01_DFM_checklist.csv`, `02_tolerance_stack_scraper.csv`, `03_DFM_request.md`. Kiểm tra tham khảo kerf 0,2 mm: deck/carrier OK; track frame OK + warning neck 0,203 mm; guard top OK + warning (đa giác 360/180 cạnh); ring blank OK. **Chờ xưởng ký DFM**, chưa phải lệnh sản xuất. |
| STEP | `P6_robot.step`, `P6_docked.step`, `P6_dock.step`, `P3_light.step`, `P4_light_working.step`, `track_unit_light.step`, `P6_control_box_detailed.step`, `P6_chassis_thin_fused.step` |
| Bản vẽ lắp | `p6-assembly.md`, `p3-light.md`, `p4-rear-left-arm.md` (P4 light bổ sung), `p6-control-box` trong `p6-assembly.md` |

## 2. Mối hàn / FAT-class

- Weld pad 3 mm đã thêm tại 10 chân gân trên rail 1,5 mm; gusset/doubler 20 tấm đã có.
- FEA hậu-weld-pad (6 mm, 50 part): 90,43 MPa, SF 2,764 tại (223; -330; 232); stress check passes.
- Chi tiết hàn: TIG fillet ~3 mm, weld pad/tăng dày cục bộ ≥2,5–3 mm, mài chân hàn, kiểm penetration/undercut;
  xem `analysis/modal_and_weld_note.md`. **FAT-class/notch fatigue chưa tính**; cần đánh giá riêng và thử mẫu.
- FEA không mô hình hóa HAZ của rail 1,5 mm; cần thử weld test coupon.

## 3. Khe chống bùn track_unit_light

- POM road wheel Ø100×20 mm (5 lỗ giảm nhẹ), POM idler Ø130×20 mm (5 lỗ), hub thép.
- Khe bên bánh/idler tới tâm tấm side plate 2 mm: từ |Y|=10 mm tới mặt trong tấm Y≈66,5 mm ≈ **56,5 mm**
  mỗi bên — đủ thoát bùn.
- Lỗ cut-out idler trên tấm: R78 so với idler R65 → **13 mm radial**; lỗ giảm nhẹ tạo đường thoát bùn.
- **Đã sửa khe sprocket:** sprocket thép có **12 rãnh relief dọc trục** (4×4 mm, cắt vành ngoài từ R87,4 xuống R85 → khe hướng kính cục bộ ~2,7 mm tại rãnh), giữ bán kính làm việc R87,4; thêm **POM mud scraper** 14×140×7,5 mm sau nhông (cách mặt trong đai 0,5 mm, gắn 2 mount POM vào side plate 2 mm). Track unit 17 part/unit, 4,473 kg; 0 interference. Xích 180×60×36 vẫn dùng.
- **Dung sai scraper 0,5 mm:** xem `DFM/02_tolerance_stack_scraper.csv` — stack worst-case ±0,8 mm có thể chạm đai. Phải làm mount POM có slot Z ±0,5 mm (hoặc shim) và chỉnh khe thực tế **0,8–1,2 mm** (tối thiểu 0,5 mm, không chạm); đo feeler gauge trái/giữa/phải trước khi chạy.
- Chưa thử nghiệm bùn/rửa áp lực; chưa kiểm mài mòn POM ở tải cát/sỏi.

## 4. Rung / cộng hưởng 50–100 Hz

- Kế hoạch: [vibration-test-plan.md](vibration-test-plan.md). **Chưa đo**; chưa có modal FEA (CAD fea chỉ
  tĩnh tuyến tính). Không chạy dài trước khi đo run-up 50/100 Hz.
- Quy trình test nhiệt/đai/ESC P3 và IP67 hộp: [test-rig-procedures.md](test-rig-procedures.md).
  **Chưa thực hiện**; cần biên bản đo và mẫu thực tế trước khi xét gate.
- Biểu mẫu biên bản & trạng thái gate: [test-records/GATE_STATUS.md](../test-records/GATE_STATUS.md) —
  **CLOSED**, chưa có dữ liệu đo vật lý.
- Đợt gia công mẫu: [production/PROTOTYPE_BATCH_001.md](../production/PROTOTYPE_BATCH_001.md) —
  HOLD chờ DFM xưởng; gồm 5 DXF SS304 + POM scraper/mount có slot Z ±0,5 mm.

## 5. Hạng mục còn chặn gate

1. P3 lift đã đưa backlog; xác nhận vận hành thực địa với fixed deck trước khi đánh giá lift.
2. Kiểm tra modal/rung 50/100 Hz và fatigue/FAT-class mối hàn; FEA hậu-pad mới ở 6 mm (chưa finer).
3. Thử bùn/mòn POM track unit sau khi thêm 12 rãnh relief + POM scraper.
4. Thử nhiệt motor P3 một động cơ kéo 2 đĩa, belt slip, current/ESC.
5. Thử mẫu in ASA/PETG + gioăng + quạt Ø70 + cold plate (nhiệt/IP67).
6. Chốt lại mass/CoG với nhà cung cấp motor/pin thực tế; hiện 127,44 kg là CAD/ước thực.
7. Chạy DFM DXF theo kerf/vật liệu của nhà cung cấp trước khi đặt laser.
8. Nhận biên bản đạt theo `test-records/` cho (a) FRF/run-up + strain gauge, (b) nhiệt/đai/ESC P3, (c) IP67 + nhiệt hộp, (d) bùn/mòn track; hiện **chưa có biên bản nào**.
