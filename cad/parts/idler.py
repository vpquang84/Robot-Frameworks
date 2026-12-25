"""Front idler, diameter 130 mm."""

import build123d as bd
from cad import model

from params import IDLER_R, IDLER_WIDTH


@model
def idler():
    disc = bd.Rot(90, 0, 0) * bd.Cylinder(IDLER_R, IDLER_WIDTH)
    hub = bd.Rot(90, 0, 0) * bd.Cylinder(20.0, IDLER_WIDTH + 10.0)
    result = disc + hub
    result.label = "idler_130"
    result.color = "#9ca3af"
    return result


if __name__ == "__main__":
    idler()
