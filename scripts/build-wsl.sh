#!/usr/bin/env bash
# =============================================================================
# Robot-Frameworks — build package từ repo (trên /mnt/d) nhưng đặt build/install/log
# trên ext4 của WSL (~/claw_ws) để mô phỏng không bị chậm vì 9p.
#
#   bash scripts/build-wsl.sh
#   ROBOT_WS=~/ros_ws bash scripts/build-wsl.sh
#
# Không phụ thuộc việc đã chạy setup-wsl-link.sh hay chưa.
# =============================================================================
set -euo pipefail

REPO="${REPO_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
WS="${ROBOT_WS:-$HOME/claw_ws}"

[ -d "$REPO/ros2_ws/src" ] || { echo "LỖI: không thấy $REPO/ros2_ws/src" >&2; exit 1; }
[ -f /opt/ros/jazzy/setup.bash ] || { echo "LỖI: chưa cài ROS 2 Jazzy tại /opt/ros/jazzy" >&2; exit 1; }

mkdir -p "$WS/build" "$WS/install" "$WS/log"

# ROS 2 setup.bash có đọc biến chưa được set (AMENT_TRACE_SETUP_FILES) nên sẽ
# chết dưới `set -u`. Tắt -u trong lúc source rồi bật lại.
set +u
# shellcheck disable=SC1091
source /opt/ros/jazzy/setup.bash
set -u

echo "repo     : $REPO"
echo "workspace: $WS  (build/install/log trên ext4)"
echo

cd "$WS"
colcon --log-base "$WS/log" build \
  --base-paths "$REPO/ros2_ws/src" \
  --build-base "$WS/build" \
  --install-base "$WS/install" \
  --symlink-install \
  --event-handlers console_direct+

echo
echo "Build xong. Trong shell hiện tại:"
echo "    source /opt/ros/jazzy/setup.bash && source '$WS/install/setup.bash'"
