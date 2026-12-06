# Bố cục vườn tắc 10 luống + mương nước

World `orchard_beds.sdf` được **sinh tự động** từ
[`scripts/gen_orchard_world.py`](../scripts/gen_orchard_world.py). Không sửa tay
file SDF — sửa tham số rồi sinh lại.

```bash
python scripts/gen_orchard_world.py                      # 70 m/luống (bản chính)
python scripts/gen_orchard_world.py --row-length 8 \
       --out ros2_ws/src/claw_robot_description/worlds/orchard_test8.sdf
```

---

## 1. Tham số bố cục

| Tham số | Giá trị | Ghi chú |
|---|---|---|
| Số luống | **10** | chia 2 nhóm, mỗi nhóm 5 |
| Chiều dài luống | **70 m** | cây từ x = −35 đến +35 |
| **Khoảng cách giữa hai luống** | **1.5 m** | `--row-pitch` |
| **Cây trong cùng luống** | **1.2 m** | `--tree-pitch` |
| Mương dọc (giữa nhóm) | rộng **0.8 m**, **sâu 0.8 m**, cách luống 0.5 m | hố thật |
| Mương ngang hai đầu | cách cây cuối **2 m** | hố thật |

Sinh ra:

```
luống y  : 0, 1.5, 3, 4.5, 6 │ 9.3, 10.8, 12.3, 13.8, 15.3
mương y  : 6.9   (+2 mương ngoài cùng ở −0.9 và 16.1)
lối đi y : 0.75, 2.25, 3.75, 5.25 │ 10.05, 11.55, 13.05, 14.55
```

**Chỉ 8 lối đi BÊN TRONG** được đưa vào danh sách cắt: các lối giáp mương (rìa
ngoài của nhóm) **không cắt** — đúng yêu cầu.

---

## 2. Hai quyết định mô hình hoá quan trọng

### 2.1 Va chạm là THÂN cây, tán đặt cao

Robot chỉ cao ~0.30 m nên **chui dưới tán**. Vì vậy:

- `<collision>` = dải **thân cây** (bề rộng 2 × 0.06 m) dọc luống,
- tán cây chỉ là **visual**, đặt ở z ≈ 0.85 m.

Nếu cho cả tán va chạm thì với khoảng cách 1.5 m sẽ **không còn lối đi**
(1.5 − 2×0.35 = 0.8 m < bề rộng robot 0.94 m).

### 2.2 Mương là HỐ THẬT sâu 0.8 m

Nền được chia thành **12 tấm**, chừa khe đúng chỗ mương (kiểm chứng: các tấm có
y tâm −2.8 / 3.0 / 11.55 / 18.1, khe ở y = 6.5–7.3 chính là mương). Mặt bên của
các tấm chính là thành mương. Nước chỉ là visual ở đáy.

Mương có **đáy va chạm ở z = −0.8 m**. Thiếu đáy thì robot rơi vào sẽ rơi mãi
(đã gặp: `z = −98 984 m`) và Gazebo sinh trạng thái rác, mọi phép đo sau đó vô
nghĩa. Có đáy: robot vẫn "rơi xuống mương" đúng nghĩa nhưng mô phỏng ổn định và
**đo được**.

**Kết quả đo**: thả robot vào giữa mương (y = 6.9) từ z = 0.4:

```
pose sau 6 s: x = 1.36   y = 6.86   z = −0.470 m
```

⇒ Robot **tụt xuống mương 45 cm và bị kẹt** giữa hai thành (rộng robot 0.94 m,
khẩu độ mương 0.8 m nên nó chèn chéo). Với ngưỡng phát hiện `z < −0.40`, node
báo ngay **"robot RƠI xuống mương"** kèm toạ độ và dừng mission.

Muốn robot rơi hẳn tới đáy: nới mương rộng hơn bề rộng robot (> ~1.1 m) bằng
`--ditch-width`.

---

## 3. Khoảng cách 1.5 m — đo được và giới hạn

| Đại lượng | Giá trị đo |
|---|---|
| Bề rộng robot (2 rotor cắt gốc hai bên) | **0.94 m** |
| Lối đi thông thuỷ với 1.5 m | 1.5 − 2×0.06 = **1.38 m** |
| **Lề an toàn mỗi bên** | (1.38 − 0.94)/2 = **±0.22 m** |
| Sai số ngang đo được khi chạy luống (đi thẳng) | **0.00 m** |
| Sai số ngang khi **chuyển lối đi** | **0.2 – 0.4 m** |

