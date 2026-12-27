"""DRAFT sensor / harness / E-stop / lifting-anchor CAD for P6.

Baseline eb1f63d is NOT edited. This script layers new provisional parts on
`p6_robot_with_battery_tray_draft` from the separate battery-tray draft branch.
All new geometry is PROVISIONAL_DFM; FOV/bend/hand access PENDING_TEST; lifting
and E-stop loads UNVERIFIED_CERT. Gate remains CLOSED / prototype batch HOLD.
"""

import math
import build123d as bd
from bd_materials import metals, plastics
from cad import model


def _finish(s, label, material, color):
    s.label = label
    if material is not None:
        s.material = material
    s.color = color
    return s


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _cyl_x(r, x0, x1, y, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, y, z) * (bd.Rot(0, 90, 0) * bd.Cylinder(r, x1 - x0))
    return _finish(s, label, material, color) if label else s


def _cyl_y(r, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, (y0 + y1) / 2, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0))
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _ring_x(r_in, r_out, x0, x1, y, z, label=None, material=None, color="#6b7280"):
    s = _cyl_x(r_out, x0, x1, y, z) - _cyl_x(r_in, x0 - 1, x1 + 1, y, z)
    return _finish(s, label, material, color) if label else s


def _ring_y(r_in, r_out, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = _cyl_y(r_out, y0, y1, x, z) - _cyl_y(r_in, y0 - 1, y1 + 1, x, z)
    return _finish(s, label, material, color) if label else s


def _ring_z(r_in, r_out, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = _cyl_z(r_out, z0, z1, x, y) - _cyl_z(r_in, z0 - 1, z1 + 1, x, y)
    return _finish(s, label, material, color) if label else s


def _path_segments(points, radius, material, color="#111827"):
    """Fuse axis-aligned/orthogonal cable segments between consecutive points."""
    shape = None
    for (x0, y0, z0), (x1, y1, z1) in zip(points, points[1:]):
        if abs(x1 - x0) > 1e-6 and abs(y1 - y0) < 1e-6 and abs(z1 - z0) < 1e-6:
            s = _cyl_x(radius, min(x0, x1), max(x0, x1), y0, z0)
        elif abs(y1 - y0) > 1e-6 and abs(x1 - x0) < 1e-6 and abs(z1 - z0) < 1e-6:
            s = _cyl_y(radius, min(y0, y1), max(y0, y1), x0, z0)
        elif abs(z1 - z0) > 1e-6 and abs(x1 - x0) < 1e-6 and abs(y1 - y0) < 1e-6:
            s = _cyl_z(radius, min(z0, z1), max(z0, z1), x0, y0)
        else:
            # diagonal seg: simple bounding union via two orthogonal segments
            s = _cyl_x(radius, min(x0, x1), max(x0, x1), y0, z0)
            s = s + _cyl_y(radius, min(y0, y1), max(y0, y1), x1, z1)
        shape = s if shape is None else shape + s
    shape.material = material
    shape.color = color
    return shape


def sensor_parts():
    ss = metals.stainless()
    steel = metals.mild_steel()
    pom = plastics.pom()
    rubber = plastics.rubber()
    abs_ = plastics.abs_()
    brass = metals.brass()
    parts = []

    # ---------------- IMU datum pad + dampers + module ---------------------
    parts.append(_box(-515, -455, -30, 30, 240, 243, "IMU_datum_pad_SS304_3mm", ss, "#64748b"))
    # four silicone isolation pads under module corners
    for i, (dx, dy) in enumerate(((16, 16), (16, -16), (-16, 16), (-16, -16)), start=1):
        parts.append(_ring_z(3.5, 6.0, 243, 246, -485 + dx, dy,
                             f"IMU_silicone_isolation_pad_{i}", rubber, "#111827"))
    # four silicone grommets + M4 screws outside module footprint
    for i, (dx, dy) in enumerate(((24, 24), (24, -24), (-24, 24), (-24, -24)), start=1):
        parts.append(_ring_z(2.2, 5.0, 243, 246, -485 + dx, dy,
                             f"IMU_M4_grommet_{i}", rubber, "#111827"))
        parts.append(_cyl_z(2.0, 243, 249, -485 + dx, dy, f"IMU_M4_screw_shank_{i}", ss, "#d1d5db"))
        parts.append(_cyl_z(4.0, 249, 252, -485 + dx, dy, f"IMU_M4_screw_head_{i}", ss, "#9ca3af"))
    parts.append(_box(-505, -465, -20, 20, 246, 261, "IMU_module_40x40x15", abs_, "#1f2937"))
    parts.append(_cyl_z(6, 261, 265, -482, 0, "IMU_connector_M8_P67", pom, "#0f766e"))

    # ---------------- optional camera/depth pad (below LiDAR scan) --------
    # Baseline front guard bar is X500..508,Y+/-90,Z300..660; pad starts at X508.
    parts.append(_box(508, 520, -25, 25, 600, 603,
                      "camera_depth_pad_reserve_SS304_3mm", ss, "#64748b"))

    # ---------------- 2x M12 bulkheads on box rear face X=-450 -------------
    for i, (yc, zc) in enumerate(((-170.0, 300.0), (-130.0, 300.0)), start=1):
        parts.append(_cyl_x(8.0, -464, -450, yc, zc, f"M12_bulkhead_body_{i}", brass, "#b45309"))
        parts.append(_ring_x(8.0, 11.0, -458, -452, yc, zc, f"M12_bulkhead_nut_{i}", brass, "#b45309"))

    # ---------------- harness routes (radius4=24V OD8; radius3=signal OD6)
    left_pts = [(-464, -170, 300), (-482, -170, 300), (-482, -170, 290),
                (-482, 360, 290), (455, 360, 290), (455, 360, 264)]
    right_pts = [(-464, -130, 300), (-492, -130, 300), (-492, -130, 282),
                 (-492, -360, 282), (455, -360, 282), (455, -360, 264)]
    # branches: IMU and RTK from left main at X=-482,Y=0,Z=290
    imu_pts = [(-482, 0, 290), (-482, 0, 265)]
    rtk_pts = [(-482, 0, 290), (-330, 0, 290), (-330, 0, 264)]
    # fuse main + IMU/RTK branches into one harness part (avoids overlapping
    # separate cylinders at the junction; it is still one cable assembly)
    left_harness = (_path_segments(left_pts, 4.0, rubber, "#111827")
                    + _path_segments(imu_pts, 3.0, rubber, "#111827")
                    + _path_segments(rtk_pts, 3.0, rubber, "#111827"))
    parts.append(_finish(left_harness, "harness_24V_left_route_with_IMU_RTK_branches", rubber, "#111827"))
    parts.append(_finish(_path_segments(right_pts, 3.0, rubber), "harness_signal_right_route_OD6", rubber, "#111827"))
    parts.append(_cyl_z(5, 260, 264, -328, 0, "RTK_M12_connector_P67", pom, "#0f766e"))

    # cable clamps: left/right side rails every 250 mm + two rear crossmember clamps
    for i, xc in enumerate((-200.0, 50.0, 300.0), start=1):
        parts.append(_ring_x(4.2, 7.0, xc - 4, xc + 4, 360.0, 290.0,
                             f"clamp_left_{i}_POM", pom, "#f59e0b"))
        parts.append(_cyl_z(3.0, 240, 283, xc, 360.0, f"clamp_left_{i}_SS304_post", ss, "#6b7280"))
        parts.append(_ring_x(3.2, 6.0, xc - 4, xc + 4, -360.0, 282.0,
                             f"clamp_right_{i}_POM", pom, "#f59e0b"))
        parts.append(_cyl_z(3.0, 240, 276, xc, -360.0, f"clamp_right_{i}_SS304_post", ss, "#6b7280"))
    for i, (yc, r_in, r_out, rc_z, top, xc) in enumerate(((100.0, 4.2, 7.0, 290.0, 283, -482.0), (-250.0, 3.2, 6.0, 282.0, 276, -492.0)), start=1):
        parts.append(_ring_y(r_in, r_out, yc - 4, yc + 4, xc, rc_z,
                             f"clamp_rear_{i}_POM", pom, "#f59e0b"))
        parts.append(_cyl_z(3.0, 240, top, xc, yc, f"clamp_rear_{i}_SS304_post", ss, "#6b7280"))

    # ---------------- E-stop double: X=490,Y=+/-360,Z~265 ----------------
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 340.0, sy * 382.0))
        gy0f, gy1f = (340.0, 380.0) if sy > 0 else (-380.0, -340.0)
        # base plate SS304 3 mm on side rail top Z240
        parts.append(_box(461, 514, y0, y1, 240, 243,
                          f"estop_{side}_base_SS304_3mm", ss, "#64748b"))
        # U-guard SS304 2 mm: rear, front and outboard walls
        parts.append(_box(461, 463, gy0f, gy1f, 243, 274,
                          f"estop_{side}_Uguard_rear", ss, "#9aa7b4"))
        parts.append(_box(512, 514, gy0f, gy1f, 243, 274,
                          f"estop_{side}_Uguard_front", ss, "#9aa7b4"))
        gy0, gy1 = (380.0, 382.0) if sy > 0 else (-382.0, -380.0)
        parts.append(_box(461, 514, gy0, gy1, 243, 274,
                          f"estop_{side}_Uguard_outboard", ss, "#9aa7b4"))
        # mushroom: stem R10 Z243..260 + head R20 Z260..265, centre (490, sy*360)
        stem = _cyl_z(10, 243, 260, 490, sy * 360)
        head = _cyl_z(20, 260, 265, 490, sy * 360)
        mushroom = _finish(stem + head, f"estop_{side}_mushroom_dia40_2NC", abs_, "#dc2626")
        parts.append(mushroom)
        # POM connector block on rear guard wall (cable enters top at Z264)
        by0, by1 = sorted((sy * 352.0, sy * 368.0))
        parts.append(_box(455, 461, by0, by1, 252, 264,
                          f"estop_{side}_connector_block_POM", pom, "#f59e0b"))

    # ---------------- 4 lifting anchors LIFT-A1..A4 ------------------------
    # pads SS304 3 mm 40x40 at X=+/-430,Y=+/-360,Z240; M8 stud + eye ring.
    for i, (xc, yc) in enumerate(((430.0, 360.0), (430.0, -360.0),
                                  (-430.0, 360.0), (-430.0, -360.0)), start=1):
        parts.append(_box(xc - 20, xc + 20, yc - 20, yc + 20, 240, 243,
                          f"LIFT_A{i}_pad_SS304_3mm_40x40", ss, "#64748b"))
        stud = _cyl_z(4.0, 243, 253, xc, yc)
        torus = bd.Pos(xc, yc, 263.0) * (bd.Rot(90, 0, 0) * bd.Torus(11.0, 3.0))
        eye = _finish(stud + torus, f"LIFT_A{i}_M8_eye_Dring", steel, "#6b7280")
        parts.append(eye)
    return parts


@model
def sensor_estop_draft():
    return bd.Compound(children=sensor_parts(), label="sensor_estop_draft")


def _tray_robot_shape():
    from battery_tray_draft import p6_robot_with_battery_tray_draft
    return p6_robot_with_battery_tray_draft().shape


@model
def p6_robot_with_battery_tray_and_sensor_draft():
    robot = _tray_robot_shape()
    robot.label = "p6_robot_with_battery_tray_draft_reference"
    return bd.Compound(children=[robot] + sensor_parts(),
                       label="p6_robot_with_battery_tray_and_sensor_draft")


@model
def p6_docked_draft():
    from p6_robot import _dock_parts
    robot = p6_robot_with_battery_tray_and_sensor_draft().shape
    robot.label = "p6_robot_with_battery_tray_and_sensor_draft"
    dock = bd.Compound(children=_dock_parts(), label="p6_dock_baseline")
    return bd.Compound(children=[robot, dock], label="p6_docked_draft")


if __name__ == "__main__":
    sensor_estop_draft()
    p6_robot_with_battery_tray_and_sensor_draft()
    p6_docked_draft()
