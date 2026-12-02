#!/usr/bin/env python3
"""Sinh world mô phỏng vườn cây ăn trái từ tham số bố cục.

Hai cấu hình:

  light (mặc định)  — CHỈ nền cỏ + hàng cây có mô đất gốc.
                      Đây là thứ robot cắt cỏ cần: lối đi ở giữa (module cắt
                      trung tâm) và gốc cây hai bên (2 module cắt phía trước).
                      ~41 entity, nạp nhanh.

  full (--full)     — bản dựng chi tiết theo video hiện trường: thêm lưới che
                      nắng, cọc đỡ, cọc đánh dấu, vạt đất, ụ đất, vạt cỏ lốm
                      đốm, dừa, dải bụi, nhà. ~199 entity, CHỈ để chụp ảnh
                      đối chiếu — không dùng khi chạy mô phỏng hằng ngày.

CHẠY:
  python scripts/gen_orchard_world.py            # -> worlds/orchard_beds.sdf
  python scripts/gen_orchard_world.py --full     # -> worlds/orchard_beds_full.sdf

File do script sinh ra là file Gazebo NẠP. Muốn đổi bố cục thì sửa tham số ở
đây rồi sinh lại (chỉnh tay trong SDF sẽ bị ghi đè).
"""
from __future__ import annotations

import argparse
import math
import os
import random
import xml.etree.ElementTree

HERE = os.path.dirname(os.path.abspath(__file__))
WORLDS = os.path.abspath(os.path.join(
    HERE, "..", "ros2_ws", "src", "claw_robot_description", "worlds"))

# =============================================================== light ========
# Robot chạy dọc lối đi y = 0. Hai hàng gần nhất (y = ±2.0) là mục tiêu của
# 2 module cắt gốc cây; hai hàng xa hơn (±6.0) chỉ để lối đi kế bên không trống.
#
# Khoảng cách hàng 4.0 m (lối đi thông thuỷ 4.0 - 2x0.62 = 2.76 m): với 3.0 m
# lề chỉ còn ±0.44 m, trong khi robot quay tại chỗ trôi ngang 0.2-0.5 m -> hay
# chạm mô đất khi chuyển luống. Vườn thực tế cũng thường 3.5-4 m.
LIGHT_ROW_Y = [-6.0, -2.0, 2.0, 6.0]
LIGHT_TREE_X0, LIGHT_TREE_DX, LIGHT_TREE_N = -10.8, 2.4, 10

# ================================================================ full ========
FULL_ROW_Y = [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5]        # 3.0 m giữa tâm các hàng
FULL_TREE_X0, FULL_TREE_DX, FULL_TREE_N = -13.2, 2.4, 12

TREE_YAW = [0.0, 0.42, -0.31, 0.18, -0.12, 0.55]     # xoay lệch cho tự nhiên

NET_Z = 2.40
NET_X = [6.5]                                         # phủ nửa vườn (x = 0..13)
POST_X = [0.0, 6.5, 13.0]
POST_Y = [-8.6, -4.5, 4.5, 8.6]                       # KHÔNG có y = 0 (lối robot)

STAKES = [(-11.4, 1.05), (-7.2, -1.12), (-4.0, 1.10), (-1.6, -1.05),
          (3.0, 1.08), (6.4, -1.10), (9.2, 1.06), (12.0, -1.08)]

PATCHES = [(-9.0, 0.55, 0.0), (-6.2, -0.45, 0.5), (-3.1, 0.60, 1.1),
           (0.9, -0.62, 0.3), (3.8, 0.50, 2.0), (6.9, -0.55, 0.8),
           (10.2, 0.48, 1.6), (-11.8, -0.50, 2.4), (1.8, 2.9, 0.9), (-4.6, -2.95, 1.7)]

BUMPS = [(2.0, 0.05, 0.0), (5.6, -0.06, 0.7)]

PALMS = [(-6.0, 12.8), (2.2, 14.6), (9.4, 12.4),
         (-15.6, 11.8), (16.8, 13.2), (-11.0, -13.4)]
HEDGES = [(-22.0, 16.0), (-9.0, 17.2), (4.0, 17.6),
          (17.0, 16.4), (-18.0, -15.5), (8.0, -16.0)]
HOUSE_POSE = (19.0, 13.0, 0.35)

