"""P4 rear-left root cutter arm: 250 mm reach, Ø300 swing-blade head,
trunk guard with sliding contact roller and torsion spring release.

Keeps P1 tracks, P2 chassis/battery and P3 rear deck unchanged.  Two P4
states are provided: working stop (roller at Y=690) and spring-released
(roller at Y=630, 60 mm inward).  Context models add P1+P2+P3 and a reference
trunk cylinder to prove clearance.

Run from the repo root:
  $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies"
  cad run cad/assemblies/p4_left_arm.py
"""

import math

import build123d as bd
from bd_materials import metals, plastics
from cad import model

import p4_params as P


def _box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )


def _cyl_z(radius, z0, z1, x, y, label=None, material=None, color=None):
    shape = bd.Pos(x, y, (z0 + z1) / 2.0) * bd.Cylinder(radius, z1 - z0)
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _hole_z(radius, z0, z1, x, y):
    return _cyl_z(radius, z0, z1, x, y)


def _ring_z(outer_r, inner_r, z0, z1, x, y):
    return _cyl_z(outer_r, z0, z1, x, y) - _cyl_z(inner_r, z0 - 1, z1 + 1, x, y)


def _finish(shape, label, material, color):
    shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _bar_xy(p1, p2, width, z0, z1, material, color):
    """Horizontal bar from p1 to p2 (xy tuples), width horizontal, z0..z1."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dy)
    angle = math.degrees(math.atan2(dy, dx))
    body = bd.Pos(length / 2.0, 0, (z0 + z1) / 2.0) * bd.Box(
        length, width, z1 - z0
    )
    shape = bd.Pos(p1[0], p1[1], 0) * (bd.Rot(0, 0, angle) * body)
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _belt_loop(hx, hy, mx, my, material, color):
    """Timing belt around two equal pulleys, horizontal loop at Z 255..261."""
    rings = [
        _ring_z(P.BELT_R_OUT, P.BELT_R_IN, P.BELT_Z0, P.BELT_Z1, cx, cy)
        for cx, cy in ((hx, hy), (mx, my))
    ]
    belt = rings[0] + rings[1]
    y_mid = (P.BELT_R_IN + P.BELT_R_OUT) / 2.0
    for sign in (1.0, -1.0):
        # centres are separated along X; bands run along X at y +/- y_mid
        band = bd.Pos((hx + mx) / 2.0, hy + sign * y_mid,
                      (P.BELT_Z0 + P.BELT_Z1) / 2.0) * bd.Box(
            P.BELT_CENTRE_DIST, P.BELT_R_OUT - P.BELT_R_IN,
            P.BELT_Z1 - P.BELT_Z0
        )
        belt = belt + band
    return _finish(belt, "timing_belt", material, color)


def _build(retract_mm=0.0, with_context=False):
    """retract_mm: 0 = working stop, 20 = full spring release."""
    retract_mm = float(retract_mm)
    if retract_mm < 0.0 or retract_mm > P.RETRACT_MM + 1e-9:
        raise ValueError(retract_mm)
    hy = P.WORK_HEAD_Y - retract_mm
    dy = hy - P.PIVOT_Y
    hx = P.PIVOT_X - math.sqrt(P.ARM_LENGTH**2 - dy**2)
    mx, my = hx + P.MOTOR_OFFSET_X, hy

    mat_ss = metals.stainless()
    mat_steel = metals.mild_steel()
    mat_alu = metals.aluminum()
    mat_spring = metals.spring_steel()
    mat_rubber = plastics.rubber()

    parts = []

    def add(shape, label, material, color):
        parts.append(_finish(shape, label, material, color))

    # ---------------- pivot top plate (fixed to P2 side rail) ------------
    top = _box(P.TOP_X0, P.TOP_X1, P.TOP_Y0, P.TOP_Y1, P.TOP_Z0, P.TOP_Z1)
    top = top - _hole_z(P.TOP_PIVOT_HOLE_R, P.TOP_Z0 - 1, P.TOP_Z1 + 1,
                        P.PIVOT_X, P.PIVOT_Y)
    add(top, "pivot_top_plate", mat_ss, "#4b5563")

    # ---------------- pivot pin and torsion spring coil ------------------
    pin = _cyl_z(P.PIVOT_PIN_R, P.PIVOT_PIN_Z0, P.PIVOT_PIN_Z1,
                 P.PIVOT_X, P.PIVOT_Y)
    pin = pin + _cyl_z(P.PIVOT_HEAD_R, P.PIVOT_HEAD_Z0, P.PIVOT_HEAD_Z1,
                       P.PIVOT_X, P.PIVOT_Y)
    add(pin, "arm_pivot_pin", mat_steel, "#d1d5db")

    for i in range(P.SPRING_TURNS):
        zc = P.SPRING_Z_START + i * P.SPRING_PITCH
        torus = bd.Pos(P.PIVOT_X, P.PIVOT_Y, zc) * bd.Torus(
            P.SPRING_MAJOR_R, P.SPRING_MINOR_R
        )
        add(torus, f"torsion_spring_turn_{i + 1}", mat_spring, "#b45309")

    # ---------------- arm (bar + head boss) ------------------------------
    pivot_xy = (P.PIVOT_X, P.PIVOT_Y)
    head_xy = (hx, hy)
    arm = _bar_xy(pivot_xy, head_xy, P.ARM_WIDTH, P.ARM_Z0, P.ARM_Z1,
                  mat_steel, "#6b7280")
    boss = _ring_z(P.ARM_BOSS_R_OUT, P.ARM_BOSS_R_IN,
                   P.ARM_Z0, P.ARM_Z1, hx, hy)
    arm = arm + boss
    arm = arm - _hole_z(P.ARM_PIVOT_HOLE_R, P.ARM_Z0 - 1, P.ARM_Z1 + 1,
                        P.PIVOT_X, P.PIVOT_Y)
    arm = arm - _hole_z(P.ARM_BOSS_R_IN, P.ARM_Z0 - 1, P.ARM_Z1 + 1, hx, hy)
    add(arm, "left_root_arm", mat_steel, "#6b7280")

    # ---------------- head carrier plate ---------------------------------
    ccx = hx + P.CARRIER_CENTRE_OFFSET
    carrier = _box(ccx - P.CARRIER_X_LEN / 2, ccx + P.CARRIER_X_LEN / 2,
                   hy - P.CARRIER_Y_LEN / 2, hy + P.CARRIER_Y_LEN / 2,
                   P.CARRIER_Z0, P.CARRIER_Z1)
    carrier = carrier - _hole_z(P.HEAD_SPINDLE_HOLE_R,
                                P.CARRIER_Z0 - 1, P.CARRIER_Z1 + 1, hx, hy)
    carrier = carrier - _hole_z(P.HEAD_MOTOR_HOLE_R,
                                P.CARRIER_Z0 - 1, P.CARRIER_Z1 + 1, mx, my)
    add(carrier, "head_carrier_plate", mat_ss, "#9aa7b4")

    # ---------------- bearing housing, spindle, disc, blades -------------
    housing = _ring_z(P.BEARING_OUTER_R, P.BEARING_BORE_R,
                      P.BEARING_Z0, P.BEARING_Z1, hx, hy)
    add(housing, "spindle_bearing_housing", mat_alu, "#6b7280")

    shaft = _cyl_z(P.SPINDLE_SHAFT_R, P.SPINDLE_SHAFT_Z0, P.SPINDLE_SHAFT_Z1,
                   hx, hy)
    add(shaft, "spindle_shaft", mat_steel, "#d1d5db")

    disc = _ring_z(P.DISC_R, P.DISC_HOLE_R,
                   P.DISC_Z - P.DISC_T / 2.0, P.DISC_Z + P.DISC_T / 2.0, hx, hy)
    add(disc, "cutting_disc_300", mat_steel, "#9ca3af")

    blade_z = P.DISC_Z + P.DISC_T / 2.0 + P.BLADE_THICK / 2.0
    for k, ang in enumerate((0.0, 180.0)):
        local_blade = bd.Pos(P.BLADE_OFFSET + P.BLADE_LENGTH / 2.0, 0, 0) * bd.Box(
            P.BLADE_LENGTH, P.BLADE_WIDTH, P.BLADE_THICK
        )
        blade = bd.Pos(hx, hy, blade_z) * (bd.Rot(0, 0, ang) * local_blade)
        add(blade, f"swing_blade_{k + 1}", mat_steel, "#e5e7eb")

    # ---------------- guard cup and contact roller -----------------------
    guard_ring = _ring_z(P.GUARD_OUTER_R, P.GUARD_INNER_R,
                         P.GUARD_Z0, P.GUARD_Z1, hx, hy)
    add(guard_ring, "trunk_guard_ring", mat_ss, "#9aa7b4")
    guard_top = _ring_z(P.GUARD_TOP_R_OUT, P.GUARD_TOP_R_IN,
                        P.GUARD_TOP_Z0, P.GUARD_TOP_Z1, hx, hy)
    add(guard_top, "trunk_guard_top_plate", mat_ss, "#9aa7b4")

    roller = _cyl_z(P.ROLLER_R, P.ROLLER_Z0, P.ROLLER_Z1,
                    hx, hy + P.ROLLER_OFFSET_Y)
    add(roller, "trunk_contact_roller", mat_ss, "#e5e7eb")
    bracket = _box(hx - P.ROLLER_BRACKET_X_WIDTH / 2,
                   hx + P.ROLLER_BRACKET_X_WIDTH / 2,
                   hy + P.ROLLER_BRACKET_START_R,
                   hy + P.ROLLER_OFFSET_Y,
                   P.ROLLER_BRACKET_Z0, P.ROLLER_BRACKET_Z1)
    add(bracket, "roller_bracket", mat_ss, "#6b7280")

    # ---------------- belts / pulleys / motors ---------------------------
    sp_pulley = _ring_z(P.PULLEY_R, P.PULLEY_BORE_SPINDLE,
                        P.PULLEY_Z0, P.PULLEY_Z1, hx, hy)
    add(sp_pulley, "spindle_pulley", mat_alu, "#cbd5e1")
    m_pulley = _ring_z(P.PULLEY_R, P.PULLEY_BORE_MOTOR,
                       P.PULLEY_Z0, P.PULLEY_Z1, mx, my)
    add(m_pulley, "motor_pulley", mat_alu, "#cbd5e1")
    add(_belt_loop(hx, hy, mx, my, mat_rubber, "#111827"),
        "timing_belt", mat_rubber, "#111827")

    m_shaft = _cyl_z(P.MOTOR_SHAFT_R, P.MOTOR_SHAFT_Z0, P.MOTOR_SHAFT_Z1, mx, my)
    add(m_shaft, "motor_shaft", mat_steel, "#d1d5db")
    flange = _box(mx - P.MOTOR_FLANGE / 2, mx + P.MOTOR_FLANGE / 2,
                  my - P.MOTOR_FLANGE / 2, my + P.MOTOR_FLANGE / 2,
                  P.MOTOR_FLANGE_Z0, P.MOTOR_FLANGE_Z1)
    add(flange, "mower_motor_flange", mat_steel, "#374151")
    body = _ring_z(P.MOTOR_BODY_R, P.MOTOR_BODY_BORE_R,
                   P.MOTOR_BODY_Z0, P.MOTOR_BODY_Z1, mx, my)
    add(body, "mower_motor_body", mat_steel, "#1f2937")

    mount = _box(mx - P.MOTOR_MOUNT_X / 2, mx + P.MOTOR_MOUNT_X / 2,
                 my - P.MOTOR_MOUNT_Y / 2, my + P.MOTOR_MOUNT_Y / 2,
                 P.MOTOR_MOUNT_Z0, P.MOTOR_MOUNT_Z1)
    mount = mount - _hole_z(P.HEAD_MOTOR_HOLE_R,
                            P.MOTOR_MOUNT_Z0 - 1, P.MOTOR_MOUNT_Z1 + 1, mx, my)
    add(mount, "motor_mount_plate", mat_ss, "#6b7280")
    for i, sx in enumerate((-P.STANDOFF_OFFSET, P.STANDOFF_OFFSET)):
        for j, sy in enumerate((-P.STANDOFF_OFFSET, P.STANDOFF_OFFSET)):
            st = _cyl_z(P.STANDOFF_R, P.CARRIER_Z1, P.MOTOR_MOUNT_Z0,
                        mx + sx, my + sy)
            add(st, f"motor_standoff_{i}{j}", mat_alu, "#6b7280")

    # ---------------- context: P1 + P2 + P3 + reference trunk ------------
    if with_context:
        from track_unit import track_unit
        from chassis_frame import chassis_frame
        from p3_rear_deck import p3_rear_deck_lower

        for sign, name in ((1.0, "track_left_ctx"), (-1.0, "track_right_ctx")):
            shape = bd.Pos(0, sign * 295.0, 0) * track_unit().shape
            parts.append(_finish(shape, name, None, "#2f3437"))
        parts.append(_finish(chassis_frame().shape, "chassis_frame_ctx", None, "#6b7280"))
        parts.append(_finish(p3_rear_deck_lower().shape, "p3_rear_deck_ctx", None, "#6b7280"))

        trunk_r = P.TRUNK_R_WORK + retract_mm
        trunk = _cyl_z(trunk_r, 0.0, P.TRUNK_H, hx, P.TRUNK_CENTRE_Y)
        parts.append(_finish(trunk, f"trunk_reference_r{int(trunk_r)}", None, "#8a9a5b"))

    return bd.Compound(children=parts, label="p4_left_arm")


@model
def p4_arm_working():
    return _build(0.0, with_context=False)


@model
def p4_arm_retracted():
    return _build(P.RETRACT_MM, with_context=False)


@model
def p4_context_working():
    return _build(0.0, with_context=True)


@model
def p4_context_retracted():
    return _build(P.RETRACT_MM, with_context=True)


@model
def p4_context_mid_05():
    return _build(5.0, with_context=True)


@model
def p4_context_mid_10():
    return _build(10.0, with_context=True)


@model
def p4_context_mid_15():
    return _build(15.0, with_context=True)


if __name__ == "__main__":
    p4_arm_working()
    p4_arm_retracted()
    p4_context_working()
    p4_context_retracted()
    p4_context_mid_05()
    p4_context_mid_10()
    p4_context_mid_15()
