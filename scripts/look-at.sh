#!/usr/bin/env bash
# =============================================================================
# look-at.sh — đặt camera Gazebo nhìn vào một ĐIỂM hoặc một ENTITY.
#
#   bash scripts/look-at.sh                     # nhìn vào claw_robot
#   bash scripts/look-at.sh <tên_entity>
#   bash scripts/look-at.sh --pos 2 0 3 --target 0 0 0.2
#
# Khác với trước đây (đặt cứng vị trí camera), script tính quaternion thật để
# trục nhìn +X của camera hướng đúng vào điểm đích:
#   yaw   = atan2(dy, dx)
#   pitch = asin(-dz / |d|)
#   q     = Rz(yaw) * Ry(pitch)
# Đây là chỗ dễ sai: đặt camera "nhìn xuống 40°" mà không có yaw thì camera
# nhìn lệch hẳn sang một bên và ta tưởng vật thể không render.
# =============================================================================
set +e

source /opt/ros/jazzy/setup.bash 2>/dev/null
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

MODE="entity"
if [ "$1" = "--pos" ]; then
  MODE="pos"
  shift
  CX=$1; CY=$2; CZ=$3
  shift 3
  [ "$1" = "--target" ] && shift
  TX=$1; TY=$2; TZ=$3
else
  ENT="${1:-claw_robot}"
  pose=$(gz model -m "$ENT" -p 2>/dev/null | grep -A1 'Pose' | tail -1 | tr -d '[]')
  if [ -z "$pose" ]; then
    echo "Không tìm thấy entity '$ENT' trong world." >&2
    gz model --list 2>/dev/null | tail -8 >&2
    exit 1
  fi
  set -- $pose
  TX=$1; TY=$2; TZ=$3
  # camera lùi 3 m theo +X, cao 1.6 m so với đích
  CX=$(python3 -c "print(float('$TX') - 3.0)")
  CY=$(python3 -c "print(float('$TY') + 1.2)")
  CZ=$(python3 -c "print(float('$TZ') + 1.6)")
fi

read -r QX QY QZ QW < <(python3 - "$CX" "$CY" "$CZ" "$TX" "$TY" "$TZ" <<'PY'
import math, sys
cx, cy, cz, tx, ty, tz = (float(v) for v in sys.argv[1:7])
dx, dy, dz = tx - cx, ty - cy, tz - cz
n = math.sqrt(dx*dx + dy*dy + dz*dz) or 1.0
dx, dy, dz = dx/n, dy/n, dz/n
yaw = math.atan2(dy, dx)
pitch = math.asin(max(-1.0, min(1.0, -dz)))
# q = Rz(yaw) * Ry(pitch)
cy_, sy_ = math.cos(yaw/2), math.sin(yaw/2)
cp, sp = math.cos(pitch/2), math.sin(pitch/2)
qx = cy_*sp*0 + sy_*cp*0 + 0          # thành phần x
# nhân trực tiếp hai quaternion (0,0,sy,cy) x (0,sp,0,cp)
ax, ay, az, aw = 0.0, 0.0, sy_, cy_
bx, by, bz, bw = 0.0, sp, 0.0, cp
x = aw*bx + ax*bw + ay*bz - az*by
y = aw*by - ax*bz + ay*bw + az*bx
z = aw*bz + ax*by - ay*bx + az*bw
w = aw*bw - ax*bx - ay*by - az*bz
print(f"{x:.6f} {y:.6f} {z:.6f} {w:.6f}")
PY
)

echo "camera: ($CX, $CY, $CZ) → đích ($TX, $TY, $TZ)"
echo "quaternion: x=$QX y=$QY z=$QZ w=$QW"

for i in 1 2 3 4 5; do
  out=$(gz service -s /gui/move_to/pose --reqtype gz.msgs.GUICamera \
        --reptype gz.msgs.Boolean --timeout 3000 \
        --req "pose: {position: {x: $CX, y: $CY, z: $CZ}, orientation: {x: $QX, y: $QY, z: $QZ, w: $QW}}" 2>/dev/null)
  case "$out" in *'data: true'*) echo "OK: camera đã đặt"; exit 0 ;; esac
  sleep 1
done
echo "Không gọi được service camera (GUI chưa lên?)" >&2
exit 1
