# Robot-Frameworks

Thiết kế khung robot (VibeCAD) → xuất mesh → mô phỏng ROS 2 Jazzy + Gazebo Harmonic (WSL2 Ubuntu 24.04).

Repo này là **một nguồn sự thật duy nhất** cho cả bản thiết kế CAD và mô hình mô phỏng,
được dùng đồng thời từ Windows (VibeCAD) và WSL (ROS 2 / Gazebo).

> **Mới bắt đầu?** Đọc [docs/HUONG-DAN.md](docs/HUONG-DAN.md) — hướng dẫn toàn tập
> 9 phase từ cài môi trường → thiết kế VibeCAD → URDF → Gazebo → điều khiển →
> gỡ lỗi, viết cho người chưa biết ROS 2/Gazebo.

---

## 1. Luồng dữ liệu

```
┌─────────────────────────── Windows ───────────────────────────┐
│  VibeCAD 26.3 (FreeCAD-based)                                 │
│      D:\VibeCAD-workspace\*.FCStd                             │
│                          │                                    │
│                          │ ① Save thiết kế                    │
│                          │ ② Export STL (theo tên part)       │
│                          ▼                                    │
│  scripts\import-cad.ps1 ──► cad\vibecad\claw_robot.FCStd      │
│                          └─► ros2_ws\src\...\meshes\*.stl     │
│                          │                                    │
│                          │ ③ git commit + push                │
└──────────────────────────┼────────────────────────────────────┘
                           ▼
                  github.com/vpquang84/Robot-Frameworks
                           │
┌──────────────────────────┼──────────────────── WSL2 Ubuntu 24.04 ─┐
│                          ▼                                        │
│  /mnt/d/DeepSeek-Harness/Robot-Frameworks   ← checkout duy nhất   │
│      ros2_ws/src/claw_robot_description                           │
│      │                                                            │
│      │ symlink  ~/claw_ws/src/claw_robot_description              │
│      ▼                                                            │
│  ~/claw_ws  (build/ install/ log/ nằm trên ext4 — KHÔNG vào git)  │
│      │                                                            │
│      ▼                                                            │
│  colcon build  ──►  ros2 launch claw_robot_description            │
│                     sim_garden.launch.py  ──►  Gazebo             │
└───────────────────────────────────────────────────────────────────┘
```

## 2. Cấu trúc repo

| Đường dẫn | Nội dung | Ghi chú |
|---|---|---|
| `cad/vibecad/claw_robot.FCStd` | Bản thiết kế gốc đang dùng | Git LFS |
| `cad/vibecad/archive/` | Các phiên bản thiết kế trước | Git LFS |
| `ros2_ws/src/claw_robot_description/` | Package ROS 2 (`package.xml`, `CMakeLists.txt`) | |
| `…/urdf/claw_robot.urdf.xacro` | Mô hình robot (242 dòng, tham số hoá) | LF |
| `…/meshes/*.stl` | 22 mesh (1.4 MB) — **hiện là placeholder hộp/trụ**, chưa export từ VibeCAD | git thường |
| `…/worlds/orchard_beds.sdf` | World **light** (mặc định) — chỉ nền cỏ + hàng cây có mô đất, **41 entity** | sinh bởi script |
| `…/worlds/models/` | 13 model dùng chung; world light chỉ dùng `orchard_ground` + `orchard_tree` | |
| `scripts/gen_orchard_world.py` | Sinh world: mặc định light, `--full` cho bản chi tiết để chụp ảnh | |
| `…/launch/sim_garden.launch.py` | Launch file mô phỏng | LF |
| `docs/` | Kiến trúc & quy trình | |
| `scripts/` | Script build / import / sync, và `check-sim.sh` để chẩn đoán phiên chạy | |

## 3. Bắt đầu nhanh

### WSL (một lần)

```bash
# Trỏ workspace colcon hiện có (~/claw_ws/src/...) về repo — không copy file
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/setup-wsl-link.sh
```

### Mỗi ngày

```bash
# Build + chạy mô phỏng
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh

# hoặc dùng đúng thói quen cũ (symlink làm cho lệnh này vẫn chạy y như trước)
cd ~/claw_ws && colcon build --symlink-install && source install/setup.bash
ros2 launch claw_robot_description sim_garden.launch.py
```

### Cho robot chạy hết một luống

Robot đứng ở đầu luống rồi tự bám tim lối đi chạy hết cả hàng cây, camera bám theo:

```bash
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh spawn_x:=-11.0
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/demo-row.sh
```

Đo thật: 21.00 m từ x=−11 tới x=+10, lệch ngang **3.8 cm**, lệch hướng **0.0025 rad**.
Node `row_drive` dùng `/odom` để giữ tim luống — xem [docs/HUONG-DAN.md](docs/HUONG-DAN.md) mục 8.5.

![Robot chạy giữa luống, camera bám theo](docs/images/robot_row_run.png)

Robot **không hiện** trong Gazebo? Chạy script chẩn đoán — nó nói rõ đang tắc ở đâu:

```bash
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/check-sim.sh
```

```
=== 3. Robot có trong world không ===
  CÓ: claw_robot đã spawn.
=== 5. Số link (mô hình đủ chưa) ===
  17 link sau khi gộp khớp fixed (URDF có 23 link)
KẾT LUẬN: OK — Gazebo đang chạy và robot đã trong world.
```

Windows (sau khi sửa thiết kế trong VibeCAD):

```powershell
scripts\import-cad.ps1 -MeshesFrom "D:\VibeCAD-workspace\export"
scripts\sync.ps1 -Message "cad: chỉnh chiều dài tay trimmer"
```

## 4. Nguyên tắc

1. **Không bao giờ commit `build/`, `install/`, `log/`** — đã ignore, và chúng nằm trên ext4 của WSL.
2. **Không copy file qua lại giữa Windows và WSL** — cùng một checkout `/mnt/d`, chỉ một bản.
3. **`.FCStd` vào LFS, `.stl` ở git thường** — xem giải thích trong `.gitattributes`.
4. **Mesh phải export ở đơn vị mét, gốc toạ độ ở gốc mô hình, không normalize** — URDF đang giả định vậy.
5. **Commit từ Windows** (đã có Git Credential Manager + git-lfs). WSL chưa có `git-lfs`.
6. **World chỉ giữ thứ robot cần cắt cỏ** — nền cỏ + hàng cây có mô đất gốc.
   Lưới che nắng / cọc / nền phông chỉ bật khi muốn chụp ảnh đối chiếu (`--full`),
   vì chúng chiếm 158/199 entity mà không tham gia bài toán cắt cỏ.

> **Trạng thái mesh (2026-12-02):** 22 file `.stl` trong repo hiện là *placeholder*
> (hộp/trụ sinh tự động, header `MESH-MESH-…`), không phải hình học thật của VibeCAD.
> Quy trình thay mesh thật (macro xuất hàng loạt + kiểm tra + cập nhật URDF):
> [docs/VIBECAD-MESH.md](docs/VIBECAD-MESH.md).

Bắt đầu từ đây: [docs/HUONG-DAN.md](docs/HUONG-DAN.md) ·
Mesh thật từ VibeCAD: [docs/VIBECAD-MESH.md](docs/VIBECAD-MESH.md) ·
Kiến trúc đồng bộ: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) ·
Quy trình hằng ngày: [docs/WORKFLOW.md](docs/WORKFLOW.md) ·
Môi trường mô phỏng (bố cục vườn, cách đổi hàng cây): [docs/WORLD.md](docs/WORLD.md)
