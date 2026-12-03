#!/usr/bin/env bash
# =============================================================================
# demo-multirow.sh — mission nhiều luống: chạy hết luống -> quay đầu -> luống kế,
# module cắt BẬT khi chạy luống, TẮT + nâng tay khi quay đầu.
#
#   bash scripts/demo-multirow.sh                      # 2 luống y=0, +4
#   AISLES="[0.0, 4.0, -4.0]" bash scripts/demo-multirow.sh
#   ROW_LENGTH=6 bash scripts/demo-multirow.sh         # thử nhanh
#   bash scripts/demo-multirow.sh --no-follow
#
# Đặt robot ở đầu luống trước:
#   bash scripts/launch-wsl.sh spawn_x:=-11.0
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WS="${ROBOT_WS:-$HOME/claw_ws}"
AISLES="${AISLES:-[0.0, 4.0]}"
ROW_LENGTH="${ROW_LENGTH:-21.0}"
SPEED="${SPEED:-0.8}"
HEADLAND="${HEADLAND:-2.5}"
FOLLOW=1
[ "$1" = "--no-follow" ] && FOLLOW=0

source /opt/ros/jazzy/setup.bash 2>/dev/null
source "$WS/install/setup.bash" 2>/dev/null

# ---- kiểm tra ---------------------------------------------------------------
if ! gz model --list 2>/dev/null | grep -qx "    - claw_robot"; then
  echo "LỖI: không thấy claw_robot trong world." >&2
  echo "  Chạy trước: bash scripts/launch-wsl.sh spawn_x:=-11.0" >&2
  exit 1
fi

if [ "$FOLLOW" = "1" ]; then
  gz service --service /gui/follow --reqtype gz.msgs.StringMsg \
    --reptype gz.msgs.Boolean --timeout 4000 \
    --req 'data: "claw_robot"' > /dev/null 2>&1
  gz service --service /gui/follow/offset --reqtype gz.msgs.Vector3d \
    --reptype gz.msgs.Boolean --timeout 4000 \
    --req 'x: -3.5, y: 0.0, z: 1.8' > /dev/null 2>&1
  echo "Camera: bám claw_robot"
fi

echo "Mission: luống tại y=$AISLES, dài $ROW_LENGTH m, tốc độ $SPEED m/s"
echo "LƯU Ý: chuyển luống ở cữ dài có thể trượt ngang và chạm mô đất — xem docs/HUONG-DAN.md mục 8.6"
echo

ros2 run claw_robot_description mow_mission --ros-args \
  -p aisles:="$AISLES" \
  -p row_length:="$ROW_LENGTH" \
  -p speed:="$SPEED" \
  -p headland:="$HEADLAND"
rc=$?

ros2 topic pub -1 /cmd_vel geometry_msgs/msg/Twist "{}" > /dev/null 2>&1
echo
[ "$rc" = "0" ] && echo "XONG mission." || echo "Kết thúc với mã $rc."
exit "$rc"
