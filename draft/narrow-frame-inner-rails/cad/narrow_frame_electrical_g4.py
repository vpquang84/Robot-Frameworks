"""GĐ4 electrical reference integration for the narrow-frame draft.

D1-D6 approved scope (2027-01-02):
- D1: the four old M12 bulkheads and the two old weighed harnesses are not
  assembled in narrow_frame_draft.py. This module supplies g4_route_* reference
  centerlines starting at G3 box connectors. Baseline/draft source modules are
  not edited or deleted.
- D2: reserve envelope for a fourth ESC inside G3 (material=None).
- D4: reference connector/gland envelopes at the two X+ ports and bottom inlet
  (outer + inner volumes, no shell/lid/shield cut in G4).
- D5: two charging pads at X 530..531 and a fused charging reference route to a
  dedicated charge_in reference envelope at X+.
- D6: no LiDAR/RTK/camera-pad hardware is added; existing IMU/RTK connectors,
  E-stop blocks, LIFT eyes/pads, camera and all G3 protection parts remain.

Every part in this module is an unweighed REFERENCE_ENVELOPE / centerline
(`material=None`), labelled `g4_*`. No wire gauge, current rating, vendor,
pinout or IP claim is made. Routes are orthogonal axis-aligned centerlines for
CAD clearance only; real bend radius/service loop are PENDING_TEST.
"""

import build123d as bd


def _finish(s, label, color):
    s.label = label
    s.color = color
    return s


def _box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )


def _cyl_x(r, x0, x1, y, z):
    return bd.Pos((x0 + x1) / 2.0, y, z) * (
        bd.Rot(0, 90, 0) * bd.Cylinder(r, x1 - x0)
    )


def _cyl_y(r, y0, y1, x, z):
    return bd.Pos(x, (y0 + y1) / 2.0, z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0)
    )


def _cyl_z(r, z0, z1, x, y):
    return bd.Pos(x, y, (z0 + z1) / 2.0) * bd.Cylinder(r, z1 - z0)


def _fuse_all(shapes):
    out = shapes[0]
    for s in shapes[1:]:
        out = out + s
    return out


def _path(points, radius):
    """Fuse an orthogonal chain of cylinder centerline segments."""
    shapes = []
    for (x0, y0, z0), (x1, y1, z1) in zip(points, points[1:]):
        if abs(x1 - x0) > 1e-6 and abs(y1 - y0) < 1e-6 and abs(z1 - z0) < 1e-6:
            shapes.append(_cyl_x(radius, min(x0, x1), max(x0, x1), y0, z0))
        elif abs(y1 - y0) > 1e-6 and abs(x1 - x0) < 1e-6 and abs(z1 - z0) < 1e-6:
            shapes.append(_cyl_y(radius, min(y0, y1), max(y0, y1), x0, z0))
        elif abs(z1 - z0) > 1e-6 and abs(x1 - x0) < 1e-6 and abs(y1 - y0) < 1e-6:
            shapes.append(_cyl_z(radius, min(z0, z1), max(z0, z1), x0, y0))
        else:
            raise ValueError(f"non-orthogonal route segment: {(x0,y0,z0)} -> {(x1,y1,z1)}")
    return _fuse_all(shapes)


