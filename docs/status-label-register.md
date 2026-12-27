# Status label register — P6 claw_robot (CAD baseline `eb1f63d`)

Quy tắc áp dụng trước nghiệm thu thực tế: mọi tham số DFM, mỏi, nhiệt, lưu lượng, độ bền liên kết
phải giữ baseline hoặc được ghi rõ là đề xuất/chờ đo; **không có nhãn nào đồng nghĩa “đã đạt”**.
CAD geometry/STEP/STL hiện tại **không bị chỉnh sửa**; `HEAD` tài liệu là `f785ed7` (docs-only sau `eb1f63d`).

## Định nghĩa nhãn

| Nhãn | Ý nghĩa | Quy tắc sử dụng |
|---|---|---|
| `BASELINE_CAD` | Hình học/part/mass/count đã đóng băng tại `eb1f63d` | Không tự sửa; mọi thay đổi phải có change request/DFM xưởng duyệt và rev mới. |
| `PROVISIONAL_DFM` | Tham số/guidance tạm cho DFM/gia công mẫu hoặc allowance, chưa được xưởng chấp thuận | Không ghi đè lên CAD baseline; ghi rõ là provisional. |
| `PENDING_TEST` | Tham số/chức năng chưa có dữ liệu đo thực nghiệm | Không được ghi PASS; cần biên bản test (a)–(d) tương ứng. |
| `UNVERIFIED_CERT` | Mục tiêu/chứng nhận chưa được chứng minh (FAT-class, notch fatigue, weld life) | Không được trích dẫn như chứng nhận; FEA tĩnh chỉ là static evidence. |

## Gán nhãn theo tham số/cụm

| Cụm / tham số | Nhãn trạng thái | Baseline / nguồn | Ghi chú ranh giới |
|---|---|---|---|
| P6 geometry, part counts **234/13/247**, 0 interference, bounds | **BASELINE_CAD** | `eb1f63d`; `cad/assemblies/p6_robot.py`; exports | Không chỉnh sửa CAD/STEP/STL trong đợt rà soát này. |
| P6 total **127,67 kg**, CoG (−145,6; −11,6; 194,7) mm, allowances | **BASELINE_CAD** cho CAD mass + **PROVISIONAL_DFM** cho hộp 6,47 kg/allowance | `eb1f63d`; `cad/checks/p6_audit.py`; `bom/p6_bom_mass_budget.csv` | Chưa phải as-built weight; còn allowance hộp/fastener; ≤140 kg còn 12,33 kg margin. |
| Hộp 58 part: gasket stop 2,0 mm, insert M4, baffle quạt Ø90 (~52%), baffle van thở Ø17, gland M16 — hình học | **BASELINE_CAD** | `eb1f63d`; `cad/parts/p6_control_box.py`; `docs/mechanical/p6-control-box-details.md` | Geometry baseline; không sửa nominal. |
| Gasket free 3,0 mm → installed 2,0 mm (33%), torque M4 1,0–1,2 N·m, pull-out insert, baffle airflow ~52%, IP67 gland/box | **PROVISIONAL_DFM** + **PENDING_TEST** | `docs/mechanical/p6-control-box-details.md`; `DFM/`; test (c) | Là giá trị thiết kế/ước tính, chưa đo; không được ghi đạt. |
| P3 light 43 part: idler/tensioner 8 part, lỗ R20 guard, POM idler R18 — hình học | **BASELINE_CAD** | `eb1f63d`; `cad/assemblies/p3_light.py`; `docs/mechanical/p3-light.md` | Không sửa geometry. |
| P3 slot M5 **±3 mm** (ghi chú xưởng) vs **pivot tròn trong CAD**; lực căng/trượt đai; nhiệt 1 motor 2 đĩa | **PROVISIONAL_DFM** + **PENDING_TEST** | `docs/mechanical/p3-light.md`; test (b) | Slot không được ngầm ghi đè CAD; chưa có biên bản nhiệt/đai/ESC. |
| Scraper baseline khe **0,5 mm** (blade Z=12,5; belt inner Z=12,0) | **BASELINE_CAD** | `eb1f63d`; `cad/parts/track_unit_light.py` | Giữ nguyên baseline CAD. |
| Scraper revB slot Z ±0,5 / shim 0,5–1,0; khe thực 0,8–1,2 mm; worst-case ±0,8 mm | **PROVISIONAL_DFM** + **PENDING_TEST** | `docs/mechanical/scraper-revB-assembly.svg`; `DFM/02_tolerance_stack_scraper.csv`; test (d) | Tài liệu xưởng không ghi đè CAD; chưa test bùn/mòn/khe thực. |
| Dock 13 part; drip loop Z=140; cáp X820…890, Y=−610; kẹp ngoài khe 75 mm — hình học | **BASELINE_CAD** | `eb1f63d`; `cad/assemblies/p6_robot.py`; `P6_dock.step` | Geometry baseline; 0 interference. |
| Bán kính uốn ~4×OD (~32 mm), lực giữ kẹp, IP67 tủ sạc/gland, điện 220 V | **PROVISIONAL_DFM** + **PENDING_TEST** | `docs/mechanical/p6-assembly.md`; test (c)/điện | Chưa đo/chưa cấp điện; không tự sửa 2 DFM point. |
| Fasteners/threadlock **0,9 kg**; misc seals/inserts/consumables **0,6 kg**; cấm threadlock trên POM | **PROVISIONAL_DFM** + **PENDING_TEST** (as-built) | `eb1f63d`; `bom/p6_fasteners_threadlock.csv`; `bom/p6_bom_mass_budget.csv` | Quy tắc vật tư bắt buộc: **không Loctite 243 trên ren/chi tiết POM**; dùng nyloc/bu lông/ren kim loại. |
| 10 weld pad 3 mm, nhãn `FAT80_fillet3mm` | **PROVISIONAL_DFM** target + **UNVERIFIED_CERT** | `docs/mechanical/p6-weld-fat-map.md`; `cad/parts/p6_chassis_thin.py` | Nhãn là design intent/target; không phải chứng nhận FAT 80. |
| FEA tĩnh 3g hậu-weld-pad: 90,43 MPa, SF 2,764, võng 0,243 mm | **BASELINE_CAD** static evidence; **không phải** `UNVERIFIED_CERT` | `analysis/p6_chassis_3g_postpad/result.json`; `analysis/p6_chassis_3g/report.md` | Tách tuyệt đối khỏi FAT-class/notch fatigue; không suy ra tuổi thọ mỏi. |
| FRF/run-up 0–3.600 rpm; nhiệt/đai/ESC; IP67 1 m/30 phút; bùn/mòn track | **PENDING_TEST** | `test-records/GATE_STATUS.md`; 4 template metadata | Chưa có dòng dữ liệu đo; gate vẫn CLOSED. |
| Hai điểm DFM: track frame neck 0,203 mm (ARC #30); guard ring K-factor/springback 988,03 vs 986,4 mm | **PROVISIONAL_DFM** — chờ xưởng trả lời | `DFM/03_DFM_request.md`, `DFM/05_mandatory_responses.md`, `DFM/06_HOLD_CLOSED_Gate_Brief.md` | Không tự sửa geometry; chưa có phản hồi xưởng; uốn thử bắt buộc trước cắt loạt. |
