"""P3 2D DXF models: laser-cut flat patterns and a mount/pin section drawing.

Flat parts are single CUT profiles at 1:1 mm.  The section drawing is a
reference drawing (REF/CENTER/NOTE layers, not a cut file) at 2:1.
"""

import build123d as bd
from cad import model


def _rect(x0, x1, y0, y1):
    return bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0) * bd.Rectangle(
        x1 - x0, y1 - y0
    )


@model
def p3_deck_top_plate_dxf():
    """600 x 300 top plate, two spindle bores and two front-corner notches."""
    plate = _rect(-150, 150, -300, 300)
    for y in (-140, 140):
        plate = plate - bd.Pos(0, y) * bd.Circle(16.0)
    for y0, y1 in ((250, 300), (-300, -250)):
        plate = plate - _rect(130, 150, y0, y1)
    return plate


@model
def p3_adapter_plate_dxf():
    """70 x 100 x 6 adapter plate, two pin holes dia 12."""
    plate = _rect(-35, 35, -50, 50)
    for y in (-30, 30):
        plate = plate - bd.Pos(0, y) * bd.Circle(6.0)
    return plate


@model
def p3_deck_pivot_bracket_dxf():
    """80 x 120 x 6 deck pivot bracket, two pin holes dia 12."""
    plate = _rect(-40, 40, -60, 60)
    for y in (-30, 30):
        plate = plate - bd.Pos(0, y) * bd.Circle(6.0)
    return plate


@model
def p3_deck_side_skirt_dxf():
    """280 x 94 x 3 side skirt blank (after the front-corner cutout)."""
    return _rect(-140, 140, -47, 47)


@model
def p3_mount_pin_section_dxf():
    """2:1 reference section through the left adapter/link/pivot pin stack."""
    s = 2.0
    ref = []
    center = []
    note = []

    # Adapter plate (Y 0..6), shown over the full plate height (-50..50).
    ref.append(_rect(0, 6 * s, -50 * s, 50 * s))
    # Link plates around the two pivots (y = +/-30), link 10 mm thick (Y 10..20).
    for yc in (-30.0, 30.0):
        ref.append(_rect(10 * s, 20 * s, (yc - 10) * s, (yc + 10) * s))
        # pin shaft dia 11.2 and head dia 18
        ref.append(_rect(0, 30 * s, (yc - 5.6) * s, (yc + 5.6) * s))
        ref.append(_rect(30 * s, 36 * s, (yc - 9.0) * s, (yc + 9.0) * s))
        # pin centerline
        line = bd.Line((-6, yc * s), (42 * s, yc * s))
        line.label = "CENTER"
        center.append(line)

    # A few labels (NOTE layer) placed to the right of the section.
    labels = [
        (78, 92, "P3 MOUNT / PIVOT PIN SECTION"),
        (78, 74, "SCALE 2:1  -  NOT A CUT FILE"),
        (78, 46, "ADAPTER 6 mm"),
        (78, 30, "LINK 10 mm"),
        (78, 14, "PIN DIA 11.2, HEAD DIA 18"),
        (78, -6, "LINK Y 10..20; ADAPTER Y 0..6"),
        (78, -22, "UPPER + LOWER PIVOTS AT +/-30 mm"),
        (78, -38, "TOWER FLOAT SLOT: 60 x 14 mm"),
    ]
    for x, y, text in labels:
        label = bd.Pos(x, y) * bd.Text(text, font_size=5.5)
        label.label = "NOTE"
        note.append(label)

    # Give every top-level child its own layer name: the DXF exporter reads
    # the layer from the child label, and nested unlabelled children become
    # cut layers (which would reject the open CENTER lines).
    for shape in ref:
        shape.label = "REF"
    for shape in note:
        shape.label = "NOTE"
    return bd.Compound(children=ref + center + note, label="p3_mount_pin_section")


if __name__ == "__main__":
    p3_deck_top_plate_dxf()
    p3_adapter_plate_dxf()
    p3_deck_pivot_bracket_dxf()
    p3_deck_side_skirt_dxf()
    p3_mount_pin_section_dxf()
