#!/usr/bin/env python3
"""Kiểm tra docs/HUONG-DAN.md có ĐỦ thành phần và KHỚP với code thật.

Chạy:  python3 scripts/check-docs.py
       REPO_DIR=/mnt/d/... python3 scripts/check-docs.py

Kiểm 6 nhóm:
  A. Đủ 9 phase + 3 phụ lục
  B. Mọi đường dẫn file được nhắc đều tồn tại
  C. Tên plugin trong tài liệu khớp URDF (và có thật trên máy, nếu tìm được)
  D. Topic bridge trong tài liệu khớp launch file
  E. Số liệu vật lý (wheel_radius/separation) khớp URDF
  F. Số lượng nêu trong tài liệu khớp thực tế

Thoát mã 0 nếu ĐẠT, 1 nếu thiếu. Dùng để chạy trước khi commit tài liệu.
"""
from __future__ import annotations

import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

REPO = os.path.abspath(os.environ.get("REPO_DIR")
                       or os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PKG = os.path.join(REPO, "ros2_ws", "src", "claw_robot_description")
DOC = os.path.join(REPO, "docs", "HUONG-DAN.md")

PLUGIN_DIRS = [
    "/opt/ros/jazzy/opt/gz_sim_vendor/lib/gz-sim-8/plugins",
    "/usr/lib/x86_64-linux-gnu/gz-sim-8/plugins",
]

fails: list[str] = []
warns: list[str] = []


def ok(msg: str) -> None:
    print(f"  OK    {msg}")


def bad(msg: str) -> None:
    fails.append(msg)
    print(f"  THIEU {msg}")


if not os.path.exists(DOC):
    print(f"LỖI: không thấy tài liệu {DOC}")
    sys.exit(1)

text = open(DOC, encoding="utf-8").read()
urdf_xacro = open(os.path.join(PKG, "urdf", "claw_robot.urdf.xacro"), encoding="utf-8").read()
launch = open(os.path.join(PKG, "launch", "sim_garden.launch.py"), encoding="utf-8").read()

print("=== A. Đủ phase và phụ lục ===")
for n in range(9):
    (ok if re.search(rf"Phase\s+{n}\b", text) else bad)(f"Phase {n}")
for a in ("Phụ lục A", "Phụ lục B", "Phụ lục C"):
    (ok if a in text else bad)(a)

print()
print("=== B. Đường dẫn được nhắc có tồn tại ===")
tokens = set(re.findall(r"(?:scripts|docs|urdf|worlds|meshes|launch|cad)/[\w./\-]+", text))
checked = 0
for tok in sorted(tokens):
    tok = tok.rstrip(".,;:)`")
    cands = [os.path.join(REPO, tok), os.path.join(PKG, tok)]
    if any(os.path.exists(c) for c in cands):
        checked += 1
    elif "*" in tok:
        warns.append(tok)
    else:
        bad(f"đường dẫn không tồn tại: {tok}")
print(f"  ({checked} đường dẫn hợp lệ)")

print()
print("=== C. Plugin khớp URDF ===")
doc_classes = set(re.findall(r"gz::sim::systems::(\w+)", text))
urdf_classes = set(re.findall(r"gz::sim::systems::(\w+)", urdf_xacro))
missing = doc_classes - urdf_classes
if missing:
    bad(f"tài liệu nhắc plugin không có trong URDF: {sorted(missing)}")
else:
    ok(f"class trong tài liệu đều có trong URDF ({len(doc_classes)} class)")

doc_libs = set(re.findall(r"gz-sim-[\w-]*system", text))
avail: set[str] = set()
for d in PLUGIN_DIRS:
    for p in glob.glob(os.path.join(d, "libgz-sim-*.so")):
        m = re.fullmatch(r"lib(gz-sim-[\w-]*)\.so", os.path.basename(p))
        if m:
            avail.add(m.group(1))
if avail:
    for lib in sorted(doc_libs):
        (ok if lib in avail else bad)(f"plugin {'có' if lib in avail else 'KHÔNG có'} trên máy: {lib}")
else:
    warns.append("không tìm thấy thư mục plugin gz-sim — bỏ qua kiểm tra C2")

print()
print("=== D. Topic bridge khớp launch ===")
launch_topics = set(re.findall(r'"/([\w/]+)@', launch))
doc_topics = set(re.findall(r"`(/(?:cmd_vel|odom|tf|joint_states|[\w_]+/cmd_(?:pos|vel)))`", text))
for t in sorted(doc_topics):
    (ok if t.lstrip("/") in launch_topics else bad)(f"topic {t}")
print(f"  bridge thực tế: {len(launch_topics)} topic")

print()
print("=== E. Số liệu vật lý khớp URDF ===")
for key, pat in (("wheel_radius", r"<wheel_radius>([\d.]+)</wheel_radius>"),
                 ("wheel_separation", r"<wheel_separation>([\d.]+)</wheel_separation>")):
    m = re.search(pat, urdf_xacro)
    if not m:
        bad(f"URDF không có {key}")
    elif m.group(1) in text:
        ok(f"{key} = {m.group(1)}")
    else:
        bad(f"{key}: URDF={m.group(1)} nhưng tài liệu không nêu đúng")

print()
print("=== F. Số lượng nêu trong tài liệu ===")
n_mesh = len(glob.glob(os.path.join(PKG, "meshes", "*.stl")))
(ok if f"{n_mesh} mesh" in text else bad)(f"{n_mesh} mesh")
n_models = len([d for d in glob.glob(os.path.join(PKG, "worlds", "models", "*"))
                if os.path.isdir(d)])
(ok if f"{n_models} model" in text else bad)(f"{n_models} model")
world = open(os.path.join(PKG, "worlds", "orchard_beds.sdf"), encoding="utf-8").read()
try:
    ET.fromstring(world)
    ok("world SDF là XML hợp lệ")
except ET.ParseError as exc:
    bad(f"world SDF lỗi XML: {exc}")

print()
print("=" * 60)
print("KẾT QUẢ:", "ĐẠT — tài liệu đủ và khớp code" if not fails else "CÒN THIẾU")
if fails:
    print(f"  {len(fails)} mục thiếu:")
    for f in fails:
        print(f"    - {f}")
if warns:
    print(f"  ghi chú: {warns[:5]}")
sys.exit(0 if not fails else 1)
