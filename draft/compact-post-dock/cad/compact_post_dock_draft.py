"""DRAFT compact post/wall-mounted contact dock for P6 — no baseline CAD edits.

Contact head target <=190 x 170 x 230 mm. Head envelope:
X 531..715 (184), Y -85..85 (170), Z 215..440 (225).
Front pogo tips at X=531 mate with baseline robot charging pads
(X530..531, Y -110..-50 / 50..110, Z250..280). Active contact is at Z265
because baseline pads are Z250..280; module/gland lower lip reaches Z215.
No floor guide rails; no 220V supply on dock (only 29.2V DC + signal/IR glands).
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


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _ring_x(r_in, r_out, x0, x1, y, z, label=None, material=None, color="#6b7280"):
    s = _cyl_x(r_out, x0, x1, y, z) - _cyl_x(r_in, x0 - 1, x1 + 1, y, z)
    return _finish(s, label, material, color) if label else s


def _ring_z(r_in, r_out, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = _cyl_z(r_out, z0, z1, x, y) - _cyl_z(r_in, z0 - 1, z1 + 1, x, y)
    return _finish(s, label, material, color) if label else s


def compact_post_dock_parts():
    ss = metals.stainless()
    brass = metals.brass()
    pa6 = plastics.nylon()
    pom = plastics.pom()
    parts = []

    # Main compact enclosure: hollow 2 mm SS304 shell X567..711,Y-85..85,Z230..425.
    outer = _box(567, 711, -85, 85, 230, 425)
    inner = _box(569, 709, -83, 83, 232, 423)
    shell = _finish(outer - inner, "compact_post_head_shell_SS304_2mm", ss, "#64748b")
    parts.append(shell)

    # 4-hole rear mounting plate SS304 4 mm: X711..715,Y-85..85,Z230..425.
    plate = _box(711, 715, -85, 85, 230, 425)
    for i, (yc, zc) in enumerate(((62, 270), (62, 385), (-62, 270), (-62, 385)), start=1):
        plate = plate - _cyl_x(4.5, 710, 716, yc, zc)
    parts.append(_finish(plate, "rear_4hole_mount_plate_SS304_4mm", ss, "#475569"))

    # Two PA6 contact housings X545..567, Y +/-45..85, Z235..280.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 45.0, sy * 85.0))
        parts.append(_box(545, 567, y0, y1, 235, 272,
                          f"contact_housing_{side}_PA6", pa6, "#0f766e"))

    # 4 pogo pins OD14, axis X, tip X531, base X545, Z265, stroke length 14 mm.
    for i, yc in enumerate((-78.0, -58.0, 58.0, 78.0), start=1):
        parts.append(_cyl_x(7.0, 531, 545, yc, 265,
                            f"pogo_pin_{i}_D14_stroke14", brass, "#d97706"))

    # Sloped 15-degree rain hood, X~531.7..553.7,Y-85..85,Z~272.5..279.9,
    # with two SS304 support posts fused into the hood part.
    ang = 15.0
    roof = bd.Box(22.0 / math.cos(math.radians(ang)), 170.0, 1.5)
    roof = bd.Pos(542.5, 0.0, 276.2) * (bd.Rot(0, -ang, 0) * roof)
    for i, yc in enumerate((-70.0, 70.0), start=1):
        roof = roof + _cyl_z(4.0, 272, 277.1, 548.0, yc)
    parts.append(_finish(roof, "sloped_rain_hood_15deg_SS304_with_supports", ss, "#94a3b8"))

    # Two cone guide pins, axis X, tip X531 R4, base X567 R10, Y +/-75, Z225.
    for i, yc in enumerate((-75.0, 75.0), start=1):
        cone = bd.Pos((531 + 567) / 2.0, yc, 225.0) * (
            bd.Rot(0, 90, 0) * bd.Cone(4.0, 10.0, 36.0)
        )
        parts.append(_finish(cone, f"cone_guide_pin_{i}_SS304_L36", ss, "#94a3b8"))

    # Compact IR beacon on top of the head, Z425..440.
    parts.append(_box(650, 680, -15, 15, 425, 440,
                      "ir_beacon_top_Z440", None, "#f59e0b"))

    # Two IP67 glands on the bottom (no 220V on dock): 29.2V DC and signal/IR.
    for i, (yc, name) in enumerate(((-25.0, "dc_29v2"), (25.0, "signal_ir")), start=1):
        parts.append(_cyl_z(8.0, 215, 230, 670, yc,
                            f"bottom_gland_{name}_IP67", brass, "#b45309"))
        parts.append(_ring_z(8.0, 12.0, 220, 226, 670, yc,
                             f"bottom_gland_{name}_locknut", brass, "#b45309"))
    return parts


@model
def p6_compact_post_dock_draft():
    return bd.Compound(children=compact_post_dock_parts(), label="p6_compact_post_dock_draft")


@model
def p6_docked_post_dock_draft():
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts_reference"
    return bd.Compound(children=[robot] + compact_post_dock_parts(), label="p6_docked_post_dock_draft")


if __name__ == "__main__":
    p6_compact_post_dock_draft()
    p6_docked_post_dock_draft()
