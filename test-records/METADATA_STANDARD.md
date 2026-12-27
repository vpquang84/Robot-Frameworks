# Template metadata chuẩn cho 4 CSV test vật lý (a)–(d)

Baseline hồ sơ: commit **`eb1f63d`** — lô mẫu 001 **HOLD**, gate sản xuất **CLOSED**.
Các CSV trong thư mục này là **biểu mẫu trống**; chưa có dòng dữ liệu đo nào. Không điền kết quả giả.

Mỗi file CSV bắt đầu bằng **6 cột metadata bắt buộc**, sau đó là các cột chuyên môn của test:

| Cột metadata | Kiểu / ví dụ | Ý nghĩa / quy tắc |
|---|---|---|
| `commit_sha` | `eb1f63d` (baseline hồ sơ); khi test ghi đúng `git rev-parse --short HEAD` của mã/CAD đã test | Không được trộn kết quả giữa các rev; nếu CAD thay đổi phải test lại và ghi SHA mới. |
| `part_id` | `P6-P3-LIGHT`, `P6-CONTROL-BOX-58P`, `P6-DOCK-220V-13P`, `P6-TRACK-UNIT-LIGHT-17P`, `P6-CHASSIS-WELD-10PAD` | Gắn test với cụm/part cụ thể; ghi thêm serial/mẫu vào `sample_id` nếu có. |
| `test_env` | `bench-24V-lab-25C`, `wet-bay`; ghi nhiệt độ/độ ẩm phòng, bệ thử, tải, tốc độ, dụng cụ | Môi trường phải đủ để tái lập; test ngoài trời phải ghi thời tiết/mặt đất. |
| `torque_nm` | số (ví dụ `1.1`) hoặc `N/A` nếu test không siết vít | Ghi lực siết các vít liên quan trước test (M4 insert hộp: 1,0–1,2 N·m; POM chỉ dùng nyloc/bu lông/không Loctite). |
| `sensor_calib` | `DAQ-xxxx cal due 2026-xx-xx; TC-1/2/3; accel serial` | Mã hiệu chuẩn/ngày hết hạn của DAQ, cảm biến, strain gauge, nhiệt kế, áp kế; ghi cả hệ số hiệu chỉnh nếu có. |
| `pass_fail_criteria` | `mode not within +/-20% of 50/100 Hz; strain no crack; ...` | Tiêu chí pass/fail cụ thể cho test đó; kết quả cuối ghi `result_pass_fail` = PASS/FAIL. Thiếu tiêu chí → test không hợp lệ để mở gate. |

## Bốn file áp dụng

| Nhóm gate | File | Tiêu chí pass/fail cốt lõi (điền/đối chiếu trong cột `pass_fail_criteria`) |
|---|---|---|
| (a) Rung/modal + strain | `FRF_RUNUP_record_template.csv` | Xác định ≥5 mode đầu; không có mode trong ±20% của 50 Hz hoặc 100 Hz (hoặc giảm chấn được chứng minh); run-up 0–3.600 rpm; strain gauge chân gân ổn định, không nứt. |
| (b) P3 nhiệt/đai/ESC | `P3_THERMAL_BELT_ESC_record_template.csv` | 30–60 phút tải; dòng liên tục ≤ định mức motor/ESC; nhiệt winding/ESC ổn định dưới datasheet; trượt đai ≤2–3%; không cắt bảo vệ quá nhiệt/quá dòng. |
| (c) Hộp IP67 + nhiệt | `IP67_BOX_record_template.csv` | Ngâm 1 m / 30 phút: không nước vào, giấy chỉ thị ẩm khô, cách điện/chức năng đạt; nhiệt cold plate/ESC/driver dưới giới hạn ASA/PETG/linh kiện; torque M4 ghi nhận. |
| (d) Track bùn/mòn | `TRACK_MUD_WEAR_record_template.csv` | Khe scraper 3 vị trí 0,8–1,2 mm (tối thiểu 0,5 mm, không chạm đai); không kẹt/không dừng xích; mòn POM/scraper trong giới hạn; sprocket relief không mẻ/mất ăn khớp. |

## Liên kết

- Trạng thái theo cụm: [`../docs/dfm-verification-status.md`](../docs/dfm-verification-status.md)
- Gate status: [`GATE_STATUS.md`](GATE_STATUS.md)
- Quy trình: [`../docs/vibration-test-plan.md`](../docs/vibration-test-plan.md), [`../docs/test-rig-procedures.md`](../docs/test-rig-procedures.md)