def g4_electrical_parts():
    parts = []
    none = None

    # ---- D4: connectors/glands on G3 outer X+ face and bottom inlet -------
    # X+ face wall is X398..400. Envelopes start at X400 and end at X414;
    # existing inner g3_connector_* placeholders (X370..398) are kept as-is.
    parts.append(_finish(_box(400, 414, 10, 50, 250, 280),
                         "g4_conn_box_power_out", "#b45309"))
    parts.append(_finish(_box(400, 414, 60, 90, 250, 280),
                         "g4_conn_box_signal_out", "#b45309"))
    # D5 requires a charging route back to the box. A dedicated charge_in
    # reference envelope is placed on the free X+ face below the camera
    # bracket; it does not overlap the signal/power ports.
    parts.append(_finish(_box(400, 414, -120, -80, 250, 280),
                         "g4_conn_box_charge_in", "#b45309"))
    # Bottom inlet: outer volume touches shell bottom at Z233; inner volume
    # starts at Z235 below the shell top face. No shell opening is modeled.
    parts.append(_finish(_box(60, 110, -20, 20, 226, 233),
                         "g4_conn_box_power_in_bottom_outer", "#b45309"))
    parts.append(_finish(_box(60, 110, -20, 20, 235, 250),
                         "g4_conn_box_power_in_bottom_inner", "#b45309"))

    # ---- D2: fourth ESC reserve envelope above ESC1 inside G3 --------------
    parts.append(_finish(_box(-188, -88, -360, -240, 300, 350),
                         "g4_conn_esc4_reserve", "#334155"))

    # ---- D5: restored charging pads (reference only) ------------------------
    parts.append(_finish(_box(530, 531, 50, 110, 250, 280),
                         "g4_charging_pad_robot_left", "#f59e0b"))
    parts.append(_finish(_box(530, 531, -110, -50, 250, 280),
                         "g4_charging_pad_robot_right", "#f59e0b"))

    # ---- D2/D4: reference motor-side connector envelopes ---------------------
    # Locations are DESIGN_ASSUMPTION until motor/connector vendors confirm.
    parts.append(_finish(_box(-560, -548, 180, 200, 256, 276),
                         "g4_conn_motor_flail_ref", "#7c3aed"))
    # Sits on the P4 arm envelope top (Z378); reference connector only.
    parts.append(_finish(_box(-700, -660, 500, 540, 378, 398),
                         "g4_conn_motor_p4_ref", "#7c3aed"))
    # Track motor CAD is RESERVATION_ONLY. These reference connector volumes
    # sit just above the track box top (Z199.4) near the sprocket X=-420.
    parts.append(_finish(_box(-430, -410, 270, 290, 200, 219),
                         "g4_conn_motor_track_left_ref", "#7c3aed"))
    parts.append(_finish(_box(-430, -410, -290, -270, 200, 219),
                         "g4_conn_motor_track_right_ref", "#7c3aed"))

    # ---- D3: pack terminal block -> bottom inlet power reference ------------
    parts.append(_finish(
        _path([(85, 0, 190), (85, 0, 226)], 4.0),
        "g4_route_pack_main_terminal_to_g3", "#111827"))

    # ---- D3: BMS sense connector -> bottom inlet sense reference ------------
    parts.append(_finish(
        _path([(10, 15, 190), (10, 15, 215), (100, 15, 215), (100, 15, 226)], 2.5),
        "g4_route_pack_sense_to_g3", "#0f766e"))

    # ---- D3: four NTCs -> pack BMS sense connector reference -----------------
    # Two branches join from the rear (negative Y) at Z180; two from the front
    # (positive X) at Z180. Endpoints touch BMS connector faces only.
    ntc_rear = [
        [( -300, 0, 176), (-300, 0, 180), (-300, -34, 180)],
        [(-130, 0, 176), (-130, 0, 180), (-130, -34, 180)],
        [(-300, -34, 180), (10, -34, 180), (10, -30, 180)],
    ]
    ntc_front = [
        [(120, 0, 176), (120, 0, 180), (120, 40, 180), (56, 40, 180),
         (56, 15, 180), (50, 15, 180)],
        [(300, 0, 176), (300, 0, 180), (300, 40, 180), (56, 40, 180)],
    ]
    ntc_parts = [_path(p, 1.5) for p in ntc_rear + ntc_front]
    parts.append(_finish(_fuse_all(ntc_parts),
                         "g4_route_pack_ntc_sense_bus", "#0f766e"))

    # ---- D5: charging tree: both pads -> charge_in at X+ ---------------------
    # The pads' inner faces are at X530. Branches start there, join at X520
    # and run to the charge_in connector face at X414, Y-100, Z260.
    charge_paths = [
        [(530, 80, 260), (520, 80, 260), (520, -100, 260)],
        [(530, -80, 260), (520, -80, 260), (520, -100, 260)],
        [(520, -100, 260), (414, -100, 260)],
    ]
    parts.append(_finish(_fuse_all([_path(p, 3.0) for p in charge_paths]),
                         "g4_route_charge_tree", "#f59e0b"))

    # ---- D1: 24 V left trunk -> E-stop left + IMU + RTK -----------------------
    # Starts at the power_out face X414/Y30/Z270; follows the existing left
    # rail corridor Y230/Z270 through the three left POM clamps, then turns
    # at X-482/Y230 and passes rear clamp_1 at X-482/Y120. Branches end at
    # the existing IMU and RTK connector tops and the left E-stop connector
    # top. The final r3.0 jog/drop at X457 keeps >=10 mm from LIFT_A1 eye
    # and 1 mm clear of the Uguard_rear (X461..463).
    left_paths = [
        [(414, 30, 270), (430, 30, 270), (430, 230, 270),
         (455, 230, 270), (455, 340, 270)],
        # Rear corridor: pass rear_clamp_1 at X-482/Y120, then jog +X to
        # X-480 before rear_clamp_2 (Y56..64) so the r4 envelope clears its
        # +X face by 2 mm instead of touching at X-486.
        [(430, 230, 270), (-482, 230, 270), (-482, 70, 270)],
        [(-482, 70, 270), (-480, 70, 270), (-480, 0, 270)],
        [(-330, 230, 270), (-330, 230, 294), (-330, 0, 294), (-330, 0, 264)],
    ]
    parts.append(_finish(_fuse_all([_path(left_paths[0], 4.0),
                                   _path(left_paths[1], 4.0),
                                   _path(left_paths[2], 4.0),
                                   _path([(-480, 0, 270), (-480, 0, 265)], 3.0),
                                   # Jog to X457 before the LIFT_A1 eye (which
                                   # starts at Y356), then drop: >=10 mm from
                                   # the eye and 1 mm clear of Uguard_rear.
                                   _path([(455, 340, 270), (457, 340, 270),
                                          (457, 360, 270), (457, 360, 264)], 3.0),
                                   _path(left_paths[3], 3.0)]),
                         "g4_route_trunk_left_24v", "#111827"))

    # ---- D1: right signal trunk -> E-stop right -----------------------------
    # Starts at signal_out face X414/Y70/Z270, rises at X420 to Z284, then
    # follows the Y215/Z282 corridor at X438/455 (clear of the right POM
    # clamps in this reference path), and drops at X455 to the existing right
    # E-stop connector top. Drop at X457 keeps >=10 mm from LIFT_A2 eye
    # and 1 mm clear of the Uguard_rear (X461..463). Right clamps and rear
    # clamp_2 stay baseline hardware but are not traversed.
    right_paths = [
        [(414, 70, 270), (420, 70, 270), (420, 70, 284),
         (438, 70, 284), (438, 115, 284), (438, 115, 282),
         (438, 215, 282), (457, 215, 282),
         (457, -360, 282), (457, -360, 264)],
    ]
    parts.append(_finish(_path(right_paths[0], 3.0),
                         "g4_route_trunk_right_signal", "#111827"))

    # ---- D4/D5: front camera reference route ---------------------------------
    # Exits the camera body's +Y side face at X420/Y15/Z330, runs outside the
    # camera bracket (X400..405) and above all front receiver/guard parts,
    # then returns to the signal_out face at a separate port Y85/Z270.
    camera_path = [
        (420, 15, 330), (420, 25, 330), (480, 25, 330),
        (480, 85, 330), (420, 85, 330), (420, 85, 270),
        (414, 85, 270),
    ]
    parts.append(_finish(_path(camera_path, 2.5),
                         "g4_route_camera_front", "#111827"))

    # ---- D2/D4: fused motor output reference tree ----------------------------
    # One physical reference tree starts at power_out face X414/Y43/Z270 and
    # branches to flail, P4 and both track reference connectors. Branches are
    # fused into one part so junctions are not separate overlapping leaves.
    motor_r35 = [
        [(414, 43, 270), (420, 43, 270), (420, 43, 296), (455, 43, 296)],
        [(455, 43, 296), (455, 300, 296)],
        [(455, 300, 296), (-520, 300, 296)],
    ]
    # Radius 3.0 branches.
    motor_r30 = [
        # Flail branch: rear-left channel, down at X-520, into +X face of ref.
        [(-520, 300, 296), (-520, 190, 296), (-520, 190, 266), (-548, 190, 266)],
        # P4 branch: rise outside P4 Y-footprint, run 12 mm above arm top
        # (arm top Z378, route bottom Z390) to the P4 ref connector face.
        [(-680, 300, 296), (-680, 300, 393), (-680, 500, 393)],
        # Track left branch: drop at Y300, then into +Y face of ref connector.
        [(-420, 300, 296), (-420, 300, 212.5), (-420, 290, 212.5)],
        # Track right branch: from front channel over G3 lid (Z420), down
        # behind the box through the 10 mm gap between rear outrigger and
        # control cradle, then to the right track reference connector.
        [(455, 43, 296), (455, -300, 296), (455, -300, 422),
         (-510, -300, 422), (-510, -360, 422), (-510, -360, 212.5),
         (-420, -360, 212.5), (-420, -290, 212.5)],
    ]
    motor_parts = [_path(p, 3.5) for p in motor_r35]
    motor_parts += [_path(p, 3.0) for p in motor_r30]
    parts.append(_finish(_fuse_all(motor_parts),
                         "g4_route_motor_power_tree_flail_p4_track_L_R", "#7c3aed"))

    for p in parts:
        if p.material is not None:
            raise AssertionError(f"G4 part unexpectedly weighed: {p.label}")
    return parts


if __name__ == "__main__":
    for part in g4_electrical_parts():
        print(part.label)
