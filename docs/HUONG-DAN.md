# Hướng dẫn toàn tập: từ thiết kế CAD đến mô phỏng robot

Tài liệu này dành cho **người chưa biết ROS 2 / Gazebo / CAD**, đi từ con số 0 tới
một robot chạy được trong mô phỏng. Mọi số liệu ở đây là **số thật của dự án này**
(đo trên máy đang dùng), không phải ví dụ chung.

Đọc xong bạn sẽ hiểu và làm được: cài môi trường → thiết kế trong VibeCAD →
xuất mesh → viết URDF → dựng world → nối ROS 2 với Gazebo → điều khiển robot
chạy và cắt cỏ → gỡ lỗi khi sai.

Môi trường chuẩn của dự án (dùng để đối chiếu khi tài liệu nói "máy này"):

| Thành phần | Phiên bản |
|---|---|
| Windows + WSL2 | Ubuntu 24.04.5 LTS, kernel WSL2 6.18 |
| ROS 2 | **Jazzy** (`/opt/ros/jazzy`) |
| Gazebo | **Harmonic**, `gz-sim` **8.15.0**, `gz-tools` 2.0.4 |
| sdformat | 14.9.0 |
| ros_gz | `ros-jazzy-ros-gz` 1.0.25 |
| Hiển thị | WSLg, `DISPLAY=:0` |

---

## 0. Bản đồ tổng quát — 8 phase

```
  ┌─ Phase 0: Cài môi trường ──────────────────────────────┐
  │  WSL2 + ROS 2 Jazzy + Gazebo Harmonic + git            │
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 1: Workspace + package ROS 2 ───────────────────┐
  │  ~/claw_ws/src/claw_robot_description                  │
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 2: THIẾT KẾ trong VibeCAD ──── (làm tay, có GUI) │
  │  dựng khung → đặt tên Body → export STL + mass properties│
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 3: URDF/xacro ──────────────────────────────────┐
  │  link + joint + inertial + visual/collision            │
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 4: World SDF + plugin Gazebo ───────────────────┐
  │  world, model, incude, plugin điều khiển               │
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 5: Nối ROS 2 ↔ Gazebo ──────────────────────────┐
  │  ros_gz_bridge: /cmd_vel, /odom, /joint_states…        │
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 6: Chạy + kiểm thử ─────────────────────────────┐
  └───────────────────────────┬────────────────────────────┘
                              ▼
  ┌─ Phase 7: Gỡ lỗi ──────────────────────────────────────┐
  │  ~20 triệu chứng thật gặp trong dự án này              │
  └────────────────────────────────────────────────────────┘
```

---

## 1. Kiến thức tối thiểu (đọc 5 phút)

| Thuật ngữ | Hiểu đơn giản |
|---|---|
| **ROS 2** | Hệ điều hành trung gian cho robot: các chương trình nhỏ (**node**) nói chuyện với nhau qua **topic** (kênh) |
| **node** | Một tiến trình, ví dụ `robot_state_publisher` (tính vị trí các khớp) |
| **topic** | Kênh có tên, ví dụ `/cmd_vel` gửi lệnh chạy, `/odom` báo vị trí |
| **message** | Cấu trúc dữ liệu trên topic, ví dụ `geometry_msgs/msg/Twist` |
| **launch file** | File Python khởi động nhiều node + Gazebo cùng lúc |
| **package** | Thư mục có `package.xml` — đơn vị phần mềm của ROS 2 |
| **colcon** | Công cụ build package (`colcon build`) |
| **URDF** | File XML mô tả robot: hình dạng, khối lượng, các khớp |
| **xacro** | "URDF có biến và macro" — viết gọn hơn, không lặp code |
| **SDF** | Định dạng của Gazebo — mô tả *thế giới* và *model* |
| **plugin** | Thư viện C++ cắm vào Gazebo để làm một việc, ví dụ `DiffDrive` biến `/cmd_vel` thành chuyển động bánh |
| **ros_gz_bridge** | Cầu nối topic ROS 2 ↔ topic Gazebo (hai bên đặt tên khác nhau) |
| **RViz2** | Xem robot 3D + TF, không mô phỏng vật lý |
| **Gazebo / gz-sim** | Mô phỏng vật lý + render cảnh |

> Điểm dễ nhầm nhất: **URDF chỉ mô tả hình học và khớp. URDF không có động cơ.**
> Không có plugin thì gửi `/cmd_vel` sẽ không làm gì cả — đây chính là lỗi đã gặp
> ở dự án này (xem Phase 4).

---

## 2. Phase 0 — Cài môi trường

### 2.1 WSL2 + Ubuntu 24.04

Mở PowerShell (quyền admin):

```powershell
wsl --install -d Ubuntu-24.04
wsl --set-default-version 2
wsl -d Ubuntu-24.04
```

Trong Ubuntu, cài công cụ cơ bản:

```bash
sudo apt update && sudo apt install -y build-essential git curl lsb-release
```

> **Bẫy đã gặp:** máy có thể tồn tại **nhiều distro WSL** (`Ubuntu` mặc định và
> `Ubuntu-24.04`). Nếu `Ubuntu` mặc định **không có** ROS 2 thì mọi lệnh trong
> tài liệu sẽ lỗi. Luôn kiểm tra `wsl -l -v` và chỉ định rõ `wsl -d Ubuntu-24.04`.

### 2.2 ROS 2 Jazzy

```bash
sudo add-apt-repository universe -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
     -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] \
http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" \
  | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
sudo apt update
sudo apt install -y ros-jazzy-desktop \
                    ros-jazzy-ros-gz \
                    ros-jazzy-xacro \
                    ros-jazzy-robot-state-publisher \
                    ros-jazzy-joint-state-publisher \
                    python3-colcon-common-extensions
```

`ros-jazzy-ros-gz` kéo theo **Gazebo Harmonic** (`gz-sim8`) — không cần cài Gazebo riêng.

Thêm vào `~/.bashrc`:

```bash
echo 'source /opt/ros/jazzy/setup.bash' >> ~/.bashrc
source ~/.bashrc
```

### 2.3 Git + LFS (để lưu bản thiết kế `.FCStd`)

```bash
sudo apt install -y git git-lfs
git lfs install
git config --global user.name "Tên bạn"
git config --global user.email "email@example.com"
```

