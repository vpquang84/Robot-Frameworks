"""Read-only mass/CoG/static-moment estimate for the P3 rear deck.

Run: $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies"; cad run cad/checks/p3_mass_cog.py
Mass comes from the CAD materials (grams in build123d), so purchased motors and
the actuator are approximate steel-envelope masses, not supplier weights.
"""

import math

from p3_rear_deck import p3_rear_deck_lower
import p3_params as P

G = 9.81


def classify(label):
    if label in ("adapter_plate_left", "adapter_plate_right"):
        return "fixed"
    if label.startswith("actuator_tower") or label in ("linear_actuator_24v", "actuator_anchor_pin"):
        return "fixed"
    if label in ("actuator_lever", "actuator_clevis_pin"):
        return "link"
    if label.startswith("upper_link") or label.startswith("lower_link"):
        return "link"
    if label.startswith("chassis_pivot_pin"):
        return "fixed"
    if label.startswith("deck_") or label.startswith("spindle_") or label.startswith("cutting_disc"):
        return "deck"
    if label.startswith("swing_blade") or label.startswith("mower_motor") or label.startswith("motor_pulley"):
        return "deck"
    if label.startswith("timing_belt") or label.startswith("belt_guard") or label.startswith("anti_scalp"):
        return "deck"
    return "deck"


def summarize(handle):
    groups = {}
    total_mass = 0.0
    sx = sy = sz = 0.0
    for part in handle.shape.children:
        label = getattr(part, "label", "")
        m = part.mass() / 1000.0  # kg
        c = part.center()
        g = groups.setdefault(classify(label), {"m": 0.0, "x": 0.0, "y": 0.0, "z": 0.0})
        g["m"] += m
        g["x"] += m * c.X
        g["y"] += m * c.Y
        g["z"] += m * c.Z
        total_mass += m
        sx += m * c.X
        sy += m * c.Y
        sz += m * c.Z
    print(f"TOTAL mass {total_mass:.2f} kg; CoG x={sx/total_mass:.1f} y={sy/total_mass:.1f} z={sz/total_mass:.1f} mm")
    for name, g in sorted(groups.items()):
        if g["m"] > 0:
            print(f"  {name:5s} {g['m']:6.2f} kg  CoG x={g['x']/g['m']:8.1f} y={g['y']/g['m']:7.1f} z={g['z']/g['m']:7.1f} mm")
    return total_mass, groups, (sx / total_mass, sy / total_mass, sz / total_mass)


def main():
    h = p3_rear_deck_lower()
    total, groups, cog = summarize(h)
    deck = groups["deck"]
    m_deck = deck["m"]
    cx, cy, cz = deck["x"] / m_deck, deck["y"] / m_deck, deck["z"] / m_deck
    print(f"Deck group (moves with deck): {m_deck:.2f} kg; CoG ({cx:.1f}, {cy:.1f}, {cz:.1f}) mm at lowered")
    print(f"Raised CoG shift: X + {P.DECK_SHIFT_X:.2f} mm, Z + {P.DECK_SHIFT_Z:.1f} mm -> "
          f"({cx + P.DECK_SHIFT_X:.1f}, {cy:.1f}, {cz + P.DECK_SHIFT_Z:.1f}) mm")

    # Static moment of the deck group about the chassis pivot axis (Y) at X=CH_X.
    for state, x_shift, z_shift in (("lowered", 0.0, 0.0), ("raised", P.DECK_SHIFT_X, P.DECK_SHIFT_Z)):
        xc = cx + x_shift
        moment = m_deck * G * abs(xc - P.CH_X) / 1000.0  # N*m
        # actuator line: anchor -> lever tip at Y=330.  The lever is attached to
        # the lower-link pivot (chassis lower pivot), so the actuator force acts
        # about that pivot.  Tipping/deck moment is also estimated about the same
        # axis; this is a static first-order check, not a dynamic model.
        tip = P.LEVER_TIP_LOW if state == "lowered" else P.LEVER_TIP_RAISED
        ax, az = P.ACT_ANCHOR_X, P.ACT_ANCHOR_Z
        px, pz = P.CH_X, P.CH_Z_LOWER
        # perpendicular distance from pivot to actuator line
        dx, dz = tip[0] - ax, tip[1] - az
        dline = abs((px - ax) * dz - (pz - az) * dx) / math.hypot(dx, dz)
        force = m_deck * G * abs(xc - P.CH_X) / dline if dline else float("inf")
        print(f"{state:8s}: chassis-top lever arm d={dline:.1f} mm; "
              f"deck weight moment about pivot = {moment:.1f} N*m; "
              f"first-order actuator force = {force:.0f} N (1000 N rated, static only)")
    print("Note: masses are CAD material masses; purchased motors/actuator use steel envelopes, "
          "so replace with supplier weights when available. No dynamic/inertia/impact check here.")


if __name__ == "__main__":
    main()
