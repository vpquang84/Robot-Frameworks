# Quy trình hằng ngày

Giả định: repo ở `D:\DeepSeek-Harness\Robot-Frameworks`, WSL distro `Ubuntu-24.04`,
workspace colcon `~/claw_ws`. Tất cả script chạy được từ bất kỳ đâu (tự tìm repo).

---

## A. Chuẩn bị một lần

```bash
# 1) Trong WSL: trỏ package về repo (chỉ chạy khi muốn gộp về một bản source)
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/setup-wsl-link.sh

# 2) Kiểm chứng
cd ~/claw_ws && colcon list        # phải thấy claw_robot_description
```

Windows:

```powershell
cd D:\DeepSeek-Harness\Robot-Frameworks
.\scripts\sync.ps1 -DryRun         # kiểm tra môi trường git + lfs + trạng thái
```

---

## B. Vòng lặp thường ngày

### B1. Sửa thiết kế trong VibeCAD (Windows)

> Hiện 22 mesh trong repo là placeholder (hộp/trụ), chưa phải export từ VibeCAD.
> Bước dưới đây là bước còn thiếu để mô phỏng đúng hình học thật.

1. Mở `D:\VibeCAD-workspace\...FCStd`, sửa, **Save**.
2. Export từng part ra STL vào một thư mục, ví dụ `D:\VibeCAD-workspace\export`.
   - Đơn vị **mét**, gốc toạ độ ở gốc mô hình, **không** normalize/scale.
   - Tên file phải trùng tên part trong `urdf/claw_robot.urdf.xacro`
     (`chassis.stl`, `wheel_front_left.stl`, …). Script sẽ cảnh báo nếu có STL lạ.
3. Đưa vào repo:

```powershell
cd D:\DeepSeek-Harness\Robot-Frameworks
.\scripts\import-cad.ps1 -MeshesFrom "D:\VibeCAD-workspace\export"
```

Script sẽ: archive bản `.FCStd` cũ → cập nhật `cad\vibecad\claw_robot.FCStd`
→ chép mesh → cảnh báo mesh không được URDF dùng → in `git status`.

### B2. Mô phỏng (WSL)

```bash
# cách 1: một lệnh, tự build + launch
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh

# cách 2: thói quen cũ (symlink làm cho lệnh này vẫn đúng)
cd ~/claw_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
ros2 launch claw_robot_description sim_garden.launch.py
```

Kiểm tra nhanh mô hình trước khi mở Gazebo:

```bash
xacro ~/claw_ws/src/claw_robot_description/urdf/claw_robot.urdf.xacro > /tmp/claw_robot.urdf
check_urdf /tmp/claw_robot.urdf
```

### B2b. Cho robot chạy hết một luống

Robot đứng ở **đầu luống** rồi tự chạy bám tim lối đi, camera bám theo:

```bash
# 1. spawn ở đầu luống (x = -11), có cả hàng cây phía trước
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh spawn_x:=-11.0

# 2. chạy hết luống, camera bám robot
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/demo-row.sh
#    SPEED=0.4 DISTANCE=8 bash .../demo-row.sh      # ngắn/chậm hơn
#    bash .../demo-row.sh --no-follow               # không bám camera
```

Node `row_drive` dùng `/odom` để giữ tim luống (P control trên sai số ngang và
hướng) — không có nó, robot trôi dần trong lối đi 1.76 m rồi va gốc cây.
Đo thật: 21 m, lệch ngang 3.8 cm, lệch hướng 0.0025 rad.

Cần xem lại camera bất cứ lúc nào: `bash scripts/focus-robot.sh`.

### B3. Sửa URDF / world / launch (WSL hoặc Windows — cùng một file)

Sửa trực tiếp trong repo: `ros2_ws/src/claw_robot_description/...`
Đường dẫn mesh trong xacro đã dùng `package://claw_robot_description/meshes`
nên **không phụ thuộc vị trí ổ đĩa** — clone ở đâu cũng chạy.

