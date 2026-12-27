# DRAFT branch `draft/sensor-harness-estop` — P6 sensor / harness / E-stop / lifting anchors

**Baseline CAD:** `eb1f63d` (frozen); **hồ sơ:** `f785ed7` / hiện tại chỉ tài liệu; **không ghi đè CAD/STEP/STL gốc**.
**Trạng thái:** `DRAFT_BRANCH` — mọi kích thước/khối lượng mới dưới đây là **`PROVISIONAL_DFM`**;
chưa có mẫu đo → **`PENDING_TEST`**; E-stop wiring/anchor chịu lực chưa test → **`PENDING_TEST`**,
không dùng như chứng nhận. Gate sản xuất vẫn **CLOSED**, lô mẫu 001 **HOLD**.
Không thay đổi 2 điểm DFM (neck 0,203 mm; K-factor/guard ring) hay khe scraper baseline 0,5 mm.

## 1. Bố trí cảm biến & giá đỡ

Baseline P5 đã có LiDAR 2D ở X 435…525, Y ±45, Z 665…735; RTK ở X −330…−270, Y ±30, Z 780…800;
RTK base X −330…−270, Y ±50, Z 250…260. Branch **giữ nguyên vị trí/bao baseline** của LiDAR và RTK
(không che vùng quét, không vượt chiều cao 800 mm), chỉ bổ sung giá đỡ/đệm và IMU + chỗ dự phòng camera.

| Hạng mục | Vị trí / mount (mm) | Vật liệu / kết cấu | Khối lượng dự kiến | Nhãn |
|---|---|---|---:|---|
| LiDAR 2D | giữ X 435…525, Y ±45, Z 665…735; mặt quét Z=700 | giữ baseline; đệm silicone dưới chân | 0,90 kg | `BASELINE_CAD` vị trí; đệm `PROVISIONAL_DFM` |
| GNSS/RTK antenna + folding mast | giữ X −330…−270, Y ±30, Z 780…800; base Z 250…260 | giữ baseline; thêm đệm elastomer ở base, kiểm khóa hinge | 0,80 kg | `BASELINE_CAD` vị trí; đệm `PROVISIONAL_DFM` |
| IMU | rear crossmember top **X −485, Y 0, Z 240…243**; pad 60×60×3 mm; 4× M4 rivet nut/clamp trong RHS; 4 đệm silicone Ø15×5 | pad SS304 3 mm; module IMU 40×40×15; datum top Z≈248 | 0,12 kg | `PROVISIONAL_DFM` |
| Camera/depth **tùy chọn** | giữ dưới mặt quét: pad dự phòng X 500…520, Y ±25, Z 600…603, gắn bracket từ guard post; chưa chọn camera | SS304 bracket 2 mm + shield; **chưa có trong baseline CAD** | 0,35 kg (reserve) | `PROVISIONAL_DFM` / FOV `PENDING_TEST` |
| Giá guard/mast cảm biến | theo baseline; thay pad/đệm, không thay đổi đường bao | SS304/steel; không nhôm | 0,90 kg | `PROVISIONAL_DFM` |
| Đệm chống rung | LiDAR/RTK/IMU/camera: silicone/EPDM 40–60 Shore A, 4–8 điểm | không ép cứng khung; kiểm tần số sau lắp | 0,18 kg | `PENDING_TEST` |
| Harness + đầu nối + strain relief | xem §2; 2× M12 bulkhead trên mặt sau hộp (branch-only), M12 A-coded IP67 | cáp 24V/signal; kẹp, grommet, nhãn | 0,60 kg | `PROVISIONAL_DFM` |
| Misc (vít, nhãn, dây buộc) | — | A2 stainless + POM/PA kẹp; **không threadlock trên POM** | 0,15 kg | `PROVISIONAL_DFM` |
| **Tổng gói cảm biến** |  |  | **4,00 kg** | Đối chiếu dòng P5 4,0 kg baseline — **tái phân bổ**, không cộng thêm nếu P5 cũ được thay thế |

### Nguyên tắc chống rung / datum / tầm nhìn

- IMU pad là mặt phẳng datum gia công phẳng ≤0,1 mm, định vị bằng 2 chốt Ø4 + 2 vít M4; đệm silicone
  chỉ cách ly rung, không dùng làm chuẩn đo. Ghi hướng trục IMU lên nhãn; kiểm lại sau khi siết.
- LiDAR/RTK giữ nguyên vị trí baseline; **không** đặt bracket/dây phía trước mặt quét Z=700 hoặc trên
  mặt RTK Z=780…800. Không thêm vật cao hơn 800 mm.
- Camera/depth là **tùy chọn**; pad dự phòng nằm dưới mặt quét (Z 600…603) và không được che bởi dock.
  Nếu chọn camera, kiểm FOV tại vị trí dock (pedestal X 545…565) bằng test/snapshot; chưa có kết luận.
- Không dùng nhôm cho bracket; SS304/steel + đệm silicone, vít A2-70.

## 2. Tuyến cáp 24 V & tín hiệu — tách khỏi 220 V và vùng nhiệt

