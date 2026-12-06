#!/usr/bin/env python3
"""mow_mission — robot cắt cỏ chạy tuần tự nhiều luống (boustrophedon).

Trình tự cho mỗi luống:
    RUN      chạy dọc luống, bám tim lối đi, module cắt BẬT
    HEADLAND chạy thêm một đoạn ra khỏi hàng cây (đầu bờ)
    GOTO     bám điểm để chuyển sang luống kế (pure pursuit)
    TURN     quay về hướng chạy của luống mới
    ALIGN    căn lại tim luống (nếu còn lệch)
    (lặp lại, chiều ngược lại — luống 1 đi +X, luống 2 đi -X)

    Module cắt chỉ chạy khi RUN; lúc quay đầu thì tắt và nâng tay cắt lên.

VỀ NGUỒN TOẠ ĐỘ — đây là điểm quan trọng nhất của file này:

    Robot 6 bánh kiểu skid-steer KHÔNG thể tin /odom khi quay: bánh phải trượt
    ngang nên odom báo quá góc quay thật. Đo trên máy này: quay tại chỗ làm
    odom báo quá ~27% (turn_slip ≈ 1.27). Dùng odom để điều khiển sẽ lệch dần
    và cuối cùng robot lao vào gốc cây.

    Vì vậy node ưu tiên dùng GROUND TRUTH lấy từ Gazebo
    (/world/garden_beds_world/pose/info, bridge sang TFMessage). Khi có nó thì
    điều khiển chính xác tuyệt đối; chỉ khi không có mới quay về odom + hệ số
    bù trượt.

Dùng:
    ros2 run claw_robot_description mow_mission
    ros2 run claw_robot_description mow_mission --ros-args \
        -p aisles:="[0.0, 3.0]" -p row_length:=21.0 -p speed:=0.8
"""
from __future__ import annotations

import math
import sys
import threading
import time
from typing import Any

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from std_msgs.msg import Float64


def wrap(a: float) -> float:
    while a > math.pi:
        a -= 2.0 * math.pi
    while a < -math.pi:
        a += 2.0 * math.pi
    return a


