# DRAFT `rear-cutter-flail` — single flail rotor / single-bar alternative report

**Baseline CAD gốc:** `eb1f63d`; **draft trước:** `8c69afe` / `82fa6e8`; **Cọc A chuẩn:**
`386a096` / `0bb6f7e`. **Trạng thái:** Lô mẫu 001 **HOLD**, Gate sản xuất **CLOSED**;
`git diff eb1f63d -- cad` rỗng; 4 CSV header-only; không sửa 2 điểm DFM (ARC #30 neck 0,203 mm;
guard-ring K-factor) hay khe scraper baseline 0,5 mm. **Không threadlock trên POM/PA6-GF.**

Toàn bộ geometry trục băm/bracket/backing mới: **`PROVISIONAL_DFM`**; nhiệt/trượt/độ căng đai, rung,
mài mòn pogo/funnel, pull-out liên kết mặt trong, độ võng/lắc Cọc A: **`PENDING_TEST`**;
cách ly 220 V/DC, nối đất, dòng rò, chứng nhận kết cấu/neo bê tông: **`UNVERIFIED_CERT`**.

## 1. Model / interference / export

| Model | ID | Part | Bounds (mm) | Interference |
|---|---|---:|---|---:|
| `rear_cutter_flail_draft` (P3 thay thế) | `088e711c-ccfb-5b60-ba3b-419401228b45` | 44 | 304,5×600×295 | **0** |
| `rear_cutter_single_bar_draft` (alt) | `cc3b49ee-4e22-516d-b36e-0f6df6077507` | 26 | 311,5×600×291 | **0** |
| `p6_robot_full_drafts` (toàn bộ draft + flail) | `3c8b0f4c-1308-5221-aef1-b7e47834ad3b` | **401** | 1.384×1.088×800 | **0** |
| `p6_docked_post_a_full_drafts` (full + dock + Cọc A) | `bf62274f-d034-5e94-ba51-ff45d5883c22` | **421** | 1.648×1.088×800 | **0** |
| `p6_robot_full_single_bar_alt_draft` (alt) | `66090f5d-0a9b-50d3-a234-c0494a6b67f0` | 383 | 1.384×1.088×800 | **0** |
| `track_chassis_carrier_draft` (inner L) | `191ac170-ebc0-5ee9-aac7-ba3c4faa081f` | **32** | 310×739×102,5 | **0** |
| `p6_robot_full_3drafts` tham chiếu | `0e740f46-6c21-5021-aafb-870bda03351a` | 364 | 1.382×1.088×800 | **0** |
| `robot_dock_interface_draft` (2 funnel + 2 backing) | `8594db11-2997-5fe3-ba55-840ce63d4561` | 4 | 45,5×225×47 | **0** |

- Script: `draft/rear-cutter-flail/cad/rear_cutter_flail_draft.py`.
- Export STEP/STL: `draft/rear-cutter-flail/exports/rear_cutter_flail_draft.*`,
  `rear_cutter_single_bar_draft.*`, `p6_robot_full_drafts.*`, `p6_docked_post_a_full_drafts.*`,
  `p6_robot_full_single_bar_alt_draft.*`.
- Gate-check: **ALL CHECKS PASSED** trên toàn bộ model hiện có (bao gồm 5 model mới); 0 interference.

## 2. Cụm trục băm thay thế cụm đĩa kép

### Cấu tạo chính

- **Rotor trục ngang Y** tại X=−700, Z=75: drum thép rỗng R36/R33 dài430 mm (Y−215…215); trục rỗng
  R12/R7 dài505 mm (Y−245…260); 2 end hub R12…33; **12 flail hammer** thép 400, mỗi quả 4×30×24 mm,
  phân bố Y=−198…+198 bước36 mm, trạng thái treo dưới (đáy rotor ≈Z15).
- **Gối trục:** 2 bearing plate SS304 6 mm tại Y±222…228, X−740…−660, Z50…138, bắt lên đáy deck
  Z138, có lỗ Ø25 cho trục; trục quay trong gối (bạc/ổ chưa chọn thương mại).
