"""Track frame side plates (inner side of the rubber belt)."""

import build123d as bd
from cad import model

from params import (
    TRACK_FRAME_THICK, TRACK_FRAME_PLATE_Y,
    TRACK_FRAME_X_MIN, TRACK_FRAME_X_MAX,
    TRACK_FRAME_Z_MIN, TRACK_FRAME_Z_MAX,
    SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R,
    IDLER_X, IDLER_Z, IDLER_R, TRACK_THICKNESS,
)


@model
def track_frame():
    length_x = TRACK_FRAME_X_MAX - TRACK_FRAME_X_MIN
    height_z = TRACK_FRAME_Z_MAX - TRACK_FRAME_Z_MIN
    cx = (TRACK_FRAME_X_MIN + TRACK_FRAME_X_MAX) / 2.0
    cz = (TRACK_FRAME_Z_MIN + TRACK_FRAME_Z_MAX) / 2.0
    children = []
    for sign, name in ((1.0, "track_frame_plate_left"), (-1.0, "track_frame_plate_right")):
        plate = bd.Pos(cx, sign * TRACK_FRAME_PLATE_Y, cz) * bd.Box(
            length_x, TRACK_FRAME_THICK, height_z
        )
        # Clearance cut-outs for the sprocket and idler wraps.
        for wheel_x, wheel_z, wheel_r in (
            (SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R + TRACK_THICKNESS + 1.0),
            (IDLER_X, IDLER_Z, IDLER_R + TRACK_THICKNESS + 1.0),
        ):
            hole = bd.Pos(wheel_x, sign * TRACK_FRAME_PLATE_Y, wheel_z) * (
                bd.Rot(90, 0, 0) * bd.Cylinder(wheel_r, TRACK_FRAME_THICK + 2.0)
            )
            plate = plate - hole
        placed = plate
        placed.label = name
        placed.color = "#4b5563"
        children.append(placed)
    result = bd.Compound(children=children, label="track_frame")
    result.color = "#4b5563"
    return result


if __name__ == "__main__":
    track_frame()
