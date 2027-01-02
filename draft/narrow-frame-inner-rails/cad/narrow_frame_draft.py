"""DRAFT Plan A: narrowed ladder chassis with direct inner-wall track cheeks
and a lower, open front sensor guard.  Baseline cad/ is never edited.
"""
import build123d as bd
from bd_materials import metals, plastics
from cad import model


def _galvanized_carbon():
    """Carbon steel (DX51D/SGCC class) with zinc galvanized finish."""
    return metals.custom_metal(
        "CarbonSteel_Galvanized_Zn_DX51D",
        7850.0,
        family="mild_steel",
    )


def _finish(s, label, material, color):
    s.label = label
    if material is not None:
        s.material = material
    s.color = color
    return s


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _cyl_y(r, y0, y1, x, z, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, (y0 + y1) / 2, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, y1 - y0))
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _rhs_x(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 - 1, x1 + 1, y0 + wall, y1 - wall, z0 + wall, z1 - wall)
    return _finish(outer - inner, label, mat, color)


def _rhs_y(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 + wall, x1 - wall, y0 - 1, y1 + 1, z0 + wall, z1 - wall)
    return _finish(outer - inner, label, mat, color)


def _rhs_z(x0, x1, y0, y1, z0, z1, wall, label, mat, color="#475569"):
    outer = _box(x0, x1, y0, y1, z0, z1)
    inner = _box(x0 + wall, x1 - wall, y0 + wall, y1 - wall, z0 - 1, z1 + 1)
    return _finish(outer - inner, label, mat, color)


