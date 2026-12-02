#!/usr/bin/env python3
"""row_drive — lái robot đi hết một luống (một lối đi giữa hai hàng cây).

Node này là ví dụ điều khiển mức thấp nhất của dự án: nó chỉ dùng /odom để biết
mình đang ở đâu và /cmd_vel để ra lệnh cho 6 bánh. Không có nó, gửi /cmd_vel
bằng tay thì robot sẽ trôi dần trong lối đi rộng 1.76 m rồi va vào gốc cây.

Cách điều khiển:
    - Giữ hướng +X (sai số yaw = 0)
    - Giữ tim lối đi (sai số ngang y = target_y, mặc định 0)
    - omega = -k_yaw * yaw - k_y * (y - target_y)      (điều khiển P)
    - Giảm tốc ở cuối luống để dừng êm

Dùng:
    ros2 run claw_robot_description row_drive
    ros2 run claw_robot_description row_drive --ros-args \
        -p speed:=0.6 -p distance:=21.0 -p target_y:=0.0
"""
from __future__ import annotations

import math
import sys

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node


def yaw_from_quaternion(q) -> float:
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y),
                      1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class RowDrive(Node):
    def __init__(self) -> None:
        super().__init__("row_drive")

        self.declare_parameter("speed", 0.5)          # m/s
        self.declare_parameter("distance", 21.0)      # quãng đường cần đi (m)
        self.declare_parameter("target_y", 0.0)       # tim lối đi (m)
        self.declare_parameter("k_y", 1.5)            # hệ số bám tim
        self.declare_parameter("k_yaw", 2.5)          # hệ số giữ hướng
        self.declare_parameter("max_omega", 0.8)      # rad/s
        self.declare_parameter("slow_zone", 1.5)      # vùng giảm tốc cuối luống (m)
        self.declare_parameter("timeout", 600.0)      # giây thực, chống treo

        self.speed = float(self.get_parameter("speed").value)
        self.distance = float(self.get_parameter("distance").value)
        self.target_y = float(self.get_parameter("target_y").value)
        self.k_y = float(self.get_parameter("k_y").value)
        self.k_yaw = float(self.get_parameter("k_yaw").value)
        self.max_omega = float(self.get_parameter("max_omega").value)
        self.slow_zone = float(self.get_parameter("slow_zone").value)
        self.timeout = float(self.get_parameter("timeout").value)

        self.pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(Odometry, "/odom", self.on_odom, 10)
        self.create_timer(0.05, self.control_loop)   # 20 Hz

        self.x0 = None
        self.y0 = None
        self.yaw0 = None
        self.x = None
        self.y = None
        self.yaw = None
        self.t0_ns = self.get_clock().now().nanoseconds
        self.last_log_ns = 0
        self.done = False
        self.exit_code = 0

        self.get_logger().info(
            f"row_drive: tốc độ {self.speed} m/s, quãng đường {self.distance} m, "
            f"tim lối đi y={self.target_y} m — chờ /odom…"
        )

    # ------------------------------------------------------------------
    def on_odom(self, msg: Odometry) -> None:
        p = msg.pose.pose.position
        self.x, self.y = p.x, p.y
        self.yaw = yaw_from_quaternion(msg.pose.pose.orientation)
        if self.x0 is None:
            self.x0, self.y0, self.yaw0 = self.x, self.y, self.yaw
            self.get_logger().info(
                f"bắt đầu tại x={self.x:+.2f} y={self.y:+.2f} yaw={self.yaw:+.3f} rad"
            )

    # ------------------------------------------------------------------
    def stop(self) -> None:
        self.pub.publish(Twist())

    def finish(self, code: int, reason: str) -> None:
        self.stop()
        self.exit_code = code
        self.done = True
        self.get_logger().info(f"KẾT THÚC: {reason}")

    # ------------------------------------------------------------------
    def control_loop(self) -> None:
        if self.done:
            return

        if self.x is None:
            elapsed = (self.get_clock().now().nanoseconds - self.t0_ns) / 1e9
            if elapsed > 30.0:
                self.finish(1, "không nhận được /odom sau 30 s — mô phỏng chưa chạy?")
            return

        elapsed = (self.get_clock().now().nanoseconds - self.t0_ns) / 1e9
        if elapsed > self.timeout:
            self.finish(1, f"quá thời gian {self.timeout:.0f} s")
            return

        travelled = self.x - self.x0
        if travelled >= self.distance:
            self.finish(0, f"đã đi {travelled:.2f} m (mục tiêu {self.distance:.2f} m)")
            return

        # Sai số điều khiển
        err_yaw = (self.yaw - self.yaw0) % math.pi
        if err_yaw > math.pi / 2:
            err_yaw -= math.pi
        err_y = self.y - self.target_y

        # Điều khiển P: y > 0 (lệch trái) -> quay phải (omega âm)
        omega = -self.k_yaw * err_yaw - self.k_y * err_y
        omega = max(-self.max_omega, min(self.max_omega, omega))

        # Giảm tốc gần cuối
        remaining = self.distance - travelled
        v = self.speed
        if remaining < self.slow_zone:
            v = max(0.15, self.speed * remaining / self.slow_zone)

        cmd = Twist()
        cmd.linear.x = v
        cmd.angular.z = omega
        self.pub.publish(cmd)

        # Log mỗi ~1 s
        now = self.get_clock().now().nanoseconds
        if now - self.last_log_ns > 1_000_000_000:
            self.last_log_ns = now
            self.get_logger().info(
                f"x={travelled:+6.2f}/{self.distance:.1f} m  "
                f"y={self.y:+.3f}  yaw={self.yaw:+.3f}  "
                f"v={v:.2f} m/s  omega={omega:+.2f} rad/s"
            )


def main(argv=None) -> int:
    rclpy.init(args=argv)
    node = RowDrive()
    try:
        while rclpy.ok() and not node.done:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        node.get_logger().warn("bị dừng bằng Ctrl-C")
        node.stop()
    finally:
        node.stop()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    return node.exit_code


if __name__ == "__main__":
    sys.exit(main())
