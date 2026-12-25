"""Road wheel, diameter 100 mm."""

import build123d as bd
from cad import model

from params import ROAD_WHEEL_R, ROAD_WHEEL_WIDTH


@model
def road_wheel():
    disc = bd.Rot(90, 0, 0) * bd.Cylinder(ROAD_WHEEL_R, ROAD_WHEEL_WIDTH)
    hub = bd.Rot(90, 0, 0) * bd.Cylinder(18.0, ROAD_WHEEL_WIDTH + 10.0)
    result = disc + hub
    result.label = "road_wheel_100"
    result.color = "#6b7280"
    return result


if __name__ == "__main__":
    road_wheel()
