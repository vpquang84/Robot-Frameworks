# Yêu cầu thiết kế — Robot cắt cỏ bánh xích v2

Trạng thái: **baseline yêu cầu đã được xác nhận ngày 2026-12-25** (12 mục §12 của kế hoạch trước).
Tài liệu này thay thế toàn bộ yêu cầu của robot `claw_robot` cũ; kế hoạch thiết kế chi tiết nằm ở
[system-design.md](system-design.md).

## 0. Phạm vi

- Thiết kế **robot cắt cỏ bánh xích mới**, không kế thừa URDF, link, frame, part hay thuật toán của
  robot cũ.
- Giữ lại **môi trường mô phỏng** (world, model môi trường, script sinh world, tài liệu môi trường).
- Dùng **text-to-cad** (`cad` CLI, build123d) cho CAD; repo là nguồn sự thật duy nhất.
- Giai đoạn hiện tại: tài liệu yêu cầu + kiến trúc + **khối bao CAD P0**; chưa có chi tiết chế tạo.

## 1. Đơn vị và hệ tọa độ

| Hạng mục | Quy ước |
|---|---|
| Hình học CAD | mm |
| Bao hình / khe hở báo cáo | mm (ghi rõ nếu dùng m) |
| Gốc tọa độ mô hình | +X tiến, +Y trái, +Z lên, Z = 0 tại mặt đất/mặt tiếp xúc xích |
| Điện | V, A, Ah, W, Wh |
| Khối lượng | kg (CAD báo theo thể tích × mật độ) |

## 2. Môi trường làm việc (đã xác nhận)

| Tham số | Giá trị |
|---|---|
| Quy hoạch vườn | Lưới vuông: cây cách cây **1,5 m**; hàng cách hàng **1,5 m** |
| Thân cây | Bán kính **0,06 m**; cao **0,55 m** |
| Tán cây | z = **0,85 m** |
| Lối đi thông thủy | ~**1,38 m** (1,5 m − 2 × 0,06 m) |
| Mương | Rộng **0,8 m** × sâu **0,8 m**, cách hàng **0,5 m** |
| Nền đất | Ẩm/sình nhẹ mùa mưa miền Tây; **lún 3–5 cm** |
| Cỏ | Cao **15–30 cm** |
| Khoảng sáng gầm yêu cầu | **≥ 130 mm** |

Ghi chú: world hiện có trong `sim/worlds/` là môi trường legacy (hàng cách 4 m, chưa có nền sình
và mương theo lưới 1,5 m). **Cần sinh lại world** theo bảng này trước khi nghiệm thu mô phỏng;
đây là việc của bước cập nhật môi trường, không làm thay đổi baseline cơ khí.

## 3. Yêu cầu chức năng

| Mã | Yêu cầu |
|---|---|
| F-01 | Robot bánh xích 2 dải độc lập, skid-steer; tự hành cắt cỏ trong vườn. |
| F-02 | Cắt cỏ bằng **2 motor cắt**: một cụm trung tâm, một cụm trên tay đòn phía sau bên trái. |
| F-03 | Cụm trung tâm có vùng cắt **±0,30 m (600 mm)**; tay đòn trái dài **250 mm**; tay đòn có cơ cấu gập, lò xo hồi vị, đầu cắt không được cắt vào thân cây. |
| F-04 | Cắt theo **2 lượt/lối** (hoặc đan lưới vuông góc 2 chiều) để phủ cả hai phía hàng cây. |
| F-05 | Nguồn: **1 module pin 8S LFP 100 Ah (~2,56 kWh)**, đủ cho **2 giờ sử dụng liên tục**; sạc qua dock; module tháo nhanh. |
| F-06 | Tự về dock sạc: bản đồ + RTK-GNSS (có base station) + IMU + odometry + LiDAR 2D + giám sát từ xa. |
| F-07 | Dock đặt phía trước, nguồn 220 V ở đầu lối, có mái che. |
| F-08 | Chống nước và tản nhiệt theo cấp IP quy định tại §4. |
| F-09 | Khoang pin trọng tâm thấp giữa thân; rút bên hông phải hoặc mở nắp trên; không vướng tay đòn sau-trái. |
| F-10 | Thi công prototype: thép SS400 / inox 304 cắt laser, chấn gấp, hàn, lắp bulông; hạn chế đúc khuôn. |
| F-11 | Các cụm thiết kế theo module, dễ lắp ráp, tháo thay, bảo dưỡng. |
| F-12 | Dọn repo cũ, tạo tag/nhánh legacy trước khi xoá. |

