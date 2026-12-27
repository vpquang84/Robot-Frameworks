# DRAFT `track-chassis-interface` — CAD / interference / structural review

**Baseline CAD gốc:** `eb1f63d`; **DFM/CSV:** `f785ed7`; **draft robot:** `p6_robot_full_3drafts`
(364 part, 0 interference, từ `47b2821`); **compact post dock:** `386a096` (đầu dock 4,057 kg,
184×170×225 mm, bản mã sau 4 lỗ M8 tại Y±62, Z270/385).

**Trạng thái:** Lô mẫu 001 **HOLD**, Gate sản xuất **CLOSED**. Không sửa CAD/STEP/STL gốc;
không sửa 2 điểm DFM (`ARC #30` neck 0,203 mm; guard-ring K-factor) hoặc khe scraper baseline 0,5 mm.
Mọi file mới chỉ nằm trong `draft/track-chassis-interface/`.

**Nhãn:** geometry mới = **`PROVISIONAL_DFM`**; độ võng/độ lắc thực tế, rung, mài mòn tiếp điểm =
**`PENDING_TEST`**; chứng nhận kết cấu cọc/tường, neo bê tông, tải trọng pogo/dock = **`UNVERIFIED_CERT`**.

## 1. Model / artifact / interference

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `track_chassis_carrier_draft` | `191ac170-ebc0-5ee9-aac7-ba3c4faa081f` | 4 | 508×810×130 | **0** |
| `p6_robot_full_3drafts_with_carrier_draft` | `d8ce61d6-38c1-54c7-bd58-5715376be7aa` | **368** | 1.382×**1.095**×800 | **0** |
| `dock_post_mount_draft` — **Phương án A cọc đứng** | `af74c0b7-b65c-5ac3-9a6f-ef64064f7459` | 4 | 136×170×450 | **0** |
| `dock_wall_mount_draft` — **Phương án B gắn tường** | `3cf56645-8458-570a-ac14-9d9169fa55de` | 5 | 153×300×285 | **0** |
| `dock_post_mount_with_dock_draft` (dock A + cọc A) | `8fa1e728-d1df-5316-91f8-ef5648e4b995` | 20 | 275×170×450 | **0** |
| `p6_docked_post_dock_with_post_mount_draft` (robot + dock + cọc A) | `800e8093-d38e-5489-9b99-2f3c8e4b9f2e` | **384** | 1.648×1.088×800 | **0** |
| `dock_wall_mount_with_dock_draft` (dock A + tường B) | `7ac13f87-4e3a-5c46-90ce-21215635c208` | 21 | 292×300×285 | **0** |
| `p6_docked_post_dock_with_wall_mount_draft` (robot + dock + tường B) | `49db3788-45f3-5324-902f-3be52b9d7cc0` | **385** | 1.664×1.088×800 | **0** |
| `p6_robot_full_3drafts` (tham chiếu) | `0e740f46-6c21-5021-aafb-870bda03351a` | 364 | 1.382×1.088×800 | **0** |

Script: `draft/track-chassis-interface/cad/track_chassis_interface_draft.py`.
Export STEP/STL cùng thư mục `draft/track-chassis-interface/exports/` cho cả 8 model trên.

## 2. Liên kết khung gầm – bánh xích (`track_chassis_carrier_draft`)

### Geometry

4 bracket SS304 dày 8 mm (2 mỗi track tại X=−250 và X=+250), mỗi bracket là một part hợp nhất:

- **Bản ốp mặt ngoài side rail:** X±4, Y±(385…391), Z202…238 — áp vào mặt ngoài side rail
  `p6_chassis_thin` (Y±385), bắt 2× M8 qua thân RHS 1,5 mm (cần rivet-nut/backing, xem dưới).
- **Tay trên:** X±4, Y±(385…405), Z230…240 — vươn ra ngoài U1, nối bản ốp với strap ngoài.
- **Strap đứng ngoài:** X±4, Y±(399…405), Z130…240 — nằm **ngoài belt** (belt max |Y|385) và
  **ngoài U1** (U1 |Y|393…396) / U9 (|Y|396…398).
- **Tay trong dưới chạy đai:** X±4, Y±(362.5…399), Z130…142 — đi từ ngoài belt vào trong vòng belt
  **dưới nhánh trên belt**, chạm đỉnh frame plate track (Z130).
