# DFM request to sheet-metal shop — P6 claw_robot

Please review the five DXF files in this package for manufacturability and quote.

1. Confirm material SS304 sheet thickness per `01_DFM_checklist.csv`; quantities per table.
2. Apply your **laser/waterjet kerf compensation**; our DXF contours are nominal (uncompensated).
   Please report kerf/offset used and send the nested cut files for sign-off.
3. Confirm the **guard ring** flat blank: 988.03×70 mm, SS304 1.5 mm, rolled to mean diameter
   314.5 mm (mean radius 157.25, inner 156.5, outer 158), seam welded. Our blank length uses
   K=0.5 neutral axis at mid-thickness. Please confirm your K-factor / springback; with K=0.33
   the length would be ~986.4 mm. Roll a trial piece before cutting the production blank.
4. Review `track_frame_plate_2mm.dxf`: automated check reports a **0.203 mm neck** at ARC #30
   between a cut-out and the outer contour (below 2 mm guideline). Please confirm whether it
   can be cut reliably or propose an outline change for our approval. Do not change geometry
   without written approval.
5. `p4_guard_top_2mm.dxf` is a 360/180-sided closed polyline approximation of R158/R45
   (chord error ~0.006 mm) to avoid an exporter seam artifact. You may replace it with true
   R158/R45 circles in CAM; confirm which you use.
6. General tolerances: outer profile ±0.2 mm, holes ±0.15 mm, flatness 0.3 mm (carrier 0.2 mm),
   deburr both faces. No edge chamfer >0.2 mm at weld zones. Provide material certificate.
7. **POM scraper mount fit (not in the DXF):** our CAD nominal scraper-to-belt gap is 0.5 mm,
   but tolerance stack can close it. Please make the two POM mounts with **Z slots ±0.5 mm**
   (or supply 0.5/1.0 mm shims) so assembly can set the gap to **0.8–1.2 mm** (never contact).
   Report if this is feasible; do not hard-fix the scraper at 0.5 mm.
8. Return marked-up DFM drawings, quotation, lead time, and any deviation request. This is a
   prototype/DFM package only; production gate is not yet released.

## Industry Benchmark / Target Spec — 3 điểm chặn (BENCHMARK_REFERENCE / PENDING_SHOP_CONFIRM)

9. **Track frame neck 0,203 mm (ARC #30) — `BENCHMARK_REFERENCE`:** với SS304 2–3 mm cắt laser fiber,
   kerf thực tế thường **0,15–0,25 mm**; cổ hẹp tối thiểu nên **≥1,0× độ dày** (tốt nhất **≥1,5–2,0 mm**).
   Neck 0,203 mm dưới ngưỡng này. **`PENDING_SHOP_CONFIRM`:** xưởng xác nhận có cắt được không; nếu không,
   đề xuất bo cung **R1,5–2,0 mm** hoặc cắt mở rãnh **≥2 mm** tại vùng neck (local ≈ −338,43; −52,85 mm)
   gửi thiết kế duyệt. Không tự sửa geometry baseline `eb1f63d`.
10. **Guard ring K-factor/springback — `BENCHMARK_REFERENCE`:** uốn nguội SS304 thực tế **K = 0,33–0,42**;
    DXF hiện 988,03 mm ở K=0,5 so với ≈986,4 mm ở K=0,33. **`PENDING_SHOP_CONFIRM`:** đề xuất tạm
    **K = 0,33–0,38**; xưởng xác nhận K/springback và **bắt buộc uốn thử bend coupon dài 100 mm trên đúng
    cuộn tôn SS304 1,5 mm** trước khi cắt loạt; đo đường kính/khe hàn và ghi chiều dài phôi thực dùng.
11. **Scraper revB & POM fasteners — `BENCHMARK_REFERENCE`:** slot Z ±0,5 mm + shim 0,5/1,0 mm để đạt khe
    thực tế **0,8–1,2 mm** (min 0,5 mm, không chạm; worst-case stack ±0,8 mm). **Cấm Loctite 243/threadlock
    trên POM/PA6-GF** (ESC/nứt); bắt buộc nyloc hoặc khóa cơ khí, ren kim loại. **`PENDING_SHOP_CONFIRM`:**
    xưởng xác nhận làm slot/shim POM và vật tư khóa ren phi threadlock; không đổi khe CAD baseline 0,5 mm.
