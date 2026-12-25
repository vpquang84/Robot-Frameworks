"""Drive sprocket pitch disc, 9T / pitch 60 (teeth to be detailed in P1)."""

import build123d as bd
from cad import model

from params import SPROCKET_PITCH_R, SPROCKET_WIDTH


@model
def sprocket():
    # 0.3 mm clearance to the belt inner surface (the pitch circle is 87.7;
    # teeth are added in P1 detail and engage the track drive lugs).
    disc = bd.Rot(90, 0, 0) * bd.Cylinder(SPROCKET_PITCH_R - 0.3, SPROCKET_WIDTH)
    hub = bd.Rot(90, 0, 0) * bd.Cylinder(25.0, SPROCKET_WIDTH + 20.0)
    result = disc + hub
    result.label = "sprocket_9T_pitch_disc"
    result.color = "#9ca3af"
    return result


if __name__ == "__main__":
    sprocket()
