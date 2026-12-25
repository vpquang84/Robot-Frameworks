# Scripts

Giữ lại từ repo cũ:

| Script | Trạng thái |
|---|---|
| `sync.ps1` | Dùng để commit/push (có kiểm tra LFS); có thể dùng tiếp |
| `build-wsl.sh` | Helper WSL build colcon; cập nhật khi có package ROS 2 mới |
| `setup-wsl-link.sh` | Helper symlink package vào `~/claw_ws`; cần đổi tên package mới |
| `launch-wsl.sh` | Helper WSL launch; đang trỏ package/launch robot cũ — **sẽ cập nhật** khi dựng ROS 2 cho robot-v2 |

Chưa có script mô phỏng/kiểm tra robot mới; các script này sẽ được viết lại theo package ROS 2
và mô hình mới.