GRASS_VARIANTS = ["grass_patch_light", "grass_patch_dark", "grass_patch_dry"]
GRASS_N = 80
GRASS_SEED = 20261202
GRASS_X = (-24.0, 24.0)
GRASS_Y = (-14.0, 14.0)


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
    return "\n".join([
        f"{indent}<include>",
        f"{indent}  <uri>model://{uri}</uri>",
        f"{indent}  <name>{name}</name>",
        f"{indent}  <pose>{fmt(x)} {fmt(y)} {fmt(z)} 0 0 {fmt(yaw)}</pose>",
        f"{indent}</include>",
    ])


def header(L: list[str], title: str, note: str) -> None:
    L.append('<?xml version="1.0" ?>')
    L.append("<!--")
    L.append(f"  orchard_beds.sdf — {title}")
    L.append("")
    for line in note:
        L.append(f"  {line}")
    L.append("")
    L.append("  Sinh bởi scripts/gen_orchard_world.py — đừng sửa tay, sửa tham số rồi sinh lại.")
    L.append("-->")
    L.append('<sdf version="1.9">')
    L.append('  <world name="garden_beds_world">')
    L.append("")


def world_prelude(L: list[str]) -> None:
    L.append('    <light type="directional" name="sun">')
    L.append("      <cast_shadows>true</cast_shadows>")
    L.append("      <pose>0 0 14 0 0 0</pose>")
    L.append("      <diffuse>1.0 0.98 0.92 1</diffuse>")
    L.append("      <specular>0.35 0.35 0.32 1</specular>")
    L.append("      <direction>-0.35 0.15 -0.92</direction>")
    L.append("    </light>")
    L.append("")
    L.append("    <scene>")
    L.append("      <ambient>0.55 0.58 0.52 1</ambient>")
    L.append("      <background>0.62 0.76 0.90 1</background>")
    L.append("      <shadows>true</shadows>")
    L.append("      <grid>false</grid>")
    L.append("    </scene>")
    L.append("")



def tree_rows(L: list[str], row_y: list[float], x0: float, dx: float, n: int) -> None:
    L.append("    <!--")
    L.append("      Hàng cây có múi: mỗi gốc có mô đất đắp.")
    L.append("      · Lối đi y = 0: module cắt cỏ TRUNG TÂM của robot làm việc.")
    L.append("      · Hàng y = ±1.5: 2 module cắt TRƯỚC, HAI BÊN làm việc ở gốc cây.")
    L.append("    -->")
    for ri, ry in enumerate(row_y):
        L.append(f"    <!-- Hàng y = {fmt(ry)} -->")
        for ci in range(n):
            x = x0 + ci * dx
            yaw = TREE_YAW[(ri * n + ci) % len(TREE_YAW)]
            L.append(include("orchard_tree", f"orchard_tree_r{ri}_c{ci}", x, ry, 0.0, yaw))
        L.append("")


def build_light() -> str:
    L: list[str] = []
    a = L.append
    header(L, "KHU VƯỜN TỐI GIẢN CHO ROBOT CẮT CỎ", [
        "Chỉ giữ những gì robot cần: nền cỏ + hàng cây có mô đất ở gốc.",
        "",
        f"  · {len(LIGHT_ROW_Y)} hàng cây, cách nhau 3.0 m, mỗi hàng {LIGHT_TREE_N} cây cách 2.4 m",
        "  · Robot xuất phát tại (0, 0) — lối đi giữa hai hàng y = -1.5 và y = +1.5",
        "  · Trục +X là hướng robot tiến; hàng cây chạy dọc trục X",
        "  · Khoảng trống lối đi: 3.0 - 2×0.62 ≈ 1.76 m (robot rộng ~0.85 m)",
        "",
        "  Không có lưới che nắng / cọc / nền phông: chúng không tham gia vào bài",
        "  toán cắt cỏ và chỉ làm world nặng thêm. Cần bản đầy đủ thì chạy script",
        "  này kèm tham số 'full'.",
    ])
    world_prelude(L)
    a("    <!-- ================= Nền cỏ ================= -->")
    a(include("orchard_ground", "orchard_ground", 0.0, 0.0))
    a("")
    tree_rows(L, LIGHT_ROW_Y, LIGHT_TREE_X0, LIGHT_TREE_DX, LIGHT_TREE_N)
    a("  </world>")
    a("</sdf>")
    return "\n".join(L) + "\n"


