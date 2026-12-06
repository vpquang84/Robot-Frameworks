# Tinh chỉnh động lực học & tiếp xúc trong Gazebo Harmonic

Tài liệu này là phần "vặn nút" sau khi plugin đã chạy: làm robot **bám đường**,
**không trượt**, **không rung**, và **không lún**. Mọi con số ở đây đang dùng
trong `claw_robot.urdf.xacro` và đã được đo lại bằng `simulation` (xem §6).

---

## 1. Bản đồ tham số — đặt ở đâu

| Nhóm | Đặt tại | Ảnh hưởng tới |
|---|---|---|
| Ma sát & tiếp xúc bánh | `<gazebo reference="wheel_*">` (macro `contact`) | bám đường, trượt, lún, rung |
| Động lực khớp | `<dynamics damping friction>` (macro `j_cont/j_rev/j_prism`) | rung tay cắt, dao động thanh trượt |
| Giới hạn khớp | `<limit lower upper effort velocity>` | tốc độ tối đa, mô-men tối đa |
| Quán tính | `<inertial>` của từng `<link>` | phản ứng khi tăng tốc, độ ổn định |
| Va chạm | `<collision>` của từng `<link>` | cái gì thực sự chạm đất |
| Bánh & động cơ | plugin `DiffDrive` (`wheel_radius`, `wheel_separation`, `max_wheel_torque`) | tốc độ, lực kéo |

---

## 2. Ma sát & tiếp xúc (quan trọng nhất)

Đặt cho **6 bánh** — đây là 6 chi tiết thực sự lăn trên mặt đất:

```xml
<xacro:macro name="contact" params="ref mu:=1.30 kp:=1e6 kd:=1e3 minDepth:=0.001 maxVel:=0.01">
  <gazebo reference="${ref}">
    <mu1>${mu}</mu1><mu2>${mu}</mu2>
    <kp>${kp}</kp><kd>${kd}</kd>
    <minDepth>${minDepth}</minDepth><maxVel>${maxVel}</maxVel>
  </gazebo>
</xacro:macro>

<xacro:contact ref="wheel_front_left"  mu="1.40"/>
...  (đủ 6 bánh)
```

| Tham số | Đang dùng | Ý nghĩa | Tăng thì | Giảm thì |
|---|---|---|---|---|
| `mu1`, `mu2` | **1.40** (bánh), 1.10 (xích) | ma sát hai hướng tiếp tuyến | bám hơn, ít trượt, nhưng khó quay tại chỗ | trượt nhiều, quay dễ |
| `kp` | **1e6** N/m | độ cứng tiếp xúc | cứng, ít lún, dễ rung/nảy | lún sâu, bánh "chìm" |
| `kd` | **1e3** N·s/m | tắt chấn của tiếp xúc | êm hơn, ít rung, chậm đáp ứng | nảy, rung |
| `minDepth` | **0.001** m | cho phép lún trước khi đẩy lên | êm hơn | cứng, dễ nảy |
| `maxVel` | **0.01** m/s | giới hạn tốc độ hiệu chỉnh xuyên | đáp ứng nhanh, dễ bật | êm, nhưng lún lâu hồi |

**Cách chọn nhanh:** robot lún → tăng `kp`; robot nảy/rung → tăng `kd`, tăng
`minDepth`, hoặc giảm `maxVel`; robot trượt khi kéo → tăng `mu`.

> **Bẫy đã gặp:** ma sát trước đây đặt vào `track_left/track_right` — nhưng xích
> chỉ còn **visual**, không có `<collision>`, nên các tham số đó **không có tác
> dụng gì**. Phải đặt vào bánh.

---

## 3. Động lực học khớp

```xml
<xacro:macro name="j_cont"  params="... damp:=0.02 fric:=0.0">   <!-- bánh, lưỡi, rotor -->
<xacro:macro name="j_rev"   params="... damp:=0.50 fric:=0.10">   <!-- tay cắt -->
<xacro:macro name="j_prism" params="... damp:=10.0 fric:=2.0">    <!-- thanh trượt -->
```

| Khớp | damping | friction | Vì sao |
|---|---|---|---|
| bánh / lưỡi / rotor (`continuous`) | 0.02 | 0 | gần như không cản; bộ điều khiển vận tốc tự quyết |
| tay cắt (`revolute`) | 0.50 | 0.10 | giữ tay không rung, không tự tụt dưới trọng lực |
| thanh trượt (`prismatic`) | 10.0 | 2.0 | thanh 2.6 kg không dao động ở hai đầu hành trình |

**Giới hạn khớp hiện tại:**

| Khớp | lower | upper | effort | velocity |
|---|---|---|---|---|
| `carriage_slide` | −0.110 m | +0.110 m | 500 N | 0.2 m/s |
| `trimmer_arm_left_hinge` | −0.0349 rad | +0.890 rad | 20 N·m | 1.0 rad/s |
| `trimmer_arm_right_hinge` | −0.890 rad | +0.0349 rad | 20 N·m | 1.0 rad/s |
| `blade_spin`, `trimmer_rotor_*_spin` | liên tục | liên tục | 50 N·m | **120 rad/s** |

