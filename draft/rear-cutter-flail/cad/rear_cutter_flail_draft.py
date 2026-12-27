"""DRAFT rear cutter: single transverse flail rotor driven by belt.

Replaces the baseline twin-disc P3 cutting set with one belt-driven flail
rotor, pulleys, tensioner and throw guards.  Baseline P3 deck skirts, lips,
hangers and belt guard (U5/U6 interface) are retained from p3_light.
Also builds a separate single-cutter-bar alternative for mass/CoG comparison.
All new geometry PROVISIONAL_DFM; belt/torsion/wear tests PENDING_TEST.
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


def _cyl_y(r, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, (y0 + y1) / 2, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0))
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _ring_y(ri, ro, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = _cyl_y(ro, y0, y1, x, z) - _cyl_y(ri, y0 - 1, y1 + 1, x, z)
    return _finish(s, label, material, color) if label else s


def _ring_z(ri, ro, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = _cyl_z(ro, z0, z1, x, y) - _cyl_z(ri, z0 - 1, z1 + 1, x, y)
    return _finish(s, label, material, color) if label else s


def _leaves(shape, exclude_prefixes=()):
    lab = shape.label or ""
    if any(lab.startswith(p) for p in exclude_prefixes):
        return []
    ch = list(getattr(shape, "children", []) or [])
    if ch:
        out = []
        for c in ch:
            out.extend(_leaves(c, exclude_prefixes))
        return out
    return [shape]


KEEP_P3 = {
    "deck_skirt_left", "deck_skirt_right", "deck_front_lip", "deck_rear_lip",
    "deck_hanger_1", "deck_hanger_2", "belt_guard_2mm",
    "guard_post_1", "guard_post_2", "guard_post_3", "guard_post_4",
}
KEEP_SINGLE = (KEEP_P3 - {"belt_guard_2mm"}) | {
    "mower_motor_flange", "mower_motor_body", "mower_motor_shaft",
    "motor_pulley_steel", "motor_mount_plate",
}


def _base_p3_kept(keep):
    from p3_light import p3_light
    return [p for p in _leaves(p3_light().shape) if p.label in keep]


def _belt_loop_xz(c1, c2, r_out, r_in, y0, y1, label, rubber):
    """Equal-radius belt loop in an XZ plane at Y=y0..y1."""
    dx, dz = c2[0] - c1[0], c2[1] - c1[1]
    L = math.hypot(dx, dz)
    ang = -math.degrees(math.atan2(dz, dx))
    shape = _ring_y(r_in, r_out, y0, y1, c1[0], c1[1]) + _ring_y(r_in, r_out, y0, y1, c2[0], c2[1])
    rmid = (r_out + r_in) / 2.0
    thick = r_out - r_in
    ex, ez = dx / L, dz / L
    for sign in (1.0, -1.0):
        nx, nz = -ez * sign, ex * sign
        cx = (c1[0] + c2[0]) / 2.0 + nx * rmid
        cz = (c1[1] + c2[1]) / 2.0 + nz * rmid
        seg = bd.Box(L, y1 - y0, thick)
        seg = bd.Pos(cx, (y0 + y1) / 2.0, cz) * (bd.Rot(0, ang, 0) * seg)
        shape = shape + seg
    return _finish(shape, label, rubber, "#111827")


def flail_parts():
    ss = metals.stainless()
    steel = metals.mild_steel()
    pom = plastics.pom()
    rubber = plastics.rubber()
    parts = _base_p3_kept(KEEP_P3)
    # New deck top with belt/guard slot on the +Y side.
    top = _box(-840, -540, -300, 300, 138, 140.5)
    top = top - _box(-772, -578, 243, 267, 137, 141.5)
    parts.append(_finish(top, "flail_deck_top_plate_2_5mm", ss, "#b8c2cc"))
    # Rotor: hollow drum R36/R33, hollow shaft R12/R7, end hubs, 12 flails.
    parts.append(_ring_y(33.5, 36, -215, 215, -700, 75, "flail_rotor_drum_SS400_2_5mm", steel, "#9ca3af"))
    shaft = _cyl_y(12, -245, 260, -700, 75) - _cyl_y(7, -246, 261, -700, 75)
    parts.append(_finish(shaft, "flail_rotor_shaft_R12_R7", steel, "#d1d5db"))
    for side, y0, y1 in (("rear", -215, -207), ("front", 207, 215)):
        parts.append(_ring_y(12, 33.5, y0, y1, -700, 75, f"flail_rotor_end_hub_{side}", steel, "#6b7280"))
    for i, yc in enumerate((-198, -162, -126, -90, -54, -18, 18, 54, 90, 126, 162, 198), start=1):
        # hammer hangs at the bottom of the rotor; thickness X=4, width Y=30, radial Z=24
        parts.append(_box(-702, -698, yc - 15, yc + 15, 15, 39,
                          f"flail_hammer_{i:02d}_SS400", steel, "#e5e7eb"))
    # Rotor bearings in SS304 plates hanging from deck underside at Y +/-222..228.
    for side, y0, y1 in (("rear", -227, -223), ("front", 223, 227)):
        plate = _box(-740, -660, y0, y1, 50, 138)
        plate = plate - _cyl_y(12.5, y0 - 1, y1 + 1, -700, 75)
        parts.append(_finish(plate, f"flail_bearing_plate_{side}_SS304_4mm", ss, "#64748b"))
    # Horizontal BLDC motor at X=-600, Z=266, axis Y; body hollow ring.
    parts.append(_ring_y(30, 40, 145, 235, -600, 266, "flail_motor_body_ring", steel, "#1f2937"))
    parts.append(_cyl_y(10, 230, 262, -600, 266, "flail_motor_shaft", steel, "#d1d5db"))
    parts.append(_ring_y(10, 30, 246, 258, -600, 266, "flail_motor_pulley_R30", steel, "#cbd5e1"))
    parts.append(_ring_y(12, 30, 246, 258, -700, 75, "flail_rotor_pulley_R30", steel, "#cbd5e1"))
    # Belt loop around the two equal R30 pulleys, Y246..258.
    parts.append(_belt_loop_xz((-700, 75), (-600, 266), 36.5, 30.5, 246, 258,
                               "flail_drive_belt_XZ", rubber))
    # Motor mount plate + two posts outside old guard (Y>215) on deck top.
    parts.append(_box(-645, -555, 150, 235, 220, 226, "flail_motor_mount_plate_SS304_6mm", ss, "#6b7280"))
    for i, xc in enumerate((-630.0, -570.0), start=1):
        parts.append(_cyl_z(5.0, 140.5, 220, xc, 228, f"flail_motor_mount_post_{i}", ss, "#6b7280"))
    # Vertical throw/belt guard SS304 1.5 mm at Y262..264, through deck slot.
    guard = _box(-770, -580, 262.5, 263.5, 30, 310)
    guard = guard - _cyl_y(5.2, 261.5, 265, -640, 200)
    parts.append(_finish(guard, "throw_guard_belt_SS304_1_0mm", ss, "#94a3b8"))
    # Tensioner: idler R18 POM at offset 54.8 from belt centre line, arm + pivot stud.
    mx, mz = -650.0, 170.5
    dx, dz = 100.0, 191.0
    L = math.hypot(dx, dz)
    ex, ez = dx / L, dz / L
    nx, nz = -ez, ex
    ix, iz = mx + nx * 54.8, mz + nz * 54.8
    parts.append(_ring_y(6, 18, 246, 258, ix, iz, "tensioner_idler_POM_R18", pom, "#a3a3a3"))
    px, pz = -640.0, 200.0
    adx, adz = ix - px, iz - pz
    aL = math.hypot(adx, adz)
    aAng = -math.degrees(math.atan2(adz, adx))
    arm = bd.Pos((px + ix) / 2.0, 260.1, (pz + iz) / 2.0) * (
        bd.Rot(0, aAng, 0) * bd.Box(aL, 3.8, 18.0))
    arm = arm - _cyl_y(5.2, 257, 263.5, px, pz)
    parts.append(_finish(arm, "tensioner_arm_SS304_4mm", ss, "#374151"))
    parts.append(_cyl_y(5.0, 258, 266, px, pz, "tensioner_pivot_stud_SS304", ss, "#d1d5db"))
    # Throw guards: rear and front rubber curtains.
    parts.append(_box(-836, -832, -220, 220, 25, 80, "throw_guard_rear_flap_rubber",
                      rubber, "#111827"))
    parts.append(_box(-630, -626, -220, 220, 20, 80, "throw_guard_front_curtain_rubber",
                      rubber, "#111827"))
    return parts


def single_bar_parts():
    steel = metals.mild_steel()
    ss = metals.stainless()
    rubber = plastics.rubber()
    parts = _base_p3_kept(KEEP_SINGLE)
    # Baseline deck top and guard plate modified for central spindle/new posts.
    from p3_light import p3_light
    base_leaves = _leaves(p3_light().shape)
    base_top = [p for p in base_leaves if p.label == "deck_top_plate_2_5mm"][0]
    top = base_top - _cyl_z(20, 136, 143, -690, 0)
    parts.append(_finish(top, "single_bar_deck_top_plate_2_5mm", ss, "#b8c2cc"))
    base_guard = [p for p in base_leaves if p.label == "belt_guard_2mm"][0]
    guard = base_guard
    for xc, yc in ((-621, 50), (-621, -50), (-549, 50), (-549, -50)):
        guard = guard - _cyl_z(5.2, 214, 220, xc, yc)
    parts.append(_finish(guard, "single_bar_belt_guard_2mm_modified", ss, "#9aa7b4"))
    for i, (xc, yc) in enumerate(((-621, 50), (-621, -50), (-549, 50), (-549, -50)), start=1):
        parts.append(_cyl_z(5.0, 140.5, 226, xc, yc, f"single_bar_motor_post_{i}", ss, "#6b7280"))
    # One central vertical spindle, pulley, housing, hub and one straight cutter bar.
    parts.append(_cyl_z(8, 47, 214, -690, 0, "single_bar_spindle_shaft", steel, "#d1d5db"))
    parts.append(_ring_z(9, 32, 110, 138, -690, 0, "single_bar_spindle_housing", steel, "#6b7280"))
    parts.append(_ring_z(8.5, 30, 198, 214, -690, 0, "single_bar_spindle_pulley", steel, "#cbd5e1"))
    rotor = _ring_z(9, 35, 54, 66, -690, 0)
    rotor = rotor + _box(-710, -670, -110, 110, 56, 64)  # one 220 mm straight bar
    for side, y0, y1 in (("left", 100, 150), ("right", -150, -100)):
        rotor = rotor + _box(-702, -678, y0, y1, 64, 68)  # end swing cutter blades
    rotor = rotor - _cyl_z(9.0, 53, 215, -690, 0)  # clearance bore for spindle shaft
    parts.append(_finish(rotor, "single_cutter_bar_rotor", steel, "#9ca3af"))
    # One belt loop from baseline motor pulley (-585,0) to spindle pulley (-690,0)
    # at Z202..208, tangent segments at Y +/-33.5.
    belt = (_ring_z(30.5, 36.5, 202, 208, -585, 0) + _ring_z(30.5, 36.5, 202, 208, -690, 0))
    belt = belt + _box(-690, -585, 30.5, 36.5, 202, 208)
    belt = belt + _box(-690, -585, -36.5, -30.5, 202, 208)
    parts.append(_finish(belt, "single_bar_drive_belt", rubber, "#111827"))
    return parts


@model
def rear_cutter_flail_draft():
    return bd.Compound(children=flail_parts(), label="rear_cutter_flail_draft")


@model
def rear_cutter_single_bar_draft():
    return bd.Compound(children=single_bar_parts(), label="rear_cutter_single_bar_draft")


def _robot_base_without_p3():
    """Rebuild the full draft robot from its baseline parts, replacing P3."""
    from p6_robot import _robot_parts
    from battery_tray_draft import tray_parts
    from sensor_estop_draft import sensor_parts
    from underbody_mud_drainage_draft import underbody_parts
    parts = [p for p in _robot_parts()
             if p.label not in ("p3_rear_deck", "battery_pack_8s_100ah_ip67")]
    parts.extend(tray_parts())
    parts.append(_box(-105, 415, -325, -85, 243.5, 463.5,
                      "battery_23kg_reference_raised_11p5mm", None, "#1d4ed8"))
    parts.extend(sensor_parts())
    parts.extend(underbody_parts())
    return parts


@model
def p6_robot_full_drafts():
    from track_chassis_interface_draft import carrier_parts
    from robot_dock_interface_draft import receiver_parts
    parts = _robot_base_without_p3() + carrier_parts() + receiver_parts() + flail_parts()
    return bd.Compound(children=parts, label="p6_robot_full_drafts")


@model
def p6_docked_post_a_full_drafts():
    from compact_post_dock_draft import compact_post_dock_parts
    from track_chassis_interface_draft import carrier_parts, post_mount_parts
    from robot_dock_interface_draft import receiver_parts
    parts = (_robot_base_without_p3() + carrier_parts() + receiver_parts() + flail_parts()
             + compact_post_dock_parts() + post_mount_parts())
    return bd.Compound(children=parts, label="p6_docked_post_a_full_drafts")


@model
def p6_robot_full_single_bar_alt_draft():
    from track_chassis_interface_draft import carrier_parts
    from robot_dock_interface_draft import receiver_parts
    parts = _robot_base_without_p3() + carrier_parts() + receiver_parts() + single_bar_parts()
    return bd.Compound(children=parts, label="p6_robot_full_single_bar_alt_draft")


if __name__ == "__main__":
    rear_cutter_flail_draft()
    rear_cutter_single_bar_draft()
    p6_robot_full_drafts()
    p6_docked_post_a_full_drafts()
    p6_robot_full_single_bar_alt_draft()
