# Kiến trúc đồng bộ dữ liệu — Robot-Frameworks

Tài liệu này ghi lại **hiện trạng đã đo**, các phương án đã cân nhắc, và lý do
chọn phương án đang dùng. Mục tiêu: một người phát triển, hai môi trường
(Windows + WSL), một repo GitHub.

---

## 1. Hiện trạng (đo ngày 2026-12-02)

| Hạng mục | Giá trị đo được |
|---|---|
| WSL distro | `Ubuntu-24.04`, WSL2, kernel 6.18, systemd bật |
| ROS 2 | **Jazzy** (`/opt/ros/jazzy`), chưa source sẵn trong `~/.bashrc` |
| Gazebo | `gz` (Harmonic) — `/usr/bin/gz` |
| Package ROS 2 | `~/claw_ws/src/claw_robot_description` — `ament_cmake`, 27 file |
| Kích thước source | 1.4 MB, trong đó `meshes/` 22 file STL (1.2 KB – 145 KB) |
| **Nội dung mesh** | **Placeholder**: header `MESH-MESH-…`, `chassis` = hộp 0.80 × 0.60 × 0.10 m. Chưa phải hình học từ VibeCAD ⇒ mắt xích `VibeCAD → Export STL` **chưa được nối** |
| Workspace colcon | `~/claw_ws` = 2.8 MB, `build/ install/ log/` chiếm 1.4 MB |
| Thiết kế VibeCAD | `D:\VibeCAD-workspace` — 5 `.FCStd` + 2 `.FCBak`, **≈ 17 MB** |
| Định dạng `.FCStd` | ZIP 3059 entry (`*.Shape.brp` BREP + `Document.xml`) → nhị phân, không diff được |
| Repo remote | `github.com/vpquang84/Robot-Frameworks` — **rỗng** (0 ref) |
| Tool Windows | git 2.52.0, **git-lfs 3.7.1**, Git Credential Manager (không có `gh`) |
| Tool WSL | git 2.43.0, **không có git-lfs**, không có SSH key, chưa set `user.name/email` |
| Mount `/mnt/d` | `9p` — **thiếu option `metadata`** ⇒ mọi file hiện `rwxrwxrwx` |

### Ràng buộc rút ra từ hiện trạng

1. **Build/mô phỏng phải chạy trên ext4 của WSL.** `colcon` + Gazebo đọc/ghi rất nhiều
   file nhỏ; chạy trực tiếp trên `/mnt/d` (9p) chậm và dễ lỗi quyền.
2. **VibeCAD chỉ chạy trên Windows** và chỉ ghi được ổ Windows một cách an toàn
   (FreeCAD tạo lock/temp khi Save; ghi qua UNC/9p có rủi ro hỏng document).
3. **`/mnt/d` không có `metadata`** ⇒ git chạy trong WSL sẽ thấy mọi file là `777`
   và sinh diff `mode change`. Vì vậy **commit từ Windows**, và đặt
   `core.fileMode=false` cho repo nếu buộc phải commit từ WSL.
4. **WSL không có git-lfs** ⇒ nếu LFS hoá cả mesh thì một lần `git checkout` trong WSL
   sẽ biến mesh thành file pointer → Gazebo không render. Đây là lý do tách chính sách
   LFS (xem §4).

---

## 2. Các phương án đã cân nhắc

### Phương án A — Repo đặt trên Windows (`D:\…`), WSL build out-of-tree ✅ **ĐÃ CHỌN**

Một checkout duy nhất tại `D:\DeepSeek-Harness\Robot-Frameworks`.
WSL truy cập qua `/mnt/d/...`, build/install/log đẩy về `~/claw_ws` (ext4).

