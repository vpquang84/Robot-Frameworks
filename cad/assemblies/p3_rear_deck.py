"""P3 rear-mounted mower deck (two Ø300 cutting discs, two 24 V BLDC motors,
timing-belt drives, four-bar lift, electric actuator with float slot).

The deck group is built at the lowered (cutting) state and translated to the
raised state.  Two models are provided for the two required poses plus two
context models that add the P1 tracks and the P2 chassis frame to prove that
the rear deck does not collide with the tracks or the existing chassis.

Coordinate system: +X forward, +Y left, +Z up, ground Z=0, millimetres.

Run from the repo root (cad/parts must be on PYTHONPATH):
  $env:PYTHONPATH = \"$PWD\\cad\\parts\"
  cad run cad/assemblies/p3_rear_deck.py
"""

import math

import build123d as bd
from bd_materials import metals, plastics
from cad import model

import p3_params as P


# --------------------------------------------------------------------------
# small geometry helpers
# --------------------------------------------------------------------------
def _box(x0, x1, y0, y1, z0, z1, label, material, color, deck=False):
    shape = bd.Box(x1 - x0, y1 - y0, z1 - z0)
    shape = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * shape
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


def _ring_z(outer_r, inner_r, z0, z1, x, y, material, color, label=None):
    outer = _cyl_z(outer_r, z0, z1, x, y)
    inner = _cyl_z(inner_r, z0 - 1.0, z1 + 1.0, x, y)
    shape = outer - inner
    if label:
        shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _hole_z(radius, z0, z1, x, y):
    return _cyl_z(radius, z0, z1, x, y)


def _hole_y(radius, y0, y1, x, z):
    return _cyl_y(radius, y0, y1, x, z)


def _move_deck(shape, raised):
    if not raised:
        return shape
    return bd.Pos(P.DECK_SHIFT_X, 0, P.DECK_SHIFT_Z) * shape


def _finish(shape, label, material, color):
    shape.label = label
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _bar_local(p1, p2, thickness, width, hole_radius, material, color):
    """Capsule-shaped bar in the XZ plane, y=0, from p1 to p2 (x,z tuples)."""
    dx, dz = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dz)
    body = bd.Pos(length / 2.0, 0, 0) * bd.Box(length, thickness, width)
    for x in (0.0, length):
        body = body + bd.Pos(x, 0, 0) * (
            bd.Rot(90, 0, 0) * bd.Cylinder(width / 2.0, thickness)
        )
    for x in (0.0, length):
        body = body - bd.Pos(x, 0, 0) * (
            bd.Rot(90, 0, 0) * bd.Cylinder(hole_radius, thickness + 2.0)
        )
    # rotate about Y so +X maps to (dx,dz)
    angle = -math.degrees(math.atan2(dz, dx))
    placed = bd.Pos(p1[0], 0, p1[1]) * (bd.Rot(0, angle, 0) * body)
    if material is not None:
        placed.material = material
    if color:
        placed.color = color
    return placed


def _link(p1, p2, y_center, label, material, color, lever=None):
    """Place a link bar at y_center.  lever=(dx,dz) adds a fused lever arm."""
    dx, dz = p2[0] - p1[0], p2[1] - p1[1]
    local = _bar_local((0, 0), (dx, dz), P.LINK_THICK, P.LINK_WIDTH,
                       P.HOLE_R, material, color)
    placed = bd.Pos(p1[0], y_center, p1[1]) * local
    if lever is not None:
        # The lever vector is given in the world XZ plane relative to the pivot.
        lev = _bar_local((0, 0), lever, P.LINK_THICK, P.LEVER_WIDTH,
                         P.LEVER_HOLE_R, material, color)
        lev = bd.Pos(p1[0], y_center, p1[1]) * lev
        placed = placed + lev
    return _finish(placed, label, material, color)