- **Chân kẹp frame plate:** X±4, Y±(363.5…369), Z110…142 — áp mặt ngoài frame plate track
  (`track_unit_light` frame plate Y≈±363.5), bắt 2× M6 vào vùng vật liệu frame phía trên window.

**Không đặt phần tử nào trong khe 1,2 mm Z198,8…200 giữa belt/track và side rail** — đó là vùng belt
chuyển động; liên kết đi vòng ngoài belt xuống frame plate, nên **khe 1,2 mm hình học giữ nguyên**.

### Tôn trọng vùng cấm

| Vùng | Khoảng cách / kết quả |
|---|---|
| 10 weld pad (`battery_rib_weld_pad_1..6`, `control_rib_weld_pad_1..4`) | Tất cả pad ở Y−330…−327; bracket phải ở Y−391…−385 → **cách ≥54 mm** theo Y (>8 mm); bracket trái còn xa hơn. Không sửa pad/rib/doubler. |
| Khe 1,2 mm side rail (Z200) ↔ track (Z198,8) | Không có part mới trong khe; **giữ nguyên 1,2 mm**. Liên kết qua bản ốp side rail + frame plate. |
| U1/U9 ngoài | Strap ngoài |Y|399…405: U1 |Y|393…396 → hở **3 mm**; U9 |Y|396…398, Z105…112 → hở **1 mm Y**, strap Z≥130 → hở **18 mm Z**; tay trong Z130…142 trên U1 top125 → **5 mm**. Không làm hẹp khe U1–belt 8 mm. |
| U3/U4 máng bùn center bay | U3/U4 ở Y±168…192; carrier trong cùng |Y|≥362.5 → **cách ≥170 mm**; không chạm/không thu hẹp máng. |
| Track belt/wrap | CAD interference **0**; tay trong Z130…142 nằm dưới nhánh trên belt tại X±250; không chạm wrap sprocket/idler/belt. |
| P3_light / ARC #30 neck / guard R20 / scraper revB | Carrier X=−250/+250; P3 rear X−840…−540; U7/U8 vùng scraper X−340…−330 → không giao, không che lỗ R20, không đổi khe scraper 0,5 mm. |
| Tháo/lắp xích, vệ sinh | 4 bracket rời, bắt bulông; không hàn vào belt/frame plate. Cần kiểm thao tác cờ lê/tay khi thay xích → `PENDING_TEST`. |

**Lưu ý kết cấu:** bracket được mô hình là part rời tiếp xúc bề mặt frame/side rail; **chưa có lỗ
bulông, backing plate, rivet-nut trong CAD**. Khi sản xuất phải khoan theo bản vẽ gia công, dùng
M8 A2/SS304 + backing/locknut cho side rail RHS 1,5 mm và M6 + đai ốc hàn/rivet-nut cho frame plate
2 mm; không bắt bulông vào vùng window rỗng hoặc belt. Chưa có FEA/load test → `PROVISIONAL_DFM`,
`PENDING_TEST`.

## 3. Khối lượng carrier & cập nhật P6

| Hạng mục | Giá trị |
|---|---:|
| Carrier CAD (4 bracket SS304 8 mm) | **0,3847 kg** (≈0,0962 kg/bracket) |
| Fastener/backing allowance chưa mô hình (M8/M6/nyloc/backing) | +0,10 kg tạm tính `PROVISIONAL_DFM` |
| P6 full 3 drafts CAD trước carrier | 132,559 kg |
| **P6 + carrier CAD** | **132,944 kg**; CoG **(−137,97; −15,09; 197,29) mm**; split **47,44/52,56%**; còn **7,056 kg** dưới 140 kg |
| P6 full 3 drafts dự kiến trước carrier (allowance) | 134,356 kg |
| **P6 + carrier dự kiến** (carrier CAD 0,385) | **134,741 kg**; CoG **(−136,62; −14,90; 197,37) mm**; split **47,48/52,52%**; còn **5,259 kg** dưới 140 kg |
| Nếu cộng thêm fastener allowance 0,10 kg | ≈134,84 kg; còn ≈5,16 kg → vẫn ≥5 kg biên |

Carrier đối xứng X/Y nên CoG carrier=(0,0;174,18) mm; thêm carrier làm CoG X nhích về trước
(−138,37→−137,97 mm CAD) và Y bớt lệch phải nhẹ (−15,13→−15,09 mm CAD), đúng chiều mong đợi.
Split CAD 47,44/52,56%, dự kiến 47,48/52,52%. Không thêm trim; chưa về baseline 48,04/51,96%.

