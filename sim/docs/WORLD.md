# Môi trường mô phỏng — vườn cây ăn trái

World mặc định: `ros2_ws/src/claw_robot_description/worlds/orchard_beds.sdf`
Model thư viện: `ros2_ws/src/claw_robot_description/worlds/models/`
Sinh bởi: `scripts/gen_orchard_world.py`

---

## 1. Hai cấu hình

| | **light (mặc định)** | **full (`--full`)** |
|---|---|---|
| File | `orchard_beds.sdf` | `orchard_beds_full.sdf` (không commit) |
| Entity | **41** (1 nền + 40 cây) | 199 |
| 2000 iteration headless | **4.4 s** | 12.1 s |
| Dùng khi | **chạy mô phỏng hằng ngày** | chụp ảnh đối chiếu thực tế |
| Có gì | nền cỏ + hàng cây có mô đất gốc | thêm lưới che nắng, cọc đỡ, cọc đánh dấu, vạt đất, ụ đất, 80 vạt cỏ, dừa, dải bụi, nhà |

Bản `full` **không nằm trong repo** (sinh lại bằng một lệnh) để tránh một file
1000 dòng sinh tự động bị lệch khi model thay đổi:

```bash
python scripts/gen_orchard_world.py --full
```

Lý do tách: robot cắt cỏ chỉ cần *nền cỏ + gốc cây đúng vị trí*. Lưới che nắng,
cọc, dừa, nhà… không tham gia bài toán cắt cỏ nhưng chiếm 158/199 entity và
gần 3 lần thời gian mô phỏng.

## 2. Vì sao chỉ giữ nền cỏ và hàng cây

Robot có **3 module cắt**:

```
                ← +X (chiều tiến)

   y=+2.0   ○ ○ ○ ○ ○ ○ ○ ○ ○ ○     hàng cây + mô đất  ← module cắt TRƯỚC-PHẢI
   y=  0    ─────────────────────   lối đi (cỏ)        ← module cắt TRUNG TÂM
   y=-2.0   ○ ○ ○ ○ ○ ○ ○ ○ ○ ○     hàng cây + mô đất  ← module cắt TRƯỚC-TRÁI
   y=-4.5   ○ ○ ○ ○ ○ ○ ○ ○ ○ ○
```

- **Module giữa** cắt cỏ dọc lối đi `y = 0`.
- **2 module phía trước, hai bên** làm việc ở gốc cây: chúng "đi" theo hàng
  `y = ±1.5`, ôm mô đất quanh gốc.

⇒ Vật thể bắt buộc: **mặt cỏ** (nền) và **cây + mô đất** ở đúng khoảng cách.
Hàng `y = ±4.5` giữ lại để lối đi kế bên không trống, giúp đánh giá ranh giới
luống khi chạy.

## 3. Bố cục

| Tham số | Giá trị | Ghi chú |
|---|---|---|
| Hàng cây | `y = -6.0, -2.0, 2.0, 6.0` | **4.0 m** giữa tâm hai hàng |
| Cây mỗi hàng | 10, `x = -10.8 → 10.8` | bước 2.4 m |
| Mô đất gốc | Ø 1.24 m, cao 0.09 m | bán kính 0.62 m |
| Khoảng trống lối đi | `4.0 − 2×0.62 ≈ 2.76 m` | robot rộng ~0.85 m, lề ±0.95 m |
| Xuất phát robot | `(0, 0, 0.05)` | giữa hai hàng ±1.5, không đè gốc |
| Nền | 90 × 60 m, mặt trên `z = 0` | |

Cây đặt ở `x = ±1.2, ±3.6, …` nên **`x = 0` là khoảng trống** — robot không
sinh ra trong gốc cây.

## 4. Đổi bố cục

Sửa tham số ở đầu script rồi sinh lại:

```bash
python scripts/gen_orchard_world.py          # light -> world đang dùng
python scripts/gen_orchard_world.py --full   # bản đầy đủ để chụp ảnh
```

| Tham số | Ý nghĩa |
|---|---|
| `LIGHT_ROW_Y` | Toạ độ Y từng hàng (khoảng cách hàng) |
| `LIGHT_TREE_X0`, `LIGHT_TREE_DX`, `LIGHT_TREE_N` | Cây đầu, bước trong hàng, số cây |
| `TREE_YAW` | Góc xoay lệch từng cây (tránh cảm giác "đóng dấu") |
| `FULL_*` | Tương tự cho bản đầy đủ |
| `NET_X`, `NET_Z`, `POST_*` | Lưới + cọc (bản full) — **`POST_Y` không được có 0** (sẽ chắn lối robot) |
| `GRASS_*` | Vạt cỏ lốm đốm (bản full) |

