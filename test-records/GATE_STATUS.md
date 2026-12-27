# GATE STATUS — P6 claw_robot

**Trạng thái hiện tại: CHƯA CẤP GATE SẢN XUẤT (CLOSED); Lô mẫu 001: HOLD.** Không có biên bản đo vật lý nào
trong thư mục này tại thời điểm 2026-12-27. Các file `*_template.csv` chỉ là biểu mẫu trống.

P3 light fixed deck được chấp nhận cho bản mẫu; P3 lift ở backlog. Việc mở gate chỉ xảy ra sau khi
có đủ 4 nhóm biên bản **đạt** dưới đây, có chữ ký người thực hiện và người duyệt.

| Nhóm | Nội dung bắt buộc | Tiêu chí đạt | Trạng thái |
|---|---|---|---|
| (a) Rung/modal | FRF impact hammer + run-up/coast-down 0–3.600 rpm (0–60 Hz trục, 0–120 Hz blade-pass); strain gauge tại chân gân/doubler | Ít nhất 5 mode đầu được xác định; không có mode tự nhiên nào trong ±15% của 50 Hz hoặc 100 Hz (hoặc có biện pháp giảm chấn được chứng minh); dải ứng suất chu kỳ tại battery_rib_weld_pad_1..6 và control_rib_weld_pad_1..4 <80 MPa (khuyến nghị <55–60 MPa) tại 2×10⁶ chu kỳ | **CHƯA CÓ DỮ LIỆU** |
| (b) P3 drive | Nhiệt winding motor + ESC, dòng 24 V, trượt 2 đai, khởi động/dừng với 2 đĩa Ø300, một BLDC | Dòng liên tục ≤ định mức motor/ESC; nhiệt winding/ESC ổn định dưới datasheet; trượt đai ≤2–3%; không cắt bảo vệ quá nhiệt/quá dòng trong 30–60 phút | **CHƯA CÓ DỮ LIỆU** |
| (c) Hộp ASA/PETG | IP67: ngâm 1 m nước sạch / 30 phút; kiểm tra nước vào hộp; nhiệt cold plate, ESC/driver, driver dưới tải | Không nước vào hộp/không báo ẩm; cách điện và chức năng đạt; nhiệt không vượt chịu của ASA/PETG/ESC trong tải liên tục | **CHƯA CÓ DỮ LIỆU** |
| (d) Track bùn/mòn | Thử bùn/rửa áp lực và mài mòn POM (road wheels/idler) + sprocket relief/scraper; kiểm tra khe scraper 0,8–1,2 mm bằng feeler gauge | Không kẹt đá/bùn làm dừng xích; mòn POM/ scraper trong giới hạn đã định; khe scraper không chạm đai; sprocket relief không bẻ/không mất ăn khớp | **CHƯA CÓ DỮ LIỆU** |

Điều kiện bổ sung trước khi mở gate: DFM xưởng ký duyệt; FAT-class/notch fatigue mối hàn được
đánh giá; các mục mass/CoG được chốt với motor/pin thực tế. Ghi ngày/người/kết quả vào đây khi có
biên bản.

Xem thêm: [bảng trạng thái DFM/verification theo cụm](../docs/dfm-verification-status.md) và
[metadata chuẩn cho 4 CSV](METADATA_STANDARD.md). Các file `*_template.csv` hiện chỉ có header,
chưa có dữ liệu đo.
