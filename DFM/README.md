# Gói DFM gửi xưởng — 5 file DXF cắt phẳng (P6 claw_robot)

Ngày gói: 2026-12-27. Trạng thái: **YÊU CẦU XƯỞNG DUYỆT DFM — chưa phải lệnh sản xuất**.
P3 light trong bản mẫu là fixed deck (P3 lift ở backlog). Gate sản xuất vẫn CHƯA mở.

## Industry Benchmark / Target Spec cho 3 điểm chặn xưởng

Nhãn trạng thái: **`BENCHMARK_REFERENCE`** = giá trị tham khảo tiêu chuẩn/thị trường/công nghiệp,
**`PENDING_SHOP_CONFIRM`** = xưởng phải xác nhận bằng văn bản/bend coupon trước khi cắt loạt.
Không thay đổi geometry CAD baseline `eb1f63d`; các đề xuất chỉ để xưởng phản hồi.

| Điểm | Industry Benchmark / Target Spec (`BENCHMARK_REFERENCE`) | Trạng thái | Đề xuất gửi xưởng (`PENDING_SHOP_CONFIRM`) |
|---|---|---|---|
| **(i) Track frame neck 0,203 mm (ARC #30)** | SS304 dày 2–3 mm cắt laser fiber: kerf thường **0,15–0,25 mm**; guideline cổ hẹp tối thiểu **≥1,0× độ dày tấm** (2–3 mm), tốt nhất **≥1,5–2,0 mm**. 0,203 mm thấp hơn nhiều ngưỡng này. | `BENCHMARK_REFERENCE` cho kerf/guideline; `PENDING_SHOP_CONFIRM` cho khả năng cắt thực tế | Xưởng xác nhận có cắt được không; nếu không, đề xuất **bo cung R1,5–2,0 mm** hoặc **cắt mở rãnh ≥2 mm** tại vùng neck (local ≈ −338,43; −52,85 mm) kèm bản vẽ đánh dấu để thiết kế duyệt; **không tự sửa geometry eb1f63d**. |
| **(ii) Guard ring K-factor / springback** | Uốn nguội SS304 thực tế **K = 0,33–0,42** (tùy R/t, khuôn, cuộn tôn, springback); bán kính uốn lớn R/t≈104 nên K có thể gần giữa dày, nhưng phải đo trên cuộn thật. Hiện DXF 988,03 mm (K=0,5) vs 986,4 mm (K=0,33). | `BENCHMARK_REFERENCE` cho dải K; `PENDING_SHOP_CONFIRM` cho K/chiều dài phôi thực tế | Đề xuất tạm **K = 0,33–0,38**; xưởng xác nhận K/springback; **bắt buộc uốn thử bend coupon dài 100 mm trên đúng cuộn tôn SS304 1,5 mm** trước khi cắt loạt; đo đường kính/khe hàn, chọn chiều dài phôi (988,03 mm hoặc hiệu chỉnh) và ghi vào phiếu phản hồi. |
| **(iii) Scraper revB & POM fasteners** | Khe danh nghĩa CAD baseline 0,5 mm; hướng dẫn lắp slot Z ±0,5 mm + shim 0,5/1,0 mm đạt thực tế **0,8–1,2 mm** (min 0,5 mm, không chạm; worst-case stack ±0,8 mm). **Cấm Loctite 243/threadlock trên POM/PA6-GF** — nguy cơ environmental stress cracking (ESC)/nứt; dùng nyloc hoặc khóa cơ khí, ren kim loại. | `BENCHMARK_REFERENCE` cho khe/threadlock; `PENDING_SHOP_CONFIRM` cho slot/shim và vật tư thay thế | Xưởng xác nhận làm **4 mount POM 10×10×4 có slot Z ±0,5 mm** (hoặc cung cấp shim POM 0,5/1,0 mm), không dùng threadlock trên POM/PA6-GF, dùng nyloc/bu lông/khóa cơ khí; ghi phương án vào DFM. **Không đổi khe CAD baseline 0,5 mm**. |

Các nhãn này chỉ là benchmark/đề xuất, không phải kết quả đo hay sự chấp thuận của xưởng. Gate vẫn **CLOSED**;
Lô mẫu 001 vẫn **HOLD**.

## 1. Danh mục file gửi

| # | File DXF (trong gói này) | Chi tiết | Vật liệu / dày | SL | Kích thước danh nghĩa |
|---|---|---|---:|---:|---|
| 1 | `p3_deck_top_2p5mm.dxf` | Deck top P3 light | SS304 / 2,5 mm | 1 | 600×600; 2 lỗ Ø40 tại (0; ±140) |
| 2 | `track_frame_plate_2mm.dxf` | Side plate track_unit_light | SS304 / 2,0 mm | 4 (2/unit × 2 unit) | Phôi 890×106; bao sau cắt 716,4×106; lỗ R100,7 và R78; 2 cửa sổ 225×52 |
| 3 | `p4_guard_top_2mm.dxf` | Guard top P4 light | SS304 / 2,0 mm | 1 | Vành khăn R158/R45 (bao 316×316) |
| 4 | `p4_guard_ring_blank_1p5mm.dxf` | Phôi uốn guard ring P4 light | SS304 / 1,5 mm | 1 | Dải phẳng 988,03×70 (xem bù uốn) |
| 5 | `p4_head_carrier_4mm.dxf` | Head carrier P4 light | SS304 / 4,0 mm | 1 | 180×120; lỗ R12 và R7 |

Gói gồm 5 DXF trên và các file `01_DFM_checklist.csv`, `02_tolerance_stack_scraper.csv`,
`03_DFM_request.md`, `04_cover_email.md`, `05_mandatory_responses.md`,
`06_HOLD_CLOSED_Gate_Brief.md`.
Tất cả DXF là toạ độ mm, 1:1, 2D, lớp CUT; **chưa bù kerf**, **chưa có đường gấp** (trừ phôi uốn guard ring).

**Trạng thái gửi duyệt:** gói đã sẵn sàng; chưa có phản hồi xưởng. Hai câu hỏi bắt buộc (neck 0,203 mm
và K-factor/springback guard ring) nằm trong `04_cover_email.md` / `05_mandatory_responses.md`;
đợt mẫu theo dõi tại `production/PROTOTYPE_BATCH_001.md` — **gate sản xuất vẫn CLOSED**.

## 2. Kerf / bù uốn / kiểm tra tự động

- **Kerf:** DXF xuất theo bản vẽ danh nghĩa, không bù kerf. Đề nghị xưởng tự bù theo máy/vật liệu.
  Kiểm tra tham khảo với **kerf 0,2 mm** (laser), material stainless:
  - `p3_deck_top_2p5mm.dxf`: **OK** — 1 part, 3 contour, 600×600.
  - `track_frame_plate_2mm.dxf`: **OK + 1 warning** — neck 0,203 mm giữa lỗ cắt và biên <2 mm
    (ARC #30). Xưởng xem có cần tăng bề rộng tấm/điều chỉnh lỗ trước khi cắt không; đây là điểm
    tích cực cần xác nhận DFM, không tự ý đổi bản vẽ.
  - `p4_guard_top_2mm.dxf`: **OK + warning** — đường bao là xấp xỉ đa giác 360 cạnh (R158) và
    180 cạnh (R45), sai lệch dây cung ~0,006 mm để tránh lỗi seam 0,002 mm của bộ xuất circle.
    Xưởng có thể thay bằng true circle R158/R45 trong CAM nếu muốn.
  - `p4_guard_ring_blank_1p5mm.dxf`: **OK** — 1 part, 1 contour, 988,03×70 mm.
  - `p4_head_carrier_4mm.dxf`: **OK** — 1 part, 3 contour, 180×120 mm.
- **Bù uốn guard ring:** DXF dài **988,03 mm** = 2π × 157,25 mm, tương ứng K=0,5 (trục trung hòa
  giữa thickness 1,5 mm; R trong 156,5, R ngoài 158). Nếu xưởng dùng K=0,33 cho SS304:
  L = 2π × (156,5 + 0,33×1,5) ≈ **986,4 mm** (ngắn hơn 1,6 mm). Xưởng chốt K-factor/springback
  trước khi cắt; nên uốn thử 1 đoạn trước khi cắt hàng loạt. Phôi cuộn thành vòng R trung bình
  157,25, cao 70 mm; hàn giáp mí sau uốn; dung sai đường kính sau uốn ±0,5 mm, độ tròn ≤1 mm.
- **Dung sai chung đề nghị:** biên dạng ngoài ±0,2 mm; lỗ/khoét ±0,15 mm (trừ khi ghi khác);
  độ phẳng tấm ±0,3 mm; deburr cả hai mặt; không vát cạnh >0,2 mm ở vùng hàn.

## 3. Kiểm tra dung sai gá scraper POM — khe 0,5 mm

Thiết kế CAD hiện tại: đáy scraper POM Z=12,5; mặt trong đai cao su danh nghĩa Z=12,0 →
**khe danh nghĩa 0,5 mm**. Scraper rộng 140 mm, đặt sau sprocket tại X=−351,5; 2 mount POM
10×10×4 gắn vào mặt dưới side plate 2 mm.

| Thành phần | Danh nghĩa | Dung sai giả định | Ảnh hưởng lên khe |
|---|---:|---:|---:|
| Mặt trong đai cao su | Z=12,0 | ±0,3 mm (dày đai/sai số) | ∓0,3 |
| Đáy scraper POM | Z=12,5 | ±0,1 mm | ±0,1 |
| Vị trí mount/đáy frame | Z=24,0 | ±0,2 mm | ±0,2 |
| Độ phẳng/uốn tấm frame | — | ±0,2 mm | ±0,2 |

**Kết luận dung sai:** khe danh nghĩa 0,5 mm **quá sát** cho stack worst-case (±0,8 mm tổng hợp):
trường hợp xấu có thể chạm/âm. **Không chốt khe 0,5 mm bằng lắp cứng.** Yêu cầu xưởng/lắp ráp:
1. Làm mount POM dạng **lỗ slot ±0,5 mm theo Z** (hoặc dùng shim 0,5/1,0 mm) để chỉnh khe.
2. Lắp đặt và đo bằng feeler gauge vòng quanh 3 vị trí (trái/giữa/phải): chấp nhận **khe 0,8–1,2 mm**
   (tối thiểu tuyệt đối 0,5 mm, không chạm đai); ghi giá trị thực.
3. Quay tay 2 vòng không cọ; chạy run-up 0→500 rpm, dừng ngay nếu nghe/cảm biến rung bất thường.
4. Nếu không thể slot, tăng chiều cao đặt scraper lên khe danh nghĩa **1,0 mm** (sửa mount +0,5 mm).

## 4. Yêu cầu xưởng trả về

- Bản vẽ/nesting có bù kerf, K-factor uốn thực tế, bán kính uốn tối thiểu, hướng cán.
- Xác nhận warning track frame neck 0,203 mm; đề xuất sửa nếu không cắt được.
- Báo giá, thời gian, chứng chỉ vật liệu SS304, dung sai đo thực tế và ký DFM.

Chi tiết yêu cầu: `03_DFM_request.md`; checklist: `01_DFM_checklist.csv`.
