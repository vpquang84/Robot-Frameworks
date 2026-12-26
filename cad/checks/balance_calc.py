"""Whole-robot mass / CoG budget (post-P4, pre-P5 balance layout).

Datasheet/anchor masses used where available:
  - 86 mm BLDC 400 W, 24 V: 2.9 kg each (Alibaba S86BLS90-430 gross weight;
    range 1.8-3.0 kg across 86 mm 400-500 W listings).
  - 24 V 1000 N, 120 mm, IP65 linear actuator: 1.2 kg (compact listings
    0.53 kg; industrial 1-8 kg; 1.2 kg used for the selected size).
  - 8S LFP 100 Ah IP67 pack: 23.0 kg (LiTech LP8S1P100A100AF005; Tycorun
    TC-24100; Invicta Xero; 23 kg class).
  - IP67 aluminium control box + drivers/computer: 8.0 kg total (empty
    400x300x150 aluminium box ~3 kg; internals/connectors ~5 kg).
  - 180x60x36 rubber track: 18.5 kg each (listings 16.2-21.3 kg; budget mid).
The track-unit non-track parts, chassis, drive motors and harness are
engineering estimates, not supplier datasheets; replace as BOM matures.
"""

G = 9.81

# name, mass kg, CoG x, y, z (mm)
COMPONENTS = [
    ("Tracks + track units (2)", 65.2, -20.0, 0.0, 95.0),
    ("Drive motors/5GU/brakes (2)", 8.0, -80.0, 0.0, 160.0),
    ("Chassis frame/skid/fasteners", 27.0, -20.0, 0.0, 210.0),
    ("Right battery tray (3 mm steel)", 3.4, 225.0, -252.5, 251.5),
    ("P3 rear deck (datasheet motors/actuator)", 38.329, -636.2, 53.1, 184.7),
    ("P4 left arm (datasheet motor + spring)", 20.845, -654.9, 524.2, 169.4),
    ("Battery 8S LFP 100 Ah IP67", 23.0, 235.0, -240.0, 363.0),
    ("IP67 control box + electronics", 8.0, -180.0, -270.0, 328.0),
    ("P5 LiDAR/RTK mast + guard/caps", 6.0, 300.0, 0.0, 550.0),
    ("Harness / connectors", 3.0, -50.0, 0.0, 220.0),
]


def solve(ballast=8.0):
    vals = list(COMPONENTS)
    if ballast:
        # thin steel strip on the right edge above the right track/tray:
        # 400 x 25 x 102 mm = 1.02 L, 7.85 kg/L ~ 8.0 kg
        vals.append(("Right ballast strip 400x25x102", ballast, 175.0, -372.5, 304.0))
    m = sum(v[1] for v in vals)
    x = sum(v[1] * v[2] for v in vals) / m
    y = sum(v[1] * v[3] for v in vals) / m
    z = sum(v[1] * v[4] for v in vals) / m
    return vals, m, (x, y, z)


if __name__ == "__main__":
    vals, m0, c0 = solve(0.0)
    print("=== without ballast ===")
    for v in vals:
        print(f"  {v[0]:46s} {v[1]:6.2f} kg  CoG ({v[2]:7.1f}, {v[3]:7.1f}, {v[4]:6.1f}) mm")
    print(f"  TOTAL {m0:.2f} kg  CoG ({c0[0]:.1f}, {c0[1]:.1f}, {c0[2]:.1f}) mm")
    print("\n=== with 8 kg right ballast ===")
    vals, m, c = solve(8.0)
    for v in vals:
        print(f"  {v[0]:46s} {v[1]:6.2f} kg  CoG ({v[2]:7.1f}, {v[3]:7.1f}, {v[4]:6.1f}) mm")
    print(f"  TOTAL {m:.2f} kg  CoG ({c[0]:.1f}, {c[1]:.1f}, {c[2]:.1f}) mm")
    print(f"  Static left/right track load split (gauge 590 mm): "
          f"{50 + 100*c[1]/590:.1f}% left / {50 - 100*c[1]/590:.1f}% right")
    print("  NOTE: with datasheet masses the machine is far above the 95-105 kg target; "
          "tracks, P3/P4 and battery dominate. Balance is achieved only because the "
          "heavy battery/electronics are moved right; total mass needs a design decision.")
