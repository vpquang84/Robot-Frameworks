"""P6 chassis revision (target ~140 kg configuration).

- Keeps P2 outer width / side rails and front/rear crossmembers.
- Removes the P2 mid crossmember and the old central battery tray.
- Adds two right-side low cradles above the right track:
    * battery side cradle (battery bottom Z=210)
    * 3D-printed control-box cradle (box bottom Z=210)
- Lowest new chassis part is Z=200; the 130 mm ground-clearance line is untouched.
- Geometry is an envelope; BOM mass target chassis + cradles = 14.0 kg (steel SS400/304,
  optimised thickness/ribs, not represented by solid-box CAD mass).
"""

import build123d as bd
from cad import model


def _box(x0, x1, y0, y1, z0, z1, label, color):
    p = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )
    p.label = label
    p.color = color
    return p


@model
def p6_chassis_frame():
    parts = []
    # side rails identical envelope to P2
    parts.append(_box(-500, 500, 330, 385, 200, 240, "side_rail_left", "#4b5563"))
    parts.append(_box(-500, 500, -385, -330, 200, 240, "side_rail_right", "#4b5563"))
    # front/rear crossmembers kept; mid crossmember removed
    parts.append(_box(-500, -460, -330, 330, 200, 240, "crossmember_rear", "#6b7280"))
    parts.append(_box(460, 500, -330, 330, 200, 240, "crossmember_front", "#6b7280"))
    # P3 mower mount arms/drops retained
    for sign, side in ((1.0, "left"), (-1.0, "right")):
        y0, y1 = sorted((sign * 250.0, sign * 300.0))
        parts.append(_box(-540, -500, y0, y1, 200, 240,
                          f"mower_mount_arm_{side}", "#4b5563"))
        parts.append(_box(-560, -540, y0, y1, 160, 240,
                          f"mower_mount_drop_{side}", "#4b5563"))
    # right-side cradles above the right track (bottom Z=200, 1.2 mm above track top)
    parts.append(_box(-115, 425, -330, -80, 200, 210,
                      "battery_side_cradle", "#6b7280"))
    parts.append(_box(-460, -180, -330, -80, 200, 210,
                      "control_box_side_cradle", "#6b7280"))
    return bd.Compound(children=parts, label="p6_chassis_frame")


if __name__ == "__main__":
    p6_chassis_frame()
