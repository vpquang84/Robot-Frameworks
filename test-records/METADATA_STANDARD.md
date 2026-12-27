# Template metadata chuẩn cho 4 CSV test vật lý (a)–(d)

Baseline hồ sơ: commit **`eb1f63d`** — lô mẫu 001 **HOLD**, gate sản xuất **CLOSED**.
Các CSV trong thư mục này là **biểu mẫu trống**; chưa có dòng dữ liệu đo nào. Không điền kết quả giả.

Mỗi file CSV bắt đầu bằng **7 cột metadata bắt buộc**, sau đó là các cột chuyên môn của test:

| Cột metadata | Kiểu / ví dụ | Ý nghĩa / quy tắc |
|---|---|---|
| `commit_sha` | `eb1f63d` (baseline hồ sơ); khi test ghi đúng `git rev-parse --short HEAD` của mã/CAD đã test | Không được trộn kết quả giữa các rev; nếu CAD thay đổi phải test lại và ghi SHA mới. |
| `part_id` | `P6-P3-LIGHT`, `P6-CONTROL-BOX-58P`, `P6-DOCK-220V-13P`, `P6-TRACK-UNIT-LIGHT-17P`, `P6-CHASSIS-WELD-10PAD` | Gắn test với cụm/part cụ thể; ghi thêm serial/mẫu vào `sample_id` nếu có. |
| `test_env` | `bench-24V-lab-25C`, `wet-bay`; ghi nhiệt độ/độ ẩm phòng, bệ thử, tải, tốc độ, dụng cụ | Môi trường phải đủ để tái lập; test ngoài trời phải ghi thời tiết/mặt đất. |
| `torque_nm` | số (ví dụ `1.1`) hoặc `N/A` nếu test không siết vít | Ghi lực siết các vít liên quan trước test (M4 insert hộp: 1,0–1,2 N·m; POM chỉ dùng nyloc/bu lông/không Loctite). |
| `sensor_calib` | `DAQ-xxxx cal due 2026-xx-xx; TC-1/2/3; accel serial` | Mã hiệu chuẩn/ngày hết hạn của DAQ, cảm biến, strain gauge, nhiệt kế, áp kế; ghi cả hệ số hiệu chỉnh nếu có. |
| `pass_fail_criteria` | `no fn within +/-15% of operating-speed resonance; strain range <80 MPa (<55-60 recommended) at 2E6 cycles; ...` | Tiêu chí pass/fail cụ thể cho test đó; kết quả cuối ghi `result_pass_fail` = PASS/FAIL. Thiếu tiêu chí → test không hợp lệ để mở gate. |
| `benchmark_target` | `BENCHMARK_TARGET: ...` | Giá trị tham chiếu tiêu chuẩn/công nghiệp; ghi rõ là target, không phải kết quả đo; dùng để đánh giá pass/fail cùng `pass_fail_criteria`. |

## Bốn file áp dụng

| Nhóm gate | File | Tiêu chí pass/fail cốt lõi (điền/đối chiếu trong cột `pass_fail_criteria`) |
|---|---|---|
| (a) Rung/modal + strain | `FRF_RUNUP_record_template.csv` | **BENCHMARK_TARGET:** run-up 0–3.600 rpm; không trùng đỉnh cộng hưởng fn trong dải làm việc chính **±15%**; dải ứng suất chu kỳ strain gauge tại `battery_rib_weld_pad_1..6` và `control_rib_weld_pad_1..4` **<80 MPa**, khuyến nghị **<55–60 MPa** tại **2×10⁶ chu kỳ**. |
| (b) P3 nhiệt/đai/ESC | `P3_THERMAL_BELT_ESC_record_template.csv` | **BENCHMARK_TARGET:** 30–60 phút; trượt đai **≤2–3%**; không rít/khét/mài POM trên idler **R18×12**; môi trường **30–35 °C** thì vỏ motor BLDC **≤75–80 °C**, MOSFET/ESC **≤80–85 °C**, không thermal throttling. |
| (c) Hộp IP67 + nhiệt | `IP67_BOX_record_template.csv` | **BENCHMARK_TARGET:** ngâm **1 m / 30 phút** không lọt nước/đọng ẩm; gioăng nén **2,0 mm (33%)** tỳ `gasket_compression_stop`; brass insert M4 siết **1,0–1,2 N·m** không tụt lực **>15–20%** sau chu kỳ nhiệt; pull-out mẫu PETG **≥350–500 N/insert**; van thở Ø17 và gland M16 không rò áp. |
| (d) Track bùn/mòn | `TRACK_MUD_WEAR_record_template.csv` | **BENCHMARK_TARGET:** feeler gauge 3 vị trí **0,8–1,2 mm** (min 0,5 mm); quay tay 2 vòng + ramp 0–500 rpm + lội bùn không kẹt sprocket; dòng không tải tăng **≤15–20%** so với nền khô; xả máng U3/U4 không bắn nước vào drip loop dock **Z=140**. |

## Liên kết

- Trạng thái theo cụm: [`../docs/dfm-verification-status.md`](../docs/dfm-verification-status.md)
- Gate status: [`GATE_STATUS.md`](GATE_STATUS.md)
- Quy trình: [`../docs/vibration-test-plan.md`](../docs/vibration-test-plan.md), [`../docs/test-rig-procedures.md`](../docs/test-rig-procedures.md)
