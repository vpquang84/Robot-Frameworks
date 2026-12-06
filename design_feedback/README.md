# Bộ log thiết kế (design feedback)

Sinh bằng `python3 scripts/collect_design_logs.py`.

Các file và quyết định mà mỗi file phục vụ:

| File | Dùng để quyết định |
|---|---|
| `01-mass-inertia.csv` | Cân bằng khối lượng, chọn motor, kiểm tra quán tính |
| `02-joints.csv` | Hành trình/lực/tốc độ tối đa của từng khớp |
| `03-envelope.md` | Bề rộng/dài/cao robot so với lối 1.38 m và mương 0.8 m |
| `04-trimmer-clearance.md` | Tầm với tay cắt: có tới được gốc cây hay không |
| `05-battery.md` | Dung lượng pin cần cho ca 2 giờ và khối lượng phát sinh |
| `06-sim-performance.md` | Hành vi thật đã đo: trượt, rung, độ chính xác |

Đọc theo thứ tự: **03 → 04 → 05 → 06** để biết ràng buộc hình học, sau đó
**01 → 02** để chọn vật liệu/motor.