def _pin_y(y0, y1, x, z, radius, material, color, head=None, label=None):
    shaft = _cyl_y(radius, y0, y1, x, z)
    shape = shaft
    if head is not None:
        hy0, hy1, hr = head
        shape = shaft + _cyl_y(hr, hy0, hy1, x, z)
    if label:
        shape.label = label
    elif material is not None:
        shape.material = material
    if material is not None:
        shape.material = material
    if color:
        shape.color = color
    return shape


def _cyl_between(p1, p2, radius, label, material, color, y_center=0.0):
    """Cylinder along the segment p1->p2 in the XZ plane at fixed Y."""
    x1, z1 = p1
    x2, z2 = p2
    dx, dz = x2 - x1, z2 - z1
    length = math.hypot(dx, dz)
    mid = ((x1 + x2) / 2.0, (z1 + z2) / 2.0)
    shape = bd.Pos(mid[0], y_center, mid[1]) * (
        bd.Rot(0, math.degrees(math.atan2(dx, dz)), 0) * bd.Cylinder(radius, length)
    )
    return _finish(shape, label, material, color)


def _ring_y(outer_r, inner_r, y0, y1, x, z, material, color, label):
    outer = _cyl_y(outer_r, y0, y1, x, z)
    inner = _cyl_y(inner_r, y0 - 1.0, y1 + 1.0, x, z)
    return _finish(outer - inner, label, material, color)


