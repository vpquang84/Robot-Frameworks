# Từ VibeCAD ra mesh thật cho mô phỏng

Tài liệu này hướng dẫn **thay 22 mesh placeholder bằng hình học thật** từ
VibeCAD, kèm cách dùng AI ("vibe code") để làm nhanh phần lặp đi lặp lại.

Hiện trạng: `meshes/*.stl` là placeholder (hộp/trụ sinh tự động, header
`MESH-MESH-…`). Kiểm tra bất cứ lúc nào:

```bash
python3 scripts/check-meshes.py
```

---

## 1. Cần gì từ CAD, và vì sao

URDF cần **hai nhóm dữ liệu**, cả hai đều chỉ CAD biết:

| Dữ liệu | Dùng cho | Không có thì |
|---|---|---|
| **Hình học từng chi tiết** (STL) | `<visual>`, `<collision>` | Mô phỏng đúng điều khiển nhưng sai hình dáng |
| **Khối lượng, COM, tensor quán tính** | `<inertial>` | Robot nặng/nhẹ sai, nghiêng sai, ma sát sai |

URDF hiện tại đang dùng số placeholder cho cả hai. Mọi con số trong
`<xacro:part …>` (mass, ixx/iyy/izz, vox/voy/voz) đều sẽ thay.

---

## 2. Quy ước bắt buộc (sai là hỏng ngay)

| Quy ước | Giá trị | Nếu sai |
|---|---|---|
| Đơn vị | **mét** | Xuất mm → robot to gấp 1000, nằm ngoài khung hình |
| Gốc toạ độ mỗi part | **gốc mô hình** (không phải tâm hình học) | Các chi tiết lệch khỏi vị trí lắp |
| Hệ trục | **+X tiến, +Y trái, +Z lên** | Robot quay sai hướng |
| Biến dạng | không scale/normalize | Kích thước sai |
| Tên | `Label` của Body = tên file | URDF trỏ vào file không tồn tại |

---

## 3. Bước 1 — Đặt tên Body trong VibeCAD

Mỗi chi tiết là **một Body**, `Label` phải trùng đúng danh sách:

```
chassis  slider_rail  track_left  track_right
sprocket_left  sprocket_right  idler_left  idler_right
wheel_front_left  wheel_mid_left  wheel_rear_left
wheel_front_right wheel_mid_right wheel_rear_right
carriage  blade
trimmer_arm_left  trimmer_arm_right
trimmer_rotor_left  trimmer_rotor_right
trimmer_static_left  trimmer_static_right
```

Cách nhanh trong VibeCAD: chọn Body → chuột phải ▸ **Rename** (hoặc sửa ô
`Label` trong panel Properties). Đừng đổi `Name` nội bộ, chỉ cần `Label`.

---

## 4. Bước 2 — Chạy macro xuất hàng loạt

Macro có sẵn trong repo: **`scripts/export_meshes.FCMacro`**

1. Mở file thiết kế trong VibeCAD.
2. **Macro ▸ Macros…** ▸ `Add` ▸ chọn file `export_meshes.FCMacro` ▸ **Execute**
   (hoặc mở **View ▸ Panels ▸ Python console** rồi dán toàn bộ nội dung file).
3. Sửa 3 dòng đầu cho đúng ý bạn:

```python
OUT_DIR = os.path.expanduser("~/vibecad_export")   # nơi ghi kết quả
DENSITY_KG_M3 = 7850.0      # thép 7850 · nhôm 2700 · cao su 1200
LINEAR_DEFLECTION_MM = 0.25  # càng nhỏ càng mịn, file càng to
```

Kết quả:

```
~/vibecad_export/
├── chassis.stl              ← đơn vị MÉT, gốc mô hình
├── wheel_front_left.stl
├── …
└── mass_properties.csv      ← mass_kg, com_*_mm, ixx/iyy/izz_kgm2
```

