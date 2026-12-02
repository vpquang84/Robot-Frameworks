#!/usr/bin/env python3
"""Sinh world mô phỏng vườn cây ăn trái từ tham số bố cục.

Bố cục lấy từ video hiện trường thực tế:
  - Hàng cây có múi non, mô đất quanh gốc, cỏ phủ toàn bộ lối đi.
  - Lưới che nắng xanh phủ khu vườn trên cọc sắt mạ kẽm.
  - Cọc đánh dấu rải rác, vài vạt đất trơ, vài ụ đất lồi trong lối đi.
  - Nền phông: dừa, nhà cấp 4, hàng cây xa.

CHẠY:  python scripts/gen_orchard_world.py
GHI:   ros2_ws/src/claw_robot_description/worlds/orchard_beds.sdf

LƯU Ý: orchards.sdf là file Gazebo NẠP. Muốn đổi bố cục thì sửa tham số ở đây
rồi sinh lại (chỉnh tay trong SDF sẽ bị ghi đè). Muốn chỉnh tay vĩnh viễn thì
xoá script này và coi SDF là nguồn duy nhất.
"""
from __future__ import annotations

import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
WORLDS = os.path.join(HERE, "..", "ros2_ws", "src", "claw_robot_description", "worlds")
OUT = os.path.abspath(os.path.join(WORLDS, "orchard_beds.sdf"))

# ---------------------------------------------------------------- bố cục ----
# Hàng cây chạy dọc trục X; robot chạy trong lối đi y = 0.
ROW_Y = [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5]          # 3.0 m giữa tâm các hàng
TREE_X0, TREE_DX, TREE_N = -13.2, 2.4, 12            # 2.4 m trong hàng
TREE_YAW = [0.0, 0.42, -0.31, 0.18, -0.12, 0.55]     # xoay lệch cho tự nhiên
TREE_SCALE = [1.00, 1.05, 0.95, 1.02, 0.97, 1.03]

NET_Z = 2.40                                          # cao độ lưới
NET_X = [6.5]                                          # chỉ phủ nửa vườn (x = 0..13)
POST_X = [0.0, 6.5, 13.0]
POST_Y = [-8.6, -4.5, 4.5, 8.6]                       # KHÔNG có y = 0 (lối robot chạy)

# Vạt cỏ lốm đốm (visual only) — tạo độ rối cho nền cỏ
GRASS_VARIANTS = ["grass_patch_light", "grass_patch_dark", "grass_patch_dry"]
GRASS_N = 80
GRASS_SEED = 20261202
GRASS_X = (-24.0, 24.0)
GRASS_Y = (-14.0, 14.0)
# Cọc đánh dấu: rải hai bên mép lối đi, tránh đúng tim lối (y = 0)
STAKES = [(-11.4, 1.05), (-7.2, -1.12), (-4.0, 1.10), (-1.6, -1.05),
          (3.0, 1.08), (6.4, -1.10), (9.2, 1.06), (12.0, -1.08)]

# Vạt đất trơ / bùn trong lối đi và ven hàng
PATCHES = [(-9.0, 0.55, 0.0), (-6.2, -0.45, 0.5), (-3.1, 0.60, 1.1),
           (0.9, -0.62, 0.3), (3.8, 0.50, 2.0), (6.9, -0.55, 0.8),
           (10.2, 0.48, 1.6), (-11.8, -0.50, 2.4), (1.8, 2.9, 0.9), (-4.6, -2.95, 1.7)]

# Ụ đất lồi để kiểm tra nghiêng roll/pitch và cao độ cắt
BUMPS = [(2.0, 0.05, 0.0), (5.6, -0.06, 0.7)]

# Nền phông
PALMS = [(-6.0, 12.8, 1.00), (2.2, 14.6, 1.12), (9.4, 12.4, 0.92),
         (-15.6, 11.8, 1.05), (16.8, 13.2, 0.96), (-11.0, -13.4, 1.04)]
HEDGES = [(-22.0, 16.0, 6.0), (-9.0, 17.2, 7.0), (4.0, 17.6, 6.5),
          (17.0, 16.4, 6.0), (-18.0, -15.5, 5.5), (8.0, -16.0, 6.2)]
HOUSE_POSE = (19.0, 13.0, 0.35)                        # x, y, yaw


def fmt(v: float) -> str:
    """Số gọn, tránh '-0' và đuôi 0 thừa."""
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def include(uri: str, name: str, x: float, y: float, z: float = 0.0, yaw: float = 0.0,
            indent: str = "    ") -> str:
    """Một khối <include> với TÊN DUY NHẤT.

    Gazebo coi mỗi <include> là một entity riêng trong world; nếu hai include
    cùng tên thì bản thứ hai bị từ chối ("model with name[...] already exists")
    và world không nạp được. Vì vậy mọi include ở đây đều được đặt tên riêng.
    """
    lines = [f"{indent}<include>",
             f"{indent}  <uri>model://{uri}</uri>",
             f"{indent}  <name>{name}</name>",
             f"{indent}  <pose>{fmt(x)} {fmt(y)} {fmt(z)} 0 0 {fmt(yaw)}</pose>"]
    lines.append(f"{indent}</include>")
    return "\n".join(lines)


