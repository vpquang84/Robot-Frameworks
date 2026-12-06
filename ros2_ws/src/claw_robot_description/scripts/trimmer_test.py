#!/usr/bin/env python3
"""trimmer_test.py — đo khoảng cách 2 module cắt gốc tới THÂN cây.

MỤC ĐÍCH: trả lời câu "mô phỏng có thể hiện được việc cắt sát gốc mà KHÔNG cắt
vào thân cây không?" — có, bằng số đo:

  · Cho robot chạy dọc luống với độ lệch ngang (offset) tuỳ chọn.
  · Mỗi bước tính vị trí THẬT của tâm rotor trái/phải (từ ground truth + góc mở
    tay cắt đọc từ /joint_states).
  · Khoảng cách từ MÉP rotor tới MẶT thân cây:
        clear = |y_rotor - y_hàng| - r_thân(0.06) - r_rotor(0.05)
    clear > 0  -> chưa chạm thân (an toàn)
    clear <= 0 -> đã cắt vào thân (hỏng)
  · In giá trị nhỏ nhất đạt được và độ lệch tối đa so với tim lối đi.

Dùng:
    ros2 run claw_robot_description trimmer_test
    ros2 run claw_robot_description trimmer_test --ros-args \
        -p row_y:=1.5 -p aisle_y:=0.75 -p offset:=0.18 -p distance:=6.0

Bố cục tham chiếu (world 10 luống, khoảng cách 1.5 m):
    luống y = 0, 1.5, 3, 4.5, 6 …      lối đi y = 0.75, 2.25, 3.75 …
    tâm rotor trái (cánh tay đóng) cách tim robot +0.415 m
    => mặc định rotor cách thân cây ~0.22 m; muốn SÁT gốc thì phải offset
       thêm về phía hàng cây (tối đa (1.5 - 0.94)/2 ≈ 0.28 m).
"""
from __future__ import annotations

import math
import sys
import threading
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.parameter import Parameter
from sensor_msgs.msg import JointState

TRUNK_R = 0.06        # bán kính thân cây (m) — khớp với gen_orchard_world.py
ROTOR_R = 0.05        # bán kính đĩa cắt (m) — đĩa D80 mới sau khi thu nhỏ

# MÉP ROTOR CÁCH TIM ROBOT — phụ thuộc thiết kế tay cắt:
#   · thiết kế mới (rev 184d1690): tay lồng 3 detent, đĩa D80
#       cắt        : +0.640 m   <- đang dùng
#       vận chuyển : +0.543 m
#       gập        : +0.455 m
#   · thiết kế cũ (tay xoay) : +0.465 m
# Đo trên B-rep nên dùng thẳng số này, không suy từ góc khớp nữa.
ROTOR_EDGE_CUT = 0.640


def wrap(a: float) -> float:
    while a > math.pi:
        a -= 2 * math.pi
    while a < -math.pi:
        a += 2 * math.pi
    return a


