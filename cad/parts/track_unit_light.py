"""Lightweight steel/POM track unit for P6 (target <=14 kg/couple, excl. rubber track).

Keeps the P1 rubber belt 180x60x36 and the same 840 mm axle centres/envelope.
- frame plates: 2 mm SS304 with the P1 sprocket/idler clearance cut-outs
- sprocket: steel outer ring + hollow steel hub + 3 spokes (fused one part)
- idler: POM disc 65 mm radius x 20 mm with 5 lightening holes + steel hub
- road wheels: 3 x POM discs 50 mm radius x 20 mm with 5 lightening holes + steel hubs
- two small POM tensioner blocks
No aluminium. The rubber belt is reused from P1 and is counted separately in the BOM.
"""

import math

import build123d as bd
from bd_materials import metals, plastics
from cad import model

from params import (
    SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R, IDLER_X, IDLER_Z, IDLER_R,
    ROAD_WHEEL_X, ROAD_WHEEL_Z, ROAD_WHEEL_R, TRACK_THICKNESS,
    TRACK_CENTER_DISTANCE,
)
from track_belt import track_belt


def _finish(shape, label, material, color):
    shape.label = label
    if material is not None:
        shape.material = material
    shape.color = color
    return shape


def _disc_y(r, w, x, z, label, material, color):
    shape = bd.Pos(x, 0, z) * (bd.Rot(90, 0, 0) * bd.Cylinder(r, w))
    return _finish(shape, label, material, color)


def _disc_y_holes(r, w, x, z, bore, holes, label, material, color):
    shape = _disc_y(r, w, x, z, label, material, color)
    if bore:
        shape = shape - bd.Pos(x, 0, z) * (
            bd.Rot(90, 0, 0) * bd.Cylinder(bore, w + 2.0)
        )
    for hr, (hx, hz) in holes:
        shape = shape - bd.Pos(x + hx, 0, z + hz) * (
            bd.Rot(90, 0, 0) * bd.Cylinder(hr, w + 2.0)
        )
    return _finish(shape, label, material, color)