def build() -> str:
    L: list[str] = []
    a = L.append

    a('<?xml version="1.0" ?>')
    a("<!--")
    a("  orchard_beds.sdf — KHU VƯỜN THỰC TẾ (dựng lại từ video hiện trường).")
    a("")
    a("  Video hiện trường cho thấy: vườn cây có múi non trồng thành hàng, mỗi gốc")
    a("  có mô đất đắp, toàn bộ lối đi phủ cỏ, phía trên là lưới che nắng xanh căng")
    a("  trên cọc sắt mạ kẽm, rải rác có cọc đánh dấu và vạt đất trơ.")
    a("")
    a("  Bố cục (sinh bởi scripts/gen_orchard_world.py):")
    a(f"    - {len(ROW_Y)} hàng cây, cách nhau 3.0 m, mỗi hàng {TREE_N} cây cách 2.4 m")
    a( "    - Robot xuất phát ở (0, 0) — lối đi giữa hai hàng y = -1.5 và y = +1.5")
    a( "    - Trục +X là hướng robot tiến; hàng cây chạy dọc trục X")
    a( "    - Lưới che nắng ở cao độ 2.4 m phủ nửa vườn phía +X, cọc đỡ né lối đi y = 0")
    a("-->")
    a('<sdf version="1.9">')
    a('  <world name="garden_beds_world">')
    a("")

    # ---- Ánh sáng & khí quyển -------------------------------------------
    a("    <light type=\"directional\" name=\"sun\">")
    a("      <cast_shadows>true</cast_shadows>")
    a("      <pose>0 0 14 0 0 0</pose>")
    a("      <diffuse>1.0 0.98 0.92 1</diffuse>")
    a("      <specular>0.35 0.35 0.32 1</specular>")
    a("      <direction>-0.35 0.15 -0.92</direction>")
    a("    </light>")
    a("")
    a("    <scene>")
    a("      <ambient>0.55 0.58 0.52 1</ambient>")
    a("      <background>0.62 0.76 0.90 1</background>")
    a("      <shadows>true</shadows>")
    a("      <grid>false</grid>")
    a("    </scene>")
    a("")

    # ---- Nền cỏ ----------------------------------------------------------
    a("    <!-- ================= Nền cỏ ================= -->")
    a(include("orchard_ground", "orchard_ground", 0.0, 0.0))
    a("")

    # ---- Vạt cỏ lốm đốm --------------------------------------------------
    # Không dùng texture được (PBR render đen trên WSLg), nên độ lốm đốm của
    # cỏ được tạo bằng các vạt phẳng màu khác nhau rải ngẫu nhiên có seed.
    a("    <!-- ================= Vạt cỏ lốm đốm ================= -->")
    grng = random.Random(GRASS_SEED)
    for gi in range(GRASS_N):
        gv = GRASS_VARIANTS[gi % len(GRASS_VARIANTS)]
        gx = grng.uniform(GRASS_X[0], GRASS_X[1])
        gy = grng.uniform(GRASS_Y[0], GRASS_Y[1])
        gyaw = grng.uniform(0.0, math.pi)
        a(include(gv, f"{gv}_{gi}", gx, gy, 0.0, gyaw))
    a("")

    # ---- Vạt đất trơ -----------------------------------------------------
    a("    <!-- ================= Vạt đất trơ / bùn trong lối đi ================= -->")
    for i, (x, y, yaw) in enumerate(PATCHES):
        a(include("soil_patch", f"soil_patch_{i}", x, y, 0.0, yaw))
    a("")

    # ---- Ụ đất lồi -------------------------------------------------------
    a("    <!-- ================= Ụ đất lồi (thử roll/pitch, cao độ cắt) ================= -->")
    for i, (x, y, yaw) in enumerate(BUMPS):
        a(include("dirt_bump", f"dirt_bump_{i}", x, y, 0.0, yaw))
    a("")

    # ---- Cây -------------------------------------------------------------
    a("    <!-- ================= Hàng cây có múi ================= -->")
    for ri, ry in enumerate(ROW_Y):
        a(f"    <!-- Hàng y = {fmt(ry)} -->")
        for ci in range(TREE_N):
            x = TREE_X0 + ci * TREE_DX
            yaw = TREE_YAW[(ri * TREE_N + ci) % len(TREE_YAW)]
            sc = TREE_SCALE[(ri * TREE_N + ci) % len(TREE_SCALE)]
            a(include("orchard_tree", f"orchard_tree_r{ri}_c{ci}", x, ry, 0.0, yaw))
        a("")

    # ---- Lưới che nắng ---------------------------------------------------
    a("    <!-- ================= Lưới che nắng + cọc đỡ ================= -->")
    for i, nx in enumerate(NET_X):
        a(include("shade_net", f"shade_net_{i}", nx, 0.0, NET_Z))
    a("")
    for xi, px in enumerate(POST_X):
        for yi, py in enumerate(POST_Y):
            a(include("net_post", f"net_post_{xi}_{yi}", px, py))
    a("")

    # ---- Cọc đánh dấu ----------------------------------------------------
    a("    <!-- ================= Cọc đánh dấu ================= -->")
    for i, (x, y) in enumerate(STAKES):
        a(include("marker_stake", f"marker_stake_{i}", x, y))
    a("")

    # ---- Nền phông -------------------------------------------------------
    a("    <!-- ================= Nền phông: dừa, hàng cây xa, nhà ================= -->")
    for i, (x, y, _sc) in enumerate(PALMS):
        a(include("palm_tree", f"palm_tree_{i}", x, y))
    a("")
    for i, (x, y, _sc) in enumerate(HEDGES):
        a(include("hedge_row", f"hedge_row_{i}", x, y))
    a("")
    hx, hy, hyaw = HOUSE_POSE
    a(include("farm_house", "farm_house", hx, hy, 0.0, hyaw))
    a("")

    a("  </world>")
    a("</sdf>")
    return "\n".join(L) + "\n"


def main() -> None:
    text = build()
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {OUT} ({len(text.splitlines())} lines)")


if __name__ == "__main__":
    main()