## 5. Model có sẵn

| Model | Vai trò | Collision |
|---|---|---|
| `orchard_ground` | nền cỏ 90 × 60 m | có (µ = 1.1) |
| `orchard_tree` | mô đất + thân 0.85 m + 2 khối tán | thân + mô đất |
| `shade_net`, `net_post`, `marker_stake`, `soil_patch`, `dirt_bump`, `grass_patch_*`, `palm_tree`, `hedge_row`, `farm_house` | chỉ dùng ở bản `full` | lưới/vạt cỏ: không |

Với robot cắt cỏ, `orchard_tree` cố ý giữ tối thiểu: 2 khối tán (không va chạm),
thân và mô đất có va chạm. Bản trước có 4 khối tán + 1 collision bao — bỏ đi
không ảnh hưởng gì vì tán nằm cao 1.1–1.7 m.

## 6. Quy ước khi viết model mới

1. **Tên `<include>` phải duy nhất.** Gazebo từ chối include trùng tên
   (`model with name[...] already exists`) và **cả world không nạp được**.
   Script tự đặt tên `orchard_tree_r0_c3`, `net_post_2_1`, …
2. **Không dùng `<scale>` trong `<include>`** — không có trong spec SDF, Gazebo
   chỉ copy nguyên văn và cảnh báo, không áp dụng.
3. **`<transparency>` là con của `<visual>`**, không phải của `<material>`.
4. **Không dùng `<atmosphere>`** — bật nó làm nền trời render đen trên máy này.
   Dùng `<scene><background>`.

## 7. Vì sao không dùng PBR (texture)

Đã thử 3 biến thể material có `albedo_map` (metal + metalness 0, metal mặc định,
specular + glossiness) trong cùng một world đối chứng:

| Biến thể | Kết quả |
|---|---|
| `<pbr><metal>` + `albedo_map` | **render đen** |
| `<pbr><specular>` + `albedo_map` | **render đen** |
| material cổ điển (ambient/diffuse) | đúng màu |

Log `~/.gz/rendering/ogre2.log` cho thấy texture **vẫn được nạp** (đã thêm
resource location), nhưng shader PBR trả về đen kèm cảnh báo
`active samplers with a different type refer to the same texture image unit` —
giới hạn của GL stack trong WSLg trên máy này.

⇒ Dùng material cổ điển. Với bản `light` điều này không ảnh hưởng gì (mặt cỏ
phẳng một màu); bản `full` bù bằng 80 vạt `grass_patch_*` ba tông màu.

## 8. Kiểm chứng

```bash
# Cú pháp từng model
for d in worlds/models/*/; do gz sdf -k "$d/model.sdf"; done

# Nạp headless — phải KHÔNG có "already exists" / "Unable to find uri"
gz sim -s -r --iterations 2000 <world>

# Chạy đầy đủ + robot
ros2 launch claw_robot_description sim_garden.launch.py
```

Kết quả đo trên máy hiện tại:

| World | Entity | 2000 iteration | Lỗi nạp |
|---|---|---|---|
| `orchard_beds.sdf` (light) | 41 | 4.4 s | 0 |
| `orchard_beds_full.sdf` | 199 | 12.1 s | 0 |

`ros2 launch` báo `Entity creation successful`, `claw_robot` đứng đúng lối đi
`y = 0`. Ảnh: `docs/images/orchard_light.png` (light),
`docs/images/orchard_eye_level.png` và `orchard_overview.png` (full).

> Lưu ý: `gz sdf -k <world>` báo `Unable to find uri[model://...]` là do CLI đó
> không có find callback — không phải lỗi thật. Chỉ kết quả nạp bằng `gz sim` mới
> có ý nghĩa.

## 9. Xem từ tầm mắt robot

```bash
# camera cao 1.1 m tại x = -3.5, nhìn dọc +X (robot ở gốc toạ độ)
gz service --service /gui/move_to/pose \
  --reqtype gz.msgs.GUICamera --reptype gz.msgs.Boolean \
  --req 'pose: {position: {x: -3.5, y: 0.0, z: 1.1}, orientation: {w: 1.0}}'
```