- ✅ Một nguồn sự thật, không có bước "sync" nào giữa Windows và WSL.
- ✅ VibeCAD export thẳng vào `ros2_ws/src/.../meshes` (ghi file nhỏ, an toàn).
- ✅ Repo nằm đúng chỗ DSH session và VibeCAD đang làm việc.
- ✅ Commit/push từ Windows — nơi đã có GCM + git-lfs.
- ⚠️ Nguồn đọc trên 9p: chấp nhận được vì package thuần tài nguyên (không biên dịch C++),
  tổng chỉ 1.4 MB và VFS của WSL cache lại.
- ⚠️ `colcon build` mặc định trong `~/claw_ws` sẽ không thấy package ⇒ đã xử lý bằng
  symlink (xem §3), nên lệnh cũ vẫn chạy nguyên.

### Phương án B — Repo trong WSL (`~/Robot-Frameworks`), Windows là clone thứ hai

- ✅ Build/sim nhanh nhất, quyền file chuẩn.
- ❌ Hai working copy: mỗi lần Save VibeCAD → commit → push → pull mới thấy trong sim.
- ❌ Người dùng đang quen `nano` trong WSL; file lại nằm ở checkout Windows.
- ❌ Tăng gấp đôi bề mặt lỗi (quên pull, commit nhầm nhánh).

### Phương án C — Đồng bộ bằng công cụ file (Syncthing / rsync hai chiều / OneDrive)

- ❌ Hai chiều trên thư mục có `.git` ⇒ tranh chấp, hỏng index, conflict `.FCStd` không merge được.
- ❌ Không có lịch sử/rollback cho từng thay đổi.
- Loại bỏ — git đã là cơ chế đồng bộ; thêm một cơ chế thứ hai chỉ tạo race.

### Phương án D — Bind-mount `D:\…` vào WSL

- ❌ Cần `sudo mount --bind` lại sau mỗi lần khởi động WSL, hoặc sửa `/etc/wsl.conf`.
- Không giải quyết vấn đề gì thêm so với symlink, mà lại khó gỡ hơn. Loại bỏ.

---

## 3. Cơ chế "một nguồn sự thật" cho colcon

Vấn đề: `~/claw_ws/src/claw_robot_description` là một **bản copy** → sẽ lệch với repo.

Đã kiểm chứng bằng thực nghiệm:

```text
$ colcon list --base-paths /mnt/d/…/ros2_ws/src/claw_robot_description
claw_robot_description  …  (ros.ament_cmake)          # OK

$ ln -s /mnt/d/…/claw_robot_description /tmp/symws/src/claw_robot_description
$ cd /tmp/symws && colcon list
claw_robot_description  src/claw_robot_description  (ros.ament_cmake)   # OK — colcon theo symlink
```

⇒ Chỉ cần thay thư mục copy bằng **symlink** trỏ về repo:

```
~/claw_ws/src/claw_robot_description  →  /mnt/d/DeepSeek-Harness/Robot-Frameworks/ros2_ws/src/claw_robot_description
```

Khi đó **mọi lệnh cũ giữ nguyên hiệu lực**:

```bash
cd ~/claw_ws && colcon build --symlink-install && source install/setup.bash
ros2 launch claw_robot_description sim_garden.launch.py
```

…nhưng chỉ còn **một** bản source, nằm trong git.

Script `scripts/setup-wsl-link.sh` thực hiện việc này và **giữ bản backup**
(`claw_robot_description.orig-<timestamp>`) để rollback nếu cần.

### Vì sao `build/install/log` vẫn ở `~/claw_ws` (ext4)

- Tránh hoàn toàn 9p cho hàng nghìn file sinh ra mỗi lần build.
- Không lọt vào git (đã ignore).
- `--symlink-install` khiến `install/share/.../meshes` là symlink về `/mnt/d` ⇒ sửa mesh
  xong không phải build lại, Gazebo đọc bản mới ngay.

### Vì sao `GZ_SIM_RESOURCE_PATH` vẫn đúng

`launch/sim_garden.launch.py` đặt:

```python
pkg_share  = get_package_share_directory("claw_robot_description")
pkg_parent = os.path.dirname(pkg_share)          # …/install/claw_robot_description/share
```