> **Bẫy đã gặp:** để `velocity="30"` thì lệnh rotor 60 rad/s chỉ đạt **30** —
> bộ điều khiển bị kẹp trần, không phải lỗi động cơ. Muốn quay nhanh hơn thì
> nâng giới hạn khớp, không phải tăng lệnh.

---

## 4. Quán tính

Số trong `<inertial>` hiện là **placeholder** sinh theo hình học. Khi có mesh
thật từ VibeCAD, thay bằng số đo thật (xem [VIBECAD-MESH.md](VIBECAD-MESH.md)).

Kiểm tra hợp lệ tối thiểu — mọi tensor quán tính phải thoả bất đẳng thức tam giác:

```
ixx + iyy >= izz
iyy + izz >= ixx
izz + ixx >= iyy
```

Sai số nhỏ là bình thường; vi phạm rõ ràng (ví dụ izz > ixx+iyy) làm vật thể
"lắc lư" không giải thích được.

---

## 5. Kiểm tra va chạm

Chỉ những link **cần** chạm mới nên có `<collision>`:

| Link | Collision | Lý do |
|---|---|---|
| 6 bánh | ✅ | lăn trên mặt đất |
| chassis | ✅ (nâng 30 mm) | khung; nâng để bánh, không phải khung, chịu tải |
| carriage, blade, rotor, arm, xích | ❌ | mesh placeholder thấp hơn đáy bánh → bật lên là robot kê lên cụm cắt và bánh quay trượt |

Muốn rà nhanh xem link nào có collision:

```bash
gz sdf -p /tmp/claw_robot.urdf | grep -B2 "<collision" | grep "<collision name"
```

---

## 6. Đo lại sau khi tinh chỉnh

```bash
bash scripts/restart-sim.sh -11          # khởi động + kiểm tra sẵn sàng thật
ros2 run claw_robot_description simulation
```

Kết quả đo trên máy này (Gazebo Harmonic, WSL2, RTF ~0.2):

| Hạng mục | Kết quả đo | Đánh giá |
|---|---|---|
| Chạy thẳng 1.5 m | quãng **1.500 m**, sai số **0.0 %**, trượt ngang **0.000 m**, lệch hướng **0.000 rad** | đạt |
| Rẽ 90° | **1.599 rad** (kỳ vọng 1.571), trôi vị trí **0.000 m** | đạt (sai 1.8 %) |
| `carriage_slide` ±0.10 | **+0.099 / −0.100 / −0.001** | đạt |
| `blade_spin` (lệnh 40) | **30 → 0 rad/s** (trước khi nâng giới hạn) | đạt |
| `trimmer_arm_*_hinge` ±0.60 | **+0.600 / −0.601**, về 0 trong 0.001 | đạt |
| `trimmer_rotor_*_spin` (lệnh ±60) | **±30 rad/s** (bị kẹp bởi giới hạn 30) | đã nâng lên 120 |

Sau khi nâng giới hạn khớp lên 120 rad/s, lưỡi và rotor đạt đúng lệnh.

---

## 7. Công thức chẩn đoán → chỉnh

| Triệu chứng | Nguyên nhân thường gặp | Chỉnh |
|---|---|---|
| Bánh quay mà robot không tiến | bánh không chạm đất (khung/cụm cắt kê), hoặc `mu` quá thấp | so `gz model -p` với bán kính bánh; tăng `mu` |
| Robot lún / nghiêng | `kp` thấp, `minDepth` lớn | tăng `kp`, giảm `minDepth` |
| Rung khi đứng yên | `kd` thấp, `kp` cao, `maxVel` lớn | tăng `kd`, tăng `minDepth`, giảm `maxVel` |
| Quay tại chỗ trượt nhiều | bản chất 6 bánh phải cào ngang | giảm tốc độ quay; hoặc dùng mô hình xích (`TrackedVehicle`) |
| Tay cắt rung / tự tụt | thiếu `dynamics` | tăng `damping`/`friction` của khớp revolute |
| Lưỡi/rotor không đạt tốc độ lệnh | giới hạn `velocity` của khớp thấp | nâng `<limit velocity>` |
| Robot chạy sai tốc độ | `wheel_radius` / `wheel_separation` sai | cập nhật theo mesh thật |

---

## 8. Giới hạn đã biết

- **Bánh xích kiểu 6 bánh rời** không thể quay tại chỗ mà không trượt ngang —
  đó là vật lý, không phải lỗi tham số. Đo được: trôi ngang 0.2–1.0 m mỗi cú
  quay tại chỗ. Muốn triệt để: `gz-sim-track-controller-system` +
  `TrackedVehicle` (xích thật).
- RTF trên WSLg ~0.2: mọi phép đo phải dùng **giây mô phỏng** (`/clock`), không
  dùng `sleep`.