def chassis_parts():
    # All chassis frame members are galvanized carbon steel.  Fasteners stay
    # A2/SS304 for bolted U-channels and frame connections.
    ss = _galvanized_carbon()
    steel = ss
    fast_ss = metals.stainless()
    parts = []
    # Narrowed main side rails: left Y205..245, right Y-245..-205, Z200..230.
    # Cheek stations per side: X, half-width X, bolt half-spacing
    cheek_stations = [(-30.0, 20.0, 10.0), (200.0, 15.0, 8.0), (270.0, 20.0, 10.0)]
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 205.0, sy * 245.0))
        # Lower frame carries the track reactions; upper rails keep the same
        # outer RHS40x30 envelope but use 1.5 mm wall (was 2.5 mm).
        rail = _rhs_x(-500, 500, y0, y1, 200, 230, 1.2,
                      f"narrow_side_rail_{side}_RHS40x30x1_2_GalvCarbon", ss, "#64748b")
        parts.append(rail)
    # Center front/rear crossmembers between rails Y-205..205, Z200..240.
    parts.append(_rhs_y(470, 500, -205, 205, 200, 240, 1.5,
                        "narrow_crossmember_front_SS304", ss))
    parts.append(_rhs_y(-500, -470, -205, 205, 200, 240, 1.5,
                        "narrow_crossmember_rear_SS304", ss))
    # Upper mid crossmembers reduced from 3 to 2 (mid_3 at X360..390 removed).
    for i, (xc0, xc1) in enumerate(((-130, -100), (145, 175)), start=1):
        parts.append(_rhs_y(xc0, xc1, -205, 205, 200, 228, 1.5,
                            f"narrow_crossmember_mid_{i}_SS304", ss))
    # Outboard front/rear beams outboard of rails, carry E-stop/LIFT outriggers.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 245.0, sy * 385.0))
        parts.append(_rhs_x(470, 500, y0, y1, 200, 240, 1.5,
                            f"narrow_front_outrigger_beam_{side}_SS304", ss))
        parts.append(_rhs_x(-500, -470, y0, y1, 200, 240, 1.5,
                            f"narrow_rear_outrigger_beam_{side}_SS304", ss))
        # LIFT front/rear pad shelves (top Z240 touches LIFT pads Z240..243).
        parts.append(_box(405, 470, y0, y1, 235, 240,
                          f"narrow_front_lift_shelf_{side}_SS304_5mm", ss, "#64748b"))
        y0r, y1r = sorted((sy * 340.0, sy * 385.0))
        parts.append(_box(-470, -405, y0r, y1r, 235, 240,
                          f"narrow_rear_lift_shelf_{side}_SS304_5mm", ss, "#64748b"))
        # small gusset under front/rear lift shelves
        parts.append(_box(430, 470, *sorted((sy * 335.0, sy * 340.0)), 200, 235,
                          f"narrow_front_lift_gusset_{side}_SS304_5mm", ss, "#64748b"))
        parts.append(_box(-470, -430, *sorted((sy * 335.0, sy * 340.0)), 200, 235,
                          f"narrow_rear_lift_gusset_{side}_SS304_5mm", ss, "#64748b"))
        # P3/P4 mower mount arms/drops adapted to new rail rear ends.
        y0m, y1m = sorted((sy * 235.0, sy * 300.0))
        parts.append(_rhs_x(-540, -500, y0m, y1m, 200, 240, 4.0,
                            f"narrow_mower_mount_arm_{side}_SS400", steel, "#4b5563"))
        parts.append(_rhs_x(-560, -540, y0m, y1m, 160, 240, 4.0,
                            f"narrow_mower_mount_drop_{side}_SS400", steel, "#4b5563"))
    # New cradle top plates Z230..232 preserve battery/control bottoms at Z232.
    parts.append(_box(-115, 425, -325, -80, 230.5, 232,
                      "narrow_battery_cradle_top_SS304_1_5mm", ss, "#6b7280"))
    parts.append(_box(-460, -180, -325, -80, 230.5, 232,
                      "narrow_control_cradle_top_SS304_1_5mm", ss, "#6b7280"))
    stations = [("battery", i, xc) for i, xc in enumerate((-80, 20, 120, 220, 320, 410), start=1)]
    stations += [("control", i, xc) for i, xc in enumerate((-445, -355, -265, -190), start=1)]
    for kind, i, xc in stations:
        # outer wing Z202..230, Y-325..-248 (right rail outer face Y=-245)
        parts.append(_box(xc - 2.5, xc + 2.5, -325, -248, 202, 230.5,
                          f"narrow_{kind}_cradle_rib_outer_{i}", steel, "#4b5563"))
        parts.append(_box(xc - 6, xc + 6, -248, -245, 202, 230.5,
                          f"{kind}_rib_weld_pad_{i}__WELD_FAT80_fillet3mm", steel, "#374151"))
        # inner wing Z202..230, Y-205..-80 touches rail inner face at Y=-205
        parts.append(_box(xc - 2.5, xc + 2.5, -205, -80, 202, 230.5,
                          f"narrow_{kind}_cradle_rib_inner_{i}", steel, "#4b5563"))
    # Direct inner-wall cheeks (carrier) and hardware.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        def yy(a, b):
            return sorted((sy * a, sy * b))
        # one common backing bar per side inside the new rail inner wall
        by0, by1 = yy(207.5, 211.5)
        bar = _box(-60, 300, by0, by1, 204, 224)
        for xc, half_x, dx in cheek_stations:
            for d in (-dx, dx):
                bar = bar - _cyl_y(4.5, *yy(206, 213), xc + d, 214.0)
                # nyloc behind bar (toward centre of rail hollow)
                ny0, ny1 = yy(211.5, 217.5)
                nut = _cyl_y(7.5, ny0, ny1, xc + d, 214.0) - _cyl_y(4.0, *yy(210.5, 218.5), xc + d, 214.0)
                parts.append(_finish(nut, f"narrow_cheek_nyloc_M8_{side}_{int(xc)}_{'L' if d<0 else 'R'}", ss, "#94a3b8"))
        parts.append(_finish(bar, f"narrow_common_backing_bar_{side}_SS304_4mm", ss, "#94a3b8"))
        for xi, (xc, half_x, dx) in enumerate(cheek_stations, start=1):
            # cheek pad on inner frame plate + short foot + riser to rail inner wall
            shape = _box(xc - half_x, xc + half_x, *yy(222.0, 226.5), 108, 134)
            shape = shape + _box(xc - half_x, xc + half_x, *yy(202.0, 226.5), 128, 134)
            shape = shape + _box(xc - half_x, xc + half_x, *yy(202.0, 205.0), 130, 230)
            shape = shape + _box(xc - min(9.0, half_x - 4), xc + min(9.0, half_x - 4), *yy(205.0, 220.5), 134, 147)
            # M8 holes: 2 rail bolts (axis Y, Z214) + 2 frame bolts (axis Y, Z119)
            for d in (-dx, dx):
                shape = shape - _cyl_y(4.5, *yy(201, 206), xc + d, 214.0)
                shape = shape - _cyl_y(4.5, *yy(221, 227), xc + d, 119.0)
            parts.append(_finish(shape, f"narrow_inner_wall_cheek_{side}_{xi}_SS304", ss, "#64748b"))
            for d in (-dx, dx):
                # M8 rail bolt: head outside cheek (centre side) + shank into rail/backing
                hy0, hy1 = yy(196.5, 202.0)
                sy0, sy1 = yy(202.0, 217.5)
                bolt = _cyl_y(6.5, hy0, hy1, xc + d, 214.0) + _cyl_y(4.0, sy0, sy1, xc + d, 214.0)
                parts.append(_finish(bolt, f"narrow_cheek_bolt_M8_{side}_{xi}_{'L' if d<0 else 'R'}", ss, "#334155"))
                # M8 frame bolt: head outside pad + shank through pad to frame face
                hy0, hy1 = yy(216.0, 222.0)
                sy0, sy1 = yy(222.0, 226.5)
                bolt = _cyl_y(6.5, hy0, hy1, xc + d, 119.0) + _cyl_y(4.0, sy0, sy1, xc + d, 119.0)
                parts.append(_finish(bolt, f"narrow_frame_bolt_M8_{side}_{xi}_{'L' if d<0 else 'R'}", ss, "#334155"))
                # weld-nut M8 on outside face of track inner frame plate
                ny0, ny1 = yy(228.5, 234.5)
                nut = _cyl_y(7.5, ny0, ny1, xc + d, 119.0) - _cyl_y(4.0, *yy(227.5, 235.5), xc + d, 119.0)
                parts.append(_finish(nut, f"narrow_frame_weldnut_M8_{side}_{xi}_{'L' if d<0 else 'R'}", ss, "#94a3b8"))
    # ---------------- LOWER LADDER FRAME (direct to track inner plates) ----------------
    # Replaces inner-wall cheeks: 2 lower side rails + 4 crossmembers + 6
    # track-arm brackets per side, tied to the upper rails by steel box posts.
    for side, sy in (("left", 1.0), ("right", -1.0)):
        yl0, yl1 = sorted((sy * 185.0, sy * 225.0))
        parts.append(_rhs_x(-315, 340, yl0, yl1, 45, 75, 2.0,
                            f"lower_frame_side_rail_{side}_RHS40x30x2_0_SS304", ss, "#64748b"))
    for nm, (x0, x1) in (("rear", (-250, -220)), ("mid_1", (-100, -70)),
                         ("mid_2", (30, 60)), ("front", (118, 148))):
        parts.append(_rhs_y(x0, x1, -185, 185, 45, 75, 1.5,
                            f"lower_frame_crossmember_{nm}_SS304", ss))
    for side, sy in (("left", 1.0), ("right", -1.0)):
        def yy(a, b):
            return sorted((sy * a, sy * b))
        # Lower rails sit directly on the track-box weld seats at Z119 (see
        # track_box_parts); no U-channel or bolted 2 mm track plate interface.
        # H-frame vertical square posts (RHS20x20x2.5) + square top arms.
        # Posts stay inboard of the belt Y<=205; square top arms reach the
        # upper rail inner face at Y=+/-205 over belt top (Z200..220).
        for xi, xc in enumerate((-240.0, 0.0, 280.0), start=1):
            yp0, yp1 = yy(185.0, 205.0)
            parts.append(_rhs_z(xc - 10, xc + 10, yp0, yp1, 75, 200, 2.0,
                                f"lower_to_upper_square_post_{side}_{xi}_vertical_RHS20x20x2_0_SS304", ss))
            ya0, ya1 = yy(185.0, 205.0)
            parts.append(_rhs_y(xc - 10, xc + 10, ya0, ya1, 200, 220, 2.0,
                                f"lower_to_upper_square_post_{side}_{xi}_top_arm_RHS20x20x2_0_SS304", ss))
    # Inner-wall cheeks are superseded by the lower frame; remove their hardware
    # from the part list (kept in the code path only as historical geometry).
    parts = [p for p in parts if not any(k in (p.label or "") for k in (
        "inner_wall_cheek", "cheek_bolt", "cheek_nyloc", "common_backing_bar",
        "frame_weldnut", "frame_bolt"))]
    for p in parts:
        lab = p.label or ""
        if "bolt" in lab or "weldnut" in lab or "nyloc" in lab:
            continue
        p.label = lab.replace("_SS304", "_GalvCarbon").replace("_SS400", "_GalvCarbon")
    # WP3b: remove old right-side battery cradle parts (tray/cradle superseded
    # by the floor bay and two low modules below).
    parts = [p for p in parts if not any(k in (p.label or "") for k in (
        "battery_cradle", "battery_rib_weld_pad", "battery_cradle_rib"))]
    # WP3a: galvanized steel floor deck spanning the lower rails, with three
    # large service/drain openings for future twin low battery modules.
    deck = _box(-450, 450, -185, 185, 75, 77.5, None, ss)
    for (x0, x1) in ((-290, -170), (-150, -30), (-10, 110)):
        deck = deck - _box(x0, x1, -140, 140, 148, 153)
    parts.append(_finish(deck, "wp3_floor_bay_steel_galvanized_2_5mm", ss, "#94a3b8"))
    # WP3b: two low 8S LFP 100Ah modules side-by-side inside the floor bay.
    # WP3c-5: battery redistributed as 4 low 2S1P modules evenly across the
    # full floor bay X-450..450 (160x180x235 each, 5.6 kg/module = 22.4 kg).
    # Flat-lay 8S pack: 8 x 1S1P cell blocks, 4 columns along X (205 each)
    # and 2 rows along Y (174 each). Block height 90 = 72 cell + 18 cover/
    # busbar/pad; pack top Z167.5 (was Z312.5 with upright modules).
    idx = 0
    for yc in (-90.0, 90.0):
        for xc in (-322.5, -107.5, 107.5, 322.5):
            idx += 1
            parts.append(_box(xc - 102.5, xc + 102.5, yc - 87.0, yc + 87.0, 81.5, 171.5,
                              f"wp4_battery_cell_block_{idx}_1S1P_LFP100Ah_flat", None, "#1d4ed8"))
    # Stage 2a: continuous galvanized support tray over the floor bay,
    # end plates at X+-440 and drainage/support gussets at the 3 openings.
    parts.append(_box(-440, 440, -182, 182, 77.5, 78.5,
                      "wp5_battery_support_tray_galvanized_1_0mm_continuous", ss, "#94a3b8"))
    parts.append(_box(-443, -440, -182, 182, 77.5, 115,
                      "wp5_battery_tray_end_plate_rear_3mm", ss, "#64748b"))
    parts.append(_box(440, 443, -182, 182, 77.5, 115,
                      "wp5_battery_tray_end_plate_front_3mm", ss, "#64748b"))
    # GĐ2-d-2: floor Z75..77.5 and tray Z77.5..78.5 fill the old gusset band
    # Z75..79.  Keep every gusset but trim/split each one around the lower
    # crossmembers and re-seat the pieces just under the floor (Z71..75,
    # touching floor bottom Z75, 2 mm clear of the crossmembers).  Tray,
    # end plates and cell blocks are unchanged; upper rails-pin gap is
    # untouched because nothing moves above Z79.
    gusset_pieces = (
        ((-290, -252), (-218, -170)),   # opening 1 clears rear X-250..-220
        ((-150, -102), (-68, -30)),     # opening 2 clears mid_1 X-100..-70
        ((-10, 28), (62, 110)),         # opening 3 clears mid_2 X30..60
    )
    for i, pieces in enumerate(gusset_pieces, start=1):
        for tag, (px0, px1) in zip(("rear", "front"), pieces):
            parts.append(_rhs_x(px0, px1, -4, 4, 71, 75, 1.0,
                                f"wp5_battery_tray_gusset_under_opening_{i}_{tag}", ss, "#475569"))
            parts.append(_rhs_y(px0, px1, -182, -178, 71, 75, 1.0,
                                f"wp5_battery_tray_edge_gusset_{i}a_{tag}", ss, "#475569"))
            parts.append(_rhs_y(px0, px1, 178, 182, 71, 75, 1.0,
                                f"wp5_battery_tray_edge_gusset_{i}b_{tag}", ss, "#475569"))
    # WP3c-2: shift cradles, control-box mounts, outriggers, shelves and
    # P4/P3 mower mounts up by +200 mm to the new upper rails Z400..430.
    up_keys = ("cradle", "outrigger", "lift_", "mower", "P4_pivot", "battery_rib", "control_rib")
    for i, p in enumerate(parts):
        lab = p.label or ""
        if any(k in lab for k in up_keys) and p.bounding_box().max.Z < 390:
            parts[i] = bd.Pos(0, 0, 0) * p
            parts[i].label = lab
    # Stage 2b/2c: EPDM, thermal pad, FR4 cell separators, PET straps,
    # 8S copper busbars, sense harness and external protection hardware.
    epdm = metals.custom_metal("EPDM_2mm_pad", 1100.0, family="mild_steel")
    fr4 = metals.custom_metal("FR4_1mm_separator", 1850.0, family="mild_steel")
    thp = metals.custom_metal("ThermalPad_1mm", 1200.0, family="mild_steel")
    pet = metals.custom_metal("PET_strap_0p5mm", 1400.0, family="mild_steel")
    cu = metals.copper()
    for ix, xc in enumerate((-322.5, -107.5, 107.5, 322.5), start=1):
        for iy, yc in enumerate((-90.0, 90.0), start=1):
            parts.append(_box(xc - 100, xc + 100, yc - 85, yc + 85, 78.5, 80.5,
                              f"wp5b_epdm_pad_{ix}x{iy}_2mm", epdm, "#111827"))
            parts.append(_box(xc - 100, xc + 100, yc - 85, yc + 85, 80.5, 81.5,
                              f"wp5b_thermal_pad_{ix}x{iy}_1mm", thp, "#a3a3a3"))
    for ix, xc in enumerate((-216.5, -1.5, 213.5), start=1):
        for iy, yc in enumerate((-90.0, 90.0), start=1):
            parts.append(_box(xc - 0.5, xc + 0.5, yc - 87, yc + 87, 81.5, 171.5,
                              f"wp5b_fr4_separator_{ix}x{iy}_1mm", fr4, "#78350f"))
    parts.append(_box(-425, 425, -1.5, 1.5, 81.5, 171.5, "wp5b_fr4_row_separator_1mm", fr4, "#78350f"))
    for i, xc in enumerate((-322.5, -107.5, 107.5, 322.5), start=1):
        parts.append(_box(xc - 10, xc + 10, -177, 177, 171.5, 172.0,
                          f"wp5b_pet_strap_{i}_20x0p5mm", pet, "#f59e0b"))
    # 7 inter-cell copper busbars + 2 terminal bars, assumed 20x3 mm for 100Ah.
    for i, xc in enumerate((-216.0, -1.0, 214.0), start=1):
        for iy, yc in enumerate((-90.0, 90.0), start=1):
            parts.append(_box(xc - 3, xc + 3, yc - 35, yc + 35, 172.0, 175.0,
                              f"wp5c_busbar_series_{i}x{iy}_Cu20x3", cu, "#b45309"))
    parts.append(_box(-400, -360, -120, -60, 172.0, 175.0, "wp5c_busbar_terminal_neg_Cu20x3", cu, "#b45309"))
    parts.append(_box(360, 400, 60, 120, 172.0, 175.0, "wp5c_busbar_terminal_pos_Cu20x3", cu, "#b45309"))
    # GĐ2-d-2: BMS connector +10 mm X; contactor moved inboard/left to
    # Y33..83 (X-70..-10) so it clears BMS, fuse, busbar and terminal.
    parts.append(_box(-30, 50, -30, 30, 172.0, 190.0, "wp5c_bms_sense_connector_module_volume", None, "#065f46"))
    parts.append(_box(-120, -60, -25, 25, 172.0, 195.0, "wp5c_fuse_150A_DC_volume", None, "#7c2d12"))
    parts.append(_box(-70, -10, 33, 83, 172.0, 195.0, "wp5c_contactor_DC_volume", None, "#7c2d12"))
    parts.append(_box(60, 110, -25, 25, 172.0, 190.0, "wp5c_terminal_block_volume", ss, "#334155"))
    # GĐ2-d-2: NTC_2 -130 (X-134..-126) is 6 mm clear of fuse X-120..-60;
    # NTC_3 120 (X116..124) is 6 mm clear of terminal block X60..110.
    for i, xc in enumerate((-300.0, -130.0, 120.0, 300.0), start=1):
        parts.append(_box(xc - 4, xc + 4, -8, 8, 172.0, 176.0,
                          f"wp5c_NTC_{i}", None, "#111827"))
    return parts