### Tuyến đề xuất

1. **Đầu nối vào hộp:** đề xuất 2× **M12 A-coded IP67 bulkhead** trên mặt sau hộp (X=−450) vùng
   Y −180…−110, Z 280…320 (branch-only; chưa có trong CAD baseline). Trong baseline, hộp chỉ có
   M16 gland ở Y=−325, X=−225, Z=270; **không dùng chung đường với 220 V dock**.
2. Từ mặt sau hộp X=−450 → vòng theo **rear crossmember X −500…−470** (dưới/ngoài vùng khe tản nhiệt)
   → chạy dọc **left side rail Y +330…+385**, Z≈245…255 → IMU tại (−485;0;243), RTK base (−330;0;250),
   hai E-stop ở phía trước. Camera (nếu có) rẽ nhánh tại front guard.
3. **Cấm chạy cáp qua:** mặt trên hộp/heat sink/fan (Z 354…402), vùng quét LiDAR Z 665…735, vùng RTK
   Z 780…800, khe bánh/idler P3, khoang scraper/belt, hoặc tuyến 220 V dock (X 820…890, Y=−610, Z=140).
4. Khoảng cách đề nghị: ≥ **30 mm** từ heatsink/fan/đường 220 V; 24 V và signal đi chung bó có vỏ bọc
   nhưng **tách vật lý** khỏi 220 V (≥50 mm hoặc harness riêng); dây 24 V dùng cầu chì/relay riêng.

### Kẹp, strain relief, đầu nối, bán kính uốn

- Kẹp POM/PA6-GF hoặc kẹp SS304 có lớp đệm EPDM mỗi **250 mm** dọc side rail; tại đầu nối M12 dùng
  **strain relief** và vòng chống kéo (tug test 50 N giữ 1 phút — `PENDING_TEST`).
- Đầu nối cảm biến: **M12 A-coded IP67** (LiDAR/RTK/camera tùy chọn); IMU dùng M8/M12 IP67 hoặc đổ keo
  kín theo nhà cung cấp; đầu nối hộp là 2× M12 bulkhead IP67.
- Bán kính uốn tối thiểu: **≥4×OD**; ví dụ cáp 24 V Ø8 mm → **≥32 mm**; cáp signal Ø6 mm → **≥24 mm**
  (theo datasheet cáp cụ thể; hiện là `PROVISIONAL_DFM`). Không ép cáp qua bán kính <20 mm.
- Tại hộp, tạo vòng drip loop nhỏ **dưới đầu nối** nhưng trên đường thoát nước, không đặt trên fan;
  dùng nhãn `24V/SIGNAL` và `220V` tách màu.
- Chưa có test continuity/shield/isolation hay nhiệt cáp → **`PENDING_TEST`**.

## 3. E-Stop & 4 điểm móc cẩu/neo

### E-Stop đôi, bảo vệ, tiếp cận 2 phía

- Bố trí **2 nút E-Stop** (một bên trái, một bên phải) tại **X≈480, Y≈±360, Z≈265** trên bracket đầu
  side rail phía trước, trước LiDAR guard base (X 420…500, Y ±96) và dưới mặt quét Z=700.
- Nút mushroom Ø40 mm đỏ, **2 kênh NC** mỗi nút, nối series vào mạch dừng an toàn; có manual reset;
  nhãn `E-STOP`/mũi tên. Hai nút cách hai phía thân robot để người đứng cạnh trái/phải đều với tới.
- Mỗi nút có **U-guard SS304 2 mm** bọc phía ngoài/trước, mở phía trên trong để tay với vào; guard
  không vượt quá Y±385 và không che mặt quay/dock; liên kết bằng vít M4 + weld/nut chống tuột.
- Khối lượng dự kiến: 2 nút + 2 guard + bracket + nhãn ≈ **0,80 kg** (`PROVISIONAL_DFM`).
- Chưa có test chức năng E-stop, thời gian dừng, chống va quệt hay IP → **`PENDING_TEST`**.

### 4 điểm cẩu/neo — PROVISIONAL, chưa chứng nhận

- 4 điểm **LIFT-A1…A4** trên đỉnh side rail tại **X=±430, Y=±360, Z=240** (đối xứng); mỗi điểm là pad
  SS304 3 mm 60×50 mm + 4× M6 vít/clamp hoặc hàn nhãn FAT (không dùng để thay weld map), cùng **M8 eye
  bolt/D-ring có WLL** (chưa chọn nhà cung cấp). Điểm này tránh P4 top plate (X −540…−460, Y 330…385,
  Z 240…244), E-Stop (X≈480), battery/box (Y −325…−85), LiDAR guard, dock.