Macro tự: gộp placement toàn cục → chia 1000 (mm→m) → ghi STL; và tính khối
lượng/quán tính từ `Shape.Volume`, `Shape.CenterOfMass`, `Shape.MatrixOfInertia`.

> Nếu macro báo **THIẾU** tên nào: `Label` của Body đó chưa đúng. Sửa rồi chạy lại,
> không cần làm lại từ đầu.

---

## 5. Bước 3 — Kiểm tra trước khi đưa vào repo

```bash
python3 scripts/check-meshes.py --help 2>/dev/null || true
# trỏ vào thư mục export vừa tạo:
MESH_SRC=~/vibecad_export   # nếu muốn thử trước khi chép vào package
```

Checker đọc `claw_robot.urdf.xacro`, đối chiếu với `meshes/`, và báo:

- thiếu file / file mồ côi
- **sai đơn vị** (kích thước bao phải trong khoảng 0.005 – 5 m)
- còn là placeholder
- file < 1 KB (nghi export lỗi)

Phải đạt trước khi chép vào package.

---

## 6. Bước 4 — Đưa vào repo

```powershell
# Windows, từ thư mục repo
.\scripts\import-cad.ps1 -MeshesFrom "C:\Users\quang.vo\vibecad_export"
```

Script sẽ archive `.FCStd` cũ, chép STL vào `ros2_ws/src/claw_robot_description/meshes/`,
và cảnh báo nếu có STL không được URDF dùng.

---

## 7. Bước 5 — Cập nhật URDF từ `mass_properties.csv`

Mở CSV, mỗi dòng ứng với một `<xacro:part …>`. Công thức chuyển đổi:

| CSV | URDF | Ghi chú |
|---|---|---|
| `mass_kg` | `mass="…"` | dùng trực tiếp |
| `com_x_mm` | `imx="…"` **÷ 1000** | `imx` là **mét** |
| `com_y_mm` | `imy` ÷ 1000 | |
| `com_z_mm` | `imz` ÷ 1000 | |
| `ixx_kgm2` … | `ixx`, `iyy`, `izz` | dùng trực tiếp |
| vị trí lắp | `vox/voy/voz` | lấy từ CAD, cũng là **mét** |

Ví dụ một dòng hiện tại và dòng mới:

```xml
<!-- cũ: số placeholder -->
<xacro:part name="chassis" file="chassis.stl"
            vox="0" voy="0" voz="0"
            imx="0.005172" imy="0" imz="0.054436"
            mass="15.393716" ixx="0.474640" iyy="0.833826" izz="1.282810" mat="steel"/>

<!-- mới: lấy từ mass_properties.csv (COM chia 1000) -->
<xacro:part name="chassis" file="chassis.stl"
            vox="0" voy="0" voz="0"
            imx="0.012" imy="0.000" imz="0.041"
            mass="18.2400" ixx="0.512300" iyy="0.901200" izz="1.334100" mat="steel"/>
```

### Nếu kích thước bánh thay đổi

Bán kính bánh và khoảng cách bánh nằm trong plugin DiffDrive, **phải cập nhật
theo mesh thật**:

```xml
<wheel_separation>0.670</wheel_separation>   <!-- = khoảng cách tâm bánh trái–phải -->
<wheel_radius>0.075</wheel_radius>           <!-- = (z_max - z_min)/2 của mesh bánh -->
```

Sai hai số này thì robot chạy sai tốc độ và odom sai.

---

## 8. Bước 6 — Kiểm tra rồi chạy mô phỏng

```bash
# 1. mesh khớp tên/đơn vị
python3 scripts/check-meshes.py

# 2. URDF hợp lệ
xacro ~/claw_ws/src/claw_robot_description/urdf/claw_robot.urdf.xacro > /tmp/r.urdf
check_urdf /tmp/r.urdf

# 3. build + chạy
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/check-sim.sh

# 4. chạy thử một luống, xem tốc độ có đúng không
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/demo-row.sh
```

