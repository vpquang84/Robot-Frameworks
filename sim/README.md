# Môi trường mô phỏng (giữ lại từ robot cũ)

Thư mục này giữ phần **môi trường** của repo cũ; không chứa robot cũ.

| Đường dẫn | Nội dung |
|---|---|
| `worlds/orchard_beds.sdf` | World vườn cây (light) — gazebo SDF |
| `worlds/orchard_test8.sdf` | World test 8 hàng |
| `worlds/models/` | Cây, cỏ, đất, mương, nhà, lưới che... (model dùng chung) |
| `scripts/gen_orchard_world.py` | Script sinh world; đường dẫn xuất đã sửa về `sim/worlds/` |
| `docs/ORCHARD-LAYOUT.md`, `docs/WORLD.md` | Tài liệu bố cục/môi trường cũ |
| `docs/images/orchard_*.png` | Ảnh môi trường |

## Cảnh báo: world hiện tại là bản legacy

World đang có dùng bố cục cũ (hàng cách ~4 m, chưa có nền sình theo yêu cầu mới). Yêu cầu robot-v2
đã chốt:

- lưới vuông 1,5 m × 1,5 m;
- thân cây r = 0,06 m, cao 0,55 m, tán z = 0,85 m;
- lối thông thủy ~1,38 m;
- mương 0,8 m × 0,8 m cách hàng 0,5 m;
- nền ẩm/sình nhẹ, lún 3–5 cm; cỏ cao 15–30 cm.

Việc sinh lại world theo các tham số trên là bước riêng (C-07 trong `docs/requirements.md`);
chưa dùng world legacy để nghiệm thu robot v2.

Chạy sinh world (khi cập nhật xong tham số):

```bash
python sim/scripts/gen_orchard_world.py
python sim/scripts/gen_orchard_world.py --full
```
