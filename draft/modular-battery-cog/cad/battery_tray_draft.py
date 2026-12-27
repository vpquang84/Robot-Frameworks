"""DRAFT battery tray B1-B7 for P6 — separate branch, does NOT edit baseline CAD.

Baseline: eb1f63d. Battery 23 kg reference: X -105..415, Y -325..-85, Z 243.5..463.5
(tray raises the battery 11.5 mm above baseline bottom Z232 via 10 mm EPDM pads and
a 1.5 mm tray base; centre Y=-205). New parts are provisional DFM geometry only.

Run from repo root:
  $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies;$PWD\\draft\\modular-battery-cog\\cad"
  cad run draft/modular-battery-cog/cad/battery_tray_draft.py
"""

import build123d as bd
from bd_materials import metals, plastics
from cad import model


def _finish(shape, label, material, color):
    shape.label = label
    if material is not None:
        shape.material = material
    shape.color = color
    return shape


def _box(x0, x1, y0, y1, z0, z1, label=None, material=None, color="#6b7280"):
    s = bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)
    return _finish(s, label, material, color) if label else s


def _cyl_z(r, z0, z1, x, y, label=None, material=None, color="#6b7280"):
    s = bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)
    return _finish(s, label, material, color) if label else s


def tray_parts():
    ss = metals.stainless()
    pom = plastics.pom()
    epdm = plastics.rubber()
    pa6 = plastics.nylon()
    steel = metals.mild_steel()
    parts = []

    # B1 base tray 1.5 mm SS304: X -120..430, Y -340..-70, bottom Z242.
    # Sits on 10 mm EPDM pads; bottom is 10 mm above weld-pad top Z232.
    base = _box(-120, 430, -340, -70, 242, 243.5, "B1_base_tray_SS304_1p5", ss, "#64748b")
    # clearance notch for the baseline P5 sensor_guard_base (X420..500, Y -96..96, Z240..250)
    base = base - _box(418, 432, -112, -70, 240, 245, None, None, "#64748b")
    # drain/vent slots in base away from EPDM pad bands and battery centre
    for i, yc in enumerate((-305.0, -105.0), start=1):
        for j, xc in enumerate((-45.0, 100.0, 245.0, 385.0), start=1):
            base = base - _box(xc - 18, xc + 18, yc - 3.0, yc + 3.0, 240, 245,
                               None, None, "#64748b")
    parts.append(_finish(base, "B1_base_tray_SS304_1p5", ss, "#64748b"))

    # B3 EPDM vibration pads: six 10(X) x 50(Y) x 10(Z) strips on rib tops Z232..242,
    # centred on the six battery rib X-centres, Y=-205 (within Y -320..-90).
    for i, xc in enumerate((-80.0, 20.0, 120.0, 220.0, 320.0, 410.0), start=1):
        parts.append(_box(xc - 5.0, xc + 5.0, -230.0, -180.0, 232.0, 242.0,
                          f"B3_EPDM_pad_{i}", epdm, "#111827"))

    # B2 multi-direction stops, POM, outside the battery faces, on base top Z242.
    # X end stops: X -120..-105 and 415..430 (touch battery ends -105/+415).
    parts.append(_box(-120, -105, -300, -120, 243.5, 270, "B2_stop_X_minus", pom, "#f59e0b"))
    parts.append(_box(415, 430, -300, -120, 243.5, 270, "B2_stop_X_plus", pom, "#f59e0b"))
    # Y side stops (two each side), outside Y -325 and -85.
    for i, xc in enumerate((-55.0, 365.0), start=1):
        parts.append(_box(xc - 20, xc + 20, -340, -325, 243.5, 270,
                          f"B2_stop_Y_minus_{i}", pom, "#f59e0b"))
        parts.append(_box(xc - 20, xc + 20, -85, -70, 243.5, 270,
                          f"B2_stop_Y_plus_{i}", pom, "#f59e0b"))

    # B4 two simplified over-centre latch bodies, SS304, on the outboard Y=-340..-325
    # margin (outside battery). Actual strap/hook geometry is a DFM detail.
    for i, xc in enumerate((40.0, 300.0), start=1):
        parts.append(_box(xc - 25, xc + 25, -339, -326, 243.5, 247,
                          f"B4_latch_base_{i}", ss, "#374151"))
        parts.append(_box(xc - 22, xc + 18, -337, -328, 247, 254,
                          f"B4_latch_lever_{i}", steel, "#6b7280"))
        parts.append(_box(xc - 22, xc - 12, -337, -328, 254, 260,
                          f"B4_latch_hook_{i}", steel, "#374151"))

    # B5 cable guide PA6-GF at the X+ margin, outside battery X<=415.
    parts.append(_box(390, 415, -85, -70, 243.5, 253.5, "B5_cable_guide_PA6", pa6, "#2563eb"))

    # B6 simplified M6 bolt heads/washers (geometry representative; 8 places) on base
    # margins outside the battery footprint.
    b6 = [(-114, -332), (-114, -78), (400, -336), (-90, -75),
          (130, -334), (230, -334), (130, -76), (230, -76)]
    for i, (x, y) in enumerate(b6, start=1):
        parts.append(_cyl_z(5.5, 244.5, 248.0, x, y, f"B6_M6_bolt_head_{i}", ss, "#d1d5db"))
        parts.append(_cyl_z(8.0, 243.5, 244.5, x, y, f"B6_M6_washer_{i}", ss, "#9ca3af"))

    # B7 two longitudinal stiffener bars under base, Z240..242; they do not touch
    # rib tops (top232) or weld pads, and are outside EPDM pad Y-band -230..-180.
    for i, (y0, y1) in enumerate(((-306, -289), (-123, -106)), start=1):
        parts.append(_box(-120, 430, y0, y1, 240, 242, f"B7_stiffener_{i}", ss, "#475569"))

    return parts


@model
def battery_tray_draft():
    return bd.Compound(children=tray_parts(), label="battery_tray_draft")


@model
def battery_tray_assembly_draft():
    """Tray + 23 kg battery reference + baseline chassis (reference only)."""
    from p6_chassis_thin import p6_chassis_thin

    parts = tray_parts()
    battery = _box(-105, 415, -325, -85, 243.5, 463.5,
                   "battery_23kg_reference_raised_11p5mm", None, "#1d4ed8")
    parts.append(battery)
    chassis = p6_chassis_thin().shape
    chassis.label = "p6_chassis_thin_reference"
    parts.append(chassis)
    return bd.Compound(children=parts, label="battery_tray_assembly_draft")


@model
def p6_robot_with_battery_tray_draft():
    """Separate full-P6 draft assembly (does not modify p6_robot baseline).

    Removes only the baseline battery reference and inserts the draft tray plus
    the raised 23 kg battery; all other P6 parts remain unchanged.
    """
    from p6_robot import _robot_parts

    parts = [p for p in _robot_parts() if p.label != "battery_pack_8s_100ah_ip67"]
    parts.extend(tray_parts())
    parts.append(_box(-105, 415, -325, -85, 243.5, 463.5,
                      "battery_23kg_reference_raised_11p5mm", None, "#1d4ed8"))
    return bd.Compound(children=parts, label="p6_robot_with_battery_tray_draft")


if __name__ == "__main__":
    battery_tray_draft()
    battery_tray_assembly_draft()
    p6_robot_with_battery_tray_draft()
