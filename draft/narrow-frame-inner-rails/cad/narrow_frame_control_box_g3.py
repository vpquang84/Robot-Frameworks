"""GĐ3 control box for the narrow-frame draft (replaces the baseline box).

Outer envelope 600 x 490 x 180 mm: X -200..400, Y -385..105, Z 233..413.
- 2 mm aluminium shell (Alu_G6061_T6): bottom + 4 walls, open top.
- 1 mm galvanized carbon-steel flail-facing shield on the X- face.
- Silicone gasket ring on the wall tops + 2 mm aluminium lid.
- 4 external aluminium top ribs.
- Galvanized steel mounting pads down to the upper right rail / crossmembers.
- Stainless camera-pad mast from the lid up to the existing pad bracket
  (pad Z600..603 and its bracket X495..520, Z596..600 are untouched).
- Front camera on the X+ face (bracket plate weighed SS304; camera body and
  lens are unweighed volume placeholders).
- Internal layout volumes (ESC/drivers, PC, BMS, fuse, contactor, heatsink,
  fans, connectors) are material=None placeholders -> no invented mass; they
  stay in the design reservation. Six aluminium standoffs are real weighed
  geometry and are included in the CAD mass.

All labels are prefixed g3_ and every part is a separate leaf in the
narrow-frame assembly. Nothing outside draft/narrow-frame-inner-rails/ is
modified.
"""

import math
import build123d as bd
from bd_materials import metals


def _finish(s, label, material, color):
    s.label = label
    if material is not None:
        s.material = material
    s.color = color
    return s


def _galvanized_carbon():
    return metals.custom_metal(
        "CarbonSteel_Galvanized_Zn_DX51D",
        7850.0,
        family="mild_steel",
    )


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0) * bd.Box(
        x1 - x0, y1 - y0, z1 - z0
    )
    return _finish(s, label, material, color) if label else s


