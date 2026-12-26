"""Export per-part CAD masses and the datasheet/BOM mass audit as CSV.

Run: $env:PYTHONPATH = "$PWD\\cad\\parts;$PWD\\cad\\assemblies"; cad run cad/checks/export_mass_audit.py
The per-part CAD masses are material masses of the current envelopes; purchased
items with temporary steel shells are flagged in the note column.
"""

import csv
from pathlib import Path

from p5_dock_sensors import p5_robot

OUT = Path("bom")
OUT.mkdir(exist_ok=True)


def leaves(shape, prefix=""):
    for child in getattr(shape, "children", []):
        label = getattr(child, "label", "") or ""
        path = prefix + "/" + label if prefix else "/" + label
        kids = getattr(child, "children", [])
        if kids:
            yield from leaves(child, path)
        else:
            yield path, child


def note_for(label, material_name):
    low = label.lower()
    if "mower_motor_body" in low or "mower_motor_flange" in low or "mower_motor_shaft" in low:
        return "TEMP CAD motor envelope; replace total motor with datasheet 2.9 kg"
    if "linear_actuator" in low:
        return "TEMP CAD actuator envelope; replace with datasheet ~1.2 kg"
    if "torsion_spring_turn" in low:
        return "TEMP tiny CAD coil; replace with real spring ~0.15 kg"
    if material_name == "NONE":
        return "No CAD material (not weighed); BOM estimate in mass_audit_key_items.csv"
    return "CAD material mass as modeled"


