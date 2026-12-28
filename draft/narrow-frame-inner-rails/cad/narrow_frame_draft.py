"""DRAFT Plan A: narrowed ladder chassis with direct inner-wall track cheeks
and a lower, open front sensor guard.  Baseline cad/ is never edited.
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


def _cyl_y(r, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, (y0 + y1) / 2, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0))
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _rhs_x(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 - 1, x1 + 1, y0 + wall, y1 - wall, z0 + wall, z1 - wall)
    return _finish(outer - inner, label, mat, color)


def _rhs_y(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 + wall, x1 - wall, y0 - 1, y1 + 1, z0 + wall, z1 - wall)
    return _finish(outer - inner, label, mat, color)


def _rhs_z(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 + wall, x1 - wall, y0 + wall, y1 - wall, z0 - 1, z1 + 1)
    return _finish(outer - inner, label, mat, color)


def chassis_parts():
    ss = metals.stainless()
    steel = metals.mild_steel()
    parts = []
    # Narrowed main side rails: left Y205..245, right Y-245..-205, Z200..230.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 205.0, sy * 245.0))
        rail = _rhs_x(-500, 500, y0, y1, 200, 230, 2.5,
                      f"narrow_side_rail_{side}_RHS40x30x2_5_SS304", ss, "#64748b")
        for xc in (-30.0, 270.0):
            for dx in (-10.0, 10.0):
                hy0, hy1 = sorted((sy * 200.5, sy * 209.0))
                rail = rail - _cyl_y(4.5, hy0, hy1, xc + dx, 214.0)
        parts.append(rail)
    # Center front/rear crossmembers between rails Y-205..205, Z200..240.
    parts.append(_rhs_y(470, 500, -205, 205, 200, 240, 1.5,
                        "narrow_crossmember_front_SS304", ss))
    parts.append(_rhs_y(-500, -470, -205, 205, 200, 240, 1.5,
                        "narrow_crossmember_rear_SS304", ss))
    # Mid ladder crossmembers (below battery/control cradles).
    for i, (xc0, xc1) in enumerate(((-130, -100), (160, 190), (360, 390)), start=1):
        parts.append(_rhs_y(xc0, xc1, -205, 205, 200, 228, 1.5,
                            f"narrow_crossmember_mid_{i}_SS304", ss))
    # Outboard front/rear beams outboard of rails, carry E-stop/LIFT outriggers.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 245.0, sy * 385.0))
        parts.append(_rhs_x(470, 500, y0, y1, 200, 240, 1.5,
                            f"narrow_front_outrigger_beam_{side}_SS304", ss))
        parts.append(_rhs_x(-500, -470, y0, y1, 200, 240, 1.5,
                            f"narrow_rear_outrigger_beam_{side}_SS304", ss))
        # LIFT front/rear pad shelves (top Z240 touches LIFT pads Z240..243).
        parts.append(_box(405, 470, y0, y1, 235, 240,
                          f"narrow_front_lift_shelf_{side}_SS304_5mm", ss, "#64748b"))
        y0r, y1r = sorted((sy * 340.0, sy * 385.0))
        parts.append(_box(-470, -405, y0r, y1r, 235, 240,
                          f"narrow_rear_lift_shelf_{side}_SS304_5mm", ss, "#64748b"))
        # small gusset under front/rear lift shelves
        parts.append(_box(430, 470, *sorted((sy * 335.0, sy * 340.0)), 200, 235,
                          f"narrow_front_lift_gusset_{side}_SS304_5mm", ss, "#64748b"))
        parts.append(_box(-470, -430, *sorted((sy * 335.0, sy * 340.0)), 200, 235,
                          f"narrow_rear_lift_gusset_{side}_SS304_5mm", ss, "#64748b"))
        # P3/P4 mower mount arms/drops adapted to new rail rear ends.
        y0m, y1m = sorted((sy * 235.0, sy * 300.0))
        parts.append(_rhs_x(-540, -500, y0m, y1m, 200, 240, 4.0,
                            f"narrow_mower_mount_arm_{side}_SS400", steel, "#4b5563"))
        parts.append(_rhs_x(-560, -540, y0m, y1m, 160, 240, 4.0,
                            f"narrow_mower_mount_drop_{side}_SS400", steel, "#4b5563"))
    # New cradle top plates Z230..232 preserve battery/control bottoms at Z232.
    parts.append(_box(-115, 425, -325, -80, 230, 232,
                      "narrow_battery_cradle_top_SS304_2mm", ss, "#6b7280"))
    parts.append(_box(-460, -180, -325, -80, 230, 232,
                      "narrow_control_cradle_top_SS304_2mm", ss, "#6b7280"))
    stations = [("battery", i, xc) for i, xc in enumerate((-80, 20, 120, 220, 320, 410), start=1)]
    stations += [("control", i, xc) for i, xc in enumerate((-445, -355, -265, -190), start=1)]
    for kind, i, xc in stations:
        # outer wing Z202..230, Y-325..-248 (right rail outer face Y=-245)
        parts.append(_box(xc - 2.5, xc + 2.5, -325, -248, 202, 230,
                          f"narrow_{kind}_cradle_rib_outer_{i}", steel, "#4b5563"))
        parts.append(_box(xc - 6, xc + 6, -248, -245, 202, 230,
                          f"{kind}_rib_weld_pad_{i}__WELD_FAT80_fillet3mm", steel, "#374151"))
        # inner wing Z202..230, Y-205..-80 touches rail inner face at Y=-205
        parts.append(_box(xc - 2.5, xc + 2.5, -205, -80, 202, 230,
                          f"narrow_{kind}_cradle_rib_inner_{i}", steel, "#4b5563"))
    # Direct inner-wall cheeks (carrier) and hardware.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        def yy(a, b):
            return sorted((sy * a, sy * b))
        # one common backing bar per side inside the new rail inner wall
        by0, by1 = yy(207.5, 211.5)
        bar = _box(-60, 300, by0, by1, 204, 224)
        for xc in (-30.0, 270.0):
            for dx in (-10.0, 10.0):
                bar = bar - _cyl_y(4.5, *yy(206, 213), xc + dx, 214.0)
                # nyloc behind bar (toward centre of rail hollow)
                ny0, ny1 = yy(211.5, 217.5)
                nut = _cyl_y(7.5, ny0, ny1, xc + dx, 214.0) - _cyl_y(4.0, *yy(210.5, 218.5), xc + dx, 214.0)
                parts.append(_finish(nut, f"narrow_cheek_nyloc_M8_{side}_{int(xc)}_{'L' if dx<0 else 'R'}", ss, "#94a3b8"))
        parts.append(_finish(bar, f"narrow_common_backing_bar_{side}_SS304_4mm", ss, "#94a3b8"))
        for xi, xc in enumerate((-30.0, 270.0), start=1):
            # cheek pad on inner frame plate + short foot + riser to rail inner wall
            shape = _box(xc - 20, xc + 20, *yy(222.0, 226.5), 108, 134)
            shape = shape + _box(xc - 20, xc + 20, *yy(202.0, 226.5), 128, 134)
            shape = shape + _box(xc - 20, xc + 20, *yy(202.0, 205.0), 130, 230)
            shape = shape + _box(xc - 9, xc + 9, *yy(205.0, 220.5), 134, 145)
            # M8 holes: 2 rail bolts (axis Y, Z214) + 2 frame bolts (axis Y, Z119)
            for dx in (-10.0, 10.0):
                shape = shape - _cyl_y(4.5, *yy(201, 206), xc + dx, 214.0)
                shape = shape - _cyl_y(4.5, *yy(221, 227), xc + dx, 119.0)
            parts.append(_finish(shape, f"narrow_inner_wall_cheek_{side}_{xi}_SS304", ss, "#64748b"))
            for dx in (-10.0, 10.0):
                # M8 rail bolt: head outside cheek (centre side) + shank into rail/backing
                hy0, hy1 = yy(196.5, 202.0)
                sy0, sy1 = yy(202.0, 217.5)
                bolt = _cyl_y(6.5, hy0, hy1, xc + dx, 214.0) + _cyl_y(4.0, sy0, sy1, xc + dx, 214.0)
                parts.append(_finish(bolt, f"narrow_cheek_bolt_M8_{side}_{xi}_{'L' if dx<0 else 'R'}", ss, "#334155"))
                # M8 frame bolt: head outside pad + shank through pad to frame face
                hy0, hy1 = yy(216.0, 222.0)
                sy0, sy1 = yy(222.0, 226.5)
                bolt = _cyl_y(6.5, hy0, hy1, xc + dx, 119.0) + _cyl_y(4.0, sy0, sy1, xc + dx, 119.0)
                parts.append(_finish(bolt, f"narrow_frame_bolt_M8_{side}_{xi}_{'L' if dx<0 else 'R'}", ss, "#334155"))
                # weld-nut M8 on outside face of track inner frame plate
                ny0, ny1 = yy(228.5, 234.5)
                nut = _cyl_y(7.5, ny0, ny1, xc + dx, 119.0) - _cyl_y(4.0, *yy(227.5, 235.5), xc + dx, 119.0)
                parts.append(_finish(nut, f"narrow_frame_weldnut_M8_{side}_{xi}_{'L' if dx<0 else 'R'}", ss, "#94a3b8"))
    return parts


def guard_parts():
    ss = metals.stainless()
    parts = []
    # Low, slim open front guard: Z300..500 (was solid slab Z300..660).
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 82.0, sy * 90.0))
        parts.append(_box(500, 508, y0, y1, 300, 500,
                          f"sensor_guard_low_upright_{side}_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 300, 306,
                      "sensor_guard_low_lower_rail_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 494, 500,
                      "sensor_guard_low_upper_rail_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 397, 402,
                      "sensor_guard_low_mid_rail_SS304", ss, "#64748b"))
    # Small camera pad support bracket under the pad (pad bottom Z600).
    parts.append(_box(495, 520, -25, 25, 596, 600,
                      "camera_pad_support_bracket_SS304", ss, "#94a3b8"))
    return parts


@model
def narrow_frame_chassis_draft():
    return bd.Compound(children=chassis_parts(), label="narrow_frame_chassis_draft")


@model
def sensor_guard_low_draft():
    return bd.Compound(children=guard_parts(), label="sensor_guard_low_draft")


def _base_robot():
    from p6_robot import _robot_parts
    from battery_tray_draft import tray_parts
    from sensor_estop_draft import sensor_parts
    from underbody_mud_drainage_draft import underbody_parts
    from rear_cutter_flail_draft import flail_parts
    from robot_dock_interface_draft import receiver_parts
    skip = {"p6_chassis_thin", "sensor_front_guard_bar", "battery_pack_8s_100ah_ip67", "p3_rear_deck"}
    parts = [p for p in _robot_parts() if p.label not in skip]
    parts.extend(tray_parts())
    parts.append(_box(-105, 415, -325, -85, 243.5, 463.5,
                      "battery_23kg_reference_raised_11p5mm", None, "#1d4ed8"))
    parts.extend(sensor_parts())
    parts.extend(underbody_parts())
    parts.extend(flail_parts())
    parts.extend(receiver_parts())
    return parts


@model
def p6_robot_narrow_frame_full_drafts():
    return bd.Compound(children=_base_robot() + chassis_parts() + guard_parts(),
                       label="p6_robot_narrow_frame_full_drafts")


@model
def p6_docked_post_a_narrow_frame_full_drafts():
    from compact_post_dock_draft import compact_post_dock_parts
    from track_chassis_interface_draft import post_mount_parts
    parts = _base_robot() + chassis_parts() + guard_parts() + compact_post_dock_parts() + post_mount_parts()
    return bd.Compound(children=parts, label="p6_docked_post_a_narrow_frame_full_drafts")


if __name__ == "__main__":
    narrow_frame_chassis_draft()
    sensor_guard_low_draft()
    p6_robot_narrow_frame_full_drafts()
    p6_docked_post_a_narrow_frame_full_drafts()