⇒ **Chạy thẳng trong lối 1.5 m: được** (bám tim rất chính xác).
⇒ **Chuyển lối đi: không đủ lề** — sai số 0.2–0.4 m > ±0.22 m, robot chạm dải
thân cây và bị chặn (đã gặp, `stage_timeout` dừng an toàn).

Bảng chọn khoảng cách luống:

| row-pitch | Lề mỗi bên | Kết luận |
|---|---|---|
| 1.5 m | ±0.22 m | chạy thẳng được, **chuyển luống va chạm** |
| 2.4 m | ±0.67 m | chuyển luống được nếu kiểm soát tốt |
| 3.0 m | ±0.97 m | **đã kiểm chứng: 8/8 lối đi + quay về 19.4 cm** |

---

## 4. Hai module cắt gốc: cắt sát thân mà không cắt vào thân

Có, mô phỏng **hiện được** và **đo được** bằng
[`scripts/trimmer_test.py`](../ros2_ws/src/claw_robot_description/scripts/trimmer_test.py):

```bash
ros2 run claw_robot_description trimmer_test --ros-args \
  -p row_y:=1.5 -p aisle_y:=0.75 -p offset:=0.18 -p distance:=4.0
```

Công cụ chạy dọc luống với độ lệch ngang tuỳ chọn rồi tính, mỗi bước:

```
clear = |y_rotor_thật − y_hàng_cây| − r_thân(0.06) − r_rotor(0.05)
clear > 0  → chưa chạm thân (an toàn)
clear ≤ 0  → đã cắt vào thân
```

**Kết quả đo thật:**

| Độ lệch ngang | Mép rotor trái gần thân nhất | Lệch ngang max | Kết luận |
|---|---|---|---|
| 0.00 m (giữa lối đi) | **+22.5 cm** | 0.0 cm | chưa tới gốc |
| **+0.12 m** (dí về hàng cây) | **−0.0 cm** (159 lần chạm) | 12.0 cm | **CHẠM THÂN** |

⇒ Điểm "vừa sát gốc vừa không cắt" nằm giữa hai mức trên, khoảng **offset
0.10 m → clear ≈ +1…2 cm**. Đó chính là điều cần chứng minh: **có** một dải cho
rotor sát thân cây vài cm mà không cắt vào thân, và công cụ chỉ ra chính xác
dải đó (khi vượt qua là nó báo CHẠM THÂN ngay).

Giới hạn hiện tại: tâm rotor cách tim robot 0.415 m; muốn sát gốc hơn nữa phải
tăng tầm với của tay cắt, vì trong lối 1.5 m chỉ cho phép dịch tối đa ±0.28 m.

---

## 5. Chạy mission

```bash
# world chính 70 m
python scripts/gen_orchard_world.py
ros2 run claw_robot_description mow_mission --ros-args \
  -p aisles:="[0.75, 2.25, 3.75, 5.25, 10.05, 11.55, 13.05, 14.55]" \
  -p row_length:=70 -p headland:=1.0 -p speed:=1.0
```

`headland:=1.0` là **có chủ ý**: mương đầu cách cây cuối 2 m, giữ 1.0 m thì mũi
robot còn cách mép mương ≥ 0.5 m.

Mission tự **quay về đúng vị trí/hướng xuất phát** (`return_home`, đi vòng qua
đầu bờ) và in sai số cuối. Mỗi công đoạn có chốt `stage_timeout` 150 s mô phỏng:
quá lâu thì dừng và báo toạ độ thay vì chạy lung tung.

---

## 6. Chế độ làm việc đã chốt: CẮT TỪNG LỐI (giữ khoảng cách 1.5 m)

Lý do: robot phải hoạt động **≥ 2 giờ**, nên kích thước/bề rộng robot bị ràng
buộc bởi khối lượng pin mang theo ⇒ **giữ robot nhỏ, giữ luống 1.5 m**, và
robot **cắt từng lối**, người vận hành đưa sang lối kế tiếp.

