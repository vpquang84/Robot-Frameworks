# P3 — Cụm dàn cắt sau (Rear Mower Deck)

Trạng thái: **P3 CAD chi tiết khái niệm đã dựng, kiểm tra va chạm 2 trạng thái, xuất STEP/STL/DXF**.
Chỉ sửa/thêm cụm dàn cắt sau; không sửa track, khung chính, pin hay tay đòn P4.

## 1. Kết quả chính

| Hạng mục | Kết quả |
|---|---|
| Model hạ cắt | `cad/assemblies/p3_rear_deck.py::p3_rear_deck_lower` — id `dccffccc-3873-51b9-932d-79dd2466f9d2` |
| Model nâng | `...::p3_rear_deck_raised` — id `2ab335a4-b586-5eef-8271-79259c4b6e8f` |
| Model context hạ/nâng (P1+P2) | `p3_context_lower` id `ec03785e-48fb-5cc0-ba1c-80c353e71651`; `p3_context_raised` id `34acedde-afb4-5016-bbb6-d76d689fbb8f` |
| Bounds P3 hạ | **480 × 715 × 380 mm** (X −840…−360; Y −339…+376; Z 0…380) |
| Bounds P3 nâng | **482,9 × 715 × 338 mm** (X −842,9…−360; Y −339…+376; Z 110…448) |
| Bounds context hạ | **1 370 × 770 × 380 mm** (robot P1+P2+dec) |
| Bounds context nâng | **1 373 × 770 × 448 mm** (deck dịch sau 2,86 mm khi nâng) |
| Interference P3 hạ/nâng | **OK — 0 cặp chồng khối** (58 part mỗi trạng thái) |
| Interference context hạ/nâng | **OK — 0 cặp chồng khối** với 2 track + khung P2 (89 part) |
| Khối lượng CAD | **37,70 kg** tổng cụm P3 (gồm cả gá, tháp, actuator, links) |
| Khối lượng nhóm deck (di chuyển theo deck) | **28,88 kg** |
| CoG nhóm deck — hạ | **(−674,4; 0,0; 151,9) mm** |
| CoG nhóm deck — nâng | **(−677,2; 0,0; 261,9) mm** |
| CoG toàn cụm P3 — hạ | (−634,6; 60,6; 184,0) mm |
| Mô-men tĩnh nhóm deck quanh trục pivot chassis | **35,2 N·m** hạ; **36,1 N·m** nâng |
| Lực actuator tĩnh bậc 1 | **~299 N** hạ; **~283 N** nâng (actuator chọn 1 000 N) |

Khối lượng lấy từ vật liệu gán trong CAD. Motor BLDC và actuator đang là vỏ thép xấp xỉ, chưa
phải khối lượng datasheet; cần thay bằng số nhà cung cấp khi có. Chưa có FEA/động lực học/va đập.

## 2. Bố trí và kích thước bao

- Treo sau đuôi xích: đuôi xích P1 ở X = −519,7 mm; deck ở X −840…−540 mm → khe hở **20,3 mm**
  ở trạng thái hạ (lớn hơn khi nâng do deck dịch sau 2,86 mm).
- Bề rộng deck 600 mm (Y ±300), nằm gọn trong phủ bì robot 770 mm.
- Deck hạ: đáy Z = **40 mm**, đỉnh Z = 140 mm. Deck nâng: đáy **150 mm**, đỉnh 250 mm
  (dịch lên 110 mm, dịch sau 2,86 mm — liên kết 4 thanh giữ deck nằm ngang).
- Hai disc Ø300: tâm (X −690, Y +140, Z 55) và (X −690, Y −140, Z 73). Chúng chồng 20 mm theo Y,
  nhưng **lệch cao độ 18 mm** nên không va nhau.
- Vùng quét của 2 disc: 300 + 300 − 20 = **580 mm**; deck rộng 600 mm → 10 mm mỗi bên.
  (Yêu cầu ghi “bề rộng cắt 600 mm”; hai đĩa Ø300 chồng 20 mm chỉ cho 580 mm — xem §8.)
- Mép trước/sau deck mở ở dưới (cửa nạp cỏ/xả cỏ); skirt kín hai bên, môi trên trước/sau.
- Bốn góc trước của top plate/skirt/lip có khoét **20 × 50 mm** để tránh 2 drop gá P2 khi deck nâng
  (drop P2 X −560…−540, Y ±250…300). Nhờ vậy context nâng 0 va chạm.

## 3. Bộ cắt và truyền động

