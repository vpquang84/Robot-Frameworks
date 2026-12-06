#!/usr/bin/env python3
"""battery_sim.py — mô phỏng PIN cho một ca làm việc (ví dụ 2 giờ).

VÌ SAO CẦN CÔNG CỤ NÀY
    Chạy 2 giờ MÔ PHỎNG trong Gazebo là bất khả thi: RTF ~0.3 nghĩa là 2 h mô
    phỏng cần ~6.7 h thực. Nhưng bài toán pin chỉ là tích phân công suất theo
    thời gian — không cần vật lý. Công cụ này tích phân với bước 1 giây, chạy
    xong trong <1 giây, nên trả lời được ngay: "với pack này có đạt 2 giờ không,
    nếu không thì cần bao nhiêu Wh?".

MÔ HÌNH
    P = p_idle + p_drive + p_mower
    - giai đoạn CẮT  (duty_mow): đủ 3 motor cắt, chạy ở speed
    - giai đoạn QUAY/CHUYỂN (1-duty_mow): chỉ 2 motor truyền động, chậm hơn
    SOC giảm theo năng lượng tiêu thụ; dừng khi SOC <= soc_stop.

DÙNG
    ros2 run claw_robot_description battery_sim
    ros2 run claw_robot_description battery_sim --ros-args \
        -p pack_wh:=960.0 -p hours:=2.0 -p p_mower_w:=600.0
"""
from __future__ import annotations

import sys

import rclpy
from rclpy.node import Node


class BatterySim(Node):
    def __init__(self) -> None:
        super().__init__("battery_sim")
        d = self.declare_parameter
        d("pack_wh", 960.0)          # dung lượng pack
        d("soc_start", 100.0)        # %
        d("soc_stop", 15.0)          # % ngưỡng quay về sạc
        d("p_idle_w", 15.0)          # điện tử + cảm biến
        d("p_drive_w", 300.0)        # 2 motor truyền động (khi di chuyển)
        d("p_mower_w", 600.0)        # 3 motor cắt (khi cắt)
        d("duty_mow", 0.85)          # tỉ lệ thời gian thực sự cắt cỏ
        d("speed", 1.0)              # m/s khi cắt
        d("turn_speed", 0.25)        # m/s hiệu dụng khi quay/chuyển
        d("hours", 2.0)              # ca làm việc cần kiểm tra
        gp = self.get_parameter
        self.pack = float(gp("pack_wh").value)
        self.soc_start = float(gp("soc_start").value)
        self.soc_stop = float(gp("soc_stop").value)
        self.p_idle = float(gp("p_idle_w").value)
        self.p_drive = float(gp("p_drive_w").value)
        self.p_mower = float(gp("p_mower_w").value)
        self.duty = float(gp("duty_mow").value)
        self.speed = float(gp("speed").value)
        self.turn_speed = float(gp("turn_speed").value)
        self.hours = float(gp("hours").value)

    def run(self) -> int:
        usable = self.pack * (self.soc_start - self.soc_stop) / 100.0
        p_mow = self.p_idle + self.p_drive + self.p_mower
        p_turn = self.p_idle + self.p_drive
        p_avg = self.duty * p_mow + (1 - self.duty) * p_turn

        print()
        print("=" * 72)
        print(f"  MÔ PHỎNG PIN — ca {self.hours:.1f} giờ")
        print("=" * 72)
        print(f"  pack {self.pack:.0f} Wh, dùng được {usable:.0f} Wh "
              f"(SOC {self.soc_start:.0f}% -> {self.soc_stop:.0f}%)")
        print(f"  công suất: cắt {p_mow:.0f} W, quay/chuyển {p_turn:.0f} W, "
              f"trung bình {p_avg:.0f} W (duty cắt {self.duty * 100:.0f}%)")
        print()
        print(f"  {'giờ':>6s} {'SOC %':>7s} {'quãng (m)':>11s} {'đã cắt (m)':>12s}")
        print("  " + "-" * 44)

        soc = self.soc_start
        e_used = 0.0
        dist = 0.0
        mowed = 0.0
        dead = None
        step = 1.0
        total_sec = int(self.hours * 3600)
        for s in range(total_sec):
            phase = (s % 100) / 100.0 < self.duty
            p = p_mow if phase else p_turn
            e_used += p * step / 3600.0
            d = self.speed * step if phase else self.turn_speed * step
            dist += d
            if phase:
                mowed += d
            soc = self.soc_start - e_used / self.pack * 100.0
            if soc <= self.soc_stop:
                dead = (s + 1) / 3600.0
                break
            if (s + 1) % 1800 == 0:      # in mỗi 30 phút
                print(f"  {((s + 1) / 3600):6.1f} {soc:7.1f} {dist:11.0f} {mowed:12.0f}")

        print()
        if dead is None:
            print(f"  KẾT LUẬN: ĐẠT — chạy đủ {self.hours:.1f} h, còn SOC {soc:.1f}%")
            print(f"            quãng {dist:.0f} m, trong đó cắt {mowed:.0f} m")
            extra = usable / p_avg * 3600 - self.hours * 3600
            print(f"            dư {extra / 3600:.2f} h trước khi chạm ngưỡng")
        else:
            need_wh = p_avg * self.hours / ((self.soc_start - self.soc_stop) / 100.0)
            print(f"  KẾT LUẬN: CHƯA ĐẠT — pin cạn sau {dead:.2f} h "
                  f"({dead * 60:.0f} phút), quãng {dist:.0f} m")
            print(f"            muốn đủ {self.hours:.1f} h cần pack "
                  f">= {need_wh:.0f} Wh")
            print(f"            hoặc giữ pack {self.pack:.0f} Wh thì giảm công suất "
                  f"cắt xuống <= {self.p_mower * (usable / p_avg / self.hours / 3600 - 1e-9) - self.p_idle - self.p_drive:.0f} W"
                  if False else
                  f"            hoặc giảm công suất cắt (hiện {self.p_mower:.0f} W) "
                  f"hoặc tăng duty cắt")
        print()
        return 0


def main(argv=None) -> int:
    rclpy.init(args=argv)
    node = BatterySim()
    try:
        return node.run()
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    sys.exit(main())
