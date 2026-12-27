"""DRAFT track-chassis carriers and dock post/wall support references for P6.

No baseline cad/ files are edited. All new geometry is PROVISIONAL_DFM.
- track_chassis_carrier_draft: 4 SS304 8 mm carrier brackets bolting each side
  rail outer face to the track_unit_light outer frame plate; bracket route is
  outside the belt / outside U1-U9 and enters the track loop only below the top
  belt run. Keeps the 1.2 mm nominal gap at side-rail bottom Z200 unchanged.
- dock_post_mount_draft: Option A, 60x60x3 SS304 post + base plate + 8 mm
  flange matching the compact post dock 4-M8 pattern (Y+/-62, Z270/385).
- dock_wall_mount_draft: Option B, wall plate + two hollow arms + matching flange.
Both dock supports stay behind X=715 and do not add mass to the P6 robot.
"""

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


def _cyl_y(r, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, (y0 + y1) / 2, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0))
    return _finish(s, label, material, color) if label else s


def carrier_parts():
    ss = metals.stainless()
    parts = []
    for side, sy in (("left", 1.0), ("right", -1.0)):
        # Inner-frame L carriers.  Positions X=0 and X=+250 keep the top arm
        # above the belt (belt top at X=0 is ~176.7, at X=250 ~163.2) and keep
        # 8 mm vertical gap below the right-side battery/control weld pads.
        for xi, xc in enumerate((0.0, 250.0), start=1):
            def yy(a, b):
                return sorted((sy * a, sy * b))
            shape = None
            for box in (
                (xc - 15, xc + 15, *yy(220.5, 226.5), 108, 134),  # pad on inner face of inner frame plate
                (xc - 12, xc + 12, *yy(198.5, 226.5), 128, 134),  # lower link to frame plate
                (xc - 12, xc + 12, *yy(198.5, 203.5), 130, 200),  # vertical riser inboard of belt (1.5 mm gap U2)
                (xc - 9, xc + 9, *yy(203.5, 220.5), 134, 145),    # gusset web below top run
                (xc - 10, xc + 10, *yy(198.5, 366), 188, 194),    # lighter top arm above belt, 11.3 mm min belt gap
                (xc - 10, xc + 10, *yy(341, 366), 193.5, 200),    # outboard adapter riser to side rail bottom
            ):
                b = _box(*box)
                shape = b if shape is None else shape + b
            # 2 x M6 clearance holes through pad on inner frame plate
            for dx in (-7.0, 7.0):
                shape = shape - _cyl_y(3.25, *yy(219, 227), xc + dx, 118.0)
            # 2 x M8 clearance holes (axis Z) through top arm + adapter riser
            for zy in (346.0, 362.0):
                shape = shape - _cyl_z(4.5, 185, 201, xc, sy * zy)
            parts.append(_finish(shape, f"inner_carrier_{side}_{xi}_L_gusseted_SS304",
                                 ss, "#64748b"))
            # 2 x M6 bolts + weld-nuts on inner track frame plate (2 mm wall)
            for j, dx in enumerate((-7.0, 7.0), start=1):
                hy0, hy1 = yy(215.0, 220.5)
                sy0, sy1 = yy(220.5, 226.5)
                bolt = _cyl_y(5.5, hy0, hy1, xc + dx, 118.0) + _cyl_y(3.2, sy0, sy1, xc + dx, 118.0)
                parts.append(_finish(bolt, f"inner_carrier_bolt_M6_{side}_{xi}_{j}", ss, "#334155"))
                ny0, ny1 = yy(228.5, 233.5)
                nut = _cyl_y(5.0, ny0, ny1, xc + dx, 118.0) - _cyl_y(3.2, ny0 - 1, ny1 + 1, xc + dx, 118.0)
                parts.append(_finish(nut, f"inner_frame_weldnut_M6_{side}_{xi}_{j}", ss, "#94a3b8"))
            # SS304 3 mm backing plate in side-rail hollow + nyloc above it
            by0, by1 = yy(342.0, 366.0)
            backing = _box(xc - 30, xc + 30, by0, by1, 201.5, 204.5)
            for zy in (346.0, 362.0):
                backing = backing - _cyl_z(4.5, 200, 206, xc, sy * zy)
            parts.append(_finish(backing, f"side_rail_inner_backing_plate_{side}_{xi}_SS304_3mm",
                                 ss, "#94a3b8"))
            for j, zy in enumerate((346.0, 362.0), start=1):
                nut = _cyl_z(7.5, 204.5, 210.5, xc, sy * zy) - _cyl_z(4.0, 203.5, 211.5, xc, sy * zy)
                parts.append(_finish(nut, f"side_rail_inner_nyloc_M8_{side}_{xi}_{j}", ss, "#94a3b8"))
    return parts


def _tray(x0, x1, label, mat):
    """Open SS304 cable tray below the two bottom glands; slots for drainage."""
    shape = _box(x0, x1, -45, 45, 175, 176.2)
    shape = shape + _box(x0, x1, -45, -43.8, 175, 185)
    shape = shape + _box(x0, x1, 43.8, 45, 175, 185)
    # drain slots in bottom, away from walls
    for xc in (x0 + 32.0, x1 - 32.0):
        shape = shape - _box(xc - 6, xc + 6, -20, 20, 174, 177)
    return _finish(shape, label, mat, "#64748b")


