#!/usr/bin/env bash
# =============================================================================
# monitor-run.sh — theo dõi robot đang chạy và PHÁT HIỆN KẸT ngay.
#
#   bash scripts/monitor-run.sh                     # theo dõi tới khi node kết thúc
#   LOG=/tmp/mission.log bash scripts/monitor-run.sh
#
# In ra mỗi 2 s: công đoạn hiện tại, x, y, yaw, quãng đường, tốc độ.
# Không ra lệnh chạy nhưng vị trí đứng yên quá STALL giây -> báo KẸT kèm toạ độ
# và thoát mã 2. Không phải chờ timeout của mission.
#
# Cũng in cảnh báo LỆCH TIM LUỐNG nếu |y| vượt ngưỡng an toàn (mặc định 0.9 m).
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG="${LOG:-/tmp/mission.log}"
STALL="${STALL:-10}"        # giây không dịch chuyển -> kẹt
MOVE="${MOVE:-0.05}"        # ngưỡng coi là "đã dịch chuyển" (m)
MAX_Y="${MAX_Y:-0.9}"       # lệch tim luống tối đa cho phép (m)

source /opt/ros/jazzy/setup.bash 2>/dev/null

pose() {
  gz model -m claw_robot -p 2>/dev/null | grep -A1 'Pose' | tail -1 | tr -d '[]'
}
yaw_of() {
  gz model -m claw_robot -p 2>/dev/null | tail -1 | tr -d '[]' | awk '{print $3}'
}

echo "Theo dõi mission (log: $LOG). Ctrl-C để dừng."
echo "      t | công đoạn |     x |     y |   yaw |  quãng  |  tốc độ"
echo "  ------+-----------+-------+-------+-------+---------+---------"

t0=$(date +%s)
prev=""
prev_t=$t0
stall_t=$t0
dist_total=0
stuck_reported=0

while true; do
  now=$(date +%s)
  p=$(pose)
  if [ -z "$p" ]; then
    echo "  ($((now - t0))s) không đọc được pose — Gazebo đã tắt?"
    break
  fi
  set -- $p
  x=$1; y=$2
  yaw=$(yaw_of); [ -z "$yaw" ] && yaw=0

  # quãng đường tích luỹ
  if [ -n "$prev" ]; then
    set -- $prev
    px=$1; py=$2
    d=$(python3 -c "import math;print(math.hypot($x-$px, $y-$py))" 2>/dev/null)
    dist_total=$(python3 -c "print($dist_total + ${d:-0})" 2>/dev/null)
    moved=$d
  else
    moved=1
  fi
  prev="$p"

  # tốc độ trung bình trong khoảng
  dt=$((now - prev_t)); [ "$dt" -lt 1 ] && dt=1
  v=$(python3 -c "print(round($moved/$dt, 2))" 2>/dev/null)

  # công đoạn hiện tại từ log mission
  stage=$(grep "mow_mission\]: \[" "$LOG" 2>/dev/null | tail -1 | sed 's/.*\]: //')
  [ -z "$stage" ] && stage="(chưa bắt đầu)"

  printf "  %5ss | %-9s | %+5.2f | %+5.2f | %+5.2f | %6.2fm | %5s m/s\n" \
         "$((now - t0))" "${stage:0:9}" "$x" "$y" "$yaw" "$dist_total" "${v:-?}"

  # lệch tim luống
  ay=$(python3 -c "import math;print(round(abs($y),2))" 2>/dev/null)
  near_aisle=$(python3 -c "
ys=[0.0,4.0,-4.0]
print(min(abs($y-a) for a in ys))" 2>/dev/null)
  if [ -n "$near_aisle" ]; then
    over=$(python3 -c "print(1 if $near_aisle > $MAX_Y else 0)" 2>/dev/null)
    if [ "$over" = "1" ]; then
      echo "  CẢNH BÁO: lệch tim luống ${near_aisle} m (> ${MAX_Y} m) — sắp chạm hàng cây"
    fi
  fi

  # phát hiện kẹt
  if [ "$moved" != "1" ]; then
    big=$(python3 -c "print(1 if $moved > $MOVE else 0)" 2>/dev/null)
    if [ "$big" = "1" ]; then
      stall_t=$now
    fi
  fi
  idle=$((now - stall_t))
  if [ "$idle" -ge "$STALL" ] && [ "$stuck_reported" = "0" ]; then
    stuck_reported=1
    echo
    echo "  *** KẸT: ${idle}s không dịch chuyển tại x=$x y=$y yaw=$yaw ***"
    echo "      công đoạn: $stage"
    echo "      -> node mow_mission sẽ tự kết thúc với mã 2 (stall_timeout)."
  fi

  # node còn chạy không?
  if ! pgrep -f "mow_mission" > /dev/null 2>&1; then
    echo
    echo "  Node mow_mission đã kết thúc. Quãng đường tích luỹ: ${dist_total} m"
    if [ "$stuck_reported" = "1" ]; then
      echo "  KẾT LUẬN: mission THẤT BẠI (robot bị kẹt)."
      exit 2
    fi
    echo "  KẾT LUẬN: mission kết thúc bình thường."
    exit 0
  fi

  prev_t=$now
  sleep 2
done
