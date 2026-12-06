# Prompt thiết kế lại robot trên VibeCAD (dựa trên số đo mô phỏng)

Tài liệu này gồm 2 phần:

- **Phần A** — danh sách log cần đưa cho người/agent thiết kế, và mỗi log dùng
  để quyết định gì. Sinh log bằng:
  `python3 scripts/collect_design_logs.py` → thư mục `design_feedback/`.
- **Phần B** — **prompt chi tiết** (copy-paste được) để yêu cầu thay đổi thiết kế
  trong VibeCAD, kèm tiêu chí nghiệm thu đo được lại trong mô phỏng.

---

# PHẦN A — Bộ log thiết kế

| # | File | Nội dung | Dùng để quyết định |
|---|---|---|---|
| 1 | `design_feedback/01-mass-inertia.csv` | khối lượng + ixx/iyy/izz từng link | chọn motor, kiểm tra quán tính, cân bằng |
| 2 | `design_feedback/02-joints.csv` | loại khớp + effort/velocity/hành trình | chọn hộp giảm tốc, kiểm tra tay cắt có đủ lực |
| 3 | `design_feedback/03-envelope.md` | bề rộng/dài/cao, vị trí rotor, so với lối 1.38 m | thiết kế có lọt lối và qua mương không |
| 4 | `design_feedback/04-trimmer-clearance.md` | khoảng cách mép rotor → mặt thân cây theo độ dịch | tay cắt có tới được gốc cây |
| 5 | `design_feedback/05-battery.md` | công suất, Wh cần cho 2 giờ, khối lượng pin | chốt dung lượng + chỗ đặt pack |
| 6 | `design_feedback/06-sim-performance.md` | số đo hành vi: trượt, rung, độ chính xác | chỗ nào cần sửa cơ khí |

**Số liệu gốc đáng chú ý (hiện tại):**

| Đại lượng | Giá trị |
|---|---|
| Tổng khối lượng mô hình | **60.0 kg** |
| — trong đó `sprocket_left/right` | **7.67 kg × 2 = 15.3 kg** |
| — trong đó `idler_left/right` | **5.09 kg × 2 = 10.2 kg** |
| Bán kính bánh / khoảng cách bánh | **0.075 m / 0.670 m** |
| Mô-men bánh tối đa | **25 N·m**, gia tốc tối đa 3.0 m/s² |
| Bề rộng ngoài cùng (mép rotor) | **0.963 m** |
| Lề an toàn trong lối 1.38 m | **±0.209 m** |
| Tâm rotor → tim robot | **0.415 m** (tay đóng) / 0.431 m (mở 0.35 rad) |
| Pin cần cho 2 giờ | **1941 Wh** (≈ 10.8 kg Li-ion) |

> **Phát hiện quan trọng:** `sprocket` + `idler` chiếm **25.5 kg / 60 kg (42 %)**
> khối lượng. Đây gần như chắc chắn là **khối lượng placeholder** (sinh theo hình
> học, chưa đúng vật liệu). Khi sửa về giá trị thực (~0.5–1 kg/chi tiết), tổng
> khối lượng sẽ vào khoảng **36–38 kg**. Việc này ảnh hưởng trực tiếp tới pin và
> motor nên phải sửa **trước** khi chốt dung lượng pin.

---

# PHẦN B — Prompt chi tiết cho VibeCAD

> Copy toàn bộ khối dưới đây vào VibeCAD / agent thiết kế.