- **Motor:** BLDC ngang trục Y tại X=−600, Z=266; body vòng R40/R30 dài90 mm (Y145…235); trục R10
  Y230…262; **puly motor R30** và **puly rotor R30** (cùng đường kính, đai 1:1) tại Y246…258;
  đai vòng kín trong mặt phẳng XZ, R_out36,5/R_in30,5, rộng12 mm (đai thẳng + ôm hai puly).
- **Giá motor:** tấm SS304 6 mm X−645…−555, Y150…235, Z220…226 + 2 trụ Ø10 tại X−630/−570,
  Y=+228, Z140,5…220, bắt lên deck top Z140,5, nằm ngoài mặt nạ bảo vệ cũ (Y≤215) và ngoài U6 (Y80…130).
- **Tensioner:** con lăn idler POM R18 dày12 mm tại tâm (−698,5; Y=252; Z≈195,9), đặt lệch 54,8 mm
  theo pháp tuyến ngoài đường nối tâm puly; tay SS304 4 mm nối trục quay cố định (−640, Y≈260, Z200)
  với tâm idler; chốt trục quay Ø10 xuyên tay + tấm chắn; tay nằm ngoài mặt belt (Y258,2…262) và
  không còn chồng với belt/idler (0 interference). Có thể điều chỉnh hành trình ±3 mm bằng rãnh trục quay.
- **Mặt nạ bao cũ:** giữ nguyên `belt_guard_2mm` + 4 guard posts của P3 baseline để U5/U6 (underbody)
  vẫn khớp; bổ sung **vỏ chắn văng/belt** SS304 1,5 mm tại Y262,5…264, X−770…−580, Z30…310, có lỗ
  trục tensioner, đi xuyên rãnh cắt trên deck top; deck top mới dày2,5 mm có rãnh cắt X−772…−578,
  Y243…267 cho đai/puly/vỏ.
- **Chắn văng rubber:** tấm sau X−836…−830, Y±220, Z25…80 (treo dưới rear lip) và tấm trước
  X−630…−624, Y±220, Z20…80; ngăn đá/bùn văng ra trước/sau; chưa thử rung/va đập → `PENDING_TEST`.

### Kiểm tra khe hở & vùng cấm

| Kiểm tra | Kết quả CAD |
|---|---|
| Belt top ↔ top arm inner L-carrier | Top arm Z188…194, X=0 belt top≈176,7 → hở **≈11,3 mm**; X=+250 belt top≈163,2 → hở **≈24,8 mm**; 0 interference. |
| Rotor/flail ↔ deck & track | Rotor đáy Z≈15, deck top Z138; flails trong deck X−760…−640,Y±198; 0 interference với deck/skirt/lip/hanger; track units X≥−519, P3 deck X≤−540 → không giao. |
| Belt/puly ↔ cover/guard | Belt Y246…258; vỏ chắn Y262,5…264 → hở4,5 mm; tay tensioner Y258,2…262 → hở0,2 mm belt, 0,5 mm vỏ; 0 interference. |
| Belt/puly ↔ U1–U9 | U1 Y393…396; U2 Y±194…197; U3/U4 Y±168…192; belt/guard Y246…264 → U1/U2/U3/U4 không giao; U5 Y±215…216 Z200…218, U6 Z218…220 Y±80…130: vỏ chắn Y262+ / motor Y145…235 Z230+ → không giao; 0 interference. |
| Rotor/scraper revB | Scraper track ở X−358…−330; rotor P3 X−760…−640 → cách xa; khe scraper baseline 0,5 mm không đổi. |
| E-Stop/LIFT/receiver | E-Stop X≈490,Y±360; LIFT X±430; receiver X500…542,Y±112,5; P3 mới X≤−540,Y±220; không giao. |
| Cọc A & lùi đỗ | `p6_docked_post_a_full_drafts` 421 part **0 interference**; P3/deck mới X≤−540 + rotor đuôi X−760…−640; cọc A X723…783; robot lùi/đỗ không vướng; E-Stop vẫn hở. |
| U1/U9 outer mud flap | Các bracket outer cũ đã được thay bằng L bracket mặt trong; X±? mới X0/+250,Y≤366 → không còn crom/chắn U1/U9 ngoài; 0 interference. |