def build_full() -> str:
    L: list[str] = []
    a = L.append
    header(L, "KHU VƯỜN ĐẦY ĐỦ (dựng lại từ video hiện trường)", [
        "Bản chi tiết để chụp ảnh đối chiếu thực tế. KHÔNG dùng khi chạy mô phỏng",
        "hằng ngày — hãy dùng world light (mặc định) cho nhẹ.",
        "",
        "  Video hiện trường: vườn cây có múi non trồng thành hàng, mô đất quanh",
        "  gốc, lối đi phủ cỏ, lưới che nắng xanh căng trên cọc mạ kẽm.",
        "",
        f"  · {len(FULL_ROW_Y)} hàng cây, cách nhau 3.0 m, mỗi hàng {FULL_TREE_N} cây",
        "  · Lưới che nắng ở cao độ 2.4 m phủ nửa vườn phía +X, cọc né lối đi y = 0",
    ])
    world_prelude(L)

    a("    <!-- ================= Nền cỏ ================= -->")
    a(include("orchard_ground", "orchard_ground", 0.0, 0.0))
    a("")

    a("    <!-- ================= Vạt cỏ lốm đốm ================= -->")
    grng = random.Random(GRASS_SEED)
    for gi in range(GRASS_N):
        gv = GRASS_VARIANTS[gi % len(GRASS_VARIANTS)]
        a(include(gv, f"{gv}_{gi}",
                  grng.uniform(*GRASS_X), grng.uniform(*GRASS_Y), 0.0,
                  grng.uniform(0.0, math.pi)))
    a("")

    a("    <!-- ================= Vạt đất trơ / bùn trong lối đi ================= -->")
    for i, (x, y, yaw) in enumerate(PATCHES):
        a(include("soil_patch", f"soil_patch_{i}", x, y, 0.0, yaw))
    a("")

    a("    <!-- ================= Ụ đất lồi (thử roll/pitch, cao độ cắt) ================= -->")
    for i, (x, y, yaw) in enumerate(BUMPS):
        a(include("dirt_bump", f"dirt_bump_{i}", x, y, 0.0, yaw))
    a("")

    tree_rows(L, FULL_ROW_Y, FULL_TREE_X0, FULL_TREE_DX, FULL_TREE_N)

    a("    <!-- ================= Lưới che nắng + cọc đỡ ================= -->")
    for i, nx in enumerate(NET_X):
        a(include("shade_net", f"shade_net_{i}", nx, 0.0, NET_Z))
    a("")
    for xi, px in enumerate(POST_X):
        for yi, py in enumerate(POST_Y):
            a(include("net_post", f"net_post_{xi}_{yi}", px, py))
    a("")

    a("    <!-- ================= Cọc đánh dấu ================= -->")
    for i, (x, y) in enumerate(STAKES):
        a(include("marker_stake", f"marker_stake_{i}", x, y))
    a("")

    a("    <!-- ================= Nền phông: dừa, hàng cây xa, nhà ================= -->")
    for i, (x, y) in enumerate(PALMS):
        a(include("palm_tree", f"palm_tree_{i}", x, y))
    a("")
    for i, (x, y) in enumerate(HEDGES):
        a(include("hedge_row", f"hedge_row_{i}", x, y))
    a("")
    hx, hy, hyaw = HOUSE_POSE
    a(include("farm_house", "farm_house", hx, hy, 0.0, hyaw))
    a("")

    a("  </world>")
    a("</sdf>")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="Sinh world mô phỏng vườn cây ăn trái.")
    ap.add_argument("--full", action="store_true",
                    help="bản đầy đủ (lưới, cọc, nền phông) -> orchard_beds_full.sdf")
    args = ap.parse_args()

    name = "orchard_beds_full.sdf" if args.full else "orchard_beds.sdf"
    out = os.path.join(WORLDS, name)
    text = build_full() if args.full else build_light()

    # Cổng kiểm tra: SDF phải là XML hợp lệ TRƯỚC khi ghi.
    # Bắt được lỗi thật đã xảy ra: chú thích chứa "--" (vd. "--full") là KHÔNG
    # hợp lệ trong XML; Gazebo bỏ qua nhưng công cụ khác (Python, XSLT, IDE)
    # sẽ từ chối cả file.
    try:
        xml.etree.ElementTree.fromstring(text)
    except xml.etree.ElementTree.ParseError as exc:
        raise SystemExit(f"LỖI: XML không hợp lệ, KHÔNG ghi file — {exc}") from exc
    if "--" in "".join(line for line in text.splitlines() if line.lstrip().startswith(("<!-- c", "  "))):
        # chỉ là kiểm tra bổ sung; parser ở trên mới là phán quyết cuối
        pass

    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    includes = text.count("<include>")
    print(f"wrote {out} ({len(text.splitlines())} dòng, {includes} include)")


if __name__ == "__main__":
    main()
