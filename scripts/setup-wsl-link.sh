#!/usr/bin/env bash
# =============================================================================
# Robot-Frameworks — biến ~/claw_ws/src/claw_robot_description thành SYMLINK
# trỏ về repo, để chỉ còn MỘT bản source (repo) mà mọi lệnh colcon cũ vẫn chạy.
#
#   bash scripts/setup-wsl-link.sh            # chạy thử, hỏi trước khi đổi
#   FORCE=1 bash scripts/setup-wsl-link.sh    # đổi ngay cả khi 2 bản khác nhau
#
# Rollback: mv ~/claw_ws/src/claw_robot_description.orig-<ts> back
# =============================================================================
set -euo pipefail

REPO="${REPO_DIR:-/mnt/d/DeepSeek-Harness/Robot-Frameworks}"
WS="${ROBOT_WS:-$HOME/claw_ws}"
PKG="claw_robot_description"

SRC_PKG="$REPO/ros2_ws/src/$PKG"
LINK="$WS/src/$PKG"

die() { echo "LỖI: $*" >&2; exit 1; }

[ -d "$SRC_PKG" ] || die "không thấy package nguồn: $SRC_PKG"
[ -d "$WS" ] || die "không thấy workspace colcon: $WS (đặt biến ROBOT_WS nếu khác)"

mkdir -p "$WS/src"

if [ -L "$LINK" ]; then
  echo "Đã là symlink -> $(readlink "$LINK")"
  echo "Không cần làm gì. (Bỏ symlink: rm '$LINK')"
  exit 0
fi

if [ -e "$LINK" ]; then
  echo "=== So sánh bản copy hiện tại với repo trước khi thay thế ==="
  # So sánh nội dung, bỏ qua thời gian; khác biệt thì cảnh báo để không mất việc.
  if diff -rq "$LINK" "$SRC_PKG" >/tmp/_rf_diff.txt 2>&1; then
    echo "Hai bản GIỐNG NHAU — an toàn để thay bằng symlink."
  else
    echo "CẢNH BÁO: hai bản KHÁC NHAU:"
    sed 's/^/    /' /tmp/_rf_diff.txt | head -40
    echo
    if [ "${FORCE:-0}" != "1" ]; then
      echo "Dừng lại để bạn quyết định. Hai lựa chọn:"
      echo "  a) Lấy bản trong workspace làm chuẩn:"
      echo "       cp -a '$LINK/.' '$SRC_PKG/'   # rồi chạy lại script này"
      echo "  b) Bỏ qua khác biệt và dùng repo làm chuẩn:"
      echo "       FORCE=1 bash '${BASH_SOURCE[0]}'"
      exit 2
    fi
    echo "FORCE=1 — dùng repo làm chuẩn, bản workspace sẽ được backup."
  fi

  # QUAN TRỌNG: bản backup KHÔNG được nằm trong src/.
  # colcon quét mọi thư mục con của src/ và sẽ thấy 2 package trùng tên
  # -> build thất bại ("Multiple packages found with the same name").
  BACKUP_DIR="$WS/.src-backups"
  mkdir -p "$BACKUP_DIR"
  BACKUP="$BACKUP_DIR/$PKG.orig-$(date +%Y%m%d-%H%M%S)"
  mv "$LINK" "$BACKUP"
  echo "Đã backup: $BACKUP"
  echo "  (nằm ngoài src/ để colcon không thấy trùng tên package)"
fi

ln -s "$SRC_PKG" "$LINK"
echo "Đã tạo symlink:"
echo "  $LINK -> $SRC_PKG"
echo

echo "=== Kiểm chứng colcon nhận package ==="
# setup.bash của ROS không an toàn với `set -u`
set +u
# shellcheck disable=SC1091
source /opt/ros/jazzy/setup.bash
set -u
cd "$WS"
colcon list || die "colcon không thấy package sau khi symlink"

# Chốt an toàn: đúng MỘT package mang tên này, nếu không thì dừng ngay.
dup=$(colcon list 2>/dev/null | awk -v p="$PKG" '$1==p' | wc -l)
if [ "$dup" -ne 1 ]; then
  echo >&2
  echo "LỖI: colcon thấy $dup package tên '$PKG' (phải là 1)." >&2
  echo "Nguyên nhân thường gặp: còn bản copy/backup nằm trong $WS/src/." >&2
  colcon list 2>/dev/null | awk -v p="$PKG" '$1==p' | sed 's/^/    /' >&2
  echo "Xử lý: chuyển các thư mục đó ra khỏi $WS/src/ rồi chạy lại." >&2
  exit 3
fi

cat <<'EOF'

Xong. Từ giờ dùng như cũ, không đổi thói quen:

    cd ~/claw_ws
    colcon build --symlink-install
    source install/setup.bash
    ros2 launch claw_robot_description sim_garden.launch.py

hoặc gọn hơn:

    bash /mnt/d/DeepSeek-Harness/Robot-Frameworks/scripts/launch-wsl.sh
EOF