## 3. Liên kết khung–xích mặt trong (inner L + gusset + backing)

- **4 cụm L bracket SS304** (2 mỗi track) tại **X=0 và X=+250**, bắt từ **mặt trong track frame plate**
  (Y=±226,5) lên side rail (`p6_chassis_thin`) bằng đường vòng qua **mép trong của belt**:
  - Pad trên mặt trong frame plate: X±15, Y±(220,5…226,5), Z108…134; **2× M6** tại X=xc±7,Z118;
    8× weld-nut M6 trên mặt ngoài frame plate (Y±228,5…233,5) đúng vùng vật liệu đặc Z108…130.
  - Lower link Y±(198,5…226,5), Z128…134; riser Y±(198,5…203,5), Z130…200 — nằm cách U2 (Y194…197)
    **1,5 mm** và cách belt inner edge (Y205) **1,5 mm**.
  - Gusset web Y±(203,5…220,5), Z134…145 trong vùng dưới nhánh belt, không chạm belt/U3/U4.
  - Top arm dài Y±(198,5…366), Z188…194, X=xc±10; adapter riser Y±(341…366), Z193,5…200 bắt vào
    **mặt dưới side rail Z200**; **2× M8/bracket (8×M8 A2)** xuyên qua top arm/adapter, trục Z, tại
    X=xc,Y=±346/362; backing plate SS304 **3 mm** nằm trong hộp side rail tại Y±342…366,
    Z201,5…204,5 + nyloc M8 phía trên. Vách đáy RHS1,5 mm chưa cắt lỗ trong baseline → khoan Ø9 khi
    chế tạo, không siết quá lực.
  - **Giữ khe 1,2 mm Z198,8…200**: bracket mặt trong không chèn vào khe belt/side rail; top arm nằm trên
    belt, adapter chỉ chạm mặt dưới side rail Z200 để bắt bulông.
  - **10 weld pad:** pad ở Y−330…−327; top arm Z188…194 → hở thẳng đứng **8,0 mm**; adapter/backing/
    nyloc nằm cách pad **≥8 mm** theo Y (adapter Y−366…−341, nyloc gần nhất tâmY−346 bán kính7,5 →
    mép −338,5 so pad −330 → **8,5 mm**); không chạm weld pad. Không sửa ARC #30/K-factor/scraper.
  - **U1–U9:** U2 1,5 mm; U3/U4 center bay Y±168…192 → riser min |Y|198,5 → **6,5 mm**; U1/U9 ngoài
    không còn bị bracket vòng ngoài cản; 0 interference.
- Carrier CAD **1,4935 kg** (32 part = 4 bracket L + 8 bolt M6 + 8 weld-nut M6 + 4 backing SS3043 mm +
  8 nyloc M8), CoG=(125;0;171,79) mm. So trước (0,5327 kg) **+0,9608 kg**; đã giảm top arm còn 6 mm,
  X rộng20 mm để bù khối lượng; không thêm chi tiết phụ khác.
- Kết cấu/neo mặt trong chưa có FEA/pull-out/torque thực → `PROVISIONAL_DFM`/`PENDING_TEST`.

## 4. Khối lượng, CoG, split — đối chiếu

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| `p6_robot_full_3drafts` (tham chiếu cũ, đĩa kép) | 132,559 | (−138,37; −15,13; 197,36) | 47,44 / 52,56 | 7,441 |
| `robot_dock_interface_draft` (chỉ receiver) | 0,2392 | (512,36; 0; 218,99) | — | — |
| **Full flail CAD** `p6_robot_full_drafts` | **133,129** | **(−130,85; −9,79; 196,30)** | **48,34 / 51,66** | **6,871** |
| **Full flail dự kiến** (allowance) | **134,926** | **(−129,60; −9,67; 196,39)** | **48,36 / 51,64** | **5,074** |
| **Alt 1 thanh cắt CAD** | **130,054** | **(−116,31; −15,42; 200,44)** | **47,39 / 52,61** | **9,946** |
| **Alt 1 thanh cắt dự kiến** | **131,851** | **(−115,23; −15,23; 200,48)** | **47,42 / 52,58** | **8,149** |

