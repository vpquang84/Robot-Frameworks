# P6 modal screening & weld/doubler note at peak (217; −330; 232)

## Modal / 50 Hz screening — preliminary, NOT a modal FEA

The CAD `fea` study used here is **linear static only**; it has no eigenfrequency/modal solver.
Therefore a modal FEA around 50 Hz has **not** been run. The following is a hand-screening only
to set the requirement for the modal study:

- Cutting speed: P3/P4 BLDC 3,000 rpm = **50 Hz** shaft; a two-blade swing cutter gives a
  **100 Hz** blade-pass excitation.
- Bare side rail RHS 55×40×1.5 steel, 1 m span, 2.17 kg/m, I≈7.4e4 mm⁴: simply-supported
  first bending estimate ≈ **130 Hz** (fixed-fixed higher). This is **not** the assembled chassis
  mode: battery 23 kg, box 6.4 kg, P3 deck 24 kg and P4 12 kg on the rails/mounts will lower
  modes substantially, and P3's four-bar/actuator adds a deck-bounce mode.
- Cradle ribs (5×30 mm, 250 mm cantilever, 10 ribs) are expected to be relatively stiff, but
  local rib modes/pedestal modes must be included in the modal model.
- Required modal acceptance before production: obtain first ~10 modes for P6 chassis with
  **P3/P4 masses and realistic mounts**, including deck bounce/torsion; avoid 50 Hz and 100 Hz
  within ±20% (or demonstrate damping/isolation). None of this is verified yet.

## Weld / doubler detail at FEA peak

- Peak location: (217; −330; 232) mm at the battery-cradle rib root on the **right side rail**
  (inboard wall at Y=−330), where the 5 mm rib meets the side rail.
- Detail already in CAD: each rib has two **3.5 mm root doubler plates** (X±2.5…6 mm,
  Y −330…−318, Z 202…232), making an effective ~12 mm thick root over the first 12 mm from the
  rail; 20 doublers total (10 ribs). The 2 mm cradle plate and the 5 mm rib are also continuous
  to the rail.
- Fabrication recommendation: TIG weld continuous **3 mm fillet** both sides (do not run a 5 mm
  fillet on the 1.5 mm side-rail wall), add a **weld pad/local thickening of the side-rail wall**
  to ≥2.5–3 mm at each rib root (not yet in the 1.5 mm RHS model), grind weld toes smooth, no
  undercut, inspect root/fusion; consider full-penetration rib-to-rail detail after a weld trial.
- FEA treats the welded root as perfectly bonded. Actual weld-toe fatigue and the 1.5 mm wall
  heat-affected zone are not modelled; the 90.68 MPa peak at 3g must be checked with a local
  notch/FAT assessment. This weld detail is an open production-gate item.
