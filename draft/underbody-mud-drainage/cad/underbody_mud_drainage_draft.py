"""DRAFT underbody mud drainage U1-U9 for P6 (separate branch, no baseline edits).

Coordinates follow baseline P6: track units centred Y=+/-295 (width 205..385),
center bay Y -205..+205. Some DESIGN.md nominal positions were auto-corrected
inside this draft to avoid track/wrap collisions:
  - U1 outer flaps moved to Y +/-393..396 (8 mm outside track outer Y385).
  - U2 inner flaps moved to Y +/-194..197 (8 mm inside track inner Y205).
  - U3/U4 gutters/outlet moved into centre bay Y +/-168..192 (clear of track).
  - U7/U8 placed downstream of the track POM scraper (X -340..-332), clear of
    sprocket wrap (R99.7) and belt bottom run (Z<=12).
All new geometry is PROVISIONAL_DFM; flow/clearance/wear PENDING_TEST.
"""

import build123d as bd
from bd_materials import metals, plastics
from cad import model


def _finish(s, label, material, color):
    s.label = label
    if material is not None:
        s.material = material
    s.color = color
    return s


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)
    return _finish(s, label, material, color) if label else s


def underbody_parts():
    ss = metals.stainless()
    hdpe = plastics.pe()
    pom = plastics.pom()
    parts = []

    # U1 outer track mud flaps: HDPE 3 mm, Y +/-393..396, X -450..450, Z45..125
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 393.0, sy * 396.0))
        parts.append(_box(-450, 450, y0, y1, 45, 125,
                          f"U1_outer_mudflap_HDPE3_{side}", hdpe, "#0f172a"))

    # U2 inner track mud flaps: HDPE 3 mm, Y +/-194..197, X -350..250, Z70..140
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 194.0, sy * 197.0))
        parts.append(_box(-350, 250, y0, y1, 70, 140,
                          f"U2_inner_mudflap_HDPE3_{side}", hdpe, "#0f172a"))

    # U3 longitudinal open gutters in centre bay: SS304 1.2 mm, width24, Z150..160
    for side, sy in (("left", 1.0), ("right", -1.0)):
        yc = sy * 180.0
        ya, yb = sorted((yc - 12, yc + 12))
        parts.append(_box(-450, 150, ya, yb, 150, 151.2,
                          f"U3_gutter_bottom_SS304_{side}", ss, "#64748b"))
        for edge, ee in (("a", ya), ("b", yb)):
            e0, e1 = (ee, ee + 1.2) if edge == "a" else (ee - 1.2, ee)
            parts.append(_box(-450, 150, e0, e1, 151.2, 160,
                              f"U3_gutter_wall_{side}_{edge}", ss, "#64748b"))

    # U4 rear cross-drain / outlet lip at X=150..190, centre bay Y -192..192, Z138..150
    parts.append(_box(150, 190, -192, 192, 138, 139.2,
                      "U4_crossdrain_bottom_SS304", ss, "#64748b"))
    for edge, ee in (("minus", -192), ("plus", 192)):
        e0, e1 = (ee, ee + 1.2) if edge == "minus" else (ee - 1.2, ee)
        parts.append(_box(150, 190, e0, e1, 139.2, 150,
                          f"U4_outlet_lip_{edge}_SS304", ss, "#64748b"))

    # U5 P3 guard side deflectors: SS304 1.2 mm outside guard edges Y+/-(215..216.2)
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 215.0, sy * 216.2))
        parts.append(_box(-730, -550, y0, y1, 200, 218,
                          f"U5_P3_guard_side_deflector_{side}", ss, "#64748b"))

    # U6 removable P3 idler access covers above guard top Z218..220; X -620..-570
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 80.0, sy * 130.0))
        parts.append(_box(-620, -570, y0, y1, 218, 220,
                          f"U6_P3_idler_access_cover_{side}", ss, "#94a3b8"))

    # U7 downstream scraper debris deflectors (one per track, inside belt width):
    # X -332..-330.8 (1.2 mm vertical, downstream of POM scraper mounts at
    # X -345..-335), global Y +/-225..365, Z15..24.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 225.0, sy * 365.0))
        parts.append(_box(-332, -330.8, y0, y1, 15, 24,
                          f"U7_scraper_downstream_deflector_{side}", ss, "#64748b"))

    # U8 removable POM/PA6 inspection covers on outer frame side, X -340..-332,
    # global Y left 365..368 / right -368..-365, Z14..24.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 365.0, sy * 368.0))
        parts.append(_box(-340, -332, y0, y1, 14, 24,
                          f"U8_scraper_inspection_cover_{side}_POM", pom, "#f59e0b"))

    # U9 small SS304 clip plates on outer flaps (8 pcs, representative fasteners)
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 396.0, sy * 398.0))
        for i, xc in enumerate((-350.0, -150.0, 50.0, 250.0), start=1):
            parts.append(_box(xc - 20, xc + 20, y0, y1, 105, 112,
                              f"U9_outer_flap_clip_{side}_{i}_SS304", ss, "#94a3b8"))
    return parts


@model
def underbody_mud_drainage_draft():
    return bd.Compound(children=underbody_parts(), label="underbody_mud_drainage_draft")


def _full_robot_sensor_shape():
    from sensor_estop_draft import p6_robot_with_battery_tray_and_sensor_draft
    return p6_robot_with_battery_tray_and_sensor_draft().shape


@model
def p6_robot_full_3drafts():
    robot = _full_robot_sensor_shape()
    robot.label = "p6_robot_with_battery_tray_and_sensor_draft_reference"
    return bd.Compound(children=[robot] + underbody_parts(), label="p6_robot_full_3drafts")


@model
def p6_docked_full_3drafts():
    from p6_robot import _dock_parts
    robot = p6_robot_full_3drafts().shape
    robot.label = "p6_robot_full_3drafts"
    dock = bd.Compound(children=_dock_parts(), label="p6_dock_baseline")
    return bd.Compound(children=[robot, dock], label="p6_docked_full_3drafts")


if __name__ == "__main__":
    underbody_mud_drainage_draft()
    p6_robot_full_3drafts()
    p6_docked_full_3drafts()
