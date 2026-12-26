"""P5 — front charging dock + final LiDAR/RTK sensor layout + sensor guards.

Includes the post-P4 balance layout: battery moved right (-Y) and forward (+X),
IP67 control box on the right rear, right-edge ballast strip (8 kg), right tray.
P1 tracks, P2 chassis, P3 rear deck and P4 arm geometry are reused unchanged.

Run from repo root:
  $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies"
  cad run cad/assemblies/p5_dock_sensors.py
"""

import build123d as bd
from bd_materials import metals
from cad import model


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color=None):
    shape = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _cyl_z(radius, z0, z1, x, y, label=None, material=None, color=None):
    shape = bd.Pos(x, y, (z0 + z1) / 2.0) * bd.Cylinder(radius, z1 - z0)
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _cyl_x(radius, x0, x1, y, z, label=None, material=None, color=None):
    shape = bd.Pos((x0 + x1) / 2.0, y, z) * (
        bd.Rot(0, 90, 0) * bd.Cylinder(radius, x1 - x0)
    )
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _cyl_y(radius, y0, y1, x, z, label=None, material=None, color=None):
    shape = bd.Pos(x, (y0 + y1) / 2.0, z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(radius, y1 - y0)
    )
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _finish(shape, label, material=None, color=None):
    shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _robot_parts():
    from track_unit import track_unit
    from chassis_frame import chassis_frame
    from p3_rear_deck import p3_rear_deck_lower
    from p4_left_arm import p4_arm_working

    mat_ss = metals.stainless()
    mat_steel = metals.mild_steel()
    mat_alu = metals.aluminum()
    parts = []

    # ---- existing P1/P2/P3/P4 geometry --------------------------------
    for sign, name in ((1.0, "track_left"), (-1.0, "track_right")):
        shape = bd.Pos(0, sign * 295.0, 0) * track_unit().shape
        parts.append(_finish(shape, name, None, "#2f3437"))
    parts.append(_finish(chassis_frame().shape, "chassis_frame", None, "#6b7280"))
    parts.append(_finish(p3_rear_deck_lower().shape, "p3_rear_deck", None, "#6b7280"))
    parts.append(_finish(p4_arm_working().shape, "p4_left_arm", None, "#6b7280"))

    # ---- balance layout: right tray, battery, electronics, ballast -----
    tray = _box(-50, 500, -385, -120, 250, 253,
                "right_battery_tray", mat_steel, "#4b5563")
    parts.append(tray)

    battery = _box(-25, 495, -360, -120, 253, 473,
                   "battery_pack_8s_100ah_ip67", None, "#1d4ed8")
    parts.append(battery)

    electronics = _box(-330, -30, -380, -160, 253, 403,
                       "control_box_ip67_drivers_pc", None, "#0f766e")
    parts.append(electronics)

    ballast = _box(-25, 375, -385, -360, 253, 355,
                   "right_ballast_8kg", mat_steel, "#374151")
    parts.append(ballast)

    # ---- P5 sensor mast: LiDAR 2D z=700, RTK folding mast top 800 -----
    guard_base = _box(420, 500, -96, 96, 240, 250,
                      "sensor_guard_base", mat_alu, "#4b5563")
    parts.append(guard_base)

    mast = _box(465, 495, -15, 15, 250, 665,
                "lidar_mast", mat_alu, "#374151")
    parts.append(mast)

    lidar = _box(435, 525, -45, 45, 665, 735,
                 "lidar_2d_z700", None, "#111827")
    parts.append(lidar)

    # guard cage below the LiDAR scan plane
    for i, (x, y) in enumerate(((425, 90), (425, -90), (493, 90), (493, -90))):
        post = _box(x - 6, x + 6, y - 6, y + 6, 250, 648,
                    f"lidar_guard_post_{i + 1}", mat_alu, "#6b7280")
        parts.append(post)
    top_rails = [
        _box(420, 500, 84, 96, 648, 660, "guard_top_rail_left", mat_alu, "#6b7280"),
        _box(420, 500, -96, -84, 648, 660, "guard_top_rail_right", mat_alu, "#6b7280"),
        _box(424, 436, -84, 84, 648, 660, "guard_top_cross_rear", mat_alu, "#6b7280"),
        _box(487, 499, -84, -20, 648, 660, "guard_top_cross_front_right", mat_alu, "#6b7280"),
        _box(487, 499, 20, 84, 648, 660, "guard_top_cross_front_left", mat_alu, "#6b7280"),
    ]
    parts.extend(top_rails)
    front_bar = _box(500, 508, -90, 90, 300, 660,
                     "sensor_front_guard_bar", mat_alu, "#6b7280")
    parts.append(front_bar)
    rain_cap = _box(420, 540, -80, 80, 738, 744,
                    "lidar_rain_cap", mat_alu, "#4b5563")
    parts.append(rain_cap)

    # RTK flexible folding mast at rear centre
    rtk_base = _box(-330, -270, -50, 50, 250, 260,
                    "rtk_mast_base", mat_alu, "#4b5563")
    parts.append(rtk_base)
    lower = _cyl_z(8.0, 260.0, 520.0, -300.0, 0.0)
    upper = _cyl_z(8.0, 520.0, 780.0, -300.0, 0.0)
    hinge = _cyl_y(14.0, -28.0, 28.0, -300.0, 520.0)
    rtk_mast = lower + upper + hinge
    parts.append(_finish(rtk_mast, "rtk_folding_mast", mat_alu, "#374151"))
    rtk_antenna = _box(-330, -270, -30, 30, 780, 800,
                       "rtk_antenna", None, "#111827")
    parts.append(rtk_antenna)

    # robot charging pads on the front bumper face (X=530 face)
    for y0, y1, name in ((-110, -50, "left"), (50, 110, "right")):
        pad = _box(530, 531, y0, y1, 250, 280,
                   f"charging_pad_{name}", None, "#b45309")
        parts.append(pad)

    return parts