> Trên máy này WSL **chưa có** `git-lfs`; việc commit được làm từ Windows (đã có
> Git Credential Manager + git-lfs). Xem `docs/ARCHITECTURE.md`.

### 2.4 Kiểm tra cài đặt (bắt buộc)

```bash
ls /opt/ros/                 # phải thấy: jazzy
gz sim --versions            # phải thấy: 8.15.0
gz sdf --versions            # phải thấy: 14.9.0
which ros2 xacro colcon check_urdf rviz2
echo $DISPLAY                # WSLg: :0
```

Nếu `gz sim --versions` lỗi → thiếu `ros-jazzy-ros-gz`. Nếu `rviz2` không có →
thiếu `ros-jazzy-desktop`.

Thử mở giao diện:

```bash
gz sim            # phải mở được cửa sổ Gazebo. Ctrl-C / đóng cửa sổ để thoát.
```

---

## 3. Phase 1 — Workspace và package

ROS 2 dùng khái niệm **workspace**: chỗ chứa nhiều package và kết quả build.

```
~/claw_ws/                    ← workspace (KHÔNG commit)
├── src/                      ← source code (commit)
│   └── claw_robot_description/
│       ├── package.xml
│       ├── CMakeLists.txt
│       ├── urdf/
│       ├── meshes/
│       ├── worlds/
│       └── launch/
├── build/                    ← sinh ra khi build (KHÔNG commit)
├── install/                  ← sinh ra khi build (KHÔNG commit)
└── log/                      ← sinh ra khi build (KHÔNG commit)
```

Tạo package:

```bash
mkdir -p ~/claw_ws/src && cd ~/claw_ws/src
ros2 pkg create --build-type ament_cmake claw_robot_description
```

`package.xml` — khai báo package phụ thuộc runtime:

```xml
<package format="3">
  <name>claw_robot_description</name>
  <version>0.1.0</version>
  <description>URDF, mesh, world, launch cho claw_robot</description>
  <maintainer email="you@example.com">You</maintainer>
  <license>Apache-2.0</license>
  <buildtool_depend>ament_cmake</buildtool_depend>
  <exec_depend>robot_state_publisher</exec_depend>
  <exec_depend>ros_gz_sim</exec_depend>
  <exec_depend>ros_gz_bridge</exec_depend>
  <exec_depend>xacro</exec_depend>
  <export><build_type>ament_cmake</build_type></export>
</package>
```

`CMakeLists.txt` — package **description** không biên dịch gì, chỉ cần chép thư mục:

```cmake
cmake_minimum_required(VERSION 3.8)
project(claw_robot_description)
find_package(ament_cmake REQUIRED)
install(DIRECTORY urdf meshes worlds launch
        DESTINATION share/${PROJECT_NAME})
ament_package()
```

Build và nạp môi trường (làm mỗi khi sửa file **không** phải Python/xacro? — xem ghi chú):

```bash
cd ~/claw_ws
colcon build --symlink-install
source install/setup.bash      # phải source trong ĐÚNG shell đang dùng
```

> **`--symlink-install` là gì?** Không copy file vào `install/`, mà tạo symlink về
> `src/`. Nhờ vậy sửa `.xacro`, `.py`, `.sdf` trong `src/` là có hiệu lực ngay,
> không phải build lại. Chỉ khi thêm/xoá **file mới** mới cần build lại.

---

## 4. Phase 2 — Thiết kế trong VibeCAD (làm tay)

Đây là **phase duy nhất phải làm trên GUI CAD**. Robot chỉ đẹp và đúng vật lý khi
mesh + khối lượng xuất đúng quy ước.

> Bộ công cụ đầy đủ cho phase này (macro xuất hàng loạt, kiểm tra mesh, cách map
> CSV sang URDF, prompt mẫu để nhờ AI): [VIBECAD-MESH.md](VIBECAD-MESH.md).
### 4.1 Quy ước bắt buộc

| Quy ước | Giá trị | Vì sao |
|---|---|---|
| Đơn vị | **mét** | URDF/Gazebo dùng mét. Xuất mm sẽ ra robot khổng lồ |
| Hệ trục | **+X tiến, +Y trái, +Z lên** | URDF và plugin giả định vậy |
| Gốc toạ độ mỗi part | **gốc mô hình**, không phải tâm hình học | Toạ độ `<origin>` trong URDF tính theo gốc này |
| Scale | **không normalize** | `import-cad.ps1` sẽ so tên, không sửa số |
| Mỗi chi tiết | **một Body → một file `.stl`** | URDF tham chiếu từng file |

### 4.2 Đặt tên Body = tên file mesh

Tên phải khớp chính xác danh sách trong `urdf/claw_robot.urdf.xacro`:

```
chassis  slider_rail  track_left  track_right
sprocket_left/right  idler_left/right
wheel_front_left  wheel_mid_left  wheel_rear_left  (+ right)
carriage  blade
trimmer_arm_left/right  trimmer_rotor_left/right  trimmer_static_left/right
```

### 4.3 Xuất STL

1. Chọn từng `Body` → **File ▸ Export** → chọn `STL` → đặt tên đúng như trên.
2. Xuất vào **một thư mục riêng**, ví dụ `D:\VibeCAD-workspace\export`.
3. **Tắt** tuỳ chọn normalize/scale nếu có.

Kiểm tra nhanh một file vừa xuất (cùng thư mục `meshes/`):

```bash
head -c 80 chassis.stl | od -c | head -2   # file nhị phân STL: byte 80-83 là số tam giác
```

### 4.4 Lấy thông số để điền vào URDF

Với **từng Body**, ghi lại 4 nhóm số (VibeCAD/FreeCAD có **Mass properties**):

| Số liệu | Dùng cho |
|---|---|
| Khối lượng (kg) | `<mass value="..."/>` |
| Tâm khối (COM) trong hệ mô hình | `<origin>` của `<inertial>` |
| Tensor quán tính `Ixx, Iyy, Izz` | `<inertia>` |
| Vị trí part trong hệ mô hình | `vox/voy/voz` và `<origin>` của joint |

Ví dụ thật trong dự án — chassis nặng **15.39 kg**:

```xml
<inertial>
  <origin xyz="0.005172 0.000000 0.054436"/>   <!-- COM -->
  <mass value="15.393716"/>
  <inertia ixx="0.474640" ixy="0" ixz="0" iyy="0.833826" iyz="0" izz="1.282810"/>
</inertial>
```

