# P4 — Tay đòn cắt gốc sau-trái (Rear-Left Root Cutter Arm)

Trạng thái: **CAD P4 đã dựng 2 trạng thái (làm việc + lò xo nhả), kiểm tra va chạm với P1/P2/P3,
xuất STEP/STL**. Không sửa cụm track, khung chính, pin hay P3.

## 1. Kết quả chính

| Hạng mục | Kết quả |
|---|---|
| Model làm việc | `cad/assemblies/p4_left_arm.py::p4_arm_working` — id `56f64697-e757-5f8d-a83c-35f60cc2f7a0` |
| Model lò xo nhả | `...::p4_arm_retracted` — id `52eed0dd-756e-5ec0-a3f0-4481d4255c3b` |
| Context làm việc / nhả | `p4_context_working` id `e01a9cbf-8f4b-5c75-bc5a-21cac2d782ce`; `p4_context_retracted` id `35916602-379c-5416-8ebf-dbe247d9be35` |
| Bounds P4 làm việc | **377,5 × 360 × 338 mm** (X −837,5…−460; Y 330…690; Z 40…378) |
| Bounds P4 lò xo nhả | **396,1 × 340 × 338 mm** (X −856,1…−460; Y 330…670; Z 40…378) |
| Context làm việc | **1 370 × 1 195 × 550 mm** (có trụ cây tham chiếu; Y −385…810) |
| Context lò xo nhả | **1 386 × 1 215 × 550 mm** (trụ cây tham chiếu r=80; Y −385…830) |
| Số part P4 | 29 part (hạ và nhả) |
| Khối lượng CAD P4 | **19,98 kg** (datasheet-adjusted 20,845 kg) |
| CoG P4 làm việc | **(−658,2; 525,4; 163,5) mm** |
| CoG P4 lò xo nhả | **(−675,9; 506,0; 163,6) mm** |
| P3 + P4 làm việc | **57,68 kg**, CoG **(−642,7; 221,6; 176,9) mm** (CAD; datasheet-adjusted xem balance doc) |

Khối lượng là khối lượng vật liệu gán trong CAD; motor BLDC/actuator P3 vẫn là vỏ thép xấp xỉ;
lò xo xoắn CAD rất nhẹ (5 vòng dây 1,2 mm quanh chốt) nên chưa đại diện cho lò xo thực.

## 2. Hình học tay đòn và đầu cắt

- Pivot: **X = −506 mm, Y = +350 mm, Z = 220 mm**; trục quay thẳng đứng.
- Tay đòn dài **250 mm** từ pivot đến tâm đầu cắt; thanh thép 10 mm (ngang) × 40 mm (cao),
  khoảng Z 200…240 mm; đầu tay đòn có boss Ø100/Ø40 để chứa trục dao.
- Vị trí làm việc (mechanical stop): tâm đầu cắt **H = (−679,5; +530) mm**; tay đòn vector
  (−173,5; +180) mm. Tấm đỡ đầu cắt 180 × 120 × 10 mm ở Z 240…250.
- Vị trí lò xo nhả: tâm đầu cắt **H = (−698,1; +510) mm**; tay đòn quay **~6,3°** về phía sau;
  đầu cắt đi vào 20 mm theo Y và lùi 18,6 mm theo X.
- Đầu cắt: **1 đĩa Ø300 × 5 mm** (dao văng 2 lưỡi 75 × 24 × 4 mm), tâm Z = 60 mm; trục dao Ø20
  trên gối ổ bi rỗng Ø90/Ø30 (Z 120…200); motor BLDC 24 V 400–500 W, mặt bích 86 mm, đặt lệch
  +80 mm theo X so với tâm dao, truyền **đai răng 1:1** (pulley Ø60, 2 pulley cách 80 mm).
- Motor body Z 278…378 mm (cao, tránh bùn); bánh đai/đai ở Z 250…265 / 255…261.
- Đĩa cắt ở Z 60; vận tốc đầu dao ở 3 000 rpm ≈ **47,1 m/s**.

## 3. Guard chạm thân cây và con lăn trượt