def _dock_parts():
    mat_ss = metals.stainless()
    mat_steel = metals.mild_steel()
    mat_alu = metals.aluminum()
    parts = []

    base = _box(545, 860, -450, 450, 0, 25, "dock_base", mat_steel, "#4b5563")
    parts.append(base)
    contact_wall = _box(545, 565, -160, 160, 25, 340,
                        "dock_contact_wall", mat_ss, "#9aa7b4")
    parts.append(contact_wall)
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        pin = _cyl_x(10.0, 531.0, 545.0, sign * 80.0, 260.0,
                     f"dock_pogo_pin_{name}", None, "#d97706")
        parts.append(pin)

    # guide funnel rails and four roof posts
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        gy0, gy1 = sorted((sign * 410, sign * 430))
        guide = _box(565, 760, gy0, gy1, 25, 100,
                     f"dock_side_guide_{name}", mat_ss, "#6b7280")
        parts.append(guide)
        for x, xname in ((580, "front"), (820, "rear")):
            py0, py1 = sorted((sign * 430, sign * 450))
            post = _box(x - 10, x + 10, py0, py1, 25, 800,
                        f"dock_roof_post_{xname}_{name}", mat_ss, "#4b5563")
            parts.append(post)
    roof = _box(550, 860, -460, 460, 800, 820, "dock_roof", mat_alu, "#6b7280")
    parts.append(roof)

    charger = _box(650, 830, -370, -70, 25, 400,
                   "dock_charger_ip67", mat_alu, "#374151")
    parts.append(charger)
    inlet = _box(830, 850, -330, -230, 220, 300,
                 "dock_220v_inlet", mat_ss, "#b45309")
    parts.append(inlet)
    beacon = _box(545, 565, -40, 40, 340, 375,
                  "dock_ir_beacon", None, "#f59e0b")
    parts.append(beacon)

    return parts


@model
def p5_robot():
    return bd.Compound(children=_robot_parts(), label="p5_robot")


@model
def p5_dock():
    return bd.Compound(children=_dock_parts(), label="p5_dock")


@model
def p5_docked():
    return bd.Compound(children=_robot_parts() + _dock_parts(), label="p5_docked")


if __name__ == "__main__":
    p5_robot()
    p5_dock()
    p5_docked()
