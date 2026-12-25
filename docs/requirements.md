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
| Khối lượng mục tiêu | **95–105 kg** |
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
| AC-02 | Cụm track/robot đạt bao hình mục tiêu (hoặc sai lệch được duyệt); khối lượng CAD 95–105 kg | CAD mass properties |
| AC-03 | Khoảng sáng gầm ≥130 mm tĩnh; dự trù lún 30–50 mm; áp lực đất ≤ mục tiêu | CAD + tính toán |
| AC-04 | 2 motor cắt 24 V 400–500 W hoạt động; vùng cắt 600 mm + tay đòn trái 250 mm phủ đủ theo phương án đã chốt | CAD P3/P4 + thử |
| AC-05 | Tay đòn gập/làm việc; lò xo hồi vị; đầu cắt không cắt vào thân cây; không va chạm xích/khung | CAD ranges + interference |
| AC-06 | 1 module 8S LFP 100 Ah; 2 giờ sử dụng liên tục với tải đo thực tế; sạc qua dock | thử dòng/năng lượng + dock |
| AC-07 | Tự về dock, căn chỉnh, sạc; dock đạt IP yêu cầu; có mái che | test hiện trường/mô phỏng |
| AC-08 | Hộp điều khiển IP67, hộp pin IP67, cable gland IP68, van IP68; nhiệt độ BMS/driver trong giới hạn | kiểm IP + đo nhiệt |
| AC-09 | Robot tự hành bám hàng/lối; bản đồ; RTK/IMU/odometry/LiDAR; giám sát từ xa | test mô phỏng/field |
| AC-10 | Kết cấu tháo lắp, thay pin, thay lưỡi, thay xích, tháo mower trong thời gian mục tiêu | quy trình + thử |
| AC-11 | Repo sạch theo cấu trúc mới; tag/nhánh legacy-robot; tài liệu requirements/system-design; P0 envelope có kiểm tra | git + file audit |

## 7. Điểm kiểm tra phát hiện khi dựng P0 — cần quyết định trước P1

Đây là các mâu thuẫn **số học/bao hình** giữa các mục đã chốt; chưa thay đổi yêu cầu mà ghi nhận
để xử lý. P0 model hiện dùng đúng các giá trị đã chốt và đã báo va chạm tương ứng.