### 4.5 Ranh giới: cái gì **phải** làm trong CAD, cái gì **không thể**

| Việc | Ở CAD? | Ghi chú |
|---|---|---|
| Hình học từng chi tiết | ✅ | Chỉ CAD biết |
| Khối lượng / COM / quán tính | ✅ | Xuất từ Mass properties |
| Vị trí tương đối giữa các chi tiết | ✅ | Để điền `origin` của joint |
| Bố trí 3 module cắt, chiều cao cắt, tầm với gốc cây | ✅ | Quyết định khả năng làm việc |
| Lưu `.FCStd` gốc | ✅ | Bản thiết kế nguồn |
| Khai báo khớp, trục quay, giới hạn | ❌ | `urdf/*.xacro` |
| Plugin điều khiển (DiffDrive…) | ❌ | `urdf/*.xacro` |
| World, cây cối, luống | ❌ | `worlds/*.sdf` |
| Bridge topic, launch | ❌ | `launch/*.py` |
| Node điều khiển cắt cỏ | ❌ | package ROS 2 (Python) |

> **Mẹo giảm việc tay:** VibeCAD (FreeCAD-based) có Python console → viết macro
> duyệt các `Body`, export STL theo tên + xuất CSV mass properties. Sau đó chỉ
> cần đối chiếu CSV với các dòng `<xacro:part …>`.

Đưa file vào repo (từ Windows):

```powershell
.\scripts\import-cad.ps1 -MeshesFrom "D:\VibeCAD-workspace\export"
```

Script sẽ archive `.FCStd` cũ, chép mesh vào `ros2_ws/src/claw_robot_description/meshes/`,
và **cảnh báo nếu có STL không được URDF dùng** (dấu hiệu đặt sai tên).

---

## 5. Phase 3 — URDF / xacro

### 5.1 Cấu trúc: link và joint

Robot là một cây:

```
base_footprint          ← gốc, "điểm chạm đất" trong mặt phẳng
└── chassis             ← joint FIXED (không chuyển động)
    ├── wheel_front_left    ← joint CONTINUOUS (quay liên tục)
    ├── carriage            ← joint PRISMATIC (trượt ±0.11 m theo Y)
    │   └── blade           ← joint CONTINUOUS (quay quanh Z)
    └── trimmer_arm_left    ← joint REVOLUTE (góc giới hạn)
        └── trimmer_rotor_left ← joint CONTINUOUS
```

Bốn loại joint cần biết:

| Loại | Ý nghĩa | Dùng cho |
|---|---|---|
| `fixed` | gắn cứng | khung, cảm biến |
| `continuous` | quay không giới hạn | bánh, lưỡi, rotor |
| `revolute` | quay có giới hạn góc | tay cắt |
| `prismatic` | trượt thẳng có giới hạn | bàn trượt module cắt |

Mỗi `<link>` cần 3 phần: `<inertial>` (vật lý), `<visual>` (hình), `<collision>` (va chạm).

### 5.2 Vì sao tách `visual` và `collision`

Hai thứ này **không nhất thiết trùng nhau**. Trong dự án này:

| Part | visual | collision | Lý do |
|---|---|---|---|
| Bánh xe | mesh | mesh | Bánh là nơi tiếp xúc thật |
| Xích (`track_left/right`) | mesh | **không** | Xích thấp hơn bánh **18 mm** → nếu có collision robot đứng trên xích, bánh quay trong không |
| Cụm cắt, lưỡi, rotor | mesh | **không** | Đáy cụm cắt thấp hơn đáy bánh → nếu có collision robot bị kéo lê |
| Chassis | mesh | mesh, **nâng 30 mm** | Mesh placeholder có đáy trùng mặt đất; nâng lên tạo khoảng sáng gầm |

Đây là cách xử lý **placeholder geometry**. Khi có mesh thật từ VibeCAD (đúng thiết kế),
bỏ các ngoại lệ này.

### 5.3 xacro: macro để không lặp

```xml
<xacro:macro name="part" params="name file vox voy voz imx imy imz mass ixx iyy izz mat">
  <link name="${name}">
    <inertial>
      <origin xyz="${imx} ${imy} ${imz}"/>
      <mass value="${mass}"/>
      <inertia ixx="${ixx}" ixy="0" ixz="0" iyy="${iyy}" iyz="0" izz="${izz}"/>
    </inertial>
    <visual>
      <origin xyz="${vox} ${voy} ${voz}"/>
      <geometry><mesh filename="package://claw_robot_description/meshes/${file}"/></geometry>
    </visual>
  </link>
</xacro:macro>

<xacro:part name="chassis" file="chassis.stl" vox="0" voy="0" voz="0"
            imx="0.005172" imy="0" imz="0.054436"
            mass="15.393716" ixx="0.474640" iyy="0.833826" izz="1.282810" mat="steel"/>
```

Dùng `package://claw_robot_description/meshes/...` (không dùng đường dẫn tuyệt đối)
để project clone ở đâu cũng chạy.

### 5.4 Kiểm tra URDF

```bash
xacro ~/claw_ws/src/claw_robot_description/urdf/claw_robot.urdf.xacro > /tmp/robot.urdf
check_urdf /tmp/robot.urdf
```

Kết quả đúng phải giống:

```
robot name is: claw_robot
---------- Successfully Parsed XML ---------------
root Link: base_footprint has 1 child(ren)
    child(1):  chassis
```

Sai vài lỗi điển hình:

| Lỗi | Nguyên nhân |
|---|---|
| `Could not find mesh` | sai tên file / chưa export |
| `link X has no inertia` | thiếu `<inertial>` |
| `joint X has no parent` | sai tên link trong macro |

---

## 6. Phase 4 — World và plugin Gazebo

### 6.1 World SDF

`worlds/orchard_beds.sdf` mô tả cảnh: ánh sáng, nền, các model. Model nên để
**mỗi model một thư mục** trong `worlds/models/` rồi `<include>` vào world:

```xml
<include>
  <uri>model://orchard_tree</uri>
  <name>orchard_tree_r0_c3</name>        <!-- BẮT BUỘC duy nhất -->
  <pose>-13.2 -7.5 0 0 0 0</pose>
</include>
```

> **Bẫy nặng nhất:** hai `<include>` **cùng `<name>`** làm Gazebo báo
> `model with name[...] already exists` và **world không nạp**.
> Luôn đặt tên riêng cho từng instance.