Gazebo tìm `<resource_path>/claw_robot_description/meshes/...`; với `--symlink-install`
thì `pkg_parent` chứa đúng thư mục package. Đường dẫn `~/claw_ws/src` được thêm vào chỉ
là dư thừa, không gây hại. ⇒ **không cần sửa launch file.**

---

## 4. Chính sách LFS (có chủ đích, không đồng nhất)

| Loại | Chế độ | Lý do |
|---|---|---|
| `*.FCStd`, `*.FCBak`, `*.step`, `*.iges` | **Git LFS** | Nhị phân 3–4 MB/lần lưu, không diff được. 5 phiên bản ≈ 17 MB. Nếu nhét thẳng git thì mỗi lần Save là một blob vĩnh viễn. |
| `*.stl` (22 file, 1.4 MB) | **git thường** | Là tài nguyên mô phỏng cần có sẵn. Để git thường ⇒ máy ROS nào `git clone` là chạy được Gazebo, **không cần cài git-lfs**. WSL hiện chưa có git-lfs ⇒ tránh đúng cái bẫy file pointer. |
| `.sdf`, `.xacro`, `.urdf`, `.py`, `*.sh` | text, LF | Bắt buộc LF để ROS 2 và script không lỗi `\r`. |

Ngưỡng cần đổi: nếu `meshes/` vượt ~50 MB hoặc tần suất export tăng mạnh, chuyển `*.stl`
sang LFS bằng

```bash
git lfs track "*.stl"
git add .gitattributes
git add --renormalize .
```

(khi đó **phải** `sudo apt install git-lfs` trong WSL trước khi checkout).

---

## 5. Rủi ro đã biết & cách xử lý

| Rủi ro | Xử lý |
|---|---|
| Quên `source /opt/ros/jazzy/setup.bash` | Script `build-wsl.sh` / `launch-wsl.sh` tự source. |
| Sửa mesh nhưng Gazebo vẫn hiện hình cũ | Với `--symlink-install`, Gazebo đọc file thật; nếu vẫn cũ thì `gz sim` cũ còn chạy — tắt hẳn rồi launch lại. |
| Commit từ WSL làm bẩn index vì mode 777 | Commit từ Windows; nếu buộc dùng WSL: `git config core.fileMode false`. |
| `.FCStd` bị commit thành pointer vì máy khác thiếu lfs | `git lfs install` (một lần/máy). |
| Hai người sửa cùng `.FCStd` | Không merge được — quy ước: một người giữ file, còn lại tạo phiên bản mới rồi chọn. |
| Repo phình do LFS | `git lfs ls-files` để kiểm tra; archive phiên bản cũ thành tag thay vì giữ file. |

---

## 6. Việc còn có thể làm (chưa bắt buộc)

- [ ] **Nối mắt xích VibeCAD → STL** (quan trọng nhất): hiện 22 mesh là placeholder
      hộp/trụ. Quy trình đề xuất: trong VibeCAD, mỗi `Body` đặt tên trùng file mesh
      (`chassis`, `wheel_front_left`, …), rồi export riêng từng body ra STL với đơn vị
      mét và gốc toạ độ ở gốc mô hình; sau đó chạy `scripts\import-cad.ps1 -MeshesFrom`.
- [ ] Thêm `sudo apt install git-lfs` trong WSL để có thể commit từ hai phía.
- [ ] Thêm `options="metadata,umask=22,fmask=11"` vào `/etc/wsl.conf` (mount D:) để quyền file giống Linux.
- [ ] CI: `colcon build` + `check_urdf` + `xacro` lint trên GitHub Actions (`ubuntu-24.04`, ROS Jazzy).
- [ ] Version hoá world file theo mùa vụ / kích thước luống để tái lập thí nghiệm.
- [ ] `ros_gz_bridge` config tách riêng khi bắt đầu có topic điều khiển.