| Hạng mục | Chi tiết |
|---|---|
| Motor cắt | 2 × BLDC công nghiệp 24 V 400–500 W, mặt bích vuông 86 mm, IP65 (mô hình: flange 86×86×8; body rỗng Ø80/Ø60, cao 100; trục Ø12) |
| Vị trí motor | X −585, Y ±140; flange Z 230–238; body Z 238–338 → **cao trên deck**, tránh bùn/nước |
| Truyền động | mỗi motor → dây đai răng → pulley trục dao Ø60 (1:1) → trục dao Ø20 trên 2 gối |
| Pulley | motor và trục dao đều Ø60, rộng 15, tâm Z = 205; cặp bánh cách nhau 105 mm |
| Belt | đai răng vòng kín, tiết diện 5,5 × 6 mm, vòng pitch ~400 mm; 2 đai độc lập |
| Trục dao | Ø20, từ Z 47 đến 215, hai gối ổ bi trong housing rỗng Ø90/Ø30 (Z 140–197); housing bắt trên top plate |
| Đĩa cắt | 2 × Ø300 × 5 mm, lỗ tâm Ø20; 2 dao văng mỗi đĩa (dài 75 × rộng 24 × dày 4 mm), quét trong bán kính 150 mm |
| Tốc độ | motor 3 000 rpm, đai 1:1 → đĩa 3 000 rpm; vận tốc đầu dao Ø300 ≈ **47,1 m/s** |
| Bảo vệ | vành/skirt deck 304; tấm che đai 304 (Z 220–225) có lỗ trục motor; 4 standoff; hai bánh tỳ sau Ø80 |

**Các mục chưa có datasheet:** mã motor 24 V 400–500 W, đường kính trục, dòng định mức, mã đai
bánh răng, ổ bi, BMS (BMS thuộc P2). Kích thước motor trong CAD là khối bao theo yêu cầu
“mặt bích vuông 80/86 mm”.

## 4. Liên kết 4 thanh song song

- Thanh trên/dưới mỗi bên dài **200 mm** (tâm–tâm), tiết diện 20 × 10 mm, lỗ chốt Ø12.
- Pivot phía chassis: X = **−550 mm**, Z = **170** (dưới) và **230** (trên), mặt phẳng Y = ±315.
- Pivot phía deck (hạ): X = **−740,8 mm**, Z = **110** (dưới) và **170** (trên).
- Pivot phía deck (nâng): X = **−743,65 mm**, Z = **220** (dưới) và **280** (trên).
- Deck dịch **(−2,86; 0; +110) mm** khi nâng; bốn thanh song song giữ deck luôn nằm ngang.
- Chốt: 4 chốt chassis (Ø11,2 trong lỗ Ø12), 2 chốt deck dưới, 1 trục xoay trên xuyên hai bên
  (Ø11,2; nối hai thanh trên), 1 chốt clevis actuator, 1 chốt móc actuator. Adapter gá 2 bên
  là thép 304 dày 6 mm, bắt vào mặt ngoài drop P2.

## 5. Xi lanh điện và cơ cấu tự nổi (floating)

- Chọn actuator 24 V, IP65/66, lực danh định **1 000 N**, hành trình **120 mm** (thuộc dải 100–150 mm).
  Mô hình dùng body Ø44 dài 160 mm + rod Ø10; khối lượng CAD là vỏ thép xấp xỉ.
- Actuator đặt bên trái (Y = 330), gắn qua chốt vào tháp cố định trên chassis; đầu rod dùng clevis
  chữ U kẹp quanh cần actuator ở Y = 325…335, chốt Ø10 — không đặt rod trong cùng mặt phẳng
  với cần (tránh chồng khối).
- Cần actuator nối cứng vào **lower link trái** tại pivot chassis dưới; vector cần ở hạ
  (−80, +100) mm, ở nâng quay **+31,9°** (thanh dưới quay từ −17,5° lên +14,5°).
- Khoảng cách anchor–cần: **hạ 259,6 mm → nâng 189,9 mm** = actuator **rút 69,7 mm**;
  còn dư ~50 mm hành trình cho slot/nổi.
- **Slotted mount:** tháp actuator có rãnh đứng **60 × 14 mm**; chốt treo actuator chạy trong rãnh,
  cho phép deck nổi 3–5 cm khi cắt mà không bị actuator giữ cứng. Trong CAD chốt đang ở giữa rãnh;
  hành trình nổi đầy đủ chưa mô phỏng.
- Lực actuator tĩnh bậc 1: **~299 N** (hạ) / **~283 N** (nâng) → nhỏ hơn 1 000 N; nhưng chưa tính
  ma sát, quán tính, va đập, lực kẹt đất. Cần kiểm lại khi có datasheet và tải thực tế.

## 6. Bánh tỳ chống sụp (anti-scalp)

- 2 bánh cao su Ø80 × rộng 30 mm, tâm X = **−800 mm**, Y = **±321 mm**, Z = **40 mm** (hạ);
  đáy Z = 0 khi hạ, **Z = 110 mm khi nâng**.
