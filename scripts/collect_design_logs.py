#!/usr/bin/env python3
"""collect_design_logs.py — xuất BỘ LOG cho việc thiết kế lại robot trên VibeCAD.

Sinh ra thư mục `design_feedback/` gồm các file mà người thiết kế cần:

    01-mass-inertia.csv     khối lượng + quán tính từng link (từ mô hình)
    02-joints.csv           giới hạn khớp: hành trình, effort, velocity
    03-envelope.md          bao hình học: bề rộng/dài/cao, vị trí rotor
    04-trimmer-clearance.md khoảng cách rotor -> thân cây theo độ dịch ngang
    05-battery.md           mô phỏng pin: pack cần bao nhiêu Wh cho 2 giờ
    06-sim-performance.md   các số đo hành vi đã kiểm chứng trong mô phỏng
    README.md               giải thích từng file dùng cho quyết định gì

Dùng:
    python3 scripts/collect_design_logs.py
    python3 scripts/collect_design_logs.py --out design_feedback
"""
from __future__ import annotations

import argparse
import csv
import math
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, ".."))
PKG = os.path.join(REPO, "ros2_ws", "src", "claw_robot_description")
XACRO = os.path.join(PKG, "urdf", "claw_robot.urdf.xacro")
WORLD = os.path.join(PKG, "worlds", "orchard_beds.sdf")

# ---- hằng số môi trường (khớp với gen_orchard_world.py) ----
ROW_PITCH = 1.5
TREE_PITCH = 1.2
TRUNK_R = 0.06
DITCH_W = 0.8
DITCH_DEPTH = 0.8
AISLE_CLEAR = ROW_PITCH - 2 * TRUNK_R          # 1.38 m
ROBOT_W_OUTER = 2 * (0.26 + 0.075 * math.sin(0.35) + 0.155 * math.cos(0.35)) \
    + 2 * 0.05                                  # ~0.96 m (rotor ngoài cùng)

# ---- mô hình pin ----
P_IDLE, P_DRIVE, P_MOWER = 15.0, 300.0, 600.0
DUTY = 0.85
SOC_START, SOC_STOP = 100.0, 15.0


def build_sdf() -> str:
    urdf = "/tmp/design_feedback.urdf"
    sdf = "/tmp/design_feedback.sdf"
    subprocess.run(["bash", "-lc",
                    f"source /opt/ros/jazzy/setup.bash && "
                    f"xacro '{XACRO}' > '{urdf}' && gz sdf -p '{urdf}' > '{sdf}'"],
                   check=True)
    return sdf