def _ring_x(ri, ro, x0, x1, y, z, label, material, color):
    s = bd.Pos((x0 + x1) / 2, y, z) * (bd.Rot(0, 90, 0) * bd.Cylinder(ro, x1 - x0))
    h = bd.Pos((x0 + x1) / 2, y, z) * (bd.Rot(0, 90, 0) * bd.Cylinder(ri, x1 - x0 + 2))
    return _finish(s - h, label, material, color)


def _ring_y(ri, ro, y0, y1, x, z, label, material, color):
    s = _cyl_y(ro, y0, y1, x, z)
    h = _cyl_y(ri, y0 - 1, y1 + 1, x, z)
    return _finish(s - h, label, material, color)


def underbody_support_parts():
    """Hangers linking U2 inner mudflaps, U3 gutter walls and U4 crossdrain
    to the new inner side rails.  These are new supports; the underbody
    geometry itself (U2/U3/U4) is not changed."""
    ss = metals.stainless()
    parts = []
    for side, sy in (("left", 1.0), ("right", -1.0)):
        def yy(a, b):
            return sorted((sy * a, sy * b))
        # Three combined U2 clamp + U3 support hangers per side.
        for i, xc in enumerate((-300.0, -150.0, 100.0), start=1):
            # Hanger plate Y202..205, Z130..200; touches rail inner wall Y=205.
            bracket = _box(xc - 15, xc + 15, *yy(202.0, 205.0), 130, 200)
            # Arm linking U2 clamp outer plate (Y200) to hanger.
            bracket = bracket + _box(xc - 15, xc + 15, *yy(200.0, 205.0), 130, 146)
            # U2 clamp U-channel around top edge Z140 (HDPE Y194..197)
            bracket = bracket + _box(xc - 15, xc + 15, *yy(191.0, 194.0), 130, 146)
            bracket = bracket + _box(xc - 15, xc + 15, *yy(197.0, 200.0), 130, 146)
            bracket = bracket + _box(xc - 15, xc + 15, *yy(194.0, 197.0), 140, 146)
            # M5 clamp bolt above U2 top edge: hole through side plates/top plate.
            bracket = bracket - _cyl_y(2.6, *yy(188, 203), xc, 143.0)
            # U3 support arm from hanger outboard to under U3 bottom Z150
            bracket = bracket + _box(xc - 15, xc + 15, *yy(188.0, 205.0), 146, 150)
            parts.append(_finish(bracket, f"U2_clamp_U3_support_{side}_{i}_SS304", ss, "#94a3b8"))
            # M5 clamp bolt R2.5 axis Y at Z143, through U2 top clamp hole
            parts.append(_cyl_y(2.5, *yy(188.0, 203.0), xc, 143.0,
                                f"U2_clamp_bolt_M5_{side}_{i}", ss, "#334155"))
        # U4 crossdrain support at each side, X170..180.
        xc = 175.0
        br = _box(xc - 5, xc + 5, *yy(202.0, 205.0), 141, 200)
        br = br + _box(xc - 5, xc + 5, *yy(192.0, 205.0), 141, 143)
        parts.append(_finish(br, f"U4_crossdrain_support_{side}_SS304", ss, "#94a3b8"))
    return parts