### 6.2 Gazebo tìm model ở đâu

`model://orchard_tree` được tìm trong `GZ_SIM_RESOURCE_PATH`. Phải trỏ tới thư mục
**chứa** các thư mục model:

```python
models_dir = os.path.join(pkg_share, "worlds", "models")
SetEnvironmentVariable("GZ_SIM_RESOURCE_PATH",
    value=f"{models_dir}:{src_parent}:{pkg_parent}:{os.environ.get('GZ_SIM_RESOURCE_PATH','')}")
```

### 6.3 Spawn robot vào world

```python
Node(package="ros_gz_sim", executable="create", arguments=[
    "--world", "garden_beds_world",   # ghim đúng world
    "-name", "claw_robot", "-topic", "robot_description",
    "-x", "0.0", "-y", "0.0", "-z", "0.05",
])
```

`-topic robot_description` nghĩa là lấy URDF từ topic `/robot_description`
(do `robot_state_publisher` phát ra), chuyển URDF → SDF rồi tạo entity.

### 6.4 Plugin: biến URDF "tĩnh" thành robot chuyển động

Đặt trong một khối `<gazebo>` (không có `reference`) ở cuối xacro:

```xml
<gazebo>
  <plugin filename="gz-sim-diff-drive-system" name="gz::sim::systems::DiffDrive">
    <left_joint>wheel_front_left_spin</left_joint>
    <left_joint>wheel_mid_left_spin</left_joint>
    <left_joint>wheel_rear_left_spin</left_joint>
    <right_joint>wheel_front_right_spin</right_joint>
    <right_joint>wheel_mid_right_spin</right_joint>
    <right_joint>wheel_rear_right_spin</right_joint>
    <wheel_separation>0.670</wheel_separation>   <!-- = 2 × 0.335 -->
    <wheel_radius>0.075</wheel_radius>           <!-- đo từ mesh -->
    <max_wheel_torque>25</max_wheel_torque>
    <max_wheel_acceleration>3.0</max_wheel_acceleration>
    <topic>cmd_vel</topic>
    <odom_topic>odom</odom_topic>
    <tf_topic>tf</tf_topic>
    <frame_id>odom</frame_id>
    <child_frame_id>base_footprint</child_frame_id>
    <odom_publish_frequency>30</odom_publish_frequency>
  </plugin>
</gazebo>
```

> **`name` phải là TÊN CLASS THẬT**, không phải tên tự đặt. Ví dụ chính thức của
> Gazebo có 27 plugin cùng `name="gz::sim::systems::JointPositionController"` trong
> một file — trùng `name` là bình thường, sai `name` là chết.

Các plugin dự án này dùng:

| Plugin `filename` | `name` (class) | Nhiệm vụ | Topic vào |
|---|---|---|---|
| `gz-sim-diff-drive-system` | `gz::sim::systems::DiffDrive` | 6 bánh chạy vi sai | `/cmd_vel` |
| `gz-sim-joint-state-publisher-system` | `gz::sim::systems::JointStatePublisher` | phát góc khớp | → `/joint_states` |
| `gz-sim-joint-position-controller-system` | `gz::sim::systems::JointPositionController` | điều khiển **vị trí** | `/carriage_slide/cmd_pos`, `/trimmer_arm_left/cmd_pos`, `/trimmer_arm_right/cmd_pos` |
| `gz-sim-joint-controller-system` | `gz::sim::systems::JointController` | vị trí **hoặc vận tốc** | `/blade_spin/cmd_vel`, `/trimmer_rotor_left/cmd_vel`, `/trimmer_rotor_right/cmd_vel` |

Plugin chạy **vận tốc** phải thêm `<use_velocity_commands>true</use_velocity_commands>`:

```xml
<plugin filename="gz-sim-joint-controller-system" name="gz::sim::systems::JointController">
  <joint_name>blade_spin</joint_name>
  <topic>blade_spin/cmd_vel</topic>
  <use_velocity_commands>true</use_velocity_commands>
</plugin>
```

### 6.5 Tham số lấy từ đâu

| Tham số | Cách đo |
|---|---|
| `wheel_radius` | Đọc khoảng Z của mesh bánh: `z[0.000, 0.150]` → **r = 0.075** |
| `wheel_separation` | Khoảng cách tâm bánh trái–phải: y = ±0.335 → **0.670** |
| `max_wheel_torque` | Đủ lớn để không trượt, đủ nhỏ để không giật: 25 |
| Giới hạn khớp | Lấy từ URDF (`<limit lower upper>`) |

---

## 7. Phase 5 — Nối ROS 2 với Gazebo

Hai bên đặt tên/kiểu dữ liệu khác nhau. `parameter_bridge` ánh xạ:

```python
Node(package="ros_gz_bridge", executable="parameter_bridge", arguments=[
  "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
  "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
  "/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V",
  "/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model",
  "/blade_spin/cmd_vel@std_msgs/msg/Float64@gz.msgs.Double",
])
```

Cú pháp: `/<topic>@<kiểu ROS>@<kiểu Gazebo>`. Dấu `@` ngăn cách 3 phần.

Bảng topic của dự án:

| Topic | Chiều | Kiểu | Ý nghĩa |
|---|---|---|---|
| `/cmd_vel` | ROS → GZ | `Twist` | lệnh chạy (v, ω) |
| `/odom` | GZ → ROS | `Odometry` | quãng đường theo bánh |
| `/tf` | GZ → ROS | `TFMessage` | `odom → base_footprint` |
| `/joint_states` | GZ → ROS | `JointState` | góc khớp (cho RViz) |
| `/carriage_slide/cmd_pos` | ROS → GZ | `Float64` | vị trí bàn trượt (m) |
| `/trimmer_arm_left/cmd_pos` | ROS → GZ | `Float64` | góc tay trái (rad) |
| `/trimmer_arm_right/cmd_pos` | ROS → GZ | `Float64` | góc tay phải (rad) |
| `/blade_spin/cmd_vel` | ROS → GZ | `Float64` | tốc độ lưỡi (rad/s) |
| `/trimmer_rotor_left/cmd_vel` | ROS → GZ | `Float64` | tốc độ rotor trái |
| `/trimmer_rotor_right/cmd_vel` | ROS → GZ | `Float64` | tốc độ rotor phải |

---

## 8. Phase 6 — Chạy và kiểm thử

### 8.1 Chạy

