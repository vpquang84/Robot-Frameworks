"""DRAFT Compact Contact Dock for P6 — separate branch, no baseline CAD edits.

Target envelope: <=200 (X) x 280 (Y) x 280 (Z) mm.
Front contact tips at X=531 mate with the baseline robot charging pads at
X530..531, Y -110..-50 / 50..110, Z250..280.  Dock occupies X531..731,
Y -140..140, Z0..280. No floor guide rails, no on-dock 220 V supply; only a
low-voltage 29.2 V DC cable gland at the rear.  New geometry PROVISIONAL_DFM;
contact wear/water ingress PENDING_TEST.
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


def compact_dock_parts():
    ss = metals.stainless()
    steel = metals.mild_steel()
    brass = metals.brass()
    pom = plastics.pom()
    pa6 = plastics.nylon()
    rubber = plastics.rubber()
    parts = []

    # Base 2 mm SS304, X545..731,Y-140..140,Z0..2 (190 mm behind front tips)
    parts.append(_box(545, 731, -140, 140, 0, 2, "compact_dock_base_SS304_2mm", ss, "#475569"))
    # Compact tower/backplate 3 mm SS304, X567..570,Y-130..130,Z2..280
    parts.append(_box(567, 570, -130, 130, 2, 280, "compact_dock_tower_SS304_3mm", ss, "#64748b"))

    # Two contact housings PA6/POM, X545..567, Y +/-45..115, Z220..272.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 45.0, sy * 115.0))
        parts.append(_box(545, 567, y0, y1, 220, 272,
                          f"contact_housing_{side}_PA6", pa6, "#0f766e"))

    # 4 pogo pins (2 per pad), axis X, tip X531, base X545, Z265, stroke length 14 mm.
    for i, yc in enumerate((-90.0, -70.0, 70.0, 90.0), start=1):
        parts.append(_cyl_x(7.0, 531, 545, yc, 265,
                            f"pogo_pin_{i}_D14_stroke14_copper", brass, "#d97706"))

    # 15-degree sloped rain hood above contacts: X531..553, Y -130..130, Z ~272.5..279.9
    ang = 15.0
    roof_len = 22.0 / math.cos(math.radians(ang))
    roof = bd.Box(roof_len, 260.0, 1.5)
    roof = bd.Pos(542.5, 0.0, 276.2) * (bd.Rot(0, -ang, 0) * roof)
    # two SS304 support posts from contact housing tops (Z272) into the hood;
    # fuse them into the hood part so there is no separate-part overlap.
    for i, yc in enumerate((-80.0, 80.0), start=1):
        roof = roof + _cyl_z(4.0, 272, 277.1, 548.0, yc)
    parts.append(_finish(roof, "sloped_rain_hood_15deg_SS304_with_supports", ss, "#94a3b8"))

    # Two cone guide pins, axis X, tips X531, base X567, Y +/-125, Z265.
    for i, yc in enumerate((-125.0, 125.0), start=1):
        cone = bd.Pos((531 + 567) / 2.0, yc, 265.0) * (
            bd.Rot(0, 90, 0) * bd.Cone(4.0, 10.0, 36.0)
        )
        parts.append(_finish(cone, f"cone_guide_pin_{i}_SS304_L36", ss, "#94a3b8"))

    # Compact IR beacon on the top of the tower, Z260..280 (max Z=280).
    parts.append(_box(570, 590, -15, 15, 260, 280,
                      "ir_beacon_top_Z280", None, "#f59e0b"))

    # Low-voltage 29.2 V DC cable gland at rear of tower (X=570), Y0,Z80.
    parts.append(_cyl_x(8.0, 570, 588, 0.0, 80.0,
                        "dc_29v2_gland_body_IP67", brass, "#b45309"))
    parts.append(_ring_x(8.0, 12.0, 574, 580, 0.0, 80.0,
                         "dc_gland_locknut_IP67", brass, "#b45309"))
    parts.append(_cyl_x(5.0, 588, 650, 0.0, 80.0,
                        "dc_cable_29v2_stub_OD10", rubber, "#111827"))
    return parts


@model
def p6_compact_dock_draft():
    return bd.Compound(children=compact_dock_parts(), label="p6_compact_dock_draft")


@model
def p6_docked_compact_draft():
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts_reference"
    return bd.Compound(children=[robot] + compact_dock_parts(), label="p6_docked_compact_draft")


if __name__ == "__main__":
    p6_compact_dock_draft()
    p6_docked_compact_draft()
