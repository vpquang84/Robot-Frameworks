#!/usr/bin/env bash
# =============================================================================
# check-sim.sh — kiểm tra nhanh phiên mô phỏng đang chạy.
#
#   bash scripts/check-sim.sh
#
# Trả lời 4 câu: có bao nhiêu Gazebo đang chạy? world tên gì? robot có trong
# world không? robot đứng ở đâu?
# =============================================================================
set +e

source /opt/ros/jazzy/setup.bash 2>/dev/null

fail=0

echo "=== 1. Tiến trình Gazebo ==="
# pgrep -c tự in "0" và trả exit 1 khi không khớp, nên KHÔNG dùng `|| echo 0`
# (sẽ ra chuỗi "0\n0" và mọi phép so sánh số đều lỗi).
n=$(pgrep -c -f "gz sim" 2>/dev/null); n=${n:-0}
pgrep -af "gz sim" 2>/dev/null | sed 's/^/  /'
if [ "$n" -eq 0 ]; then
  echo "  (không có tiến trình nào)"
  echo
  echo "=> Chưa chạy mô phỏng. Chạy: bash scripts/launch-wsl.sh"
  exit 1
fi
if [ "$n" -gt 4 ]; then
  echo "  CẢNH BÁO: ${n} tiến trình 'gz sim' — nghi có nhiều phiên chồng nhau."
  echo "  Chạy lại 'bash scripts/launch-wsl.sh' (script tự dọn phiên cũ)."
  fail=1
fi

echo
echo "=== 2. World ==="
# Lấy tên world từ danh sách model (mỗi server trả về world của nó)
gz model --list 2>&1 | head -3 | sed 's/^/  /'

echo
echo "=== 3. Robot có trong world không ==="
if gz model --list 2>/dev/null | grep -qx "    - claw_robot"; then
  echo "  CÓ: claw_robot đã spawn."
else
  echo "  KHÔNG thấy claw_robot."
  echo "  Nguyên nhân thường gặp:"
  echo "    a) Bạn chạy 'gz sim <world>' trực tiếp — lệnh đó chỉ mở world, KHÔNG spawn robot."
  echo "       Robot do launch file tạo ra: ros2 launch claw_robot_description sim_garden.launch.py"
  echo "    b) Còn Gazebo cũ đang chạy nên robot được tạo ở world khác."
  echo "    c) Launch chưa tới bước spawn (chờ ~3 s sau khi Gazebo mở)."
  echo "    d) Chưa source install: source /opt/ros/jazzy/setup.bash && source ~/claw_ws/install/setup.bash"
  fail=1
fi

echo
echo "=== 4. Vị trí robot ==="
gz model -m claw_robot -p 2>&1 | tail -4 | sed 's/^/  /'

echo
echo "=== 5. Số link (mô hình đủ chưa) ==="
echo "  $(gz model -m claw_robot -l 2>/dev/null | grep -c '^-') link sau khi gộp khớp fixed (URDF có 23 link)"

if [ "$fail" -ne 0 ]; then
  echo
  echo "KẾT LUẬN: phiên mô phỏng CHƯA đúng. Xem mục 'Khắc phục sự cố' trong docs/WORKFLOW.md."
  exit 1
fi
echo
echo "KẾT LUẬN: OK — Gazebo đang chạy và robot đã trong world."
echo
echo "Không thấy robot trong cửa sổ Gazebo? Đó là vấn đề CAMERA, không phải spawn:"
echo "    bash scripts/focus-robot.sh"
echo "Trong Entity Tree, claw_robot nằm ở CUỐI danh sách (nó được tạo sau cùng,"
echo "sau các orchard_tree_*) — cuộn xuống dưới hoặc gõ vào ô lọc."