- Tính tải **PROVISIONAL** cho m làm tròn **140 kg** (trần trên):
  - Trọng lượng W = 140 × 9,81 ≈ **1 373 N**; 4 điểm chia đều → **343 N/điểm** tĩnh.
  - Hệ số động khi nâng **2,0** → **686 N/điểm**; nếu xấu nhất chỉ 2 điểm chia tải → **1 373 N/điểm**.
  - Hệ số an toàn tĩnh thiết kế đề xuất **SF=4,0** (so với chảy/đứt của chi tiết neo) → yêu cầu proof/thiết kế
    tối thiểu **2 746 N/điểm** nếu chia đều; **5 492 N/điểm** nếu giả định 2 điểm chịu tải. Chọn **≥5,5 kN**
    proof mỗi điểm để bao trường hợp 2 điểm.
  - Chỉ là tính toán sơ bộ; chưa có chứng nhận móc/cáp/eye bolt, chưa kiểm weld HAZ/chân pad, chưa load test
    → **`PROVISIONAL_DFM` + `PENDING_TEST` + `UNVERIFIED_CERT`** (không dùng để nâng người/thiết bị thật).
- Khối lượng dự kiến 4 pad + eye/D-ring + M6 ≈ **0,80 kg**; thêm vít/khóa ren (chỉ trên kim loại) **0,10 kg**.

## 4. Khối lượng, ngân sách & CoG

| Hạng mục | Khối lượng | Phân loại |
|---|---:|---|
| Gói cảm biến (tái phân bổ P5 baseline 4,0 kg) | **4,00 kg** | `PROVISIONAL_DFM`; P5 baseline đã có |
| E-Stop đôi + guard | 0,80 kg | `PROVISIONAL_DFM`, `PENDING_TEST` |
| 4 điểm cẩu/neo + vít kim loại | 0,90 kg | `PROVISIONAL_DFM`, `UNVERIFIED_CERT` |
| Harness/đầu nối phụ cho E-stop/hooks | 0,20 kg | `PROVISIONAL_DFM` |
| **Tổng phát sinh ngoài P5 4,0 kg** | **1,90 kg** | `PROVISIONAL_DFM` |

- Nếu 4,0 kg cảm biến được **thay thế** dòng P5 4,0 kg baseline: tổng P6 dự kiến **127,67 + 1,90 = 129,57 kg**;
  còn **10,43 kg** trong trần 140 kg.
- Nếu tính cả 4,0 kg là phát sinh mới: **133,57 kg**; còn **6,43 kg**; vẫn ≤140 kg nhưng phải cập nhật BOM/CoG.
- CoG (xấp xỉ, E-stop/hooks gần trước/side): chưa chốt; cần thêm khối lượng vào bảng CoG trước khi đổi baseline;
  không dùng con số này để thay CoG `(−145,6; −11,6; 194,7)` của baseline.

## 5. Danh sách interference/clearance cần kiểm tra (P6_robot & P6_docked)

| Kiểm tra | Vùng/đối tượng | Yêu cầu tối thiểu | Trạng thái |
|---|---|---|---:|
| IMU pad | rear crossmember X −500…−470, Z240; P3 hanger X −540…−537, P4 top plate X −540…−460 | không chồng; pad không vượt Z>250; ≥10 mm tới P4/P3 | `PENDING_TEST` |
| E-Stop trái/phải | X≈480, Y ±(340…385), Z 240…300; LiDAR guard base X420…500,Y±96; dock guide Y±400…430,Z25…70 | nằm trong Y±385; không che scan; không chạm dock | `PENDING_TEST` |
| 4 lifting anchors | X±430,Y±360,Z240; P4 top plate X−540…−460,Y330…385; battery/box Y−325…−85 | ≥10 mm tới P4/battery/box; không che E-Stop; không vướng dock | `PENDING_TEST` |
| LiDAR/RTK FOV | scan plane Z700; RTK Z780…800; camera optional Z600 | không che; camera FOV test khi docked | `PENDING_TEST` |
| 24 V harness | left side rail Y+330…385, Z245…255; box X−450; 220 V dock X820…890,Y−610,Z140 | cách 220 V ≥50 mm/khay riêng; cách heatsink/fan ≥30 mm; bend ≥4×OD | `PENDING_TEST` |
| M12 bulkhead | mặt sau hộp X=−450,Y−180…−110,Z280…320 | không đâm driver/heat sink; IP67; strain relief | `PENDING_TEST` |
| Docked | P6_docked: robot + dock 13 part; E-stop/hooks phía trước X≈430…500, Y±360 | không chạm charger X600…800,Y−720…−460; không che pogo/guide | `PENDING_TEST` |

## 6. FASTENERS / THREADLOCK (tách riêng)

- Vít A2-70 M4/M6/M8 + washer/lock; threadlock **chỉ trên ren kim loại** (eye bolt/pad/chassis), **cấm
  Loctite 243 trên ren/chi tiết POM**; kẹp POM/PA dùng nyloc/bu lông hoặc ren kim loại chèn.
- Khối lượng fastener/threadlock phụ ước tính nằm trong 0,9 kg allowance hiện tại; nếu vượt phải cập nhật
  `bom/p6_fasteners_threadlock.csv` và BOM tổng; misc seals/inserts/consumables vẫn tách riêng 0,6 kg.
- Chưa có BOM as-built; tất cả **`PROVISIONAL_DFM` / `PENDING_TEST`**.