```text
BỐI CẢNH
Bạn đang thiết kế lại robot cắt cỏ claw_robot trong VibeCAD (FreeCAD). Mô hình
hiện tại đã chạy được trong Gazebo Harmonic qua ROS 2 Jazzy, và đã có bộ số đo
thực nghiệm. Nhiệm vụ: sửa thiết kế để phù hợp môi trường và đạt yêu cầu vận
hành, KHÔNG được làm hỏng các ràng buộc hình học bên dưới.

MÔI TRƯỜNG MÔ PHỎNG (cố định, không được đề nghị thay đổi)
- Vườn tắc: 10 luống dài 70 m, khoảng cách giữa hai luống 1.5 m
- Cây trong một luống cách nhau 1.2 m; thân cây bán kính 0.06 m, cao 0.55 m
- Lối đi thông thuỷ giữa hai luống: 1.38 m
- Tán cây ở độ cao 0.85 m (robot phải chui dưới tán → chiều cao robot ≤ 0.45 m)
- Mương nước rộng 0.8 m, sâu 0.8 m, nằm cách luống gần nhất 0.5 m
- Mặt cỏ phẳng, hệ số ma sát hiện dùng mu = 1.4
- Mô phỏng chạy RTF ~0.3; khối lượng/quán tính lấy trực tiếp từ CAD

HIỆN TRẠNG ĐO ĐƯỢC (baseline)
- Tổng khối lượng 60.0 kg, trong đó sprocket 7.67 kg ×2 và idler 5.09 kg ×2
  (25.5 kg = 42 %) — gần như chắc chắn là khối lượng placeholder, SAI
- Bề rộng ngoài cùng (mép 2 rotor cắt gốc) 0.963 m → lề chỉ ±0.209 m trong lối
- Bán kính bánh 0.075 m, khoảng cách tâm bánh 0.670 m, mô-men tối đa 25 N·m
- Tâm rotor cắt gốc cách tim robot 0.415 m; mép rotor cách mặt thân cây 22.5 cm
  khi robot ở giữa lối → CHƯA tới gốc
- Chạy thẳng rất tốt (sai số 0 %, trượt ngang 0 mm, rung 0.00 mm)
- Quay tại chỗ: 6 bánh trượt ngang, thân trôi 0.2–1.0 m mỗi cú quay
- Pin: cần ≥ 1941 Wh để chạy 2 giờ với 3 motor cắt (600 W) + 2 motor truyền
  động (300 W)

YÊU CẦU THAY ĐỔI THIẾT KẾ (làm theo thứ tự)

1. SỬA KHỐI LƯỢNG SAI
   - Tính lại khối lượng sprocket và idler theo hình học thật × mật độ vật liệu.
     Kỳ vọng mỗi chi tiết 0.4–1.0 kg, KHÔNG phải 5–7.7 kg.
   - Xuất lại bảng khối lượng; tổng robot kỳ vọng 30–40 kg.
   - Nếu vật liệu chưa rõ, dùng: thép 7850, nhôm 2700 kg/m³.

2. BAO HÌNH THEO 3 TRẠNG THÁI (điểm dễ hiểu sai nhất)
   Khe thông thuỷ giữa hai hàng = 1.38 m; mặt thân cây ở ±0.69 m tính từ tim lối.

   | Trạng thái | Bao hình | Ghi chú |
   |---|---|---|
   | Vận chuyển / đưa máy giữa các lối (2 tay GẬP) | **≤ 1.10 m** | lề ±0.14 m |
   | Đang cắt (1 tay triển khai, tay kia gập) | mép rotor tới **0.66 m** một bên; tay kia vẫn trong 1.10 m | dí 0.11–0.14 m là TÌ đúng hàng đó |
   | Trần tuyệt đối, không bao giờ vượt | **1.30 m** | quá 1.28 m là hết lề, va chạm |

   - KHÔNG thiết kế để cả hai tay cùng triển khai quá 1.10 m.
   - Không thể "tì cả hai bên cùng lúc": muốn vậy phải rộng 1.38 m = đúng khe,
     hết lề → bất khả thi. Kiến trúc là MỘT TAY TRIỂN KHAI mỗi lượt (máy đi
     2 lượt mỗi lối, mỗi lượt dí về một hàng).
   - Nếu cần thêm chỗ cho pin: xếp theo chiều DỌC hoặc chiều CAO, không mở ngang.

3. THÊM PACK PIN ~2 kWh VÀO KHUNG
   - Dung lượng mục tiêu ≥ 1941 Wh (ví dụ 48 V / 40 Ah hoặc 60 V / 32 Ah).
   - Vị trí: thấp, gần tâm, trong khung; không nhô ra ngoài bề rộng 1.10 m (trạng
     thái gập) và không cao quá 0.30 m.
   - Thiết kế ngăn pin có vỏ bảo vệ, có thể tháo để sạc (mô tả bằng body riêng
     tên `battery_pack`, khối lượng ước tính theo 180 Wh/kg).
   - Báo lại khối lượng và toạ độ COM của pack để cập nhật mô phỏng.

4. CẢI THIỆN TAY CẮT GỐC
   - Mục tiêu: khi MỘT tay triển khai, mép rotor tới **0.66 m** tính từ tim robot
     (cách mặt thân ~3 cm; cơ cấu đàn hồi bù nốt 2–3 cm cuối để TÌ).
   - Hiện tâm rotor 0.415 m ⇒ mép rotor 0.465 m ⇒ **thiếu 0.19 m**.
   - Cách làm hợp lệ: kéo dài tay ra phía TRƯỚC và cho rotor chúc vào phía thân,
     KHÔNG nới ngang quá 1.10 m khi gập.
   - Tay không làm việc phải GẬP hoàn toàn trong bao hình 1.10 m.
   - Thêm cơ cấu đàn hồi (lò xo hoặc xy-lanh khí) để tay cắt TÌ vào thân cây:
     hành trình đàn hồi 20–30 mm, lực đẩy 15–30 N. Mô tả bằng body riêng
     `trimmer_arm_spring_*`.
   - Thêm tấm chắn giữa rotor và thân cây (chắn bảo vệ) để lưỡi không cắt vào
     thân: tấm chắn cách mép rotor ≥ 10 mm.

5. GIẢM TRƯỢT KHI QUAY
   - Hiện 6 bánh cứng, quay tại chỗ làm thân trôi 0.2–1.0 m.
   - Đề xuất: giảm khoảng cách tâm bánh trái–phải (hiện 0.670 m) nếu kết cấu cho
     phép, hoặc chuyển sang 2 dải xích (tracked) với 2 motor.
   - Nếu đổi sang xích: cập nhật bề rộng ngoài cùng và báo lại.

6. KIỂM TRA LẠI BÁNH VÀ MOTOR
   - Với khối lượng mới (30–40 kg + pin), kiểm tra lại:
     bán kính bánh 0.075 m có đủ bám? mô-men 25 N·m có đủ leo mấp mô? có cần
     tăng đường kính bánh lên 0.10–0.12 m?
   - Báo lại khuyến nghị mô-men và tỉ số truyền.

RÀNG BUỘC BẮT BUỘC (không được vi phạm)
- Bề rộng ngoài cùng ≤ 1.10 m
- Chiều cao ≤ 0.45 m (để chui dưới tán 0.85 m)
- Chiều dài ≤ 1.20 m
- Trọng tâm thấp: z(COM) ≤ 0.25 m so với mặt đất
- 2 motor truyền động + 3 motor cắt (giữ nguyên kiến trúc truyền động)
- Robot phải tự đứng được trên 6 điểm tiếp xúc (không lật khi tăng tốc 1 m/s²)

KẾT QUẢ CẦN XUẤT RA (để đưa lại vào mô phỏng)
1. Mỗi chi tiết một file STL, đơn vị MÉT, gốc mô hình, không scale
   (dùng macro scripts/export_meshes.FCMacro nếu có).
2. `mass_properties.csv`: name, mass_kg, COM (m), ixx/iyy/izz (kg·m²),
   tâm hình học — cho TẤT CẢ chi tiết, kể cả battery_pack.
3. Bảng bao hình học: bề rộng/dài/cao ngoài cùng, z(COM), khối lượng tổng.
4. Ghi chú thay đổi: cái nào đổi kích thước, cái nào đổi vật liệu, lý do.

TIÊU CHÍ NGHIỆM THU (sẽ đo lại trong mô phỏng, không tự đánh giá)
- `python3 scripts/check-meshes.py` ĐẠT: đủ mesh, đúng mét, đúng tên
- Tổng khối lượng 30–45 kg; bề rộng ngoài cùng ≤ 1.10 m; cao ≤ 0.45 m
- `ros2 run claw_robot_description simulation`: 6/6 ĐẠT, chạy thẳng sai số < 5 %
- `ros2 run claw_robot_description trimmer_test` với độ dịch ≤ 0.20 m:
  `clear` nằm trong 0…+3 cm và KHÔNG có lần "CHẠM THÂN" nào
- `ros2 run claw_robot_description battery_sim -p pack_wh=<pack mới>`: ĐẠT 2 h
- Chạy `mow-one-aisle.sh` một lối: về đích lệch < 60 cm, không chạm thân cây

HÃY LÀM
Trước khi sửa, hãy tóm tắt lại bạn hiểu gì và liệt kê thay đổi dự kiến kèm con
số cụ thể. Sau đó thực hiện từng mục 1→6, xuất đủ 4 nhóm kết quả ở trên.
```

---

## Ghi chú khi nhận kết quả từ VibeCAD

1. **Không tin ngay số xuất ra.** Chạy lại `scripts/check-meshes.py` để kiểm
   đơn vị (mét) và tên file.
2. Nạp mesh mới: `scripts\import-cad.ps1 -MeshesFrom <thư mục export>`, rồi cập
   nhật các dòng `<xacro:part>` từ `mass_properties.csv` (công thức đổi đơn vị ở
   [VIBECAD-MESH.md](VIBECAD-MESH.md)).
3. Chạy lại bộ nghiệm thu ở trên; chỉ chốt khi **tất cả** đều đạt.
4. Nếu khối lượng đổi nhiều, nhớ cập nhật `max_wheel_torque` trong plugin
   DiffDrive và (nếu có) `p_drive_w` trong mô hình pin.