# --------------------------------------------------------------------------
# P3 assembly builder
# --------------------------------------------------------------------------
def _build(raised, with_context=False):
    mat_ss = metals.stainless()
    mat_steel = metals.mild_steel()
    mat_alu = metals.aluminum()
    mat_rubber = plastics.rubber()

    parts = []

    def add(shape, label, material, color, deck=False):
        if deck:
            shape = _move_deck(shape, raised)
        parts.append(_finish(shape, label, material, color))

    # ---------------- deck shell -----------------------------------------
    # top plate with spindle holes and front-corner clearance notches for the
    # existing P2 mount drops (X -560..-540, Y +/-250..300).
    top = _box(P.DECK_X0, P.DECK_X1, P.DECK_Y0, P.DECK_Y1,
               P.TOP_Z0, P.TOP_Z1, "deck_top_plate", mat_ss, "#b8c2cc")
    for y in (P.DISC_Y_LEFT, P.DISC_Y_RIGHT):
        top = top - _hole_z(16.0, P.TOP_Z0 - 1, P.TOP_Z1 + 1, P.DISC_X, y)
    for y0, y1 in ((250.0, 300.0), (-300.0, -250.0)):
        top = top - _box(-560.0, -540.0, y0, y1,
                         P.TOP_Z0 - 1, P.TOP_Z1 + 1, "notch", mat_ss, "#b8c2cc")
    add(top, "deck_top_plate", mat_ss, "#b8c2cc", deck=True)

    # side skirts stop 20 mm short of the front corners to clear the P2 drops.
    for y0, y1, name in ((297.0, 300.0, "left"), (-300.0, -297.0, "right")):
        skirt = _box(P.DECK_X0, -560.0, y0, y1,
                     P.DECK_BOTTOM, P.TOP_Z0, name, mat_ss, "#9aa7b4")
        add(skirt, f"deck_skirt_{name}", mat_ss, "#9aa7b4", deck=True)

    # front lip is only between the two mount drops; rear lip full width
    front_lip = _box(-543.0, -540.0, -250.0, 250.0,
                     P.LIP_Z0, P.LIP_Z1, "front_lip", mat_ss, "#9aa7b4")
    add(front_lip, "deck_front_lip", mat_ss, "#9aa7b4", deck=True)
    rear_lip = _box(P.DECK_X0, P.DECK_X0 + 3.0, -297.0, 297.0,
                    P.LIP_Z0, P.LIP_Z1, "rear_lip", mat_ss, "#9aa7b4")
    add(rear_lip, "deck_rear_lip", mat_ss, "#9aa7b4", deck=True)

    # ---------------- cutters / spindles ---------------------------------
    for y, disc_z, side in (
        (P.DISC_Y_LEFT, P.DISC_Z_LOWER, "left"),
        (P.DISC_Y_RIGHT, P.DISC_Z_UPPER, "right"),
    ):
        # bearing housing (hollow, bolted on top of the deck)
        housing = _ring_z(P.SPINDLE_HOUSING_R, P.SPINDLE_HOUSING_BORE_R,
                          P.SPINDLE_HOUSING_Z0, P.SPINDLE_HOUSING_Z1,
                          P.DISC_X, y, mat_alu, "#6b7280",
                          label=f"spindle_housing_{side}")
        add(housing, f"spindle_housing_{side}", mat_alu, "#6b7280", deck=True)

        shaft = _cyl_z(P.SPINDLE_SHAFT_R, P.SPINDLE_SHAFT_Z0, P.SPINDLE_SHAFT_Z1,
                       P.DISC_X, y, f"spindle_shaft_{side}", mat_steel, "#d1d5db")
        add(shaft, f"spindle_shaft_{side}", mat_steel, "#d1d5db", deck=True)

        sp_pulley = _ring_z(P.PULLEY_R, P.PULLEY_R * 0.0 + P.SPINDLE_SHAFT_R,
                            P.PULLEY_Z - P.PULLEY_T / 2.0,
                            P.PULLEY_Z + P.PULLEY_T / 2.0,
                            P.DISC_X, y, mat_alu, "#cbd5e1")
        add(sp_pulley, f"spindle_pulley_{side}", mat_alu, "#cbd5e1", deck=True)

        # cutting disc (annular plate with bore) and two swing-blade bars
        disc = _ring_z(P.DISC_R, P.DISC_HOLE_R,
                       disc_z - P.DISC_T / 2.0, disc_z + P.DISC_T / 2.0,
                       P.DISC_X, y, mat_steel, "#9ca3af")
        add(disc, f"cutting_disc_{side}", mat_steel, "#9ca3af", deck=True)

        blade_z = disc_z + P.DISC_T / 2.0 + P.BLADE_THICK / 2.0
        for k, ang in enumerate((0.0, 180.0)):
            local_blade = bd.Pos(
                P.BLADE_OFFSET + P.BLADE_LENGTH / 2.0, 0, 0
            ) * bd.Box(P.BLADE_LENGTH, P.BLADE_WIDTH, P.BLADE_THICK)
            blade = bd.Pos(P.DISC_X, y, blade_z) * (
                bd.Rot(0, 0, ang) * local_blade
            )
            add(blade, f"swing_blade_{side}_{k + 1}", mat_steel, "#e5e7eb", deck=True)

    # ---------------- motors / belts / guard ------------------------------
    for y, side in ((P.MOTOR_Y_LEFT, "left"), (P.MOTOR_Y_RIGHT, "right")):
        # square flange + hollow body + shaft (shaft runs through pulley)
        flange = _box(P.MOTOR_X - P.MOTOR_FLANGE / 2, P.MOTOR_X + P.MOTOR_FLANGE / 2,
                      y - P.MOTOR_FLANGE / 2, y + P.MOTOR_FLANGE / 2,
                      P.MOTOR_FLANGE_Z0, P.MOTOR_FLANGE_Z1,
                      "motor_flange", mat_steel, "#374151")
        add(flange, f"mower_motor_flange_{side}", mat_steel, "#374151", deck=True)

        body = _ring_z(P.MOTOR_BODY_R, P.MOTOR_BODY_BORE_R,
                       P.MOTOR_BODY_Z0, P.MOTOR_BODY_Z1,
                       P.MOTOR_X, y, mat_steel, "#1f2937")
        add(body, f"mower_motor_body_{side}", mat_steel, "#1f2937", deck=True)

        shaft = _cyl_z(P.MOTOR_SHAFT_R, P.MOTOR_SHAFT_Z0, P.MOTOR_SHAFT_Z1,
                       P.MOTOR_X, y, "motor_shaft", mat_steel, "#d1d5db")
        add(shaft, f"mower_motor_shaft_{side}", mat_steel, "#d1d5db", deck=True)

        m_pulley = _ring_z(P.PULLEY_R, P.MOTOR_SHAFT_R,
                           P.PULLEY_Z - P.PULLEY_T / 2.0,
                           P.PULLEY_Z + P.PULLEY_T / 2.0,
                           P.MOTOR_X, y, mat_alu, "#cbd5e1")
        add(m_pulley, f"motor_pulley_{side}", mat_alu, "#cbd5e1", deck=True)

        # timing belt: hollow stadium around the two pulleys
        belt_rings = [
            _ring_z(P.BELT_R_OUT, P.BELT_R_IN,
                    P.BELT_Z0, P.BELT_Z1, cx, y, mat_rubber, "#111827")
            for cx in (P.MOTOR_X, P.DISC_X)
        ]
        belt = belt_rings[0] + belt_rings[1]
        y_mid = (P.BELT_R_IN + P.BELT_R_OUT) / 2.0
        for sign in (1.0, -1.0):
            band = bd.Pos((P.MOTOR_X + P.DISC_X) / 2.0, y + sign * y_mid,
                          (P.BELT_Z0 + P.BELT_Z1) / 2.0) * bd.Box(
                P.BELT_CENTER_DIST, P.BELT_R_OUT - P.BELT_R_IN,
                P.BELT_Z1 - P.BELT_Z0)
            belt = belt + band
        add(belt, f"timing_belt_{side}", mat_rubber, "#111827", deck=True)

    # belt guard plate with motor-shaft holes and four standoffs
    guard = _box(P.GUARD_X0, P.GUARD_X1, P.GUARD_Y0, P.GUARD_Y1,
                 P.GUARD_Z0, P.GUARD_Z1, "belt_guard", mat_ss, "#9aa7b4")
    for y in (P.MOTOR_Y_LEFT, P.MOTOR_Y_RIGHT):
        guard = guard - _hole_z(10.0, P.GUARD_Z0 - 1, P.GUARD_Z1 + 1, P.MOTOR_X, y)
    add(guard, "belt_guard", mat_ss, "#9aa7b4", deck=True)
    for i, x in enumerate(P.STANDOFF_X):
        for j, y in enumerate(P.STANDOFF_Y):
            st = _cyl_z(6.0, P.TOP_Z1, P.GUARD_Z0, x, y,
                        f"belt_guard_standoff_{i}{j}", mat_alu, "#6b7280")
            add(st, f"belt_guard_standoff_{i}{j}", mat_alu, "#6b7280", deck=True)

    # ---------------- anti-scalp wheels / brackets -----------------------
    for y, side, ys in (
        (P.WHEEL_Y_LEFT, "left", (P.WHEEL_Y_LEFT - P.WHEEL_WIDTH / 2,
                                  P.WHEEL_Y_LEFT + P.WHEEL_WIDTH / 2)),
        (P.WHEEL_Y_RIGHT, "right", (P.WHEEL_Y_RIGHT - P.WHEEL_WIDTH / 2,
                                    P.WHEEL_Y_RIGHT + P.WHEEL_WIDTH / 2)),
    ):
        wheel = _cyl_y(P.WHEEL_R, ys[0], ys[1], P.WHEEL_X, P.WHEEL_Z_LOW,
                       f"anti_scalp_wheel_{side}", mat_rubber, "#111827")
        add(wheel, f"anti_scalp_wheel_{side}", mat_rubber, "#111827", deck=True)
        by0, by1 = (300.0, 306.0) if side == "left" else (-306.0, -300.0)
        bracket = _box(P.WHEEL_BRACKET_X0, P.WHEEL_BRACKET_X1, by0, by1,
                       P.WHEEL_BRACKET_Z0, P.WHEEL_BRACKET_Z1,
                       "anti_scalp_bracket", mat_ss, "#6b7280")
        add(bracket, f"anti_scalp_bracket_{side}", mat_ss, "#6b7280", deck=True)

    # ---------------- deck pivot brackets and their pins ------------------
    for side, by in (("left", (300.0, 306.0)), ("right", (-306.0, -300.0))):
        bracket = _box(P.DECK_BRACKET_X0, P.DECK_BRACKET_X1, by[0], by[1],
                       P.DECK_BRACKET_Z0, P.DECK_BRACKET_Z1,
                       "deck_pivot_bracket", mat_ss, "#6b7280")
        for z in (P.CH_Z_LOWER + P.LOWER_DZ, P.CH_Z_UPPER + P.LOWER_DZ):
            bracket = bracket - _hole_y(P.HOLE_R, by[0] - 1, by[1] + 1,
                                        P.DECK_PIVOT_X_LOW, z)
        add(bracket, f"deck_pivot_bracket_{side}", mat_ss, "#6b7280", deck=True)

        # lower deck pivot pin; upper pivot uses the full cross shaft
        z = P.CH_Z_LOWER + P.LOWER_DZ
        if side == "left":
            pin = _pin_y(300.0, 330.0, P.DECK_PIVOT_X_LOW, z, P.PIN_R,
                         mat_ss, "#e5e7eb", head=(330.0, 336.0, 9.0))
        else:
            pin = _pin_y(-330.0, -300.0, P.DECK_PIVOT_X_LOW, z, P.PIN_R,
                         mat_ss, "#e5e7eb", head=(-336.0, -330.0, 9.0))
        add(pin, f"deck_lower_pivot_pin_{side}", mat_ss, "#e5e7eb", deck=True)

    # upper pivot shaft (crosses both sides; passes through bracket/link holes)
    upper_shaft = _pin_y(-330.0, 330.0, P.DECK_PIVOT_X_LOW,
                         P.CH_Z_UPPER + P.LOWER_DZ, P.PIN_R, mat_ss, "#e5e7eb",
                         label="upper_pivot_shaft")
    add(upper_shaft, "upper_pivot_shaft", mat_ss, "#e5e7eb", deck=True)

    # ---------------- fixed chassis adapters / pins ----------------------
    for side, by in (("left", (300.0, 306.0)), ("right", (-306.0, -300.0))):
        adapter = _box(P.ADAPTER_X0, P.ADAPTER_X1, by[0], by[1],
                       P.ADAPTER_Z0, P.ADAPTER_Z1, "adapter_plate",
                       mat_ss, "#4b5563")
        for z in (P.CH_Z_LOWER, P.CH_Z_UPPER):
            adapter = adapter - _hole_y(P.HOLE_R, by[0] - 1, by[1] + 1,
                                        P.CH_X, z)
        add(adapter, f"adapter_plate_{side}", mat_ss, "#4b5563")

        for z, zname in ((P.CH_Z_UPPER, "upper"), (P.CH_Z_LOWER, "lower")):
            # The lower chassis pin reaches the actuator lever plane (Y=325..335);
            # the upper pin stops at Y=325 so the raised lever cannot touch it.
            pin_end = 321.0 if zname == "upper" else 335.0
            head0, head1 = (pin_end, pin_end + 4.0)
            if side == "left":
                pin = _pin_y(300.0, pin_end, P.CH_X, z, P.PIN_R, mat_ss, "#e5e7eb",
                             head=(head0, head1, 9.0))
            else:
                pin = _pin_y(-pin_end, -300.0, P.CH_X, z, P.PIN_R, mat_ss, "#e5e7eb",
                             head=(-head1, -head0, 9.0))
            add(pin, f"chassis_pivot_pin_{zname}_{side}", mat_ss, "#e5e7eb")

    # ---------------- actuator tower (fixed) ------------------------------
    post = _box(P.TOWER_X0, P.TOWER_X1, P.TOWER_POST_Y0, P.TOWER_POST_Y1,
                P.TOWER_Z0, P.TOWER_Z1, "actuator_tower_post",
                mat_ss, "#4b5563")
    add(post, "actuator_tower_post", mat_ss, "#4b5563")

    tower = _box(P.TOWER_X0, P.TOWER_X1, P.TOWER_Y0, P.TOWER_Y1,
                 P.TOWER_Z0, P.TOWER_Z1, "actuator_tower_plate",
                 mat_ss, "#4b5563")
    # vertical slot for floating (pin at centre)
    slot_l = P.TOWER_SLOT_LEN / 2.0
    slot_w = P.TOWER_SLOT_W / 2.0
    slot = bd.Pos(P.TOWER_SLOT_X, 0, P.TOWER_SLOT_Z + slot_l - slot_w) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(slot_w, 12.0))
    slot2 = bd.Pos(P.TOWER_SLOT_X, 0, P.TOWER_SLOT_Z - slot_l + slot_w) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(slot_w, 12.0))
    slot_box = bd.Pos(P.TOWER_SLOT_X, 0, P.TOWER_SLOT_Z) * bd.Box(
        P.TOWER_SLOT_W, 12.0, P.TOWER_SLOT_LEN - 2 * slot_w)
    # cylinders above are at y=0; shift them to tower plate Y centre 345
    tower_y_mid = (P.TOWER_Y0 + P.TOWER_Y1) / 2.0
    slot = bd.Pos(0, tower_y_mid, 0) * slot
    slot2 = bd.Pos(0, tower_y_mid, 0) * slot2
    slot_box = bd.Pos(0, tower_y_mid, 0) * slot_box
    tower = tower - slot - slot2 - slot_box
    add(tower, "actuator_tower_plate", mat_ss, "#4b5563")

    bridge = _box(P.TOWER_X0, P.TOWER_X1, P.TOWER_POST_Y1, P.TOWER_Y0,
                  P.TOWER_BRIDGE_Z0, P.TOWER_BRIDGE_Z1, "actuator_tower_bridge",
                  mat_ss, "#4b5563")
    add(bridge, "actuator_tower_bridge", mat_ss, "#4b5563")

    # ---------------- four-bar links and lever ---------------------------
    p_ch_low = (P.CH_X, P.CH_Z_LOWER)
    p_ch_up = (P.CH_X, P.CH_Z_UPPER)
    p_dk_low = (P.DECK_PIVOT_X_LOW, P.CH_Z_LOWER + P.LOWER_DZ)
    p_dk_up = (P.DECK_PIVOT_X_LOW, P.CH_Z_UPPER + P.LOWER_DZ)
    # raised deck pivots are rigidly attached to the deck, so use the raised
    # deck translation of the deck pivot points (not the chassis-relative dx).
    p_dk_low_r = (P.DECK_PIVOT_X_LOW + P.DECK_SHIFT_X,
                  P.CH_Z_LOWER + P.LOWER_DZ + P.DECK_SHIFT_Z)
    p_dk_up_r = (P.DECK_PIVOT_X_LOW + P.DECK_SHIFT_X,
                 P.CH_Z_UPPER + P.LOWER_DZ + P.DECK_SHIFT_Z)

    lever_low = (P.LEVER_DX, P.LEVER_DZ)
    lever_raised = P.rotate_xz(P.LEVER_DX, P.LEVER_DZ, P.LEVER_ROT_DEG)

    if not raised:
        links = (
            (p_ch_up, p_dk_up, 315.0, "upper_link_left", None),
            (p_ch_low, p_dk_low, 315.0, "lower_link_left", None),
            (p_ch_up, p_dk_up, -315.0, "upper_link_right", None),
            (p_ch_low, p_dk_low, -315.0, "lower_link_right", None),
        )
        lever_tip = P.LEVER_TIP_LOW
    else:
        links = (
            (p_ch_up, p_dk_up_r, 315.0, "upper_link_left", None),
            (p_ch_low, p_dk_low_r, 315.0, "lower_link_left", None),
            (p_ch_up, p_dk_up_r, -315.0, "upper_link_right", None),
            (p_ch_low, p_dk_low_r, -315.0, "lower_link_right", None),
        )
        lever_tip = P.LEVER_TIP_RAISED

    for p1, p2, y, name, lev in links:
        link = _link(p1, p2, y, name, mat_steel, "#6b7280", lever=lev)
        add(link, name, mat_steel, "#6b7280")

    # separate actuator lever, offset outside the link plane (Y=330) so it
    # does not cross the upper link; pinned to the lower-link chassis pivot.
    lever_local = _bar_local((0, 0), lever_raised if raised else lever_low,
                             P.LINK_THICK, P.LEVER_WIDTH, P.LEVER_HOLE_R,
                             mat_steel, "#6b7280")
    lever = bd.Pos(P.CH_X, P.ACT_Y, P.CH_Z_LOWER) * lever_local
    add(lever, "actuator_lever", mat_steel, "#6b7280")

    # ---------------- linear actuator 24 V --------------------------------
    anchor = (P.ACT_ANCHOR_X, P.ACT_ANCHOR_Z)
    ax, az = anchor
    tx, tz = lever_tip
    dx, dz = tx - ax, tz - az
    dist = math.hypot(dx, dz)
    ux, uz = dx / dist, dz / dist
    p_body_end = (ax + ux * P.ACT_BODY_LEN, az + uz * P.ACT_BODY_LEN)
    body = _cyl_between(anchor, p_body_end, P.ACT_BODY_R,
                        "actuator_body", mat_steel, "#1f2937",
                        y_center=P.ACT_Y)
    # Stop the rod 20 mm short of the lever tip and use a fork/clevis that
    # straddles the lever plate (lever Y=325..335).  This is a proper pin
    # joint, not a rod lying in the lever's plane.
    r_end = (ax + ux * (dist - 20.0), az + uz * (dist - 20.0))
    rod = _cyl_between(p_body_end, r_end, P.ACT_ROD_R,
                       "actuator_rod", mat_steel, "#d1d5db",
                       y_center=P.ACT_Y)
    actuator = body + rod
    # cross tube at the clevis root
    actuator = actuator + _cyl_y(5.0, 321.0, 339.0, r_end[0], r_end[1])
    for fy, fy_name in ((322.5, "lower"), (337.5, "upper")):
        arm = _bar_local((0, 0),
                         (lever_tip[0] - r_end[0], lever_tip[1] - r_end[1]),
                         3.0, 16.0, 6.0, mat_steel, "#1f2937")
        arm = bd.Pos(r_end[0], fy, r_end[1]) * arm
        actuator = actuator + arm
    # cross-hole at the anchor pin (axis Y) so the pin does not collide
    actuator = actuator - _hole_y(5.8, 300.0, 360.0, ax, az)
    add(actuator, "linear_actuator_24v", mat_steel, "#1f2937")

    # anchor pin through actuator eye and tower slot (Y 309..350, head 350..356)
    ap = _pin_y(324.0, 370.0, ax, az, P.PIN_R, mat_ss, "#e5e7eb",
                head=(370.0, 376.0, 9.0))
    add(ap, "actuator_anchor_pin", mat_ss, "#e5e7eb")

    cp = _pin_y(320.0, 340.0, lever_tip[0], lever_tip[1], 5.0, mat_ss, "#e5e7eb",
                head=(340.0, 344.0, 8.0))
    add(cp, "actuator_clevis_pin", mat_ss, "#e5e7eb")

    # ---------------- context (P1 tracks + P2 chassis) --------------------
    if with_context:
        from track_unit import track_unit
        from chassis_frame import chassis_frame
        for sign, name in ((1.0, "track_left_ctx"), (-1.0, "track_right_ctx")):
            shape = bd.Pos(0, sign * 295.0, 0) * track_unit().shape
            parts.append(_finish(shape, name, None, "#2f3437"))
        parts.append(_finish(chassis_frame().shape, "chassis_frame_ctx", None, "#6b7280"))

    result = bd.Compound(children=parts, label="p3_rear_deck")
    return result


@model
def p3_rear_deck_lower():
    return _build(False, with_context=False)


@model
def p3_rear_deck_raised():
    return _build(True, with_context=False)


@model
def p3_context_lower():
    return _build(False, with_context=True)


@model
def p3_context_raised():
    return _build(True, with_context=True)


if __name__ == "__main__":
    p3_rear_deck_lower()
    p3_rear_deck_raised()
    p3_context_lower()
    p3_context_raised()
