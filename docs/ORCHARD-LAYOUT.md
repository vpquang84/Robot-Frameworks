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

**Kết quả đo**: thả robot vào giữa mương (y = 6.9) thì robot **tụt xuống
z = −0.068 m rồi nằm lại** — tức nó **bắc ngang qua mương** chứ không rơi hẳn.
Lý do vật lý: mương rộng **0.8 m** còn robot rộng **0.94 m** ⇒ hai bánh vẫn tựa
lên hai mép. Muốn robot **rơi hẳn** thì mương phải rộng hơn bề rộng robot
(> ~1.1 m) hoặc phải mô phỏng thân mềm.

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

| Độ lệch ngang | Mép rotor gần thân nhất | Kết luận |
|---|---|---|
| 0.00 m (giữa lối đi) | **+22 cm** | chưa tới gốc |
| **+0.18 m** (dí về phía hàng cây) | **−4.7 cm** | **CHẠM THÂN** |

⇒ Tồn tại một dải offset mà `clear → 0+`: rotor **sát gốc** (vài cm) mà **không
cắt vào thân**. Đó chính là cái cần chứng minh, và công cụ cho biết chính xác
dải đó. Muốn "sát gốc" hơn nữa thì phải mở rộng tầm với của tay cắt (hiện tâm
rotor cách tim robot 0.415 m; lối đi 1.5 m chỉ cho phép offset ±0.28 m).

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
