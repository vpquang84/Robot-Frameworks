# Biểu mẫu nghiệm thu 4 bộ dữ liệu test — CAD pin `7616267`

**Đối tượng nghiệm thu:** P6 draft tại commit **`7616267`** (U cradle liền + common backing bar,
rear cutter flail, Cọc A, receiver funnel 3,0 mm).
**Trạng thái hiện tại:** Lô mẫu 001 **HOLD**, Gate sản xuất **CLOSED**.
**4 CSV trong `test-records/` hiện chỉ có 1 dòng header** — biểu mẫu này **không điền số đo, không gán
PASS/FAIL**. Chỉ ghi nhận sau khi có số đo thật từ thiết bị đo/biên bản xưởng đã hiệu chuẩn.

## 1. Quy tắc ghi nhận bắt buộc

1. Giữ nguyên header chuẩn của 4 file CSV; **không đổi tên cột, không xoá cột, không đổi thứ tự cột**.
2. Mọi dòng dữ liệu bắt buộc có:
   - `commit_sha = 7616267` (commit CAD được nghiệm thu);
   - ngày đo (`date`), thiết bị/DAQ + số hiệu, `calibration_due`/biên bản hiệu chuẩn;
   - người thực hiện (`operator`) và người ký/duyệt (`reviewer`); biên bản gốc lưu cùng hồ sơ.
3. Không tự điền `PASS/FAIL`, `acceptance`, `result_pass_fail` khi chưa có người có thẩm quyền ký duyệt.
   Cột kết quả chỉ được điền sau khi đối chiếu tiêu chí đã phê duyệt.
4. Các phép đo không có cột riêng trong header CSV (ví dụ pull-out, nhiệt độ gối/tensioner, điện áp
   cell, lực ép pogo…) phải có **biên bản/attachment hiệu chuẩn riêng**; ghi mã biên bản vào `notes`
   hoặc `record_id`; không tự thêm cột vào CSV chuẩn.
5. Không dùng số liệu suy đoán/CAD làm số đo. Không ký thay người thực hiện. Không tạo dữ liệu giả.

## 2. Bốn bộ dữ liệu phải đủ

| CSV | File chuẩn | Trọng tâm nghiệm thu | Phép đo/số liệu cần nhập khi có thật | Nhãn |
|---|---|---|---|---:|
| **(a)** | `test-records/FRF_RUNUP_record_template.csv` | Kết cấu, khung gầm & liên kết U cradle | Torque siết **16× M8** (kèm common backing bar 4 mm, 8× weld-nut M8 + 8× nyloc M8) — ghi từng giá trị theo `sample_id`/`torque_nm`; pull-out mẫu (biên bản riêng); độ đảo ngang xích (mm); khe **U2 ≥5 mm**; biên bản 3 điểm DFM: **ARC #30**, bend coupon **100 mm**, **scraper revB** | `PENDING_TEST` |
| **(b)** | `test-records/P3_THERMAL_BELT_ESC_record_template.csv` | Dàn cắt sau `rear_cutter_flail_draft` | RPM thực tế rotor/motor (cột `rpm` + biên bản); nhiệt độ gối trục & tensioner **POM R18** (biên bản riêng); độ trượt đai **12 mm** (cột `belt_slip_pct` + biên bản); rung/cân bằng động **12 flail hammer**; thời gian kẹt bùn/rễ cỏ | `PENDING_TEST` |
| **(c)** | `test-records/IP67_BOX_record_template.csv` | Hệ thống điện & pin **8S LFP 100 Ah** | Điện áp từng cell/pack; dòng xả đỉnh (dual 250 W + flail); nhiệt độ khay **B1–B7**; điện trở cách ly **220 V / 29,2 V DC**; nối đất & dòng rò — ghi biên bản điện riêng, chỉ dùng cột chuẩn khi có cột tương ứng | `UNVERIFIED_CERT` |
| **(d)** | `test-records/TRACK_MUD_WEAR_record_template.csv` | Môi trường, dock Cọc A & độ kín | Độ võng/lắc **Cọc A** khi lùi đỗ; lực ép/mài mòn pogo-pin; khe cứng **3,0 mm funnel–housing**; kiểm tra **IP67** sau phun rửa/bùn — ghi biên bản riêng, tham chiếu trong `notes` | `PENDING_TEST` |

**Điều kiện trình rà soát mở HOLD:** chỉ khi có **đủ 4 bộ dữ liệu thật (a)-(d)**, đủ metadata
`commit_sha=7616267`/ngày/thiết bị hiệu chuẩn/người ký, biên bản DFM xưởng và xác nhận kết cấu/neo;
khi đó mới trình người có thẩm quyền xem xét — **không tự mở HOLD/CLOSED**.

## 3. Biểu mẫu trống — CSV (a) Kết cấu / U cradle

**File:** `test-records/FRF_RUNUP_record_template.csv` — **nhãn `PENDING_TEST`**  
`commit_sha`: 7616267 | `record_id`: ______ | `date`: ______ | `sample_id`: ______  
`operator`: ______ | `reviewer`: ______ | thiết bị/calibration: ______

