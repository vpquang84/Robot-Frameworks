"""P1 + P2 assembly: two track units, chassis frame, battery module,
rear-mounted mower deck placeholder and sensor mast.

Run from repo root:
  $env:PYTHONPATH = \"$PWD\\cad\\parts\"; cad run cad/assemblies/p1p2_robot.py
"""

import build123d as bd
from cad import model

from params import TRACK_CENTRE_Y
from track_unit import track_unit
from chassis_frame import chassis_frame
from battery_module import battery_module
from rear_mower_deck_placeholder import rear_mower_deck_placeholder
from sensor_mast import sensor_mast


@model
def p1p2_robot():
    children = []

    left = bd.Pos(0, TRACK_CENTRE_Y, 0) * track_unit().shape
    left.label = "track_left"
    right = bd.Pos(0, -TRACK_CENTRE_Y, 0) * track_unit().shape
    right.label = "track_right"
    children.extend([left, right])

    chassis = chassis_frame().shape
    chassis.label = "chassis_frame"
    children.append(chassis)

    battery = bd.Pos(-50.0, 0, 320.0) * battery_module().shape
    battery.label = "battery_module_8s_100ah"
    children.append(battery)

    deck = bd.Pos(-690.0, 0, 110.0) * rear_mower_deck_placeholder().shape
    deck.label = "mower_rear_deck_600_placeholder"
    children.append(deck)

    sensors = sensor_mast().shape
    sensors.label = "sensor_mast"
    children.append(sensors)

    return bd.Compound(children=children, label="p1p2_robot")


if __name__ == "__main__":
    p1p2_robot()
