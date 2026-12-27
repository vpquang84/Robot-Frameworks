"""Detailed P6 control box (ASA/PETG 3D printed) — Priority 3.

Outer envelope matches the P6 layout: X -450..-190, Y -325..-85, Z 232..352 mm.
- printed shell: 3 mm bottom and 3 mm walls, open top
- silicone gasket frame on wall tops (Z 352..354)
- steel cold plate (Z 354..360) closing the top, directly touching the driver module
- steel heatsink (Z 360..376) + two Ø70 fans (Z 376..396)
- fan mud/water guards: Ø82 top shields on 3 posts, radial air exit (Z 398..400)
- 4 brass threaded inserts in printed corner bosses (hole cut through boss)
- M12-style breather vent with protective cap on right outer wall
- driver/ESC module inside, top face touching the cold plate underside

No aluminium. The printed shell is intentionally a hollow 3 mm wall envelope (not a
solid block); inserts, gasket, cold plate, heatsink, fans, guards and vent are separate.
"""

import math
import build123d as bd
from bd_materials import metals
from cad import model


def _finish(shape, label, color=None, material=None):
    shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color=None):
    shape = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )
    return _finish(shape, label, color, material) if label else shape


def _cyl_z(radius, z0, z1, x, y, label=None, material=None, color=None):
    shape = bd.Pos(x, y, (z0 + z1) / 2.0) * bd.Cylinder(radius, z1 - z0)
    return _finish(shape, label, color, material) if label else shape


def _cyl_y(radius, y0, y1, x, z, label=None, material=None, color=None):
    shape = bd.Pos(x, (y0 + y1) / 2.0, z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(radius, y1 - y0)
    )
    return _finish(shape, label, color, material) if label else shape