**Phân bổ tải sơ bộ (không thay thế FEA):** 140 kg×9,81=1.373 N; chia 4 bracket → **343 N/bracket**
tĩnh; với hệ số động 2,0 → 686 N/bracket. Bracket 8 mm SS304, bản ốp 8×36 mm, tay 8×10/12 mm,
chân kẹp 8×32 mm; nên kiểm buckling/bolt bearing/rivet-nut pull-out và mỏi rung thực tế →
`PENDING_TEST`; nếu chưa có chứng nhận thì không dùng để nâng/cẩu.

## 4. Cọc/tường đỡ đầu dock — 2 phương án tham chiếu độc lập

**Không cộng khối lượng cọc/tường vào P6.** Cả hai đều nằm sau mặt sau đầu dock X=715, không giao
với đầu dock, robot, E-stop hoặc móng tay cẩu.

### Phương án A — Cọc đứng (`dock_post_mount_draft`)

| Part | Geometry |
|---|---|
| Flange sau dock | SS304 8 mm, X715…723, Y−85…85, Z230…425; **4 lỗ M8 Ø9** tại Y±62, Z270/385 — khớp đúng bản mã sau đầu dock 4,057 kg |
| Cột thép hộp | SS304 60×60×3 mm, X723…783, Y±30, Z10…450; rỗng, hàn/khớp vào flange |
| Bản mã đế | SS304 10 mm, X700…806, Y±80, Z0…10; **4 lỗ Ø14 (M12)** tại X712/794, Y±64 — neo nền cứng/bê tông (neo chưa model) |
| Máng cáp | Open U-channel SS304, X670…723, Y±45, Z175…185, 2 slot thoát nước; nằm **dưới 30 mm** so với đáy locknut R12 (Z220…226), tránh cấn ren và không tạo điểm đọng nước (thực tế cần dốc/kiểm xả) |

- Khối lượng CAD **5,9539 kg** (flange + cột + base + máng). Tổng riêng cọc + đầu dock = **10,011 kg**;
  **không cộng vào P6**.
- Bounds 136×170×450 mm.

### Phương án B — Gắn tường (`dock_wall_mount_draft`)

| Part | Geometry |
|---|---|
| Flange sau dock | SS304 8 mm, X715…723, Y−85…85, Z230…425; cùng pattern **4 lỗ M8 Ø9** Y±62, Z270/385 |
| 2 tay U/L rỗng | SS304 40×30×3 mm, X723…815, Y±20, tại Z250…280 và Z390…420 — console 100 mm từ tường |
| Bản mã tường | SS304 8 mm, X815…823, Y±150, Z170…455; **4 lỗ Ø12 (M10/M12)** tại Y±110, Z220/420 — neo tường gạch/bê tông (neo chưa model) |
| Máng cáp | Open U-channel SS304, X670…815, Y±45, Z175…185, 2 slot thoát nước; dưới locknut R12 **≥30 mm**, tránh cấn và đọng nước |

- Khối lượng CAD **8,2596 kg** (flange + 2 tay + bản mã tường + máng). Tổng riêng tay + đầu dock = **12,317 kg**;
  **không cộng vào P6**.
- Bounds 153×300×285 mm.

### Đường cáp DC 29,2 V / tín hiệu-IR

- Đầu dock có 2 gland dưới tại X670, Y=−25 (DC 29,2 V) và Y=+25 (signal/IR), locknut R12 Z220…226.
- Máng hứng/xả của cả A và B bắt đầu dưới gland tại Z175…185, mở đáy có 2 slot thoát nước; cáp đi
  xuống dưới locknut rồi mới ôm vào máng; **không bẻ ngang qua locknut R12**, không tạo vòng trũng
  dưới đầu dock. Cần dốc thực tế ≥3°, đầu thoát thấp, kiểm nước đọng/rò → `PENDING_TEST`.
- **Tuyệt đối không có dây 220 V trên đầu dock/cọc/tường này**; 220→29,2 V DC đặt rời tủ điện cố định.
  Cách ly, nối đất, dòng rò, cấp bảo vệ → **`UNVERIFIED_CERT`**.

## 5. Ước tính mô-men uốn / độ võng sơ bộ (PROVISIONAL_DFM, không phải FEA)

### Giả thiết

