# Kế hoạch đo rung / cộng hưởng 50–100 Hz (trước khi chạy dài)

Trạng thái: **chưa đo**; tài liệu lập kế hoạch cho mẫu P6 sau khi có bản vẽ chi tiết.
Biên bản trống & tiêu chí gate: [../test-records/GATE_STATUS.md](../test-records/GATE_STATUS.md).

## Mục tiêu

- Xác định các mode của khung P6, cradle pin/hộp, deck P3 và tay đòn P4 trong dải 0–150 Hz.
- Kiểm tra kích thích 50 Hz (trục BLDC 3.000 rpm) và 100 Hz (blade-pass 2 lưỡi) không gần mode
  tự nhiên trong ±15% (BENCHMARK_TARGET cập nhật), hoặc có biện pháp giảm chấn/cách ly.
- Đo biên độ rung, transmissibility từ track/motor tới khung/deck, và ứng suất động tại chân gân
  (weld pad/doubler) trước khi chạy dài.

## Dụng cụ / bố trí

1. Gia tốc kế 3 trục trên: 2 side rail (gần weld pad tại X≈±220, Y=-330, Z≈220), cradle pin
   (X≈155, Y≈-205, Z≈202), cradle hộp (X≈-320), deck P3 (X≈-690, Y≈0, Z≈140), tay đòn P4
   (gần pivot/đầu cắt) và motor P3.
2. Búa impact + đáp ứng FRF (hammer test) trên khung và deck; hoặc shaker nhỏ nếu có.
3. Máy đo dao động/DAQ ≥4 kênh đồng thời; strain gauge tại chân gân/doubler (nếu có).
4. Đồng hồ tốc độ/encoder motor; camera tốc độ cao hoặc cảm biến quang cho blade-pass.
5. Động cơ P3/P4 chạy không tải trên bệ/block an toàn (tháo bánh/che chắn) cho run-up.

## Trình tự đo

1. **Impact modal**: gõ điểm trên side rail/cradle/deck; lấy FRF, xác định 5–10 mode đầu và
   damping ratio; lặp lại 3 lần.
2. **Run-up / coast-down P3**: quét 0→3.600 rpm→0 (0–60 Hz trục, 0–120 Hz blade-pass); ghi
   waterfall/FFT; tìm đỉnh gần 50/100 Hz và biên độ tương đối.
3. **Run-up P4** tương tự; kiểm tra mode tay đòn/guard.
4. **Tải cắt thử** (nếu an toàn): tăng tải cắt theo bước, ghi rung, dòng motor, nhiệt winding
   và strain chân gân; dừng ngay nếu vượt giới hạn.
5. **Chạy dài bước đầu** 30–60 phút với tải mô phỏng; kiểm tra nhiệt/độ ồn/không nứt mối hàn.

## Tiêu chí tạm

- Mode gần nhất không nằm trong ±15% của 50 Hz hoặc 100 Hz; nếu nằm, phải thay đổi gusset/cradle,
  thêm cao su/đệm cách ly hoặc giới hạn dải tốc độ.
- Gia tốc RMS tại side rail/cradle không vượt giới hạn thiết bị/khung đã chọn (chốt theo datasheet
  thiết bị và thử nghiệm); không có dấu hiệu nứt/ồn bất thường.
- Nhiệt motor P3/ESC và biên dạng deck ổn định trong 30–60 phút; strain tại weld pad không trôi.
- Nếu không đạt: giảm tốc/chạy ngắn, bổ sung gân/giảm chấn rồi lặp lại.
