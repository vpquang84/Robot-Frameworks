# FEA P6 thin-walled chassis + cradles (Priority 1, final iteration)

## Study

- Geometry: `cad/exports/P6_chassis_thin_fused.step` (one fused weldment; 40 source parts:
  two side rails RHS 55×40×1.5 mm; front/rear crossmembers RHS 30×40×1.5 mm; four **hollow**
  mower-mount members (4 mm wall); two cradle plates 2 mm; 10 transverse cantilever ribs
  **5 mm thick × 30 mm tall** at 100 mm pitch; **20 root doubler plates** 3.5×12×30 mm at the
  rib-to-right-side-rail junctions).
- Material: SS400, E = 200,000 MPa, ν = 0.30, yield = 250 MPa, ρ = 7.85e-9 t/mm³.
- Fixtures: outer side faces of both side rails (Y = ±385 mm) fixed — an idealisation of track
  support.
- Loads: 3g vertical steady load:
  - battery 23 kg: 23 × 9.81 × 3 = **676.89 N**, shared over 6 battery-cradle rib top faces;
  - control box **6.4 kg (re-estimated actual)**: 6.4 × 9.81 × 3 = **188.352 N**, shared over 4
    control-cradle rib top faces (47.088 N each);
  - total **865.242 N**; reactions balance 865.242 N.
- Study file: `analysis/p6_chassis_3g_5p5mm_actual.json`; result:
  `analysis/p6_chassis_3g_5p5mm_actual/result.json`.

## Final result — 5.5 mm mesh (finer verification)

| Metric | Value |
|---|---:|
| Mesh | 5.5 mm — **168,972 C3D10 tets**, 341,795 nodes, 1,025,385 DOF |
| Solver | CalculiX 2.23; mesh 52.8 s, solve 130.6 s |
| Peak von Mises (nodal) | **90.68 MPa** at (217, −330, 232) mm — rib/doubler root at right side rail |
| Yield / safety factor | 250 MPa / **2.757** (passes the 2.0× target) |
| Max displacement | **0.248 mm** at (122.5, −80, 232) mm |
| Stress check | **passes** (ratio 0.363 against yield, margin 2.0) |

With the earlier 4.5 kg box load, 6 mm gave 90.89 MPa / SF 2.75 / 0.243 mm and 5.5 mm gave
90.96 MPa / SF 2.748 / 0.246 mm — <0.1% stress difference. With the actual 6.4 kg box load,
5.5 mm gives 90.68 MPa / SF 2.757 / 0.248 mm. A 5.0 mm attempt (204,318 tets) meshed but CalculiX
crashed; it was not used.

## Iteration history

1. Original concept: 2 longitudinal + cross ribs per cradle, 4 mm: **failed** at 3g — 452.4 MPa,
   SF 0.552, 15.4 mm.
2. Transverse cantilever ribs (10 ribs), 4 mm, no root doublers: 185.45 MPa, SF 1.348, 0.345 mm.
3. Transverse ribs 5 mm: 156.10 MPa, SF 1.601, 0.315 mm.
4. **Final:** 5 mm ribs + root doubler plates + hollow mower mounts: **90.68 MPa, SF 2.757,
   0.248 mm** at 5.5 mm mesh (6.4 kg box, 865.242 N). Chassis CAD mass **12.63 kg** (was 13.9 kg).

## Preliminary fatigue / vibration / impact screening (not a full assessment)

- Linear static scaling: 1g peak ≈ 30.2 MPa (SF ≈ 8.3); 3g peak 90.68 MPa (SF 2.757);
  5g steady surrogate ≈ 151.1 MPa (SF 1.65); first yield at ~8.3g. This shows the chassis has
  good yield margin at 3g and survives a 5g steady load without yield, but 5g has <2× margin.
- **Fatigue screening:** peak is at a welded rib/doubler root. Treating the 3g peak as a 91 MPa
  nominal stress range (conservative) is near a welded-joint FAT 80–100 category at ~2×10^6
  cycles; a pulsating 0→1g mower load is far below that. Actual weld toe stress concentration,
  surface finish and cycle count are not modelled — a proper notch/FAT-class fatigue assessment
  is required.
- **Vibration:** no modal analysis was run. The P3/P4 cutting discs operate at 3,000 rpm (50 Hz);
  chassis first modes and resonance risk must be checked by modal FEA/test; the 3g static result
  does not prove vibration safety.
- **Impact:** impact is not modelled. 5g steady equivalent is only a rough drop/braking surrogate;
  real impact loading, contact times and plastic deformation require transient/drop analysis.
- Fixtures fix the outer side faces of the rails; actual track/suspension compliance, P3/P4
  mounted mass, chassis self-weight and bolted/welded joint flexibility are not included.

## Files

- `analysis/p6_chassis_3g_5p5mm_actual/result.json`, `result.vtu`, `result.glb`, `stress.png`, `displacement.png`
- `analysis/p6_chassis_3g_5p5mm_actual.json` — study
- `cad/exports/P6_chassis_thin_fused.step` — FEA geometry
- `analysis/modal_and_weld_note.md` — hand modal screening (no modal solver in CAD fea) and weld/doubler detail at peak

## Post-weld-pad verification (final CAD, 50 parts)

After adding 10 local 3 mm weld pads at the 1.5 mm right side-rail roots, the fused geometry
(50 source parts, 12.68 kg) was re-solved at 6 mm mesh with the same 3g load (865.242 N):
**90.43 MPa peak at (223; −330; 232), SF = 2.764, max displacement 0.243 mm** — stress check passes.
Mesh: 144,313 tets / 291,733 nodes / 875,199 DOF; solve 92.5 s. This confirms the 3g SF ≥2
target is retained with the weld pads. A finer post-pad solve was not run (the earlier 5.5 mm
pre-pad run gave 90.68 MPa / SF 2.757; 5.0 mm crashed). Result: `analysis/p6_chassis_3g_postpad/result.json`.

**Post-FEA CAD change:** 10 local 3 mm weld pads were added on the 1.5 mm right side-rail wall at the
rib roots (CAD chassis now 50 parts / 12.68 kg). The FEA result above is for the 40-part geometry
before those pads; it has not been re-solved for the final padded geometry. The pads add material
and should not lower the static 3g margin, but this must be confirmed by a re-run before production.
