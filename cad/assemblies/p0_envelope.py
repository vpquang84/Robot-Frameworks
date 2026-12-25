"""P0 envelope mock-up for the tracked mower robot (concept only).

Coordinate system: +X forward, +Y left, +Z up. Ground / track contact plane is Z = 0.
All dimensions are millimetres.

This is NOT a detailed part.  It freezes the outer envelope and the
placement of the main modules so that conflicts can be found before P1.
The confirmed user targets are:
  overall length 1 150 mm, overall width 770 mm, mass target 95-105 kg,
  track 180 x 60 x 36 rubber, track unit approx. 920 mm, 2 x 180 mm tracks,
  centre mower cutting swath +/-300 mm, rear-left arm 250 mm.

Known conflicts deliberately shown by this envelope:
  1. 770 mm overall width with two 180 mm tracks leaves only 410 mm
     between the tracks; a 600 mm centre deck intersects both tracks.
  2. 920 mm track unit length cannot contain the 2 160 mm belt loop with a
     9T pitch-diameter 175.4 mm sprocket and a 130 mm idler.  P1 must
     resolve the track geometry.
  3. A 300 mm cutting disc cannot by itself produce a 600 mm centre swath.
Run `cad model interference` on this document to see the reported overlaps.
"""

import build123d as bd
from cad import model


# ---- confirmed / target envelope (mm) ---------------------------------------
OVERALL_LENGTH = model.param("overall_length", 1150.0, min=900.0, max=1400.0, unit="mm")
OVERALL_WIDTH = model.param("overall_width", 770.0, min=700.0, max=1200.0, unit="mm")
OVERALL_HEIGHT = model.param("overall_height", 950.0, min=700.0, max=1300.0, unit="mm")
TRACK_UNIT_LENGTH = model.param("track_unit_length", 920.0, min=700.0, max=1200.0, unit="mm")
TRACK_WIDTH = model.param("track_width", 180.0, min=120.0, max=260.0, unit="mm")
TRACK_HEIGHT = model.param("track_height", 200.0, min=150.0, max=300.0, unit="mm")
CENTRE_MOWER_SWATH = model.param("centre_mower_swath", 600.0, min=300.0, max=800.0, unit="mm")
GROUND_CLEARANCE = model.param("ground_clearance", 200.0, min=130.0, max=300.0, unit="mm")


def _box(x0, x1, y0, y1, z0, z1, label, color):
    shape = bd.Box(x1 - x0, y1 - y0, z1 - z0)
    placed = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * shape
    placed.label = label
    placed.color = color
    return placed


@model
def p0_envelope():
    half_l = OVERALL_LENGTH / 2.0
    half_w = OVERALL_WIDTH / 2.0
    half_tl = TRACK_UNIT_LENGTH / 2.0
    track_y_out = half_w
    track_y_in = half_w - TRACK_WIDTH

    parts = []

    # Tracks: outer edges at +/- half overall width.  The 920 mm envelope
    # is a placeholder belt box, not the real belt path.
    parts.append(_box(-half_tl, half_tl, track_y_in, track_y_out,
                      0.0, TRACK_HEIGHT, "track_left_envelope", "#2f3437"))
    parts.append(_box(-half_tl, half_tl, -track_y_out, -track_y_in,
                      0.0, TRACK_HEIGHT, "track_right_envelope", "#2f3437"))

    # Chassis deck above the tracks.  Bottom at GROUND_CLEARANCE.
    chassis_top = GROUND_CLEARANCE + 60.0
    parts.append(_box(-half_tl, half_tl, -half_w, half_w,
                      GROUND_CLEARANCE, chassis_top, "chassis_deck_envelope", "#6b7280"))

    # Bumpers give the 1 150 mm overall length.
    parts.append(_box(half_tl, half_l, -half_w, half_w,
                      GROUND_CLEARANCE, chassis_top + 40.0, "bumper_front", "#111827"))
    parts.append(_box(-half_l, -half_tl, -half_w, half_w,
                      GROUND_CLEARANCE, chassis_top + 40.0, "bumper_rear", "#111827"))

    # Low central battery module, 8S LFP 100 Ah placeholder.
    parts.append(_box(-250.0, 150.0, -150.0, 150.0,
                      chassis_top, chassis_top + 140.0, "battery_module_8s_100ah", "#1d4ed8"))

    # Control / electronics box above the battery.
    parts.append(_box(-150.0, 150.0, -150.0, 150.0,
                      chassis_top + 140.0, chassis_top + 250.0, "electronics_box_ip67", "#0f766e"))

    # Front sensor mast: LiDAR / RTK / camera.
    mast_x = half_tl - 80.0
    mast_base = chassis_top
    lidar_h = 70.0
    mast_top = OVERALL_HEIGHT - lidar_h
    parts.append(_box(mast_x - 15.0, mast_x + 15.0, -15.0, 15.0,
                      mast_base, mast_top, "sensor_mast", "#374151"))
    parts.append(_box(mast_x - 45.0, mast_x + 45.0, -45.0, 45.0,
                      mast_top, OVERALL_HEIGHT, "lidar_sensor_envelope", "#111827"))

    # Centre mower deck: the confirmed 600 mm swath.  Its envelope is wider
    # than the 410 mm gap between the two 180 mm tracks, so this part is
    # expected to intersect both track envelopes in P0.
    mower_half = CENTRE_MOWER_SWATH / 2.0
    parts.append(_box(-250.0, 250.0, -mower_half, mower_half,
                      60.0, 160.0, "mower_center_deck_600_CONFLICT", "#dc2626"))

    # Rear-left mower arm, shown folded within the transport envelope.
    parts.append(_box(-half_tl, -half_tl + 180.0, 200.0, 300.0,
                      chassis_top, chassis_top + 120.0,
                      "mower_arm_left_folded", "#b45309"))

    return bd.Compound(children=parts, label="p0_robot_envelope")


if __name__ == "__main__":
    p0_envelope()