```bash
cd ~/claw_ws
colcon build --symlink-install
source /opt/ros/jazzy/setup.bash && source install/setup.bash
ros2 launch claw_robot_description sim_garden.launch.py
```

Hoặc một lệnh (tự build + tự dọn phiên cũ):

```bash
bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh
```

### 8.2 Kiểm thử theo thứ tự

```bash
# 1. Gazebo có chạy và robot có trong world?
bash scripts/check-sim.sh

# 2. Robot ở đâu?
gz model -m claw_robot -p

# 3. Có topic điều khiển chưa?
gz topic -l | grep cmd_vel

# 4. Cho robot chạy
ros2 topic pub -r 20 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"
# (Ctrl-C để dừng, hoặc gửi một lần giá trị 0)

# 5. Đọc odom
ros2 topic echo /odom --once --field pose.pose.position

# 6. Xem khớp
ros2 topic echo /joint_states --once

# 7. Cho module cắt hoạt động
ros2 topic pub -1 /carriage_slide/cmd_pos std_msgs/msg/Float64 "{data: 0.10}"
ros2 topic pub -1 /trimmer_arm_left/cmd_pos std_msgs/msg/Float64 "{data: 0.30}"
ros2 topic pub -1 /blade_spin/cmd_vel std_msgs/msg/Float64 "{data: 10.0}"
```

### 8.3 **Đo theo sim time, không phải giờ thực** (bài học đắt)

Trên WSLg, mô phỏng chạy **chậm hơn thời gian thực**. Máy này đo được
`real_time_factor ≈ 0.12 – 0.30`. Nghĩa là 5 giây thực **chỉ bằng ~0.6 giây mô phỏng**.

Đo sai cách (sẽ tưởng robot chạy chậm 3 lần):

```bash
# SAI: dùng sleep thực
ros2 topic pub -r 20 /cmd_vel ... & sleep 5   # không phải 5 s mô phỏng!
```

Đo đúng — lấy `/clock` trước và sau:

```bash
gz topic -e -t /clock -n 1
# sim { sec: 10 nsec: 873000000 }     ← mốc 1
# ... chạy robot ...
gz topic -e -t /clock -n 1
# sim { sec: 14 nsec: 410000000 }     ← mốc 2 → dt = 3.54 s mô phỏng
```

Kết quả kiểm chứng thật của dự án (đo theo sim time):

| Phép đo | Lệnh | Kết quả | Kết luận |
|---|---|---|---|
| Vận tốc thẳng | `0.2 m/s` | **0.1995 m/s** | sai số 0.2% — đạt |
| Bàn trượt | `+0.10 m` | **+0.1002 m** | đạt |
| Tay cắt trái | `+0.30 rad` | **+0.3003 rad** | đạt |
| Lưỡi / rotor | `10 / 20 rad/s` | quay đúng | đạt |
| Quay tại chỗ | `1.0 rad/s` | 0.32–0.62 rad/s | **chậm hơn** — xem dưới |

RTF thấp vì WSLg render bằng CPU. Muốn nhanh hơn: chạy server không GUI để test logic.

### 8.5 Cho robot chạy hết một luống (demo có camera bám)

Chỉ gửi `/cmd_vel` bằng tay thì robot sẽ trôi dần trong lối đi rộng 1.76 m rồi va
vào gốc cây, vì không có gì giữ nó ở tim luống. Package có node **`row_drive`**
điều khiển bám luống bằng chính `/odom`:

```bash
# 1. Cho robot đứng ở ĐẦU luống (x = -11) để có cả hàng cây phía trước
bash scripts/launch-wsl.sh spawn_x:=-11.0

# 2. Chạy hết luống, camera bám theo robot
bash scripts/demo-row.sh
#    SPEED=0.4 DISTANCE=8 bash scripts/demo-row.sh     # ngắn hơn / chậm hơn
```

Node làm gì (`ros2_ws/src/claw_robot_description/scripts/row_drive.py`):

```
odom →  sai số ngang  err_y   = y - target_y
        sai số hướng  err_yaw = yaw - yaw_ban_đầu
        omega = -k_yaw·err_yaw - k_y*err_y        (điều khiển P)
        v     = speed, giảm dần khi còn < slow_zone mét
        dừng khi đã đi đủ `distance`
```

Tham số: `speed` (m/s), `distance` (m), `target_y` (m), `k_y`, `k_yaw`,
`max_omega`, `slow_zone`, `timeout`.

Kết quả đo thật (từ x = −11.0, quãng 21 m, tốc độ 0.8 m/s):

| Chỉ số | Giá trị |
|---|---|
| Quãng đường | **21.00 m** (−8.04 → +12.92, cả hàng cây) |
| Lệch ngang sau 21 m | **3.8 cm** |
| Lệch hướng sau 21 m | **0.0025 rad** |
| Thời gian | ~90 s thực (RTF ≈ 0.29) |

Camera bám dùng service của Gazebo (không cần node ROS):

```bash
gz service --service /gui/follow --reqtype gz.msgs.StringMsg \
  --reptype gz.msgs.Boolean --req 'data: "claw_robot"'
gz service --service /gui/follow/offset --reqtype gz.msgs.Vector3d \
  --reptype gz.msgs.Boolean --req 'x: -3.5, y: 0.0, z: 1.4'
```

![Robot chạy giữa luống, camera bám theo](images/robot_row_run.png)

### 8.6 Mission nhiều luống — trạng thái và giới hạn

```bash
bash scripts/demo-multirow.sh        # 2 luống y=0 và y=+4
```

Mỗi luống: **bật module cắt → chạy hết luống → tắt + nâng tay → chuyển luống → lặp lại**.

Trạng thái đã kiểm chứng:

| Việc | Kết quả |
|---|---|
| Bật/tắt module cắt theo từng công đoạn | ✅ đúng (log `module cắt: BẬT/TẮT`) |
| Chạy hết một luống 21 m | ✅ |
| Chuyển sang luống kế (cấu hình ngắn 2×5 m) | ✅ kết thúc y=3.82 (tim 4.0), hướng đúng, không va chạm |
| Chuyển luống ở cữ đầy 2×21 m | ✅ (sau khi sửa lỗi dấu) — xem số đo dưới |

**Số đo lần chạy đúng (2 luống × 21 m, 52 m tổng):**