def harness_parts():
    """Rerouted harness and clamps for the narrower inner side rails."""
    from sensor_estop_draft import _path_segments
    ss = metals.stainless()
    pom = plastics.pom()
    rubber = plastics.rubber()
    parts = []
    left_pts = [(-464, -170, 300), (-482, -170, 300), (-482, -170, 270),
                (-482, 230, 270), (455, 230, 270), (455, 360, 270), (455, 360, 264)]
    imu_pts = [(-482, 0, 270), (-482, 0, 265)]
    # RTK branch goes over the rerouted signal cable (Z294) then down to connector.
    rtk_pts = [(-330, 230, 270), (-330, 230, 294), (-330, 0, 294), (-330, 0, 264)]
    left = (_path_segments(left_pts, 4.0, rubber, "#111827")
            + _path_segments(imu_pts, 3.0, rubber, "#111827")
            + _path_segments(rtk_pts, 3.0, rubber, "#111827"))
    parts.append(_finish(left, "narrow_harness_24V_left_with_IMU_RTK_branches", rubber, "#111827"))
    # Right signal is rerouted onto the left rail top corridor (the right rail
    # top is occupied by battery/control). It stays at Z270 above the IMU,
    # alongside the left harness at Y230; right signal at Y215.
    right_pts = [(-464, -130, 300), (-492, -130, 300), (-492, -130, 270),
                 (-492, 215, 270), (-492, 215, 282), (455, 215, 282),
                 (455, -360, 282), (455, -360, 264)]
    parts.append(_finish(_path_segments(right_pts, 3.0, rubber, "#111827"),
                         "narrow_harness_signal_right_OD6", rubber, "#111827"))
    # Clamps on new side rails top Z230; cable centre Z270.
    for i, xc in enumerate((-200.0, 50.0, 300.0), start=1):
        for side, yc, zc, r_in, r_out in (("left", 230.0, 270.0, 4.2, 7.0),
                                          ("right", 215.0, 282.0, 3.2, 6.0)):
            parts.append(_ring_x(r_in, r_out, xc - 4, xc + 4, yc, zc,
                                 f"narrow_clamp_{side}_{i}_POM", pom, "#f59e0b"))
            parts.append(_cyl_z(3.0, 230.0, zc - r_out, xc, yc,
                                f"narrow_clamp_{side}_{i}_SS304_post", ss, "#6b7280"))
    # rear clamps over rear crossmember top Z240
    parts.append(_ring_y(4.2, 7.0, 116.0, 124.0, -482.0, 270.0,
                         "narrow_clamp_rear_1_POM", pom, "#f59e0b"))
    parts.append(_cyl_z(3.0, 240.0, 263.0, -482.0, 120.0, "narrow_clamp_rear_1_SS304_post", ss, "#6b7280"))
    parts.append(_ring_y(3.2, 6.0, 56.0, 64.0, -492.0, 270.0,
                         "narrow_clamp_rear_2_POM", pom, "#f59e0b"))
    parts.append(_cyl_z(3.0, 240.0, 264.0, -492.0, 60.0, "narrow_clamp_rear_2_SS304_post", ss, "#6b7280"))
    return parts