def _cyl_x(r, x0, x1, y, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2.0, y, z) * (
        bd.Rot(0, 90, 0) * bd.Cylinder(r, x1 - x0)
    )
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2.0) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def g3_control_box_parts():
    alu = metals.aluminum()
    gz = _galvanized_carbon()
    ss = metals.stainless()
    parts = []

    # --- 2 mm aluminium shell: bottom + 4 walls (Z 235..410), open top -----
    parts.append(_box(-200, 400, -385, 105, 233, 235,
                      "g3_box_shell_bottom_Alu_2mm", alu, "#94a3b8"))
    parts.append(_box(-200, -198, -385, 105, 235, 410,
                      "g3_box_shell_wall_x_minus_Alu_2mm", alu, "#94a3b8"))
    parts.append(_box(398, 400, -385, 105, 235, 410,
                      "g3_box_shell_wall_x_plus_Alu_2mm", alu, "#94a3b8"))
    parts.append(_box(-198, 398, -385, -383, 235, 410,
                      "g3_box_shell_wall_y_minus_Alu_2mm", alu, "#94a3b8"))
    parts.append(_box(-198, 398, 103, 105, 235, 410,
                      "g3_box_shell_wall_y_plus_Alu_2mm", alu, "#94a3b8"))

    # --- Silicone gasket ring Z 410..411 (unweighed) ------------------------
    parts.append(_box(-200, -198, -385, 105, 410, 411,
                      "g3_box_gasket_x_minus", None, "#f97316"))
    parts.append(_box(398, 400, -385, 105, 410, 411,
                      "g3_box_gasket_x_plus", None, "#f97316"))
    parts.append(_box(-198, 398, -385, -383, 410, 411,
                      "g3_box_gasket_y_minus", None, "#f97316"))
    parts.append(_box(-198, 398, 103, 105, 410, 411,
                      "g3_box_gasket_y_plus", None, "#f97316"))

    # --- 2 mm aluminium lid Z 411..413 --------------------------------------
    parts.append(_box(-200, 400, -385, 105, 411, 413,
                      "g3_box_lid_Alu_2mm", alu, "#cbd5e1"))

    # --- 1 mm galvanized steel shield on the flail-facing X- face ----------
    parts.append(_box(-201, -200, -385, 105, 233, 413,
                      "g3_box_flail_shield_GalvCarbon_1mm", gz, "#475569"))

    # --- 4 external aluminium top ribs (3 x 10 mm, 596 mm long) -------------
    for i, yc in enumerate((-330.0, -185.0, -40.0, 60.0), start=1):
        parts.append(_box(-198, 398, yc - 1.5, yc + 1.5, 413, 423,
                          f"g3_box_top_rib_{i}_Alu_3x10", alu, "#94a3b8"))

    # --- Galvanized steel mounting pads down to frame members ---------------
    # Upper right rail top Z230. Pads stop at X-170 (clear of the control
    # cradle which ends at X-180 and is already at Z230.5..232).
    for i, (xa, xb) in enumerate(((-170, -130), (80, 120), (350, 390)), start=1):
        parts.append(_box(xa, xb, -242, -208, 230, 233,
                          f"g3_box_mount_pad_rail_{i}_GalvCarbon_3mm", gz, "#64748b"))
    # Crossmember mid-1 (top Z228) pad and crossmember mid-2 pad.
    parts.append(_box(-125, -105, -180, -120, 228, 233,
                      "g3_box_mount_pad_crossmember_1_GalvCarbon_5mm", gz, "#64748b"))
    parts.append(_box(150, 170, -180, -120, 228, 233,
                      "g3_box_mount_pad_crossmember_2_GalvCarbon_5mm", gz, "#64748b"))

    # --- Stainless camera-pad mast (fused single part) ----------------------
    # Foot on lid top Z413, riser up the rear of the front face, arm forward
    # to the underside (Z596) of the existing camera pad bracket.
    foot = _box(340, 390, -20, 20, 413, 416)
    riser = _box(384, 390, -15, 15, 416, 596)
    arm = _box(384, 520, -15, 15, 592, 596)
    mast = foot + riser + arm
    parts.append(_finish(mast, "g3_camera_pad_mast_SS304", ss, "#94a3b8"))

    # --- Front camera on the X+ face ----------------------------------------
    parts.append(_box(400, 405, -60, 20, 300, 360,
                      "g3_camera_front_bracket_plate_SS304_5mm", ss, "#94a3b8"))
    parts.append(_box(405, 435, -55, 15, 310, 350,
                      "g3_camera_front_body_placeholder", None, "#1f2937"))
    parts.append(_cyl_x(12.0, 435, 447, -20.0, 330.0,
                        "g3_camera_front_lens_placeholder_D24", None, "#111827"))

    # --- Internal layout volumes (unweighed placeholders; reservation) ------
    # ESC / motor drivers (3 modules on the bottom plate, rear half).
    for i, (ya, yb) in enumerate(((-370, -250), (-240, -120), (-110, 20)), start=1):
        parts.append(_box(-188, -88, ya, yb, 235, 285,
                          f"g3_esc_driver_module_{i}_placeholder", None, "#1f2937"))
    # PC / controller and BMS.
    parts.append(_box(-70, 70, -360, -220, 235, 275,
                      "g3_pc_controller_placeholder", None, "#0f766e"))
    parts.append(_box(-70, 50, -200, -100, 235, 275,
                      "g3_bms_unit_placeholder", None, "#7c3aed"))
    # Fuse and contactor.
    parts.append(_box(-50, 10, -80, -30, 235, 260,
                      "g3_fuse_placeholder", None, "#b91c1c"))
    parts.append(_box(20, 80, -80, -30, 235, 270,
                      "g3_contactor_placeholder", None, "#b45309"))
    # Heatsink base + 20 fins (unweighed; shown for layout only).
    parts.append(_box(100, 360, -360, -160, 235, 240,
                      "g3_heatsink_base_placeholder", None, "#4b5563"))
    for i in range(20):
        xc = 103.0 + i * (254.0 / 19.0)
        parts.append(_box(xc - 1.5, xc + 1.5, -360, -160, 240, 270,
                          f"g3_heatsink_fin_{i+1:02d}_placeholder", None, "#4b5563"))
    # Two fans with X axis on the X+ inner wall (unweighed).
    for i, fy in enumerate((-300.0, -220.0), start=1):
        parts.append(_cyl_x(35.0, 365.0, 390.0, fy, 290.0,
                            f"g3_fan_{i}_placeholder_D70", None, "#111827"))
    # Two connectors on the inner X+ wall (unweighed).
    parts.append(_box(370, 398, 10, 50, 250, 280,
                      "g3_connector_power_placeholder", None, "#92400e"))
    parts.append(_box(370, 398, 60, 90, 250, 280,
                      "g3_connector_signal_placeholder", None, "#92400e"))
    # Six aluminium standoffs, bottom shell to lid underside (weighed).
    for i, sx in enumerate((-180.0, -70.0, 40.0, 150.0, 260.0, 350.0), start=1):
        parts.append(_cyl_z(4.0, 235, 411, sx, 70.0,
                            f"g3_box_standoff_{i}_Alu_D8", alu, "#94a3b8"))

    return parts
