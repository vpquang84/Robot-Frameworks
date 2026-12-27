"""Closed-loop gate check for P6 draft integration (no CAD edits, no gate closing).

Checks:
  1. baseline cad/ + cad/exports/ are byte-identical to eb1f63d (git diff empty);
  2. 4 physical-test CSV templates have one header line only (no fake measurements);
  3. HOLD / CLOSED status strings remain present;
  4. CAD interference checks return OK for baseline and integrated draft models.
Exit 0 only when all checks pass. It never writes CAD or test data.
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE = "eb1f63d"
CSVS = [
    "test-records/FRF_RUNUP_record_template.csv",
    "test-records/P3_THERMAL_BELT_ESC_record_template.csv",
    "test-records/IP67_BOX_record_template.csv",
    "test-records/TRACK_MUD_WEAR_record_template.csv",
]
MODELS = {
    "baseline_p6_robot": "1dd71836-ae33-519f-b86b-38218ee273d3",
    "baseline_p6_docked": "2fdf1fad-5be9-5ced-8a39-3c31f4a436a5",
    "underbody_mud_drainage_draft": "09d587f6-f3f7-5538-8c84-05d5a3dfb2ca",
    "p6_robot_full_3drafts": "0e740f46-6c21-5021-aafb-870bda03351a",
    "p6_docked_full_3drafts": "fcfb1ce2-0d7b-5558-8111-93228dc8dd5b",
    "p6_compact_dock_draft": "2906d626-03ac-5a6a-98f0-1d44fbea8a8a",
    "p6_docked_compact_draft": "9521cb17-2759-518c-bfef-128d4334b039",
    "p6_compact_post_dock_draft": "5f65ff85-0174-5840-ba0d-728ff0de795d",
    "p6_docked_post_dock_draft": "f161d3e0-8aaf-59b7-9402-7eb39f59c72c",
}


def run(args, timeout=300):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout)


def main():
    failures = []
    print("== P6 draft gate-check ==")
    r = run(["git", "diff", "--name-only", BASELINE, "--", "cad"])
    if r.returncode != 0 or r.stdout.strip():
        failures.append("baseline cad diff not empty: " + r.stdout.strip())
    else:
        print("PASS baseline cad/ diff vs %s is empty" % BASELINE)

    for rel in CSVS:
        path = os.path.join(ROOT, rel)
        with open(path, encoding="utf-8-sig") as f:
            lines = [ln for ln in f.read().splitlines() if ln.strip()]
        ok = (len(lines) == 1 and
              all(col in lines[0] for col in ("commit_sha", "part_id", "test_env",
                                               "torque_nm", "sensor_calib",
                                               "pass_fail_criteria", "benchmark_target")))
        if not ok:
            failures.append("CSV template missing/extra data or metadata: " + rel)
        else:
            print("PASS header-only CSV:", rel)

    gate_text = open(os.path.join(ROOT, "test-records", "GATE_STATUS.md"), encoding="utf-8").read()
    batch_text = open(os.path.join(ROOT, "production", "PROTOTYPE_BATCH_001.md"), encoding="utf-8").read()
    if "CLOSED" not in gate_text or "HOLD" not in gate_text:
        failures.append("GATE_STATUS missing CLOSED/HOLD")
    else:
        print("PASS Gate status remains CLOSED / HOLD")
    if "HOLD" not in batch_text and "CHỜ" not in batch_text:
        failures.append("prototype batch 001 not HOLD")
    else:
        print("PASS Prototype batch 001 remains HOLD")

    for name, model_id in MODELS.items():
        r = run(["cad", "model", "interference", model_id])
        out = (r.stdout or "") + (r.stderr or "")
        if r.returncode != 0 or "OK " not in out or "no two parts share volume" not in out:
            failures.append("interference check failed: %s (%s)" % (name, out.strip()[-300:]))
        else:
            print("PASS 0 interference:", name, model_id)

    if failures:
        print("FAIL (" + str(len(failures)) + ")")
        for f in failures:
            print(" -", f)
        return 1
    print("ALL CHECKS PASSED — gate remains CLOSED/HOLD (this is not a production release)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
