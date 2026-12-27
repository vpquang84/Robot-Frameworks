# P6 control box — gasket stops, inserts, baffles and cable gland (detail rev)

Model `p6_control_box_detailed` ID `3fd0fc3b-6808-5a81-8495-f01370803f04` — **58 part**, 0 interference.
Outer envelope 260 × 259 × 170 mm (including the cable gland / breather baffle in Y).

## Silicone gasket compression stops

- Four printed PETG stop rails, 2 mm high (Z 352…354), just inside the gasket frame:
  `gasket_compression_stop_x_minus/x_plus/y_minus/y_plus`.
- Gasket frame is 5 mm wide on the wall top; CAD shows the **installed/compressed** height
  2.0 mm (Z 352…354). Free-state gasket is 3.0 mm → **33% compression**.
- The cold plate bottoms on the PETG stops at Z=354; the M4 screws cannot over-compress the
  gasket. Check free-state gasket 3.0 ±0.2 mm and compression 0.8–1.2 mm during assembly.
- Do not use threadlock on POM; for the brass inserts use medium-strength threadlock on the
  screw and torque **1.0–1.2 N·m** initially (verify with pull-out test on a printed sample).

## Brass threaded inserts (4×)

| Parameter | Specification |
|---|---|
| Type | Heat-set brass threaded insert, M4×0.7 internal |
| Outer diameter / length | Ø4.9 mm × 10 mm (CAD r2.45, Z 340…350) |
| Printed boss | Ø11 mm, Z 330…352 (`box_insert_boss_1…4`) |
| Pilot hole | Ø5.0 mm, Z 340…353 |
| Positions (X,Y) | (−437.5,−312.5), (−202.5,−312.5), (−437.5,−97.5), (−202.5,−97.5) |
| Screw | M4×16 A2-70 SHCS + washer, Loctite 243 |
| Notes | Heat-set temperature/time per insert supplier; pull-out test on PETG sample; no threadlock on POM |

## Fan Ø90 drip baffles

- New steel **drip baffle ring** around each Ø90 fan shield: ID 45 mm / OD 46 mm, Z 398…402
  (`fan_drip_baffle_ring_1/2`), centre at fan centres (−370,−245) and (−270,−165).
- Shield is Z 400…402; the baffle extends down to Z 398, leaving **8 mm vertical radial exit**
  under the lip (fan top Z 390) and keeping the 10 mm radial annulus r35→45. Approximate open
  area per fan ≈ 2π·40·8 ≈ **2 010 mm² (~52% of swept area)**; re-check airflow/ΔP on the test rig.
- Baffle sheds falling water/mud outward; it is not a sealed labyrinth. Fan guard posts remain
  at r42; no interference in CAD.

## Breather Ø17 splash baffle

- POM three-sided hood around the Ø17 splash cap at Y=−325 wall:
  `breather_baffle_hood_top` (Z 309…312) + `breather_baffle_cheek_left/right` (Z 306…309),
  X −364…−336, Y −344…−330, open downward. Cap top Z=308.5 → 0.5 mm clearance under hood.
- Keeps falling water/mud off the cap while leaving downward/outboard breathing path; verify
  IP67/breathing with a sample (pressure equalisation).

## Cable gland

- **M16 cable gland**, nickel-plated brass, on the outer right wall (Y=−325) at
  **X=−225, Z=270**, low/rear quadrant away from breather (X=−350) and fan guards.
  CAD: `cable_gland_m16_body` (R8, Y −343…−325) + `cable_gland_m16_locknut` (R11/R8, Y −338…−330).
- Panel hole Ø16.2 mm (not cut yet; drill/machine on sample) with flat sealing washer; cable
  exits downward/outboard, strain relief; torque per gland supplier. Use for the 24 V/control
  harness; keep the 220 V dock inlet separate.

## Mass

Re-estimated box **6.47 kg** (previous 6.4 kg): added PETG stops ~0.005 kg, steel fan baffles
~0.018 kg, POM breather baffle ~0.002 kg, brass gland ~0.043 kg. P6 total updates to
**127.67 kg**; still ≤140 kg.
