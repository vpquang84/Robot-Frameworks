"""P6 (~140 kg configuration) BOM, balance, traction and CAD-part audit.

Writes:
  bom/p6_cad_part_masses.csv
  bom/p6_bom_mass_budget.csv
  bom/p6_balance_check.csv
  bom/p6_traction_check.csv
"""

import csv
import math
from pathlib import Path

from p6_robot import p6_robot

OUT = Path("bom")
OUT.mkdir(exist_ok=True)
G = 9.81


def leaves(shape, prefix=""):
    for c in getattr(shape, "children", []):
        lab = getattr(c, "label", "") or ""
        path = prefix + "/" + lab if prefix else "/" + lab
        if getattr(c, "children", []):
            yield from leaves(c, path)
        else:
            yield path, c


def export_parts():
    h = p6_robot()
    rows = []
    alu = 0
    for path, p in leaves(h.shape):
        lab = getattr(p, "label", "") or path.split("/")[-1]
        mat = getattr(p, "material", None)
        matname = getattr(mat, "name", "NONE") if mat is not None else "NONE"
        if matname == "Alu_G6061_T6":
            alu += 1
        try:
            m = f"{p.mass()/1000:.4f}" if mat is not None else ""
        except Exception:
            m = ""
        note = "CAD envelope / BOM target" if not m else "CAD material mass (envelope, not BOM target)"
        rows.append({"path": path, "part": lab, "material": matname, "cad_mass_kg": m, "note": note})
    with (OUT / "p6_cad_part_masses.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["path", "part", "material", "cad_mass_kg", "note"])
        w.writeheader(); w.writerows(rows)
    print(f"p6 CAD leaf parts: {len(rows)}; aluminium leaves remaining: {alu}")


# target P6 components: name, mass kg, x, y, z (mm)
TARGET = [
    ("Rubber tracks 180x60x36 (2)", 37.0, -20.0, 0.0, 95.0),
    ("Track units (2, light steel/POM + scraper, 2x4.473)", 8.946, -90.5, 0.0, 81.0),
    ("Drive motors 2x250W + 5GU + E-brake", 6.0, -80.0, 0.0, 160.0),
    ("P6 thin chassis + weld pads + side cradles (CAD actual)", 12.676, -51.3, -105.3, 213.6),
    ("P3 light fixed deck + belt tensioners (CAD 16.19 + motor 0.688)", 16.882, -659.9, 0.0, 155.8),
    ("P4 left arm light (CAD 10.37 + motor/spring 11.2)", 11.2, -649.1, 526.8, 189.6),
    ("Battery 8S LFP 100Ah IP67", 23.0, 155.0, -205.0, 342.0),
    ("3D ASA/PETG box + gasket stops/baffles/gland + cooling + electronics (re-estimated)", 6.47, -320.0, -205.0, 344.0),
    ("Sensor/guard + harness (steel)", 4.0, 250.0, 0.0, 450.0),
    ("Fasteners/threadlock (separate BOM)", 0.9, 0.0, 0.0, 200.0),
    ("Misc seals/inserts/consumables (ex-fasteners)", 0.6, 0.0, 0.0, 200.0),
]


def export_balance():
    m = sum(v[1] for v in TARGET)
    x = sum(v[1] * v[2] for v in TARGET) / m
    y = sum(v[1] * v[3] for v in TARGET) / m
    z = sum(v[1] * v[4] for v in TARGET) / m
    rows = [{"component": v[0], "mass_kg": v[1], "x_mm": v[2], "y_mm": v[3], "z_mm": v[4]}
            for v in TARGET]
    with (OUT / "p6_balance_check.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["component", "mass_kg", "x_mm", "y_mm", "z_mm"])
        w.writeheader(); w.writerows(rows)
        w.writerow({"component": "TOTAL", "mass_kg": round(m, 3),
                    "x_mm": round(x, 2), "y_mm": round(y, 2), "z_mm": round(z, 2)})
    print(f"P6 target mass {m:.2f} kg, CoG ({x:.1f}, {y:.1f}, {z:.1f}) mm")
    print(f"  left/right static load split (gauge 590): {50 + 100*y/590:.2f}% / {50 - 100*y/590:.2f}%")
    return m, x, y, z


def export_traction():
    m = sum(v[1] for v in TARGET)
    mg = m * G
    area = 2 * 0.18 * 0.8
    pressure = mg / area / 1000.0
    mu_lo, mu_hi = 0.35, 0.50
    rows = [
        ("Mass", m, "kg", "target"),
        ("Weight", mg, "N", "m*g"),
        ("Track contact area (2 x 0.18 x 0.8 m)", area, "m2", "180 mm rubber track, 0.8 m contact"),
        ("Ground pressure", pressure, "kPa", "user reference ~4.77 kPa"),
        ("Max traction mu=0.35", mu_lo * mg, "N", "wet mud/grass lower bound"),
        ("Max traction mu=0.50", mu_hi * mg, "N", "grass/hard soil upper bound"),
    ]
    for deg in (10, 15):
        grade = mg * math.sin(math.radians(deg))
        rolling = 0.08 * mg
        cut = 60.0
        demand = grade + rolling + cut
        brake_total = grade
        brake_each = brake_total / 2.0
        torque = brake_each * 0.0877
        rows += [
            (f"Slope {deg} deg: grade + rolling + cut", demand, "N", f"grade {grade:.1f}, rolling {rolling:.1f}, cut {cut:.0f}"),
            (f"Brake hold {deg} deg: force per track", brake_each, "N", "static hold"),
            (f"Brake hold {deg} deg: sprocket torque per track", torque, "N.m", "r=0.0877 m; E-brake >=1.5-2x"),
        ]
    with (OUT / "p6_traction_check.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["item", "value", "unit", "note"]); w.writerows(rows)
    for r in rows:
        print(f"  {r[0]}: {r[1]:.2f} {r[2]} ({r[3]})")


def export_bom():
    rows = [
        ("P1", "Rubber track 180x60x36", 2, 18.5, 37.0, "Listing range 16.2-21.3 kg/pc; budget 18.5"),
        ("P1", "Track unit structural/running gear (light steel/POM + relief/scraper, excl. rubber track)", 2, 4.473, 8.946, "CAD actual 4.473 kg/unit; 17 parts; 2 mm SS304 plates, relieved steel sprocket, POM idler/road wheels, POM scraper"),
        ("P1", "Drive motor 250W + 5GU 1/50 + E-brake", 2, 3.0, 6.0, "Target 3 kg/unit; verify datasheet/brake torque"),
        ("P2", "P6 chassis + right-side battery/control cradles", 1, 12.63, 12.63, "CAD actual thin-walled steel; 40 parts; no mid crossmember/old tray"),
        ("P3", "P3 light fixed deck: 1 BLDC + 2 discs Ø300 (20 mm overlap), 2 belts + tensioner/idlers, steel deck", 1, 16.88, 16.88, "CAD 16.19 kg + datasheet motor/spring adjustment 0.69 = 16.88; fixed deck (no lift/actuator/anti-scalp)"),
        ("P4", "Left arm light: steel, Ø12 pin, 20 mm release, guard/roller", 1, 11.2, 11.2, "CAD 10.37 kg + datasheet motor/spring 0.83 = 11.2; <=12 target"),
        ("Battery", "8S LFP 100Ah IP67 pack", 1, 23.0, 23.0, "Datasheet class 23 kg; 520x240x220"),
        ("Control", "3D-printed ASA/PETG box + compression stops, baffles, gland + cooling + electronics", 1, 6.47, 6.47, "Re-estimated: steel 2.98 + PETG shell/stops 1.26 + fans 0.18 + electronics ~2.0 + gland/baffles ~0.05"),
        ("P5", "LiDAR/RTK/guard + harness/connectors (steel)", 1, 4.0, 4.0, "Target; no aluminium; P5 geometry envelope reused"),
        ("Fasteners", "Fasteners, threadlock, locknuts, POM mount screws (separate BOM)", 1, 0.9, 0.9, "See bom/p6_fasteners_threadlock.csv"),
        ("Misc", "Seals, inserts, cable gland, consumables (ex-fasteners)", 1, 0.6, 0.6, "Allowance"),
    ]
    with (OUT / "p6_bom_mass_budget.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["assembly", "item", "qty", "unit_mass_kg", "total_mass_kg", "basis"])
        w.writerows(rows)
        w.writerow(["TOTAL", "P6 robot (no ballast)", "", "", f"{sum(r[4] for r in rows):.1f}", ""])


if __name__ == "__main__":
    export_parts()
    export_bom()
    export_balance()
    export_traction()
