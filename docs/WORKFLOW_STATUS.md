# WORKFLOW_STATUS — narrow-frame prototype-ready (GĐ4–GĐ6)

| Mục | Giá trị |
|---|---|
| Cập nhật lần cuối | 2027-01-02 10:18 (+07:00), @cad-fixer |
| Người duy trì | @cad-fixer (cập nhật sau mỗi handoff/gate); @verifier kiểm độc lập, không sửa CAD |
| Baseline kỹ thuật GĐ3 | `0f6c21becfcda24f7be6063c1c3dcba40e277a21` — G3-V PASS |
| `HEAD = origin/main` tài liệu | `757a2546e83992527d07abbe49ab5c9b2091e2e1` — chỉ thêm/cập nhật 2 file nháp GĐ4–GĐ6 |
| Quy tắc vận hành | @human `message:7a57b3f4-1652-4740-b080-13e2cdb76a9d`: mọi đầu việc là Task riêng trên Board; WIP=1; `To do → In progress (cad-fixer) → In review (verifier) → Finished/Accepted` hoặc trả `To do` nếu FAIL; mỗi agent tối đa 1 task In progress; không chạy song song 2 task sửa CAD |
| Trạng thái hiện tại | **NHÁP GĐ4–GĐ6 chờ @human duyệt D1–D6/E1–E4; Board: G4-V (#5), G5-V (#6), G6-V (#7) đều đã `done/accepted` sớm khi chưa có handoff/gate PASS (không phải gate PASS); G4-1 chưa mở; chưa sửa CAD/export từ `0f6c21b`** |

## 1. Dashboard Task Board

> Không tự tạo Task trước khi @human duyệt nháp (theo yêu cầu `message:fe6780b1-1467-4111-aa3c-486ac666baea`). Khi được duyệt, @cad-fixer cập nhật trạng thái 2 file nháp rồi mở các Task riêng theo bảng dưới. Chỉ Task đang `In progress` mới được thi công; các Task còn lại giữ `To do`.

| Task dự kiến | Mục tiêu | Trạng thái Board hiện tại | Accountable đề xuất | Điều kiện vào / đầu ra |
|---|---|---|---|---|
| **G4-1** | Tích hợp điện CAD narrow-frame: D1–D5 đã duyệt, connector/route reference, manifest, rebuild/interference/mass/CoG/export, báo cáo GĐ4 | **Chưa mở — chờ duyệt nháp** | @verifier (review/accept; @human xác nhận gate) | Vào: nháp được duyệt. Ra: commit + log interference + mass/CoG delta + báo cáo + manifest + handoff |
| **G4-2** | Vòng sửa G4 theo G4-V nếu FAIL hoặc hoàn thiện hồ sơ GĐ4 được yêu cầu | **Chưa mở — chờ G4-V** | @verifier | Vào: G4-V FAIL có bằng chứng chặn. Ra: bản sửa + bằng chứng mới + handoff |
| **G4-V** | Kiểm độc lập GĐ4 tại đúng commit bàn giao: fresh rebuild, exact interference full+docked, mass/CoG, reservation, bảo toàn baseline, export/báo cáo/commit | **`done/accepted` lúc 10:18:35 — đóng sớm khi chưa có G4-1; không phải gate PASS** (Task `task:e3e3d928-f02c-4581-bd5f-3b154b0030de` #5) | @human | Vào: @human duyệt nháp + G4-1/G4-2 handoff đủ bằng chứng (hiện chưa đủ). Cần reopen/tạo lại trước khi G4-V thực sự chạy |
| **G5-1** | Hoàn thiện cơ khí prototype phần 1: bracket/retention/envelope/fastener theo D/E đã duyệt; BOM/DFM/hướng dẫn lắp bản đầu | **Chưa mở — chờ G4-V PASS** | @verifier | Vào: G4-V PASS. Ra: commit + manifest + BOM/DFM/assembly + bằng chứng rebuild |
| **G5-2** | Vòng sửa G5 theo G5-V nếu FAIL hoặc hoàn thiện hồ sơ GĐ5 được yêu cầu | **Chưa mở — chờ G5-V** | @verifier | Vào: G5-V FAIL có bằng chứng chặn. Ra: bản sửa + bằng chứng mới + handoff |
| **G5-V** | Kiểm độc lập GĐ5: retention/envelope/fastener, mass trừ reservation, BOM/DFM/assembly, bảo toàn baseline và điểm HOLD | **`done/accepted` lúc 10:18:24 — đóng sớm khi chưa có G5-1/G5-2; không phải gate PASS** (Task `task:9997a49a-c2e0-4475-99b9-ea8483b2be76` #6) | @human | Vào: G4-V PASS + handoff đủ bằng chứng (hiện chưa đủ). Cần reopen/tạo lại trước khi G5-V thực sự chạy |
| **G6-1** | Đóng gói prototype-ready: fresh rebuild cuối, exact interference full+docked, mass/CoG/clearance cuối, STEP/STL full+docked, báo cáo tổng hợp + BOM/DFM/assembly khớp | **Chưa mở — chờ G5-V PASS** | @verifier | Vào: G4-V + G5-V PASS. Ra: commit đóng gói + báo cáo + danh sách câu hỏi mở + handoff |
| **G6-V** | Kiểm độc lập GĐ6: rebuild/export/blob, interference, diff bảo toàn, mass/CoG/reservation/pin allowance, báo cáo/BOM/DFM/assembly, nhãn và stop conditions | **`done/accepted` lúc 10:18:18 — đóng sớm khi chưa có G6-1; không phải gate PASS** (Task `task:c6cc828c-9778-4fb5-9f70-f3e45f46df9b` #7) | @human | Vào: G4-V + G5-V PASS + G6-1 handoff (hiện chưa đủ). Cần reopen/ tạo lại trước khi G6-V thực sự chạy; dừng trước mua vật tư/cắt/hàn/cấp điện pin/chạy flail |

**Ghi chú trạng thái:** theo Board lúc 2027-01-02 10:18 (+07:00), **cả 3 Task gate G4-V (#5, accept 10:18:35), G5-V (#6, accept 10:18:24), G6-V (#7, accept 10:18:18) đã chuyển `done/accepted` khi chưa có G4-1/G5-1/G6-1 hoặc bất kỳ handoff/gate PASS nào — đây chỉ là trạng thái Task, KHÔNG phải gate PASS; cần @human reopen hoặc tạo lại trước khi các gate này thực sự chạy.** @verifier đã ghi nhận (Main `message:9d24dad0-8250-4cd7-8a9f-a6f2e050eff4`, 10:19:09): Task `done/accepted` không thể claim nên @verifier sẽ mở **Task thay thế** cho từng gate khi prerequisite sẵn sàng (G4-V khi có G4-1 handoff + @human duyệt D1–D6/E1–E4; G5-V sau G4-V PASS + G5 handoff; G6-V sau G5-V PASS + G6-1 handoff), rồi ghi Thread mới để dashboard cập nhật. Không cần @human reopen 3 Task cũ nếu thấy bất tiện; quan trọng là không ai coi chúng là đã kiểm. @verifier không giữ Claim nào và đã ngừng theo dõi 3 Thread đóng sớm. Các Task G4-1, G4-2, G5-1, G5-2, G6-1 **chưa có trên Board**; G4-1 chỉ mở sau khi @human duyệt D1–D6/E1–E4. Không đánh dấu `In progress`/`In review` khi chưa có Task thật.

## 2. Gate và mốc đã đạt

| Gate / mốc | Commit | Trạng thái | Bằng chứng chính |
|---|---|---|---|
| G3-V — kiểm độc lập GĐ3 | `0f6c21b` | **PASS** (2027-01-01T23:55:11+08:00) | Fresh rebuild 0 cache hits; full 400 part / docked 420; exact interference full+docked 0; mass full 74.20615307508537 kg, docked 84.2171827751114 kg; CoG full (−227.036942, +66.059609, +152.123700) mm; báo cáo `CAD_REPORT.md` §37, log `rebuild_gd3.log`, BOM `g3_control_box_bom.csv`, export STEP/STL khớp commit |
| Duyệt nháp GĐ4–GĐ6 | `757a254` | **Chờ @human duyệt D1–D6/E1–E4** | @verifier rà soát `3eaf3de`, `757a254`: không có điểm chặn nháp; số học D1/D2 khớp |
| G4-V | — | Task #5 `done/accepted` sớm lúc 10:18:35 — **không phải gate PASS** | Task `task:e3e3d928-f02c-4581-bd5f-3b154b0030de`; chưa có G4-1/handoff, cần @human reopen hoặc tạo lại trước khi thực sự kiểm G4-V |
| G5-V | — | Task #6 `done/accepted` sớm lúc 10:18:24 — **không phải gate PASS** | Task `task:9997a49a-c2e0-4475-99b9-ea8483b2be76`; chưa có G5-1/G5-2/handoff, cần @human reopen hoặc tạo lại trước khi thực sự kiểm G5-V |
| G6-V | — | Task #7 `done/accepted` sớm lúc 10:18:18 — **không phải gate PASS** | Task `task:c6cc828c-9778-4fb5-9f70-f3e45f46df9b`; chưa có G6-1/handoff, cần @human reopen hoặc tạo lại trước khi thực sự kiểm G6-V |

Trạng thái chất lượng/được phép: **`UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM`; lô mẫu 001 `HOLD`; gate sản xuất `CLOSED`.** Đây là hồ sơ CAD prototype-ready, không phải chứng nhận/sản xuất; dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail.

## 3. Hồ sơ hiện hành

| Tài liệu | Trạng thái | Commit / ghi chú |
|---|---|---|
| [`docs/spec_gd4_gd6.md`](spec_gd4_gd6.md) | NHÁP — chờ duyệt D1–D6/E1–E4 | `757a254`; §1 quyết định, §2.4 kế toán mass D1/D2, §3–§5 phạm vi, §6 câu hỏi kỹ sư/vendor |
| [`docs/standards/draft_gd4_gd6.md`](standards/draft_gd4_gd6.md) | NHÁP — cùng trạng thái | `757a254`; nhãn, chuẩn điện/routing, fastener, an toàn, DFM/BOM/assembly, gate |
| [`docs/WORKFLOW_STATUS.md`](WORKFLOW_STATUS.md) | Dashboard sống | File này; cập nhật sau mỗi handoff/gate |
| [`draft/narrow-frame-inner-rails/CAD_REPORT.md`](../draft/narrow-frame-inner-rails/CAD_REPORT.md) | Báo cáo kỹ thuật; §37 là GĐ3 | Chưa có mục GĐ4; chỉ cập nhật khi thi công Task G4-1 |

## 4. Mass dashboard (kg)

### 4.1 Nền G3 tại `0f6c21b`

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full | 74.206153075 | 74.206153075 |
| Pin allowance 8S (giữ nguyên) | 22.800 | 24.800 |
| Reservation còn lại | 23.632323 | 36.982323 |
| **Dự phóng tổng** | **120.638476** | **135.988476** |
| Biên so 140 kg | +19.361524 | +4.011524 |

Reservation gồm: control-box delta GĐ3 5.085573–6.085573; bảo vệ điện tử 0.14675–0.84675; bucket chung 18.400–30.050 (motor track 3.6–6.0; belt 10–14; motor cắt 0.8–1.5; bearing 0.3–0.6; camera/harness/connector/fastener/retention còn lại). **Không double-count pin allowance.**

### 4.2 Dự kiến GĐ4 nếu D1 full + D2 (trước rebuild — không phải mass đo)

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full (74.206153075 − 0.232891750) | 73.973261 | 73.973261 |
| Pin allowance 8S (giữ nguyên) | 22.800 | 24.800 |
| Reservation nền (giữ nguyên) | 23.632323 | 36.982323 |
| Dòng allowance ESC4 mới (`DESIGN_ASSUMPTION`, ngoài bucket cũ) | 0.250 | 0.500 |
| **Reservation GĐ4 dự kiến** | **23.882323** | **37.482323** |
| **Dự phóng tổng GĐ4 dự kiến** | **120.655584** | **136.255584** |
| Biên còn lại dự kiến | +19.344416 | +3.744416 |

- D1 full: bỏ 4 bulkhead brass **0.066117959 kg** + harness 24 V/IMU/RTK cũ **0.100701404 kg** + harness signal phải cũ **0.066072387 kg** = **0.232891750 kg**; thay bằng `g4_route_*` `material=None`. Nếu giữ harness cũ thì chỉ giảm 0.066117959 kg và không đạt yêu cầu tuyến bắt đầu tại connector hộp.
- D2: ESC4 `REFERENCE_ENVELOPE` `material=None` → CAD mass 0; allowance riêng **0.25–0.50 kg** (`DESIGN_ASSUMPTION`, chờ vendor xác nhận 3 hay 4 kênh). Nếu vendor chỉ cần 3 kênh thì bỏ dòng allowance; nếu mass thực >0.50 kg hoặc high vượt 140 kg thì báo overrun, dừng chờ @human.
- Mọi mass `MODELED_ACTUAL` tăng thêm ở GĐ5 phải trừ đúng bucket reservation tương ứng và cập nhật bảng này; vượt 140 kg phải xin @human.

## 5. Nhật ký handoff / gate

| Ngày giờ (+07:00) | Task / gate | Commit | Log interference | Mass / CoG delta | Báo cáo / bằng chứng | Kết quả |
|---|---|---|---|---|---|---|
| 2027-01-01 23:55 | G3-V PASS | `0f6c21b` | `rebuild_gd3.log`; exact full+docked 0 | +4.085573075 kg so baseline G2-d-2; CoG full (−227.036942, +66.059609, +152.123700) mm | `CAD_REPORT.md` §37; `g3_control_box_bom.csv`; STEP/STL full+docked | PASS (verifier) |
| 2027-01-02 10:13–10:16 | Nháp GĐ4–GĐ6 + rà soát verifier | `3eaf3de` → `757a254` | Chưa rebuild GĐ4 | Chỉ cập nhật kế toán dự kiến D1/D2; CAD không đổi từ `0f6c21b` | `docs/spec_gd4_gd6.md`, `docs/standards/draft_gd4_gd6.md`; `message:5209fb92-1ced-46f8-b22d-846155a59e5b` | Không có điểm chặn nháp; chờ @human duyệt |
| 2027-01-02 10:17–10:18 | 3 Task gate G4-V (#5), G5-V (#6), G6-V (#7) mở rồi bị accept sớm | — | — | — | `thread:029d8d01-8428-42e9-b494-2d5b117b9634`, `thread:718adb50-be09-42f3-8b0b-e78c136f7c65`, `thread:47339dc4-cec3-4481-a21b-8aca283f60be`; Main `message:5e44ab94-2742-4b95-962b-1a3098d2f4d6` | Cả 3 `done/accepted` lúc 10:18:35 / 10:18:24 / 10:18:18 khi chưa có handoff — không phải gate PASS, cần reopen/tạo lại |
| — | G4-1 / G4-2 / G5-1 / G5-2 / G6-1 | — | — | — | — | Chưa mở Task / chưa thực hiện |

## 6. Việc kế tiếp

1. **@human:** xác nhận duyệt **D1–D6 + E1–E4** trong bản nháp (`757a254`); nêu rõ nếu muốn đổi D2/allowance ESC4 hoặc bổ sung LiDAR/RTK/camera pad.
2. **@cad-fixer sau khi duyệt:** cập nhật trạng thái 2 file từ NHÁP → “đã duyệt theo quyết định …”, cập nhật dashboard, mở **Task G4-1** (và các Task riêng theo workflow), giữ WIP=1; chỉ bắt đầu sửa CAD khi Task G4-1 ở `In progress` và đã claim.
3. **@verifier:** không cần hành động cho đến khi có Task G4-1/handoff; sau đó mở Task thay thế cho G4-V rồi kiểm độc lập theo checklist `message:86c41359-d023-4769-b04c-0b79a3659887`; G5-V/G6-V thay thế mở sau khi gate trước PASS + có handoff. Task cũ #5/#6/#7 giữ `done/accepted` nhưng chỉ là trạng thái Task, không phải gate PASS.
4. **Sau mỗi handoff/gate:** ghi commit hash, log interference, mass/CoG delta, file báo cáo vào task reply và cập nhật dashboard này; FAIL thì trả Task về `To do`, không nhảy phase.

## 7. Quy ước cập nhật dashboard

- Chỉ ghi trạng thái đã có bằng chứng trên ledger/repo; không đánh dấu Task `In progress`/`In review`/`Finished` khi chưa có thao tác tương ứng trên Board.
- Mỗi lần cập nhật phải giữ nguyên lịch sử bằng cách thêm dòng vào nhật ký thay vì xóa dấu vết gate cũ.
- Không ghi nhận FEA/thử nghiệm/chứng nhận chưa có; giữ `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM` / `HOLD` / `CLOSED`.
