# Robot-Frameworks — Robot cắt cỏ bánh xích v2

Repo thiết kế **robot cắt cỏ bánh xích mới** (robot-v2). Robot `claw_robot` cũ đã được lưu ở
nhánh/tag `legacy-robot`; chỉ môi trường mô phỏng được giữ lại trong `sim/`.

## Trạng thái

- **Yêu cầu:** đã chốt baseline ngày 2026-12-25 — xem [docs/requirements.md](docs/requirements.md).
- **Thiết kế hệ thống:** P0 — xem [docs/system-design.md](docs/system-design.md).
- **CAD P0:** khối bao robot đã dựng bằng text-to-cad; phủ bì đo được **1 150 × 770 × 950 mm**.
  Mở model: `cad run cad/assemblies/p0_envelope.py`.
- **Đang mở (cần chốt trước P1):** bề rộng 0,77 m vs cụm cắt trung tâm 600 mm (C-01); chiều dài
  cụm track 0,92 m vs vòng xích 2,16 m (C-02); vùng cắt 600 mm vs đĩa Ø300 (C-03); pin 2,56 kWh
  vs tải 2 h (C-04); tay đòn 250 mm/guard (C-05); chiều cao cột cảm biến (C-06); world mô phỏng
  còn là bản legacy 4 m/hàng (C-07).

## Cấu trúc repo

| Đường dẫn | Nội dung |
|---|---|
| `docs/requirements.md` | Yêu cầu đã chốt, thông số, tiêu chí nghiệm thu, các điểm cần quyết định |
| `docs/system-design.md` | Kiến trúc, thiết kế hệ, part/link plan, CAD plan, kết quả P0 |
| `docs/mechanical/`, `docs/electrical/`, `docs/navigation/`, `docs/decisions/` | Tài liệu chi tiết theo nhóm (bổ sung dần) |
| `cad/assemblies/p0_envelope.py` | Khối bao CAD P0 (text-to-cad/build123d) |
| `cad/parts/` | Part model theo nhóm (P1–P6, bổ sung dần) |
| `cad/exports/` | Ảnh/model xuất (STEP/STL/DXF/GLB/PNG) |
| `sim/` | Môi trường mô phỏng được giữ lại: world, model môi trường, script sinh world, tài liệu |
| `scripts/` | `sync.ps1`, helper WSL (`build-wsl.sh`, `launch-wsl.sh`, `setup-wsl-link.sh`) |
| `bom/`, `electrical/`, `firmware/`, `tests/` | BOM, sơ đồ/dây, firmware, kiểm tra (bổ sung dần) |

## Công cụ

- CAD: **text-to-cad** (`cad` CLI 0.11.30, build123d). Xem [cad/README.md](cad/README.md).
- Mô phỏng (khi dựng lại ROS 2): ROS 2 Jazzy + Gazebo Harmonic, WSL2 Ubuntu 24.04 (các helper WSL
  được giữ lại; `launch-wsl.sh` sẽ cập nhật cho package mới).

## Nhánh/tag legacy

- `legacy-robot` (branch + annotated tag) trỏ tới commit `3a703d7`: toàn bộ robot cũ, URDF/mesh/
  mô phỏng cũ và tài liệu cũ vẫn xem lại được.
- `main`: robot-v2; các file robot cũ đã xoá khỏi cây làm việc nhưng còn trong lịch sử/nhánh legacy.

## Nguyên tắc

- Không kế thừa URDF/link/frame/part của robot cũ.
- Mọi kết luận hình học dựa trên số đo CAD; không suy từ ảnh.
- Thông số chưa chốt ghi rõ là TBD/giả định; không biến giả định thành yêu cầu.
- Trước khi thêm part chi tiết, xử lý các điểm C-01…C-07 trong tài liệu yêu cầu.
