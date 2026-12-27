# DRAFT Compact Dock — CAD / interference / review report

**Baseline CAD gốc:** `eb1f63d`; **hồ sơ hiện tại:** `47b2821` (full 3 drafts). **Nhánh mới:**
`draft/compact-dock/` — không ghi đè bất kỳ file nào trong `cad/` hoặc `cad/exports/`.
**Gate sản xuất: CLOSED; Lô mẫu 001: HOLD**; giữ nguyên 2 điểm DFM và khe scraper baseline 0,5 mm.

## 1. Model & file

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `p6_compact_dock_draft` | `2906d626-03ac-5a6a-98f0-1d44fbea8a8a` | 15 | **200×280×280** | **0** |
| `p6_docked_compact_draft` | `9521cb17-2759-518c-bfef-128d4334b039` | **379** | 1.572×1.088×800 | **0** |
| `p6_robot_full_3drafts` (tham chiếu) | `0e740f46-6c21-5021-aafb-870bda03351a` | 364 | 1.382×1.088×800 | **0** |

- Script: `draft/compact-dock/cad/compact_dock_draft.py`
- Export: `draft/compact-dock/exports/p6_compact_dock_draft.step/.stl`,
  `p6_docked_compact_draft.step/.stl`.
- Dock CAD mass **2,997 kg** (base/tower/hood/cone SS304 2,713; PA6 housing 0,162; brass pogo/gland
  0,117; rubber cable 0,006; IR beacon no material). Dock mass không cộng vào P6 robot 134,356 kg.

## 2. Envelope & giảm kích thước

| | Baseline dock (13 part) | Compact dock draft (15 part) |
|---|---:|---:|
| Bounds | 363×1.170×325 mm | **200×280×280 mm** |
| Bao thể tích | 138,03×10⁶ mm³ | 15,68×10⁶ mm³ |
| Giảm | — | **88,6%** (>75%) |
| Ray sàn Y±400…430 | có | **không** |
| Tủ 220 V trên dock | có | **không**; chỉ gland DC 29,2 V phía sau |

## 3. Contact / self-centering geometry

- Robot pads baseline X530…531, Y±(50…110), Z250…280. Pogo pins **4× Ø14, X531…545, Y−90/−70/+70/+90, Z265**;
  đầu pin chạm pad tại X=531; chiều dài 14 mm → hành trình thiết kế ≥12 mm (thực tế `PENDING_TEST`).
- Housing PA6 X545…567,Y±45…115,Z220…272; tháp SS304 X567…570,Y±130,Z2…280; base SS304 2 mm
  X545…731,Y±140,Z0…2; roof 15° SS304 1,5 mm X≈531,7…553,7,Y±130, đỉnh <280; IR beacon
  X570…590,Y±15,Z260…280; DC gland X570…588,Y0,Z80 + cáp stub tới X650.
- **Cao độ:** yêu cầu 220–250 mm không tương thích pad baseline Z250–280; nhánh này giữ tiếp
  điểm ở **Z265** và kéo housing xuống **Z220** để che bùn. Muốn tiếp điểm thấp phải sửa pad robot
  trong một draft robot khác — không tự sửa baseline.
- **Cone pins:** 2× SS304 tại **Y±125, Z265**, tip X531 R4, base X567 R10, dài36. Baseline robot
  **không có receiver cup/funnel**; do đó tự định tâm ±30 mm Y/±15 mm Z **chưa được chứng minh**.
  Đề xuất robot-side receiver miệng ≥70×40 mm trong draft riêng; `PENDING_TEST`.

## 4. Interference / clearance kết quả

- `p6_compact_dock_draft` (15 part): **0 interference**; bounds chính xác **200×280×280 mm**.
- Tích hợp `p6_docked_compact_draft` (379 part = 364 robot full 3 drafts + 15 dock): **0 interference**;
  bounds 1.572×1.088×800 mm. Các pogo pin chạm pad X531 (boundary contact, không chồng thể tích).