- Bánh nằm ngoài vùng quét dao; bracket 304 dày 6 mm bắt ngoài skirt, không sửa track.

## 7. Kiểm tra va chạm và kích thước

- `cad model interference` trên P3 hạ: **OK — 0 cặp chồng** (58 part).
- `cad model interference` trên P3 nâng: **OK — 0 cặp chồng** (58 part).
- `cad model interference` trên context P1+P2 hạ: **OK — 0 cặp chồng** (89 part).
- `cad model interference` trên context P1+P2 nâng: **OK — 0 cặp chồng** (89 part).
- Tổng dài context hạ = **1 370 mm** (giữ C-10); nâng = **1 372,9 mm** (deck dịch sau 2,86 mm).
- **Chỉ kiểm 2 trạng thái biên hạ/nâng**; chưa quét toàn bộ đường trung gian. Các khoét góc trước
  được làm để tránh drop P2, nhưng cần kiểm hành trình liên tục khi hoàn thiện.
- Chưa kiểm va chạm với người/vật cản bên ngoài, cỏ, rãnh; chỉ kiểm hình học nội bộ robot.

## 8. Giới hạn và điểm cần xác nhận

1. **Vùng cắt 580 mm**, không phải 600 mm: 2×Ø300 − 20 mm chồng = 580 mm; deck rộng 600 mm.
   Nếu bắt buộc đủ 600 mm phải tăng đường kính đĩa hoặc bỏ chồng mép.
2. **Motor/actuator chưa có datasheet**; khối lượng 37,7 kg có thể thay đổi. Motor 2×400–500 W
   đang là khối bao; chưa chọn driver/ESC, relay/contactor, cầu chì nhánh.
3. **Actuator 1000 N/120 mm** là lựa chọn sơ bộ; lực tĩnh 299 N chưa tính động lực/va đập/ma sát.
   Kiểm tra cơ cấu rút 70 mm và slot nổi 60 mm khi có mẫu.
4. **Ổ bi/trục dao**: mới mô hình 2 gối rỗng Ø90/Ø30, chưa chọn ổ bi, vòng phớt, mỡ, khe hở nhiệt.
5. **Khung/đai**: chưa tính lực căng đai, dao văng, rung; chưa FEA. Tấm 304/SS400 dày 3–6 mm là
   kích thước khái niệm.
6. **Mở trước/sau phía dưới** là cửa nạp/xả; chưa có tấm chắn đá/vật lạ, chưa có khóa bảo trì lưỡi.
7. **Bốn góc trước deck khoét 20 × 50 mm** để tránh drop P2 — đây là chi tiết thêm vào P3; nếu
   thay gá P2 thì cần cập nhật lại.
8. **Chưa kiểm đường trung gian**, chưa kiểm rung, tiếng ồn, độ mòn dao, lực va chạm gốc cây.
9. Khối lượng P3 37,7 kg chiếm phần lớn mục tiêu robot 95–105 kg; cần cân lại toàn robot khi
   có khối lượng P1/P2 thực.

## 9. File xuất

| File | Nội dung |
|---|---|
| `cad/exports/P3_rear_mower_deck_lower.step` | STEP AP242 toàn cụm P3 ở trạng thái hạ |
| `cad/exports/P3_rear_mower_deck_lower.stl` | STL toàn cụm P3 ở trạng thái hạ |
| `cad/exports/P3_rear_mower_deck_raised.step` | STEP AP242 toàn cụm P3 ở trạng thái nâng |
| `cad/exports/P3_rear_mower_deck_raised.stl` | STL toàn cụm P3 ở trạng thái nâng |
| `cad/exports/P3_deck_top_plate.dxf` | Flat pattern 300×600, lỗ trục Ø32, khoét góc (CUT 1:1) |
| `cad/exports/P3_adapter_plate.dxf` | Flat pattern adapter 70×100×6, 2 lỗ Ø12 (CUT 1:1) |
| `cad/exports/P3_deck_pivot_bracket.dxf` | Flat pattern bracket 80×120×6, 2 lỗ Ø12 (CUT 1:1) |
| `cad/exports/P3_deck_side_skirt.dxf` | Flat pattern skirt 280×94×3 (CUT 1:1) |
| `cad/exports/P3_mount_pin_section.dxf` | Bản vẽ tham chiếu mặt cắt gá/pin, tỉ lệ 2:1, layer REF/CENTER/NOTE — **không phải file cắt** |

Ảnh: `cad/exports/p3_rear_deck_lower.png`, `p3_rear_deck_raised.png`,
`p3_rear_deck_raised_side.png`, `p3_context_raised.png`; ảnh DXF: `P3_mount_pin_section.png`,
`P3_deck_top_plate_dxf.png`, `P3_adapter_plate_dxf.png`.
