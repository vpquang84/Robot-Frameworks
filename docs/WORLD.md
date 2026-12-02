# Môi trường mô phỏng — dựng lại từ video hiện trường

File world: `ros2_ws/src/claw_robot_description/worlds/orchard_beds.sdf`
Model thư viện: `ros2_ws/src/claw_robot_description/worlds/models/`
Sinh bởi: `scripts/gen_orchard_world.py`

---

## 1. Video hiện trường cho thấy gì

Nguồn đối chiếu: video quay vườn thực tế (8.6 s, 1280×720) — `2aOboRFk2FhY2uw2alMvijkapR9ZFpcN3qZxRn9M.mp4`.

Các đặc điểm rút ra (dùng làm tham số hình học):

| Đặc điểm | Quan sát | Thể hiện trong mô phỏng |
|---|---|---|
| Cây | Cây có múi non, cao ~1.6–1.8 m, tán ~1.1 m | `orchard_tree`: thân 0.85 m + 4 khối tán cầu dẹt |
| Mô đất | Mỗi gốc có mô đất nâu sẫm, đường kính ~1.2 m, cao ~0.1 m | Ellipsoid `0.62 0.62 0.075` trong `orchard_tree` |
| Hàng | Trồng thành hàng, cách nhau ~3 m; trong hàng ~2 m | 6 hàng × 12 cây, bước 3.0 m / 2.4 m |
| Lối đi | Phủ cỏ, không phải luống đất trơ | `orchard_ground` + 80 vạt cỏ lốm đốm |
| Lưới che nắng | Lưới xanh căng trên cọc sắt mạ kẽm, cao ~2.4 m, phủ một vùng lớn | `shade_net` (13 × 17.2 m) + 12 `net_post` |
| Cọc đánh dấu | Cọc mảnh cao ~0.9 m rải rác | 8 `marker_stake` |
| Đất trơ / bùn | Vạt đất sẫm rải trong lối đi | 10 `soil_patch` |
| Nền phông | Dừa, nhà cấp 4, dải cây xa | `palm_tree`, `farm_house`, `hedge_row` |

## 2. Bố cục

```
        +X  (hướng robot tiến)  →
   y=+7.5   ●   ●   ●   ●   ●   ●      hàng cây
   y=+4.5   ●   ●   ●   ●   ●   ●
   y=+1.5   ●   ●   ●   ●   ●   ●
   y=  0    ──────────────────────    LỐI ĐI ROBOT (xuất phát tại x=0)
   y=-1.5   ●   ●   ●   ●   ●   ●
   y=-4.5   ●   ●   ●   ●   ●   ●
   y=-7.5   ●   ●   ●   ●   ●   ●
            x=-13.2 …  x=+13.2        bước 2.4 m

   Lưới che nắng: phủ nửa vườn phía +X (x = 0 … 13), cao 2.4 m,
   cọc đỡ né hẳn lối đi y = 0 nên robot không bị chặn khi xuất phát.
```

Khoảng trống thực tế trong lối đi: `3.0 − 2×0.62 ≈ 1.76 m`, robot rộng ~0.85 m ⇒ còn ~0.45 m mỗi bên. Đủ để chạy nhưng vẫn sát thực tế vườn.

## 3. Đổi bố cục

Sửa tham số ở đầu `scripts/gen_orchard_world.py` rồi sinh lại:

```bash
python scripts/gen_orchard_world.py     # ghi đè worlds/orchard_beds.sdf
```

