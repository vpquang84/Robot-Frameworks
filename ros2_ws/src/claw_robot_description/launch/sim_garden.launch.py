import os
import tempfile
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    SetEnvironmentVariable,
    Shutdown,
    TimerAction,
)
from launch.conditions import IfCondition
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg_share = get_package_share_directory("claw_robot_description")
    pkg_parent = os.path.dirname(pkg_share)
    src_parent = os.path.expanduser("~/claw_ws/src")
    world_file = os.path.join(pkg_share, "worlds", "orchard_beds.sdf")
    # World tham chiếu model bằng model://<name>; Gazebo tìm trong các đường dẫn
    # của GZ_SIM_RESOURCE_PATH, nên phải trỏ tới thư mục CHỨA các thư mục model.
    models_dir = os.path.join(pkg_share, "worlds", "models")

    # Đường dẫn sinh SDF để spawn bằng -file (lý do: xem ghi chú ở generate_sdf).
    xacro_path = os.path.join(pkg_share, "urdf", "claw_robot.urdf.xacro")
    urdf_path = os.path.join(tempfile.gettempdir(), "claw_robot.urdf")
    sdf_path = os.path.join(tempfile.gettempdir(), "claw_robot.sdf")

    xacro_file = PathJoinSubstitution([
        FindPackageShare("claw_robot_description"),
        "urdf",
        "claw_robot.urdf.xacro",
    ])

    robot_description_content = Command([
        FindExecutable(name="xacro"),
        " ",
        xacro_file,
    ])

    robot_description = {
        "robot_description": ParameterValue(robot_description_content, value_type=str),
        "use_sim_time": True,
    }

    gz_resource_path = SetEnvironmentVariable(
        name="GZ_SIM_RESOURCE_PATH",
        value=f"{models_dir}:{src_parent}:{pkg_parent}:" + os.environ.get("GZ_SIM_RESOURCE_PATH", ""),
    )

    gz_sim = ExecuteProcess(
        cmd=["gz", "sim", "-r", world_file],
        output="screen",
        # Đóng cửa sổ Gazebo (hoặc Ctrl-C) -> tắt luôn robot_state_publisher và
        # bridge. Không có cái này, launch sẽ treo lại với 2 node mồ côi giữ
        # tài nguyên DDS, và lần chạy sau dễ sinh phiên chồng nhau.
        on_exit=Shutdown(),
    )

    robot_state_pub = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description],
    )

    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        output="screen",
        arguments=[
            "--world", "garden_beds_world",   # ghim đúng world, tránh bắn nhầm world khác
            "-name", "claw_robot",
            "-file", sdf_path,               # spawn từ FILE (xem ghi chú bên dưới)
            "-x", LaunchConfiguration("spawn_x"),
            "-y", LaunchConfiguration("spawn_y"),
            "-z", "0.05",
        ],
    )

    delayed_spawn_robot = TimerAction(
        period=5.0,
        actions=[spawn_robot],
    )

    # ---------------------------------------------------------------------
    # Vì sao sinh SDF ra FILE rồi spawn bằng -file (không dùng -topic):
    #
    # Đã thử nghiệm trên Gazebo Harmonic: robot tạo bằng
    # `create -topic robot_description` CÓ trong physics (gz model --list thấy,
    # pose đúng, lái được) nhưng KHÔNG BAO GIỜ ĐƯỢC RENDER — soi từ trên xuống
    # cách 1.2 m chỉ thấy cỏ. Robot tạo bằng `create -file <sdf>` với đúng nội
    # dung đó thì hiện bình thường.
    #
    # Kết luận: đường đi qua topic không resolve được mesh `model://...` cho
    # phần hiển thị. Vì vậy sinh sẵn SDF ra file rồi spawn từ file.
    # ---------------------------------------------------------------------
    generate_sdf = ExecuteProcess(
        cmd=["bash", "-lc",
             f"xacro '{xacro_path}' > '{urdf_path}' && "
             f"gz sdf -p '{urdf_path}' > '{sdf_path}' && "
             f"echo '[spawn] da sinh {sdf_path}'"],
        output="screen",
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        output="screen",
        arguments=[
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
        ],
    )

    # ---------------------------------------------------------------------
    # Đưa camera Gazebo về phía robot.
    #
    # Vì sao cần: Gazebo lưu camera của lần chạy trước vào
    # ~/.gz/sim/8/gui.config và khôi phục lại lần sau. Sau khi thêm khu vườn,
    # camera hay còn ở chỗ cũ (ví dụ "-6 0 6") nên robot 0.8 m đứng ở gốc toạ độ
    # nằm ngoài/che khuất khung hình — người dùng tưởng robot không spawn, dù
    # log đã báo "Entity creation successful".
    #
    # Dùng service /gui/move_to/pose, thử lại nhiều lần vì GUI có thể chưa lên.
    # Tắt bằng: ros2 launch ... focus_robot:=false
    # ---------------------------------------------------------------------
    focus_robot_arg = DeclareLaunchArgument(
        "focus_robot", default_value="true",
        description="Đưa camera Gazebo về phía robot sau khi spawn",
    )

    # Điểm xuất phát của robot. Mặc định (0,0) là giữa luống; đặt spawn_x:=-11.0
    # để robot đứng ở ĐẦU luống và chạy hết cả hàng cây.
    spawn_args = [
        DeclareLaunchArgument("spawn_x", default_value="0.0",
                              description="Toạ độ X khi spawn (m). -11.0 = đầu luống"),
        DeclareLaunchArgument("spawn_y", default_value="0.0",
                              description="Toạ độ Y khi spawn (m). 0 = tim lối đi"),
    ]

    # Camera phải nhìn ĐÚNG CHỖ ROBOT ĐANG ĐỨNG, không phải gốc toạ độ.
    #
    # Trước đây camera cố định ở (-2.5, 0, 1.0) — đúng khi robot spawn ở gốc,
    # nhưng nếu spawn_x:=-11.0 (đầu luống) thì robot nằm ngoài khung hình và
    # người dùng tưởng "robot không spawn". Ở đây đọc pose thật của claw_robot
    # rồi đặt camera lùi 2.5 m, cao 1.0 m, nghiêng xuống 15°.
    focus_cmd = r'''
for i in $(seq 1 15); do
  pose=$(gz model -m claw_robot -p 2>/dev/null | grep -A1 'Pose' | tail -1 | tr -d '[]')
  if [ -n "$pose" ]; then
    set -- $pose
    cx=$(python3 -c "print(float('$1') - 2.5)" 2>/dev/null)
    cy=$2
    out=$(gz service --service /gui/move_to/pose \
          --reqtype gz.msgs.GUICamera --reptype gz.msgs.Boolean --timeout 3000 \
          --req "pose: {position: {x: $cx, y: $cy, z: 1.0}, orientation: {x: 0.0, y: 0.1305, z: 0.0, w: 0.9914}}" 2>/dev/null)
    case "$out" in
      *'data: true'*) echo "[focus_robot] camera ve phia robot (x=$cx y=$cy)"; exit 0 ;;
    esac
  fi
  sleep 2
done
echo "[focus_robot] khong dat duoc camera (GUI chua len?) - bo qua"
'''

    delayed_focus_camera = TimerAction(
        period=8.0,
        actions=[ExecuteProcess(
            cmd=["bash", "-c", focus_cmd],
            output="screen",
            condition=IfCondition(LaunchConfiguration("focus_robot")),
        )],
    )

    return LaunchDescription([
        focus_robot_arg,
        *spawn_args,
        gz_resource_path,
        gz_sim,
        generate_sdf,
        robot_state_pub,
        delayed_spawn_robot,
        bridge,
        delayed_focus_camera,
    ])