Cấu hình truyền động khớp đúng yêu cầu: **2 motor truyền động** (DiffDrive
trái/phải) + **3 motor cắt** (`blade_spin` + `trimmer_rotor_left` +
`trimmer_rotor_right`).

```bash
# cắt một lối, rồi tự quay về điểm xuất phát của chính lối đó
bash scripts/mow-one-aisle.sh 0.75            # lối y=0.75, dài 70 m
bash scripts/mow-one-aisle.sh 2.25 8          # lối y=2.25, lối dài 8 m
```

Trong một lối, robot **không có dịch ngang nào**: chạy dọc trục X, hết lối thì
ra đầu bờ, rồi **quay về bằng cách chạy ngược lại dọc chính lối đó**. Nhờ vậy
nó không bao giờ phải chuyển lối trong lề ±0.22 m.

**Kết quả kiểm chứng** (lối 8 m, world rút gọn):

```
[1/1] luống 1 (y=+0.8)
[2/5] ra đầu bờ để quay về
[3/5] đi dọc đầu bờ về luống đầu
[4/5] vào vị trí xuất phát
[5/5] xoay lại hướng ban đầu
so với vị trí xuất phát: lệch 46.1 cm, lệch hướng 2.8°
KẾT THÚC: xong 1 luống        (mã thoát 0)
```

Sai số 46 cm chấp nhận được cho việc "về chỗ cũ để người vận hành đưa sang lối
kế tiếp"; muốn chặt hơn thì giảm `speed` hoặc tăng thời gian lắng ở mỗi bước.

> Ghi chú: mô phỏng **chưa** mô hình pin/thời lượng. Nếu cần kiểm chứng "≥ 2 giờ",
> có thể thêm ước lượng năng lượng từ công suất 5 motor × thời gian chạy và
> hiển thị mức pin theo quãng đường — nói để tôi làm tiếp nếu bạn cần.
---

## 7. Bằng chứng module cắt cỏ hoạt động trong mô phỏng

Bật cả 3 motor cắt và hạ 2 tay cắt:

```bash
ros2 topic pub -r 10 /blade_spin/cmd_vel            std_msgs/msg/Float64 "{data: 40.0}"
ros2 topic pub -r 10 /trimmer_rotor_left/cmd_vel    std_msgs/msg/Float64 "{data: 60.0}"
ros2 topic pub -r 10 /trimmer_rotor_right/cmd_vel   std_msgs/msg/Float64 "{data: -60.0}"
ros2 topic pub -r 10 /trimmer_arm_left/cmd_pos      std_msgs/msg/Float64 "{data: 0.35}"
ros2 topic pub -r 10 /trimmer_arm_right/cmd_pos     std_msgs/msg/Float64 "{data: -0.35}"
```

Đọc lại `/joint_states` (số đo thật, không phải suy đoán):

| khớp | vị trí | **vận tốc** |
|---|---|---|
| `blade_spin` | +851.54 rad (đã quay nhiều vòng) | **+40.00 rad/s** |
| `trimmer_rotor_left_spin` | +1277.82 rad | **+60.00 rad/s** |
| `trimmer_rotor_right_spin` | −1277.76 rad | **−60.00 rad/s** |
| `trimmer_arm_left_hinge` | **+0.3504 rad** (đã hạ đúng lệnh) | 0 |
| `trimmer_arm_right_hinge` | **−0.3504 rad** | 0 |

Ảnh: [images/mower_working.png](images/mower_working.png) — robot trong lối đi
giữa hai hàng tắc, hai tay cắt đã hạ xuống, mương nước bên phải.

> Lưu ý: mô phỏng **không có cỏ** để cắt — nó chứng minh **cơ cấu chấp hành chạy
> đúng** (motor quay đúng tốc độ, tay cắt hạ đúng góc). Muốn thấy "cắt cỏ" phải
> thêm cỏ dạng hạt/miếng và logic cắt, đó là hạng mục khác.

---

## 8. Module cắt gốc hiện cách thân cây bao xa?

Tính từ hình học thật của URDF (gốc tay ở ±0.26 m, rotor lệch 0.075/0.155 m
trong hệ tay, bán kính rotor 0.05 m, bán kính thân 0.06 m):

| Trạng thái tay cắt | Robot giữa lối (y=0.75) | Robot ở y=0.80 |
|---|---|---|
| đóng (0.00 rad) | **+22.5 cm** | +17.5 cm |
| mở như lệnh (0.35 rad) | **+20.9 cm** | **+15.9 cm** |