@model
def track_unit_light():
    ss = metals.stainless()
    steel = metals.mild_steel()
    pom = plastics.pom()
    parts = []

    # P1 rubber belt reused (counted in the 37 kg track row, not in the track-unit row)
    parts.append(_finish(track_belt().shape, "track_belt", None, "#1f2937"))

    # 2 mm stainless side plates with P1 sprocket/idler clearance holes.
    # P1 plate envelope: X -460..430, Z 24..130, centres Y +/-67.5.
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        plate = bd.Pos((-460 + 430) / 2.0, sign * 67.5, (24 + 130) / 2.0) * bd.Box(
            890, 2.0, 106
        )
        for wx, wz, wr in (
            (SPROCKET_X, SPROCKET_Z, SPROCKET_PITCH_R + TRACK_THICKNESS + 1.0),
            (IDLER_X, IDLER_Z, IDLER_R + TRACK_THICKNESS + 1.0),
        ):
            hole = bd.Pos(wx, sign * 67.5, wz) * (
                bd.Rot(90, 0, 0) * bd.Cylinder(wr, 4.0)
            )
            plate = plate - hole
        # two large lightening windows in the central plate area
        for cx0, cx1 in ((-340, -115), (115, 340)):
            window = bd.Pos((cx0 + cx1) / 2.0, sign * 67.5, 82) * bd.Box(
                cx1 - cx0, 4.0, 52
            )
            plate = plate - window
        parts.append(_finish(plate, f"track_frame_plate_{name}_2mm", ss, "#4b5563"))

    # Steel drive sprocket: outer ring R87.4/R75 x 20 wide + hollow hub + 3 spokes.
    ring = bd.Pos(SPROCKET_X, 0, SPROCKET_Z) * (
        bd.Rot(90, 0, 0) * (bd.Cylinder(SPROCKET_PITCH_R - 0.3, 20.0))
    )
    ring = ring - bd.Pos(SPROCKET_X, 0, SPROCKET_Z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(75.0, 22.0)
    )
    hub = bd.Pos(SPROCKET_X, 0, SPROCKET_Z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(20.0, 60.0)
    )
    hub = hub - bd.Pos(SPROCKET_X, 0, SPROCKET_Z) * (
        bd.Rot(90, 0, 0) * bd.Cylinder(10.0, 62.0)
    )
    spr = ring + hub
    for k in range(3):
        ang = math.radians(k * 120.0)
        # box spoke in XZ plane: 10 mm wide, 8 mm thick Y, from r=18 to r=76
        spoke = bd.Pos(SPROCKET_X + math.cos(ang) * 47.0, 0,
                       SPROCKET_Z + math.sin(ang) * 47.0) * (
            bd.Rot(0, -math.degrees(ang), 0) * bd.Box(58.0, 8.0, 10.0)
        )
        spr = spr + spoke
    # Mud-relief flutes in the sprocket rim: 12 axial notches, 4 mm tangential x
    # 4 mm radial centred at r=87 (cuts the outer ring down to r=85, a 1.9 mm
    # local relief over the 0.3 mm running gap to the belt inner surface).
    for k in range(12):
        ang = math.radians(k * 30.0)
        cutter = bd.Pos(SPROCKET_X + 87.0 * math.cos(ang), 0,
                        SPROCKET_Z + 87.0 * math.sin(ang)) * (
            bd.Rot(0, math.degrees(ang), 0) * bd.Box(4.0, 22.0, 4.0)
        )
        spr = spr - cutter
    parts.append(_finish(spr, "sprocket_steel_light", steel, "#9ca3af"))

    # POM idler 65 mm radius x 20 mm, 5 lightening holes, steel hub.
    idler_holes = []
    for k in range(5):
        ang = math.radians(k * 72.0 + 36.0)
        idler_holes.append((11.0, (28.0 * math.cos(ang), 28.0 * math.sin(ang))))
    idler_disc = _disc_y_holes(65.0, 20.0, IDLER_X, IDLER_Z, 15.0, idler_holes,
                               "idler_pom_130", pom, "#a3a3a3")
    idler_hub = _disc_y_holes(15.0, 45.0, IDLER_X, IDLER_Z, 6.0, [],
                              "idler_hub_steel", steel, "#6b7280")
    parts.append(idler_disc)
    parts.append(idler_hub)

    # 3 POM road wheels 50 mm radius x 20 mm, 5 holes, steel hubs.
    for i, wx in enumerate(ROAD_WHEEL_X, start=1):
        holes = []
        for k in range(5):
            ang = math.radians(k * 72.0 + 36.0)
            holes.append((8.0, (21.0 * math.cos(ang), 21.0 * math.sin(ang))))
        disc = _disc_y_holes(ROAD_WHEEL_R, 20.0, wx, ROAD_WHEEL_Z, 12.0, holes,
                             f"road_wheel_pom_{i}", pom, "#6b7280")
        wheell_hub = _disc_y_holes(12.0, 35.0, wx, ROAD_WHEEL_Z, 5.0, [],
                                   f"road_wheel_hub_{i}", steel, "#9ca3af")
        parts.append(disc)
        parts.append(wheell_hub)

    # Two small POM tensioner blocks (original P1 location X460, Y +/-80, Z80)
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        blk = bd.Pos(460.0, sign * 80.0, 80.0) * bd.Box(20.0, 20.0, 20.0)
        parts.append(_finish(blk, f"tensioner_pom_{name}", pom, "#374151"))

    # POM mud scraper just after the sprocket, 0.5 mm above the belt inner bottom
    # run (belt inner Z=12; scraper Z 12.5..20), plus two POM mounts to the
    # 2 mm frame plates (frame bottom Z=24).
    scraper = bd.Pos(-351.5, 0.0, 16.25) * bd.Box(14.0, 140.0, 7.5)
    parts.append(_finish(scraper, "sprocket_mud_scraper_pom", pom, "#374151"))
    for sign, name in ((1.0, "left"), (-1.0, "right")):
        mount = bd.Pos(-340.0, sign * 65.0, 22.0) * bd.Box(10.0, 10.0, 4.0)
        parts.append(_finish(mount, f"scraper_mount_pom_{name}", pom, "#374151"))

    return bd.Compound(children=parts, label="track_unit_light")


if __name__ == "__main__":
    track_unit_light()