## 4. Thông số kỹ thuật đã chốt

### 4.1 Xích và quy mô

| Hạng mục | Giá trị |
|---|---|
| Xích | Cao su vòng kín (không mắt nối), **180 × 60 × 36**; chu vi **2 160 mm**; có vấu dẫn hướng trong và vấu dẫn động |
| Cụm tăng xích | Có (bánh căng + cơ cấu căng) |
| Chiều dài cụm track (mục tiêu) | ~**0,92 m** |
| Phủ bì máy (mục tiêu) | ~**1,15 × 0,77 m** |
| Khối lượng mục tiêu | **~140 kg** (người dùng chốt nâng mục tiêu 2026-12-26, mở P6; giữ xích 180×60×36, pin 23 kg, không nhôm, hộp in 3D ASA/PETG, bỏ đối trọng). 90 kg không đạt; xem C-12 và `mass-audit-90kg.md`. |
| Số dải xích | 2, độc lập, skid-steer |

### 4.2 Truyền động

| Hạng mục | Giá trị |
|---|---|
| Motor | 2 × động cơ DC công nghiệp **24 V, 250 W**, khung 90 mm |
| Hộp giảm tốc | 2 × hộp công nghiệp **5GU**, tỉ số **1/50** (~36 rpm), cốt ra **Ø15 mm** có rãnh cavet, mặt bích **90 × 90 mm** |
| Phanh | **Phanh điện từ (E-brake)** |
| Bánh răng/đĩa xích | Nhông xích cao su tiêu chuẩn (9 răng cho bước 60 mm là mục tiêu kỹ thuật; chốt theo nhà cung cấp xích) |

### 4.3 Hệ cắt cỏ

| Hạng mục | Giá trị |
|---|---|
| Motor cắt | 2 × motor BLDC công nghiệp mặt bích vuông **80/86 mm**, **24 V, 400–500 W**, **3 000 rpm**, **IP65** |
| Truyền động cắt | Dây đai răng sang ổ bi giữ trục đĩa cắt |
| Đĩa cắt | ~**Ø300 mm**, dao văng (swing blade) |
| Cụm trung tâm | Vùng cắt **±0,30 m (600 mm)** |
| Tay đòn sau trái | Chiều dài **250 mm**; có lò xo hồi vị tránh gốc cây; cơ cấu gập |
| Số motor cắt | 2 (1 trung tâm, 1 sau-trái) |

### 4.4 Pin và điện

| Hạng mục | Giá trị |
|---|---|
| Pin | **1 module 8S LFP 100 Ah**, 25,6 V danh định (đầy 29,2 V), ~**2,56 kWh** |
| Thời gian mục tiêu | **2 giờ sử dụng liên tục** |
| Sạc | Qua dock (robot về dock), hoặc tháo module sạc rời |
| Điện áp hệ thống | **24 V trực tiếp** (8S LFP) |
| Dây nguồn | **6 AWG** |
| Cầu chì tổng | **80 A** |
| Giắc nguồn pin | Công nghiệp, chống nước, chịu tải **≥ 100 A** |

### 4.5 Chống nước / tản nhiệt