def yaw_of(q) -> float:
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y),
                      1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class TrimmerTest(Node):
    def __init__(self) -> None:
        super().__init__("trimmer_test",
                         parameter_overrides=[Parameter("use_sim_time", value=True)])
        self.declare_parameter("row_y", 1.5)        # hàng cây cần cắt gốc
        self.declare_parameter("aisle_y", 0.75)     # lối đi xuất phát
        self.declare_parameter("offset", 0.18)      # lệch về phía hàng cây
        self.declare_parameter("distance", 6.0)
        self.declare_parameter("speed", 0.35)
        self.declare_parameter("gt_topic", "/world/garden_beds_world/pose/info")
        # Mép rotor theo thiết kế mới (detent "cắt"); đổi nếu B-rep thay đổi
        self.declare_parameter("rotor_edge_cut", ROTOR_EDGE_CUT)
        gp = self.get_parameter
        self.row_y = float(gp("row_y").value)
        self.aisle_y = float(gp("aisle_y").value)
        self.offset = float(gp("offset").value)
        self.distance = float(gp("distance").value)
        self.speed = float(gp("speed").value)
        gt_topic = str(gp("gt_topic").value)
        self.rotor_edge_cut = float(gp("rotor_edge_cut").value)

        self.pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(JointState, "/joint_states", self._on_joints, 20)

        self.x = self.y = self.yaw = None
        self._gt = None
        self._gt_z = None
        self._lock = threading.Lock()
        self.arm_l = 0.0
        self.arm_r = 0.0
        threading.Thread(target=self._gt_thread, args=(gt_topic,), daemon=True).start()

    def _gt_thread(self, topic: str) -> None:
        try:
            import gz.transport13 as gz_transport
            from gz.msgs10.pose_v_pb2 import Pose_V  # type: ignore
        except Exception as exc:
            self.get_logger().error(f"cần gz-transport Python: {exc}")
            return
        node = gz_transport.Node()

        def cb(msg) -> None:
            for p in msg.pose:
                if p.name == "claw_robot":
                    with self._lock:
                        self._gt = (p.position.x, p.position.y,
                                    yaw_of(p.orientation))
                        self._gt_z = p.position.z
                    return
        node.subscribe(Pose_V, topic, cb)
        while rclpy.ok():
            time.sleep(0.2)

    def _on_joints(self, msg: JointState) -> None:
        for i, name in enumerate(msg.name):
            if i >= len(msg.position):
                break
            if name == "trimmer_arm_left_hinge":
                self.arm_l = msg.position[i]
            elif name == "trimmer_arm_right_hinge":
                self.arm_r = msg.position[i]

    # ------------------------------------------------------------------
    def pose(self):
        with self._lock:
            return self._gt

    def rotor_edge(self, side: int) -> float:
        """MÉP NGOÀI rotor cách tim robot (m), theo detent đang dùng."""
        return side * self.rotor_edge_cut

    def rotor_lateral(self, side: int) -> float:
        """Giữ tên cũ cho tương thích: trả về mép rotor (không phải tâm)."""
        return self.rotor_edge(side)

    def run(self) -> int:
        self.get_logger().info("chờ ground truth ...")
        t0 = time.time()
        while rclpy.ok() and self.pose() is None and time.time() - t0 < 15:
            rclpy.spin_once(self, timeout_sec=0.1)
        if self.pose() is None:
            self.get_logger().error("không có ground truth (mô phỏng chưa chạy?)")
            return 1

        x0, y0, yaw0 = self.pose()
        target_y = self.aisle_y + self.offset
        self.get_logger().info(
            f"chạy dọc luống tại y={target_y:.2f} (lối đi {self.aisle_y:.2f} + "
            f"lệch {self.offset:+.2f}), hàng cây cần cắt gốc ở y={self.row_y:.2f}")

        min_clear = {+1: 9e9, -1: 9e9}
        max_y_err = 0.0
        contacts = 0
        cmd = Twist()
        cmd.linear.x = self.speed
        travelled = 0.0
        while rclpy.ok() and travelled < self.distance:
            rclpy.spin_once(self, timeout_sec=0.02)
            p = self.pose()
            if p is None:
                continue
            if self._gt_z is not None and self._gt_z < -0.40:
                print(f"\\n  DỪNG: robot RƠI xuống mương (z={self._gt_z:.2f} m) — số đo không hợp lệ")
                self.pub.publish(Twist()); return 4
            # giữ y bằng P đơn giản
            err = target_y - p[1]
            cmd.angular.z = max(-0.25, min(0.25, 1.2 * err))
            self.pub.publish(cmd)
            travelled = p[0] - x0
            max_y_err = max(max_y_err, abs(err))
            for side in (+1, -1):
                # MÉP rotor (đã gồm bán kính đĩa) chiếu theo hướng ngang
                edge_y = p[1] + self.rotor_edge(side) * math.cos(p[2])
                clear = abs(edge_y - self.row_y) - TRUNK_R
                min_clear[side] = min(min_clear[side], clear)
                if clear <= 0:
                    contacts += 1
        self.pub.publish(Twist())

        print()
        print("=" * 70)
        print("  KẾT QUẢ ĐO MODULE CẮT GỐC")
        print("=" * 70)
        for side, name in ((+1, "trái"), (-1, "phải")):
            c = min_clear[side]
            status = "CHẠM THÂN" if c <= 0 else "an toàn (không cắt vào thân)"
            print(f"  rotor {name:5s}: mép rotor gần thân nhất {c * 100:+7.1f} cm"
                  f"  -> {status}")
        print(f"  độ lệch ngang lớn nhất so với tim lối đi: {max_y_err * 100:.1f} cm")
        print(f"  số lần chạm thân: {contacts}")
        print(f"  quãng chạy: {travelled:.2f} m")
        print()
        return 0 if contacts == 0 else 2


def main(argv=None) -> int:
    rclpy.init(args=argv)
    node = TrimmerTest()
    try:
        code = node.run()
    finally:
        node.pub.publish(Twist())
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    return code


if __name__ == "__main__":
    sys.exit(main())
