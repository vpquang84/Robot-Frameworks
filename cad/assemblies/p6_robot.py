"""P6 assembly — ~140 kg locked configuration (claw_robot).

Constraints:
  * rubber tracks 180x60x36 (P1 geometry reused; track unit/track mass = BOM target),
  * battery 8S LFP 100 Ah IP67 23 kg on a low right-side cradle (bottom Z=210, top Z=430),
  * 3D-printed ASA/PETG control box + separate top-mounted steel cold plate/heatsink/fans
    on the right-side cradle (box Z=210..330),
  * no 8 kg ballast; no aluminium material in P6 copies (P3/P4/Sensor alu parts reassigned steel),
  * P3/P4 geometry envelopes reused (P3 mass target 24 kg with 1 BLDC; P4 12 kg, Ø12 pin, 20 mm release).

Run:
  $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies"
  cad run cad/assemblies/p6_robot.py
"""

import build123d as bd
from bd_materials import metals, plastics
from cad import model

from track_unit_light import track_unit_light
from p6_chassis_thin import p6_chassis_thin
from p3_light import p3_light
from p4_light import p4_light_working
from p5_dock_sensors import _robot_parts as _p5_robot_parts
from p6_control_box import control_box_parts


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


def _cyl_x(radius, x0, x1, y, z, label=None, material=None, color=None):
    shape = bd.Pos((x0 + x1) / 2.0, y, z) * (
        bd.Rot(0, 90, 0) * bd.Cylinder(radius, x1 - x0)
    )
    return _finish(shape, label, color, material) if label else shape


def _steel_if_alu(shape):
    """Reassign Alu_G6061_T6 material to mild steel in the P6 copy (no aluminium policy)."""
    steel = metals.mild_steel()
    mat = getattr(shape, "material", None)
    if mat is not None and getattr(mat, "name", "") == "Alu_G6061_T6":
        shape.material = steel
    for child in getattr(shape, "children", []):
        _steel_if_alu(child)
    return shape


def _sensors_from_p5():
    skip = (
        "track_left", "track_right", "chassis_frame", "p3_rear_deck", "p4_left_arm",
        "right_battery_tray", "battery_pack_8s_100ah_ip67", "control_box_ip67_drivers_pc",
        "right_ballast_8kg",
    )
    parts = []
    for p in _p5_robot_parts():
        lab = getattr(p, "label", "") or ""
        if any(lab.startswith(s) for s in skip):
            continue
        _steel_if_alu(p)
        parts.append(p)
    return parts


