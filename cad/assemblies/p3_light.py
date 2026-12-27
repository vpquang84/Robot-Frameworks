"""P3 light — fixed lightweight rear cutter deck, 1 BLDC driving 2 spindles.

Target <=24 kg. This is a **fixed-deck** detail: the original P3 four-bar lift,
linear actuator, actuator tower and anti-scalp wheels are NOT included. The deck
is hung from the P6 rear mount arms by four 3 mm steel hangers.

Kept from P3: 2 x Ø300 discs at (-690, ±140), 20 mm overlap (280 mm centres),
same deck envelope X -840..-540, Y ±300, 8S-24V BLDC class. One motor is at
(-585, 0), with two belt loops to the two spindle pulleys (Z 202..208 and 209..215).
No aluminium; all structural material is SS304 / mild steel; belts are rubber.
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


def _box(x0, x1, y0, y1, z0, z1, label, material, color):
    s = bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0)
    return _finish(s, label, material, color)


def _cyl_z(r, z0, z1, x, y, label, material, color):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color)


def _ring_z(ro, ri, z0, z1, x, y, label, material, color):
    s = _cyl_z(ro, z0, z1, x, y, label, material, color)
    hole = _cyl_z(ri, z0 - 1, z1 + 1, x, y, "void", None, color)
    return _finish(s - hole, label, material, color)


def _belt_loop(c1, c2, z0, z1, label):
    """Rubber belt loop around two pulleys in the XY plane (stadium ring)."""
    x1, y1 = c1
    x2, y2 = c2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ang = math.degrees(math.atan2(dy, dx))
    r_out, r_in = 36.0, 30.5
    parts = []
    for x, y in (c1, c2):
        parts.append(_cyl_z(r_out, z0, z1, x, y, "b", None, "#111827"))
        parts.append(_cyl_z(r_in, z0 - 1, z1 + 1, x, y, "v", None, "#111827"))
    # This odd construction is replaced below by a single fused stadium loop.
    outer = bd.Pos((x1 + x2) / 2, (y1 + y2) / 2, (z0 + z1) / 2) * (
        bd.Rot(0, 0, ang) * bd.Box(L, 2 * r_out, z1 - z0))
    inner = bd.Pos((x1 + x2) / 2, (y1 + y2) / 2, (z0 + z1) / 2 - 1) * (
        bd.Rot(0, 0, ang) * bd.Box(L, 2 * r_in, z1 - z0 + 2))
    loop = outer - inner
    for x, y in (c1, c2):
        ring = _ring_z(r_out, r_in, z0, z1, x, y, "b", None, "#111827")
        loop = loop + ring
    return _finish(loop, label, plastics.rubber(), "#111827")


@model
def p3_light():
    ss = metals.stainless()
    steel = metals.mild_steel()
    rubber = plastics.rubber()
    parts = []

    # Deck top 2.5 mm SS304; holes for the two spindle shafts.
    top = _box(-840, -540, -300, 300, 138, 140.5, "deck_top_plate_2_5mm", ss, "#b8c2cc")
    for y in (140.0, -140.0):
        top = top - _cyl_z(20, 136, 143, -690, y, "hole", None, "#b8c2cc")
    parts.append(top)

    # Side skirts + front/rear lips, 1.5 mm SS304.
    parts.append(_box(-840, -540, 297, 300, 70, 138,
                      "deck_skirt_left", ss, "#9aa7b4"))
    parts.append(_box(-840, -540, -300, -297, 70, 138,
                      "deck_skirt_right", ss, "#9aa7b4"))
    parts.append(_box(-540, -538.5, -297, 297, 80, 138,
                      "deck_front_lip", ss, "#9aa7b4"))
    parts.append(_box(-841.5, -840, -297, 297, 80, 138,
                      "deck_rear_lip", ss, "#9aa7b4"))

    # Two Ø300 discs (20 mm overlap), 3 mm thick, with two swing blades each.
    for side, y, zc in (("left", 140.0, 60.0), ("right", -140.0, 65.0)):
        parts.append(_ring_z(150, 10, zc - 1.5, zc + 1.5, -690, y,
                             f"cutting_disc_{side}_300", steel, "#9ca3af"))
        for k, ang in enumerate((0.0, 180.0)):
            local = bd.Pos(70 + 75 / 2, 0, 0) * bd.Box(75, 24, 4)
            blade = bd.Pos(-690, y, zc + 1.5 + 2.0) * (bd.Rot(0, 0, ang) * local)
            parts.append(_finish(blade, f"swing_blade_{side}_{k+1}", steel, "#e5e7eb"))

    # Steel spindle housings + shafts.
    for side, y in (("left", 140.0), ("right", -140.0)):
        parts.append(_ring_z(32, 9, 110, 138, -690, y,
                             f"spindle_housing_{side}", steel, "#6b7280"))
        parts.append(_cyl_z(8, 47, 220, -690, y,
                            f"spindle_shaft_{side}", steel, "#d1d5db"))
        parts.append(_ring_z(30, 8.5, 198, 214, -690, y,
                             f"spindle_pulley_{side}", steel, "#cbd5e1"))

    # One central BLDC at (-585,0), with motor mount, shaft and pulley.
    mx, my = -585.0, 0.0
    parts.append(_box(mx - 43, mx + 43, my - 43, my + 43, 230, 238,
                      "mower_motor_flange", steel, "#374151"))
    parts.append(_ring_z(40, 30, 238, 338, mx, my,
                         "mower_motor_body", steel, "#1f2937"))
    parts.append(_cyl_z(6, 190, 230, mx, my,
                        "mower_motor_shaft", steel, "#d1d5db"))
    parts.append(_ring_z(30, 6.5, 198, 214, mx, my,
                         "motor_pulley_steel", steel, "#cbd5e1"))
    mount = _box(mx - 55, mx + 55, my - 55, my + 55, 226, 230,
                 "motor_mount_plate", ss, "#6b7280")
    mount = mount - _cyl_z(10, 224, 232, mx, my, "hole", None, "#6b7280")
    parts.append(mount)
    for i, (dx, dy) in enumerate(((-36, -36), (-36, 36), (36, -36), (36, 36)), start=1):
        parts.append(_cyl_z(5, 140.5, 226, mx + dx, my + dy,
                            f"motor_mount_post_{i}", steel, "#6b7280"))

    # Belt guard plate 2 mm above the belts/pulleys, with shaft holes.
    guard = _box(-730, -550, -215, 215, 216, 218, "belt_guard_2mm", ss, "#9aa7b4")
    for x, y in ((-585, 0), (-690, 140), (-690, -140),
                 (mx - 36, my - 36), (mx - 36, my + 36),
                 (mx + 36, my - 36), (mx + 36, my + 36)):
        guard = guard - _cyl_z(10, 214, 220, x, y, "hole", None, "#9aa7b4")
    for x, y in ((-594.3, 102.4), (-594.3, -102.4)):
        guard = guard - _cyl_z(20, 214, 220, x, y, "hole", None, "#9aa7b4")
    parts.append(guard)
    for i, (x, y) in enumerate(((-710, 180), (-710, -180), (-570, 180), (-570, -180)), start=1):
        parts.append(_cyl_z(5, 140.5, 216, x, y,
                            f"guard_post_{i}", steel, "#6b7280"))

    # Two belts from the center motor pulley to the left/right spindle pulleys.
    parts.append(_belt_loop((-585, 0), (-690, 140), 202, 208, "timing_belt_left"))
    parts.append(_belt_loop((-585, 0), (-690, -140), 209, 215, "timing_belt_right"))

    # ---- belt tensioner / idler assemblies (one per belt) -----------------
    # Each idler presses the outer face of its belt at the belt midpoint:
    # motor (-585,0) -> spindle (-690, +/-140); midpoint (-637.5, +/-70);
    # outward normal (0.8, +/-0.6); centre offset = belt outer R36 + idler R18
    # = 54 mm -> idler centre (-594.3, +/-102.4).  The idler is a POM wheel on
    # a steel stud carried by a steel tensioner arm pivoting on the deck.
    pom = plastics.pom()
    for side, sy, zc in (("left", 1.0, 204.0), ("right", -1.0, 212.0)):
        pivot = (-650.0, sy * 50.0)
        idler_c = (-594.3, sy * 102.4)
        dx, dy = idler_c[0] - pivot[0], idler_c[1] - pivot[1]
        L = math.hypot(dx, dy)
        ang = math.degrees(math.atan2(dy, dx))
        mid = ((pivot[0] + idler_c[0]) / 2.0, (pivot[1] + idler_c[1]) / 2.0)
        arm = bd.Box(L + 20.0, 18.0, 4.0)
        arm = arm - _cyl_z(5.5, -3, 3, -L / 2.0, 0.0, "h", None, "#000")
        arm = arm - _cyl_z(6.0, -3, 3, L / 2.0, 0.0, "h", None, "#000")
        arm = bd.Pos(mid[0], mid[1], 143.0) * (bd.Rot(0, 0, ang) * arm)
        parts.append(_finish(arm, f"tensioner_arm_{side}", steel, "#374151"))
        # pivot bolt through deck/arm (arm has a round pivot; slotted base is
        # specified on the shop drawing for +/-3 mm belt adjustment)
        parts.append(_cyl_z(4.5, 140.5, 147, pivot[0], pivot[1],
                            f"tensioner_pivot_bolt_{side}", steel, "#d1d5db"))
        # vertical idler stud from deck top to just above the POM wheel
        top = 210.0 if side == "left" else 218.0
        parts.append(_cyl_z(4.5, 140.5, top, idler_c[0], idler_c[1],
                            f"tensioner_idler_stud_{side}", steel, "#d1d5db"))
        parts.append(_ring_z(18.0, 5.0, zc - 6.0, zc + 6.0, idler_c[0], idler_c[1],
                             f"tensioner_idler_pom_{side}", pom, "#a3a3a3"))

    # Four fixed hangers to P6 rear mower mount arms (X -540..-500, Y ±250..300, Z 200..240).
    for i, (y0, y1) in enumerate(((250, 300), (-300, -250)), start=1):
        parts.append(_box(-540, -537, y0, y1, 140, 200,
                          f"deck_hanger_{i}", ss, "#6b7280"))

    return bd.Compound(children=parts, label="p3_light")


if __name__ == "__main__":
    p3_light()