def guard_parts():
    ss = metals.stainless()
    parts = []
    # Low, slim open front guard: Z300..500 (was solid slab Z300..660).
    for side, sy in (("left", 1.0), ("right", -1.0)):
        y0, y1 = sorted((sy * 82.0, sy * 90.0))
        parts.append(_box(500, 508, y0, y1, 300, 500,
                          f"sensor_guard_low_upright_{side}_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 300, 306,
                      "sensor_guard_low_lower_rail_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 494, 500,
                      "sensor_guard_low_upper_rail_SS304", ss, "#64748b"))
    parts.append(_box(500, 508, -82, 82, 397, 402,
                      "sensor_guard_low_mid_rail_SS304", ss, "#64748b"))
    # Small camera pad support bracket under the pad (pad bottom Z600).
    parts.append(_box(495, 520, -25, 25, 596, 600,
                      "camera_pad_support_bracket_SS304", ss, "#94a3b8"))
    return [bd.Pos(0, 0, 0) * p for p in parts]


@model
def narrow_frame_chassis_draft():
    return bd.Compound(children=chassis_parts(), label="narrow_frame_chassis_draft")


@model
def sensor_guard_low_draft():
    return bd.Compound(children=guard_parts(), label="sensor_guard_low_draft")


def track_box_parts():
    """Replace 2 mm track frame plates by a welded box-section frame with a
    weld seat directly below the H-frame lower rails (Z119, X-330..148)."""
    from track_unit_light import track_unit_light
    from params import (TRACK_THICKNESS, SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R,
                        IDLER_X, IDLER_Z, IDLER_R, TRACK_CENTER_DISTANCE)
    import math
    gz = _galvanized_carbon()
    base = [c for c in track_unit_light().shape.children
            if (c.label or "") not in ("track_frame_plate_left_2mm", "track_frame_plate_right_2mm", "track_belt")]
    out = []
    for sign, side in ((1.0, "left"), (-1.0, "right")):
        # 150x60x37 rubber track: width 150, same pitch/loop nominal geometry;
        # 37 links require tensioner take-up (nominal 36-link loop shown).
        half_w = 75.0
        t = TRACK_THICKNESS
        def cyl_y(r, h, x, z, lab=None):
            s = bd.Pos(x, 0, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, h))
            if lab:
                return _finish(s, lab, None, "#1f2937")
            return s
        rear = cyl_y(SPROCKET_PITCH_R + t, 150, SPROCKET_X, SPROCKET_Z) - cyl_y(SPROCKET_PITCH_R, 152, SPROCKET_X, SPROCKET_Z)
        front = cyl_y(IDLER_R + t, 150, IDLER_X, IDLER_Z) - cyl_y(IDLER_R, 152, IDLER_X, IDLER_Z)
        bottom = bd.Pos(0, 0, t / 2.0) * bd.Box(TRACK_CENTER_DISTANCE, 150, t)
        zr = SPROCKET_Z + SPROCKET_PITCH_R
        zf = IDLER_Z + IDLER_R
        dz = zr - zf
        run_len = math.hypot(TRACK_CENTER_DISTANCE, dz)
        ang = math.degrees(math.atan2(dz, TRACK_CENTER_DISTANCE))
        zm = (zr + zf) / 2.0 + t / 2.0
        top = bd.Pos(0, 0, zm) * (bd.Rot(0, ang, 0) * bd.Box(run_len, 150, t))
        belt = _finish(rear + front + bottom + top, "track_belt_150x60x37_nominal", None, "#1f2937")
        local = [belt]
        for sy in (1.0, -1.0):
            y0, y1 = sorted((sy * 50.0, sy * 70.0))
            local.append(_rhs_x(-315, 335, y0, y1, 35, 85, 2.5,
                                f"track_box_{side}_long_rail_{'inner' if sy * sign < 0 else 'outer'}_RHS20x50x2_5_GalvCarbon", gz, "#475569"))
        for i, xc in enumerate((-280.0, -100.0, 100.0, 280.0), start=1):
            local.append(_rhs_y(xc - 10, xc + 10, -50, 50, 40, 60, 2.0,
                                f"track_box_{side}_cross_tube_{i}_RHS20x20x2_0_GalvCarbon", gz, "#475569"))
        # Weld cheek removed: lower rails now align at the same Z band
        # (45..75) as the track-box long rails for direct face welding.
        # Stage-1 track frame gussets: weld lower rail to track-box inner
        # long rail at 4 stations (X=-300,-100,60,280) per side.
        ls_g = -sign
        for gi, gx in enumerate((-300.0, -100.0, 60.0, 220.0), start=1):
            gy0, gy1 = sorted((ls_g * 70.0, ls_g * 110.0))
            local.append(_box(gx - 5, gx + 5, gy0, gy1, 75, 100,
                              f"track_box_{side}_weld_gusset_{gi}_lower_rail_GalvCarbon", gz, "#64748b"))
            gy2, gy3 = sorted((ls_g * 50.0, ls_g * 70.0))
            local.append(_box(gx - 5, gx + 5, gy2, gy3, 85, 100,
                              f"track_box_{side}_weld_gusset_{gi}_long_rail_GalvCarbon", gz, "#64748b"))
        placed = [bd.Pos(0, sign * 295.0, 0) * c for c in base + local]
        out.append(bd.Compound(children=placed, label=f"track_{side}_box_frame"))
    return out


