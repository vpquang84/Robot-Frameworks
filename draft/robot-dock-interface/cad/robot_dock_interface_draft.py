"""DRAFT robot-side cone receiver funnels for P6 compact post dock.

Two SS304 flared receiver funnels are mounted on the front crossmember face
X=500 and reach X=542.0, stopping 3.0 mm before the dock contact housings at
X=545 (retreated 2.5 mm per DFM review to avoid pitch/roll contact).
They surround the dock cone pins at Y=+/-75, Z=225 (tip X531 R4,
base X567 R10) with a wide mouth (inner ~71 x 43.5 mm, outer 75 x 47 mm) for
approach tolerance +/-30 mm Y and +/-15 mm Z, tapering to a 12 x 12 mm throat
at the robot front X=531. Pogo contacts remain at Z265 on pads Z250..280.
All new geometry PROVISIONAL_DFM; capture/wear/load PENDING_TEST.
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


def _cyl_x(r, x0, x1, y, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, y, z) * (bd.Rot(0, 90, 0) * bd.Cylinder(r, x1 - x0))
    return _finish(s, label, material, color) if label else s


def _rect_yz(x, yc, zc, width_y, height_z):
    return bd.Pos(x, yc, zc) * (bd.Plane.YZ * bd.Rectangle(width_y, height_z))


def _receiver(sy, side):
    ss = metals.stainless()
    yc = sy * 75.0
    zc = 225.0
    # outer flared frustum X531 (15x15) -> X542.0 (75x47); mouth retreated
    # 2.5 mm from the earlier X544.5 to give 3.0 mm clearance to dock housing.
    outer = bd.loft([
        _rect_yz(531.0, yc, zc, 15.0, 15.0),
        _rect_yz(542.0, yc, zc, 75.0, 47.0),
    ], ruled=True)
    # inner cavity, slightly beyond both ends so the funnel is open:
    # X531 throat 12x12 -> X542.2 cavity end 72x44 (1.5 mm wall)
    inner = bd.loft([
        _rect_yz(530.0, yc, zc, 12.0, 12.0),
        _rect_yz(542.2, yc, zc, 72.0, 44.0),
    ], ruled=True)
    shape = outer - inner
    # vertical mounting flange to robot front crossmember face X=500
    shape = shape + _box(500, 506, *sorted((yc - 18, yc + 18)), 207, 235)
    # horizontal support arm from flange to funnel bottom at X531
    shape = shape + _box(505, 531, *sorted((yc - 18, yc + 18)), 211.5, 218)
    # 2 x M6 clearance holes through mounting flange (to crossmember face)
    for dy in (-10.0, 10.0):
        shape = shape - _cyl_x(3.2, 499, 507, yc + dy, 222.0)
    return _finish(shape, f"receiver_funnel_{side}_SS304_D72x44", ss, "#0ea5e9")


def receiver_parts():
    ss = metals.stainless()
    parts = [_receiver(1.0, "left"), _receiver(-1.0, "right")]
    # SS304 2 mm backing plates inside the front RHS crossmember, behind its
    # 1.5 mm front wall (X500); 2 x M6 clearance holes per plate align with
    # the receiver flange holes at Y=yc+/-10, Z222.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        yc = sy * 75.0
        y0, y1 = sorted((yc - 18.0, yc + 18.0))
        plate = _box(496.5, 498.5, y0, y1, 207, 235)
        for dy in (-10.0, 10.0):
            plate = plate - _cyl_x(3.2, 495, 500, yc + dy, 222.0)
        parts.append(_finish(plate, f"receiver_backing_plate_{side}_SS304_2mm", ss, "#94a3b8"))
    return parts


@model
def robot_dock_interface_draft():
    return bd.Compound(children=receiver_parts(), label="robot_dock_interface_draft")


def _robot():
    from underbody_mud_drainage_draft import p6_robot_full_3drafts
    r = p6_robot_full_3drafts().shape
    r.label = "p6_robot_full_3drafts_reference"
    return r


@model
def p6_robot_full_3drafts_with_robot_dock_interface_draft():
    return bd.Compound(children=[_robot()] + receiver_parts(),
                       label="p6_robot_full_3drafts_with_robot_dock_interface_draft")


@model
def p6_robot_full_3drafts_with_carrier_and_receiver_draft():
    from track_chassis_interface_draft import carrier_parts
    return bd.Compound(children=[_robot()] + carrier_parts() + receiver_parts(),
                       label="p6_robot_full_3drafts_with_carrier_and_receiver_draft")


@model
def p6_docked_post_dock_with_robot_dock_interface_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    return bd.Compound(children=[_robot()] + compact_post_dock_parts() + receiver_parts(),
                       label="p6_docked_post_dock_with_robot_dock_interface_draft")


@model
def p6_docked_post_dock_with_post_mount_and_receiver_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    from track_chassis_interface_draft import post_mount_parts
    return bd.Compound(children=[_robot()] + compact_post_dock_parts() + post_mount_parts() + receiver_parts(),
                       label="p6_docked_post_dock_with_post_mount_and_receiver_draft")


@model
def p6_docked_post_dock_with_wall_mount_and_receiver_draft():
    from compact_post_dock_draft import compact_post_dock_parts
    from track_chassis_interface_draft import wall_mount_parts
    return bd.Compound(children=[_robot()] + compact_post_dock_parts() + wall_mount_parts() + receiver_parts(),
                       label="p6_docked_post_dock_with_wall_mount_and_receiver_draft")


if __name__ == "__main__":
    robot_dock_interface_draft()
    p6_robot_full_3drafts_with_robot_dock_interface_draft()
    p6_robot_full_3drafts_with_carrier_and_receiver_draft()
    p6_docked_post_dock_with_robot_dock_interface_draft()
    p6_docked_post_dock_with_post_mount_and_receiver_draft()
    p6_docked_post_dock_with_wall_mount_and_receiver_draft()