- Delta flail so `p6_robot_full_3drafts`: khối lượng **+0,570 kg** CAD (132,559→133,129);
  CoG X **+7,52 mm** (về trước), Y **+5,34 mm** (bớt lệch phải), Z **−1,06 mm**;
  split trái **+0,90 điểm %** (47,44→48,34%). So `p6_robot_full_3drafts_with_carrier_and_receiver_draft`
  (133,331 kg): flail CAD **−0,202 kg**, CoG X +5,80, Y +5,32, Z −1,05 mm.
- Delta single-bar so `p6_robot_full_3drafts`: khối lượng **−2,505 kg** CAD; CoG X **+22,06 mm**,
  Y **−0,29 mm**, Z **+3,08 mm**; split trái **−0,05 điểm %** (47,44→47,39%).
- **Flail P3** = **15,0313 kg** (CAD; baseline P3 cũ 16,1939 kg → **−1,1626 kg**), CoG=(−673,66;46,74;138,83).
  **Single-bar P3** = **11,956 kg** CAD → **−4,2379 kg** so baseline. Single-bar nhẹ hơn flail
  **3,075 kg**, nhưng chỉ một thanh ngang bán kính cắt ~150 mm (vùng cắt hẹp hơn đáng kể so với rotor
  flail/đĩa kép 600 mm) — đây là phương án thay thế để so sánh, không phải cấu hình đề xuất chính.
- Allowance sensor 1,90 + underbody 2,30 giữ nguyên; carrier/receiver/flail dùng CAD mass thực đo.
  **Kết luận ngân sách:** flail dự kiến **134,926 kg ≤140 kg**, dư **5,074 kg** (đạt mức ưu tiên ≥5 kg);
  alt 131,851 kg dư 8,149 kg. Dock/cọc A 5,9539 kg và đầu dock 4,057 kg **không cộng vào P6**.

## 5. Tải đai/trục băm & giới hạn (chưa phải chứng nhận)

- **Bố trí đai:** 2 puly R30 (đường kính pitch ≈60 mm), khoảng cách tâm ≈215,6 mm, đai rộng12 mm,
  tỉ số 1:1; motor gắn trên tấm SS304 6 mm + 2 trụ Ø10; tensioner POM R18 + tay SS304 4 mm.
- Chưa có thông số motor thực (mô-men, rpm, dòng, nhiệt), chưa chọn mã đai, chưa có lực căng ban đầu
  hay kiểm tra trượt. Cần tính/kiểm thực tế: mô-men khởi động & danh định, lực vòng đai, lực căng,
  đường kính puly nhỏ, số răng/bước đai nếu dùng đai răng, nhiệt độ, mài mòn, tiếng ồn, kẹt bùn/cỏ,
  phanh/quán tính rotor, lực ly tâm flail; **tất cả `PENDING_TEST`**, không suy diễn từ CAD.
- Rotor/drum/flail/bearings chưa có FEA, chưa cân bằng động, chưa kiểm mỏi; khe rôtor-deck/guard/flap
  chưa thử với rung/bùn/đá. Không vận hành thật khi chưa có chứng nhận an toàn cơ khí.
- **Tensioner idler** POM: **không dùng threadlock trên POM/PA6-GF**; khóa cơ khí/chốt/ren kim loại.
- Vỏ chắn văng/belt SS304, motor mount và backing plate: `PROVISIONAL_DFM`; kiểm độ cứng/rung va đập
  `PENDING_TEST`; nguồn/cách ly 220 V–DC, nối đất/dòng rò `UNVERIFIED_CERT`.

## 6. Kết luận

- Đã thay cụm đĩa kép bằng **1 trục băm đơn** có motor kéo đai, puly, tensioner POM, gối trục và
  chắn văng; giữ deck/lip/skirt/hanger/mặt nạ trên để U5/U6 còn khớp; **0 interference** trên flail,
  full robot, docked Cọc A và alt single-bar.
- Đã thay carrier vòng ngoài bằng **4 inner L bracket + gusset + backing SS304 3 mm + M8/M6 xuyên/nyloc
  đúng vùng vật liệu đặc**; giữ khe1,2 mm, U2 gap1,5 mm, weld pad ≥8 mm, U1–U9 không gãy.
