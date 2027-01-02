"""GĐ5 mechanical retention hardware for the narrow-frame draft (G5-1).

Adds physically modelled A2-70 stainless screw heads and washers on surfaces
that are reachable in the current G3/G4 CAD.  Only the external head and
washer envelopes are modelled: the threaded shank, tapped hole / insert and
nut would pass through existing G3/baseline solids or empty hole positions
that are not represented in the baseline CAD.  They therefore remain in the
fastener/retention reservation (no invented holes, no baseline edits, no
overlap with existing parts).

Groups:
  * G3 lid: 6 x M4 washer + socket head above the lid at the six standoffs.
  * Camera front bracket: 4 x M4 washer + socket head on the bracket face
    outside the camera-body outline.
  * Camera pad mast foot: 4 x M4 washer + socket head on top of the mast foot.
  * Camera depth pad: 2 x M4 washer + socket head on the pad top.
  * E-stop bases: 4 x M3 washer + socket head in the free strip beside the
    mushroom (2 per base, left/right).
  * LIFT pads A1-A4: 16 x M5 washer + socket head on the four pad tops,
    outside each eye footprint.
  * G3 box mount pads: 3 x M5 washer + socket head on the inner floor directly
    above the accessible pads rail_2, rail_3 and crossmember_2.  rail_1 and
    crossmember_1 are obstructed by existing internal reference volumes and
    are left as open items (no geometry moved or deleted).

All labels are prefixed g5_ and every part is a separate weighed leaf.  No
existing part in cad/, G3 or G4 is edited or removed.
"""

import build123d as bd
from bd_materials import metals


def _a2():
    # A2-70 stainless steel, density 7930 kg/m3 (same family as G304 baseline).
    return metals.custom_metal(
        "A2_70_Stainless_Steel",
        7930.0,
        family="stainless",
    )


def _finish(s, label, material, color):
    s.label = label
    s.material = material
    s.color = color
    return s


def _washer_z(x, y, z0, r_out, r_in, h):
    w = bd.Cylinder(r_out, h) - bd.Cylinder(r_in, h)
    return bd.Pos(x, y, z0 + h / 2.0) * w


def _head_z(x, y, z0, r, h):
    return bd.Pos(x, y, z0 + h / 2.0) * bd.Cylinder(r, h)


def _washer_x(x0, y, z, r_out, r_in, h):
    w = bd.Cylinder(r_out, h) - bd.Cylinder(r_in, h)
    return bd.Pos(x0 + h / 2.0, y, z) * (bd.Rot(0, 90, 0) * w)


def _head_x(x0, y, z, r, h):
    return bd.Pos(x0 + h / 2.0, y, z) * (bd.Rot(0, 90, 0) * bd.Cylinder(r, h))