- **Vòng chắn** (thép 304) quanh đĩa: bán kính ngoài **158 mm**, trong 155 mm, cao Z 40…110;
  nắp vành trên Z 110…120 (ngoài 158, trong 45) nối vào gối trục.
- Khe dao–vành: 158 − 150 = **8 mm** bán kính; lưỡi nằm trong vành.
- **Con lăn trượt** thẳng đứng Ø24 × cao 50 mm, tâm cách tâm đầu cắt **148 mm** theo +Y; bán kính
  ngoài 12 → mép ngoài **160 mm**; vành ngoài 158 mm → con lăn nhô ra 2 mm và **chạm thân cây trước**.
  Con lăn nằm Z 120…170, trên nắp vành; bracket treo từ gối trục ra con lăn.
- **Trạng thái làm việc:** H = (−679,5; 530); con lăn ngoài Y = **690 mm**; vành ngoài Y = 688 mm;
  lưỡi ngoài Y = 680 mm. Trụ cây danh nghĩa r = 60 mm, tâm Y = 750 → mặt thân Y = 690: con lăn
  chạm, vành còn 2 mm, lưỡi còn **10 mm**.
- **Trạng thái lò xo nhả:** H = (−698,1; 510); con lăn ngoài Y = **670 mm**; trụ cây tham chiếu r = 80 mm
  (tâm Y = 750) có mặt thân Y = 670: con lăn chạm, lưỡi ngoài Y = 660 → còn **10 mm**.
- **Hành trình nhả thực tế 20 mm** (theo Y của tâm đầu cắt). Giới hạn bởi P3: bánh tỳ chống sụp trái
  của P3 nằm ở Y 306…336, Z 0…80; khi tâm đầu cắt xuống Y = 510, vành P4 có mép trong Y = 352,
  còn **16 mm** khe với bánh P3. Nhả sâu hơn sẽ va bánh tỳ/link P3 (P3 không được sửa).
  Khe 6 mm của phương án 30 mm cũ đã bị loại vì không đủ thoát bùn; 20 mm là hành trình an toàn
  hiện tại, đủ cho thân cây r ≈ 60–80 mm (mặt thân 690…670).

## 4. Lò xo hồi vị / nhả

- Mô hình **lò xo xoắn 5 vòng** quanh trục pivot (bán kính lõi 8 mm, dây 1,2 mm, Z 250…262),
  đặt trên tấm trên cùng; một đầu tì khung, một đầu tì tay đòn (chi tiết tang chưa vẽ).
- Làm việc bình thường: lò xo giữ tay đòn ở mechanical stop; khi con lăn gặp thân cây/obstacle đi vào,
  tay đòn quay vào trong (lùi) nén/xoắn lò xo; qua vật cản lò xo đẩy tay đòn trở lại stop.
- Chưa tính mô-men xoắn lò xo, độ cứng, preload, giảm chấn hay dao động; cần chọn lò xo thực tế.
- Chưa có cơ cấu **gập vận chuyển** riêng: P4 mới có 2 trạng thái làm việc và nhả. Gập toàn bộ
  tay đòn vào phủ bì 770 mm là bài toán riêng (P3 tower/đầu cắt Ø300 cản trở); xem §7.

## 5. Gá lắp và kết nối với P2/P3

- Tấm trên cùng P4: thép 304, **X −540…−460, Y 330…385, Z 240…250**, bắt lên mặt trên thanh dọc
  trái của khung P2 (P2 side rail Z 200…240, Y 330…385); có lỗ pivot Ø16.
- Chốt pivot tiêu chuẩn **Ø12** (r 6,0), lỗ Ø12,2 trong tay đòn và tấm trên; đầu chốt Ø18; đi qua
  tay đòn, tấm trên và lõi lò xo (khe hở lò xo–chốt 0,8 mm).
- Tay đòn/đầu cắt nằm dưới P3 tower (P3 tower bắt đầu Z 250) và sau đuôi xích; không sửa P1/P2/P3.
- Tấm đỡ đầu cắt (180 × 120 × 10) ở Z 240…250; gá motor 110 × 110, 4 standoff; motor và đầu cắt
  là một cụm quay cùng tay đòn.