- Đầu dock 4,057 kg; CoG CAD phần vật liệu **(X=652,3; Y=0; Z=320,2) mm**; trọng lượng W=39,8 N.
- Lực pogo: giả thiết **4×10 N = 40 N** dọc trục X tại Z=265 (tác động theo +X vào dock; lò xo thực
  chưa đo). Va chạm nhẹ khi đỗ: **100 N** ngang theo X tại Z=320 (CoG đầu dock); đây là load-case
  giả định, không phải số đo.
- Thép SS304 E≈**193 GPa**, yield tham khảo ≥205 MPa; dầm công-xôn ngàm cứng tại chân; bỏ qua độ
  mềm bản mã, biến dạng neo, khe bulông, preload, nước/ăn mòn, rung và tải động.

### Phương án A — cọc 60×60×3

- Mô-men quán tính cột: `I=(60^4−54^4)/12 = 371.412 mm^4`; EI≈71,7 kN·m².
- **Mô-men tại chân cọc** (cao Z=10→265/320): do trọng lượng lệch so với tâm cọc
  W×(753−652,3 mm)=**4,02 N·m**; pogo 40 N×0,255 m=**10,20 N·m**; va chạm 100 N×0,310 m=**31,0 N·m**
  → tổng xấu nhất khoảng **45,2 N·m**.
- Ứng suất uốn danh nghĩa chân cột: `σ=M/(I/30)` ≈ **3,65 MPa** → SF hình học ≈**56** so yield 205 MPa.
- **Độ võng đàn hồi tại cao độ pogo (Z=265)** do pogo 40 N + va chạm 100 N: **≈0,013 mm**
  (pogo riêng ~0,003 mm; va chạm ~0,010 mm). Đây là chuyển vị lý thuyết ngàm cứng; độ lắc thực
  tế sẽ bị chi phối bởi bản mã/neo bê tông.
- **Bản mã M8:** mô-men do trọng lượng đầu dock quanh flange ≈W×62,7 mm=**2,50 N·m** → cặp
  bulông trên/dưới (cánh tay Z115 mm) chịu ≈**21,7 N** cộng thêm (≈10,9 N/bulông); lực pogo/va chạm
  chủ yếu ép dock vào bản mã. 4×M8 A2/SS304 với long đen/nyloc có biên hình học rất lớn, nhưng
  preload, rung, ăn mòn galvanic và prying chưa kiểm → `PENDING_TEST`.
- **Neo đế M12:** mô-men chân cọc 45,2 N·m / khoảng cách neo X 82 mm → cặp neo chịu ≈**551 N**
  (≈276 N/neo) + lực cắt ≈35 N/neo; bê tông/keo neo và pull-out chưa kiểm → `UNVERIFIED_CERT`.

### Phương án B — 2 tay 40×30×3, console 100 mm

- Mỗi tay rỗng: `I=(40×30^3−34×24^3)/12 = 50.832 mm^4`; hai tay: `I_total≈101.664 mm^4`.
- Tải ngang tổng 40+100=140 N tại flange; **độ võng đàn hồi tại flange ≈0,0024 mm** (rất nhỏ trong
  mô hình ngàm cứng; thực tế phụ thuộc tường/neo).
- Mô-men tổng tại tường: va chạm 140 N×0,100 m=**14,0 N·m** + trọng lượng W×(815−652,3 mm)=**6,47 N·m**
  → **≈20,5 N·m**; mỗi tay ≈10,2 N·m; ứng suất uốn danh nghĩa ≈**3,0 MPa** (SF hình học rất cao).
- Bản mã tường 8 mm, 4 neo M10/M12 Ø12: tải đứng 39,8 N + mô-men; neo tường gạch/bê tông, pull-out,
  nứt tường và độ võng thực tế **chưa kiểm** → `PENDING_TEST` / `UNVERIFIED_CERT`.

### Kết luận tải

Theo mô hình ngàm cứng lý tưởng, **cả A và B đều rất cứng và thấp ứng suất** (độ võng <0,02 mm;
ứng suất <4 MPa trong thép). Tuy nhiên đây chỉ là **ước tính sơ bộ `PROVISIONAL_DFM`**: chưa có FEA,
chưa kể độ mềm của neo bê tông/tường, khe/nhão bulông, preload M8, ăn mòn, rung và lực pogo thực.
Không được dùng kết quả này để kết luận an toàn tải; phải thử lắc/độ võng tĩnh–động, torque kiểm tra,
pull-out neo và chứng nhận kết cấu → **`PENDING_TEST`/`UNVERIFIED_CERT`**.

