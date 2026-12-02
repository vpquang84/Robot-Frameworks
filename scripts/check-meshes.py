#!/usr/bin/env python3
"""check-meshes — kiểm tra mesh trong meshes/ có khớp với URDF không.

Dùng ngay sau khi export từ VibeCAD:

    python3 scripts/check-meshes.py

Nó kiểm:
  1. Mọi `file=` trong claw_robot.urdf.xacro đều có file STL tương ứng
  2. Không có STL "mồ côi" (có file nhưng URDF không dùng)
  3. Đơn vị đúng: kích thước bao lớn nhất phải trong khoảng 0.005 – 5 m
     (sai đơn vị mm sẽ ra 5–5000)
  4. Có còn là mesh placeholder (`MESH-MESH-…`) không
  5. File quá nhỏ (< 1 KB) hoặc rỗng -> nghi lỗi export

Thoát mã 0 nếu ĐẠT, 1 nếu có lỗi. Dùng được trong CI.
"""
from __future__ import annotations

import glob
import os
import re
import struct
import sys

REPO = os.path.abspath(os.environ.get("REPO_DIR")
                       or os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PKG = os.path.join(REPO, "ros2_ws", "src", "claw_robot_description")
MESH_DIR = os.path.join(PKG, "meshes")
XACRO = os.path.join(PKG, "urdf", "claw_robot.urdf.xacro")

MIN_DIM = 0.005   # m
MAX_DIM = 5.0     # m


def stl_bounds(path: str):
    """(dx, dy, dz, n_tri, header) cho STL nhị phân; None nếu không đọc được."""
    try:
        with open(path, "rb") as fh:
            data = fh.read()
    except OSError:
        return None
    if len(data) < 84:
        return None
    header = data[:80]
    n = struct.unpack("<I", data[80:84])[0]
    if len(data) < 84 + n * 50:
        return None
    xs, ys, zs = [], [], []
    for i in range(n):
        off = 84 + i * 50
        v = struct.unpack("<12f", data[off:off + 48])
        for k in range(3):
            xs.append(v[3 + 3 * k]); ys.append(v[4 + 3 * k]); zs.append(v[5 + 3 * k])
    if not xs:
        return None
    return (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs), n,
            header.split(b"\x00")[0][:40])


def main() -> int:
    if not os.path.exists(XACRO):
        print(f"LỖI: không thấy {XACRO}")
        return 1

    text = open(XACRO, encoding="utf-8").read()
    # xacro:part name="x" ... file="x.stl"
    declared: dict[str, str] = {}
    for m in re.finditer(r'<xacro:part\s+name="([^"]+)"\s+file="([^"]+)"', text):
        declared[m.group(1)] = m.group(2)

    # Mọi mesh được tham chiếu, kể cả link khai báo trực tiếp (vd. blade.stl
    # không dùng xacro:part nên trước đây bị báo "mồ côi" oan).
    referenced = set(declared.values())
    for m in re.finditer(r'<mesh\s+filename="\$\{mesh_dir_uri\}/([^"]+)"', text):
        referenced.add(m.group(1))

    files = {os.path.basename(p): p for p in glob.glob(os.path.join(MESH_DIR, "*.stl"))}
    errors: list[str] = []
    warn: list[str] = []

    print(f"URDF khai báo {len(declared)} chi tiết; thư mục meshes có {len(files)} file\n")
    print(f"{'chi tiết':22} {'file':26} {'kích thước (m)':24} {'tam giác':>8}  ghi chú")
    print("-" * 92)

    used = set()
    for name, fname in sorted(declared.items()):
        path = files.get(fname)
        if not path:
            errors.append(f"THIẾU file {fname} (cho chi tiết '{name}')")
            print(f"{name:22} {fname:26} {'—':24} {'—':>8}  THIẾU")
            continue
        used.add(fname)
        b = stl_bounds(path)
        if b is None:
            errors.append(f"{fname}: không đọc được STL (hỏng hoặc ASCII?)")
            print(f"{name:22} {fname:26} {'lỗi đọc':24} {'—':>8}  LỖI")
            continue
        dx, dy, dz, ntri, header = b
        dim = max(dx, dy, dz)
        note = []
        if dim < MIN_DIM:
            errors.append(f"{fname}: lớn nhất {dim:.4f} m — nghi sai đơn vị (mm?)")
            note.append("QUÁ NHỎ")
        elif dim > MAX_DIM:
            errors.append(f"{fname}: lớn nhất {dim:.1f} m — nghi sai đơn vị")
            note.append("QUÁ LỚN")
        if b"MESH-MESH" in header:
            warn.append(f"{fname}: vẫn là mesh placeholder")
            note.append("placeholder")
        size = os.path.getsize(path)
        if size < 1024:
            warn.append(f"{fname}: chỉ {size} byte — nghi export lỗi")
            note.append("file nhỏ")
        print(f"{name:22} {fname:26} {dx:6.3f} x {dy:6.3f} x {dz:6.3f}  {ntri:8d}  {', '.join(note)}")

    orphans = sorted(set(files) - referenced)
    if orphans:
        for o in orphans:
            warn.append(f"{o}: có file nhưng URDF không dùng")

    print()
    if warn:
        print("CẢNH BÁO:")
        for w in warn:
            print("  -", w)
    if errors:
        print("\nLỖI:")
        for e in errors:
            print("  -", e)
        print("\nKẾT QUẢ: KHÔNG ĐẠT")
        return 1

    print("KẾT QUẢ: ĐẠT — mesh khớp tên và đơn vị với URDF")
    return 0


if __name__ == "__main__":
    sys.exit(main())
