# P3 light — rear cutter deck, 1 BLDC driving 2 spindles

Model `p3_light` ID `ec931b56-a3b6-5dd9-9b1a-d0fe5aee658f` — 35 part, 0 self-interference.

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
| CAD mass | **16.03 kg** (SS304 7.03, steel 8.95, rubber 0.057) |
| BOM with datasheet motor/spring adjustment (+0.69) | **16.72 kg** ≤24 kg |
| CAD CoG | (-663.7; 0.0; 149.7) mm |
| BOM CoG | (-660.4; 0.0; 155.9) mm |
| Bounds | 311.5 × 600 × 291 mm, X -841.5…-530, Y ±300, Z 47…338 |

Main parts: 2.5 mm SS304 deck top (with two Ø40 shaft holes); 1.5 mm skirts/lips;
two Ø300×3 mm discs + 4 swing blades; steel spindle housings (r32/bore9) and shafts (r8);
3 steel pulleys (R30, 16 mm tall); central motor envelope; 2 mm belt guard; four guard posts;
four motor-mount posts; two rubber belt loops; four deck hangers.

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
