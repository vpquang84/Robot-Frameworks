# Bố cục vườn tắc 10 luống + mương nước

World `orchard_beds.sdf` được **sinh tự động** từ
[`scripts/gen_orchard_world.py`](../scripts/gen_orchard_world.py). Đừng sửa tay
file SDF — sửa tham số rồi sinh lại.

```bash
python scripts/gen_orchard_world.py                       # bố cục chuẩn 70 m
python scripts/gen_orchard_world.py --row-length 8 \
       --out ros2_ws/src/claw_robot_description/worlds/orchard_test8.sdf
```

---

## 1. Tham số bố cục

| Tham số | Giá trị | Ghi chú |
|---|---|---|
| Số luống tắc | **10** | `KQ_ROWS` |
| Chiều dài luống | **70 m** | cây trải từ x = −35 đến +35 |
| Khoảng cách cây trong luống | **1 m** | 71 cây/luống |
| Khoảng cách giữa hai luống | **3.0 m** | `--row-pitch`, xem §3 |
| Nhóm luống | **5** | cứ 5 luống có 1 mương |
| Mương dọc (chia nhóm) | rộng **0.8 m**, cách luống gần nhất **0.5 m** | |
| Mương ngang ở hai đầu luống | cách cây cuối **2 m** | |

Sinh ra:

```
luống y  : 0, 3, 6, 9, 12, 16.8, 19.8, 22.8, 25.8, 28.8
mương y  : 12.9            (giữa nhóm 1 và nhóm 2; + 2 mương ngoài cùng)
lối đi y : 1.5, 4.5, 7.5, 10.5, 18.3, 21.3, 24.3, 27.3
```

Sơ đồ (nhìn từ trên, trục X là chiều dài luống):

```
        ← 70 m →
   ┌────────────────────────────────┐   y = 0     luống 1
   │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ …  (1 m)   │
   ├────────────────────────────────┤   y = 1.5   lối đi 1  ← robot
   │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ …          │   y = 3     luống 2
   ├────────────────────────────────┤   y = 4.5   lối đi 2
   │            … 5 luống …         │
   ├────────────────────────────────┤   y = 12    luống 5
   │≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈│   y = 12.9  MƯƠNG 0.8 m
   ├────────────────────────────────┤   y = 13.8  luống 6
   │            … 5 luống …         │
   └────────────────────────────────┘   y = 28.8  luống 10
  mương ngang                                   mương ngang
  (2 m từ cây cuối)                             (2 m từ cây cuối)
```

---

## 2. Cách sinh

Mỗi **luống = 1 model** (không phải 71 model): một khối va chạm dạng dải dọc
luống + 71 tán cây và 71 thân cây dạng visual. Nhờ vậy world nhẹ (10 model thay
vì 710) mà vẫn:

- tán cây hiện đủ dày 1 m/cây,
- robot **không thể lấn** vào hàng cây (khối va chạm dải),
- va chạm rẻ hơn nhiều so với 71 khối trụ.

---

## 3. Vì sao khoảng cách luống mặc định là 3.0 m (không phải 1 m)

Yêu cầu ban đầu ghi "khoảng cách 1 m". Đây là điểm cần chốt vì nó quyết định
robot có chạy được hay không:

| Thông số | Giá trị đo |
|---|---|
| Bề rộng robot (2 rotor cắt gốc cây hai bên) | **~0.94 m** |
| Độ trôi ngang mỗi cú quay tại chỗ (đo trên máy này) | **0.2 – 1.0 m** |
| Lối đi còn lại nếu row-pitch = 1.0 m | **0.06 m** → robot không lọt |
| Lối đi còn lại nếu row-pitch = 3.0 m | **~2.0 m** → chạy được |

⇒ Nếu "1 m" là **khoảng cách giữa hai luống** thì robot rộng 0.94 m **không thể**
đi vào (chỉ dư 6 cm, trong khi nó trôi ngang tới 1 m khi quay). Vì vậy script
mặc định **3.0 m** và coi "1 m" là **khoảng cách giữa các cây trong cùng một
luống** — cách hiểu duy nhất cho phép robot làm việc.

Đổi được bằng `--row-pitch`, nhưng **dưới ~1.9 m là robot sẽ va hàng cây**.

---

## 4. Mương nước được mô hình hoá thế nào

Mương là **dải nước thấp hơn mặt cỏ 6 cm**, không phải hố sâu:

- Nếu làm hố rỗng thật, robot sẽ **rơi** khi đi ngang qua → mọi bài kiểm chứng
  chuyển luống đều hỏng.
- Ở bản này, mặt đất vẫn liền nên robot "đi qua mương" như qua một rãnh nông —
  đúng với thực tế vườn (người ta kê ván/đi ở đầu bờ).

Muốn mô phỏng rơi thật: sửa `kq_box` của mương để hạ `z` xuống −0.5 và cắt nền
thành nhiều mảnh — chỉ nên làm khi có bài test riêng cho tình huống rơi.