---

## 9. "Vibe code" phần lặp lại — prompt mẫu

Dùng AI cho các việc **cơ học**, đừng dùng để đoán hình học.

**a) Sinh dòng `<xacro:part>` từ CSV**

> Đây là nội dung `mass_properties.csv` (cột: name, mass_kg, com_x_mm, com_y_mm,
> com_z_mm, ixx_kgm2, iyy_kgm2, izz_kgm2). Hãy sinh các dòng
> `<xacro:part name="…" file="….stl" vox="…" voy="…" voz="…" imx="…" …/>`
> cho URDF; đổi COM từ mm sang mét, giữ 6 chữ số thập phân, map cột
> `ixx_kgm2` → thuộc tính `ixx`. Với `vox/voy/voz` tôi sẽ tự điền, để `0`.

**b) Sửa macro cho khớp tên thật của bạn**

> Đọc `scripts/export_meshes.FCMacro`. Danh sách Body trong file CAD của tôi là
> [dán danh sách Label lấy từ FreeCAD]. Hãy cập nhật mảng `PARTS` và cảnh báo
> nếu có Body không nằm trong danh sách. Giữ nguyên quy ước: mét, gốc mô hình,
> không scale.

**c) So sánh mesh cũ và mới**

> Viết script Python đọc hai thư mục STL (binary), so sánh từng file theo tên,
> in kích thước bao (m), số tam giác, và cảnh báo nếu một chiều thay đổi quá 20%
> so với bản cũ.

**d) Kiểm tra quán tính hợp lý**

> Với mỗi dòng trong CSV khối lượng/quán tính, kiểm tra bất đẳng thức tam giác
> của tensor quán tính (Ixx + Iyy ≥ Izz …) và cảnh báo nếu khối lượng ≤ 0 hoặc
> quán tính âm.

**Đừng** nhờ AI đoán kích thước, vị trí lắp, hay thiết kế chi tiết — chỉ CAD mới
biết điều đó.

---

## 10. Bẫy thường gặp

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Robot to khổng lồ / tí hon | Xuất STL theo mm | Chia 1000 trong macro (`mesh.scale(0.001, …)`) |
| Các chi tiết rời rạc, lệch chỗ | Xuất theo toạ độ cục bộ | Dùng `getGlobalPlacement()` (macro đã làm) |
| Robot nằm nghiêng, lún đất | COM/quán tính sai hoặc collision trùng mặt đất | Kiểm tra `imx/imz`; điều chỉnh `col_dz` |
| Mesh trắng / không hiện | Tên file lệch, hoặc mesh không đọc được | `python3 scripts/check-meshes.py` |
| Mô phỏng rất chậm | Tam giác quá nhiều (độ phân giải quá mịn) | Tăng `LINEAR_DEFLECTION_MM` lên 0.5–1.0 |
| Bánh quay nhưng robot không tiến | Mesh xích/cụm cắt thấp hơn bánh | Xem mục "visual vs collision" trong [HUONG-DAN.md](HUONG-DAN.md) |
| Robot chạy sai tốc độ | `wheel_radius` / `wheel_separation` chưa cập nhật | Cập nhật theo mesh thật |

---

## 11. Checklist nghiệm thu

- [ ] `mass_properties.csv` có đủ 22 dòng
- [ ] `python3 scripts/check-meshes.py` → **ĐẠT** (không còn cảnh báo placeholder)
- [ ] `check_urdf` → `Successfully Parsed XML`
- [ ] Robot trong Gazebo **đúng hình dáng** (so với ảnh chụp trong CAD)
- [ ] Robot đứng **cân**, không lún, không rung
- [ ] `demo-row.sh` đi hết luống, tốc độ đo được ≈ tốc độ đặt
- [ ] Đã commit: `.\scripts\sync.ps1 -Message "cad: mesh thật từ VibeCAD"`