## 6. Kiểm tra va chạm

| Kiểm tra | Kết quả |
|---|---|
| P4 làm việc — 29 part | **OK — 0 cặp chồng khối** |
| P4 lò xo nhả — 29 part | **OK — 0 cặp chồng khối** |
| Context P1+P2+P3 + trụ cây r=60 — làm việc (119 part) | **OK — 0 cặp chồng khối** |
| Context P1+P2+P3 + trụ cây r=90 — nhả (119 part) | **OK — 0 cặp chồng khối** |

- Con lăn P4 chạm trụ cây tham chiếu tại đúng mặt thân (tiếp xúc, không chồng thể tích).
- Đã kiểm **quét cung trung gian**: 5 mốc 0/5/10/15/20 mm (context P1+P2+P3+trụ cây tham chiếu)
  đều **0 cặp chồng khối**; khe vành–bánh tỳ P3 giảm đơn điệu 36→16 mm. Các model `p4_context_mid_05`,
  `p4_context_mid_10`, `p4_context_mid_15` có id lần lượt `a94f7135-48b6-50b2-acdb-2840a593c50f`,
  `31130918-cf68-5761-a947-f4226ea8ca4f`, `e8cfa27f-956d-535b-b364-d0765334a949`.
- Context có trụ cây tham chiếu nên bounds Y lớn (810/840 mm); không phải phủ bì robot.

## 7. Cân bằng, khối lượng và giới hạn

- **P4 nặng 19,98 kg** (CAD; datasheet-adjusted 20,845 kg), CoG tại Y = +525,3 mm — treo xa bên trái.
- **P3 + P4 = 57,68 kg** CAD (datasheet-adjusted 59,17 kg), CoG Y = **+221,6 mm** CAD.
  Với track gauge ≈ 590 mm (Y ±295), đây là lệch trái rất lớn; cần đối trọng/đặt lại pin hoặc
  giảm khối lượng đầu cắt/P4 trước khi vận hành. Đây là cảnh báo cân bằng nghiêm trọng, không chỉ
  là số tham khảo.
- P4 cũng tạo mô-men uốn lớn tại tấm trên cùng/pivot (khoảng 19,98 kg × 9,81 × (525−350) mm ≈
  34 N·m tĩnh quanh trục X tại tầm Y=350, chưa kể tải động). Chưa FEA; cần kiểm tấm trên, chốt
  pivot Ø12 và liên kết vào P2.
- Lò xo CAD 5 vòng rất nhẹ (~9 g) — chưa phải lò xo thực; cần chọn dây/lõi và tính mô-men.
- Motor P4 là vỏ thép rỗng xấp xỉ, chưa có datasheet; chưa chọn driver/ESC/cầu chì/đai/ổ bi.
- Chưa có cơ cấu gập vận chuyển; chưa kiểm rung, va đập, tiếng ồn, mài mòn dao, lực kẹt cỏ.
- Đầu cắt P4 dùng 1 đĩa Ø300; lưỡi ở Z=60 (trong dải 40–80); hướng mở dưới là cửa nạp/xả cỏ.
- Chưa kiểm cắt thân cây có đường kính >160 mm (r>80) vì hành trình nhả 20 mm bị P3 giới hạn.

## 8. File xuất

| File | Nội dung |
|---|---|
| `cad/exports/P4_left_arm_working.step` | STEP toàn cụm P4 ở trạng thái làm việc |
| `cad/exports/P4_left_arm_working.stl` | STL toàn cụm P4 ở trạng thái làm việc |
| `cad/exports/P4_left_arm_retracted.step` | STEP toàn cụm P4 ở trạng thái lò xo nhả |
| `cad/exports/P4_left_arm_retracted.stl` | STL toàn cụm P4 ở trạng thái lò xo nhả |

Ảnh: `cad/exports/p4_arm_working.png`, `p4_arm_retracted.png`, `p4_context_working.png`,
`p4_context_retracted.png`, `p4_context_working_top.png`.