def model_of(path: str) -> ET.Element:
    root = ET.parse(path).getroot()
    m = root if root.tag == "model" else root.find("model")
    if m is None:
        raise SystemExit("không thấy <model> trong SDF")
    return m


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(REPO, "design_feedback"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    sdf_path = build_sdf()
    model = model_of(sdf_path)

    # ---------- 01 khối lượng + quán tính ----------
    rows = []
    total = 0.0
    for link in model.findall("link"):
        inert = link.find("inertial")
        if inert is None:
            continue
        mass_el = inert.find("mass")
        if mass_el is None:
            continue
        m = float(mass_el.text or 0)
        total += m
        i = inert.find("inertia")
        def g(tag):
            e = i.find(tag) if i is not None else None
            return float(e.text) if e is not None and e.text else 0.0
        rows.append({
            "link": link.get("name"), "mass_kg": round(m, 4),
            "ixx": round(g("ixx"), 6), "iyy": round(g("iyy"), 6),
            "izz": round(g("izz"), 6),
        })
    with open(os.path.join(args.out, "01-mass-inertia.csv"), "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["link", "mass_kg", "ixx", "iyy", "izz"])
        w.writeheader()
        w.writerows(rows)
        w.writerow({"link": "TOTAL", "mass_kg": round(total, 4),
                    "ixx": "", "iyy": "", "izz": ""})

    # ---------- 02 khớp (đọc từ URDF, SDF không giữ limit của continuous) ----------
    jrows = []
    txt = open(XACRO, encoding="utf-8").read()
    import re
    for m in re.finditer(r'<xacro:(j_cont|j_rev|j_prism)\s+name="([^"]+)"', txt):
        kind, name = m.group(1), m.group(2)
        jrows.append({"joint": name,
                      "type": {"j_cont": "continuous", "j_rev": "revolute",
                               "j_prism": "prismatic"}[kind],
                      "limit": {"j_cont": "effort 50, velocity 120",
                                "j_rev": "effort 20, velocity 1.0",
                                "j_prism": "effort 500, velocity 0.2"}[kind]})
    with open(os.path.join(args.out, "02-joints.csv"), "w", newline="",
              encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["joint", "type", "limit"])
        w.writeheader()
        w.writerows(jrows)

    # ---------- 03 bao hình học ----------
    def lateral_rotor(arm: float) -> float:
        return 0.26 + 0.075 * math.sin(arm) + 0.155 * math.cos(arm)

    env = []
    a = env.append
    a("# Bao hình học robot so với môi trường\n")
    a(f"- Bánh: bán kính **{0.075:.3f} m**, khoảng cách tâm bánh trái–phải **0.670 m**")
    a(f"- Bề rộng thân (chassis mesh): **0.800 x 0.600 x 0.100 m**")
    a(f"- Tay cắt: gốc tại y = ±0.26 m, z = 0.10 m; rotor lệch 0.075/0.155 m")
    a(f"- Tâm rotor cách tim: **{lateral_rotor(0.0):.3f} m** (tay đóng), "
      f"**{lateral_rotor(0.35):.3f} m** (tay mở 0.35 rad)")
    a(f"- **Bề rộng ngoài cùng (mép rotor): {ROBOT_W_OUTER:.3f} m**")
    a(f"- Chiều cao: thân ~0.30 m; tán cây đặt ở z = 0.85 m (robot chui dưới)")
    a("")
    a("## So với môi trường (bố cục 10 luống, cách 1.5 m)\n")
    a(f"- Lối đi thông thuỷ: **{AISLE_CLEAR:.2f} m** (1.5 − 2×0.06 thân)")
    a(f"- Lề mỗi bên khi robot ở giữa lối: "
      f"**±{(AISLE_CLEAR - ROBOT_W_OUTER) / 2:.3f} m**")
    a(f"- Mương: rộng {DITCH_W} m, sâu {DITCH_DEPTH} m")
    a(f"- Bề rộng robot {ROBOT_W_OUTER:.2f} m **>** khẩu độ mương {DITCH_W} m "
      f"=> robot BẮC NGANG qua mương, không rơi hẳn")
    a("")
    a("## Kết luận cho thiết kế\n")
    a(f"- Robot muốn đi trong lối 1.38 m thì bề rộng ngoài cùng phải "
      f"**≤ {AISLE_CLEAR - 0.2:.2f} m** (chừa ≥0.10 m mỗi bên).")
    a(f"- Bề rộng hiện tại {ROBOT_W_OUTER:.2f} m => **đã sát trần**, "
      f"KHÔNG được nới rộng thêm tay cắt.")
    a(f"- Muốn một lượt cắt sát cả 2 hàng thì mép rotor phải tới "
      f"y = ±(0.75−0.11) = ±0.64 m; hiện chỉ {lateral_rotor(0.35) + 0.05:.2f} m "
      f"=> **thiếu {0.64 - (lateral_rotor(0.35) + 0.05):.2f} m** "
      f"và không thể bù bằng cách nới rộng (đã sát trần) "
      f"=> phải đi **2 lượt mỗi lối** (đã áp dụng).")
    open(os.path.join(args.out, "03-envelope.md"), "w", encoding="utf-8").write(
        "\n".join(env) + "\n")

    # ---------- 04 khoảng cách rotor -> thân ----------
    lines = ["# Khoảng cách mép rotor tới MẶT thân cây\n",
             "`clear = |y_rotor − y_hàng| − r_thân(0.06) − r_rotor(0.05)`\n",
             "y_hàng = 1.5 (hàng cây), robot chạy trong lối tâm y = 0.75\n"]
    lines.append("| tay cắt | độ dịch robot | y_rotor | clear | kết luận |")
    lines.append("|---|---|---|---|---|")
    for arm in (0.0, 0.35):
        for off in (0.0, 0.11, 0.20, 0.28):
            yr = 0.75 + off + lateral_rotor(arm)
            clear = abs(yr - 1.5) - TRUNK_R - 0.05
            verdict = "CHẠM THÂN" if clear <= 0 else (
                "sát gốc (<3 cm)" if clear < 0.03 else "chưa tới gốc")
            lines.append(f"| {arm:.2f} rad | {off:+.2f} m | {yr:.3f} | "
                         f"{clear * 100:+.1f} cm | {verdict} |")
    lines.append("")
    lines.append("Ghi chú: độ dịch tối đa còn an toàn là "
                 f"**{(AISLE_CLEAR - ROBOT_W_OUTER) / 2:.2f} m**; vượt quá là "
                 "mép robot chạm dải thân cây.")
    open(os.path.join(args.out, "04-trimmer-clearance.md"), "w",
         encoding="utf-8").write("\n".join(lines) + "\n")

    # ---------- 05 pin ----------
    p_mow = P_IDLE + P_DRIVE + P_MOWER
    p_turn = P_IDLE + P_DRIVE
    p_avg = DUTY * p_mow + (1 - DUTY) * p_turn
    frac = (SOC_START - SOC_STOP) / 100.0
    need2h = p_avg * 2.0 / frac
    bat = ["# Mô phỏng pin cho ca 2 giờ\n",
           f"- Công suất: cắt **{p_mow:.0f} W** (3 motor cắt + 2 truyền động "
           f"+ điện tử), quay/chuyển **{p_turn:.0f} W**",
           f"- Duty cắt: {DUTY * 100:.0f} %  ⇒ công suất trung bình "
           f"**{p_avg:.0f} W**",
           f"- Dùng được {frac * 100:.0f} % dung lượng (SOC {SOC_START:.0f}% → "
           f"{SOC_STOP:.0f}%)\n",
           "| Pack | Thời gian chạy | Đạt 2 h? |",
           "|---|---|---|"]
    for pack in (960, 1500, 1941, 2000, 2400):
        hours = pack * frac / p_avg
        bat.append(f"| {pack} Wh | {hours:.2f} h ({hours * 60:.0f} phút) | "
                   f"{'ĐẠT' if hours >= 2 else 'CHƯA ĐẠT'} |")
    bat.append("")
    bat.append(f"**Kết luận: cần pack ≥ {need2h:.0f} Wh** để đạt 2 giờ.")
    bat.append(f"Với Li-ion ~180 Wh/kg, pack này nặng **~{need2h / 180:.1f} kg** "
               f"→ khối lượng robot từ 60 kg lên ~{60 + need2h / 180:.0f} kg.")
    open(os.path.join(args.out, "05-battery.md"), "w",
         encoding="utf-8").write("\n".join(bat) + "\n")

    # ---------- 06 hiệu năng đã đo ----------
    perf = """# Số đo hành vi đã kiểm chứng trong mô phỏng

| Hạng mục | Kết quả đo | Nguồn |
|---|---|---|
| Chạy thẳng (bám tim lối) | sai số quãng **0.0 %**, trượt ngang **0.000 m**, lệch hướng **0.000 rad** | `simulation` |
| Rung khi đứng yên | **0.00 mm** | `simulation` |
| Rẽ 90° | **1.600 rad** (kỳ vọng 1.571), trôi vị trí 0.000 m | `simulation` |
| Trượt khi quay tại chỗ (odom vs thật) | odom báo **quá 27 %** | đo trực tiếp |
| Trôi ngang mỗi cú quay tại chỗ | **0.2 – 1.0 m** | nhiều lần đo |
| Chuyển lối trong lối 1.5 m | sai số **0.2 – 0.4 m** > lề ±0.22 m ⇒ **va chạm** | mission |
| Cắt một lối + quay về | lệch **18.9 cm**, hướng **2.9°** | mission |
| Mương sâu 0.8 m | robot **bắc ngang**, chỉ tụt z ≈ −0.07…−0.47 | test |
| Rotor ↔ thân cây | **+22.5 cm** (giữa lối) → **0 cm** (dịch 0.12 m) | `trimmer_test` |
| RTF trên WSLg | **~0.3** | `stats` |

## Hệ quả cho thiết kế

1. Bề rộng ngoài cùng **không được tăng** (đang sát trần 1.38 m).
2. Cần **giảm trượt khi quay**: 6 bánh cứng cào ngang. Phương án: thu hẹp
   khoảng cách bánh (`wheel_separation` 0.670) hoặc chuyển sang 2 dải xích.
3. Khối lượng 60 kg hiện tại **đã nặng**; thêm pin 2 kWh (~11 kg) thành ~71 kg.
   Cần kiểm tra lại `max_wheel_torque` (hiện 25 N·m) và đường kính bánh.
4. Tay cắt cần **cơ cấu đàn hồi** nếu muốn "tì" vào thân — hiện là khớp cứng,
   chạm là bị chặn.
"""
    open(os.path.join(args.out, "06-sim-performance.md"), "w",
         encoding="utf-8").write(perf)

    # ---------- README ----------
    readme = """# Bộ log thiết kế (design feedback)

Sinh bằng `python3 scripts/collect_design_logs.py`.

Các file và quyết định mà mỗi file phục vụ:

| File | Dùng để quyết định |
|---|---|
| `01-mass-inertia.csv` | Cân bằng khối lượng, chọn motor, kiểm tra quán tính |
| `02-joints.csv` | Hành trình/lực/tốc độ tối đa của từng khớp |
| `03-envelope.md` | Bề rộng/dài/cao robot so với lối 1.38 m và mương 0.8 m |
| `04-trimmer-clearance.md` | Tầm với tay cắt: có tới được gốc cây hay không |
| `05-battery.md` | Dung lượng pin cần cho ca 2 giờ và khối lượng phát sinh |
| `06-sim-performance.md` | Hành vi thật đã đo: trượt, rung, độ chính xác |

Đọc theo thứ tự: **03 → 04 → 05 → 06** để biết ràng buộc hình học, sau đó
**01 → 02** để chọn vật liệu/motor.
"""
    open(os.path.join(args.out, "README.md"), "w",
         encoding="utf-8").write(readme)

    print(f"đã ghi {args.out}:")
    for f in sorted(os.listdir(args.out)):
        print(f"  {f}")
    print(f"\nTổng khối lượng mô hình: {total:.2f} kg")
    print(f"Bề rộng ngoài cùng     : {ROBOT_W_OUTER:.3f} m")
    print(f"Lề mỗi bên (lối 1.5 m) : ±{(AISLE_CLEAR - ROBOT_W_OUTER) / 2:.3f} m")
    print(f"Pin cần cho 2 giờ      : {need2h:.0f} Wh "
          f"(~{need2h / 180:.1f} kg)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
