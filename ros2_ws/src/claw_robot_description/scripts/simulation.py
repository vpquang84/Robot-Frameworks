#!/usr/bin/env python3
"""simulation.py — test tuần tự cơ cấu chấp hành của claw_robot trong Gazebo.

Kiểm tra lần lượt, có ĐO và kết luận ĐẠT/TRƯỢT cho từng mục:

    1. Chạy thẳng trên luống        (/cmd_vel → /odom)
    2. Rẽ tại chỗ                    (/cmd_vel → /odom)
    3. Trượt thanh cắt carriage_slide  (/carriage_slide/cmd_pos)
    4. Quay lưỡi cắt blade_spin        (/blade_spin/cmd_vel)
    5. Mở/gập tay cắt trái+phải        (/trimmer_arm_left|right/cmd_pos)
    6. Quay 2 rotor cắt cỏ             (/trimmer_rotor_left|right/cmd_vel)

Dùng:
    # 1. khởi động mô phỏng (cửa sổ khác)
    bash scripts/restart-sim.sh -11

    # 2. chạy test
    ros2 run claw_robot_description simulation
    ros2 run claw_robot_description simulation --ros-args -p speed:=0.4 -p run_secs:=6.0

Mã thoát: 0 = tất cả ĐẠT, 1 = có mục TRƯỢT.

Ghi chú về thời gian: node dùng /clock (use_sim_time) nên mọi "giây" là giây mô
phỏng. Trên máy chậm (RTF ~0.2) 5 giây mô phỏng mất ~25 giây thực — nếu không
dùng /clock thì mọi phép đo quãng đường sẽ sai vài lần.
"""
from __future__ import annotations

import math
import sys
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.parameter import Parameter
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64


def yaw_of(q) -> float:
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y),
                      1.0 - 2.0 * (q.y * q.y + q.z * q.z))


def wrap(a: float) -> float:
    while a > math.pi:
        a -= 2.0 * math.pi
    while a < -math.pi:
        a += 2.0 * math.pi
    return a


