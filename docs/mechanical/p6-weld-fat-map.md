# P6 chassis — weld/FAT map for the 10 × 3 mm weld pads

Model `p6_chassis_thin` (ID `e880e7d4-e288-5031-be6c-bca1b5813f64`), 50 parts.
Each weld pad carries the CAD label suffix **`__WELD_FAT80_fillet3mm`** so it is
traceable in the assembly leaf list and BOM.

## Weld symbol / class

- Symbol: fillet weld, **3 mm leg**, TIG, continuous around the pad perimeter where it
  meets the 1.5 mm side-rail wall; weld pad is already 3 mm thick on the rail.
- Class: **FAT 80** (conservative welded-detail class at 2×10^6 cycles) — subject to
  notch/FAT assessment and weld-coupon test before production release.
- NDT: 100% visual + dye-penetrant on the pad/rail root; no undercut, no burn-through;
  grind weld toes flush/smooth; root penetration verified on a test coupon.
- FEA 3g post-pad (6 mm mesh): 90.43 MPa peak at (223; −330; 232), SF 2.764 — **static
  strength only; it does not prove FAT 80 fatigue life**. The 90.7 MPa nominal peak
  must not be assumed to be the actual cyclic stress range.

## Pad schedule

All pads: X width 12 mm (XC ±6), Y −330…−327 (3 mm), Z 202…232 (30 mm), SS400/steel.
They sit between the 1.5 mm right side-rail wall (Y −330) and the 5 mm ribs/doublers.

| # | CAD leaf label | X centre (mm) | Y range (mm) | Z range (mm) | FAT |
|---:|---|---:|---|---|---:|
| 1 | `battery_rib_weld_pad_1__WELD_FAT80_fillet3mm` | −80 | −330…−327 | 202…232 | FAT 80 |
| 2 | `battery_rib_weld_pad_2__WELD_FAT80_fillet3mm` | +20 | −330…−327 | 202…232 | FAT 80 |
| 3 | `battery_rib_weld_pad_3__WELD_FAT80_fillet3mm` | +120 | −330…−327 | 202…232 | FAT 80 |
| 4 | `battery_rib_weld_pad_4__WELD_FAT80_fillet3mm` | +220 | −330…−327 | 202…232 | FAT 80 |
| 5 | `battery_rib_weld_pad_5__WELD_FAT80_fillet3mm` | +320 | −330…−327 | 202…232 | FAT 80 |
| 6 | `battery_rib_weld_pad_6__WELD_FAT80_fillet3mm` | +410 | −330…−327 | 202…232 | FAT 80 |
| 7 | `control_rib_weld_pad_1__WELD_FAT80_fillet3mm` | −445 | −330…−327 | 202…232 | FAT 80 |
| 8 | `control_rib_weld_pad_2__WELD_FAT80_fillet3mm` | −355 | −330…−327 | 202…232 | FAT 80 |
| 9 | `control_rib_weld_pad_3__WELD_FAT80_fillet3mm` | −265 | −330…−327 | 202…232 | FAT 80 |
| 10 | `control_rib_weld_pad_4__WELD_FAT80_fillet3mm` | −190 | −330…−327 | 202…232 | FAT 80 |
