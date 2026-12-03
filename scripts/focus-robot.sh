#!/usr/bin/env bash
# =============================================================================
# focus-robot.sh — đưa camera Gazebo về phía robot.
#
#   bash scripts/focus-robot.sh                  # mặc định: sau lưng 2.5 m, cao 1.0 m, nghiêng xuống 15°
#   bash scripts/focus-robot.sh -6 0 1.5 20      # x y z góc_nghiêng_độ
#
# Dùng khi bạn đã xoay/zoom camera đi chỗ khác và muốn quay lại nhìn robot.
#
# Vì sao cần nghiêng xuống: robot chỉ cao ~0.15 m. Nếu camera ngang tầm mắt
# (1.0–1.2 m) và không nghiêng, robot nằm dưới mép khung hình (góc nhìn dọc
# của Gazebo chỉ ±17°) — đây chính là lý do "không thấy robot" dù nó vẫn ở đó.
# =============================================================================
set +e

source /opt/ros/jazzy/setup.bash 2>/dev/null

# Không truyền tham số -> tự tìm robot đang ở đâu rồi đặt camera sau lưng nó.
if [ $# -eq 0 ]; then
  pose=$(gz model -m claw_robot -p 2>/dev/null | grep -A1 'Pose' | tail -1 | tr -d '[]')
  if [ -n "$pose" ]; then
    set -- $pose
    X=$(python3 -c "print(float('$1') - 2.5)" 2>/dev/null)
    Y=$2
    Z=1.0
    PITCH_DEG=15
  else
    echo "Không đọc được vị trí claw_robot — dùng mặc định (-2.5, 0, 1.0)." >&2
    X=-2.5; Y=0.0; Z=1.0; PITCH_DEG=15
  fi
else
  X=$1; Y=${2:-0.0}; Z=${3:-1.0}; PITCH_DEG=${4:-15}
fi

source /opt/ros/jazzy/setup.bash 2>/dev/null

# Quaternion cho phép quay quanh trục Y (nhìn theo +X, nghiêng xuống = qy dương)
read -r QY QW < <(python3 -c "
import math
p = math.radians($PITCH_DEG) / 2.0
print(f'{math.sin(p):.4f} {math.cos(p):.4f}')
")

for i in $(seq 1 5); do
  out=$(gz service --service /gui/move_to/pose \
          --reqtype gz.msgs.GUICamera --reptype gz.msgs.Boolean \
          --timeout 3000 \
          --req "pose: {position: {x: $X, y: $Y, z: $Z}, orientation: {x: 0.0, y: $QY, z: 0.0, w: $QW}}" 2>/dev/null)
  case "$out" in
    *'data: true'*)
      echo "Camera: ($X, $Y, $Z), nhìn +X, nghiêng xuống ${PITCH_DEG}°."
      echo "Mẹo: chọn claw_robot trong Entity Tree (nằm CUỐI danh sách)"
      echo "     -> chuột phải -> Follow để camera bám theo robot."
      exit 0 ;;
  esac
  sleep 2
done

echo "Không gọi được /gui/move_to/pose — Gazebo chưa chạy hoặc GUI chưa lên." >&2
echo "Kiểm tra phiên chạy: bash scripts/check-sim.sh" >&2
exit 1