## 6. Kiểm tra vùng nhạy cảm & thao tác

| Kiểm tra | Kết quả |
|---|---|
| Khe 1,2 mm Z198,8…200 | Không part mới nào trong khe; bracket đi ngoài belt xuống frame plate, CAD 0 interference. |
| 6 weld pad pin + 4 control pad | Pad Y−330…−327; bracket phải Y−391…−385 → hở **≥54 mm**; không sửa weld pad/rib. |
| Máng U3/U4 | Center bay Y±168…192; bracket |Y|≥362.5 → cách **≥170 mm**; không che/thu hẹp. |
| Đường truyền lực dọc trục pogo → charging_pad Z250…280 | Robot pads X530…531; dock pogo Z265; lực pogo đi qua vỏ/flange → 4×M8 → cọc/tường. Đã có mô-men sơ bộ; đường truyền lực track → khung trước đây thiếu, nay bổ sung 4 carrier; vẫn cần kiểm bulông/rivet-nut/FAT → `PENDING_TEST`. |
| E-Stop đôi X≈490,Y±360,Z265 | Support A/B X≥715, dock head Y±85; E-stop X490,Y±360 hoàn toàn trước/ngoài; không bị che, không va; thao tác khi sạc `PENDING_TEST`. |
| LIFT-A1..A4 X±430,Y±360 | Carrier X±250 (không trùng X), dock support X≥715,Y±85 → không cản móc cẩu/không chạm; robot rời dock vẫn cẩu được. |
| Độ lùi đỗ robot | Dock tips X531 chạm pad X531; không có ray sàn; support A/B ở sau X≥715; robot lùi/tiến không vướng support. Phần tiếp cận cone ±30 Y/±15 Z vẫn chưa có receiver robot (finding cũ) → `PENDING_TEST`. |
| U1–U9 | Carrier không chạm U1/U9; U3/U4 không bị thay đổi; 0 interference toàn robot+carrier. |

## 7. Vật tư / ren

- SS304/A2 cho carrier, flange, cột, tay, bản mã; thép hộp/cột có thể thay thép sơn/mạ phù hợp môi
  trường ngoài trời nếu neo/chống ăn mòn được duyệt; CAD dùng SS304.
- **CẤM threadlock (Loctite 243) trên ren/chi tiết POM/PA6-GF**; dùng nyloc/chốt/khóa cơ khí.
  Bulông bản mã/carrier dùng long đen + nyloc hoặc khóa cơ khí; có thể dùng threadlock trên ren kim
  loại nếu quy trình duyệt (không áp dụng cho POM/PA6).

## 8. Kết luận / việc còn mở

- Đã có CAD carrier 4 bracket nối side rail ↔ track frame qua đường vòng ngoài belt; **0 interference**
  với `p6_robot_full_3drafts`, U1–U9, P3, weld pad. Mass carrier **0,3847 kg** → P6 CAD **132,944 kg**
  (CoG −137,97;−15,09;197,29; split 47,44/52,56%; dư 7,056 kg). Dự kiến có allowance **134,741 kg**
  (dư 5,259 kg). **Không cộng dock/post vào P6.**
- Phương án A: cọc SS304 60×60×3 + flange 4×M8 + base 4×M12; **5,9539 kg**; 0 interference với dock
  và docked post dock. Phương án B: tường + 2 tay + flange 4×M8 + 4 neo Ø12; **8,2596 kg**; 0 interference.
- Ước tính sơ bộ: post A M_chân≈45,2 N·m, δ≈0,013 mm, σ≈3,65 MPa; wall B M≈20,5 N·m, δ≈0,0024 mm,
  σ≈3,0 MPa (giả thiết ngàm cứng, pogo 40 N + va chạm 100 N; không phải FEA/chứng nhận).
- **PENDING_TEST:** độ võng/lắc thực tế, neo bê tông/tường, pull-out, rung, mài mòn pogo/tiếp điểm,
  IP/nước, thao tác xích/E-stop, cone receiver robot. **UNVERIFIED_CERT:** kết cấu cọc/tường/neo, cách ly
  220 V/DC, tải trọng pogo/dock.
- **Gate sản xuất CLOSED; Lô mẫu 001 HOLD**; 2 điểm DFM & scraper baseline không đổi.
- **`git diff eb1f63d -- cad`: RỖNG** (xác nhận cuối trước commit/push).

