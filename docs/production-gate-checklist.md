# Checklist xưởng / test rig trước khi cấp gate sản xuất (P6)

Trạng thái: **CHƯA CẤP GATE**. Tài liệu tổng hợp các hạng mục đã có và còn thiếu.

## 1. BOM / STEP / DXF

| Hạng mục | Trạng thái |
|---|---|
| BOM mass/CoG | `bom/p6_bom_mass_budget.csv`, `p6_balance_check.csv`, `p6_traction_check.csv` — cập nhật P3/P4/track light; tổng 127,43 kg, CoG (-144,9; -11,5; 194,6) mm |
| STEP | `P6_robot.step`, `P6_docked.step`, `P6_dock.step`, `P3_light.step`, `P4_light_working.step`, `track_unit_light.step`, `P6_control_box_detailed.step`, `P6_chassis_thin_fused.step` |
| DXF | **CHƯA XUẤT** cho các chi tiết cắt phẳng mới (deck top P3 2,5 mm, track frame 2 mm, guard/carrier P4). Cần xuất trước khi đặt laser. |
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
- **Điểm sát:** sprocket thép R87,4 so với mặt trong đai R87,7 → khe hướng kính **0,3 mm** (giống P1);
  nên thêm rãnh/relief 0,5–1 mm hoặc scraper tại nhông, và thử bùn thực tế. Xích 180×60×36 vẫn dùng.
- Chưa thử nghiệm bùn/rửa áp lực; chưa kiểm mài mòn POM ở tải cát/sỏi.

## 4. Rung / cộng hưởng 50–100 Hz

- Kế hoạch: [vibration-test-plan.md](vibration-test-plan.md). **Chưa đo**; chưa có modal FEA (CAD fea chỉ
  tĩnh tuyến tính). Không chạy dài trước khi đo run-up 50/100 Hz.

## 5. Hạng mục còn chặn gate

1. Xác nhận **P3 fixed deck** (bỏ lift/actuator/anti-scalp) hay làm lại P3 lift.
2. Xuất DXF cho các chi tiết cắt phẳng mới.
3. Kiểm tra modal/rung 50/100 Hz và fatigue/FAT-class mối hàn; FEA hậu-pad mới ở 6 mm (chưa finer).
4. Thử bùn/mòn POM track unit, đặc biệt sprocket radial 0,3 mm.
5. Kiểm nhiệt motor P3 một động cơ kéo 2 đĩa, belt slip, current/ESC.
6. Thử mẫu in ASA/PETG + gioăng + quạt Ø70 + cold plate (nhiệt/IP67).
7. Chốt lại mass/CoG với nhà cung cấp motor/pin thực tế; hiện 127,43 kg là CAD/ước thực.