| Công đoạn | Kết quả |
|---|---|
| Luống 1 (−11 → +9.9) | y = **0.00 m** suốt 21 m |
| Chuyển luống (goto) | có vọt ngang tạm thời tới 1.8 m rồi tự về |
| Căn tim luống | y = 3.95 m |
| Luống 2 (+9.4 → −11.3) | y = **4.00 m** suốt 21 m, hướng π |
| Tổng | 51.9 m, kết thúc bình thường |

**Lỗi dấu đã sửa (nguyên nhân luống 2 luôn trôi):** bộ điều khiển hiệu chỉnh
ngang theo *pháp tuyến thân robot* `(-sin, cos)`. Với luống chạy +X thì đúng,
nhưng với luống chạy −X thì **ngược dấu** — robot tự đẩy ra xa tim luống cho tới
khi chạm hàng cây. Sửa thành hiệu chỉnh theo **trục Y của thế giới**:

```python
lat = clamp(-1.6 * err_y, -0.5, 0.5)          # giới hạn góc bám ~27°
desired = atan2(ty + lat, tx)                 # ty, tx từ hướng chạy
```

**Cơ chế theo dõi, không chờ timeout:**

```bash
# theo dõi trực tiếp: công đoạn, vị trí, quãng đường, tốc độ; tự báo KẸT
LOG=/tmp/mission.log bash scripts/monitor-run.sh
```

- `monitor-run.sh` in bảng mỗi 2 s, cảnh báo khi lệch tim luống > 0.9 m, và báo
  **KẸT** kèm toạ độ khi vị trí đứng yên quá ngưỡng (mặc định 10 s).
- Bản thân node cũng tự phát hiện kẹt: `stall_timeout` (mặc định 15 s) —
  đang ra lệnh chạy mà không nhích 6 cm thì **tự kết thúc với mã 2** và ghi rõ
  toạ độ + công đoạn, thay vì treo tới hết `timeout` 30 phút.
**Giới hạn (đo được, không phải đoán):**

Robot 6 bánh kiểu skid-steer phải **trượt ngang** khi quay. Đo trên máy này:

| Phép thử | Kết quả |
|---|---|
| Quay tại chỗ, so odom với góc thật | odom báo **quá 27%** |
| Thân robot trôi ngang mỗi cú quay tại chỗ | **0.2 – 1.0 m** |
| Vòng cung hở (U-turn) bán kính 2 m | bán kính thực sai → trôi tới **3 m** |

Lối đi thông thuỷ 2.76 m, robot rộng 0.85 m ⇒ lề an toàn ±0.95 m. Sai số 1 m là
đủ để chạm mô đất ở hàng cây kế bên, và khi đã chạm thì bánh quay mà thân không
tiến — mission đứng im.

**Đã áp dụng để giảm (và vẫn giữ trong code):**

- Điều khiển bằng **ground truth** đọc từ Gazebo (không dùng `/odom`) — nếu dùng
  odom thì sai số tích luỹ còn tệ hơn nhiều.
- Chuyển luống bằng **pure pursuit** tới một điểm đích thật, không quay theo góc.
- Can lại tim luống bằng **quay vừa lăn vừa xoay** (0.10 m/s) thay vì xoay tại chỗ.

**Hướng khắc phục triệt để (chọn 1):**

1. **Dùng vật lý xích thật**: plugin `TrackedVehicle` + `gz-sim-track-controller-system`
   (đã có sẵn trong bản cài). Xe xích quay bằng chênh tốc độ hai dải xích, không
   cần trượt ngang như 6 bánh rời.
2. **Thêm cảm biến bám luống** (camera/LiDAR/cảm biến mép cỏ) để hiệu chỉnh vị trí
   tương đối với hàng cây, thay vì tin hoàn toàn vào quỹ đạo.
3. **Chấp nhận demo ngắn**: dùng `ROW_LENGTH` vài mét như bảng trên — đủ để quan
   sát toàn bộ chu trình cắt → quay → luống kế.

Với mục tiêu "quay video minh hoạ", cách 3 dùng ngay được; cách 1–2 là việc của
bước phát triển tiếp theo.

### 8.7 Test từng cơ cấu chấp hành (`simulation`)

Sau khi mission chạy được, dùng bộ test riêng để kiểm **từng cơ cấu** và đọc số
đo thay vì "nhìn bằng mắt":

```bash
bash scripts/restart-sim.sh -11          # khởi động + kiểm tra sẵn sàng thật
ros2 run claw_robot_description simulation
```

Sáu bài test chạy tuần tự, mỗi bài tự kết luận **ĐẠT/TRƯỢT**:

| # | Bài test | Lệnh gửi | Đo bằng |
|---|---|---|---|
| 1 | Chạy thẳng trên luống | `/cmd_vel` (v=0.30) | quãng đường, trượt ngang, lệch hướng, **rung khi đứng yên** |
| 2 | Rẽ tại chỗ | `/cmd_vel` (ω=0.50) | góc quay thực, độ trôi vị trí |
| 3 | Trượt thanh cắt | `/carriage_slide/cmd_pos` | góc/độ dịch thực của khớp |
| 4 | Quay lưỡi cắt | `/blade_spin/cmd_vel` | vận tốc khớp, có dừng hẳn không |
| 5 | Mở/gập tay cắt | `/trimmer_arm_left|right/cmd_pos` | góc hai tay, có về 0 không |
| 6 | Quay 2 rotor | `/trimmer_rotor_left|right/cmd_vel` | vận tốc hai rotor |

Kết quả đo trên máy này (sau khi tinh chỉnh — xem [TUNING.md](TUNING.md)):

```
[ĐẠT] chạy thẳng     quãng 1.500 m (kỳ vọng 1.500), trượt ngang 0.000 m,
                     lệch hướng 0.000 rad, sai số 0.0%, rung khi đứng yên 0.00 mm
[ĐẠT] rẽ 90°         quay 1.600 rad (kỳ vọng 1.571), trôi vị trí 0.000 m
[ĐẠT] carriage_slide +0.10→+0.099, -0.10→-0.100, về 0→-0.001 (dung sai 0.02 m)
[ĐẠT] blade_spin     tốc độ 40.0 rad/s (lệnh 40), sau khi dừng 0.0 rad/s
[ĐẠT] trimmer_arm    trái +0.600/+0.001, phải -0.601/-0.001 rad
[ĐẠT] trimmer_rotor  trái +60.0 → 0.0, phải -60.0 → 0.0 rad/s
```