---

## 5. Chạy robot hết các luống và quay về chỗ xuất phát

`mow_mission` tự động quay về đúng vị trí/hướng xuất phát khi xong
(`-p return_home:=true`, mặc định bật), và in sai số cuối cùng.

```bash
# 1. World chuẩn (10 luống x 70 m)
python scripts/gen_orchard_world.py

# 2. Khởi động: đặt robot ở đầu lối đi 1 (x = -35, y = 1.5)
bash scripts/restart-sim.sh -35      # rồi đặt y: xem ghi chú dưới

# 3. Chạy toàn bộ 8 lối đi + quay về
ros2 run claw_robot_description mow_mission --ros-args \
  -p aisles:="[1.5, 4.5, 7.5, 10.5, 18.3, 21.3, 24.3, 27.3]" \
  -p row_length:=70 -p headland:=1.5 -p speed:=1.0
```

> **Thời gian chạy thật**: 8 lối × 70 m + 7 lần chuyển luống ≈ **640 m**.
> Ở 1.0 m/s là ~640 giây **mô phỏng**; trên máy này (RTF ~0.3–0.5) tương đương
> **~25–35 phút thực**. Muốn xem nhanh thì dùng bản rút gọn 8 m (mục 6).

---

## 6. Bản rút gọn để kiểm chứng nhanh

```bash
python scripts/gen_orchard_world.py --row-length 8 \
       --out ros2_ws/src/claw_robot_description/worlds/orchard_test8.sdf

bash scripts/restart-sim.sh -4            # x=-4, y=1.5 (dùng launch world:=...)
# hoặc chỉ định world:
ros2 launch claw_robot_description sim_garden.launch.py \
  world:=$HOME/claw_ws/install/claw_robot_description/share/claw_robot_description/worlds/orchard_test8.sdf \
  spawn_x:=-4.0 spawn_y:=1.5

ros2 run claw_robot_description mow_mission --ros-args \
  -p aisles:="[1.5, 4.5, 7.5, 10.5, 18.3, 21.3, 24.3, 27.3]" \
  -p row_length:=8 -p headland:=1.5 -p speed:=1.0
```

## 7. Kết quả kiểm chứng

**Chạy 8/8 lối đi (bản rút gọn 8 m/luống, cùng mặt cắt ngang 10 luống + mương):**

```
[1/29]  luống 1 (y=+1.5)          → chạy hết, bám y = 1.50
[15/29] chuyển sang luống y=+18.3 → VƯỢT MƯƠNG sang nhóm 5 luống thứ 2
[29/29] luống 8 (y=+27.3)         → chạy hết, bám y = 27.30
```

Cả 8 lối đi đều xong; mọi lối giữ tim luống chính xác (**y đúng đến 0.00 m**).

**Quay về vị trí xuất phát** (kiểm riêng 2 lối đi + đường vòng đầu bờ):

```
[6/9] ra đầu bờ để quay về
[7/9] đi dọc đầu bờ về luống đầu
[8/9] vào vị trí xuất phát
[9/9] xoay lại hướng ban đầu
so với vị trí xuất phát: lệch 19.4 cm, lệch hướng 1.2°
KẾT THÚC: xong 2 luống          (mã thoát 0)
```

**Thời gian chạy bản đầy đủ (10 luống × 70 m, 8 lối đi):** đường đi ≈ 640 m.
Ở 1.2 m/s là ~530 giây mô phỏng; RTF trên máy này 0.3–0.5 ⇒ **~20–30 phút thực**.

### Ba lỗi đã tìm ra và sửa trong quá trình kiểm chứng

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Robot quay vòng rồi lạc tới y=+54, lăn xuống | `goto` dùng pure-pursuit một pha, `omega` bị kẹp ⇒ điểm đích nằm trong vòng quay nhỏ nhất ⇒ quay vòng vĩnh viễn | Tách 2 pha: **quay tại chỗ cho đúng hướng → đi thẳng tới đích** |
| Robot kẹt trong dải tán cây ở y=+3 | Đích `goto` lùi 3 m nên đường đi **cắt chéo** qua hàng cây | Chuyển luống bằng cách **đi ngang trong đầu bờ** (`rel_x = 0`) |
| Cuối luống không cố định ⇒ đầu bờ sai | Chạy luống theo **quãng đường** nên điểm kết thúc trôi theo chỗ bắt đầu | Chạy theo **mốc x tuyệt đối** (`row_x_start`, `row_x_end`) |
| Quay về nhà bị chặn | Đi thẳng từ luống cuối về nhà ⇒ cắt qua 8 hàng cây | Về theo **đường vòng qua đầu bờ** (ra đầu bờ → đi dọc → vào vị trí) |

Ngoài ra có **chốt an toàn thời gian** (`stage_timeout`, mặc định 150 s mô phỏng):
công đoạn nào chạy quá lâu thì node dừng và báo toạ độ, không chạy lung tung.
