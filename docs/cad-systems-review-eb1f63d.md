# CAD & Systems Review — P6 claw_robot (CAD baseline `eb1f63d`)

Ngày rà soát: 2026-12-27. Vai trò: CAD & Systems Review. Phạm vi: kiểm tra tuân thủ nguyên tắc
trước nghiệm thu thực tế; **không sửa geometry CAD, không đổi kích thước danh nghĩa, không đóng gate**.

## Kết luận

**PASS về ranh giới tài liệu/geometry; gate vẫn HOLD/CLOSED.** CAD geometry ở baseline `eb1f63d`;
`git diff --name-only eb1f63d..HEAD` (tại thời điểm rà soát trước khi tạo ghi chú này) không có
`cad/`, `.step`, `.stl` nào thay đổi — các commit sau baseline chỉ là tài liệu/CSV/DFM zip. Không có
biên bản test vật lý nào. Hai điểm DFM (neck 0,203 mm; K-factor/guard ring) và scraper baseline 0,5 mm
không bị ghi đè.

## Review theo nguyên tắc

| # | Nguyên tắc | Kết quả rà soát | Bằng chứng / hành động |
|---:|---|---|---|
| 1 | Không tự sửa CAD/nominal; không tự đóng gate khi chưa có DFM/duyệt thực nghiệm | **COMPLIANT** | `eb1f63d` là CAD baseline; các thay đổi sau chỉ docs. `test-records/GATE_STATUS.md` = CLOSED; DFM responses = trống; prototype batch 001 = HOLD. |
| 2 | Tham số DFM/mỏi/nhiệt/lưu lượng/độ bền liên kết kế thừa baseline và gắn nhãn rõ | **COMPLIANT after review** | Đã lập [status-label-register.md](status-label-register.md) với `BASELINE_CAD`, `PROVISIONAL_DFM`, `PENDING_TEST`, `UNVERIFIED_CERT`. Các tham số chưa đo (baffle ~52%, torque 1,0–1,2 N·m, khe 0,8–1,2 mm, IP67, bán kính uốn) được ghi là provisional/pending, không phải PASS. |
| 3 | Giữ ranh giới 2 điểm DFM + scraper revB (CAD 0,5 mm vs hướng dẫn slot/shim 0,8–1,2 mm) | **COMPLIANT** | `DFM/03_DFM_request.md`, `DFM/05_mandatory_responses.md`, `DFM/06_HOLD_CLOSED_Gate_Brief.md` giữ nguyên câu hỏi neck 0,203 mm và K-factor/guard ring; `scraper-revB-assembly.svg` là hướng dẫn chế tạo/lắp đặt, CAD baseline vẫn 0,5 mm. |
| 4 | Cấm threadlock trên POM; tách fasteners/threadlock 0,9 kg vs misc 0,6 kg | **FIXED một mâu thuẫn tài liệu** | Rà soát phát hiện `bom/p6_fasteners_threadlock.csv` còn ghi `Loctite 243 + nyloc` cho vít mount scraper POM và `Loctite 243 on non-pivot threads` cho track set có POM hub. **Đã sửa CSV**: POM scraper mount = **nyloc/bu lông hoặc metal insert, KHÔNG threadlock trên POM**; track set = Loctite chỉ trên metal non-pivot, không trên POM. Các dòng kim loại khác giữ Loctite 243. BOM mass split 0,9/0,6 kg giữ nguyên. Không sửa CAD. |
| 5 | Phân biệt FEA tĩnh và chứng nhận mỏi chu kỳ | **COMPLIANT** | `p6-weld-fat-map.md` ghi rõ `FAT80_fillet3mm` là design intent/target; FEA hậu-pad **90,43 MPa, SF 2,764, võng 0,243 mm** là static 3g evidence, **không phải FAT 80**; cần FAT-class/notch assessment + weld coupon + NDT + strain gauge. |

## Findings / actions

1. **Finding (Medium, documentation) — FIXED:** BOM fastener ghi threadlock trên vít mount POM.
   Đã sửa trong `bom/p6_fasteners_threadlock.csv`; không ảnh hưởng CAD/mass.
2. **Open item:** chưa có phản hồi DFM xưởng cho (i) neck 0,203 mm, (ii) K-factor/guard ring; lô mẫu
   001 HOLD; không tự trả lời thay xưởng.
3. **Open item:** 4 CSV test (a)–(d) trống dữ liệu; `GATE_STATUS.md` CLOSED; không cấp gate.
4. **Open item:** FAT 80/notch fatigue chưa được chứng nhận; nhãn CAD chỉ là target.

## Status tóm tắt

- Gate: **HOLD / CLOSED**.
- CAD: `BASELINE_CAD` tại `eb1f63d`, 234/13/247 part, 127,67 kg, 0 interference; không chỉnh sửa.
- DFM parameters: `PROVISIONAL_DFM`; test: `PENDING_TEST`; FAT/weld life: `UNVERIFIED_CERT`.
- Tài liệu đối chiếu: [dfm-verification-status.md](dfm-verification-status.md),
  [status-label-register.md](status-label-register.md), [test-records/GATE_STATUS.md](../test-records/GATE_STATUS.md).
