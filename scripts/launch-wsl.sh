#!/usr/bin/env bash
# =============================================================================
# Robot-Frameworks — build + chạy mô phỏng Gazebo.
#
#   bash scripts/launch-wsl.sh                    # build rồi launch
#   NO_BUILD=1 bash scripts/launch-wsl.sh         # bỏ qua build
#   bash scripts/launch-wsl.sh --world x.sdf      # tham số thêm truyền cho ros2 launch
#
# Ghi chú: cần WSLg hoặc X server cho GUI Gazebo (DISPLAY=:0 mặc định trên WSLg).
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="${REPO_DIR:-$(cd "$SCRIPT_DIR/.." && pwd)}"
WS="${ROBOT_WS:-$HOME/claw_ws}"

# ---------------------------------------------------------------------------
# Dọn phiên cũ trước khi chạy.
#
# Vì sao cần: `ros_gz_sim create` gửi yêu cầu tạo entity qua gz-transport. Nếu
# còn một Gazebo server cũ đang chạy, yêu cầu có thể rơi vào server đó — robot
# được tạo trong world cũ, còn bạn lại đang nhìn world mới. Triệu chứng đúng
# như "robot không spawn được trong world".
# ---------------------------------------------------------------------------
stale=$(pgrep -f "gz sim" 2>/dev/null || true)
if [ -n "$stale" ]; then
  echo "Phát hiện Gazebo cũ đang chạy (pid: $(echo "$stale" | tr '\n' ' ')) — dừng trước khi launch."
  for p in $stale; do kill -9 "$p" 2>/dev/null || true; done
  for name in parameter_bridge robot_state_publisher; do
    for p in $(pgrep -f "$name" 2>/dev/null || true); do kill -9 "$p" 2>/dev/null || true; done
  done
  sleep 2
  left=$(pgrep -c -f "gz sim" 2>/dev/null || true)
  echo "Đã dọn xong (còn $((${left:-0})) tiến trình Gazebo)."
  echo
fi

if [ "${NO_BUILD:-0}" != "1" ]; then
  REPO_DIR="$REPO" ROBOT_WS="$WS" bash "$SCRIPT_DIR/build-wsl.sh"
fi

# setup.bash của ROS không an toàn với `set -u` -> tắt trong lúc source
set +u
# shellcheck disable=SC1091
source /opt/ros/jazzy/setup.bash
# shellcheck disable=SC1091
source "$WS/install/setup.bash"
set -u

export DISPLAY="${DISPLAY:-:0}"
export GZ_SIM_RESOURCE_PATH="$REPO/ros2_ws/src:$WS/install/claw_robot_description/share:${GZ_SIM_RESOURCE_PATH:-}"

echo "DISPLAY=$DISPLAY"
echo "GZ_SIM_RESOURCE_PATH=$GZ_SIM_RESOURCE_PATH"
echo

exec ros2 launch claw_robot_description sim_garden.launch.py "$@"
