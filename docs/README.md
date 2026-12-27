# Tài liệu

- [requirements.md](requirements.md) — yêu cầu đã chốt, thông số, tiêu chí nghiệm thu, điểm mở.
- [system-design.md](system-design.md) — kiến trúc, thiết kế hệ, link/joint, kế hoạch CAD, kết quả P0.
- [balance-mass-cog.md](balance-mass-cog.md) — bảng khối lượng datasheet, CoG tổng, layout cân bằng
  (pin phải/trước, hộp điều khiển phải, đối trọng 8 kg) và cảnh báo vượt mục tiêu khối lượng.
- [mass-audit-reduction.md](mass-audit-reduction.md) — audit từng part CAD/BOM, kiểm tra trùng,
  phương án giảm về 70–80 kg, 3 trade-off bắt buộc, cân bằng không đối trọng và phanh/lực kéo.
- [mass-audit-90kg.md](mass-audit-90kg.md) — kiểm tra cấu hình chốt trước P6: 90 kg, xích
  180×60×36, không nhôm, hộp in 3D ASA/PETG, bỏ đối trọng; kết quả không đạt và các nút chặn.
- [mechanical/p6-assembly.md](mechanical/p6-assembly.md) — P6 cấu hình ~140 kg: assembly, BOM,
  layout pin/hộp 3D thấp trên mạn phải, CoG +5,6 mm, áp lực 4,77 kPa, phanh/lực kéo, 0 interference.
- [production-gate-checklist.md](production-gate-checklist.md) — checklist BOM/STEP/DXF, weld/FAT,
  khe bùn track, rung 50/100 Hz; [vibration-test-plan.md](vibration-test-plan.md) — kế hoạch đo.
- [../DFM/README.md](../DFM/README.md) — gói DFM 5 DXF gửi xưởng (kerf/bù uốn/dung sai scraper);
  [../test-records/GATE_STATUS.md](../test-records/GATE_STATUS.md) — gate đang CLOSED, biểu mẫu biên bản.
- [dfm-verification-status.md](dfm-verification-status.md) — bảng trạng thái DFM/verification theo 6 cụm;
  [../test-records/METADATA_STANDARD.md](../test-records/METADATA_STANDARD.md) — metadata chuẩn 4 CSV.
- [status-label-register.md](status-label-register.md) — nhãn BASELINE_CAD / PROVISIONAL_DFM /
  PENDING_TEST / UNVERIFIED_CERT; [cad-systems-review-eb1f63d.md](cad-systems-review-eb1f63d.md) — biên bản rà soát.
- `mechanical/`, `electrical/`, `navigation/`, `decisions/` — tài liệu chi tiết bổ sung theo giai đoạn.

Trạng thái hiện tại: P0 (khối bao CAD) đã dựng; trước khi làm P1 phải chốt C-01…C-06 trong
`requirements.md` §7.
