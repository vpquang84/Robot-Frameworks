# P3 light — rear cutter deck, 1 BLDC driving 2 spindles

Model `p3_light` ID `ec931b56-a3b6-5dd9-9b1a-d0fe5aee658f` — **43 part**, 0 self-interference
(belt tensioner/idler assemblies added).

## Status / scope

- **Fixed-deck variant**: the original P3 four-bar lift, linear actuator, actuator tower and
  anti-scalp wheels are **not included**. Deck is hung by four 3 mm hangers from the P6 rear
  mower-mount arms. If lift is still required, a separate P3-lift design is needed and will
  increase mass/height.
- Kept: two Ø300 discs at X=-690, Y=±140 (280 mm centres → 20 mm plan overlap), 3 mm thick,
  Z centres 60/65 mm (5 mm Z stagger so the overlapping discs do not collide).
- One BLDC at (-585, 0), 24 V 400–500 W class; two open belts from the central motor pulley
  to the two spindle pulleys. No aluminium; SS304 deck/skirts/guard, mild steel rotating parts,
  rubber belts.

## CAD mass / CoG

| Item | Value |
|---|---:|
| CAD mass | **16.19 kg** (with tensioners; 43 part) |
| BOM with datasheet motor/spring adjustment (+0.69) | **16.88 kg** ≤24 kg |
| CAD CoG | (-663.1; 0.0; 149.7) mm |
| BOM CoG | (-659.9; 0.0; 155.8) mm |
| Bounds | 311.5 × 600 × 291 mm, X -841.5…-530, Y ±300, Z 47…338 |

Main parts: 2.5 mm SS304 deck top (with two Ø40 shaft holes); 1.5 mm skirts/lips;
two Ø300×3 mm discs + 4 swing blades; steel spindle housings (r32/bore9) and shafts (r8);
3 steel pulleys (R30, 16 mm tall); central motor envelope; 2 mm belt guard; four guard posts;
four motor-mount posts; two rubber belt loops; four deck hangers.

## Belt tensioner / idler (one per belt, 8 new parts)

- Each belt is tensioned on its outer face at the belt midpoint (motor −585,0 → spindle
  −690,±140; midpoint −637.5,±70; outward normal 0.8,±0.6). Idler centre is 54 mm from the
  belt centreline (belt outer R36 + idler R18) → **(−594.3; ±102.4)** mm.
- Each idler is a **POM wheel R18 × 12 mm**, bore R5, on a **steel stud R4.5** carried by a
  **steel tensioner arm** (76.5 mm pivot-to-idler, 18 mm wide, 4 mm thick, Z 141…145);
  pivot bolt M5 at (−650; ±50). The right idler is higher (Z 206…218) to suit its belt
  plane and passes through an R20 clearance hole in the 2 mm belt guard; the left idler is
  Z 198…210 below the guard.
- The shop drawing shall show a **slotted pivot/adjuster tab: M5 slot ±3 mm** for belt
  tension adjustment (CAD has the round pivot + arm; the slot is a fabrication note).
- Check belt contact: idler R18 is tangent to belt outer face at midpoint; no CAD overlap.

## Drive / belt / thermal preliminary check

- Cutting speed at 3,000 rpm: π × 0.300 × 50 = **47.1 m/s**.
- One 450 W class motor at 3,000 rpm: T ≈ 450/(2π·50) = **1.43 N·m** total; each belt/spindle
  receives about 0.72 N·m if load shares equally. At R30 pulley: belt speed 9.42 m/s, tangential
  force ≈24 N per belt.
- Motor/spindle centres: sqrt(105² + 140²) = **175 mm**; with two R30 pulleys, approximate belt
  pitch length = 2×175 + π×60 ≈ **539 mm** (select standard 5M/540 belt; verify with supplier).
  The two belt loops sit at Z 202–208 and 209–215 on a 16 mm tall motor pulley (two grooves
  required). Check belt width/profile, tensioner and pulley key/flange.
- **Power/thermal risk:** one 450 W motor replaces two 400–500 W motors on the old deck, while
  cutting width stays 600 mm. Under full-width heavy grass the motor may be overloaded; continuous
  current, winding temperature, belt slip and blade inertia must be tested. If winding > ~80 °C or
  continuous current exceeds rating, options are: reduce cut width/forward speed, add a second
  motor, or add forced cooling/heatsink. No thermal test has been run; this is a preliminary
  calculation, not a thermal sign-off.
- Switching/ESC: 24 V, continuous current compatible with selected motor (≥~25–30 A class),
  regenerative energy from two 300 mm steel discs (inertia ~2×0.5×m×r²) must be handled.

## Files

- `cad/assemblies/p3_light.py`; export `cad/exports/P3_light.step` / `.stl`.