- **E-Stop đôi:** robot E-stop X≈490, Y≈±360, Z265; dock envelope Y±140, roof Y±130 → E-stop nằm
  **220 mm ngoài cạnh dock**, không bị dock che; tiếp cận từ hai phía giữ nguyên. `PENDING_TEST` thao tác
  tay thực tế khi đã cắm dock.
- **Camera pad** X508…520, Y±25, Z600…603: dock cao tối đa280; không che/không chạm; FOV `PENDING_TEST`.
- **Khay pin/sensor/underbody:** dock ở X531…731,Y±140,Z≤280; không giao với khay B1–B7, sensor,
  LIFT, U1–U9; 0 interference.
- **Mái 15°:** đã auto-fix +0,5 mm theo X (X≈531,7…553,7) để không chạm charging pads X530…531;
  support posts được fuse vào hood part (không còn overlap riêng). Đỉnh hood <280; beacon đúng 280.
- **Cone pins:** Y±125±10 =115…135 trong Y±140, ngoài pad Y±110; không chồng robot; nhưng chưa có
  receiver robot nên chức năng dẫn hướng chưa kiểm.
- **Gland DC:** tại X570…588,Y0,Z80 sau tháp; cáp stub X650 nằm trên base; không 220 V trên dock.

## 5. Review finding: KHÔNG THẤY liên kết khung gầm ↔ cơ cấu bánh xích

Đây là **finding baseline thực** (không phải lỗi hiển thị viewer):

- `p6_chassis_thin`: side rail trái/phải Y ±(330…385), Z **200…240**; crossmember X±(470…500),Z200…240.
- `track_unit_light` đặt tại Y±295, cao tối đa **Z=198,8** (belt/track); frame plate Z24…130; không có part
  bracket/carrier/axle nào nối từ track frame/track lên side rail.
- Khoảng hở hình học giữa đỉnh track (198,8) và đáy side rail (200) chỉ **1,2 mm**, nhưng là **khoảng không**;
  `cad model interference = 0` chỉ có nghĩa không chồng khối, **không chứng minh đã liên kết**.
- Hệ quả: P6 baseline hiện là các cụm đặt cạnh nhau; lực tiếp điểm dock dọc trục X, tải trọng kéo/cẩu
  và rung đường không có đường truyền lực được mô hình từ track lên khung → **không thể nghiệm thu
  kết cấu/độ bền dock/P6 cho đến khi bổ sung liên kết**.
- Đề xuất nhánh riêng `draft/track-chassis-interface` (chưa làm, không sửa baseline): 4 carrier bracket
  SS304 (2/track, đối xứng X), bắt bằng bu lông M8 vào frame plate và side rail, nằm **ngoài chiều rộng
  đai** hoặc dùng yoke qua trục bánh, có gusset; kiểm khe với belt wrap R99,7, POM wheels, scraper,
  P3/P4, U1–U9; ước mass +1,5–3,0 kg cần đưa vào ngân sách 140 kg; proof/tải `PENDING_TEST`/`UNVERIFIED_CERT`.
- Không tự sửa geometry `eb1f63d` trong task compact dock này.

## 6. Trạng thái & giới hạn

- **PROVISIONAL_DFM:** base/tower/hood/cone/pogo/housing/beacon/gland geometry, mass 2,997 kg, bounds.
- **PENDING_TEST:** hành trình/lực pogo, mài mòn tiếp điểm, rò nước mưa/ngâm, độ bền cable gland,
  lực giữ/tháo cáp, thao tác E-stop khi docked, FOV camera/IR beacon, rung khi sạc.
- **PENDING_TEST / giao diện thiếu:** cone self-centering (robot side receiver chưa có); receiver
  miệng ≥70×40 mm cần draft robot riêng.
- **Cao độ:** contact Z265 (không phải 220–250) do pad baseline Z250–280 — cần quyết định hệ thống.
- **UNVERIFIED_CERT:** chưa chứng nhận khóa/kết cấu chịu tải cẩu; dock chỉ treo/đặt, không dùng điểm cẩu
  của dock.
- **Gate sản xuất CLOSED; Lô mẫu 001 HOLD; không có thay đổi CAD gốc.**