| Hạng mục | Yêu cầu |
|---|---|
| Hộp điều khiển | Nhôm đúc, **IP67**; áp lưng driver/ESC vào đáy hộp qua **thermal pad** để tản nhiệt thụ động; đi dây qua **cable gland IP68** hoặc giắc tròn chống nước |
| Hộp pin | Nhôm kín **IP67**; gioăng silicone; **van cân bằng áp suất IP68**; áp mặt lưng BMS vào thành vỏ nhôm để tản nhiệt; giắc nguồn chống nước ≥100 A |
| Điện áp cách ly/ăn mòn | Dùng long đen/vật liệu cách điện tại mối ghép thép–nhôm; vật liệu 304 cho chi tiết ẩm |

### 4.6 Tự hành / dock / cảm biến

| Hạng mục | Yêu cầu |
|---|---|
| Bản đồ | Có (map vườn/lối, geofence) |
| Định vị | RTK-GNSS có base station; IMU; odometry từ motor |
| Cảm biến | LiDAR 2D; (camera, siêu âm/ToF, bumper bổ sung để an toàn) |
| Giám sát | Giám sát từ xa |
| Dock | Mũi trước; nguồn 220 V đầu lối; có mái che; tiếp điểm sạc tự căn chỉnh |

### 4.7 Thi công / lắp ráp

| Hạng mục | Yêu cầu |
|---|---|
| Vật liệu | Thép **SS400** hoặc inox **304** cho kết cấu; chi tiết mòn dùng UHMWPE/POM; ốc inox 304 |
| Gia công | Cắt laser + chấn gấp + hàn + lắp bulông; **hạn chế đúc khuôn** |
| Thay thế | Module pin tháo rời; cụm track/mower/tay đòn tháo bằng bulông + giắc nhanh |
| Bảo vệ | Vành chắn lưỡi, máng xả cỏ, E-stop, phanh, khoá nguồn khi bảo dưỡng |

## 5. Giao diện và ràng buộc

- **Cơ khí:** track unit bắt vào khung gầm bằng bulông; khoang pin thấp giữa thân; tay đòn sau-trái
  không chắn cửa rút pin; cụm mower trung tâm tháo rời; dock đặt trước, không cản lối đi.
- **Điện:** bus 24 V; 2 driver di chuyển + 2 ESC/BLDC cắt; 1 driver actuator gập; BMS; cầu chì tổng 80 A;
  cầu chì nhánh; DC-DC 24 V → 12 V/5 V cho máy tính/cảm biến; E-stop cắt động lực; connectors IP67/IP68.
- **Pin/dock:** tiếp điểm sạc ở mũi; BMS bảo vệ quá sạc/quá xả/quá dòng/quá nhiệt; dock có bộ sạc
  CC/CV 8S LFP (điện áp sạc ≤29,2 V), bảo vệ quá áp; robot chỉ sạc khi đã tắt mower và gập tay đòn.
- **An toàn:** lưỡi luôn che kín; robot dừng khi mất tín hiệu/va chạm/nghiêng; phanh E-brake khi mất điện;
  khoá bảo trì; không cắt khi nắp mở/đang sạc.

## 6. Tiêu chí nghiệm thu (ban đầu)

