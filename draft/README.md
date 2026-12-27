# DRAFT branches — P6 claw_robot (CAD baseline `eb1f63d`, hồ sơ `f785ed7`)

**Trạng thái chung:** `DRAFT_BRANCH` — **không ghi đè CAD/STEP/STL gốc `eb1f63d`**, không đổi kích thước
danh nghĩa, không đổi khe scraper CAD **0,5 mm**, không tự xử lý 2 điểm DFM (neck **0,203 mm**; K-factor/
guard ring **988,03 vs 986,4 mm**). Gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**.
Mọi kích thước/khối lượng trong các draft là **`PROVISIONAL_DFM`**; mọi chức năng chưa đo là
**`PENDING_TEST`**; mọi chứng nhận chịu tải/FAT/mỏi là **`UNVERIFIED_CERT`**.

## Các nhánh

| Nhánh | File thiết kế | Phát sinh khối lượng dự kiến | Trạng thái |
|---|---|---:|---|
| Sensor / harness / E-stop / lifting anchors | [sensor-harness-estop/DESIGN.md](sensor-harness-estop/DESIGN.md); **CAD draft:** [CAD_REPORT.md](sensor-harness-estop/CAD_REPORT.md) | **+1,90 kg** (E-stop/guard 0,80 + 4 anchor 0,90 + harness 0,20) ngoài gói P5 4,0 kg baseline; CAD solid new 0,909 kg; tổng dự kiến 132,055 kg | `DRAFT_BRANCH`; `PROVISIONAL_DFM`; `PENDING_TEST`; anchors/E-stop `UNVERIFIED_CERT` |
| Underbody mud drainage / P3 & scraper shields | [underbody-mud-drainage/DESIGN.md](underbody-mud-drainage/DESIGN.md) | **+2,30 kg** | `DRAFT_BRANCH`; `PROVISIONAL_DFM`; `PENDING_TEST` |
| Modular battery tray & CoG trim | [modular-battery-cog/DESIGN.md](modular-battery-cog/DESIGN.md); **CAD draft:** [CAD_REPORT.md](modular-battery-cog/CAD_REPORT.md) | **+2,485 kg** khay CAD; cần **+1,55 kg trim trái tại y=+300** nếu chỉ thêm khay để trả CoG về −11,6 mm | `DRAFT_BRANCH`; `PROVISIONAL_DFM`; `PENDING_TEST`; retention `UNVERIFIED_CERT` |

**Tích hợp 3 draft:** [INTEGRATED_CAD_REPORT.md](INTEGRATED_CAD_REPORT.md) — `p6_robot_full_3drafts` 364 part,
`p6_docked_full_3drafts` 377 part, 0 interference; CAD 132,559 kg / dự kiến 134,356 kg; gate CLOSED/HOLD.
Gate-check: [gate_check_p6.py](gate_check_p6.py).

**Compact dock draft:** [compact-dock/DESIGN.md](compact-dock/DESIGN.md) ·
[CAD_REPORT.md](compact-dock/CAD_REPORT.md) — `p6_compact_dock_draft` 15 part, **200×280×280 mm**,
`p6_docked_compact_draft` 379 part, **0 interference**; active contact Z265 do pad baseline Z250–280;
cone receiver robot-side còn thiếu; PENDING_TEST.

**Compact post/wall dock draft:** [compact-post-dock/DESIGN.md](compact-post-dock/DESIGN.md) ·
[CAD_REPORT.md](compact-post-dock/CAD_REPORT.md) — `p6_compact_post_dock_draft` 16 part,
**184×170×225 mm**, `p6_docked_post_dock_draft` 380 part, **0 interference**;
active contact Z265 do pad baseline Z250–280; cone receiver/cột đỡ còn thiếu; PENDING_TEST.

## Ngân sách khối lượng (baseline 127,67 kg; trần 140 kg; dư **12,33 kg**)

| Tổ hợp | Khối lượng thêm | Tổng dự kiến | Còn dư tới 140 kg | Ghi chú |
|---|---:|---:|---:|---|
| Baseline | 0 | 127,67 kg | 12,33 kg | Đối chiếu |
| Chỉ sensor/E-stop/hooks (P5 4 kg thay thế) | 1,90 kg | 129,57 kg | 10,43 kg | Gói P5 4 kg hiện có được tái phân bổ, không cộng thêm |
| Chỉ underbody | 2,30 kg | 129,97 kg | 10,03 kg | Chưa kiểm thực tế |
| Chỉ battery tray + trim trái | 2,50 + 1,55 = 4,05 kg | 131,72 kg | 8,28 kg | Trim là khối lượng thật có mục đích, không phải đối trọng chì |
| Ba branch, sensor P5 thay thế, không trim riêng | 1,90 + 2,30 + 2,50 = 6,70 kg | 134,37 kg | 5,63 kg | CoG chưa tự đúng; sensor/underbody có thể đóng vai trò trim; cần cân lại |
| Ba branch + trim trái 1,55 kg | 8,25 kg | 135,92 kg | 4,08 kg | CoG xấp xỉ mục tiêu nếu mass phân bố như mô tả draft |
| Ba branch + 4 kg sensor tính phát sinh mới + trim | 12,25 kg | 139,92 kg | 0,08 kg | Rất sát trần; **không nên chốt** nếu chưa cân thực tế/duyệt |

Không có tổ hợp nào vượt 140 kg trên giấy, nhưng đây là **ước tính `PROVISIONAL_DFM`**; bất kỳ thay đổi
khối lượng/CoG nào phải cập nhật `bom/p6_bom_mass_budget.csv`, `p6_balance_check.csv` và được duyệt trước
khi chuyển branch thành CAD chính thức. Các nhánh chưa có CAD nên **0 interference của baseline không
chứng minh cho branch**.

## Liên kết kiểm thử & ranh giới

- Test (a) FRF/run-up/strain: `test-records/FRF_RUNUP_record_template.csv` — sensor/harness/E-stop rung & strain.
- Test (b) P3 nhiệt/đai/ESC: `test-records/P3_THERMAL_BELT_ESC_record_template.csv` — idler/tensioner + harness nhiệt.
- Test (c) IP67/nhiệt hộp: `test-records/IP67_BOX_record_template.csv` — M12/gland/box; sensor harness IP.
- Test (d) bùn/mòn: `test-records/TRACK_MUD_WEAR_record_template.csv` — underbody U1–U8, scraper gap 3 vị trí,
  POM wear, drain flow/drip loop.
- Trạng thái & nhãn: [docs/status-label-register.md](../docs/status-label-register.md),
  [docs/dfm-verification-status.md](../docs/dfm-verification-status.md).
- Không có nhánh nào được tự động chuyển sang baseline; cần CAD branch mới (commit riêng), DFM xưởng duyệt,
  kiểm interference/clearance, test tương ứng và quyết định của người phụ trách trước khi đưa vào Lô mẫu 001.