def main():
    h = p5_robot()
    rows = []
    for path, part in leaves(h.shape):
        label = getattr(part, "label", "") or path.split("/")[-1]
        mat = getattr(part, "material", None)
        mat_name = getattr(mat, "name", "NONE") if mat is not None else "NONE"
        try:
            mass = part.mass() / 1000.0 if mat is not None else ""
        except Exception:
            mass = ""
        rows.append({
            "path": path,
            "part": label,
            "material": mat_name,
            "cad_mass_kg": f"{mass:.4f}" if isinstance(mass, float) else "",
            "note": note_for(label, mat_name),
        })
    with (OUT / "cad_part_masses_p5.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["path", "part", "material", "cad_mass_kg", "note"])
        w.writeheader()
        w.writerows(rows)

    # New configuration precheck: no aluminium for main structure/housing.
    # Scale each Alu_G6061_T6 leaf to steel density at the same geometry
    # (7.85 / 2.70 = 2.9074; SS304 is slightly denser at 7.93).
    steel_ratio = 7.85 / 2.70
    no_alu_rows = []
    alu_total = 0.0
    alu_leaves = 0
    for r in rows:
        out = dict(r)
        if r["material"] == "Alu_G6061_T6" and r["cad_mass_kg"]:
            m = float(r["cad_mass_kg"])
            alu_total += m
            alu_leaves += 1
            out["steel_equivalent_kg"] = f"{m * steel_ratio:.4f}"
            out["policy"] = "ALUMINIUM FORBIDDEN: replace with SS400/304, same geometry; re-optimise thickness/ribs"
        else:
            out["steel_equivalent_kg"] = r["cad_mass_kg"]
            out["policy"] = "not aluminium" if r["cad_mass_kg"] else "not weighed"
        no_alu_rows.append(out)
    with (OUT / "cad_part_masses_90kg_no_alu.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["path", "part", "material", "cad_mass_kg", "steel_equivalent_kg", "policy", "note"])
        w.writeheader()
        w.writerows(no_alu_rows)

    key_items = [
        ("P3 mower BLDC left", "P3", "mower_motor_flange_left+body_left+shaft_left", 2.212, 2.9,
         "Datasheet/listing 86 mm 400 W = 2.9 kg; CAD is hollow steel envelope"),
        ("P3 mower BLDC right", "P3", "mower_motor_flange_right+body_right+shaft_right", 2.212, 2.9,
         "Datasheet/listing 86 mm 400 W = 2.9 kg"),
        ("P4 mower BLDC", "P4", "mower_motor_flange+body+shaft", 2.212, 2.9,
         "Datasheet/listing 86 mm 400 W = 2.9 kg"),
        ("P3 linear actuator", "P3", "linear_actuator_24v", 1.951, 1.2,
         "CAD steel envelope; selected 24 V 1000 N actuator ~1.2 kg"),
        ("P4 torsion spring", "P4", "torsion_spring_turn_1..5", 0.0089, 0.15,
         "CAD 5 tiny tori; real spring mass/rate to be selected"),
        ("Battery 8S LFP 100 Ah IP67", "P5 balance", "battery_pack_8s_100ah_ip67 (no material)", 0.0, 23.0,
         "23 kg class IP67 24 V 100 Ah LiFePO4 pack"),
        ("Control box IP67 + drivers/PC", "P5 balance", "control_box_ip67_drivers_pc (no material)", 0.0, 8.0,
         "Empty aluminium box ~3 kg + internals/connectors ~5 kg"),
        ("Control box 3D printed ASA/PETG (new config)", "P6 precheck", "not yet modelled", 0.0, 5.8,
         "ASA/PETG printed shell + inserts/gasket/fasteners + drivers/PC + fan/duct/cold plate; target 5.5-6.5 kg"),
        ("Tracks 180x60x36 (2 pcs)", "P1", "track_belt (no material)", 0.0, 37.0,
         "18.5 kg/pc budget; listings 16.2-21.3 kg/pc"),
        ("Track units excl. rubber track (2)", "P1", "frames/sprockets/idlers/road wheels", 0.0, 28.2,
         "Engineering estimate; CAD solids are not realistic weights"),
        ("Drive motors/5GU/brakes (2)", "P1/P2", "not modelled", 0.0, 8.0,
         "Engineering estimate; need datasheet"),
        ("Chassis frame/old tray/skid/fasteners", "P2", "chassis_frame (no material)", 0.0, 27.0,
         "Engineering estimate; solid CAD envelope not used as weight"),
        ("P3 deck top plate", "P3", "deck_top_plate", 8.393, 8.393,
         "CAD stainless 304 mass; candidate for aluminium/lightening"),
        ("P3 belt guard", "P3", "belt_guard", 3.044, 3.044,
         "CAD stainless 304 mass; candidate for aluminium"),
        ("P3 actuator tower total", "P3", "actuator_tower_plate+post+bridge", 4.611, 4.611,
         "CAD stainless 304 mass; candidate for aluminium"),
        ("P3 cutting discs (2)", "P3", "cutting_disc_left+right", 5.488, 5.488,
         "CAD steel 5 mm discs; 3 mm candidate saves ~2.2 kg"),
        ("P4 trunk guard top plate", "P4", "trunk_guard_top_plate", 5.715, 5.715,
         "CAD stainless 304; lightening/aluminium candidate"),
        ("P4 arm", "P4", "left_root_arm", 2.666, 2.666,
         "CAD steel arm + boss; aluminium/lightening candidate"),
        ("P5 sensor/guard", "P5", "lidar/rtk/guard/rain cap group", 0.0, 6.0,
         "CAD material mass partly aluminium; 6 kg BOM estimate"),
        ("Right battery tray", "P5", "right_battery_tray", 3.411, 3.4,
         "CAD steel 3 mm; matches BOM"),
        ("Right ballast (to remove)", "P5", "right_ballast_8kg", 7.956, 8.0,
         "Budget item to delete for target 70-80 kg"),
    ]
    with (OUT / "mass_audit_key_items.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["item", "assembly", "cad_part(s)", "cad_mass_kg", "bom_or_datasheet_kg", "basis"])
        w.writerows(key_items)

    targets = [
        ("Tracks + track units (2)", 65.2, 20.0, 45.2, "T1: lighter/smaller track class + aluminium frames / hollow wheels", "T1 mandatory"),
        ("Drive motors/5GU/brakes (2)", 8.0, 5.0, 3.0, "lighter 250 W/gearbox/brake selection", ""),
        ("Chassis + old tray + new tray", 30.4, 11.0, 19.4, "aluminium/optimised steel frame, delete old tray, integrated mounting", ""),
        ("P3 rear deck", 38.329, 14.0, 24.329, "T3: one BLDC for two spindles, aluminium deck/guards, 3 mm discs, lighter actuator tower", "T3 mandatory"),
        ("P4 left arm", 20.845, 6.0, 14.845, "T3: aluminium arm/guard, lighter carrier/guard, 3 mm disc", "T3 mandatory"),
        ("Battery 8S 100 Ah IP67", 23.0, 14.0, 9.0, "T2: lighter/higher-energy or reduced-capacity pack, low/in-frame central-right", "T2 mandatory"),
        ("Control box IP67 + electronics", 8.0, 4.0, 4.0, "compact IP67 enclosure, integrated controller/computer", ""),
        ("P5 sensor/guard", 6.0, 2.5, 3.5, "light LiDAR/RTK support, thinner guard, no large front plate", ""),
        ("Harness/connectors", 3.0, 1.5, 1.5, "shorter harness/CAN, integrated connectors", ""),
        ("Misc fasteners", 0.0, 2.0, -2.0, "allowance", ""),
        ("TOTAL (no ballast)", 202.77, 80.0, 122.77, "stretch 80 kg budget: only with T1+T2+T3", ""),
        ("Right ballast 8 kg", 8.0, 0.0, 8.0, "deleted per new target", ""),
    ]
    with (OUT / "mass_reduction_targets.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["subsystem", "current_kg", "target80_kg", "cut_kg", "action", "tradeoff"])
        w.writerows(targets)

    print(f"wrote {len(rows)} leaf parts to bom/cad_part_masses_p5.csv")
    print(f"aluminium leaves: {alu_leaves}, CAD {alu_total:.3f} kg; steel-equivalent penalty at same geometry "
          f"{alu_total * (steel_ratio - 1.0):.2f} kg")
    print("wrote bom/cad_part_masses_90kg_no_alu.csv")
    print("wrote bom/mass_audit_key_items.csv and bom/mass_reduction_targets.csv")


if __name__ == "__main__":
    main()
