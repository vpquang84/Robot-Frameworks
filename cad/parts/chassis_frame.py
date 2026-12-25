"""P2 chassis frame envelope: side rails, crossmembers, battery tray,
rear mower mount and front bumper.  Concept geometry, not final section sizes.
"""

import build123d as bd
from cad import model

from params import (
    CHASSIS_X0, CHASSIS_X1, CHASSIS_Z0, CHASSIS_Z1,
    REAR_DECK_X0, REAR_DECK_X1,
)


def _box(x0, x1, y0, y1, z0, z1, label, color):
    s = bd.Box(x1 - x0, y1 - y0, z1 - z0)
    p = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * s
    p.label = label
    p.color = color
    return p


@model
def chassis_frame():
    parts = []

    # Side rails above the tracks (outer edge at +/-385 -> overall width 770)
    parts.append(_box(-500, 500, 330, 385, 200, 240, "side_rail_left", "#4b5563"))
    parts.append(_box(-500, 500, -385, -330, 200, 240, "side_rail_right", "#4b5563"))

    # Crossmembers between the side rails (not overlapping the side rails)
    for x0, x1, name in (
        (-500, -460, "crossmember_rear"),
        (-30, 30, "crossmember_mid"),
        (460, 500, "crossmember_front"),
    ):
        parts.append(_box(x0, x1, -330, 330, 200, 240, name, "#6b7280"))

    # Battery tray on top of the crossmembers
    parts.append(_box(-300, 200, -200, 200, 240, 250, "battery_tray", "#9ca3af"))

    # Rear mower mount: two arms above the track, drops behind the track rear
    for sign, side in ((1.0, "left"), (-1.0, "right")):
        y0, y1 = sorted((sign * 250.0, sign * 300.0))
        parts.append(_box(-540, -500, y0, y1, 200, 240,
                          f"mower_mount_arm_{side}", "#4b5563"))
        parts.append(_box(-560, -540, y0, y1, 160, 240,
                          f"mower_mount_drop_{side}", "#4b5563"))

    # Short front bumper (rear end uses the rear mower mount)
    parts.append(_box(500, 530, -385, 385, 200, 280, "bumper_front", "#111827"))

    result = bd.Compound(children=parts, label="chassis_frame")
    return result


if __name__ == "__main__":
    chassis_frame()