> Lưu ý về giới hạn khớp: từng thấy lưỡi (40→30) và rotor (60→30) **không phải lỗi động
> cơ** mà là `<limit velocity="30">` của khớp. Muốn nhanh hơn thì nâng giới hạn
> khớp — đã nâng lên 120 rad/s cho lưỡi và rotor.

Bộ test dùng `use_sim_time` và `/clock`, nên "5 giây" là **5 giây mô phỏng**;
trên máy RTF ~0.2 việc này mất ~25 giây thực nhưng phép đo vẫn đúng.

### 8.4 Hạn chế đã biết

- **Quay tại chỗ chậm hơn lệnh 40–70%.** Robot có 6 bánh cố định, muốn quay phải
  trượt ngang → ma sát cản. Muốn đúng vật lý xích thực phải dùng
  `TrackedVehicle` + `gz-sim-track-controller-system` (đã có sẵn trong bản cài).
- **Mesh đang là placeholder** (hộp/trụ), chưa phải hình học VibeCAD.
- **Không dùng được PBR texture** trên WSLg (xem `docs/WORLD.md` mục 7).

---

## 9. Phase 7 — Gỡ lỗi: triệu chứng → nguyên nhân

Đây là các lỗi **thật đã gặp** trong dự án, theo thứ tự hay gặp.

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| `/cmd_vel` gửi mà robot không nhúc nhích | URDF **thiếu plugin** DiffDrive | Thêm `<plugin filename="gz-sim-diff-drive-system">` |
| Gửi lệnh chạy, odom tăng nhưng thân robot đứng yên | **Bánh trượt / không chạm đất** — part khác thấp hơn bánh | Đo đáy từng mesh, bỏ collision của part thấp hơn hoặc nâng collision liên quan |
| Robot không hiện trong Gazebo | (1) chạy `gz sim <world>` trực tiếp; (2) còn Gazebo cũ; (3) chưa đủ ~3 s; (4) chưa source install | `bash scripts/check-sim.sh` |
| **Log báo `Entity creation successful` mà không thấy robot** | **Camera**: Gazebo lưu camera lần trước vào `~/.gz/sim/8/gui.config`. Robot chỉ cao ~0.15 m, nếu camera ngang tầm mắt và không nghiêng thì robot nằm **dưới mép khung hình** (góc nhìn dọc chỉ ±17°). Also: nhiều phiên Gazebo chồng nhau — cửa sổ bạn nhìn thuộc phiên cũ (Entity Tree không có `claw_robot`) | `bash scripts/focus-robot.sh`. Trong Entity Tree, `claw_robot` ở **cuối** danh sách (tạo sau cùng) — cuộn xuống hoặc gõ vào ô lọc |
| Robot có trong `gz model --list` nhưng Entity Tree không thấy | Tree xếp theo **thứ tự tạo**; `claw_robot` được tạo sau cùng nên nằm ở **cuối** danh sách | Cuộn xuống dưới, hoặc gõ tên vào ô lọc |
| Robot spawn vào "world khác" | Nhiều `gz sim` server chạy chồng | `launch-wsl.sh` tự dọn; hoặc `pkill -f "gz sim"` |
| `Failed to load system plugin … could not find shared library` | Sai `filename` | So với `ls /opt/ros/jazzy/opt/gz_sim_vendor/lib/gz-sim-8/plugins/` |
| `Failed to load system plugin … library does not contain requested plugin` | Sai `name` (tên class) | Dùng đúng tên class, ví dụ `gz::sim::systems::DiffDrive` |
| `model with name[...] already exists` → world không nạp | Hai `<include>` trùng `<name>` | Đặt tên duy nhất cho mọi include |
| Gazebo báo `Unable to find uri[model://...]` | `GZ_SIM_RESOURCE_PATH` thiếu thư mục chứa model | Thêm `<pkg_share>/worlds/models` |
| Nền trời **đen** | Có `<atmosphere>` | Bỏ `<atmosphere>`, dùng `<scene><background>` |
| Material PBR render **đen** | GL stack WSLg không sample được PBR texture | Dùng material cổ điển (`ambient`/`diffuse`) |
| `<scale>` trong `<include>` bị bỏ qua | Không có trong spec SDF | Đưa kích thước vào model, không scale khi include |
| `<transparency>` không có tác dụng | Đặt sai vị trí (trong `<material>`) | Đặt là con của `<visual>` |
| SDF báo lỗi XML ở chỗ vô lý | Chú thích chứa `--` (vd `--full`) | `--` không hợp lệ trong XML comment |
| Mesh biến thành file text `version https://git-lfs…` | Máy chưa cài `git-lfs` | `git lfs install && git lfs pull` |
| PowerShell báo lỗi cú pháp ở dòng có tiếng Việt | PS 5.1 đọc file UTF-8 không BOM thành ANSI | Lưu `.ps1` dưới dạng **UTF-8 có BOM** |
| `sync.ps1` báo lỗi dù push thành công | PS 5.1 coi stderr của git là lỗi | Bọc lệnh git bằng helper (đã sửa trong repo) |
| Camera mặc định nhìn lung tung | Camera mặc định của Gazebo | `bash scripts/look-at.sh claw_robot` (tính quaternion thật) |
| **Robot có trong `gz model --list` nhưng KHÔNG hiện trên màn hình** | Tạo robot bằng service `create` **sau khi** `gz sim` đã chạy → thua race với lúc GUI dựng scene. Robot có trong physics nhưng không vào scene của GUI. | Ghép robot vào **chính file world** trước khi chạy (`scripts/compose_world.py`) — đã làm trong launch. Kiểm chứng: cùng file SDF đó, xóa rồi tạo lại SAU khi GUI chạy thì hiện ngay. |
| Camera đặt đúng toạ độ nhưng vẫn không thấy vật | Đặt vị trí mà **quên yaw** → trục nhìn lệch hẳn sang bên | `bash scripts/look-at.sh <entity>` — tính `q = Rz(yaw)·Ry(pitch)` để trục +X hướng đúng đích |
| `/clock` không có dữ liệu, timer ROS đứng, `/cmd_vel` không phát | Gazebo Harmonic phát giờ ở `/world/<tên>/clock`, **không** phát `/clock` | Bridge `/world/garden_beds_world/clock` rồi remap: `--ros-args -r /world/garden_beds_world/clock:=/clock` (đặt ở **cuối** danh sách tham số) |
| `parameter_bridge` chết với `UnknownROSArgsError` | `--ros-args` bị đặt giữa danh sách topic | `--ros-args` phải nằm **cuối cùng** |
| `ros2 topic list` **rỗng hoàn toàn** dù mọi thứ đang chạy | ROS daemon không chạy | `ros2 daemon start` (hoặc `stop` rồi `start`) |
| Lệnh rotor/lưỡi chỉ đạt ~30 rad/s dù gửi 60 | `<limit velocity="30">` của khớp kẹp trần | Nâng `velocity` trong macro `j_cont` (đã nâng lên 120) |
| Robot lún / rung / trượt khi chạy | `mu`, `kp`, `kd`, `minDepth` chưa đúng chỗ hoặc sai giá trị | Xem [TUNING.md](TUNING.md) |

