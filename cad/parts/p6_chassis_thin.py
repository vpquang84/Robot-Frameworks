"""P6 chassis + right-side cradles, thin-walled/ribbed steel (Priority 1).

Steel SS400/304, no aluminium. Replaces the solid envelope p6_chassis_frame.
- side rails: RHS 55 x 40 x 1.5 mm, X -500..+500, Z 200..240
- front/rear crossmembers: RHS 30 x 40 x 1.5 mm (mid crossmember omitted)
- P3 mower mount arms/drops: 4 mm steel plates (kept from P2 logic)
- battery cradle: 2 mm plate + 2 longitudinal + 2 cross ribs (ribs down to Z=175)
- control-box cradle: 2 mm plate + 2 longitudinal + 1 cross rib (Z=175..200)
Lowest chassis point = Z=175 mm; still >=130 mm ground clearance.
Cradle tops are Z=202 mm; P6 battery/control box bottoms are set to Z=202 mm.
"""

import build123d as bd
from bd_materials import metals
from cad import model


def _box(x0, x1, y0, y1, z0, z1, label, material=None, color="#6b7280"):
    p = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )
    p.label = label
    p.color = color
    if material is not None:
        p.material = material
    return p


def _rhs(x0, x1, y0, y1, z0, z1, wall, label, material, color="#4b5563"):
    outer = _box(x0, x1, y0, y1, z0, z1, label, material, color)
    inner = _box(x0 + wall, x1 - wall, y0 + wall, y1 - wall, z0 + wall, z1 - wall,
                 label + "_void", None)
    # open ends along X: inner box extends through the X end faces
    inner = _box(x0 - 1, x1 + 1, y0 + wall, y1 - wall, z0 + wall, z1 - wall,
                 label + "_void", None)
    return outer - inner


def _parts():
    steel = metals.mild_steel()
    parts = []
    # Side rails: hollow RHS, 1.5 mm wall, full length
    parts.append(_rhs(-500, 500, 330, 385, 200, 240, 1.5, "side_rail_left_rhs", steel))
    parts.append(_rhs(-500, 500, -385, -330, 200, 240, 1.5, "side_rail_right_rhs", steel))
    # Front/rear crossmembers: hollow RHS, 1.5 mm wall; mid crossmember omitted
    parts.append(_rhs(-500, -470, -330, 330, 200, 240, 1.5, "crossmember_rear_rhs", steel))
    parts.append(_rhs(470, 500, -330, 330, 200, 240, 1.5, "crossmember_front_rhs", steel))
    # P3 mount arms/drops (4 mm plates represented as thin boxes)
    for sign, side in ((1.0, "left"), (-1.0, "right")):
        y0, y1 = sorted((sign * 250.0, sign * 300.0))
        # hollow 4 mm-wall mounts, open at Y ends
        arm = _box(-540, -500, y0, y1, 200, 240, f"mower_mount_arm_{side}", steel)
        arm_void = _box(-536, -504, y0 - 1, y1 + 1, 204, 236, "arm_void", None)
        parts.append(arm - arm_void)
        drop = _box(-560, -540, y0, y1, 160, 240, f"mower_mount_drop_{side}", steel)
        drop_void = _box(-556, -544, y0 - 1, y1 + 1, 164, 236, "drop_void", None)
        parts.append(drop - drop_void)
    # Battery side cradle: 2 mm plate Z200..202 + 6 transverse cantilever ribs
    # running from the right side rail (Y=-330) to the inboard edge (Y=-80).
    # Ribs Z202..232, 5 mm thick; battery bottom is Z=232.
    parts.append(_box(-115, 425, -330, -80, 200, 202,
                      "battery_cradle_plate_2mm", steel, "#6b7280"))
    for i, xc in enumerate((-80, 20, 120, 220, 320, 410), start=1):
        # local 3 mm weld pad at the 1.5 mm side-rail wall (mandatory production detail)
        parts.append(_box(xc - 6.0, xc + 6.0, -330, -327, 202, 232,
                          f"battery_rib_weld_pad_{i}__WELD_FAT80_fillet3mm", steel, "#374151"))
        parts.append(_box(xc - 2.5, xc + 2.5, -327, -80, 202, 232,
                          f"battery_cradle_rib_{i}", steel, "#4b5563"))
        # root doubler plates each side of the rib at the side-rail junction
        for k, (dx0, dx1) in enumerate(((2.5, 6.0), (-6.0, -2.5)), start=1):
            parts.append(_box(xc + dx0, xc + dx1, -327, -315, 202, 232,
                              f"battery_rib_root_doubler_{i}_{k}", steel, "#374151"))
    # Control-box side cradle: 2 mm plate Z200..202 + 4 transverse cantilever ribs
    parts.append(_box(-460, -180, -330, -80, 200, 202,
                      "control_box_cradle_plate_2mm", steel, "#6b7280"))
    for i, xc in enumerate((-445, -355, -265, -190), start=1):
        parts.append(_box(xc - 6.0, xc + 6.0, -330, -327, 202, 232,
                          f"control_rib_weld_pad_{i}__WELD_FAT80_fillet3mm", steel, "#374151"))
        parts.append(_box(xc - 2.5, xc + 2.5, -327, -80, 202, 232,
                          f"control_box_cradle_rib_{i}", steel, "#4b5563"))
        for k, (dx0, dx1) in enumerate(((2.5, 6.0), (-6.0, -2.5)), start=1):
            parts.append(_box(xc + dx0, xc + dx1, -327, -315, 202, 232,
                              f"control_rib_root_doubler_{i}_{k}", steel, "#374151"))
    return parts


@model
def p6_chassis_thin():
    return bd.Compound(children=_parts(), label="p6_chassis_thin")


@model
def p6_chassis_thin_fused():
    parts = _parts()
    solid = parts[0]
    for p in parts[1:]:
        solid = solid + p
    solid.label = "p6_chassis_thin_fused"
    solid.material = metals.mild_steel()
    return solid


if __name__ == "__main__":
    p6_chassis_thin()
    p6_chassis_thin_fused()