| Mã | Vấn đề | Tính toán / bằng chứng | Phương án |
|---|---|---|---|
| C-01 | **Bề rộng 0,77 m không đủ cho cụm cắt trung tâm 600 mm giữa 2 xích 180 mm** | 2 xích chiếm 360 mm → khe giữa 2 xích chỉ 410 mm (nếu xích ở mép ngoài 0,77 m). Cụm 600 mm cần tổng rộng tối thiểu 600 + 2×180 + 2×khe ≥ **980–1 000 mm**. P0: track_left/right ↔ mower_center_deck_600_CONFLICT chồng **4,75 L mỗi bên** | (a) tăng phủ bì lên ~0,98–1,00 m (vẫn lọt lối 1,38 m, còn ~0,19 m mỗi bên); (b) giữ 0,77 m, giảm vùng cắt trung tâm còn ≤~0,39 m hoặc đặt cụm cắt trước/sau xích và tăng chiều dài; (c) thiết kế lại bề rộng xích/gauge. **Khuyến nghị (a)** |
| C-02 | **Cụm track 0,92 m không chứa hết vòng xích 2,16 m** | Với nhông 9 răng bước 60 mm (Øbước 175,4 mm) + bánh căng Ø130 mm, khoảng cách tâm cần ~840 mm; chiều dài cụm track ~**993 mm** (0,92 m thiếu ~73 mm). Vòng xích 2,16 m chỉ khớp nếu đủ chiều dài hoặc giảm nhông/bánh căng | (a) chấp nhận cụm track ~0,99 m (vẫn trong phủ bì 1,15 m nếu giảm bumper); (b) chọn bánh căng/nhông khác; (c) chọn xích ít mắt hơn — cần chốt với nhà cung cấp xích/nhông |
| C-03 | **Vùng cắt trung tâm 600 mm nhưng đĩa cắt ~Ø300 mm** | 1 đĩa Ø300 chỉ phủ 300 mm. Muốn 600 mm cần 2 đĩa Ø300, đĩa Ø600, hoặc cơ cấu quét ngang | Chốt trước khi vẽ P3: (a) 2 đĩa Ø300 cùng motor/đai; (b) 1 đĩa Ø600; (c) giữ đĩa Ø300 và giảm vùng cắt công bố; (d) cơ cấu dao quét ngang |
| C-04 | **Pin 2,56 kWh có thể không đủ 2 h ở tải định mức đồng thời** | 8S×100 Ah = 2,56 kWh; DoD 90% → 2,30 kWh. Tải định mức: 2×500 W cắt + 2×250 W di chuyển = **1 500 W** → ~**1,54 h**; nếu motor cắt 2×400 W → 1 300 W → ~**1,77 h**. Muốn 2 h cần tải trung bình ≤ ~1 150 W | Đo dòng thực tế của motor cắt/di chuyển; nếu vượt, tăng pin hoặc giảm công suất cắt. Ghi rõ 2 h là mục tiêu với tải trung bình, không phải tải định mức đồng thời |
| C-05 | **Tay đòn 250 mm + đĩa Ø300 + thân cây ở 0,69 m** | Nửa rộng robot 0,385 m; khoảng cách tới mặt thân cây 0,69 − 0,385 = 0,305 m. Tay đòn 250 mm → tâm đầu cắt ~0,635 m; bán kính đĩa 0,15 m → mép ngoài 0,785 m > 0,69 m nếu arm không nhả. Cần con lăn/guard chạm thân trước, arm nhả ~110 mm, lưỡi lùi trong guard | Thiết kế con lăn/guard bán kính ngoài + lò xo nhả; cần chốt đường kính thân cây thực tế và hành trình nhả. P0 mới chỉ là khối bao gập |
| C-06 | **Chiều cao tổng / cột cảm biến chưa chốt** | Tán cây z = 0,85 m; P0 đặt đỉnh mast 0,95 m (giả định) | Chốt vị trí LiDAR 2D/RTK/camera: dưới tán 0,7–0,8 m hay cột cao trên tán; ảnh hưởng bao hình/va chạm |
| C-07 | **World mô phỏng hiện tại là legacy 4 m/hàng** | Chưa đúng lưới 1,5 m, mương 0,8×0,8, nền sình | Cập nhật `sim` sang lưới 1,5×1,5, cỏ 15–30 cm, mương 0,8×0,8, nền lún 3–5 cm; không dùng world cũ để nghiệm thu |
| C-08 | **Thông số chi tiết motor/đĩa/belt/BMS chưa có** | Chưa có mã motor, dòng định mức, tỉ số đai, mã BMS, kích thước cell/holder | Bổ sung datasheet/đề xuất trước P2/P3; không tự đặt thông số bền/nhiệt |
| C-09 | **P0 chỉ là khối bao** | Chưa phải chi tiết chế tạo; chưa có track path, nhông, ổ bi, mối hàn | P1–P6; mỗi bước có kiểm tra riêng |

## 8. Quyết định đã ghi nhận (decision log)

| Ngày | Quyết định |
|---|---|
| 2026-12-25 | Chấp nhận toàn bộ 12 mục §12: xích 180×60×36; phủ bì ~1,15×0,77 m; khối lượng 95–105 kg; môi trường lưới 1,5 m; 2 motor cắt BLDC 400–500 W; 1 module 8S LFP 100 Ah; 2 lượt/lối; cụm cắt trung tâm 600 mm + tay đòn trái 250 mm; motor di chuyển 2×250 W + 5GU 1/50 + E-brake; 24 V, 6 AWG, cầu chì 80 A; IP67/IP68; dock trước; khoang pin thấp giữa; SS400/304 cắt laser; dọn repo giữ tag/nhánh legacy-robot |
| 2026-12-25 | Tạo nhánh `legacy-robot` + tag `legacy-robot` tại commit robot cũ; bắt đầu dọn repo; giữ `scripts/sync.ps1`, helper WSL, README mới, môi trường mô phỏng |