| Tham số | Ý nghĩa |
|---|---|
| `ROW_Y` | Toạ độ Y của từng hàng cây (khoảng cách hàng) |
| `TREE_X0`, `TREE_DX`, `TREE_N` | Cây đầu tiên, bước trong hàng, số cây mỗi hàng |
| `TREE_YAW` | Góc xoay lệch của từng cây (tránh cảm giác "đóng dấu") |
| `NET_X`, `NET_Z` | Vị trí tấm lưới theo X và cao độ lưới |
| `POST_X`, `POST_Y` | Lưới cọc đỡ — **đừng đặt `POST_Y` có 0** (sẽ chắn lối robot) |
| `GRASS_N`, `GRASS_SEED` | Số vạt cỏ lốm đốm và seed (giữ seed để bố cục lặp lại được) |
| `STAKES`, `PATCHES`, `BUMPS` | Cọc, vạt đất, ụ đất |
| `PALMS`, `HEDGES`, `HOUSE_POSE` | Nền phông |

Nếu muốn chỉnh tay vĩnh viễn thì xoá script và coi file SDF là nguồn duy nhất —
nhưng khi đó mọi thay đổi bố cục phải sửa từng khối `<include>`.

## 4. Quy ước khi viết model mới

1. **Tên `<include>` phải duy nhất.** Gazebo từ chối include trùng tên
   (`model with name[...] already exists`) và **cả world không nạp được**.
   Script tự đặt tên `orchard_tree_r0_c3`, `net_post_2_1`, …
2. **Không dùng `<scale>` trong `<include>`** — không có trong spec SDF, Gazebo
   chỉ copy nguyên văn và cảnh báo, không áp dụng.
3. **`<transparency>` là con của `<visual>`**, không phải của `<material>`.
4. **Không dùng `<atmosphere>`** — bật nó làm nền trời render đen trên máy này.
   Dùng `<scene><background>` như hiện tại.

## 5. Vì sao không dùng PBR (texture)

Đã thử 3 biến thể material có `albedo_map` (metal + metalness 0, metal + mặc định,
specular + glossiness) trong cùng một world đối chứng:

| Biến thể | Kết quả |
|---|---|
| `<pbr><metal>` + `albedo_map` | **render đen** |
| `<pbr><specular>` + `albedo_map` | **render đen** |
| material cổ điển (ambient/diffuse) | đúng màu |

Log `~/.gz/rendering/ogre2.log` cho thấy texture **vẫn được nạp** (đã thêm resource
location), nhưng shader PBR trả về đen kèm cảnh báo
`active samplers with a different type refer to the same texture image unit` —
đây là giới hạn của GL stack trong WSLg trên máy này.

⇒ Chọn material cổ điển. Hệ quả: nền cỏ phẳng một màu, nên bù bằng 80 vạt
`grass_patch_*` (3 tông màu) rải có seed để tạo độ lốm đốm.

Nếu sau này chạy trên GPU rời (không qua WSLg) và PBR hoạt động, có thể thêm lại
texture: chỉ cần đổi material trong `orchard_ground` / `orchard_tree` / `soil_patch`
và bỏ các vạt cỏ.

## 6. Kiểm chứng đã chạy

```bash
# 1. Cú pháp từng model
for d in worlds/models/*/; do gz sdf -k "$d/model.sdf"; done

# 2. Nạp headless (phải không có "already exists" / "Unable to find uri")
gz sim -s -r --iterations 300 <world>

# 3. Đếm entity trong world đang chạy
gz model --list | wc -l          # 199 <include> thuoc 13 model khac nhau

# 4. Chạy đầy đủ + robot
ros2 launch claw_robot_description sim_garden.launch.py
```

Kết quả xác nhận: world nạp sạch, `Entity creation successful` cho `claw_robot`,
robot đứng đúng lối đi y = 0 giữa hai hàng cây.

## 7. Muốn xem từ tầm mắt robot

Gazebo GUI có service điều khiển camera, dùng để chụp ảnh đối chiếu nhanh:

```bash
# đặt camera cao 1.2 m tại x=-4, nhìn dọc +X
gz service --service /gui/move_to/pose \
  --reqtype gz.msgs.GUICamera --reptype gz.msgs.Boolean \
  --req 'pose: {position: {x: -4.0, y: 0.0, z: 1.2}, orientation: {w: 1.0}}'
```