def yaw_of(q) -> float:
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y),
                      1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class MowMission(Node):
    def __init__(self) -> None:
        super().__init__("mow_mission")

        self.declare_parameter("aisles", [0.0, 3.0])
        self.declare_parameter("row_length", 21.0)
        self.declare_parameter("headland", 2.5)
        self.declare_parameter("speed", 0.8)
        self.declare_parameter("turn_speed", 0.35)
        self.declare_parameter("k_yaw", 2.0)
        self.declare_parameter("k_y", 1.5)
        self.declare_parameter("yaw_tol", 0.05)
        self.declare_parameter("y_tol", 0.06)
        self.declare_parameter("turn_slip", 1.27)
        self.declare_parameter("blade_vel", 40.0)
        self.declare_parameter("rotor_vel", 60.0)
        self.declare_parameter("arm_work", 0.35)
        self.declare_parameter("timeout", 1800.0)
        # Sau khi cắt hết các luống, tự quay về đúng chỗ xuất phát
        self.declare_parameter("return_home", True)
        # Mỗi công đoạn không được kéo dài quá số giây MÔ PHỎNG này. Chốt an
        # toàn: nếu bộ điều khiển rơi vào vòng lặp (đã từng xảy ra — pure
        # pursuit bị kẹp omega làm robot quay vòng và trôi khỏi vườn) thì node
        # dừng ngay và báo rõ, thay vì chạy lung tung.
        self.declare_parameter("stage_timeout", 150.0)
        # Dịch ngang mỗi lượt về phía hàng cây để lưỡi cắt SÁT thân (m).
        #
        # GIÁ TRỊ NÀY PHỤ THUỘC THIẾT KẾ TAY CẮT:
        #   · thiết kế CŨ (tay xoay, mép rotor 0.465 m): cần 0.11 m
        #   · thiết kế MỚI (rev 184d1690, tay lồng 3 detent, mép rotor 0.640 m
        #     ở detent "cắt"): chỉ cần 0.05 m để mép rotor chạm mặt thân cây
        #     (0.690 m). Đặt 0.11 m sẽ ĐÂM vào thân 6 cm.
        self.declare_parameter("trim_offset", 0.05)
        # ---- mô hình pin (không phải CAD: đây là mô phỏng năng lượng) ----
        self.declare_parameter("pack_wh", 960.0)      # dung lượng pack (Wh)
        self.declare_parameter("soc_start", 100.0)    # %
        self.declare_parameter("soc_stop", 15.0)      # % -> quay về sạc
        self.declare_parameter("p_idle_w", 15.0)      # điện tử, cảm biến
        self.declare_parameter("p_drive_w", 300.0)    # 2 motor truyền động
        self.declare_parameter("p_mower_w", 600.0)    # 3 motor cắt
        # Phát hiện KẸT: đang ra lệnh chạy mà vị trí không đổi quá stall_timeout giây
        self.declare_parameter("stall_timeout", 15.0)
        self.declare_parameter("stall_move", 0.06)     # m
        self.declare_parameter("stall_yaw", 0.12)      # rad
        self.declare_parameter("ground_truth_topic",
                               "/world/garden_beds_world/pose/info")

        gp = self.get_parameter
        self.aisles = [float(v) for v in gp("aisles").value]
        self.row_length = float(gp("row_length").value)
        self.headland = float(gp("headland").value)
        self.speed = float(gp("speed").value)
        self.turn_speed = float(gp("turn_speed").value)
        self.k_yaw = float(gp("k_yaw").value)
        self.k_y = float(gp("k_y").value)
        self.yaw_tol = float(gp("yaw_tol").value)
        self.y_tol = float(gp("y_tol").value)
        self.turn_slip = float(gp("turn_slip").value)
        self.blade_vel = float(gp("blade_vel").value)
        self.rotor_vel = float(gp("rotor_vel").value)
        self.arm_work = float(gp("arm_work").value)
        self.timeout = float(gp("timeout").value)
        self.return_home = bool(gp("return_home").value)
        self.stage_timeout = float(gp("stage_timeout").value)
        self.trim_offset = float(gp("trim_offset").value)
        self.pack_wh = float(gp("pack_wh").value)
        self.soc_start = float(gp("soc_start").value)
        self.soc_stop = float(gp("soc_stop").value)
        self.p_idle_w = float(gp("p_idle_w").value)
        self.p_drive_w = float(gp("p_drive_w").value)
        self.p_mower_w = float(gp("p_mower_w").value)
        self.stall_timeout = float(gp("stall_timeout").value)
        self.stall_move = float(gp("stall_move").value)
        self.stall_yaw = float(gp("stall_yaw").value)
        gt_topic = str(gp("ground_truth_topic").value)

        # ---- giao tiếp ----
        self.pub_cmd = self.create_publisher(Twist, "/cmd_vel", 10)
        self.pub_blade = self.create_publisher(Float64, "/blade_spin/cmd_vel", 10)
        self.pub_rotor_l = self.create_publisher(Float64, "/trimmer_rotor_left/cmd_vel", 10)
        self.pub_rotor_r = self.create_publisher(Float64, "/trimmer_rotor_right/cmd_vel", 10)
        self.pub_arm_l = self.create_publisher(Float64, "/trimmer_arm_left/cmd_pos", 10)
        self.pub_arm_r = self.create_publisher(Float64, "/trimmer_arm_right/cmd_pos", 10)

        self.create_subscription(Odometry, "/odom", self.on_odom, 10)
        # Ground truth: đọc thẳng topic gz bằng gz-transport (xem _gt_thread)
        self._gt = None
        self._gt_lock = threading.Lock()
        self._gt_stamp = 0.0
        self._gt_z = None
        self._gt_ok = False
        threading.Thread(target=self._gt_thread, args=(gt_topic,), daemon=True).start()
        self.create_timer(0.05, self.loop)

        # ---- odom ----
        self.odo_x = self.odo_y = self.odo_yaw = None
        self.odo_yaw_cont = 0.0
        self.prev_odo_yaw = None

        # ---- ground truth ----
        self.gt_x = self.gt_y = self.gt_yaw = None
        self.gt_seen = False

        # ---- trạng thái điều khiển ----
        self.x = self.y = self.yaw = None      # ước lượng tốt nhất đang dùng
        self.x0 = self.y0 = self.yaw0 = None
        self.stages = self.build_stages()
        self.idx = -1
        self.stage: dict[str, Any] = {}
        self.done = False
        self.exit_code = 0
        self.mowers_on = False
        self.t0 = self.get_clock().now().nanoseconds
        self.last_log = 0
        self.warned_no_odom = False
        # vị trí xuất phát để quay về cuối mission
        self.home = None
        self.home_done = False
        # mốc x tuyệt đối của mỗi luống (đặt khi biết vị trí đầu)
        self.row_x_start = None
        # ---- pin ----
        self.soc = self.soc_start
        self.e_used_wh = 0.0
        self._last_e_t = None
        self._t_first = None
        self._last_soc_log = 0.0
        self.mow_dist = 0.0
        self._last_xy = None
        self.row_x_end = None
        # theo dõi tiến độ để phát hiện kẹt sớm
        self._ref = None
        self._ref_t = 0
        self._stall_warned = False

        self.get_logger().info(
            f"mow_mission: {len(self.aisles)} luống tại y={self.aisles}, "
            f"{self.row_length} m/luống, {self.speed} m/s — "
            f"nguồn toạ độ: ground truth nếu có, không thì odom"
        )

    # ==================================================================
    def build_stages(self) -> list[dict[str, Any]]:
        """Lịch cắt: MỖI LỐI ĐI 2 LƯỢT, mỗi lượt dí về một hàng cây.

        VÌ SAO 2 LƯỢT:
          Robot có 2 module cắt gốc ở hai bên, nhưng lối đi chỉ rộng 1.38 m còn
          robot 0.94 m. Đứng giữa lối thì MỖI bên còn cách thân cây ~16-22 cm
          (chưa tới gốc). Muốn lưỡi cắt sát thân thì phải dí robot về phía hàng
          cây đó. Một lượt chỉ dí được một bên, nên phải đi 2 lượt:
            lượt A: y = lối + offset, chạy +X  -> cắt hàng phía +y
            lượt B: y = lối - offset, chạy -X  -> cắt hàng phía -y
          Nhờ vậy cả hai hàng cây của lối đều được cắt sát gốc, và robot kết
          thúc lượt B đúng tại đầu xuất phát (đi về là xong).
        """
        st: list[dict[str, Any]] = []
        off = self.trim_offset
        for i, y in enumerate(self.aisles):
            st.append({"type": "run", "y": y + off, "dir": 1, "target_yaw": 0.0,
                       "label": f"lối {i + 1}A: cắt hàng +y (tim lối {y:.2f}, "
                                f"dí {off:+.2f})"})
            if off > 0.0:
                st.append({"type": "goto", "rel_x": 0.0, "y": y - off,
                           "label": f"dịch sang lượt {i + 1}B"})
            st.append({"type": "run", "y": y - off, "dir": -1,
                       "target_yaw": math.pi,
                       "label": f"lối {i + 1}B: cắt hàng -y (tim lối {y:.2f}, "
                                f"dí {-off:+.2f})"})
            if i < len(self.aisles) - 1:
                ny = self.aisles[i + 1]
                st.append({"type": "goto", "rel_x": 0.0, "y": ny + off,
                           "label": f"chuyển sang lối y={ny:+.2f}"})
                st.append({"type": "align", "y": ny + off, "target_yaw": 0.0,
                           "label": f"căn lại tim lối y={ny:+.2f}"})
        return st
        return st

    # ==================================================================
    def on_odom(self, msg: Odometry) -> None:
        p = msg.pose.pose.position
        yaw = yaw_of(msg.pose.pose.orientation)
        if self.prev_odo_yaw is not None:
            self.odo_yaw_cont += wrap(yaw - self.prev_odo_yaw)
        self.prev_odo_yaw = yaw
        self.odo_x, self.odo_y, self.odo_yaw = p.x, p.y, yaw

    def _gt_thread(self, topic: str) -> None:
        """Đọc pose THẬT của claw_robot thẳng từ Gazebo bằng gz-transport.

        ros_gz_bridge làm mất tên entity khi map Pose_V -> TFMessage (mọi
        child_frame_id đều rỗng) nên không dùng bridge được. Ở đây dùng binding
        Python của gz-transport. Máy không có binding thì node tự về /odom.
        """
        try:
            import gz.transport13 as gz_transport
            from gz.msgs10.pose_v_pb2 import Pose_V  # type: ignore
        except Exception as exc:
            self.get_logger().warn(
                f"không có gz-transport Python ({exc}) — điều khiển bằng /odom")
            return

        node = gz_transport.Node()

        def cb(msg) -> None:
            for p in msg.pose:
                if p.name == "claw_robot":
                    with self._gt_lock:
                        self._gt_z = p.position.z
                        self._gt = (p.position.x, p.position.y,
                                    p.orientation.x, p.orientation.y,
                                    p.orientation.z, p.orientation.w)
                        self._gt_stamp = time.monotonic()
                    if not self._gt_ok:
                        self._gt_ok = True
                        self.get_logger().info(f"ground truth: đọc từ {topic}")
                    return

        node.subscribe(Pose_V, topic, cb)
        while rclpy.ok():
            time.sleep(0.2)

    # ==================================================================
    def update_pose(self) -> bool:
        """Chọn nguồn toạ độ tốt nhất. Trả về True nếu đã có."""
        with self._gt_lock:
            gt = self._gt
            fresh = gt is not None and (time.monotonic() - self._gt_stamp) < 1.0
        if fresh:
            self.x, self.y = gt[0], gt[1]
            qx, qy, qz, qw = gt[2], gt[3], gt[4], gt[5]
            self.yaw = math.atan2(2.0 * (qw * qz + qx * qy),
                                  1.0 - 2.0 * (qy * qy + qz * qz))
            self.gt_seen = True
        elif self.odo_x is not None:
            self.x, self.y = self.odo_x, self.odo_y
            # bù trượt quay cho odom (chỉ dùng khi không có ground truth)
            self.yaw = wrap(self.odo_yaw_cont / self.turn_slip)
        else:
            return False

        if self.x0 is None:
            self.x0, self.y0, self.yaw0 = self.x, self.y, self.yaw
            self.home = (self.x, self.y, self.yaw)
            self.row_x_start = self.x
            self.row_x_end = self.x + self.row_length
            self.get_logger().info(
                f"vị trí đầu: x={self.x:+.2f} y={self.y:+.2f} yaw={self.yaw:+.3f}")
        return True

    # ==================================================================
    def mowers(self, on: bool) -> None:
        if on == self.mowers_on:
            return
        self.mowers_on = on
        b = Float64(); b.data = self.blade_vel if on else 0.0
        rl = Float64(); rl.data = self.rotor_vel if on else 0.0
        rr = Float64(); rr.data = -self.rotor_vel if on else 0.0
        al = Float64(); al.data = self.arm_work if on else 0.0
        ar = Float64(); ar.data = -self.arm_work if on else 0.0
        for _ in range(3):
            self.pub_blade.publish(b)
            self.pub_rotor_l.publish(rl)
            self.pub_rotor_r.publish(rr)
            self.pub_arm_l.publish(al)
            self.pub_arm_r.publish(ar)
        self.get_logger().info("module cắt: " + ("BẬT + hạ tay cắt" if on else "TẮT + nâng tay"))

    def enter_stage(self, k: int) -> None:
        self.idx = k
        self.stage = self.stages[k]
        self.stage["_start"] = (self.x, self.y, self.yaw)
        self.stage["_t0"] = self.get_clock().now().nanoseconds / 1e9
        if self.stage["type"] == "goto":
            # đích X: tuyệt đối nếu có "abs_x", ngược lại tính từ vị trí hiện tại
            if "abs_x" in self.stage:
                self.stage["x"] = self.stage["abs_x"]
            else:
                self.stage["x"] = self.x + self.stage["rel_x"]
        self.get_logger().info(f"[{k + 1}/{len(self.stages)}] {self.stage['label']}")
        self.mowers(self.stage["type"] == "run")

    def _stall_check(self, now_ns: int) -> None:
        """Phát hiện KẸT thay vì chờ hết timeout.

        Nếu đang ra lệnh chạy/xoay mà (vị trí, hướng) không đổi quá ngưỡng trong
        `stall_timeout` giây thì kết luận robot bị chặn (đâm mô đất/gốc cây) và
        kết thúc ngay với mã 2, kèm toạ độ chính xác. Nhờ vậy test không bao giờ
        phải "treo" 15 phút mới biết là hỏng.
        """
        pos = (self.x, self.y, self.yaw)
        if self._ref is None:
            self._ref, self._ref_t = pos, now_ns
            return
        moved = math.hypot(pos[0] - self._ref[0], pos[1] - self._ref[1])
        turned = abs(wrap(pos[2] - self._ref[2]))
        if moved > self.stall_move or turned > self.stall_yaw:
            self._ref, self._ref_t = pos, now_ns
            self._stall_warned = False
            return
        idle = (now_ns - self._ref_t) / 1e9
        if idle > self.stall_timeout:
            self.finish(2,
                        f"KẸT tại x={self.x:+.2f} y={self.y:+.2f} yaw={self.yaw:+.2f} "
                        f"trong công đoạn [{self.idx + 1}/{len(self.stages)}] {self.stage['label']} "
                        f"— không nhích {self.stall_move} m trong {idle:.0f} s")
        elif idle > self.stall_timeout * 0.5 and not self._stall_warned:
            self._stall_warned = True
            self.get_logger().warn(
                f"có vẻ đang kẹt: {idle:.0f} s không dịch chuyển "
                f"(x={self.x:+.2f} y={self.y:+.2f}, {self.stage['label']})")

    def finish(self, code: int, reason: str) -> None:

        self.pub_cmd.publish(Twist())
        self.mowers(False)
        self.done = True
        self.exit_code = code
        if self.home is not None and self.x is not None:
            hx, hy, hyaw = self.home
            derr = math.hypot(self.x - hx, self.y - hy)
            yerr = abs(wrap(self.yaw - hyaw))
            self.get_logger().info(
                f"so với vị trí xuất phát: lệch {derr * 100:.1f} cm, " 
                f"lệch hướng {math.degrees(yerr):.1f}°")
        # ---- TỔNG KẾT PIN: trả lời trực tiếp "được mấy giờ?" ----
        if self._last_xy is not None:
            self.mow_dist += math.hypot(self.x - self._last_xy[0],
                                        self.y - self._last_xy[1])
        avg_p = (self.e_used_wh / max(1e-6, self.mow_dist)) if self.mow_dist > 0 else 0.0
        self.get_logger().info(f"KẾT THÚC: {reason}")
        self.get_logger().info(
            f"PIN: dùng {self.e_used_wh:.2f} Wh cho {self.mow_dist:.1f} m "
            f"({avg_p * 1000:.1f} Wh/km), còn SOC {self.soc:.1f}%")
        if self.mow_dist > 1.0:
            usable_wh = self.pack_wh * (self.soc_start - self.soc_stop) / 100.0
            wh_per_m = self.e_used_wh / self.mow_dist
            if wh_per_m > 0:
                metres = usable_wh / wh_per_m
                # Thời gian phải suy từ CÔNG SUẤT TRUNG BÌNH ĐO ĐƯỢC, không phải
                # từ tốc độ lệnh: mission có nhiều lúc quay/chuyển với tốc độ
                # thấp, chia cho tốc độ lệnh sẽ cho thời lượng sai nhiều lần.
                elapsed_h = 0.0
                if self._t_first is not None and self._last_e_t is not None:
                    elapsed_h = max(1e-6, (self._last_e_t - self._t_first) / 3600.0)
                p_avg_w = self.e_used_wh / elapsed_h if elapsed_h > 0 else 0.0
                hours = (usable_wh / p_avg_w) if p_avg_w > 1.0 else 0.0
                self.get_logger().info(
                    f"PIN: công suất trung bình {p_avg_w:.0f} W trong "
                    f"{elapsed_h * 60:.1f} phút mô phỏng")
                self.get_logger().info(
                    f"ƯỚC TÍNH: pack {self.pack_wh:.0f} Wh dùng được "
                    f"{usable_wh:.0f} Wh -> cắt được {metres:.0f} m "
                    f"≈ {hours * 60:.0f} phút chạy liên tục")
                if hours >= 2.0:
                    self.get_logger().info(
                        f"ĐẠT yêu cầu >= 2 h (ước tính {hours:.2f} h)")
                else:
                    frac = max(1e-6, (self.soc_start - self.soc_stop) / 100.0)
                    need_wh = wh_per_m * self.speed * 3600.0 * 2.0 / frac
                    self.get_logger().warn(
                        f"CHƯA ĐẠT 2 h (ước tính {hours:.2f} h) — cần pack "
                        f">= {need_wh:.0f} Wh")

    def hold(self, y_target: float, yaw_target: float, v: float) -> Twist:
        """Bám tim lối đi + giữ hướng chạy.

        TẠI SAO KHÔNG CỘNG THẲNG SAI SỐ NGANG VÀO OMEGA:
        cách cũ omega = k_yaw*err_yaw - k_y*err_y. Khi lệch tim 1 m (hay xảy ra
        sau khi chuyển luống), số hạng ngang đủ lớn để omega bão hoà -> robot
        XOAY NGANG gần 90°, chạy song song hàng cây rồi đâm vào gốc cây thứ 3
        của luống. Đây đúng là lỗi đã thấy trong thực tế.

        Cách đúng: dựng vector hướng đi = vector chạy + độ lệch ngang ĐÃ GIỚI
        HẠN, rồi bám hướng đó. Góc lệch tối đa chỉ ~27° nên robot luôn tiến về
        phía trước, sai số ngang được sửa dần (converging) thay vì xoay ngang.
        """
        err_y = self.y - y_target
        # vector đơn vị theo hướng chạy
        tx, ty = math.cos(yaw_target), math.sin(yaw_target)
        # SỬA LỖI DẤU: phải hiệu chỉnh theo trục Y CỦA THẾ GIỚI, không phải theo
        # pháp tuyến thân robot. Bản cũ dùng pháp tuyến (-sin, cos): đúng cho
        # luống chạy +X nhưng NGƯỢC DẤU cho luống chạy -X, nên robot tự đẩy ra
        # xa tim luống cho tới khi chạm hàng cây (luống 1 đúng, luống 2 trôi).
        # Giới hạn tan(góc) trong [-0.5, 0.5] (~27°).
        lat = max(-0.5, min(0.5, -1.6 * err_y))
        desired = math.atan2(ty + lat, tx)

        err_yaw = wrap(desired - self.yaw)
        cmd = Twist()
        # chậm lại khi lệch nhiều để kịp bám lại tim luống
        cmd.linear.x = v * max(0.45, 1.0 - 0.5 * abs(err_y))
        cmd.angular.z = max(-0.9, min(0.9, 2.0 * err_yaw))
        return cmd

    # ==================================================================
    def loop(self) -> None:
        if self.done:
            return

        now = self.get_clock().now().nanoseconds
        if (now - self.t0) / 1e9 > self.timeout:
            self.finish(1, f"quá thời gian {self.timeout:.0f} s")
            return

        if not self.update_pose():
            if (now - self.t0) / 1e9 > 30 and not self.warned_no_odom:
                self.warned_no_odom = True
                self.get_logger().error("chưa có toạ độ — mô phỏng chưa chạy?")
            return

        if self.idx < 0:
            self.enter_stage(0)
            return

        # PHÁT HIỆN RƠI XUỐNG MƯƠNG: đáy mương ở z ≈ -0.8 nên z < -0.4 là đã
        # rơi. Dừng ngay và báo toạ độ, không để robot nằm dưới mương.
        if self._gt_z is not None and self._gt_z < -0.40:
            self.finish(4, "robot RƠI xuống mương "
                           f"(z={self._gt_z:.2f} m) tại "
                           f"x={self.x:+.2f} y={self.y:+.2f}")
            return

        st = self.stage
        typ = st["type"]

        # CHỐT THỜI GIAN mỗi công đoạn: nếu vượt stage_timeout (giây mô phỏng)
        # thì dừng hẳn mission và báo toạ độ, thay vì để bộ điều khiển chạy
        # vòng và trôi khỏi vườn.
        t0 = st.get("_t0")
        if t0 is not None and (now / 1e9 - t0) > self.stage_timeout:
            self.finish(
                3,
                f"công đoạn [{self.idx + 1}/{len(self.stages)}] {st['label']} "
                f"quá {self.stage_timeout:.0f} s mô phỏng "
                f"(x={self.x:+.2f} y={self.y:+.2f} yaw={self.yaw:+.2f}) — dừng an toàn")
            return
        cmd = Twist()

        if typ == "run":
            # CHỐT AN TOÀN: nếu hướng còn lệch nhiều so với hướng chạy luống thì
            # TUYỆT ĐỐI không lao đi — xoay chỉnh tại chỗ trước. Không có chốt
            # này, robot vào luống với hướng lệch ~90° sẽ chạy ngang và đâm vào
            # hàng cây (đúng triệu chứng gặp ở gốc cây thứ 3, luống 2).
            herr = wrap(st["target_yaw"] - self.yaw)
            if abs(herr) > 0.35:
                cmd.linear.x = 0.0
                cmd.angular.z = max(-self.turn_speed,
                                    min(self.turn_speed, 1.5 * herr))
                self.pub_cmd.publish(cmd)
                if now - self.last_log > 2_000_000_000:
                    self.last_log = now
                    self.get_logger().info(
                        f"{typ:8s} chờ đúng hướng: lệch {herr:+.2f} rad "
                        f"(x={self.x:+6.2f} y={self.y:+5.2f} yaw={self.yaw:+.2f})")
                return

            # Chạy luống theo MỐC X TUYỆT ĐỐI, không theo quãng đường.
            #
            # Vì sao: nếu tính quãng đường thì điểm kết thúc mỗi luống trôi theo
            # chỗ xuất phát của luống đó -> đầu bờ không cố định -> lúc chuyển
            # luống robot có thể vẫn nằm trong dải tán cây và bị chặn (đã gặp).
            # Dùng mốc tuyệt đối thì mỗi luống luôn kết thúc đúng row_x_end
            # (hoặc row_x_start), nên đầu bờ luôn ở cùng một chỗ.
            if st["dir"] > 0:
                remaining = self.row_x_end - self.x
            else:
                remaining = self.x - self.row_x_start
            if remaining <= 0:
                self.advance()
                return
            v = self.speed if remaining > 1.5 else max(0.15, self.speed * remaining / 1.5)
            cmd = self.hold(st["y"], st["target_yaw"], v)

        elif typ == "headland":
            sx, sy = st["_start"][0], st["_start"][1]
            gone = math.hypot(self.x - sx, self.y - sy)
            if gone >= st["distance"]:
                self.advance()
                return
            cmd = self.hold(self.y, self.yaw, self.speed * 0.7)

        elif typ == "shift":
            sy = st["_start"][1]
            moved = abs(self.y - sy)
            if moved >= st["distance"] - self.y_tol:
                self.advance()
                return
            remaining = st["distance"] - moved
            base = self.speed * 0.6
            v = base if remaining > 0.6 else max(0.12, base * remaining / 0.6)
            cmd = self.hold(self.y, st["target_yaw"], v)

        elif typ == "align":
            # Căn lại tim luống: nếu lệch ngang, quay 90°, đi ngang cho hết lệch,
            # rồi quay lại hướng chạy luống. Xong mới sang stage kế.
            err_y = self.y - st["y"]
            # Ngưỡng phải RỘNG hơn y_tol: nếu để sát (0.06) thì khi sai số đúng
            # bằng ngưỡng, node nhảy qua lại giữa "căn ngang" và "quay về hướng" mãi.
            if abs(err_y) <= 0.08:
                err_yaw = wrap(st["target_yaw"] - self.yaw)
                if abs(err_yaw) <= self.yaw_tol:
                    self.advance()
                    return
                # Xoay theo kiểu VỪA LĂN VỪA XOAY (ít trượt) hay XOAY TẠI CHỖ?
                #
                # · Khi đang ở trong lối (cần giữ vị trí ngang) dùng lăn 0.10 m/s.
                # · Khi đã về ĐÚNG điểm xuất phát thì phải XOAY TẠI CHỖ: lăn
                #   trong lúc xoay π sẽ đẩy robot đi ~1.2 m khỏi đích.
                if st.get("roll", True):
                    cmd.linear.x = 0.10
                    cmd.angular.z = max(-self.turn_speed,
                                        min(self.turn_speed, 1.5 * err_yaw))
                else:
                    cmd.linear.x = 0.0
                    cmd.angular.z = max(-0.25, min(0.25, 1.2 * err_yaw))
            else:
                # err_y > 0 (đang ở phía +y so với tim) -> phải đi về phía -y
                want = -1.0 if err_y > 0 else 1.0
                lat_yaw = want * math.pi / 2
                err_yaw = wrap(lat_yaw - self.yaw)
                if abs(err_yaw) > 0.10:
                    cmd.linear.x = 0.10
                    cmd.angular.z = max(-self.turn_speed,
                                        min(self.turn_speed, 1.5 * err_yaw))
                else:
                    # lối đi 1.5 m chỉ còn lề ±0.22 m -> đi ngang phải CHẬM
                    v = min(0.18, 0.10 + 0.5 * abs(err_y))
                    cmd = self.hold(self.y, lat_yaw, v)

        elif typ == "goto":
            # ĐI TỚI MỘT ĐIỂM theo 2 pha: quay tại chỗ cho đúng hướng RỒI mới
            # đi thẳng.
            #
            # KHÔNG dùng pure-pursuit một pha (dxem lịch sử): khi điểm đích nằm
            # trong vòng quay nhỏ nhất (bán kính v/omega_max ≈ 0.78 m), robot
            # quay vòng mãi không bao giờ tới và trôi ra khỏi vườn — đã gặp
            # đúng lỗi này: robot lạc tới y = +54 rồi lăn xuống.
            dx = st["x"] - self.x
            dy = st["y"] - self.y
            dist = math.hypot(dx, dy)
            if dist <= 0.20:
                self.advance()
                return
            desired = math.atan2(dy, dx)
            err = wrap(desired - self.yaw)
            if abs(err) > 0.30:
                # pha 1: xoay tại chỗ, chậm để bánh ít trượt
                cmd.linear.x = 0.0
                cmd.angular.z = max(-0.40, min(0.40, 1.2 * err))
            else:
                # pha 2: đi thẳng tới đích, chậm dần khi gần.
                # Nếu chủ yếu là ĐI NGANG (chuyển lối đi) thì phải chậm hơn: với
                # khoảng cách luống 1.5 m, lề an toàn chỉ ±0.22 m.
                vcap = 0.20 if abs(dy) > 2.0 * abs(dx) else self.speed * 0.6
                cmd.linear.x = max(0.10, min(vcap, 0.10 + 1.2 * dist))
                cmd.angular.z = max(-0.60, min(0.60, 2.0 * err))

        elif typ == "turn":
            err = wrap(st["target_yaw"] - self.yaw)
            if abs(err) <= self.yaw_tol:
                self.advance()
                return
            cmd.linear.x = 0.0
            cmd.angular.z = max(-self.turn_speed, min(self.turn_speed, 1.5 * err))

        self.pub_cmd.publish(cmd)

        # ---- MÔ HÌNH PIN: tích phân công suất theo GIÂY MÔ PHỎNG ----
        # Đây là mô phỏng năng lượng (không phải CAD). Công suất lấy từ tham số:
        #   P = idle + drive (khi đang ra lệnh chạy/xoay) + mower (khi module cắt BẬT)
        now_s = now / 1e9
        if self._last_e_t is None:
            self._last_e_t = now_s
            self._t_first = now_s
        dt = now_s - self._last_e_t
        self._last_e_t = now_s
        if 0.0 < dt < 1.0:
            p = self.p_idle_w
            if abs(cmd.linear.x) > 0.05 or abs(cmd.angular.z) > 0.05:
                p += self.p_drive_w
            if self.mowers_on:
                p += self.p_mower_w
            self.e_used_wh += p * dt / 3600.0
            self.soc = self.soc_start - self.e_used_wh / self.pack_wh * 100.0
            if self._last_xy is not None:
                self.mow_dist += math.hypot(self.x - self._last_xy[0],
                                            self.y - self._last_xy[1])
            self._last_xy = (self.x, self.y)
            if now_s - self._last_soc_log > 30.0:
                self._last_soc_log = now_s
                self.get_logger().info(
                    f"PIN: SOC={self.soc:5.1f}%  đã dùng {self.e_used_wh:7.2f} Wh  "
                    f"quãng {self.mow_dist:6.1f} m  "
                    f"({self.e_used_wh / max(0.1, self.mow_dist) * 1000:5.1f} Wh/km)")
            if self.soc <= self.soc_stop:
                self.finish(5, f"PIN THẤP {self.soc:.1f}% (ngưỡng "
                               f"{self.soc_stop:.0f}%) — dừng để về sạc")
                return

        if now - self.last_log > 2_000_000_000:
            self.last_log = now
            self.get_logger().info(
                f"{typ:8s} x={self.x:+6.2f} y={self.y:+5.2f} yaw={self.yaw:+.2f} "
                f"v={cmd.linear.x:.2f} omega={cmd.angular.z:+.2f} "
                f"cắt={'ON' if self.mowers_on else 'off'} "
                f"[{'GT' if self.gt_seen else 'odom'}]")

    def advance(self) -> None:
        if self.idx + 1 >= len(self.stages):
            if self.return_home and not self.home_done and self.home is not None:
                # Quay về ĐÚNG chỗ xuất phát: bám điểm tới (x0, y0) rồi xoay
                # lại đúng hướng ban đầu. Dùng ground truth nên sai số cuối
                # cùng đo được chính xác và in ra khi kết thúc.
                hx, hy, hyaw = self.home
                self.home_done = True
                # KHÔNG đi thẳng từ luống cuối về nhà: hàng cây là dải va chạm
                # liên tục, đi thẳng sẽ bị chặn (đã gặp: robot kẹt ở y=26.6 và
                # hết thời gian). Phải đi VÒNG QUA ĐẦU BỜ:
                #   1) ra đầu bờ gần nhất (theo trục X)
                #   2) đi dọc đầu bờ tới hàng y của vị trí xuất phát
                #   3) vào lại đúng vị trí xuất phát
                #   4) xoay lại đúng hướng ban đầu
                mid_x = (self.row_x_start + self.row_x_end) / 2.0
                if self.x >= mid_x:
                    hl_x = self.row_x_end + self.headland
                else:
                    hl_x = self.row_x_start - self.headland
                self.stages.append({"type": "goto", "abs_x": hl_x, "y": self.y,
                                    "label": "ra đầu bờ để quay về"})
                self.stages.append({"type": "goto", "abs_x": hl_x, "y": hy,
                                    "label": "đi dọc đầu bờ về luống đầu"})
                self.stages.append({"type": "goto", "abs_x": hx, "y": hy,
                                    "label": "vào vị trí xuất phát"})
                self.stages.append({"type": "align", "y": hy,
                                    "target_yaw": hyaw, "roll": False,
                                    "label": "xoay lại hướng ban đầu"})
                self.enter_stage(self.idx + 1)
                return
            self.finish(0, f"xong {len(self.aisles)} luống")
            return
        self.enter_stage(self.idx + 1)


def main(argv=None) -> int:
    rclpy.init(args=argv)
    node = MowMission()
    try:
        while rclpy.ok() and not node.done:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        node.get_logger().warn("dừng bằng Ctrl-C")
    finally:
        node.pub_cmd.publish(Twist())
        node.mowers(False)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    return node.exit_code


if __name__ == "__main__":
    sys.exit(main())
