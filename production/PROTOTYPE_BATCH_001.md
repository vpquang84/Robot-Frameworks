# PROTOTYPE BATCH 001 — P6 claw_robot (rev 2eb7554)

**Trạng thái:** MỞ ĐỢT GIA CÔNG MẪU — **CHỜ DFM XƯỞNG DUYỆT**, **GATE SẢN XUẤT VẪN CLOSED**.
Đây là lô mẫu để kiểm thử vật lý/DFM, không phải lô sản xuất.

## Phạm vi

1. Cắt 5 chi tiết SS304 theo DXF trong `DFM/` (rev 2eb7554): xem `prototype_batch_001_line_items.csv`.
2. Gia công POM: 2 scraper + 4 mount POM; mount có **slot Z ±0,5 mm** (hoặc kèm shim 0,5/1,0 mm)
   để căn khe scraper–đai **0,8–1,2 mm**.
3. Chưa đặt vật tư/mua ngoài khác trong lô này (motor/P4/P3 linh kiện theo BOM riêng).

## Hồ sơ gửi xưởng

- `DFM/` (5 DXF + README + checklist + DFM request + cover email + phiếu phản hồi bắt buộc)
- `DFM/DFM_package_P6_rev2eb7554.zip`
- 2 câu hỏi bắt buộc: (i) neck 0,203 mm track frame; (ii) K-factor/springback guard ring + uốn thử.

## Điều kiện trước khi phát hành cắt

- [ ] Xưởng ký DFM; trả lời (i) và (ii) bằng văn bản.
- [ ] Xác nhận kerf thực tế và bù kerf trong nesting; p3 deck top 600×600 đúng khổ.
- [ ] Guard top: true circle R158/R45 hoặc đa giác đã được xưởng chấp nhận.
- [ ] Guard ring: uốn thử đạt; chốt chiều dài phôi/K-factor/springback.
- [ ] Mẫu POM scraper/mount có slot ±0,5 mm hoặc shim.

## Sau khi nhận mẫu

- Ghi kết quả kiểm kích thước (đặc biệt p3 deck top 600×600, track frame, khe scraper 0,8–1,2 mm).
- Thực hiện đủ 4 CSV trong `test-records/` đạt (a)–(d) + đánh giá FAT-class mối hàn trước khi xét
  mở gate sản xuất. Hiện **chưa có biên bản nào**.

## Lưu ý gửi

Gói đã sẵn sàng để gửi; môi trường này không có kênh email/thương mại để thực sự gửi cho xưởng hay
đặt hàng. Cần người dùng gửi `DFM/04_cover_email.md` + file zip cho nhà cung cấp đã chọn.
