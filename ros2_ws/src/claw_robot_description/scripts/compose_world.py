#!/usr/bin/env python3
"""compose_world.py — ghép robot vào file world TRƯỚC khi khởi động Gazebo.

VÌ SAO CẦN
    Cách cũ: launch `gz sim` rồi 5 giây sau gọi service `create` để thêm robot.
    Đó là một RACE với lúc GUI nạp xong scene. Khi thua race, robot CÓ trong
    physics (gz model --list thấy, lái được, pose đúng) nhưng KHÔNG BAO GIỜ
    xuất hiện trên màn hình — đúng triệu chứng "robot không spawn" đã gặp.
    Bằng chứng: cùng file SDF đó, nếu xóa rồi tạo lại SAU khi GUI đã chạy thì
    hiện ngay.

    Ghép robot thành một `<include>` ngay trong world thì robot được nạp cùng
    lúc với world, không còn phụ thuộc thời điểm -> không còn race.

DÙNG
    python3 compose_world.py --world worlds/orchard_beds.sdf \\
        --robot /tmp/claw_robot.sdf --name claw_robot \\
        -x -11 -y 0 -z 0.05 --out /tmp/world_with_robot.sdf

Mã thoát 0 nếu ghi được file; in số model đã có trong world.
"""
from __future__ import annotations

import argparse
import copy
import os
import sys
import xml.etree.ElementTree as ET


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--world", required=True)
    ap.add_argument("--robot", required=True)
    ap.add_argument("--name", default="claw_robot")
    ap.add_argument("--x", type=float, default=0.0)
    ap.add_argument("--y", type=float, default=0.0)
    ap.add_argument("--z", type=float, default=0.05)
    ap.add_argument("--yaw", type=float, default=0.0)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    for path in (args.world, args.robot):
        if not os.path.isfile(path):
            print(f"LỖI: không thấy {path}", file=sys.stderr)
            return 1

    tree = ET.parse(args.world)
    root = tree.getroot()
    world = root if root.tag == "world" else root.find("world")
    if world is None:
        print("LỖI: file world không có phần tử <world>", file=sys.stderr)
        return 1

    # Chèn THẲNG phần tử <model> của robot vào world (không dùng <include> để
    # không phụ thuộc cú pháp/đường dẫn). Robot nằm trong file world nên được
    # nạp cùng lúc với world, không còn race với lúc GUI dựng scene.
    robot_tree = ET.parse(args.robot)
    robot_root = robot_tree.getroot()
    model = robot_root if robot_root.tag == "model" else robot_root.find("model")
    if model is None:
        print(f"LỖI: {args.robot} không chứa <model>", file=sys.stderr)
        return 1

    model = copy.deepcopy(model)
    model.set("name", args.name)
    old_pose = model.find("pose")
    if old_pose is None:
        old_pose = ET.Element("pose")
        model.insert(0, old_pose)
    old_pose.text = f"{args.x} {args.y} {args.z} 0 0 {args.yaw}"
    world.insert(0, model)

    n_models = len(world.findall("model"))
    tree.write(args.out, encoding="utf-8", xml_declaration=True)
    print(f"đã ghép {args.name} vào world -> {args.out} ({n_models} model)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
