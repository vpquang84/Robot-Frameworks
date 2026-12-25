"""P2 battery module envelope: 8S LFP 100 Ah, 400 x 300 x 140 mm."""

import build123d as bd
from cad import model


@model
def battery_module():
    box = bd.Box(400.0, 300.0, 140.0)
    box.label = "battery_module_8s_100ah"
    box.color = "#1d4ed8"
    return box


if __name__ == "__main__":
    battery_module()
