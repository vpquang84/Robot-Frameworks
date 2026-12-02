#!/usr/bin/env bash
# =============================================================================
# demo-row.sh — cho robot tự chạy HẾT MỘT LUỐNG, camera bám theo.
#
#   bash scripts/demo-row.sh                    # 0.6 m/s, 21 m (~cả hàng cây)
#   SPEED=0.4 DISTANCE=10 bash scripts/demo-row.sh
#   bash scripts/demo-row.sh --no-follow        # không bám camera
#
# Yêu cầu: mô phỏng đang chạy. Để robot đứng ở ĐẦU luống:
#   bash scripts/launch-wsl.sh spawn_x:=-11.0
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WS="${ROBOT_WS:-$HOME/claw_ws}"
SPEED="${SPEED:-0.6}"
DISTANCE="${DISTANCE:-21.0}"
TARGET_Y="${TARGET_Y:-0.0}"
FOLLOW=1
[ "$1" = "--no-follow" ] && FOLLOW=0

source /opt/ros/jazzy/setup.bash 2>/dev/null
source "$WS/install/setup.bash" 2>/dev/null

# ---- 1. Kiểm tra phiên mô phỏng ---------------------------------------------
if ! gz model --list 2>/dev/null | grep -qx "    - claw_robot"; then
  echo "LỖI: không thấy claw_robot trong world." >&2
  echo "  Chạy trước: bash scripts/launch-wsl.sh spawn_x:=-11.0" >&2
  echo "  Hoặc chẩn đoán: bash scripts/check-sim.sh" >&2
  exit 1
fi

x_now=$(gz model -m claw_robot -p 2>/dev/null | grep -A1 "Pose" | tail -1 | \
        awk '{print $1}' | tr -d '[]')
echo "Robot đang ở x = ${x_now} m"

# ---- 2. Camera bám robot ----------------------------------------------------
if [ "$FOLLOW" = "1" ]; then
  gz service --service /gui/follow --reqtype gz.msgs.StringMsg \
    --reptype gz.msgs.Boolean --timeout 4000 \
    --req 'data: "claw_robot"' > /dev/null 2>&1
  # Camera lùi 3.5 m, cao 1.4 m so với robot (toạ độ tương đối)
  gz service --service /gui/follow/offset --reqtype gz.msgs.Vector3d \
    --reptype gz.msgs.Boolean --timeout 4000 \
    --req 'x: -3.5, y: 0.0, z: 1.4' > /dev/null 2>&1
  echo "Camera: bám theo claw_robot (lùi 3.5 m, cao 1.4 m)"
fi

# ---- 3. Chạy hết luống ------------------------------------------------------
echo
echo "Bắt đầu chạy: tốc độ $SPEED m/s, quãng đường $DISTANCE m"
echo "Nhấn Ctrl-C để dừng giữa đường."
echo

ros2 run claw_robot_description row_drive --ros-args \
  -p speed:="$SPEED" \
  -p distance:="$DISTANCE" \
  -p target_y:="$TARGET_Y"
rc=$?

# ---- 4. Dừng hẳn ------------------------------------------------------------
ros2 topic pub -1 /cmd_vel geometry_msgs/msg/Twist "{}" > /dev/null 2>&1

echo
if [ "$rc" = "0" ]; then
  echo "XONG: robot đã đi hết luống."
else
  echo "Kết thúc với mã lỗi $rc — xem log phía trên."
fi
echo "Xem lại vị trí: gz model -m claw_robot -p"
exit "$rc"
