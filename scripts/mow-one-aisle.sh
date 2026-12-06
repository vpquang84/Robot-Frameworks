#!/usr/bin/env bash
# =============================================================================
# mow-one-aisle.sh — cắt MỘT lối đi (chế độ làm việc đã chốt cho vườn 1.5 m).
#
#   bash scripts/mow-one-aisle.sh 0.75              # lối y=0.75, dài 70 m
#   bash scripts/mow-one-aisle.sh 2.25 8            # lối y=2.25, lối dài 8 m
#   bash scripts/mow-one-aisle.sh 0.75 70 -35       # chỉ định cả điểm xuất phát
#
# VÌ SAO CHỈ MỘT LỐI:
#   Lối đi rộng 1.38 m (luống cách 1.5 m), robot rộng 0.94 m -> lề chỉ ±0.22 m,
#   trong khi sai số khi CHUYỂN lối đi là 0.2-0.4 m. Vì vậy robot cắt từng lối;
#   người vận hành đưa robot sang lối kế tiếp. Điều này giữ robot nhỏ (khối
#   lượng pin mang theo) để đạt thời gian hoạt động >= 2 giờ với 3 motor cắt +
#   2 motor truyền động.
#
#   Trong một lối, mission chạy theo trục X (không có dịch ngang nào) rồi tự
#   quay về điểm xuất phát bằng cách chạy ngược lại dọc chính lối đó; đoạn vòng
#   qua đầu bờ nằm ngoài hàng cây nên an toàn.
# =============================================================================
set +e

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WS="${ROBOT_WS:-$HOME/claw_ws}"
AISLE="${1:-0.75}"
ROW_LEN="${2:-70}"          # chiều dài hàng cây (m)
# Chạy DƯ 0.5 m ở mỗi đầu: cụm cắt nằm PHÍA TRƯỚC robot nên nếu đặt robot đúng
# cây đầu tiên thì lưỡi đã ở toạ độ cây số 1 -> cây 1 bị bỏ sót. Xuất phát sớm
# 0.5 m và chạy dài thêm 1 m để phủ hết cây đầu và cây cuối.
LEAD=0.5
SPAWN_X="${3:-$(python3 -c "print(-($ROW_LEN/2 + $LEAD))")}"
MOW_LEN=$(python3 -c "print($ROW_LEN + 2*$LEAD)")
WORLD_ARG="${WORLD:-}"

source /opt/ros/jazzy/setup.bash 2>/dev/null
source "$WS/install/setup.bash" 2>/dev/null

echo "== 1. Khởi động robot tại lối y=$AISLE, x=$SPAWN_X =="
if [ -n "$WORLD_ARG" ]; then
  bash "$REPO/scripts/restart-sim.sh" "$SPAWN_X" 2>/dev/null | tail -3
else
  bash "$REPO/scripts/restart-sim.sh" "$SPAWN_X" 2>/dev/null | tail -3
fi

# đặt đúng y của lối đi
gz service -s /world/garden_beds_world/set_pose --reqtype gz.msgs.Pose \
  --reptype gz.msgs.Boolean --timeout 5000 \
  --req "name: \"claw_robot\", position: {x: $SPAWN_X, y: $AISLE, z: 0.05}" \
  > /dev/null 2>&1
sleep 2
P=$(gz model -m claw_robot -p 2>/dev/null | grep -A1 Pose | tail -1 | tr -d '[]')
echo "   pose: $P"

echo
echo "== 2. Cắt lối y=$AISLE (hàng cây dài $ROW_LEN m, chạy $MOW_LEN m), rồi quay về =="
ros2 run claw_robot_description mow_mission --ros-args \
  -p aisles:="[$AISLE]" -p row_length:="$MOW_LEN" -p headland:=1.0 \
  -p speed:=1.0 -p return_home:=true
rc=$?
echo
echo "== 3. Kết thúc với mã $rc =="
echo "   gợi ý: xem trực tiếp bằng  bash scripts/monitor-run.sh"