def _dock_parts():
    """P6 dock: NO posts, NO roof/canopy over the robot nose.

    Low contact pedestal, low side guide chutes and pogo pins are kept. The
    IP67 220 V charger is moved sideways/outside the robot path and below the
    Z=700 mm 2D LiDAR scan plane. All dock materials are steel/stainless/plastic;
    no aluminium.
    """
    mat_ss = metals.stainless()
    mat_steel = metals.mild_steel()
    parts = []
    # low base and contact pedestal (top 300 mm, below LiDAR scan plane 700 mm)
    parts.append(_box(545, 760, -450, 450, 0, 25, "dock_base", mat_steel, "#4b5563"))
    parts.append(_box(545, 565, -140, 140, 25, 300,
                      "dock_contact_pedestal", mat_ss, "#9aa7b4"))
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        pin = _cyl_x(10.0, 531.0, 545.0, sign * 80.0, 260.0,
                     f"dock_pogo_pin_{name}", None, "#d97706")
        parts.append(pin)
    # low ground-hugging side guide chutes (no roof posts)
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        gy0, gy1 = sorted((sign * 400.0, sign * 430.0))
        parts.append(_box(565, 760, gy0, gy1, 25, 70,
                          f"dock_guide_chute_{name}", mat_ss, "#6b7280"))
    # low status/IR beacon on pedestal; no overhead structure
    parts.append(_box(545, 565, -35, 35, 300, 325,
                      "dock_ir_beacon", None, "#f59e0b"))
    # IP67 220 V charger placed on the right side, clear of robot envelope and
    # below the 700 mm LiDAR scan plane; top Z=300.
    parts.append(_box(600, 800, -720, -460, 0, 300,
                      "dock_charger_ip67_220v", mat_steel, "#374151"))
    parts.append(_box(800, 820, -660, -560, 200, 270,
                      "dock_220v_inlet", mat_ss, "#b45309"))
    # 220 V cable exits ONLY outboard (+X) of the charger/inlet, outside the
    # 75 mm robot-to-charger gap (Y -460..-385), and hangs in a drip loop below
    # the inlet. POM clamps and a small stainless support bracket secure it.
    rubber = plastics.rubber()
    cable = _cyl_x(4.0, 820.0, 850.0, -610.0, 235.0)
    cable = cable + _cyl_z(4.0, 140.0, 235.0, 850.0, -610.0)
    cable = cable + _cyl_x(4.0, 850.0, 890.0, -610.0, 140.0)
    cable = cable + _cyl_z(4.0, 140.0, 235.0, 890.0, -610.0)
    parts.append(_finish(cable, "charger_220v_cable_drip_loop", "#111827", rubber))
    clamp_h = _box(820, 838, -622, -598, 223, 247,
                   "cable_clamp_horizontal_pom", None, "#f59e0b")
    clamp_h = clamp_h - _cyl_x(4.5, 818, 840, -610.0, 235.0)
    parts.append(_finish(clamp_h, "cable_clamp_inlet_side_pom", "#f59e0b", None))
    parts.append(_box(800, 842, -616, -604, 156, 160,
                      "cable_bracket_lower_steel", mat_ss, "#6b7280"))
    ring = _cyl_z(8.0, 160, 174, 850.0, -610.0)
    ring = ring - _cyl_z(4.2, 158, 176, 850.0, -610.0)
    parts.append(_finish(ring, "cable_clamp_vertical_pom", "#f59e0b", None))
    return parts


def _robot_parts():
    steel = metals.mild_steel()
    parts = []
    # P1 tracks (geometry reused from P1; mass target in BOM)
    for sign, name in ((1.0, "track_left"), (-1.0, "track_right")):
        s = bd.Pos(0, sign * 295.0, 0) * track_unit_light().shape
        parts.append(_finish(s, name, "#2f3437"))

    # P6 thin-walled/ribbed steel chassis with right-side battery/control cradles;
    # no mid crossmember/old tray. Cradle top = Z202.
    parts.append(_finish(p6_chassis_thin().shape, "p6_chassis_thin", "#6b7280"))

    # P3 light (1 BLDC/2 spindles, fixed deck) + P4 light (no aluminium)
    p3 = _steel_if_alu(p3_light().shape)
    parts.append(_finish(p3, "p3_rear_deck", "#6b7280"))
    p4 = _steel_if_alu(p4_light_working().shape)
    parts.append(_finish(p4, "p4_left_arm", "#6b7280"))

    # Battery 8S LFP 100Ah IP67 on right-side cradle ribs; bottom Z=232, top Z=452
    battery = _box(-105, 415, -325, -85, 232, 452,
                   "battery_pack_8s_100ah_ip67", None, "#1d4ed8")
    parts.append(battery)

    # Detailed 3D-printed ASA/PETG box with 3 mm walls, inserts, gasket, vent,
    # cold plate, heatsink, two Ø70 fans and mud/water guards.
    parts.extend(control_box_parts())

    # P5 sensor/guard/RTK/charging pad geometry reused, aluminium reassigned to steel
    parts.extend(_sensors_from_p5())
    return parts


@model
def p6_robot():
    return bd.Compound(children=_robot_parts(), label="p6_robot")


@model
def p6_dock():
    return bd.Compound(children=_dock_parts(), label="p6_dock")


@model
def p6_docked():
    return bd.Compound(children=_robot_parts() + _dock_parts(), label="p6_docked")


if __name__ == "__main__":
    p6_robot()
    p6_dock()
    p6_docked()
