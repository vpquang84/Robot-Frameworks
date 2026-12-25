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
  python sim/scripts/gen_orchard_world.py            # -> sim/worlds/orchard_beds.sdf
  python sim/scripts/gen_orchard_world.py --full     # -> sim/worlds/orchard_beds_full.sdf

Luu y: cac tham so layout hien tai la moi truong legacy (hang cach 4 m) giu lai
lam nen cho robot-v2; layout vuong 1.5 m / muong 0.8 m / nen am se duoc cap
nhat trong buoc cap nhat moi truong mo phong.

File do script sinh ra là file Gazebo NẠP. Muốn đổi bố cục thì sửa tham số ở
đây rồi sinh lại (chỉnh tay trong SDF sẽ bị ghi đè).
"""
from __future__ import annotations

import argparse
import math
import os
import random
import sys
import xml.etree.ElementTree

HERE = os.path.dirname(os.path.abspath(__file__))
WORLDS = os.path.abspath(os.path.join(HERE, "..", "worlds"))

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


# ====================================================== kumquat (vườn tắc) ====
# Bố cục theo yêu cầu:
#   · 10 luống, cách nhau 1.5 m; cây trong cùng luống cách 1.2 m
#   · luống dài 70 m
#   · cứ 5 luống có 1 mương rộng 0.8 m, SÂU 0.8 m (hố thật, robot rơi được),
#     cách luống gần nhất 0.5 m
#   · mương ngang ở hai đầu luống, cách cây cuối 2 m
#
# HAI QUYẾT ĐỊNH KỸ THUẬT QUAN TRỌNG:
#
# 1) Va chạm của hàng cây là THÂN cây (bề rộng ~0.12 m), không phải cả tán.
#    Robot chỉ cao ~0.30 m nên nó chui DƯỚI tán; nếu cho cả tán va chạm thì với
#    khoảng cách luống 1.5 m sẽ không còn lối đi nào (1.5 - 2×0.35 = 0.8 m <
#    bề rộng robot 0.94 m). Tán cây vì vậy chỉ là visual, đặt cao z≈0.85 m.
#    Thân cây va chạm thật -> 2 module cắt gốc chỉ có thể đi SÁT thân mà không
#    cắt vào thân: chạm là bị chặn/đo được.
#
# 2) Mương là HỐ THẬT sâu 0.8 m: nền được chia thành nhiều tấm, chừa khe đúng
#    chỗ mương. Nhờ vậy robot có thể RƠI xuống mương -> mô phỏng đúng yêu cầu
#    "tránh rơi"; bài test sẽ kiểm cả hai chiều (không rơi khi chạy đúng, và
#    rơi thật nếu cố tình lao vào).
KQ_ROWS = 10
KQ_GROUP = 5
KQ_TREE_PITCH = 1.2
KQ_ROW_LEN = 70.0
KQ_ROW_PITCH = 1.5
KQ_DITCH_W = 0.8
KQ_DITCH_DEPTH = 0.8
KQ_DITCH_CLEAR = 0.5
KQ_END_DITCH_GAP = 2.0
KQ_CANOPY_R = 0.35
KQ_CANOPY_Z = 0.85          # tán nằm TRÊN robot -> không va chạm
KQ_TRUNK_R = 0.06
KQ_TRUNK_H = 0.55


def kq_row_y(rows: int = KQ_ROWS, pitch: float = KQ_ROW_PITCH,
             group: int = KQ_GROUP, ditch_w: float = KQ_DITCH_W,
             clear: float = KQ_DITCH_CLEAR) -> tuple[list[float], list[float]]:
    """(y của các luống, y tâm các mương chia nhóm)."""
    ys: list[float] = []
    ditch: list[float] = []
    y = 0.0
    for i in range(rows):
        ys.append(round(y, 3))
        y += pitch
        if (i + 1) % group == 0 and i + 1 < rows:
            ditch.append(round(y - pitch + clear + ditch_w / 2.0, 3))
            y += clear * 2 + ditch_w
    return ys, ditch


def kq_aisles(ys: list[float], pitch: float = KQ_ROW_PITCH) -> list[float]:
    """y các lối đi BÊN TRONG (giữa hai luống liên tiếp, không giáp mương)."""
    out: list[float] = []
    for a, b in zip(ys, ys[1:]):
        if abs((b - a) - pitch) < 1e-6:
            out.append(round((a + b) / 2.0, 3))
    return out


def kq_box(L: list[str], name: str, pose: tuple[float, float, float],
           size: tuple[float, float, float], rgba: str,
           collision: bool = True, static: bool = True) -> None:
    x, y, z = pose
    sx, sy, sz = size
    L.append(f'    <model name="{name}"><static>{"true" if static else "false"}</static>')
    L.append(f"      <pose>{x:.4f} {y:.4f} {z:.4f} 0 0 0</pose>")
    L.append('      <link name="link">')
    if collision:
        L.append('        <collision name="c"><geometry><box>'
                 f"<size>{sx:.4f} {sy:.4f} {sz:.4f}</size></box></geometry></collision>")
    L.append('        <visual name="v"><geometry><box>'
             f"<size>{sx:.4f} {sy:.4f} {sz:.4f}</size></box></geometry>")
    L.append("          <material>")
    L.append(f"            <ambient>{rgba}</ambient><diffuse>{rgba}</diffuse>")
    L.append("          </material></visual>")
    L.append("      </link></model>")


def kq_ground_with_holes(L: list[str], x_lo: float, x_hi: float,
                         y_lo: float, y_hi: float,
                         ditch_y: list[float], ditch_x: list[float],
                         dw: float) -> None:
    """Nền chia tấm, CHỪA KHE đúng chỗ mương -> mương là hố thật sâu 0.8 m.

    Nhờ vậy robot có thể rơi xuống mương như thực tế; các mặt bên của tấm nền
    chính là thành mương.
    """
    def spans(lo: float, hi: float, holes: list[float]) -> list[tuple[float, float]]:
        out = []
        cur = lo
        for c in sorted(holes):
            a, b = c - dw / 2.0, c + dw / 2.0
            if a > cur:
                out.append((cur, a))
            cur = max(cur, b)
        if hi > cur:
            out.append((cur, hi))
        return out

    xs = spans(x_lo, x_hi, ditch_x)
    ys = spans(y_lo, y_hi, ditch_y)
    depth = 0.20                      # độ dày tấm nền
    k = 0
    for x0, x1 in xs:
        for y0, y1 in ys:
            kq_box(L, f"ground_{k}",
                   ((x0 + x1) / 2.0, (y0 + y1) / 2.0, -depth / 2.0),
                   (x1 - x0, y1 - y0, depth), "0.42 0.52 0.30 1")
            k += 1

    # ĐÁY MƯƠNG — có va chạm.
    #
    # Thiếu nó thì robot rơi vào mương sẽ rơi mãi (đã gặp: z = -98984 m) và
    # Gazebo sinh ra trạng thái rác, mọi phép đo sau đó vô nghĩa. Có đáy thì
    # robot rơi xuống nằm ở z ≈ -0.8: vẫn là "rơi xuống mương" đúng nghĩa, mà
    # mô phỏng vẫn ổn định và ĐO ĐƯỢC (z < -0.4 = đã rơi).
    for i, cy in enumerate(ditch_y):
        kq_box(L, f"ditch_floor_y{i}", (0.0, cy, -KQ_DITCH_DEPTH - 0.02),
               (x_hi - x_lo, dw, 0.04), "0.20 0.24 0.16 1")
        kq_box(L, f"water_y{i}", (0.0, cy, -KQ_DITCH_DEPTH + 0.02),
               (x_hi - x_lo, dw * 0.92, 0.02), "0.15 0.28 0.38 1",
               collision=False)
    for i, cx in enumerate(ditch_x):
        kq_box(L, f"ditch_floor_x{i}", (cx, 0.0, -KQ_DITCH_DEPTH - 0.02),
               (dw, y_hi - y_lo, 0.04), "0.20 0.24 0.16 1")
        kq_box(L, f"water_x{i}", (cx, 0.0, -KQ_DITCH_DEPTH + 0.02),
               (dw * 0.92, y_hi - y_lo, 0.02), "0.15 0.28 0.38 1",
               collision=False)


def kq_tree_row(L: list[str], idx: int, y: float, x0: float, n: int,
                pitch: float) -> None:
    """Một luống = 1 model: dải va chạm THÂN cây + tán cây (visual, trên cao)."""
    L.append(f'    <model name="kumquat_row_{idx}"><static>true</static>')
    L.append(f'      <pose>0 0 0 0 0 0</pose>')
    L.append('      <link name="link">')
    cx_band = x0 + (n - 1) * pitch / 2.0
    L.append('        <collision name="trunk_band"><pose>'
             f"{cx_band:.4f} {y:.4f} {KQ_TRUNK_H / 2.0:.4f} 0 0 0</pose>"
             "<geometry><box><size>"
             f"{max(0.1, (n - 1) * pitch + 0.4):.4f} {2 * KQ_TRUNK_R:.4f} {KQ_TRUNK_H:.4f}"
             "</size></box></geometry></collision>")
    for ci in range(n):
        x = x0 + ci * pitch
        # tán: visual, đặt cao để robot chui dưới
        L.append(f'        <visual name="canopy_{ci}"><pose>{x:.4f} {y:.4f} {KQ_CANOPY_Z:.4f} 0 0 0</pose>')
        L.append("          <geometry><sphere>"
                 f"<radius>{KQ_CANOPY_R}</radius></sphere></geometry>")
        L.append("          <material><ambient>0.18 0.42 0.16 1</ambient>"
                 "<diffuse>0.22 0.50 0.20 1</diffuse></material></visual>")
        L.append(f'        <visual name="trunk_{ci}"><pose>{x:.4f} {y:.4f} {KQ_TRUNK_H / 2:.4f} 0 0 0</pose>')
        L.append("          <geometry><cylinder>"
                 f"<radius>{KQ_TRUNK_R}</radius><length>{KQ_TRUNK_H}</length></cylinder></geometry>")
        L.append("          <material><ambient>0.30 0.22 0.14 1</ambient>"
                 "<diffuse>0.34 0.25 0.16 1</diffuse></material></visual>")
    L.append("      </link></model>")


def build_kumquat(row_len: float = KQ_ROW_LEN, row_pitch: float = KQ_ROW_PITCH,
                  tree_pitch: float = KQ_TREE_PITCH) -> str:
    half = row_len / 2.0
    x0 = -half
    n = int(round(row_len / tree_pitch)) + 1
    ys, ditch_y = kq_row_y(pitch=row_pitch)
    aisles = kq_aisles(ys, row_pitch)

    d_out_lo = round(ys[0] - KQ_DITCH_CLEAR - KQ_DITCH_W / 2.0, 3)
    d_out_hi = round(ys[-1] + KQ_DITCH_CLEAR + KQ_DITCH_W / 2.0, 3)
    all_ditch_y = [d_out_lo] + ditch_y + [d_out_hi]
    end_x = half + KQ_END_DITCH_GAP + KQ_DITCH_W / 2.0
    all_ditch_x = [-end_x, end_x]

    L: list[str] = []
    a = L.append
    header(L, "VƯỜN TẮC 10 LUỐNG — MƯƠNG SÂU 0.8 m CHIA NHÓM 5 LUỐNG", [
        f"  · {KQ_ROWS} luống dài {row_len:.0f} m, cách nhau {row_pitch:.2f} m,"
        f" cây cách {tree_pitch:.1f} m",
        f"  · cứ {KQ_GROUP} luống có 1 mương rộng {KQ_DITCH_W} m, SÂU"
        f" {KQ_DITCH_DEPTH} m, cách luống gần nhất {KQ_DITCH_CLEAR} m",
        f"  · mương ngang hai đầu luống, cách cây cuối {KQ_END_DITCH_GAP} m",
        "  · va chạm = THÂN cây (tán đặt cao 0.85 m để robot chui dưới)",
        "  · nền chia tấm, chừa khe đúng chỗ mương -> robot rơi được (hố thật)",
        "",
        "  Lối đi BÊN TRONG (không giáp mương):",
        "    [" + ", ".join(f"{v:g}" for v in aisles) + "]",
        f"    row_length = {row_len:g}   headland = 1.0 (giữ cách mương đầu >0.5 m)",
    ])
    world_prelude(L)

    x_lo = -half - KQ_END_DITCH_GAP - 6.0
    x_hi = half + KQ_END_DITCH_GAP + 6.0
    y_lo = ys[0] - KQ_DITCH_CLEAR - KQ_DITCH_W - 3.0
    y_hi = ys[-1] + KQ_DITCH_CLEAR + KQ_DITCH_W + 3.0
    a("    <!-- Nền chia tấm + mương là HỐ THẬT -->")
    kq_ground_with_holes(L, x_lo, x_hi, y_lo, y_hi, all_ditch_y, all_ditch_x,
                         KQ_DITCH_W)
    a("")
    a("    <!-- 10 luống tắc -->")
    for i, y in enumerate(ys):
        kq_tree_row(L, i, y, x0, n, tree_pitch)
    a("")
    a("  </world>")
    a("</sdf>")
    return "\n".join(L) + "\n"


def main() -> None:
    # Console Windows mặc định cp1252 -> in tiếng Việt sẽ lỗi; ép UTF-8.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Sinh world mô phỏng vườn cây ăn trái.")
    ap.add_argument("--layout", choices=["kumquat", "light", "full"],
                    default="kumquat",
                    help="kumquat (mặc định): vườn tắc 10 luống + mương; "
                         "light: bản cũ 4 hàng; full: bản chi tiết để chụp ảnh")
    ap.add_argument("--full", action="store_true",
                    help="tương đương --layout full (giữ cho script cũ)")
    ap.add_argument("--row-length", type=float, default=KQ_ROW_LEN,
                    help="chiều dài mỗi luống (m)")
    ap.add_argument("--row-pitch", type=float, default=KQ_ROW_PITCH,
                    help="khoảng cách giữa hai luống (m), tối thiểu ~1.9")
    ap.add_argument("--tree-pitch", type=float, default=KQ_TREE_PITCH,
                    help="khoảng cách giữa hai cây trong cùng luống (m)")
    ap.add_argument("--out", default=None, help="đường dẫn file SDF đầu ra")
    args = ap.parse_args()

    if args.full:
        args.layout = "full"

    if args.layout == "full":
        name, text = "orchard_beds_full.sdf", build_full()
    elif args.layout == "light":
        name, text = "orchard_beds_light.sdf", build_light()
    else:
        name = "orchard_beds.sdf"
        text = build_kumquat(args.row_length, args.row_pitch, args.tree_pitch)

    out = args.out or os.path.join(WORLDS, name)

    # Cổng kiểm tra: SDF phải là XML hợp lệ TRƯỚC khi ghi.
    # Bắt được lỗi thật đã xảy ra: chú thích chứa "--" là KHÔNG hợp lệ trong XML.
    try:
        xml.etree.ElementTree.fromstring(text)
    except xml.etree.ElementTree.ParseError as exc:
        raise SystemExit(f"LỖI: XML không hợp lệ, KHÔNG ghi file — {exc}") from exc

    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    if args.layout == "kumquat":
        ys, ditch = kq_row_y(pitch=args.row_pitch)
        aisles = kq_aisles(ys, args.row_pitch)
        print(f"wrote {out} ({len(text.splitlines())} dòng)")
        print(f"  {KQ_ROWS} luống dài {args.row_length:g} m, cây cách {args.tree_pitch:g} m")
        print(f"  luống y  : {', '.join(f'{v:g}' for v in ys)}")
        print(f"  mương y  : {', '.join(f'{v:g}' for v in ditch)}")
        print(f"  lối đi y : {', '.join(f'{v:g}' for v in aisles)}")
        print("  chạy mission:")
        print(f'    ros2 run claw_robot_description mow_mission --ros-args \\')
        print(f'      -p aisles:="[{", ".join(f"{v:g}" for v in aisles)}]" \\')
        print(f'      -p row_length:={args.row_length:g} -p headland:=1.0')
    else:
        print(f"wrote {out} ({len(text.splitlines())} dòng, "
              f"{text.count('<include>')} include)")


if __name__ == "__main__":
    main()