| Mã | Tiêu chí | Cách kiểm |
|---|---|---|
| AC-01 | Xích 180×60×36 khớp nhông/bánh căng; vòng xích đúng chu vi 2 160 mm; căng xích có hành trình; tháo/thay được | CAD P1 + đo mẫu xích |
| AC-02 | Cụm track/robot đạt bao hình mục tiêu (hoặc sai lệch được duyệt); khối lượng mục tiêu ~140 kg theo cấu hình chốt P6 (C-12); ngân sách BOM 140,0 kg; cần cân lại CAD chi tiết | CAD mass properties + BOM mass audit |
| AC-03 | Khoảng sáng gầm ≥130 mm tĩnh; dự trù lún 30–50 mm; áp lực đất ≤ mục tiêu | CAD + tính toán |
| AC-04 | 2 motor cắt 24 V 400–500 W hoạt động; vùng cắt 600 mm + tay đòn trái 250 mm phủ đủ theo phương án đã chốt | CAD P3/P4 + thử |
| AC-05 | Tay đòn gập/làm việc; lò xo hồi vị; đầu cắt không cắt vào thân cây; không va chạm xích/khung | CAD ranges + interference |
| AC-06 | 1 module 8S LFP 100 Ah; 2 giờ sử dụng liên tục với tải đo thực tế; sạc qua dock | thử dòng/năng lượng + dock |
| AC-07 | Tự về dock, căn chỉnh, sạc; dock đạt IP yêu cầu; có mái che | test hiện trường/mô phỏng |
| AC-08 | Hộp điều khiển IP67, hộp pin IP67, cable gland IP68, van IP68; nhiệt độ BMS/driver trong giới hạn | kiểm IP + đo nhiệt |
| AC-09 | Robot tự hành bám hàng/lối; bản đồ; RTK/IMU/odometry/LiDAR; giám sát từ xa | test mô phỏng/field |
| AC-10 | Kết cấu tháo lắp, thay pin, thay lưỡi, thay xích, tháo mower trong thời gian mục tiêu | quy trình + thử |
| AC-11 | Repo sạch theo cấu trúc mới; tag/nhánh legacy-robot; tài liệu requirements/system-design; P0 envelope có kiểm tra | git + file audit |

## 7. Các điểm C-01…C-07 đã chốt (2026-12-25) và kết quả P1/P2

Ngày 2026-12-25 người dùng đã chốt phương án xử lý C-01 → C-07. Bảng dưới ghi quyết định và
trạng thái thực hiện; P1/P2 CAD đã dựng theo các quyết định này.

