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

if [ "${NO_BUILD:-0}" != "1" ]; then
  REPO_DIR="$REPO" ROBOT_WS="$WS" bash "$SCRIPT_DIR/build-wsl.sh"
fi

# setup.bash của ROS 1/2 không an toàn với `set -u` -> tắt trong lúc source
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
