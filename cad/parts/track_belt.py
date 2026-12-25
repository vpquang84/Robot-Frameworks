"""Simplified rubber track belt loop for 180 x 60 x 36.

The pitch curve runs around a 9T sprocket (pitch radius 87.7 mm) and a
130 mm idler (radius 65 mm) with 840 mm centre distance.  The loop is built
from a flat bottom run, a sloped top run and two hollow wrap cylinders.
Track grousers / internal guide lugs are not modelled yet (P1 detail).
"""

import math

import build123d as bd
from cad import model

from params import (
    TRACK_WIDTH, TRACK_THICKNESS, SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R,
    IDLER_X, IDLER_Z, IDLER_R, TRACK_CENTER_DISTANCE,
)


@model
def track_belt():
    half_w = TRACK_WIDTH / 2.0
    t = TRACK_THICKNESS

    def cyl_y(radius, height, x, z):
        return bd.Pos(x, 0, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(radius, height))

    # rear wrap around the sprocket (inner radius = pitch radius)
    rear_outer = cyl_y(SPROCKET_PITCH_R + t, TRACK_WIDTH, SPROCKET_X, SPROCKET_Z)
    rear_inner = cyl_y(SPROCKET_PITCH_R, TRACK_WIDTH + 2.0, SPROCKET_X, SPROCKET_Z)
    rear_wrap = rear_outer - rear_inner

    # front wrap around the idler
    front_outer = cyl_y(IDLER_R + t, TRACK_WIDTH, IDLER_X, IDLER_Z)
    front_inner = cyl_y(IDLER_R, TRACK_WIDTH + 2.0, IDLER_X, IDLER_Z)
    front_wrap = front_outer - front_inner

    # bottom run: outer bottom at Z = 0, inner bottom at Z = t
    bottom_run = bd.Pos(0, 0, t / 2.0) * bd.Box(TRACK_CENTER_DISTANCE, TRACK_WIDTH, t)

    # top run: tangent between the two pitch circles, sloped down toward +X
    z_rear_inner = SPROCKET_Z + SPROCKET_PITCH_R
    z_front_inner = IDLER_Z + IDLER_R
    dz = z_rear_inner - z_front_inner
    run_len = math.hypot(TRACK_CENTER_DISTANCE, dz)
    angle = math.degrees(math.atan2(dz, TRACK_CENTER_DISTANCE))
    z_mid = (z_rear_inner + z_front_inner) / 2.0 + t / 2.0
    top_run = bd.Pos(0, 0, z_mid) * (
        bd.Rot(0, angle, 0) * bd.Box(run_len, TRACK_WIDTH, t)
    )

    # Fuse the four overlapping pieces into one closed belt solid so the CAD
    # interference check sees one belt, not four overlapping sub-solids.
    result = rear_wrap + front_wrap + bottom_run + top_run
    result.label = "track_belt"
    result.color = "#1f2937"
    return result


if __name__ == "__main__":
    track_belt()