## 9. BỔ SUNG — lỗ gia công, rivet-nut / weld-nut & backing (bản mới nhất)

### 9.1 Carrier bracket (4 cái) — cập nhật hình học

- Bản ốp side rail nay đúng **SS304 dày 8 mm**: Y=±385…393, X=±250±10 (rộng20 mm), Z202…238.
- **2× M8/bracket** (tổng **8× M8 A2**): lỗ clearance **Ø9,0 mm**, trục Y, tại **X=±250, Z=211 và Z=225**
  xuyên bản ốp8 mm. Đã mô hình **8× rivet-nut M8** bên trong hộp RHS (vòng R6,5 ngoài/R4,0 trong,
  dài6 mm, Y=±377,5…383,5) để bắt vào vách side rail1,5 mm; vách RHS **chưa cắt lỗ Ø9 trong baseline**,
  phải khoan khi chế tạo (hoặc thay rivet-nut bằng backing SS3042–3 mm + nyloc bên trong hộp).
- **2× M6/bracket** (tổng **8× M6 A2**): lỗ **Ø6,5 mm**, trục Y, tại **X=±250, Z=113 và Z=125** xuyên chân
  kẹp; đã mô hình **8× weld-nut M6** (R5,0 ngoài/R3,2 trong, dài5 mm) mặt trong frame plate tại
  Y=±(356,5…361,5). Lỗ nằm trong dải vật liệu Z108…130 của frame (Z109,75…128,25), không vào window
  Z56…108; frame plate **chưa cắt lỗ trong baseline** → phải khoan/đai ốc hàn khi chế tạo.
- Carrier CAD: **20 part** = 4 bracket + 8 rivet-nut M8 + 8 weld-nut M6; mass **0,5327 kg**;
  bounds 520×810×132 mm; **0 interference** với robot full (384 part tổng).
- Lưu ý lắp: rivet-nut M8 cho vách mỏng1,5 mm cần đúng quy trình đinh tán ren + kiểm torque/pull-out;
  weld-nut M6 hàn/chống xoay vào frame2 mm; không siết quá lực làm biến dạng RHS/frame; kiểm tra lại
  khe belt/wrap sau khi siết. Các lỗ/ren đều là `PROVISIONAL_DFM`; pull-out/torque/rung `PENDING_TEST`.

### 9.2 Receiver funnel & dock flange — đối chiếu

- Receiver (thuộc `draft/robot-dock-interface`): mỗi funnel có flange SS3046 mm X500…506,
  Y=±(57…93), Z=207…235 với **2× M6 Ø6,4** tại Y=±(75±10), Z=222. Bổ sung **2× backing plate SS3042 mm**
  trong crossmember RHS tại X496,5…498,5, Y tâm±18, Z207…235, 2× Ø6,4 khớp flange; phải khoan vách trước
  crossmember Ø6,4 khi chế tạo (baseline chưa có lỗ). Receiver CAD: **4 part**, mass **0,2553 kg**.
- Bản mã đầu dock (4 mm) / cọc A hoặc tường B (8 mm): **4× M8 Ø9** đã có, tọa độ Y=±62, Z270/385 khớp
  flange; dùng M8 A2 + long đen phẳng + nyloc; kiểm độ đồng phẳng hai mặt flange trước khi siết.
- **Khối lượng/cập nhật P6 mới nhất:** P6 CAD **133,347 kg**, CoG **(−136,57; −15,10; 197,35) mm**,
  split **47,44/52,56%**, dư **6,653 kg**. P6 dự kiến (allowance) **135,144 kg**,
  CoG **(−135,24; −14,91; 197,43) mm**, split **47,47/52,53%**, dư **4,856 kg** — đạt trần cứng ≤140 kg,
  thấp hơn mục tiêu ưu tiên5 kg 0,144 kg. Dock/cọc/tường vẫn không cộng vào P6.

### 9.3 Cập nhật sau rà soát chốt — lùi miệng receiver funnel

- Miệng receiver funnel đã lùi **2,5 mm** từ X=544,5 → **X=542,0**; khe với dock contact housing X=545
  nay là **3,0 mm** (trước 0,5 mm). Throat X531, backing/mount giữ nguyên; miệng ngoài 75×47 mm,
  cavity ~71×43,5 mm vẫn đủ hình học bắt ±30 Y/±15 Z; pogo vẫn ≥12 mm thiết kế (thực tế `PENDING_TEST`).