### B4. Đưa lên GitHub

```powershell
.\scripts\sync.ps1 -Message "sim: thêm cảm biến IMU cho chassis"
```

Quy ước message gợi ý: `cad:` / `sim:` / `urdf:` / `docs:` / `chore:`.

---

## C. Tình huống thường gặp

| Tình huống | Cách xử lý |
|---|---|
| **Robot không hiện trong Gazebo** | Chạy `bash scripts/check-sim.sh` để biết chính xác vướng ở đâu. Nếu script báo **CÓ** `claw_robot` nhưng mắt không thấy: đó là **camera**, chạy `bash scripts/focus-robot.sh` (robot cao ~0.15 m nên camera ngang tầm mắt sẽ khiến nó nằm dưới mép khung hình). Nếu script báo **KHÔNG**: **(1)** bạn mở world bằng `gz sim <world>` — lệnh đó chỉ dựng cảnh, **không spawn robot**; **(2)** còn Gazebo cũ đang chạy nên cửa sổ bạn nhìn thuộc phiên cũ; **(3)** mới mở chưa đủ ~3 s; **(4)** chưa `source ~/claw_ws/install/setup.bash`. |
| Nhiều phiên Gazebo chồng nhau | `bash scripts/launch-wsl.sh` — script tự dọn `gz sim` / bridge / `robot_state_publisher` cũ trước khi launch. Kiểm tra bằng `pgrep -af "gz sim"`. |
| Sửa mesh xong, Gazebo vẫn hiện hình cũ | Tắt hẳn `gz sim` (Ctrl-C cả cửa sổ lẫn terminal), launch lại. `--symlink-install` đọc thẳng file trên đĩa nên không cần build lại. |
| `colcon build` báo không thấy package | Chưa chạy `setup-wsl-link.sh`, hoặc `~/claw_ws/src` rỗng. Kiểm tra `ls -l ~/claw_ws/src`. |
| `PackageNotFoundError: claw_robot_description` | Chưa `source install/setup.bash` trong **đúng** shell đang chạy `ros2 launch`. |
| Gazebo mở nhưng robot trắng / không có mesh | `GZ_SIM_RESOURCE_PATH` thiếu đường dẫn package, hoặc `.stl` bị LFS biến thành pointer. Kiểm tra `head -c 80 meshes/chassis.stl` (phải thấy `solid` hoặc `binary STL`, không phải chữ `version https://git-lfs`). |
| `git status` trong WSL thấy mọi file `modified` (mode) | `/mnt/d` không có `metadata` → WSL thấy `777`. Commit từ Windows, hoặc `git config core.fileMode false`. |
| Muốn khôi phục một phiên bản thiết kế cũ | `git log --oneline -- cad/vibecad` rồi `git show <sha>:cad/vibecad/archive/...` (file LFS cần `git lfs`). |
| Muốn huỷ symlink, quay về copy | `rm ~/claw_ws/src/claw_robot_description` rồi `cp -a <repo>/ros2_ws/src/claw_robot_description ~/claw_ws/src/`, hoặc khôi phục thư mục `.orig-<ts>`. |
| Cần reset môi trường build sạch | `rm -rf ~/claw_ws/{build,install,log}` rồi build lại (không ảnh hưởng repo). |
| Nhiều máy cùng sửa `.FCStd` | Không merge được. Quy ước một người giữ file; người kia lưu thành `claw_robot-<tên>.FCStd` rồi chọn bản. |

---

## D. Việc định kỳ

```bash
# Kích thước LFS đang chiếm
git lfs ls-files --size

# Dọn LFS không còn tham chiếu (chỉ khi repo đã phình)
git lfs prune
```

Nếu `.FCStd` bắt đầu chiếm chỗ đáng kể: gắn tag từng phiên bản thiết kế
(`git tag cad-v5`), xoá bớt `archive/` trên nhánh chính, giữ lại qua tag.