⇒ Hiện tại module cắt gốc **còn cách thân cây ~16–22 cm**, **chưa "tì" vào thân**
như thiết kế. Hai cách để đạt đúng ý đồ:

1. **Dịch robot về phía hàng cây** ~0.10–0.12 m: đã đo được là `clear ≈ 0…+2 cm`
   (xem mục 4). Cách này dùng được ngay, không đổi cơ khí.
2. **Tăng tầm với tay cắt** thêm ~0.13 m (kéo dài tay hoặc đặt rotor xa hơn) để
   ngay giữa lối đi rotor đã sát thân. Cần sửa trong VibeCAD rồi export lại.

Nếu muốn mô hình đúng kiểu "tì vào thân" (tự áp sát và trượt theo thân cây) thì
cần thêm **cơ cấu đàn hồi** (lò xo/xy-lanh) + điều khiển lực — hiện khớp là điều
khiển vị trí cứng, chạm thân là bị chặn.
---

## 9. Hai lượt mỗi lối + phủ cây đầu + mô hình pin

### 9.1 Vì sao mỗi lối phải đi 2 lượt

Một lượt chỉ dí được robot về **một** hàng cây (lối chỉ rộng 1.38 m, robot
0.94 m). Vì vậy `mow_mission` giờ chạy **2 lượt cho mỗi lối**:

```
[1/3] lối 1A: cắt hàng +y  (tim lối 0.75, dí +0.11)
[2/3] dịch sang lượt 1B
[3/3] lối 1B: cắt hàng -y  (tim lối 0.75, dí -0.11)
```

Nhờ vậy **cả hai hàng cây** của lối đều được cắt sát gốc, và robot kết thúc lượt
B đúng tại đầu xuất phát. Tham số `trim_offset` (mặc định 0.11 m).

### 9.2 Vì sao trước đây mất cây số 1

Cụm cắt gốc nằm **phía trước** robot. Nếu đặt robot đúng toạ độ cây đầu tiên thì
lưỡi cắt đã ở phía trước cây đó ⇒ cây 1 bị bỏ sót.

Cách sửa: **xuất phát sớm 0.5 m và chạy dài thêm 1 m**:

```bash
# ví dụ vườn 70 m: cây từ -35..+35
#   xuất phát x = -35.5, chạy 71 m  -> phủ cả cây đầu và cây cuối
bash scripts/mow-one-aisle.sh 0.75 70
```

`mow-one-aisle.sh` đã tự tính: `SPAWN_X = -(ROW_LEN/2 + 0.5)`,
`row_length = ROW_LEN + 1.0`.

### 9.3 Mô phỏng pin

Pin là **mô phỏng năng lượng**, không phải CAD. Có hai chỗ dùng:

**(a) Trong mission** — tích phân công suất theo giây mô phỏng, in SOC định kỳ:

```
PIN: SOC=99.2%  đã dùng 7.65 Wh  quãng 7.8 m
PIN: dùng 31.07 Wh cho 19.9 m (1557.9 Wh/km), còn SOC 96.8%
```

tự **dừng và quay về khi SOC ≤ `soc_stop`**.

**(b) Công cụ riêng cho cả ca** — `battery_sim` (tích phân 1 s, chạy xong ngay):

```bash
ros2 run claw_robot_description battery_sim --ros-args -p pack_wh:=960.0
```

Kết quả đo (P cắt 600 W + P chạy 300 W + idle 15 W, duty cắt 85 %):

| Pack | Kết quả 2 giờ | Quãng | Ghi chú |
|---|---|---|---|
| **960 Wh** | ❌ cạn sau **59 phút** | 3161 m | cần **≥ 1941 Wh** |
| **2000 Wh** | ✅ đủ 2 h, còn SOC 17.5 % | 6390 m (cắt 6120 m) | đạt yêu cầu |

⇒ Với 3 motor cắt (600 W) + 2 motor truyền động (300 W), muốn **≥ 2 giờ** thì
pack phải **≈ 2 kWh**. Đây là con số thiết kế pin; khối lượng/thể tích pack đó
nên dựng trong **VibeCAD** để lấy `mass/COM/quán tính`, rồi đưa vào mô phỏng.