- Receiver CAD giảm còn **0,2392 kg**; carrier **0,5327 kg**. P6 CAD **133,331 kg**,
  CoG **(−136,65; −15,11; 197,35) mm**, split **47,44/52,56%**, dư **6,669 kg**.
  P6 dự kiến **135,128 kg**, CoG **(−135,32; −14,92; 197,43) mm**, split **47,47/52,53%**, dư **4,872 kg**
  (đạt trần cứng; dưới mục tiêu ưu tiên 5 kg 0,128 kg). Tất cả 24 model gate-check **0 interference**.

## 10. CHỐT PHƯƠNG ÁN — inner L carrier & Cọc A chuẩn (bản mới nhất)

### 10.1 Cọc A chuẩn

- **Cọc A** là phương án hạ tầng sạc chuẩn trong draft; Tường B chỉ còn tham chiếu. Bản ghép chuẩn:
  `p6_docked_post_a_full_drafts` (Cọc A + đầu dock 4,057 kg + full robot flail; **0 interference**).
- Ghi chú neo bê tông & bollard bảo vệ tách rời: xem `POST_A_ANCHOR_BOLLARD_NOTES.md`.
  Khối lượng cọc A **5,9539 kg** không cộng vào P6.

### 10.2 Inner L carrier thay thế outer bracket

- **4 cụm L bracket SS304** tại X=0 và X=+250 (2 mỗi track), bắt từ **mặt trong frame plate**
  (`track_unit_light` inner plate Y=±226,5) lên **mặt dưới side rail Z200** qua đường vòng mép trong belt.
- Pad trên frame: X±15,Y±(220,5…226,5),Z108…134; **2× M6/bracket Ø6,5** tại X=xc±7,Z118; 8× weld-nut M6
  trên mặt ngoài frame Y±228,5…233,5, vùng vật liệu đặc Z108…130.
- Lower link Y±(198,5…226,5),Z128…134; riser Y±(198,5…203,5),Z130…200 — cách U2 (Y±194…197) **1,5 mm**,
  cách belt inner edge Y205 **1,5 mm**. Gusset web Y±(203,5…220,5),Z134…145 dưới nhánh belt.
- Top arm X=xc±10,Y±(198,5…366),Z188…194; adapter riser X=xc±10,Y±(341…366),Z193,5…200 bắt **side rail
  mặt dưới Z200**; **2× M8/bracket Ø9** trục Z tại X=xc,Y=±346/362; backing plate SS304 **3 mm** trong hộp
  Y±342…366,Z201,5…204,5 + 8× nyloc M8 phía trên. Vách RHS1,5 mm được khoan Ø9 khi chế tạo (baseline
  chưa cắt lỗ); không siết quá lực, dùng long đen/nyloc/khóa cơ khí.
- **Khe 1,2 mm Z198,8…200 giữ nguyên**; top arm nằm trên belt với khe **11,3 mm tại X=0**, **24,8 mm
  tại X=+250**; không chèn vào vệt belt.
- **Weld pad:** top arm Z188…194 so pad bottom Z202 → hở **8,0 mm**; adapter/backing tránh Y; nyloc gần
  nhất mép Y−338,5 so pad −330 → **8,5 mm**. U1/U9 ngoài không còn bị bracket vòng ngoài quấn; U3/U4
  center bay Y±168…192 so riser min |Y|198,5 → **6,5 mm**. ARC #30/K-factor/scraper0,5 không đổi.
- Carrier mới: **32 part**, mass **1,4935 kg**, CoG(125;0;171,79), bounds 310×739×102,5 mm, **0 interference**
  với robot; so carrier cũ0,5327 kg tăng **+0,9608 kg** do gusset/backing/nyloc; đã giảm top arm còn6 mm
  dày, X20 mm. Kết quả tổng P6 với rear flail: xem `draft/rear-cutter-flail/CAD_REPORT.md` và
  `draft/INTEGRATED_CAD_REPORT.md` §13 (full flail dự kiến **134,926 kg**, dư **5,074 kg**).
- Pull-out/torque/rung của liên kết mặt trong (M6 trên frame2 mm, M8 xuyên vách RHS1,5 mm/backing3 mm)
  chưa thử → `PENDING_TEST`; geometry mới `PROVISIONAL_DFM`.

## 11. NÂNG CẤP CUỐI — U cradle liền, common backing bar, đồng bộ M8

