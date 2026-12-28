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
    "track_chassis_carrier_draft": "191ac170-ebc0-5ee9-aac7-ba3c4faa081f",
    "p6_robot_full_3drafts_with_carrier_draft": "d8ce61d6-38c1-54c7-bd58-5715376be7aa",
    "dock_post_mount_draft": "af74c0b7-b65c-5ac3-9a6f-ef64064f7459",
    "dock_wall_mount_draft": "3cf56645-8458-570a-ac14-9d9169fa55de",
    "dock_post_mount_with_dock_draft": "8fa1e728-d1df-5316-91f8-ef5648e4b995",
    "p6_docked_post_dock_with_post_mount_draft": "800e8093-d38e-5489-9b99-2f3c8e4b9f2e",
    "dock_wall_mount_with_dock_draft": "7ac13f87-4e3a-5c46-90ce-21215635c208",
    "p6_docked_post_dock_with_wall_mount_draft": "49db3788-45f3-5324-902f-3be52b9d7cc0",
    "robot_dock_interface_draft": "8594db11-2997-5fe3-ba55-840ce63d4561",
    "p6_robot_full_3drafts_with_robot_dock_interface_draft": "24290a3e-e536-5c7b-b488-725b5f27b0f7",
    "p6_robot_full_3drafts_with_carrier_and_receiver_draft": "157504ca-938e-5674-b4ac-2dac4fa508fa",
    "p6_docked_post_dock_with_robot_dock_interface_draft": "a28dff7c-cd28-59e6-8882-65f7f05c6589",
    "p6_docked_post_dock_with_post_mount_and_receiver_draft": "749d72b8-43b6-52e0-90f4-6732df5827ca",
    "p6_docked_post_dock_with_wall_mount_and_receiver_draft": "5d9ed9a0-0914-5885-8ed0-ce95924bd95b",
    "rear_cutter_flail_draft": "088e711c-ccfb-5b60-ba3b-419401228b45",
    "rear_cutter_single_bar_draft": "cc3b49ee-4e22-516d-b36e-0f6df6077507",
    "p6_robot_full_drafts": "3c8b0f4c-1308-5221-aef1-b7e47834ad3b",
    "p6_docked_post_a_full_drafts": "bf62274f-d034-5e94-ba51-ff45d5883c22",
    "p6_robot_full_single_bar_alt_draft": "66090f5d-0a9b-50d3-a234-c0494a6b67f0",
    "narrow_frame_chassis_draft": "5a5338ef-35e1-5994-8a24-4a63923df5be",
    "sensor_guard_low_draft": "4957babc-7c3e-5631-8fa8-1b7299c1002a",
    "p6_robot_narrow_frame_full_drafts": "4b4b8f09-0e62-5ccd-9633-3ed45e14aa36",
    "p6_docked_post_a_narrow_frame_full_drafts": "0c5522fb-3a06-519f-b39b-4788ca8dde1b",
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