def _base_robot():
    from p6_robot import _robot_parts, control_box_parts
    from battery_tray_draft import tray_parts
    from sensor_estop_draft import sensor_parts
    from underbody_mud_drainage_draft import underbody_parts
    from rear_cutter_flail_draft import flail_parts
    from robot_dock_interface_draft import receiver_parts
    cb_labels = {p.label for p in control_box_parts()}
    skip = {"p6_chassis_thin", "sensor_front_guard_bar", "battery_pack_8s_100ah_ip67",
            "p3_rear_deck", "track_left", "track_right"} | cb_labels
    parts = []
    for p in _robot_parts():
        if p.label in skip:
            continue
        if any(k in (p.label or "") for k in ("rtk_", "lidar_", "charging_pad", "guard_top_", "sensor_guard_base", "sensor_front_guard_bar")):
            continue
        if p.label == "p4_left_arm":
            p = bd.Pos(0, 0, 0) * p
            p.label = "wp3c_raised_p4_left_arm"
        parts.append(p)
    # GĐ3: baseline control box (all cb_labels are skipped above) is replaced
    # by the new 600x490x180 aluminium box + steel shield + camera hardware.
    from narrow_frame_control_box_g3 import g3_control_box_parts
    parts.extend(g3_control_box_parts())
    parts.extend(track_box_parts())
    # WP3b: old raised battery and right-side tray removed; twin low modules
    # are now defined in chassis_parts() inside the floor bay.
    # GĐ4 D1: do not assemble the four old M12 bulkheads or the two old weighed
    # harnesses in the narrow-frame assembly. They remain untouched in their
    # baseline/draft source modules; only this assembly excludes them.
    g4_removed_sensor = {
        "wp3c_raised_M12_bulkhead_body_1",
        "wp3c_raised_M12_bulkhead_body_2",
        "wp3c_raised_M12_bulkhead_nut_1",
        "wp3c_raised_M12_bulkhead_nut_2",
    }
    g4_removed_harness = {
        "wp3c_raised_narrow_harness_24V_left_with_IMU_RTK_branches",
        "wp3c_raised_narrow_harness_signal_right_OD6",
    }
    for p in sensor_parts():
        lab = p.label or ""
        if not lab.startswith(("harness_", "clamp_")):
            new_lab = "wp3c_raised_" + lab
            if new_lab in g4_removed_sensor:
                continue
            p = bd.Pos(0, 0, 0) * p
            p.label = new_lab
            parts.append(p)
    for p in harness_parts():
        new_lab = "wp3c_raised_" + (p.label or "")
        if new_lab in g4_removed_harness:
            continue
        q = bd.Pos(0, 0, 0) * p
        q.label = new_lab
        parts.append(q)
    # GĐ4 D1-D5: reference electrical connectors, ESC4 reserve, charging pads,
    # and unweighed centerlines. All material=None; nothing baseline edited.
    from narrow_frame_electrical_g4 import g4_electrical_parts
    parts.extend(g4_electrical_parts())
    # GĐ5: modelled A2-70 stainless screw heads/washers for lid, camera
    # bracket/mast/pad, E-stop bases, LIFT pads and accessible G3 box mount
    # pads. Existing G3/G4 geometry is untouched; shanks/holes stay reserved.
    from narrow_frame_mech_g5 import g5_mechanical_parts
    parts.extend(g5_mechanical_parts())
    for p in underbody_parts():
        if (p.label or "").startswith(("U1_", "U2_", "U3_", "U4_", "U9_")):
            continue
        if (p.label or "").startswith(("U5_", "U6_")):
            p = bd.Pos(0, 0, 0) * p
        parts.append(p)
    for p in flail_parts():
        q = bd.Pos(0, 0, 0) * p
        q.label = "wp3c_raised_" + (p.label or "")
        parts.append(q)
    parts.extend(receiver_parts())
    return parts


@model
def p6_robot_narrow_frame_full_drafts():
    return bd.Compound(children=_base_robot() + chassis_parts() + guard_parts(),
                       label="p6_robot_narrow_frame_full_drafts")


@model
def p6_docked_post_a_narrow_frame_full_drafts():
    from compact_post_dock_draft import compact_post_dock_parts
    from track_chassis_interface_draft import post_mount_parts
    parts = _base_robot() + chassis_parts() + guard_parts() + compact_post_dock_parts() + post_mount_parts()
    return bd.Compound(children=parts, label="p6_docked_post_a_narrow_frame_full_drafts")


if __name__ == "__main__":
    narrow_frame_chassis_draft()
    sensor_guard_low_draft()
    p6_robot_narrow_frame_full_drafts()
    p6_docked_post_a_narrow_frame_full_drafts()

