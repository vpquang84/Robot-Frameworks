#!/usr/bin/env bash
# =============================================================================
# wait-robot.sh — KIỂM TRA THẬT robot đã sẵn sàng chạy test chưa.
#
# Không sleep mù, không "chờ 60 giây rồi đoán". Script thăm dò từng tín hiệu
# và chỉ trả về 0 khi TẤT CẢ đều đạt:
#
#   1. Gazebo có entity claw_robot trong world           (đã spawn)
#   2. /clock (gz) có phát và sim_time TĂNG              (mô phỏng đang chạy)
#   3. ROS discovery hoạt động (daemon + thấy /odom)     (bridge sống)
#   4. /odom có dữ liệu                                  (DiffDrive chạy)
#   5. /joint_states có dữ liệu                           (JointStatePublisher chạy)
#
# Dùng:
#   bash scripts/wait-robot.sh              # chờ tối đa 120 s
#   bash scripts/wait-robot.sh --quiet      # dùng trong script khác
#   READY_TIMEOUT=300 bash scripts/wait-robot.sh
#
# Mã thoát: 0 = sẵn sàng, 1 = quá hạn (in rõ mục nào hỏng + cách sửa)
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WS="${ROBOT_WS:-$HOME/claw_ws}"
QUIET=0
[ "$1" = "--quiet" ] && QUIET=1
DEADLINE=$(( $(date +%s) + ${READY_TIMEOUT:-120} ))

log() { [ "$QUIET" = "1" ] || echo "$@"; }
bad() { echo "  ✗ $*" >&2; }

source /opt/ros/jazzy/setup.bash 2>/dev/null
source "$WS/install/setup.bash" 2>/dev/null

waiting() {
  [ "$(date +%s)" -lt "$DEADLINE" ]
}

# --- 0. ROS daemon: thiếu nó thì ros2 topic list RỖNG dù mọi thứ vẫn chạy ----
if ! ros2 daemon status 2>&1 | grep -q "running"; then
  log "  … khởi động ros2 daemon (nguyên nhân hay gặp: 'không thấy topic nào')"
  ros2 daemon start > /dev/null 2>&1
  sleep 1
fi

# --- 1. Entity trong world ---------------------------------------------------
log "[1/5] Gazebo có claw_robot trong world?"
n=0
while waiting; do
  if gz model --list 2>/dev/null | grep -qx "    - claw_robot"; then
    n=1; break
  fi
  sleep 1
done
if [ "$n" = "0" ]; then
  bad "claw_robot KHÔNG có trong world."
  bad "  Mô phỏng đã launch chưa?   bash scripts/restart-sim.sh -11"
  bad "  Xem log:                   tail -30 /tmp/restart_sim.log"
  bad "  Lỗi thường gặp: xacro sinh SDF hỏng -> /tmp/claw_robot.sdf không có."
  exit 1
fi
log "  ✓ đã spawn"

# --- 2. Sim đang chạy (sim_time tăng) ---------------------------------------
# Đọc sim_time từ /world/<w>/stats (ổn định hơn /clock). Nếu đứng yên thì thử
# bỏ pause MỘT lần rồi đo lại — đây là lỗi hay gặp: bấm nhầm nút pause, hoặc
# lần chạy trước để lại trạng thái pause nên robot không nhích và mọi phép đo
# quãng đường đều bằng 0.
sim_time() {
  timeout 5 gz topic -e -t /world/garden_beds_world/stats -n 1 2>/dev/null \
    | grep -A1 "sim_time" | grep "sec" | head -1 | tr -dc '0-9'
}

log "[2/5] Mô phỏng đang chạy (sim_time tăng)?"
ok=0
while waiting; do
  a=$(sim_time); sleep 2; b=$(sim_time)
  if [ -n "$a" ] && [ -n "$b" ] && [ "$b" -gt "$a" ] 2>/dev/null; then
    ok=1; log "  ✓ sim_time ${a}s → ${b}s (đang chạy)"; break
  fi
  if [ -n "$a" ] && [ -n "$b" ]; then
    log "  … sim_time đứng ở ${a}s — thử bỏ pause"
    gz service -s /world/garden_beds_world/control \
      --reqtype gz.msgs.WorldControl --reptype gz.msgs.Boolean \
      --timeout 3000 --req 'pause: false' > /dev/null 2>&1
  fi
done
if [ "$ok" = "0" ]; then
  bad "sim_time KHÔNG tăng — mô phỏng bị pause hoặc server treo."
  bad "  Đã thử tự bỏ pause nhưng không được; khởi động lại:"
  bad "    bash scripts/restart-sim.sh -11"
  exit 1
fi

# --- 3. ROS discovery --------------------------------------------------------
log "[3/5] ROS thấy topic /odom?"
ok=0
while waiting; do
  if ros2 topic list 2>/dev/null | grep -qx "/odom"; then ok=1; break; fi
  ros2 daemon start > /dev/null 2>&1
  sleep 2
done
if [ "$ok" = "0" ]; then
  bad "ROS không phát hiện /odom — bridge chưa chạy hoặc discovery hỏng."
  bad "  ros2 daemon stop && ros2 daemon start"
  bad "  pgrep -af parameter_bridge"
  exit 1
fi
log "  ✓ có /odom"

# --- 4. /odom có dữ liệu -----------------------------------------------------
log "[4/5] /odom có dữ liệu?"
ok=0
while waiting; do
  if timeout 6 ros2 topic echo /odom --once --field pose.pose.position 2>/dev/null | grep -q "x:"; then
    ok=1; break
  fi
  sleep 1
done
[ "$ok" = "1" ] || { bad "/odom không phát dữ liệu (DiffDrive chưa nạp?)."; exit 1; }
log "  ✓ /odom chạy"

# --- 5. /joint_states có dữ liệu --------------------------------------------
log "[5/5] /joint_states có dữ liệu?"
ok=0
while waiting; do
  # --field name -> output là danh sách YAML, KHÔNG còn chữ "name:"; phải kiểm tra tên khớp thật
  if timeout 6 ros2 topic echo /joint_states --once --field name 2>/dev/null | grep -q "carriage_slide"; then
    ok=1; break
  fi
  sleep 1
done
[ "$ok" = "1" ] || { bad "/joint_states không phát (JointStatePublisher chưa nạp?)."; exit 1; }
log "  ✓ /joint_states chạy"

log ""
log "SẴN SÀNG — có thể chạy test:"
log "  ros2 run claw_robot_description simulation"
exit 0
