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

    # Silicone gasket frame on wall tops (Z 352..354); cold plate sits at Z=354.
    gasket_color = "#f97316"
    parts.append(_box(-450, -445, -325, -85, 352, 354,
                      "gasket_x_minus", None, gasket_color))
    parts.append(_box(-195, -190, -325, -85, 352, 354,
                      "gasket_x_plus", None, gasket_color))
    parts.append(_box(-445, -195, -325, -320, 352, 354,
                      "gasket_y_minus", None, gasket_color))
    parts.append(_box(-445, -195, -90, -85, 352, 354,
                      "gasket_y_plus", None, gasket_color))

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

    # Four printed corner bosses with cut holes + brass threaded inserts.
    boss_centers = [(-437.5, -312.5), (-202.5, -312.5),
                    (-437.5, -97.5), (-202.5, -97.5)]
    for i, (bx, by) in enumerate(boss_centers, start=1):
        boss = _cyl_z(5.5, 330, 352, bx, by)
        hole = _cyl_z(2.5, 340, 353, bx, by)
        boss = boss - hole
        parts.append(_finish(boss, f"box_insert_boss_{i}", petg_color))
        parts.append(_cyl_z(2.2, 340, 350, bx, by,
                            f"brass_threaded_insert_{i}", None, "#b45309"))

    # M12-style breather vent on the right outer wall (Y=-325 face) + splash cap.
    parts.append(_cyl_y(6.0, -334, -325, -350.0, 300.0,
                        "breather_vent_body", None, "#111827"))
    parts.append(_cyl_y(8.5, -340, -334, -350.0, 300.0,
                        "breather_vent_splash_cap", None, "#374151"))

    # Driver/ESC module inside: top face Z=354 touches cold plate underside.
    parts.append(_box(-420, -240, -300, -110, 328, 354,
                      "driver_esc_module", None, "#1f2937"))

    return parts


@model
def p6_control_box_detailed():
    return bd.Compound(children=control_box_parts(), label="p6_control_box_detailed")


if __name__ == "__main__":
    p6_control_box_detailed()
