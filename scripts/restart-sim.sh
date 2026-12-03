#!/usr/bin/env bash
# =============================================================================
# restart-sim.sh — dọn sạch rồi khởi động lại mô phỏng, có kiểm tra robot.
#
#   bash scripts/restart-sim.sh                 # robot ở giữa luống (x=0)
#   bash scripts/restart-sim.sh -11             # robot ở đầu luống
#
# Dùng khi: "robot không spawn" / Gazebo mở mà không thấy robot / nghi có
# nhiều phiên chồng nhau. Script giết hết phiên cũ, launch lại, và CHỜ tới khi
# claw_robot thực sự có trong world rồi mới báo thành công.
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WS="${ROBOT_WS:-$HOME/claw_ws}"
SPAWN_X="${1:-0.0}"

source /opt/ros/jazzy/setup.bash 2>/dev/null

echo "== 1. Dọn phiên cũ =="
pkill -9 -f "ros2 launch" 2>/dev/null
pkill -9 -f "mow_mission" 2>/dev/null
pkill -9 -f "row_drive" 2>/dev/null
for p in $(pgrep -f "gz sim" 2>/dev/null); do kill -9 "$p" 2>/dev/null; done
for p in $(pgrep -f "parameter_bridge" 2>/dev/null); do kill -9 "$p" 2>/dev/null; done
for p in $(pgrep -f "robot_state_publisher" 2>/dev/null); do kill -9 "$p" 2>/dev/null; done
sleep 3
left=$(pgrep -c -f "gz sim" 2>/dev/null); left=${left:-0}
echo "   còn $left tiến trình Gazebo"
if [ "$left" -ne 0 ]; then
  echo "   CẢNH BÁO: vẫn còn tiến trình Gazebo — lần chạy sau có thể bị chồng phiên." >&2
fi

echo "== 2. Khởi động (spawn_x=$SPAWN_X) =="
cd /tmp
nohup bash "$REPO/scripts/launch-wsl.sh" spawn_x:="$SPAWN_X" > /tmp/restart_sim.log 2>&1 &
disown

echo "== 3. Chờ robot xuất hiện =="
ok=0
for i in $(seq 1 60); do
  sleep 1
  if gz model --list 2>/dev/null | grep -qx "    - claw_robot"; then
    echo "   OK: claw_robot có trong world sau ${i}s"
    ok=1
    break
  fi
done

if [ "$ok" = "0" ]; then
  echo "   THẤT BẠI: robot không xuất hiện sau 60 s." >&2
  echo "   --- 15 dòng log cuối ---" >&2
  tail -15 /tmp/restart_sim.log >&2
  echo "   Gợi ý: xem docs/WORKFLOW.md mục 'Khắc phục sự cố'." >&2
  exit 1
fi

sleep 4
bash "$REPO/scripts/focus-robot.sh" > /dev/null 2>&1
echo "== 4. Trạng thái =="
gz model -m claw_robot -p 2>/dev/null | tail -3 | sed 's/^/   /'
echo
echo "Sẵn sàng. Ví dụ:"
echo "   bash scripts/demo-row.sh                 # chạy 1 luống"
echo "   bash scripts/demo-multirow.sh            # 2 luống"
echo "   bash scripts/focus-robot.sh              # đưa camera về robot"
