"""P1 track unit assembly (one side, local Y = 0).

Run with cad/parts on PYTHONPATH, e.g. from the repo root:
  $env:PYTHONPATH = \"$PWD\\cad\\parts\"; cad run cad/assemblies/track_unit.py
"""

import build123d as bd
from cad import model

from params import (
    SPROCKET_X, SPROCKET_Z, IDLER_X, IDLER_Z,
    ROAD_WHEEL_X, ROAD_WHEEL_Z, TENSIONER_X, TENSIONER_Y, TENSIONER_Z,
)
from track_belt import track_belt
from track_frame import track_frame
from sprocket import sprocket
from idler import idler
from road_wheel import road_wheel
from tensioner import tensioner


@model
def track_unit():
    children = []

    belt = track_belt().shape
    belt.label = "track_belt"
    children.append(belt)

    frame = track_frame().shape
    frame.label = "track_frame"
    children.append(frame)

    spr = bd.Pos(SPROCKET_X, 0, SPROCKET_Z) * sprocket().shape
    spr.label = "sprocket_9T"
    children.append(spr)

    idl = bd.Pos(IDLER_X, 0, IDLER_Z) * idler().shape
    idl.label = "idler_130"
    children.append(idl)

    for i, x in enumerate(ROAD_WHEEL_X):
        wheel = bd.Pos(x, 0, ROAD_WHEEL_Z) * road_wheel().shape
        wheel.label = f"road_wheel_{i + 1}"
        children.append(wheel)

    for sign, name in ((1.0, "tensioner_left"), (-1.0, "tensioner_right")):
        block = bd.Pos(TENSIONER_X, sign * TENSIONER_Y, TENSIONER_Z) * tensioner().shape
        block.label = name
        children.append(block)

    result = bd.Compound(children=children, label="track_unit")
    return result


if __name__ == "__main__":
    track_unit()