### 11.1 Thay đổi so 8d4ddb9

- **2 U cradle SS304 liền** (thay 4 L rời), mỗi track một chiếc, trải **X=−30…280**, hợp nhất hai trạm
  X=0/+250: pad M8 X±20 trên mặt trong frame plate; lower link Y±(202…226,5),Z128…134; riser
  **3 mm** Y±(202…205),Z130…200; gusset web Y±(203,5…220,5),Z134…145; top arm **5 mm** X±12,
  Y±(202…366),Z189…194; adapter riser Z193,5…200; **box tie** 20×10×1,5 mm X−30…280,Y±202…222,
  Z188…198 nối hai trạm. Tổng 2 U cradle = 2 part.
- **Chuẩn hóa toàn bộ M8 A2**:
  - **8× M8** xuyên pad + frame plate2 mm + **8× weld-nut M8** mặt ngoài frame, tại X=0/250±10,Z119;
    đúng dải vật liệu đặc Z108…130.
  - **8× M8** xuyên top arm/adapter + vách đáy RHS1,5 mm + **2 common backing bar SS304 4 mm** dài
    X−30…280,Y±342…366,Z201,5…205,5 + **8× nyloc M8** phía trên; lỗ Ø9 tại X=0/250,Y=±346/362.
  - Loại bỏ 8 weld-nut M6, 8 bolt M6, 4 backing plate rời; không còn điểm bắt lẻ khó cờ-lê.
- **Khe hở:**
  - **U2 ≥5 mm:** min |Y| của bracket=202 so U2 max197 → **5,0 mm** (tăng từ1,5 mm); gusset ≥6,5 mm;
    U3/U4 center bay Y±168…192 → **10,0 mm**.
  - Riser Y≤205 chạm biên trong belt tại Y=205 (0 chồng thể tích; CAD 0 interference); tie beam đáy
    Z188 so belt top: X−30≈179,5 → **8,5 mm**; X0≈176,7 →11,3 mm; X+250≈163,2 →24,8 mm.
  - Khe **1,2 mm Z198,8…200 giữ nguyên**; top arm Z189…194 so weld pad bottom Z202 → **8,0 mm**;
    common backing bar Y±342…366 so pad Y−330…−327 → ≥12 mm; nyloc gần nhất mép −338,5 → **8,5 mm**.
  - U1/U9 ngoài không còn bị bracket quấn; receiver–housing 3,0 mm; 0 interference toàn bộ model.
- **Khối lượng carrier mới:** 28 part = 2 U cradle + 2 common backing bar + 8 nyloc M8 + 8 frame bolt M8
  + 8 weld-nut M8; **2,1791 kg**, CoG(125;0;179,14), bounds310×739×103,5 mm; **0 interference**.
  So bản8d4ddb9 1,4935 kg → **+0,6856 kg**.
- **Giảm bù trong nhánh flail:** drum R36/R33,5 (2,5 mm), bearing 4 mm, vỏ belt1,0 mm, flap4 mm →
  flail P3 14,1542 kg (từ15,0313 kg, **−0,8771 kg**). Net **−0,1915 kg** so 8d4ddb9.
- **Kết quả P6 mới:** CAD **132,937 kg** (CoG −125,79;−10,22;196,93; split48,27/51,73%;
  dư7,063 kg); dự kiến **134,734 kg** (CoG −124,61;−10,10;197,02; split48,29/51,71%; dư **5,266 kg**).
  Delta so8d4ddb9: **−0,192 kg**; CoG ΔX+5,06,ΔY−0,43,ΔZ+0,63 mm; split trái−0,07 điểm %.
  `p6_docked_post_a_full_drafts` **417 part, 0 interference** (Cọc A5,9539 kg không cộng P6).
- **Khoan/lắp/mô-men tham chiếu:** xem `MACHINING_HOLES_TORQUE_NOTES.md` (M8 A2 ≈18–25 N·m tham chiếu;
  M12 neo ≈60–100 N·m tham chiếu — chỉ lập SOP, không phải nghiệm thu; `PENDING_TEST`).
- **Nhãn:** `PROVISIONAL_DFM` cho U cradle/backing bar; `PENDING_TEST` cho pull-out, torque, rung,
  kẹt bùn; `UNVERIFIED_CERT` cho kết cấu/neo bê tông/cách ly điện. **HOLD/CLOSED giữ nguyên.**
