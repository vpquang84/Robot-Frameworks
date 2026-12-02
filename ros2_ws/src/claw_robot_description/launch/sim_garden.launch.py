import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, SetEnvironmentVariable, Shutdown, TimerAction
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution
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
            "-topic", "robot_description",
            "-x", "0.0",
            "-y", "0.0",
            "-z", "0.05",
        ],
    )

    delayed_spawn_robot = TimerAction(
        period=3.0,
        actions=[spawn_robot],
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

    return LaunchDescription([
        gz_resource_path,
        gz_sim,
        robot_state_pub,
        delayed_spawn_robot,
        bridge,
    ])