| Mã | Quyết định đã chốt | Trạng thái / bằng chứng |
|---|---|---|
| C-01 | Giữ phủ bì **~0,77–0,80 m** (không tăng 1,00 m). Giải va chạm bằng cách treo **toàn bộ cụm mower 600 mm phía sau đuôi xích** (rear-mounted), ngoài vùng track. | **Đã thực hiện trong P1/P2:** phủ bì rộng 770 mm; deck placeholder X −840…−540 mm, sau đuôi xích (−519,7 mm); `cad model interference` P1+P2: **0 cặp chồng**. |
| C-02 | Chấp nhận cụm track dài ~**0,99 m** (khoảng cách tâm 840 mm, nhông 9 răng Øbước 175,4 mm, bánh căng Ø130 mm); thu gọn bumper trước/sau; tổng chiều dài mục tiêu ~**1,20 m**. | **P1:** center distance 840 mm; chu vi pitch 2 160 mm; cụm track đo **1 017 × 180 × 198,8 mm** (vòng pitch 993 mm; vỏ xích ngoài 1 017 mm). P1 unit: 0 cặp chồng. Tổng chiều dài thực tế P1+P2: **1 370 mm** — xem C-10. |
| C-03 | Dùng **2 đĩa Ø300 mm** đặt so le/chồng mép **20 mm** trên cùng deck 600 mm; truyền động dây đai từ motor cắt; không dùng đĩa Ø600. | **Đã dựng P3** (2 trạng thái): 2 đĩa Ø300 lệch cao độ 18 mm, 2 motor BLDC, 2 đai răng, trục dao trên 2 gối. Vùng quét hình học 2×300 − 20 = **580 mm** (deck 600 mm) — cần xác nhận có chấp nhận 580 mm hay không. |
| C-04 | Giữ pack **8S LFP 100 Ah (2,56 kWh)** cho khoang pin P2; theo dõi công suất trung bình thực tế (dự kiến **950–1 050 W**) sau khi có mẫu thử. | P2 mới có khối bao pin 400 × 300 × 140 mm; chưa gán cell/BMS. 2,30 kWh khả dụng (DoD 90%) tương ứng **2,19–2,42 h** ở 1 050–950 W; cần đo thực tế. |
| C-05 | Bổ sung **vòng bảo vệ có con lăn trượt chạm thân cây trước** và **cơ cấu lò xo nhả hành trình** cho tay đòn ở P4. | **Đã dựng P4:** vòng 304 r158/155, con lăn Ø24 lệch 148 mm (mép ngoài 160 mm); lưỡi Ø300 ngoài cùng Y=680, con lăn Y=690. Chốt pivot nâng lên chuẩn **Ø12** (lỗ Ø12,2). Hành trình nhả giảm còn **20 mm** (đầu cắt Y 530→510); khe tới bánh tỳ P3 còn **16 mm** (phương án 30 mm/khe 6 mm bị loại vì dễ kẹt bùn). Đã quét 5 mốc 0/5/10/15/20 mm, 0 va chạm. Chưa có gập vận chuyển (backlog sau P5); lò xo thực chưa chọn. |
| C-06 | Đặt **LiDAR 2D dưới tán ở z = 0,70 m** để quét thân cây; **RTK trên cần gập đàn hồi** gọn nhẹ. | **Đã dựng P5:** LiDAR tâm z = 700 mm, đỉnh 735; guard cage dưới mặt quét (đỉnh 660) + nắp mưa Z 738…744; RTK cần gập đàn hồi tại X=−300, đỉnh 800; tán cây 850 mm → còn 50 mm. |
| C-07 | **Tách cập nhật Gazebo world** (lưới 1,5 m, mương 0,8×0,8 m) sang bước riêng sau khi chốt P1/P2. | Ghi nhận; `sim/` vẫn giữ world legacy; không dùng để nghiệm thu robot-v2. |
| C-08 | (cũ) Thông số chi tiết motor/đĩa/belt/BMS chưa có. | Vẫn mở: cần datasheet motor cắt 24 V 400–500 W, tỉ số đai, BMS, cell/holder. |
| C-09 | (cũ) P0 chỉ là khối bao. | P1/P2 vẫn là concept/envelope, chưa phải bản vẽ chế tạo. |
| **C-10** | **Chiều dài tổng thực tế 1 370 mm (hạ), vượt mục tiêu ~1 200 mm** | Track ngoài 1 017 mm + deck sau 300 mm + bumper trước 30 mm + khoảng nối → 1 370 mm. P3 giữ 1 370 mm ở trạng thái hạ; **nâng 1 372,9 mm** do deck dịch sau 2,86 mm. P5 robot 1 380 mm do nắp mưa LiDAR tới X+540; docked 1 700 mm. Đã chấp nhận tạm thời; cần xác nhận cuối nếu muốn giảm. |
| **C-11** | **Audit khối lượng 70–80 kg (bỏ đối trọng); hiện tại 202,77 kg không đối trọng** | Audit: [mass-audit-reduction.md](mass-audit-reduction.md); CSV `bom/cad_part_masses_p5.csv`, `bom/mass_audit_key_items.csv`, `bom/mass_reduction_targets.csv`. **Không thể 70–80 kg nếu giữ xích 180×60×36 + pin 23 kg + P3/P4 59 kg.** Cần T1 đổi xích nhẹ, T2 pin ~14 kg, T3 còn 2 BLDC + P3/P4 nhôm nhẹ. CAD có **3 mower BLDC** (P3×2 + P4×1), không phải 2. Nay mục tiêu 70–80 kg đã bị thay bởi cấu hình 90 kg ở C-12 nhưng vẫn là tham chiếu. |
| **C-12** | **Cấu hình 90 kg không đạt → người dùng chốt nâng mục tiêu ~140 kg và mở P6** | [mass-audit-90kg.md](mass-audit-90kg.md) ghi nhận 90 kg không đạt; sau đó chốt cấu hình **~140 kg**: giữ xích 180×60×36 (37 kg/cặp), pin 8S LFP 100 Ah IP67 23 kg, không nhôm (SS400/304), hộp in 3D ASA/PETG + tản nhiệt riêng, bỏ đối trọng 8 kg. P6 assembly/BOM: [p6-assembly.md](mechanical/p6-assembly.md); **cân lại 140,53 kg** (khung thực 12,63, hộp thực 6,4; P3/P4/track vẫn mục tiêu 24/12/14 kg). `p6_robot` **214 part** / `p6_dock` 9 part / `p6_docked` **223 part** — **0 interference**. CoG (−160,5; **−4,1**; 192,3) mm; chia tải 49,30/50,70%; áp lực 4,77 kPa; lực kéo 480,7–686,7 N; phanh 10,46 N·m/xích @10°, 15,59 N·m/xích @15°. Dock P6 thấp không mái; tủ sạc 220 V bên hông Y −720…−460; khe 75 mm; đầu cáp phía ngoài, drip loop ngoài phủ bì. P3/P4/P1 vẫn geometry envelope; khung đã thành mỏng/gusset + FEA; hộp 3D chi tiết 47 part. |
| **C-13** | **Chi tiết hóa & FEA trước sản xuất — P1 & P3 xong; P2 còn mở** | **P1:** khung `p6_chassis_thin` 40 part, **12,63 kg CAD** (RHS 1,5 mm; 10 gân ngang 5×30 mm; 20 root doublers; mower mount rỗng; bỏ mid crossmember; sáng gầm ≥130 mm). **FEA 3g SS400 (5,5 mm, tải hộp 6,4 kg = 865,242 N):** 168.972 tét; peak **90,68 MPa**, **SF 2,757** tại (217; −330; 232); võng **0,248 mm**; stress check **passes** (SF ≥2). Lịch sử: fail 452,4 MPa/SF 0,552; gân 4 mm 185,45/1,348; gân 5 mm 156,10/1,601; + doublers + mount rỗng → 90,68/2,757. 5 mm solver crash; chưa self-weight/P3/P4/fatigue/vibration/impact; sơ bộ 5g ~151 MPa (SF 1,65), cần modal/FAT. [analysis/p6_chassis_3g/report.md](../analysis/p6_chassis_3g/report.md). **P3:** `p6_control_box_detailed` **47 part** — vách 3 mm, 4 insert, gioăng, cold plate 3 mm áp driver, heatsink base 3 mm + 15 fins 10 mm, 2 quạt Ø70, nắp chắn Ø90/khe hướng tâm 10 mm (~2 200 mm²/quạt), van thở; ước thực **6,4 kg** (steel 2,96 + PETG 1,26 + quạt 0,18 + electronics ~2,0). **P2 (chưa làm):** P3 1 BLDC/24 kg, P4 12 kg/Ø12/nhả 20 mm, track unit 14 kg/cặp; P6 CAD vẫn dùng envelope P1/P3/P4; vì vậy 140,53 kg chưa phải CAD mass đầy đủ cho P3/P4/track. [p6-assembly.md §8](mechanical/p6-assembly.md). |
| **C-14** | **Cập nhật đợt chốt P2: P4 light & track unit light đã dựng; P3 vẫn chưa; weld pad đã thêm** | **P4 light** `p4_light_working/retracted`: CAD **10,37 kg** (BOM với motor/spring 11,2 kg), chốt Ø12, nhả 20 mm, 0 self-interference. **Track unit light** `track_unit_light`: **4,47 kg/unit → 8,94 kg/cặp** (chưa kể xích 37 kg), 0 self-interference; P6 dùng 2 unit light. **Khung** thêm **10 weld pad 3 mm** trên rail 1,5 mm → 50 part, 12,68 kg; FEA 90,68 MPa/SF 2,757 **chưa chạy lại với weld pad**. **P3 vẫn envelope cũ 2 motor**, BOM tạm 24 kg. Cân lại P6: **134,72 kg**, CoG (−167,4; −7,3; 196,8) mm; chia tải 48,76/51,24%; áp lực 4,59 kPa (với P3 tạm 24 kg). `p6_robot` **232 part** / `p6_docked` **241 part** — **0 interference**. Chưa mở khóa sản xuất. |
| **C-15** | **P3 light fixed deck đã dựng; P6 cân lại 127,44 kg; 0 interference; track có relief/scraper** | `p3_light`: CAD **16,03 kg** (BOM với motor 0,69 → **16,72 kg** ≤24), 35 part, **1 BLDC tại (−585;0)**, 2 đĩa Ø300 tại (−690;±140) lệch Z 5 mm để chồng mép 20 mm, 2 đai từ motor pulley tới 2 spindle pulley, 0 self-interference. **Đã bỏ 4-bar lift/actuator tower/actuator/anti-scalp wheels — fixed deck**; người dùng chấp nhận tạm thời, lift đưa backlog. P6 dùng P3 light + P4 light + track light: `p6_robot` **215 part**, `p6_docked` **224 part** — **0 interference**. Track unit light 17 part/unit, **12 rãnh relief trên sprocket + POM scraper**, 4,473 kg/unit → 8,946 kg/cặp. Cân lại **127,44 kg**, CoG (−144,9; −11,5; 194,6) mm; chia tải 48,06/51,94%; áp lực 4,34 kPa; lực kéo 437,5–625,1 N; phanh 9,52/14,19 N·m/xích. Khung 12,68 kg (weld pad 3 mm). **FEA hậu-weld-pad 6 mm: 90,43 MPa, SF 2,764, võng 0,243 mm**. Đã xuất DXF cắt phẳng; test vật lý/rung/nhiệt/IP67 chưa thực hiện. |
| **C-16** | **Chi tiết hộp, tensioner P3, cáp dock 220 V, BOM fastener, weld/FAT map; 0 interference; 127,67 kg** | Hộp `p6_control_box_detailed` **58 part**: gasket compression stops (free 3.0→installed 2.0 mm, 33%), 4 insert đồng M4×0.7 Ø4.9×10 mm trong boss Ø11, fan drip baffle rings quanh nắp Ø90, POM baffle hood quanh van thở Ø17, cable gland M16 tại (−225;−325;270); ước thực **6,47 kg**. P3 `p3_light` **43 part**: 2 cụm tensioner/idler POM R18 + steel arm/stud; CAD **16,19 kg**, BOM **16,88 kg**. Dock thêm cáp 220 V drip loop ngoài khe 75 mm (X820…890, Y−610, hạ Z140) + kẹp POM/inox → **13 part**. Scraper revB có bản vẽ lắp slot Z ±0,5/shim 0,5–1,0; khe thực 0,8–1,2 mm. Weld pads gắn nhãn `__WELD_FAT80_fillet3mm`, bản đồ 10 pad tại `docs/mechanical/p6-weld-fat-map.md`; BOM fastener/threadlock tách riêng `bom/p6_fasteners_threadlock.csv` 0,9 kg. Tổng P6 **127,67 kg**, CoG (−145,6; −11,6; 194,7) mm; `p6_robot` 234 / `p6_dock` 13 / `p6_docked` 247 part — 0 interference. Gate vẫn CLOSED. |