def _dock_flange_holes(shape):
    # 4 x M8 through holes match the compact post dock rear plate.
    for yc, zc in ((62, 270), (62, 385), (-62, 270), (-62, 385)):
        shape = shape - _cyl_x(4.5, 714, 724, yc, zc)
    return shape


def post_mount_parts():
    ss = metals.stainless()
    parts = []
    # 8 mm flange behind dock rear plate X711..715; holes align at Y+/-62,Z270/385.
    flange = _box(715, 723, -85, 85, 230, 425)
    flange = _dock_flange_holes(flange)
    parts.append(_finish(flange, "post_A_flange_M8_4holes_SS304_8mm", ss, "#64748b"))
    # 60x60x3 square tube post, X723..783,Y-30..30,Z10..450; hollow.
    outer = _box(723, 783, -30, 30, 10, 450)
    inner = _box(726, 780, -27, 27, 13, 447)
    parts.append(_finish(outer - inner, "post_A_tube_60x60x3_SS304", ss, "#475569"))
    # base plate 10 mm SS304, 4 x diameter 14 anchor holes to concrete/steel base.
    base = _box(700, 806, -80, 80, 0, 10)
    for xc, yc in ((712, 64), (712, -64), (794, 64), (794, -64)):
        base = base - _cyl_z(7.0, -1, 11, xc, yc)
    parts.append(_finish(base, "post_A_base_plate_10mm_4xM12_holes", ss, "#475569"))
    # Cable tray from dock bottom glands X670 to post front X723; below locknuts.
    parts.append(_tray(670, 723, "post_A_cable_tray_SS304_sloped_slots", ss))
    return parts


def wall_mount_parts():
    ss = metals.stainless()
    parts = []
    flange = _box(715, 723, -85, 85, 230, 425)
    flange = _dock_flange_holes(flange)
    parts.append(_finish(flange, "wall_B_flange_M8_4holes_SS304_8mm", ss, "#64748b"))
    # two hollow 40x30x3 SS304 arms at bottom/top of flange, from X723 to wall X815
    for i, (z0, z1) in enumerate(((250, 280), (390, 420)), start=1):
        outer = _box(723, 815, -20, 20, z0, z1)
        inner = _box(726, 812, -17, 17, z0 + 3, z1 - 3)
        parts.append(_finish(outer - inner, f"wall_B_arm_{i}_40x30x3_SS304", ss, "#475569"))
    # wall plate 8 mm SS304 X815..823,Y-150..150,Z170..455, 4 anchor holes dia12.
    wall = _box(815, 823, -150, 150, 170, 455)
    for yc, zc in ((-110, 220), (110, 220), (-110, 420), (110, 420)):
        wall = wall - _cyl_x(6.0, 814, 824, yc, zc)
    parts.append(_finish(wall, "wall_B_plate_8mm_4xM10_anchor_holes", ss, "#475569"))
    # Cable tray from glands X670 to wall plate X815; below locknuts.
    parts.append(_tray(670, 815, "wall_B_cable_tray_SS304_sloped_slots", ss))
    return parts


@model
def track_chassis_carrier_draft():
    return bd.Compound(children=carrier_parts(), label="track_chassis_carrier_draft")


@model
def dock_post_mount_draft():
    return bd.Compound(children=post_mount_parts(), label="dock_post_mount_draft")


@model
def dock_wall_mount_draft():
    return bd.Compound(children=wall_mount_parts(), label="dock_wall_mount_draft")


@model
def p6_robot_full_3drafts_with_carrier_draft():
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts_reference"
    return bd.Compound(children=[robot] + carrier_parts(), label="p6_robot_full_3drafts_with_carrier_draft")


@model
def dock_post_mount_with_dock_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    return bd.Compound(children=compact_post_dock_parts() + post_mount_parts(),
                       label="dock_post_mount_with_dock_draft")


@model
def p6_docked_post_dock_with_post_mount_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts_reference"
    return bd.Compound(children=[robot] + compact_post_dock_parts() + post_mount_parts(),
                       label="p6_docked_post_dock_with_post_mount_draft")


@model
def dock_wall_mount_with_dock_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    return bd.Compound(children=compact_post_dock_parts() + wall_mount_parts(),
                       label="dock_wall_mount_with_dock_draft")


@model
def p6_docked_post_dock_with_wall_mount_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts_reference"
    return bd.Compound(children=[robot] + compact_post_dock_parts() + wall_mount_parts(),
                       label="p6_docked_post_dock_with_wall_mount_draft")


if __name__ == "__main__":
    track_chassis_carrier_draft()
    dock_post_mount_draft()
    dock_wall_mount_draft()
    p6_robot_full_3drafts_with_carrier_draft()
    dock_post_mount_with_dock_draft()
    p6_docked_post_dock_with_post_mount_draft()
    dock_wall_mount_with_dock_draft()
    p6_docked_post_dock_with_wall_mount_draft()