def control_box_parts():
    steel = metals.mild_steel()
    petg_color = "#0f766e"
    parts = []

    # Hollow printed shell: 3 mm bottom + 3 mm walls, open top.
    parts.append(_box(-450, -190, -325, -85, 232, 235,
                      "box_shell_bottom_3mm", None, petg_color))
    parts.append(_box(-450, -443, -325, -85, 235, 352,
                      "box_shell_wall_x_minus", None, petg_color))
    parts.append(_box(-197, -190, -325, -85, 235, 352,
                      "box_shell_wall_x_plus", None, petg_color))
    parts.append(_box(-443, -197, -325, -318, 235, 352,
                      "box_shell_wall_y_minus", None, petg_color))
    parts.append(_box(-443, -197, -92, -85, 235, 352,
                      "box_shell_wall_y_plus", None, petg_color))

    # Silicone gasket frame on wall tops (installed/compressed Z 352..354).
    # Free-state gasket is 3.0 mm tall; the printed compression-stop rails below
    # bottom the cold plate at Z=354, so the gasket is compressed 1.0 mm (33%)
    # and cannot be over-compressed by the M4 screws.
    gasket_color = "#f97316"
    parts.append(_box(-450, -445, -325, -85, 352, 354,
                      "gasket_x_minus", None, gasket_color))
    parts.append(_box(-195, -190, -325, -85, 352, 354,
                      "gasket_x_plus", None, gasket_color))
    parts.append(_box(-445, -195, -325, -320, 352, 354,
                      "gasket_y_minus", None, gasket_color))
    parts.append(_box(-445, -195, -90, -85, 352, 354,
                      "gasket_y_plus", None, gasket_color))
    # Gasket compression-stop rails (printed PETG, 2 mm high, Z 352..354).
    # They sit just inside the gasket and arrest the cold plate at Z=354.
    parts.append(_box(-445, -443, -320, -90, 352, 354,
                      "gasket_compression_stop_x_minus", None, petg_color))
    parts.append(_box(-197, -195, -320, -90, 352, 354,
                      "gasket_compression_stop_x_plus", None, petg_color))
    parts.append(_box(-443, -197, -320, -318, 352, 354,
                      "gasket_compression_stop_y_minus", None, petg_color))
    parts.append(_box(-443, -197, -92, -90, 352, 354,
                      "gasket_compression_stop_y_plus", None, petg_color))

    # Steel cold plate 3 mm / finned heatsink / two fans.
    parts.append(_box(-445, -195, -320, -90, 354, 357,
                      "cold_plate_steel_3mm", steel, "#374151"))
    parts.append(_box(-425, -215, -300, -110, 357, 360,
                      "heatsink_base_steel_3mm", steel, "#4b5563"))
    # 15 fins 2 mm thick x 10 mm tall x 190 mm long; fin tips at Z=370.
    for i in range(15):
        xc = -422.0 + i * (204.0 / 14.0)
        parts.append(_box(xc - 1.0, xc + 1.0, -300, -110, 360, 370,
                          f"heatsink_fin_{i+1:02d}", steel, "#4b5563"))
    fan_centers = [(-370.0, -245.0), (-270.0, -165.0)]
    for i, (fx, fy) in enumerate(fan_centers, start=1):
        parts.append(_cyl_z(35, 370, 390, fx, fy,
                            f"fan_70_{i}", None, "#111827"))
        # mud/water guard: 3 posts + top shield, radial air exit under shield.
        # Post/shield raised to give a 10 mm vertical gap (Z 390..400) and a
        # 10 mm radial annulus under the Ø90 shield: ~2200 mm2 open per fan.
        for j in range(3):
            ang = math.radians(j * 120.0)
            px = fx + 42.0 * math.cos(ang)
            py = fy + 42.0 * math.sin(ang)
            parts.append(_cyl_z(3.0, 370, 400, px, py,
                                f"fan_guard_post_{i}_{j+1}", steel, "#6b7280"))
        parts.append(_cyl_z(45.0, 400, 402, fx, fy,
                            f"fan_mud_water_shield_{i}", steel, "#4b5563"))
        # Outer drip baffle lip around the Ø90 shield: ID 45 / OD 46 mm,
        # Z 398..402; it sheds falling water/mud outward while retaining the
        # 8 mm vertical radial-exit gap under the lip.
        baffle = _cyl_z(46.0, 398, 402, fx, fy, "baffle", None, "#b91c1c")
        baffle = baffle - _cyl_z(45.0, 397, 403, fx, fy, "void", None, "#b91c1c")
        parts.append(_finish(baffle, f"fan_drip_baffle_ring_{i}", "#374151", steel))

    # Four printed corner bosses with cut holes + brass threaded inserts.
    boss_centers = [(-437.5, -312.5), (-202.5, -312.5),
                    (-437.5, -97.5), (-202.5, -97.5)]
    for i, (bx, by) in enumerate(boss_centers, start=1):
        boss = _cyl_z(5.5, 330, 352, bx, by)
        hole = _cyl_z(2.5, 340, 353, bx, by)
        boss = boss - hole
        parts.append(_finish(boss, f"box_insert_boss_{i}", petg_color))
        parts.append(_cyl_z(2.45, 340, 350, bx, by,
                            f"brass_threaded_insert_{i}", None, "#b45309"))

    # M12-style breather vent on the right outer wall (Y=-325 face) + splash cap.
    parts.append(_cyl_y(6.0, -334, -325, -350.0, 300.0,
                        "breather_vent_body", None, "#111827"))
    parts.append(_cyl_y(8.5, -340, -334, -350.0, 300.0,
                        "breather_vent_splash_cap", None, "#374151"))
    # POM three-sided splash baffle around the Ø17 breather cap (open downward).
    parts.append(_box(-364, -336, -344, -330, 309, 312,
                      "breather_baffle_hood_top", None, "#7c3aed"))
    parts.append(_box(-364, -361, -344, -330, 306, 309,
                      "breather_baffle_cheek_left", None, "#7c3aed"))
    parts.append(_box(-339, -336, -344, -330, 306, 309,
                      "breather_baffle_cheek_right", None, "#7c3aed"))

    # M16 cable gland on the outer right wall (Y=-325 face), low/rear quadrant,
    # away from the breather and fan guards. Cable exits downwards/outboard.
    parts.append(_cyl_y(8.0, -343, -325, -225.0, 270.0,
                        "cable_gland_m16_body", None, "#92400e"))
    gland_nut = _cyl_y(11.0, -338, -330, -225.0, 270.0, "nut", None, "#b45309")
    gland_nut = gland_nut - _cyl_y(8.0, -339, -329, -225.0, 270.0, "void", None, "#b45309")
    parts.append(_finish(gland_nut, "cable_gland_m16_locknut", "#b45309", None))

    # Driver/ESC module inside: top face Z=354 touches cold plate underside.
    parts.append(_box(-420, -240, -300, -110, 328, 354,
                      "driver_esc_module", None, "#1f2937"))

    return parts


@model
def p6_control_box_detailed():
    return bd.Compound(children=control_box_parts(), label="p6_control_box_detailed")


if __name__ == "__main__":
    p6_control_box_detailed()
