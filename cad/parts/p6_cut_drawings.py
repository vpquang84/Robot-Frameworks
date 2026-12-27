"""Flat cutting profiles for P3 light deck, track_unit_light frame plate and P4 light.

All drawings are 1:1 mm, 2D on z=0, one closed CUT profile per part (holes are cut-outs).
Use: cad run cad/parts/p6_cut_drawings.py; cad model export <id> DXF/<name>.dxf
"""

import math
import build123d as bd
from cad import model


@model
def p3_deck_top_2p5mm_dxf():
    # Local origin at deck centre; deck X -840..-540 -> width 600, Y -300..300.
    s = bd.Rectangle(600, 600)
    for y in (140.0, -140.0):
        s -= bd.Pos(0, y) * bd.Circle(20.0)
    return s


@model
def track_frame_plate_2mm_dxf():
    # Local origin at plate centre X=-15, Z=77; width 890, height 106.
    s = bd.Rectangle(890, 106)
    # sprocket clearance R100.7 at X=-420, Z=99.7 -> local (-405, 22.7)
    s -= bd.Pos(-405.0, 22.7) * bd.Circle(100.7)
    # idler clearance R78 at X=420, Z=77 -> local (435, 0)
    s -= bd.Pos(435.0, 0.0) * bd.Circle(78.0)
    # two lightening windows X -340..-115 and 115..340, Z 56..108
    s -= bd.Pos(-212.5, 5.0) * bd.Rectangle(225.0, 52.0)
    s -= bd.Pos(242.5, 5.0) * bd.Rectangle(225.0, 52.0)
    return s


@model
def p4_guard_top_2mm_dxf():
    # annulus R158 / R45, local origin at P4 head centre
    # Build the annulus as one face with an outer wire and an inner wire (a
    # single closed profile plus one hole), rather than two loose circles.
    # 360/180-sided closed polylines avoid the CAD exporter's tiny seam gap on
    # the R158 circle (chord error ~0.006 mm); shop may replace with true R158/R45
    # circles in its CAM if preferred.
    return bd.RegularPolygon(158.0, 360) - bd.RegularPolygon(45.0, 180)


@model
def p4_guard_ring_blank_1p5mm_dxf():
    # rolled strip blank: mean circumference at R157.25, height 70 mm (Z 40..110)
    length = 2.0 * math.pi * 157.25
    return bd.Rectangle(length, 70.0)


@model
def p4_head_carrier_4mm_dxf():
    # local origin at P4 head centre; carrier rectangle X -50..130, Y -60..60
    s = bd.Pos(40.0, 0.0) * bd.Rectangle(180.0, 120.0)
    s -= bd.Circle(12.0)                 # spindle hole R12 at head centre
    s -= bd.Pos(80.0, 0.0) * bd.Circle(7.0)  # motor hole R7
    return s


if __name__ == "__main__":
    p3_deck_top_2p5mm_dxf()
    track_frame_plate_2mm_dxf()
    p4_guard_top_2mm_dxf()
    p4_guard_ring_blank_1p5mm_dxf()
    p4_head_carrier_4mm_dxf()