### Quy trình gỡ lỗi chuẩn

0. **Robot có thật sự sẵn sàng?** `bash scripts/wait-robot.sh` — kiểm 5 mục: entity
   trong world, `sim_time` **đang tăng**, ROS discovery, `/odom`, `/joint_states`.
   Đây là bước phân biệt "chưa spawn" với "đã spawn nhưng không thấy".
1. **Đúng môi trường chưa?** `echo $ROS_DISTRO`, `gz sim --versions`.
2. **URDF có hợp lệ?** `xacro … > /tmp/r.urdf && check_urdf /tmp/r.urdf`.
3. **Plugin có nạp?** đọc log launch, tìm `Failed to load system plugin`.
4. **Entity có trong world?** `gz model --list`.
5. **Topic có tồn tại?** `gz topic -l`, `ros2 topic list`.
6. **Bridge có nối?** `ros2 topic echo /cmd_vel` xem có dữ liệu.
7. **Vật lý đúng?** so `gz model -m claw_robot -p` trước/sau khi gửi lệnh.

---

## 10. Phase 8 — Quy trình hằng ngày

```bash
# Sửa thiết kế trong VibeCAD rồi:
#   (Windows) .\scripts\import-cad.ps1 -MeshesFrom "D:\VibeCAD-workspace\export"
#   (Windows) .\scripts\sync.ps1 -Message "cad: <mô tả>"

# Trong WSL
cd ~/claw_ws
colcon build --symlink-install        # chỉ cần khi thêm/xoá file
source install/setup.bash
ros2 launch claw_robot_description sim_garden.launch.py
```

Quy ước commit: `cad:` / `sim:` / `urdf:` / `docs:` / `chore:`.

Tài liệu liên quan: [ARCHITECTURE.md](ARCHITECTURE.md) (đồng bộ Windows↔WSL↔GitHub) ·
[WORKFLOW.md](WORKFLOW.md) (tình huống thường gặp) · [WORLD.md](WORLD.md) (world, bố cục vườn).

---

## Phụ lục A — Bảng lệnh nhanh

| Việc | Lệnh |
|---|---|
| Build | `colcon build --symlink-install` |
| Nạp môi trường | `source /opt/ros/jazzy/setup.bash && source install/setup.bash` |
| Kiểm tra URDF | `xacro urdf/claw_robot.urdf.xacro > /tmp/r.urdf && check_urdf /tmp/r.urdf` |
| Chạy mô phỏng | `ros2 launch claw_robot_description sim_garden.launch.py` |
| Chạy mô phỏng, robot ở đầu luống | `ros2 launch claw_robot_description sim_garden.launch.py spawn_x:=-11.0` |
| Chạy hết 1 luống (demo + camera bám) | `bash scripts/demo-row.sh` |
| Node bám luống (trực tiếp) | `ros2 run claw_robot_description row_drive --ros-args -p speed:=0.8 -p distance:=21.0` |
| Chẩn đoán phiên chạy | `bash scripts/check-sim.sh` |
| Xem model trong world | `gz model --list` |
| Vị trí robot | `gz model -m claw_robot -p` |
| Topic Gazebo | `gz topic -l` |
| Topic ROS 2 | `ros2 topic list` |
| Gửi lệnh chạy | `ros2 topic pub -r 20 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"` |
| Xem odom | `ros2 topic echo /odom --once` |
| Xem khớp | `ros2 topic echo /joint_states --once` |
| Sim time | `gz topic -e -t /clock -n 1` |
| Sinh world | `python scripts/gen_orchard_world.py` |
| Kiểm tra tài liệu này | `python3 scripts/check-docs.py` |
| Dọn phiên Gazebo | `pkill -9 -f "gz sim"` |

## Phụ lục B — Cấu trúc repo

```
Robot-Frameworks/
├── cad/vibecad/                  ← bản thiết kế gốc (.FCStd, Git LFS)
├── ros2_ws/src/claw_robot_description/
│   ├── package.xml, CMakeLists.txt
│   ├── urdf/claw_robot.urdf.xacro    ← link/joint/inertial + plugin điều khiển
│   ├── meshes/*.stl                  ← 22 mesh (hiện là placeholder)
│   ├── worlds/orchard_beds.sdf       ← world light (sinh bởi script)
│   ├── worlds/models/*/              ← 13 model
│   └── launch/sim_garden.launch.py   ← Gazebo + spawn + bridge
├── scripts/                      ← build, launch, check-sim, import-cad, sync, sinh world
└── docs/                         ← tài liệu
```

## Phụ lục C — Checklist "đã đủ để robot chạy?"

- [ ] `echo $ROS_DISTRO` in ra `jazzy`
- [ ] `gz sim --versions` in ra `8.15.0`
- [ ] `colcon build --symlink-install` không lỗi
- [ ] `xacro … && check_urdf …` in `Successfully Parsed XML`
- [ ] URDF có `<plugin filename="gz-sim-diff-drive-system">`
- [ ] Mọi `<include>` trong world có `<name>` khác nhau
- [ ] `GZ_SIM_RESOURCE_PATH` chứa `<pkg_share>/worlds/models`
- [ ] `gz model --list` có `claw_robot`
- [ ] `gz topic -l` có `/cmd_vel` và `/joint_states`
- [ ] Gửi `/cmd_vel 0.2` → pose robot đổi theo chiều **+X**
- [ ] `/odom` có số liệu
- [ ] `/joint_states` có tên khớp
- [ ] Gửi `carriage_slide 0.10` → khớp về `+0.10`
- [ ] Đóng Gazebo → không còn tiến trình mồ côi
