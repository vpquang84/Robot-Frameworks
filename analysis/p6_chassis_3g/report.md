# FEA P6 thin-walled chassis + cradles (Priority 1)

## Study

- Geometry: `cad/exports/P6_chassis_thin_fused.step` (one fused weldment; 20 source parts:
  two side rails RHS 55×40×1.5 mm, front/rear crossmembers RHS 30×40×1.5 mm, four mower-mount
  members, two cradle plates 2 mm, and 10 transverse cantilever ribs 5 mm thick × 30 mm tall).
- Material: SS400, E = 200,000 MPa, ν = 0.30, yield = 250 MPa, ρ = 7.85e-9 t/mm³.
- Fixtures: outer side faces of both side rails (Y = ±385 mm) fixed — an idealisation of track
  support.
- Loads: 3g vertical steady load:
  - battery 23 kg: 23 × 9.81 × 3 = **676.89 N**, shared over 6 battery-cradle ribs;
  - control box 4.5 kg: 4.5 × 9.81 × 3 = **132.435 N**, shared over 4 control-cradle ribs;
  - total **809.325 N**; reactions balance 809.325 N.
- Mesh: 6 mm, **141,015 C3D10 tetrahedra, 284,001 nodes, 852,003 DOF**.
- Solver: CalculiX 2.23, 129.2 s (meshing 39.5 s). No finer solve (DOF limit for refinement).
- Study file: `analysis/p6_chassis_3g.json`; result: `result.json`.

## Results (final redesigned cradle)

| Metric | Value |
|---|---:|
| Peak von Mises (nodal) | **156.10 MPa** at (222.5, −330, 232) mm — rib root at right side rail |
| Yield / safety factor | 250 MPa / **1.601** |
| Max displacement | **0.315 mm** at (322.5, −80, 232) mm |
| Stress check | close (ratio 0.625 against yield; warning `low_margin` for the 2× margin target) |
| Yield? | no yield at 3g; `ok: true` with `low_margin` warning |

The first concept (two longitudinal + cross ribs per cradle, 4 mm) **failed**: 452.4 MPa peak at
(−115, −329, 202) mm (cradle-to-side-rail corner), safety factor 0.552, displacement 15.4 mm at 3g.
It was replaced with six battery-cradle and four control-cradle **transverse cantilever ribs**
welded to the right side rail. With 4 mm ribs the result was 185.45 MPa / SF 1.348 / 0.345 mm;
increasing the ribs to **5 mm** gives the final 156.10 MPa / SF 1.601 / 0.315 mm (chassis CAD
13.9 kg, within the 14 kg budget).

## Interpretation and limits

- At 3g the current chassis **holds below yield** but has only **1.60× margin**, less than the
  project's 2× target. It is **not yet a production sign-off**.
- The 6 mm mesh is coarse for 1.5–5 mm walls; the peak sits at a sharp rib-to-side-rail root
  (weld root), which can be a stress concentration. A refined local mesh/fillet/gusset is needed.
- This is a **linear static** study. Fatigue, impact, vibration, buckling and real bolted/welded
  joint behaviour are **not** covered; 3g is a steady-load surrogate, not an impact or fatigue test.
- Fixtures fix the outer side faces of the side rails; actual track/suspension compliance and the
  P3/P4 mounted masses are not modelled. Chassis self-weight is not included in the load cases
  (the study loads only the battery and control box); gravity should be added in the next run.
- Suggested next iteration: the 14 kg budget is nearly used (13.9 kg); free ~0.3–0.5 kg by
  lightening the mower-mount blocks/side rails, then add small triangular gussets/fillets at the
  rib-to-side-rail roots (or local root doublers), re-run with a local finer mesh and gravity
  included; verify safety factor ≥2 at 3g and check fatigue separately.

## Files

- `result.json`, `result.vtu`, `result.glb`, `stress.png`, `displacement.png`
- `analysis/p6_chassis_3g.json` — study
- `cad/exports/P6_chassis_thin_fused.step` — FEA geometry