## 8. Quyết định đã ghi nhận (decision log)

| Ngày | Quyết định |
|---|---|
| 2026-12-25 | Chấp nhận toàn bộ 12 mục §12: xích 180×60×36; phủ bì ~1,15×0,77 m; khối lượng 95–105 kg; môi trường lưới 1,5 m; 2 motor cắt BLDC 400–500 W; 1 module 8S LFP 100 Ah; 2 lượt/lối; cụm cắt trung tâm 600 mm + tay đòn trái 250 mm; motor di chuyển 2×250 W + 5GU 1/50 + E-brake; 24 V, 6 AWG, cầu chì 80 A; IP67/IP68; dock trước; khoang pin thấp giữa; SS400/304 cắt laser; dọn repo giữ tag/nhánh legacy-robot |
| 2026-12-25 | Tạo nhánh `legacy-robot` + tag `legacy-robot` tại commit robot cũ; bắt đầu dọn repo; giữ `scripts/sync.ps1`, helper WSL, README mới, môi trường mô phỏng |
| 2026-12-25 | Chốt C-01: giữ phủ bì 0,77–0,80 m; treo toàn bộ mower 600 mm sau đuôi xích (rear-mounted), bỏ interference với track |
| 2026-12-25 | Chốt C-02: chấp nhận cụm track ~0,99 m (tâm 840 mm, nhông 9 răng Øbước 175,4, bánh căng Ø130); thu gọn bumper, mục tiêu tổng dài ~1,20 m |
| 2026-12-25 | Chốt C-03: 2 đĩa Ø300 mm chồng mép 20 mm trên deck 600 mm, truyền đai từ motor cắt; không dùng đĩa Ø600 |
| 2026-12-25 | Chốt C-04: giữ pack 8S LFP 100 Ah (2,56 kWh); theo dõi công suất trung bình thực tế dự kiến 950–1.050 W sau mẫu thử |
| 2026-12-25 | Chốt C-05: vòng bảo vệ + con lăn trượt chạm thân cây trước, cơ cấu lò xo nhả hành trình cho tay đòn ở P4 |
| 2026-12-25 | Chốt C-06: LiDAR 2D dưới tán z = 0,70 m; RTK trên cần gập đàn hồi gọn nhẹ |
| 2026-12-25 | Chốt C-07: tách cập nhật Gazebo world (lưới 1,5 m, mương 0,8×0,8) sang bước riêng sau P1/P2 |
| 2026-12-25 | P1/P2 CAD: track unit 1.017×180×198,8 mm, 840 mm tâm; P1+P2 bounds 1.370×770×800 mm; 0 cặp chồng khối; C-10 (tổng dài 1.370 > mục tiêu ~1.200 mm) cần quyết định |
| 2026-12-26 | Audit khối lượng: 141 leaf part, không double-count; phát hiện 3 mower BLDC (P3×2 + P4×1). Mục tiêu mới **70–80 kg, bỏ đối trọng 8 kg**; hiện 202,77 kg không đối trọng. Chưa chốt: T1 đổi xích/track nhẹ, T2 pin ~14 kg thấp/trong khung (<2 h hoặc hóa học khác), T3 còn 2 BLDC + P3/P4 nhôm nhẹ; 80 kg chỉ là stretch khi đủ T1+T2+T3, 70 kg không khả thi nếu giữ P4. |
| 2026-12-26 | Người dùng chốt cấu hình mới ~90 kg: giữ xích 180×60×36, không nhôm (SS400/304 tối ưu), hộp điều khiển in 3D ASA/PETG có insert/gioăng/tản nhiệt riêng, bỏ đối trọng. Kiểm tra: **không đạt 90 kg** — no-aluminium penalty +15,58 kg trên P5 robot; lower-bound thép cực đoan ~141 kg (pin 23 kg, xích 37 kg). Chưa dựng CAD layout mới, chưa xác nhận 0 interference mới, **chưa vào P6**; cần chốt nới ràng buộc xích/pin/mower hoặc nâng mục tiêu ~140–175 kg. |
| 2026-12-26 | Người dùng chốt nâng mục tiêu lên **~140 kg** và mở P6: giữ xích 180×60×36, pin 23 kg, không nhôm, hộp in 3D ASA/PETG + tản nhiệt riêng, bỏ đối trọng; track unit 14, khung+cradle 14, P3 24 (1 BLDC, 2 đĩa Ø300), P4 12 (Ø12, nhả 20 mm), hộp 4,5, sensor/harness 4. Đã dựng `p6_robot`/`p6_docked`: 0 interference; CoG mục tiêu +5,6 mm (pin/hộp mạn phải Y −205, Z 210–430/210–330; bỏ mid crossmember/khay cũ, cradle đáy 200 ≥130 sáng gầm); áp lực 4,77 kPa; lực kéo 480,7–686,7 N; phanh 10,46/15,59 N·m/xích; xuất STEP/STL. P3/P4/P1 geometry envelope cần chi tiết hóa và FEA. |