| Hạng mục | Giá trị đo thật | Đơn vị | Thiết bị / số hiệu | Ghi chú |
|---|---:|---|---|---|
| Torque M8 #1… #16 (16 dòng riêng hoặc attachment) | | N·m | | 8 weld-nut frame + 8 nyloc side rail |
| Pull-out mẫu U cradle / weld-nut / backing bar | | kN | | biên bản riêng, nêu mẫu & vị trí |
| Độ đảo ngang xích trái / phải | | mm | | đo tại điểm quy định |
| Khe U2 trái / phải | | mm | | yêu cầu ≥5 mm, ghi cả 2 bên |
| ARC #30 neck 0,203 mm — DFM xưởng | | văn bản | | đính kèm phản hồi |
| Bend coupon 100 mm guard ring — K-factor | | văn bản | | đính kèm phản hồi |
| Scraper revB / threadlock POM | | văn bản | | xác nhận xưởng, không dùng Loctite trên POM/PA6 |

`acceptance` / `result_pass_fail`: **để trống chờ duyệt** — không gán trước.

## 4. Biểu mẫu trống — CSV (b) Rear cutter flail

**File:** `test-records/P3_THERMAL_BELT_ESC_record_template.csv` — **nhãn `PENDING_TEST`**  
`commit_sha`: 7616267 | `record_id`: ______ | `date`: ______ | `sample_id`: ______  
`operator`: ______ | `reviewer`: ______ | motor/ESC/battery/DAQ + hiệu chuẩn: ______

| Hạng mục | Giá trị đo thật | Đơn vị | Thiết bị / số hiệu | Ghi chú |
|---|---:|---|---|---|
| RPM rotor thực / RPM motor | | rpm | | nêu tải, thời điểm |
| Nhiệt độ bearing trái/phải | | °C | | biên bản riêng |
| Nhiệt độ tensioner POM R18 | | °C | | biên bản riêng |
| Độ trượt đai 12 mm | | % / mm | | đo ở tải xác định |
| Rung/cân bằng động 12 flail | | mm/s hoặc µm | | biên bản cân bằng |
| Thời gian kẹt bùn/rễ cỏ | | s | | mô tả điều kiện |
| Thông số điện motor/ESC (nếu đo) | | A/V/°C | | dùng cột chuẩn tương ứng |

`acceptance` / `result_pass_fail`: **để trống chờ duyệt**.

## 5. Biểu mẫu trống — CSV (c) Điện & pin 8S LFP 100 Ah

**File:** `test-records/IP67_BOX_record_template.csv` — **nhãn `UNVERIFIED_CERT`**  
`commit_sha`: 7616267 | `record_id`: ______ | `date`: ______ | `sample_id`: ______  
`operator`: ______ | `reviewer`: ______ | thiết bị đo điện + hiệu chuẩn: ______

| Hạng mục | Giá trị đo thật | Đơn vị | Thiết bị / số hiệu | Ghi chú |
|---|---:|---|---|---|
| Điện áp từng cell / pack | | V | | ghi rõ cell #, pack |
| Dòng xả đỉnh (dual 250 W + flail) | | A | | nêu tải và thời điểm |
| Nhiệt độ khay B1–B7 | | °C | | ghi từng vị trí |
| Điện trở cách ly 220 V / 29,2 V DC | | MΩ | | biên bản cách ly riêng |
| Nối đất (liên tục/chống sét nếu có) | | Ω | | biên bản riêng |
| Dòng rò | | mA | | biên bản riêng |

`acceptance` / `result_pass_fail`: **để trống chờ duyệt**; **không cấp điện thử nếu chưa có xác nhận
cách ly/nối đất của người có chuyên môn**.

## 6. Biểu mẫu trống — CSV (d) Môi trường, dock Cọc A & độ kín

**File:** `test-records/TRACK_MUD_WEAR_record_template.csv` — **nhãn `PENDING_TEST`**  
`commit_sha`: 7616267 | `record_id`: ______ | `date`: ______ | `sample_id`: ______  
`operator`: ______ | `reviewer`: ______ | thiết bị đo + hiệu chuẩn: ______

| Hạng mục | Giá trị đo thật | Đơn vị | Thiết bị / số hiệu | Ghi chú |
|---|---:|---|---|---|
| Độ võng/lắc Cọc A khi lùi đỗ | | mm | | nêu vị trí đo, tải |
| Lực ép pogo-pin | | N | | từng pin/điểm |
| Mài mòn pogo-pin | | mm hoặc µm | | trước/sau, số chu kỳ |
| Khe cứng funnel–housing | | mm | | yêu cầu ≥3,0 mm, đo 2 bên |
| IP67 sau phun rửa/bùn | | biên bản | | ghi thời gian, áp lực, kết quả quan sát/nước vào |
| Dữ liệu bùn/mài mòn track (nếu có) | | cột chuẩn | | dùng đúng cột header hiện có |

`acceptance` / `result_pass_fail`: **để trống chờ duyệt**.

## 7. Tuyên bố trạng thái

- Cả 4 CSV hiện **chưa có bất kỳ dòng số đo nào**; tài liệu này chỉ là biểu mẫu.
- Chưa có biên bản thử vật lý, chưa có chứng nhận cách ly/neo/kết cấu, chưa có xác nhận DFM xưởng.
- **Không đủ điều kiện trình mở HOLD Lô mẫu 001.** Gate sản xuất vẫn **CLOSED**, Lô mẫu 001 **HOLD**.