def g5_mechanical_parts():
    a2 = _a2()
    parts = []
    cw = "#cbd5e1"   # washer
    ch = "#e2e8f0"   # screw head

    # ---- G3 lid: 6 x M4 at the six standoffs (X positions, Y=70) ------------
    # Washer OD9 x 0.8 on lid top Z413; socket head D7 x 3.5 above it.
    for i, sx in enumerate((-180.0, -70.0, 40.0, 150.0, 260.0, 350.0), start=1):
        parts.append(_finish(_washer_z(sx, 70.0, 413.0, 4.5, 2.2, 0.8),
                             f"g5_lid_washer_{i}_M4_A2", a2, cw))
        parts.append(_finish(_head_z(sx, 70.0, 413.8, 3.5, 3.5),
                             f"g5_lid_screw_{i}_M4x16_A2", a2, ch))

    # ---- Camera front bracket: 4 x M4 on the X+ face (X=405) ---------------
    # Corners outside the camera-body outline (body Z310..350, Y-55..15).
    cam_pts = [(-52.0, 305.0), (12.0, 305.0), (-52.0, 355.0), (12.0, 355.0)]
    for i, (cy, cz) in enumerate(cam_pts, start=1):
        parts.append(_finish(_washer_x(405.0, cy, cz, 4.5, 2.2, 0.8),
                             f"g5_cam_bracket_washer_{i}_M4_A2", a2, cw))
        parts.append(_finish(_head_x(405.8, cy, cz, 3.5, 3.5),
                             f"g5_cam_bracket_screw_{i}_M4x12_A2", a2, ch))

    # ---- Camera pad mast foot: 4 x M4 on foot top Z416 ----------------------
    mast_pts = [(350.0, 12.0), (350.0, -12.0), (368.0, 12.0), (368.0, -12.0)]
    for i, (mx, my) in enumerate(mast_pts, start=1):
        parts.append(_finish(_washer_z(mx, my, 416.0, 4.5, 2.2, 0.8),
                             f"g5_mast_foot_washer_{i}_M4_A2", a2, cw))
        parts.append(_finish(_head_z(mx, my, 416.8, 3.5, 3.5),
                             f"g5_mast_foot_screw_{i}_M4x12_A2", a2, ch))

    # ---- Camera depth pad: 2 x M4 on pad top Z603 ---------------------------
    for i, py in enumerate((-19.0, 19.0), start=1):
        parts.append(_finish(_washer_z(514.0, py, 603.0, 4.5, 2.2, 0.8),
                             f"g5_cam_pad_washer_{i}_M4_A2", a2, cw))
        parts.append(_finish(_head_z(514.0, py, 603.8, 3.5, 3.5),
                             f"g5_cam_pad_screw_{i}_M4x12_A2", a2, ch))

    # ---- E-stop bases: 4 x M3, two per base in the free strip X463..470 ----
    # Reduced-OD washer D6 x 0.5 and socket head D5.5 x 3 fit the 7 mm strip
    # between the Uguard_rear wall and the mushroom envelope.
    estop_pts = [(1, 352.0), (2, 368.0), (3, -352.0), (4, -368.0)]
    for i, ey in estop_pts:
        parts.append(_finish(_washer_z(466.5, ey, 243.0, 3.0, 1.7, 0.5),
                             f"g5_estop_washer_{i}_M3_A2", a2, cw))
        parts.append(_finish(_head_z(466.5, ey, 243.5, 2.75, 3.0),
                             f"g5_estop_screw_{i}_M3x10_A2", a2, ch))

    # ---- LIFT pads A1-A4: 4 x M5 per pad on pad top Z243 --------------------
    # Pad centres (+-430, +-360); eye footprint X+-14 / Y+-4 around centre.
    # Screws at dx=+-14, dy=+-12 sit outside the eye and inside the 40x40 pad.
    pads = [("A1", 430.0, 360.0), ("A2", 430.0, -360.0),
            ("A3", -430.0, 360.0), ("A4", -430.0, -360.0)]
    for pid, cx, cy in pads:
        k = 0
        for dx in (-14.0, 14.0):
            for dy in (-12.0, 12.0):
                k += 1
                px, py = cx + dx, cy + dy
                parts.append(_finish(_washer_z(px, py, 243.0, 5.0, 2.75, 0.8),
                                     f"g5_lift_{pid}_washer_{k}_M5_A2", a2, cw))
                parts.append(_finish(_head_z(px, py, 243.8, 4.25, 3.5),
                                     f"g5_lift_{pid}_screw_{k}_M5x20_A2", a2, ch))

    # ---- G3 box mount pads: 3 x M5 heads on the inner floor Z235 ------------
    # Aligned over the accessible pads; the other two pads are obstructed by
    # existing internal reference volumes (documented open items).
    anchors = [
        ("rail_2", 90.0, -225.0),
        ("rail_3", 375.0, -225.0),
        ("crossmember_2", 160.0, -135.0),
    ]
    for name, ax, ay in anchors:
        parts.append(_finish(_washer_z(ax, ay, 235.0, 5.0, 2.75, 0.8),
                             f"g5_box_anchor_washer_{name}_M5_A2", a2, cw))
        parts.append(_finish(_head_z(ax, ay, 235.8, 4.25, 3.5),
                             f"g5_box_anchor_screw_{name}_M5x20_A2", a2, ch))

    return parts
