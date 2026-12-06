"""Claw robot — khởi động mô phỏng Gazebo Harmonic.

ĐIỂM QUAN TRỌNG NHẤT CỦA FILE NÀY (đọc trước khi sửa):

    Robot được GHÉP THẲNG vào file world trước khi `gz sim` khởi động, không
    còn gọi service `create` sau khi sim đã chạy.

    Vì sao: cách cũ là `gz sim` rồi 5 giây sau mới `ros_gz_sim create`. Đó là
    một RACE với lúc GUI dựng xong scene. Khi thua race, robot CÓ trong physics
    (gz model --list thấy, pose đúng, /cmd_vel lái được, /odom phát bình thường)
    nhưng KHÔNG BAO GIỜ hiện trên màn hình — đúng triệu chứng "robot không
    spawn" đã mất rất nhiều thời gian để tìm. Bằng chứng:
      · cùng file SDF đó, xóa rồi tạo lại SAU khi GUI chạy -> hiện ngay;
      · tạo lúc launch -> vô hình, kể cả khi teleport về đúng chỗ camera nhìn.
    Ghép vào world thì robot nạp cùng world -> không còn phụ thuộc thời điểm.

Cách dùng:
    ros2 launch claw_robot_description sim_garden.launch.py
    ros2 launch claw_robot_description sim_garden.launch.py spawn_x:=-11.0
    ros2 launch claw_robot_description sim_garden.launch.py focus_robot:=false
"""
import os
import tempfile

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    OpaqueFunction,
    SetEnvironmentVariable,
    Shutdown,
    TimerAction,
)
from launch.conditions import IfCondition
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
)
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def launch_setup(context, *args, **kwargs):
    pkg_share = get_package_share_directory("claw_robot_description")
    models_dir = os.path.join(pkg_share, "worlds", "models")
    world_arg = LaunchConfiguration("world").perform(context)
    world_file = (world_arg if world_arg else
                  os.path.join(pkg_share, "worlds", "orchard_beds.sdf"))
    compose_script = os.path.join(pkg_share, "scripts", "compose_world.py")

    # Tài nguyên trung gian sinh ra lúc chạy
    tmp = tempfile.gettempdir()
    urdf_path = os.path.join(tmp, "claw_robot.urdf")
    sdf_path = os.path.join(tmp, "claw_robot.sdf")
    world_out = os.path.join(tmp, "garden_beds_world_with_robot.sdf")

    spawn_x = LaunchConfiguration("spawn_x").perform(context)
    spawn_y = LaunchConfiguration("spawn_y").perform(context)

    xacro_path = os.path.join(pkg_share, "urdf", "claw_robot.urdf.xacro")

    xacro_file = PathJoinSubstitution([
        FindPackageShare("claw_robot_description"), "urdf",
        "claw_robot.urdf.xacro",
    ])
    robot_description = {
        "robot_description": ParameterValue(
            Command([FindExecutable(name="xacro"), " ", xacro_file]),
            value_type=str),
        "use_sim_time": True,
    }

    gz_resource_path = SetEnvironmentVariable(
        name="GZ_SIM_RESOURCE_PATH",
        value=(f"{models_dir}:"
               f"{os.path.expanduser('~/claw_ws/src')}:"
               f"{pkg_share}:"
               + os.environ.get("GZ_SIM_RESOURCE_PATH", "")),
    )

    # Một tiến trình duy nhất, tuần tự:
    #   1. xacro        -> URDF
    #   2. gz sdf -p    -> SDF robot
    #   3. compose      -> world có sẵn robot  (đây là bước khử race)
    #   4. exec gz sim  -> chạy world đã ghép
    run_sim = ExecuteProcess(
        cmd=["bash", "-lc",
             f"set -e; "
             f"xacro '{xacro_path}' > '{urdf_path}' && "
             f"gz sdf -p '{urdf_path}' > '{sdf_path}' && "
             f"python3 '{compose_script}' "
             f"--world '{world_file}' --robot '{sdf_path}' "
             f"--name claw_robot --x={spawn_x} --y={spawn_y} --z=0.05 "
             f"--out '{world_out}' && "
             f"echo '[sim] chay world da ghep robot' && "
             f"exec gz sim -r '{world_out}'"],
        output="screen",
        # Đóng cửa sổ Gazebo / Ctrl-C -> tắt luôn các node còn lại.
        on_exit=Shutdown(),
    )

    robot_state_pub = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description],
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        output="screen",
        arguments=[
            # /clock BẮT BUỘC để ros2 dùng đúng thời gian mô phỏng (use_sim_time).
            # Thiếu nó, timer ROS ĐỨNG (giờ sim = 0) nên node không publish nổi
            # /cmd_vel, và mọi phép đo quãng đường đều bằng 0.
            #
            # Gazebo Harmonic phát giờ ở /world/<tên>/clock, KHÔNG phát /clock.
            # Vì vậy bridge topic của world rồi remap về đúng /clock mà
            # use_sim_time tìm kiếm.
            "/world/garden_beds_world/clock@rosgraph_msgs/msg/Clock@gz.msgs.Clock",
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
            "/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V",
            "/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model",
            "/carriage_slide/cmd_pos@std_msgs/msg/Float64@gz.msgs.Double",
            "/trimmer_arm_left/cmd_pos@std_msgs/msg/Float64@gz.msgs.Double",
            "/trimmer_arm_right/cmd_pos@std_msgs/msg/Float64@gz.msgs.Double",
            "/blade_spin/cmd_vel@std_msgs/msg/Float64@gz.msgs.Double",
            "/trimmer_rotor_left/cmd_vel@std_msgs/msg/Float64@gz.msgs.Double",
            "/trimmer_rotor_right/cmd_vel@std_msgs/msg/Float64@gz.msgs.Double",
            # --ros-args PHẢI nằm CUỐI: mọi thứ sau nó được hiểu là tham số ROS,
            # nên nếu đặt giữa danh sách thì các topic bridge phía sau bị coi là
            # "unknown ROS arguments" và parameter_bridge chết ngay.
            "--ros-args", "-r", "/world/garden_beds_world/clock:=/clock",
        ],
    )

    # ------------------------------------------------------------------
    # Camera: đọc pose THẬT của robot rồi tính quaternion để trục nhìn +X
    # hướng đúng vào robot. Đặt cứng chỉ toạ độ (không có yaw) chính là lỗi
    # khiến "camera không thấy robot" dù robot vẫn ở đó.
    # Tắt bằng focus_robot:=false
    # ------------------------------------------------------------------
    focus_cmd = r'''
for i in $(seq 1 20); do
  pose=$(gz model -m claw_robot -p 2>/dev/null | grep -A1 'Pose' | tail -1 | tr -d '[]')
  if [ -n "$pose" ]; then
    set -- $pose
    read QX QY QZ QW < <(python3 - "$1" "$2" "$3" <<'PY'
import math, sys
tx, ty, tz = (float(v) for v in sys.argv[1:4])
cx, cy, cz = tx - 3.0, ty + 1.2, tz + 1.6
dx, dy, dz = tx - cx, ty - cy, tz - cz
n = math.sqrt(dx*dx + dy*dy + dz*dz) or 1.0
yaw = math.atan2(dy/n, dx/n)
pitch = math.asin(max(-1.0, min(1.0, -(dz/n))))
cyw, syw = math.cos(yaw/2), math.sin(yaw/2)
cp, sp = math.cos(pitch/2), math.sin(pitch/2)
ax, ay, az, aw = 0.0, 0.0, syw, cyw
bx, by, bz, bw = 0.0, sp, 0.0, cp
x = aw*bx + ax*bw + ay*bz - az*by
y = aw*by - ax*bz + ay*bw + az*bx
z = aw*bz + ax*by - ay*bx + az*bw
w = aw*bw - ax*bx - ay*by - az*bz
print(f"{x:.6f} {y:.6f} {z:.6f} {w:.6f}")
print("", end="")
PY
)
    cx=$(python3 -c "print(float('$1') - 3.0)" 2>/dev/null)
    cy=$(python3 -c "print(float('$2') + 1.2)" 2>/dev/null)
    cz=$(python3 -c "print(float('$3') + 1.6)" 2>/dev/null)
    out=$(gz service --service /gui/move_to/pose \
          --reqtype gz.msgs.GUICamera --reptype gz.msgs.Boolean --timeout 3000 \
          --req "pose: {position: {x: $cx, y: $cy, z: $cz}, orientation: {x: $QX, y: $QY, z: $QZ, w: $QW}}" 2>/dev/null)
    case "$out" in
      *'data: true'*) echo "[focus_robot] camera huong ve robot tai ($1, $2)"; exit 0 ;;
    esac
  fi
  sleep 2
done
echo "[focus_robot] khong dat duoc camera (GUI chua len?) - bo qua"
'''

    delayed_focus_camera = TimerAction(
        period=6.0,
        actions=[ExecuteProcess(
            cmd=["bash", "-c", focus_cmd],
            output="screen",
            condition=IfCondition(LaunchConfiguration("focus_robot")),
        )],
    )

    return [
        gz_resource_path,
        run_sim,
        robot_state_pub,
        bridge,
        delayed_focus_camera,
    ]


def generate_launch_description():
    args = [
        DeclareLaunchArgument("spawn_x", default_value="0.0",
                              description="Toạ độ X của robot (m). -11.0 = đầu luống"),
        DeclareLaunchArgument("spawn_y", default_value="0.0",
                              description="Toạ độ Y của robot (m). 0 = tim lối đi"),
        DeclareLaunchArgument("world", default_value="",
                              description="File world .sdf (để trống = world của package)"),
        DeclareLaunchArgument("focus_robot", default_value="true",
                              description="Đưa camera Gazebo về phía robot"),
    ]
    return LaunchDescription([*args, OpaqueFunction(function=launch_setup)])