- Flail dự kiến **134,926 kg** (dư **5,074 kg**); alt single-bar **131,851 kg** (dư **8,149 kg**);
  Cọc A chuẩn 5,9539 kg không cộng P6. Còn `PENDING_TEST`/`UNVERIFIED_CERT` cho đai/trục, pull-out,
  rung, pogo/funnel, IP67, neo bê tông và cách ly điện.
- **Gate sản xuất CLOSED; Lô mẫu 001 HOLD**; `git diff eb1f63d -- cad` rỗng; 4 CSV header-only.

## 7. CẬP NHẬT — tối ưu flail bù thép U cradle & delta so 8d4ddb9

- Thay carrier bằng 2 U cradle liền + common backing bar SS3044 mm + đồng bộ M8 (xem
  `draft/track-chassis-interface/CAD_REPORT.md` §11): carrier 1,4935→**2,1791 kg (+0,6856 kg)**;
  U2 gap 1,5→**5,0 mm**.
- Giảm bù trong flail: drum rỗng R36/R33→**R36/R33,5 (2,5 mm)**; bearing plate6→**4 mm**; vỏ chặn
  belt SS3041,5→**1,0 mm**; chắn văng rubber6→**4 mm**; motor/puly R30, tensioner POM R18, 12 flail
  giữ nguyên. **Flail P3: 14,1542 kg** (từ15,0313; **−0,8771 kg**), CoG(−672,19;45,72;141,28) mm;
  so baseline P3 16,1939 → **−2,0397 kg**; 44 part, **0 interference**.
- Models hiện tại: `rear_cutter_flail_draft` ID `088e711c-ccfb-5b60-ba3b-419401228b45` (44 part);
  `p6_robot_full_drafts` ID `3c8b0f4c-1308-5221-aef1-b7e47834ad3b` (**397 part**);
  `p6_docked_post_a_full_drafts` ID `bf62274f-d034-5e94-ba51-ff45d5883c22` (**417 part**);
  `p6_robot_full_single_bar_alt_draft` ID `66090f5d-0a9b-50d3-a234-c0494a6b67f0` (383 part);
  tất cả **0 interference**.

| Cấu hình | Tổng (kg) | CoG X,Y,Z (mm) | Trái / phải (%) | Dư 140 kg |
|---|---:|---|---:|---:|
| 8d4ddb9 full flail CAD (tham chiếu) | 133,129 | (−130,85; −9,79; 196,30) | 48,34 / 51,66 | 6,871 |
| **Full flail CAD hiện tại** | **132,937** | **(−125,79; −10,22; 196,93)** | **48,27 / 51,73** | **7,063** |
| **Full flail dự kiến** (allowance) | **134,734** | **(−124,61; −10,10; 197,02)** | **48,29 / 51,71** | **5,266** |
| **Alt 1 thanh cắt CAD hiện tại** | **130,740** | **(−115,04; −15,34; 200,41)** | **47,40 / 52,60** | **9,260** |
| **Alt 1 thanh cắt dự kiến** | **132,537** | **(−113,98; −15,15; 200,45)** | **47,43 / 52,57** | **7,463** |

- Delta so8d4ddb9: full CAD/design **−0,192 kg**; CoG CAD ΔX **+5,06 mm**, ΔY **−0,43 mm**, ΔZ **+0,63 mm**;
  split trái **−0,07 điểm %**; flail P3−0,8771 kg bù cradle +0,6856 kg; alt tăng+0,686 kg do cradle.
- **Ngân sách:** full flail dự kiến134,734 kg ≤140, dư **5,266 kg** (đạt ≥5 kg); dock/cọc A 5,9539 kg
  không cộng P6. **Gate-check ALL CHECKS PASSED; HOLD/CLOSED; không ESCALATE_HUMAN_REQUIRED.**
- Tải đai/trục/flail sau tối ưu vẫn chưa FEA/thử nghiệm: drum2,5 mm, bearing4 mm, vỏ1,0 mm, flap4 mm,
  đai/puly/tensioner/nhiệt/trượt/rung → `PENDING_TEST`; kết cấu/neo/cách ly → `UNVERIFIED_CERT`.
