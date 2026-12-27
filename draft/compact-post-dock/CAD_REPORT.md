# DRAFT Compact Post Dock — CAD / interference report

**Baseline CAD gốc:** `eb1f63d`; **draft robot:** `p6_robot_full_3drafts` (364 part, 0 interference).
**Nhánh:** `draft/compact-post-dock/` — không sửa `cad/` hoặc `cad/exports/`.
**Gate sản xuất CLOSED; Lô mẫu 001 HOLD**; 2 điểm DFM & khe scraper baseline 0,5 mm giữ nguyên.

## 1. Model & artifact

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `p6_compact_post_dock_draft` | `5f65ff85-0174-5840-ba0d-728ff0de795d` | 16 | **184×170×225** | **0** |
| `p6_docked_post_dock_draft` | `f161d3e0-8aaf-59b7-9402-7eb39f59c72c` | **380** | 1.556×1.088×800 | **0** |
| `p6_robot_full_3drafts` (tham chiếu) | `0e740f46-6c21-5021-aafb-870bda03351a` | 364 | 1.382×1.088×800 | **0** |

- Script: `draft/compact-post-dock/cad/compact_post_dock_draft.py`
- Export: `draft/compact-post-dock/exports/p6_compact_post_dock_draft.step/.stl`,
  `p6_docked_post_dock_draft.step/.stl`.
- Dock CAD mass **4,057 kg** (SS304 3,841; PA6 0,066; brass 0,150; beacon chưa gán vật liệu); không cộng vào P6.

## 2. Envelope / tiệm cận

| Hạng mục | Giá trị |
|---|---:|
| Dock cũ baseline | 363×1.170×325 mm |
| Compact post dock draft | **184×170×225 mm** (≤190×170×230) |
| Giảm thể tích bao | **94,9%** |
| Vị trí | X531…715, Y−85…85, Z215…440 |
| Base shell | SS304 2 mm, X567…711, Y±85, Z230…425 |
| Bản mã 4 lỗ | SS304 4 mm, X711…715, Y±85, Z230…425; 4× M8 tại Y±62, Z270/385 |
| Contact housing | PA6 X545…567, Y±(45…85), Z235…272 |
| Pogo pins | 4× Ø14, X531…545, Y−78/−58/+58/+78, Z265, dài 14 mm |
| Mái che 15° | SS304 1,5 mm, X≈531,7…553,7, Y±85, Z≈272,5…279,9 + trụ đỡ Ø8 hợp nhất |
| Cone pins | 2× SS304, tip X531 R4→base X567 R10, Y±75, Z225, L36 |
| IR beacon | X650…680, Y±15, Z425…440 (đỉnh 440) |
| Glands dưới | 2× IP67 X670, Y−25 (DC29,2 V) & Y+25 (signal/IR), brass R8 Z215…230, locknut R12 |

## 3. Interference & clearance

- `p6_compact_post_dock_draft`: **0 interference** (16 part).
- `p6_docked_post_dock_draft`: **0 interference** (380 part = robot 364 + dock 16); bounds 1.556×1.088×800.
- Pogo tips chạm robot pads X530…531 tại X=531 (boundary contact, không overlap). Pads robot Z250…280,
  pogo tâm Z265 (đỉnh272) → tiếp xúc đúng; mái X≈531,7…553,7 không chạm pads X≤531.
- **E-Stop đôi:** robot X≈490,Y±360,Z265; dock/head Y±85 → E-stop cách cạnh dock **275 mm theo Y**,
  và còn nằm trước X=531; không bị che, tiếp cận hai phía giữ nguyên. `PENDING_TEST` thao tác khi sạc.
- **Móc cẩu/LIFT:** X±430,Y±360; dock X≥531,Y±85 → không cản, không chạm; robot rời dock thao tác bình thường.
- **Camera pad** X508…520,Y±25,Z600…603: dock X≥531, Z≤440 → không chạm/không che; FOV PENDING_TEST.
- **LiDAR/RTK/sensor:** LiDAR X435…525,Z665…735; RTK Z780…800; dock X≥531,Z≤440 → ngoài vùng;
  0 interference.
- **Khay pin B1–B7 / U1–U9:** dock X≥531; khay X≤430, underbody X≤450/731? U? U1 outer X≤450; U4 out≤190;
  không giao; 0 interference.
- **Glands dưới Z215…230:** nằm dưới shell, trong bounds Z215; không chạm robot pads/track; 0 interference.
- **Cone pins Y±75,Z225:** trong head Y±85; dưới pads Z250; không chồng robot; robot chưa có receiver.

## 4. Finding / quyết định cần có

1. **Cao độ tiếp điểm:** yêu cầu Z≈215–250 mâu thuẫn pad robot baseline Z250…280. Thiết kế giữ pogo
   tâm **Z265** (tiếp xúc thực với pad) + thân/gland xuống **Z215**. Muốn thay đổi phải làm draft robot hạ
   pads → cần quyết định hệ thống; không tự sửa baseline.
2. **Cone self-centering:** robot không có receiver cup/funnel; đề xuất funnel miệng ≥70×40 mm trong draft
   robot riêng. Hiện ±30 mm Y/±15 mm Z **chưa chứng minh** → `PENDING_TEST` + giao diện thiếu.
3. **Khung gầm ↔ bánh xích:** finding baseline từ review trước vẫn còn — 1,2 mm khe không liên kết; chưa
   sửa; cần nhánh `track-chassis-interface` trước khi tin vào tải tiếp điểm.
4. **Bản mã 4 lỗ chưa có cột/tường đỡ trong CAD:** head chỉ có bản mã sau; kết cấu cọc/tường/neo phải
   thiết kế riêng, kiểm võng/lắc dưới tải pogo; `PENDING_TEST`.

## 5. Nhãn trạng thái

- **`PROVISIONAL_DFM`:** toàn bộ geometry dock/post head mới, mass 4,057 kg, bounds 184×170×225.
- **`PENDING_TEST`:** hành trình/lực pogo, mài mòn tiếp điểm, nước mưa/IP, độ lắc cọc/tường, lực giữ cáp,
  thao tác E-stop khi sạc, FOV IR/camera, rung tiếp xúc.
- **`UNVERIFIED_CERT`:** cách ly điện 220 V/DC, grounding, leakage, chứng nhận kết cấu cột/tường.
- Gate sản xuất **CLOSED**, Lô mẫu 001 **HOLD**; 2 điểm DFM & scraper baseline không đổi; `git diff eb1f63d -- cad` rỗng.