class SimTest(Node):
    # tên topic khớp đúng với plugin trong claw_robot.urdf.xacro
    J_CARRIAGE = "/carriage_slide/cmd_pos"
    J_BLADE = "/blade_spin/cmd_vel"
    J_ARM_L = "/trimmer_arm_left/cmd_pos"
    J_ARM_R = "/trimmer_arm_right/cmd_pos"
    J_ROTOR_L = "/trimmer_rotor_left/cmd_vel"
    J_ROTOR_R = "/trimmer_rotor_right/cmd_vel"

    def __init__(self) -> None:
        # use_sim_time phải đặt NGAY khi tạo node (parameter_overrides). Đặt sau
        # bằng set_parameters() không có tác dụng và node sẽ đo bằng giờ thực.
        super().__init__(
            "simulation_test",
            parameter_overrides=[Parameter("use_sim_time", value=True)],
        )

        self.declare_parameter("speed", 0.30)
        self.declare_parameter("turn_rate", 0.50)
        self.declare_parameter("run_secs", 5.0)
        self.declare_parameter("carriage_pos", 0.10)
        self.declare_parameter("arm_pos", 0.60)
        self.declare_parameter("blade_vel", 40.0)
        self.declare_parameter("rotor_vel", 60.0)
        gp = self.get_parameter
        self.speed = float(gp("speed").value)
        self.turn_rate = float(gp("turn_rate").value)
        self.run_secs = float(gp("run_secs").value)
        self.carriage_pos = float(gp("carriage_pos").value)
        self.arm_pos = float(gp("arm_pos").value)
        self.blade_vel = float(gp("blade_vel").value)
        self.rotor_vel = float(gp("rotor_vel").value)

        # --- ra lệnh ---
        self.pub_cmd = self.create_publisher(Twist, "/cmd_vel", 10)
        self.pub_joint = {
            self.J_CARRIAGE: self.create_publisher(Float64, self.J_CARRIAGE, 10),
            self.J_BLADE: self.create_publisher(Float64, self.J_BLADE, 10),
            self.J_ARM_L: self.create_publisher(Float64, self.J_ARM_L, 10),
            self.J_ARM_R: self.create_publisher(Float64, self.J_ARM_R, 10),
            self.J_ROTOR_L: self.create_publisher(Float64, self.J_ROTOR_L, 10),
            self.J_ROTOR_R: self.create_publisher(Float64, self.J_ROTOR_R, 10),
        }
        self._cmd = Twist()
        self._joint_val = {k: 0.0 for k in self.pub_joint}

        # --- phản hồi ---
        self.odom = None
        self.joints: dict[str, tuple[float, float]] = {}
        self.create_subscription(Odometry, "/odom", self._on_odom, 20)
        self.create_subscription(JointState, "/joint_states", self._on_joints, 20)
        self.create_timer(0.05, self._publish)   # 20 Hz

        self.results: list[tuple[str, bool, str]] = []

    # ------------------------------------------------------------------
    def _on_odom(self, msg: Odometry) -> None:
        self.odom = msg

    def _on_joints(self, msg: JointState) -> None:
        for i, name in enumerate(msg.name):
            pos = msg.position[i] if i < len(msg.position) else 0.0
            vel = msg.velocity[i] if i < len(msg.velocity) else 0.0
            self.joints[name] = (pos, vel)

    def _publish(self) -> None:
        self.pub_cmd.publish(self._cmd)
        for topic, pub in self.pub_joint.items():
            m = Float64()
            m.data = float(self._joint_val[topic])
            pub.publish(m)

    # ------------------------------------------------------------------
    def now_s(self) -> float:
        return self.get_clock().now().nanoseconds / 1e9

    def wait(self, seconds: float) -> None:
        """Chờ theo GIÂY MÔ PHỎNG; tự bỏ sang giờ thực nếu /clock không chạy."""
        t0s, t0w = self.now_s(), time.time()
        deadline_s = t0s + seconds
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            if self.now_s() - t0s > 1e-6:
                if self.now_s() >= deadline_s:
                    return
            elif time.time() - t0w >= seconds:
                return

    def wait_ready(self, timeout_s: float = 15.0) -> bool:
        t0 = time.time()
        while rclpy.ok() and time.time() - t0 < timeout_s:
            rclpy.spin_once(self, timeout_sec=0.05)
            if self.odom is not None and self.joints:
                return True
        return False

    def drive(self, v: float, w: float) -> None:
        self._cmd.linear.x = float(v)
        self._cmd.angular.z = float(w)

    def set_joint(self, topic: str, value: float) -> None:
        self._joint_val[topic] = float(value)

    def pose(self) -> tuple[float, float, float]:
        p = self.odom.pose.pose
        return p.position.x, p.position.y, yaw_of(p.orientation)

    def joint(self, name: str) -> tuple[float, float]:
        return self.joints.get(name, (0.0, 0.0))

    # ------------------------------------------------------------------
    def record(self, name: str, ok: bool, detail: str) -> None:
        self.results.append((name, ok, detail))
        mark = "ĐẠT  " if ok else "TRƯỢT"
        self.get_logger().info(f"  → {mark} {detail}")

    def header(self, idx: int, total: int, name: str) -> None:
        self.get_logger().info(f"[{idx}/{total}] {name}")

    # ==================================================================
    # Các bài test
    # ==================================================================
    def test_straight(self) -> None:
        self.header(1, 6, "Chạy thẳng trên luống")
        self.drive(0.0, 0.0)
        self.wait(0.5)

        # Đo RUNG khi đứng yên: robot không được "nhấp nháy" vị trí. Lấy mẫu 2 s
        # (giây mô phỏng) rồi tính biên độ dao động — bằng chứng cho việc đã
        # tinh chỉnh kp/kd/minDepth của tiếp xúc bánh.
        xs, ys = [], []
        t_end = self.now_s() + 2.0
        while rclpy.ok() and self.now_s() < t_end:
            rclpy.spin_once(self, timeout_sec=0.05)
            if self.odom is not None:
                px, py, _ = self.pose()
                xs.append(px); ys.append(py)
        jitter_mm = 0.0
        if len(xs) > 2:
            jitter_mm = max(max(xs) - min(xs), max(ys) - min(ys)) * 1000.0

        x0, y0, yaw0 = self.pose()
        self.get_logger().info(f"  lệnh: v={self.speed:.2f} m/s trong {self.run_secs:.1f}s mô phỏng")
        self.drive(self.speed, 0.0)
        self.wait(self.run_secs)
        self.drive(0.0, 0.0)
        self.wait(0.6)
        x1, y1, yaw1 = self.pose()

        dist = math.hypot(x1 - x0, y1 - y0)
        expect = self.speed * self.run_secs
        drift_y = abs(y1 - y0)
        drift_yaw = abs(wrap(yaw1 - yaw0))
        err_pct = abs(dist - expect) / expect * 100.0 if expect > 0 else 0.0
        ok = err_pct < 15.0 and drift_y < 0.15 and drift_yaw < 0.15
        self.record("chạy thẳng", ok,
                    f"quãng {dist:.3f} m (kỳ vọng {expect:.3f}), "
                    f"trượt ngang {drift_y:.3f} m, lệch hướng {drift_yaw:.3f} rad, "
                    f"sai số {err_pct:.1f}%, rung khi đứng yên {jitter_mm:.2f} mm")

    def test_turn(self) -> None:
        self.header(2, 6, "Rẽ tại chỗ")
        x0, y0, yaw0 = self.pose()
        self.get_logger().info(f"  lệnh: omega={self.turn_rate:.2f} rad/s tối đa 4.0s")
        self.drive(0.0, self.turn_rate)
        target = math.pi / 2.0
        t0 = self.now_s()
        while rclpy.ok() and self.now_s() - t0 < 4.0:
            rclpy.spin_once(self, timeout_sec=0.02)
            if abs(wrap(self.pose()[2] - yaw0)) >= target:
                break
        self.drive(0.0, 0.0)
        self.wait(0.6)
        x1, y1, yaw1 = self.pose()

        turned = abs(wrap(yaw1 - yaw0))
        ok = abs(turned - target) < 0.25
        self.record("rẽ 90°", ok,
                    f"quay {turned:.3f} rad (kỳ vọng {target:.3f}), "
                    f"trôi vị trí {math.hypot(x1 - x0, y1 - y0):.3f} m")

    def test_carriage(self) -> None:
        self.header(3, 6, "Trượt thanh cắt (carriage_slide)")
        cmd = self.carriage_pos
        self.set_joint(self.J_CARRIAGE, cmd)
        self.wait(3.0)
        pos_out, _ = self.joint("carriage_slide")
        self.set_joint(self.J_CARRIAGE, -cmd)
        self.wait(3.0)
        pos_back, _ = self.joint("carriage_slide")
        self.set_joint(self.J_CARRIAGE, 0.0)
        self.wait(2.5)
        pos_home, _ = self.joint("carriage_slide")

        ok = (abs(pos_out - cmd) < 0.02 and abs(pos_back + cmd) < 0.02
              and abs(pos_home) < 0.02)
        self.record("carriage_slide", ok,
                    f"+{cmd:.2f}→{pos_out:+.3f}, -{cmd:.2f}→{pos_back:+.3f}, "
                    f"về 0→{pos_home:+.3f} (dung sai 0.02 m)")

    def test_blade(self) -> None:
        self.header(4, 6, "Quay lưỡi cắt (blade_spin)")
        self.set_joint(self.J_BLADE, self.blade_vel)
        self.wait(2.5)
        _, vel = self.joint("blade_spin")
        running = abs(vel)
        self.set_joint(self.J_BLADE, 0.0)
        self.wait(2.5)
        _, vel_stop = self.joint("blade_spin")
        ok = running > 20.0
        self.record("blade_spin", ok,
                    f"tốc độ {running:.1f} rad/s (lệnh {self.blade_vel:.0f}), "
                    f"sau khi dừng {abs(vel_stop):.1f} rad/s")

    def test_arms(self) -> None:
        self.header(5, 6, "Mở/gập tay cắt (trimmer_arm_*_hinge)")
        self.set_joint(self.J_ARM_L, self.arm_pos)
        self.set_joint(self.J_ARM_R, -self.arm_pos)
        self.wait(4.0)
        pl, _ = self.joint("trimmer_arm_left_hinge")
        pr, _ = self.joint("trimmer_arm_right_hinge")
        self.set_joint(self.J_ARM_L, 0.0)
        self.set_joint(self.J_ARM_R, 0.0)
        self.wait(3.5)
        pl0, _ = self.joint("trimmer_arm_left_hinge")
        pr0, _ = self.joint("trimmer_arm_right_hinge")

        ok = (abs(pl - self.arm_pos) < 0.08 and abs(pr + self.arm_pos) < 0.08
              and abs(pl0) < 0.08 and abs(pr0) < 0.08)
        self.record("trimmer_arm", ok,
                    f"trái {pl:+.3f}/{pl0:+.3f}, phải {pr:+.3f}/{pr0:+.3f} rad "
                    f"(lệnh ±{self.arm_pos:.2f})")

    def test_rotors(self) -> None:
        self.header(6, 6, "Quay 2 rotor cắt cỏ (trimmer_rotor_*_spin)")
        self.set_joint(self.J_ROTOR_L, self.rotor_vel)
        self.set_joint(self.J_ROTOR_R, -self.rotor_vel)
        self.wait(2.5)
        _, vl = self.joint("trimmer_rotor_left_spin")
        _, vr = self.joint("trimmer_rotor_right_spin")
        self.set_joint(self.J_ROTOR_L, 0.0)
        self.set_joint(self.J_ROTOR_R, 0.0)
        self.wait(2.0)
        _, vl0 = self.joint("trimmer_rotor_left_spin")
        _, vr0 = self.joint("trimmer_rotor_right_spin")

        ok = abs(vl) > 20.0 and abs(vr) > 20.0 and abs(vl0) < 10.0
        self.record("trimmer_rotor", ok,
                    f"trái {vl:+.1f} → {abs(vl0):.1f}, phải {vr:+.1f} → "
                    f"{abs(vr0):.1f} rad/s (lệnh ±{self.rotor_vel:.0f})")

    # ==================================================================
    def run_all(self) -> int:
        self.get_logger().info("Chờ /odom và /joint_states ...")
        if not self.wait_ready():
            self.get_logger().error(
                "Không nhận được /odom hoặc /joint_states trong 15 s.\n"
                "  - Mô phỏng đã chạy chưa?  bash scripts/restart-sim.sh -11\n"
                "  - Bridge có sống không?   ros2 topic list | grep -E 'odom|joint'")
            return 1

        sim_t = self.now_s()
        if sim_t > 1e-6:
            self.get_logger().info(f"/clock OK — đang ở giây mô phỏng {sim_t:.1f}")
        else:
            self.get_logger().warn(
                "/clock chưa có (use_sim_time=0) — sẽ đo bằng giờ thực, "
                "quãng đường có thể sai nếu RTF thấp")

        for test in (self.test_straight, self.test_turn, self.test_carriage,
                     self.test_blade, self.test_arms, self.test_rotors):
            try:
                test()
            except Exception as exc:  # một bài lỗi không được chặn các bài sau
                self.record(test.__name__, False, f"lỗi: {exc}")

        # trả mọi thứ về 0
        self.drive(0.0, 0.0)
        for k in self.pub_joint:
            self.set_joint(k, 0.0)
        self.wait(0.5)

        passed = sum(1 for _, ok, _ in self.results if ok)
        total = len(self.results)
        print()
        print("=" * 68)
        print(f"  KẾT QUẢ: {passed}/{total} ĐẠT")
        print("=" * 68)
        for name, ok, detail in self.results:
            print(f"  [{'ĐẠT  ' if ok else 'TRƯỢT'}] {name:16s} {detail}")
        print()
        return 0 if passed == total else 1


def main(argv=None) -> int:
    rclpy.init(args=argv)
    node = SimTest()
    try:
        code = node.run_all()
    finally:
        node.drive(0.0, 0.0)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    return code


if __name__ == "__main__":
    sys.exit(main())
