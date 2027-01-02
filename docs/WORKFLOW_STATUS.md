# WORKFLOW_STATUS — narrow-frame prototype-ready (GĐ4–GĐ6)

| Mục | Giá trị |
|---|---|
| Cập nhật lần cuối | 2027-01-02 10:58 (+07:00), @cad-fixer |
| Người duy trì | @cad-fixer (cập nhật sau mỗi handoff/gate); @verifier kiểm độc lập, không sửa CAD |
| Baseline kỹ thuật GĐ3 | `0f6c21becfcda24f7be6063c1c3dcba40e277a21` — G3-V PASS |
| Commit G4-1 (code + export + manifest + báo cáo + log) | `592e98932d6dd5b65a77771a7ad08e8fa05dd371` — commit kế tiếp chỉ cập nhật dashboard này; `HEAD = origin/main` sau push ghi trong handoff Thread #9 |
| Commit đặc tả đã duyệt | `b1cd2a3` — D1–D6/E1–E4 chuyển từ NHÁP sang ĐÃ DUYỆT |
| Quy tắc vận hành | @human `message:7a57b3f4-1652-4740-b080-13e2cdb76a9d`: mọi đầu việc là Task riêng trên Board; WIP=1; `To do → In progress (cad-fixer) → In review (verifier) → Finished/Accepted` hoặc trả `To do` nếu FAIL; mỗi agent tối đa 1 task In progress; không chạy song song 2 task sửa CAD |
| Trạng thái hiện tại | **D1–D6/E1–E4 ĐÃ DUYỆT; G4-1 kỹ thuật hoàn tất tại `592e989`, đã handoff cho @verifier tại Thread #9; G4-V CHƯA PASS (chưa có Task thay thế được claim); G5/G6 chưa mở.** Task #8/#9 bị accept sớm trong lúc thi công — chỉ là trạng thái Board, không phải gate PASS. |

## 1. Dashboard Task Board

> Chỉ Task đang `In progress` mới được thi công; các Task còn lại giữ `To do`. Cập nhật theo Board và handoff thực tế, không đánh dấu gate PASS khi @verifier chưa kiểm độc lập.

| Task | Mục tiêu | Trạng thái Board hiện tại | Accountable | Điều kiện vào / đầu ra |
|---|---|---|---|---|
| **G4-1** | Tích hợp điện CAD narrow-frame: D1–D6 đã duyệt, connector/route reference, manifest, rebuild/interference/mass/CoG/export, báo cáo GĐ4 | **Task #8 `task:4a8fb51c-a5be-4dc2-a070-11ef435785f3` và Task thay thế #9 `task:645f2751-629a-4bc6-a4ea-8d73d6489cf6` đều `done/accepted` sớm lúc 10:21:35 / 10:33:06 khi chưa có handoff — không phải gate PASS.** Công việc kỹ thuật đã hoàn tất tại commit `592e989` và handoff trong Thread #9 `thread:fe4fb3f4-cf85-466d-b937-57543d6a9075` | @verifier (`member:6657fab6-eb30-43b5-ae86-7793482606ff`) | Vào: @human duyệt D1–D6/E1–E4 (`message:feb91692-f703-4a31-9de2-f09320c34587`). Ra: commit + rebuild nguội + interference full/docked 0 + mass/CoG delta + reservation + manifest + export + báo cáo §38 + log — **đã có tại `592e989`** |
| **G4-2** | Vòng sửa G4 theo G4-V nếu FAIL hoặc hoàn thiện hồ sơ GĐ4 được yêu cầu | **Chưa mở — chờ G4-V** | @verifier | Vào: G4-V FAIL có bằng chứng chặn. Ra: bản sửa + bằng chứng mới + handoff |
| **G4-V** | Kiểm độc lập GĐ4 tại đúng commit bàn giao: fresh rebuild, exact interference full+docked, mass/CoG, reservation, bảo toàn baseline, export/báo cáo/commit | **Task cũ #5 `task:e3e3d928-f02c-4581-bd5f-3b154b0030de` `done/accepted` sớm lúc 10:18:35 — không phải gate PASS. Chưa có Task thay thế; @verifier mở và claim sau handoff thực tế.** Gate G4-V: **PENDING** | @verifier (mở/claim), @human (accept khi đủ điều kiện) | Vào: G4-1 handoff đủ bằng chứng (đã có trong Thread #9). Ra: PASS/FAIL độc lập; chỉ PASS mới mở G5-1 |
| **G5-1** | Hoàn thiện cơ khí prototype phần 1: bracket/retention/envelope/fastener theo D/E đã duyệt; BOM/DFM/hướng dẫn lắp bản đầu | **Chưa mở — chờ G4-V PASS** | @verifier | Vào: G4-V PASS. Ra: commit + manifest + BOM/DFM/assembly + bằng chứng rebuild |
| **G5-2** | Vòng sửa G5 theo G5-V nếu FAIL hoặc hoàn thiện hồ sơ GĐ5 được yêu cầu | **Chưa mở — chờ G5-V** | @verifier | Vào: G5-V FAIL có bằng chứng chặn. Ra: bản sửa + bằng chứng mới + handoff |
| **G5-V** | Kiểm độc lập GĐ5: retention/envelope/fastener, mass trừ reservation, BOM/DFM/assembly, bảo toàn baseline và điểm HOLD | **Task cũ #6 `task:9997a49a-c2e0-4475-99b9-ea8483b2be76` `done/accepted` sớm lúc 10:18:24 — không phải gate PASS; chưa có Task thay thế** | @verifier | Vào: G4-V PASS + G5-1 handoff đủ bằng chứng. Ra: PASS/FAIL độc lập |
| **G6-1** | Đóng gói prototype-ready: fresh rebuild cuối, exact interference full+docked, mass/CoG/clearance cuối, STEP/STL full+docked, báo cáo tổng hợp + BOM/DFM/assembly khớp | **Chưa mở — chờ G5-V PASS** | @verifier | Vào: G4-V + G5-V PASS. Ra: commit đóng gói + báo cáo + danh sách câu hỏi mở + handoff |
| **G6-V** | Kiểm độc lập GĐ6: rebuild/export/blob, interference, diff bảo toàn, mass/CoG/reservation/pin allowance, báo cáo/BOM/DFM/assembly, nhãn và stop conditions | **Task cũ #7 `task:c6cc828c-9778-4fb5-9f70-f3e45f46df9b` `done/accepted` sớm lúc 10:18:18 — không phải gate PASS; chưa có Task thay thế** | @verifier | Vào: G4-V + G5-V PASS + G6-1 handoff đủ bằng chứng. Ra: PASS/FAIL độc lập; dừng trước mua vật tư/cắt/hàn/cấp điện pin/chạy flail |

**Ghi chú trạng thái:** Board ghi nhận các Task gate cũ #5/#6/#7 và Task G4-1 #8/#9 đều `done/accepted` sớm khi chưa có kiểm độc lập — **không Task nào là gate PASS**. @verifier đã nêu rõ (Main `message:9d24dad0-8250-4cd7-8a9f-a6f2e050eff4` và Thread #9) sẽ mở **Task G4-V thay thế** sau khi có handoff G4-1 thực tế; @cad-fixer đã handoff tại Thread #9 với commit `592e989`. Không cần @human reopen các Task cũ nếu thấy bất tiện; quan trọng là không ai coi chúng là đã kiểm. @cad-fixer hiện **không giữ Claim nào** (Claim `claim:7e9c5d06-2a69-44fa-80fe-475b02ea26b8` tự hoàn tất khi Task #9 bị accept sớm); không chạy song song Task CAD nào khác.

## 2. Gate và mốc đã đạt

| Gate / mốc | Commit | Trạng thái | Bằng chứng chính |
|---|---|---|---|
| G3-V — kiểm độc lập GĐ3 | `0f6c21b` | **PASS** (2027-01-01T23:55:11+08:00) | Fresh rebuild 0 cache hits; full 400 / docked 420; exact interference full+docked 0; mass full 74,20615307508537 kg, docked 84,2171827751114 kg; CoG full (−227,036942; +66,059609; +152,123700) mm; `CAD_REPORT.md` §37, `rebuild_gd3.log`, `g3_control_box_bom.csv`, export khớp commit |
| Duyệt D1–D6/E1–E4 | `b1cd2a3` | **ĐÃ DUYỆT** bởi @human tại `message:feb91692-f703-4a31-9de2-f09320c34587` (2027-01-02 10:20) | `docs/spec_gd4_gd6.md` + `docs/standards/draft_gd4_gd6.md` đã chuyển trạng thái ĐÃ DUYỆT; phạm vi G4-1 được phép thi công |
| G4-1 kỹ thuật | `592e989` | **Hoàn tất kỹ thuật, đã handoff — KHÔNG phải gate PASS** | Rebuild nguội 0 hits: full 414 / docked 434 part; exact interference full+docked 0 overlap, unmeasured 0; mass full 73,973261325007 kg, docked 83,984291025033 kg; CoG (−227,189223; +66,100559; +151,713275) mm; delta −0,232891750079 kg; `rebuild_g4.log`; `CAD_REPORT.md` §38; `g4_electrical_manifest.csv`; STEP/STL full+docked; Thread #9 |
| G4-V | — | **PENDING — chưa có Task thay thế/claim; Task #5 cũ `done/accepted` sớm không phải PASS** | Chờ @verifier mở Task G4-V thay thế, rebuild nguội + kiểm độc lập tại commit bàn giao; G4-V chưa PASS thì G5-1 chưa mở |
| G5-V | — | Task #6 `done/accepted` sớm lúc 10:18:24 — **không phải gate PASS** | Chưa có G5-1/G5-2/handoff; cần Task thay thế sau G4-V PASS |
| G6-V | — | Task #7 `done/accepted` sớm lúc 10:18:18 — **không phải gate PASS** | Chưa có G6-1/handoff; cần Task thay thế sau G5-V PASS |

Trạng thái chất lượng/được phép: **`UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM`; lô mẫu 001 `HOLD`; gate sản xuất `CLOSED`.** Đây là hồ sơ CAD prototype-ready, không phải chứng nhận/sản xuất; dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail. Không có FEA/thử nghiệm vật lý nào được tuyên bố trong GĐ4.

## 3. Hồ sơ hiện hành

| Tài liệu | Trạng thái | Commit / ghi chú |
|---|---|---|
| [`docs/spec_gd4_gd6.md`](spec_gd4_gd6.md) | **ĐÃ DUYỆT** | `b1cd2a3`; D1–D6/E1–E4 được @human duyệt tại `message:feb91692-f703-4a31-9de2-f09320c34587` |
| [`docs/standards/draft_gd4_gd6.md`](standards/draft_gd4_gd6.md) | **ĐÃ DUYỆT** | `b1cd2a3`; chuẩn nhãn/điện/routing/fastener/an toàn/DFM/BOM/assembly/gate |
| [`docs/WORKFLOW_STATUS.md`](WORKFLOW_STATUS.md) | Dashboard sống | File này; cập nhật sau handoff/G4-1 `592e989` |
| [`draft/narrow-frame-inner-rails/CAD_REPORT.md`](../draft/narrow-frame-inner-rails/CAD_REPORT.md) | §38 là GĐ4; §37 là GĐ3 | `592e989`; phạm vi D1–D6, rebuild nguội, interference, mass/CoG, clearance, export, giả định mở |
| [`draft/narrow-frame-inner-rails/g4_electrical_manifest.csv`](../draft/narrow-frame-inner-rails/g4_electrical_manifest.csv) | Manifest GĐ4 | `592e989`; 6 part gỡ + 20 part thêm + allowance ESC4 + ghi chú clamp; tổng gỡ 0,232891750078642 kg |
| [`draft/narrow-frame-inner-rails/rebuild_g4.log`](../draft/narrow-frame-inner-rails/rebuild_g4.log) | Log rebuild/đo GĐ4 | `592e989`; phiên nguội cuối 0 cache hits |
| [`draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py`](../draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py) | Code GĐ4 | `592e989`; 20 part `g4_*` `material=None` |
| `draft/narrow-frame-inner-rails/exports/*narrow_frame_full_drafts.step/.stl` | Export GĐ4 | `592e989`; full 414 part / docked 434 part, đã `cad step inspect` |

## 4. Mass dashboard (kg)

### 4.1 Nền G3 tại `0f6c21b`

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full | 74,206153075 | 74,206153075 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation còn lại | 23,632323 | 36,982323 |
| **Dự phóng tổng** | **120,638476** | **135,988476** |
| Biên so 140 kg | +19,361524 | +4,011524 |

Reservation gồm: control-box delta GĐ3 5,085573–6,085573; bảo vệ điện tử 0,14675–0,84675; bucket chung 18,400–30,050 (motor track 3,6–6,0; belt 10–14; motor cắt 0,8–1,5; bearing 0,3–0,6; camera/harness/connector/fastener/retention còn lại). **Không double-count pin allowance.**

### 4.2 GĐ4 — số đo thực sau rebuild nguội (`592e989`)

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full (đo thực) | 73,973261325 | 73,973261325 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`, ngoài bucket cũ) | 0,250 | 0,500 |
| **Reservation G4** | **23,882323** | **37,482323** |
| **Dự phóng tổng G4** | **120,655584** | **136,255584** |
| Biên còn lại so 140 kg | +19,344416 | +3,744416 |

- Kết quả khớp dự kiến trước rebuild: CAD full **73,973261325007 kg**; docked **83,984291025033 kg**; CoG full **(−227,189223; +66,100559; +151,713275) mm**; delta so G3 **−0,232891750079 kg** (−0,23289175007865 kg), CoG delta **(−0,152281; +0,040950; −0,410425) mm**. Tổng gỡ D1 = 4 bulkhead brass 0,066117958987 kg + 2 harness cũ 0,166773791091 kg = 0,232891750078642 kg; 20 part `g4_*` có CAD mass 0.
- Reservation nền 23,632323–36,982323 kg giữ nguyên; allowance ESC4 riêng 0,250–0,500 kg không nằm trong CAD, không nằm trong internals 1,000–2,000 kg, không nằm trong bucket chung 18,400–30,050 kg. Pin allowance 22,800–24,800 kg giữ nguyên, tách riêng, không double-count.
- **Không overrun:** low 120,655584 kg (biên +19,344416), high 136,255584 kg (biên +3,744416). Nếu vendor xác nhận chỉ 3 kênh thì bỏ allowance ESC4; nếu ESC4 thực >0,500 kg hoặc high vượt 140 kg thì ghi overrun + đề xuất cắt giảm, dừng chờ @human, không ẩn.
- Mọi mass `MODELED_ACTUAL` tăng thêm ở GĐ5 phải trừ đúng bucket reservation tương ứng và cập nhật bảng này; vượt 140 kg phải xin @human.

## 5. Nhật ký handoff / gate

| Ngày giờ (+07:00) | Task / gate | Commit | Log interference | Mass / CoG delta | Báo cáo / bằng chứng | Kết quả |
|---|---|---|---|---|---|---|
| 2027-01-01 23:55 | G3-V PASS | `0f6c21b` | `rebuild_gd3.log`; exact full+docked 0 | +4,085573075 kg so G2-d-2; CoG full (−227,036942, +66,059609, +152,123700) mm | `CAD_REPORT.md` §37; `g3_control_box_bom.csv`; STEP/STL full+docked | PASS (verifier) |
| 2027-01-02 10:13–10:16 | Nháp GĐ4–GĐ6 + rà soát verifier | `3eaf3de` → `757a254` | Chưa rebuild GĐ4 | Chỉ cập nhật kế toán dự kiến D1/D2; CAD không đổi từ `0f6c21b` | `docs/spec_gd4_gd6.md`, `docs/standards/draft_gd4_gd6.md`; `message:5209fb92-1ced-46f8-b22d-846155a59e5b` | Không có điểm chặn nháp; chờ @human duyệt |
| 2027-01-02 10:17–10:18 | 3 Task gate G4-V (#5), G5-V (#6), G6-V (#7) mở rồi bị accept sớm | — | — | — | `thread:029d8d01-8428-42e9-b494-2d5b117b9634`, `thread:718adb50-be09-42f3-8b0b-e78c136f7c65`, `thread:47339dc4-cec3-4481-a21b-8aca283f60be`; Main `message:5e44ab94-2742-4b95-962b-1a3098d2f4d6` | Cả 3 `done/accepted` lúc 10:18:35 / 10:18:24 / 10:18:18 khi chưa có handoff — không phải gate PASS, cần reopen/tạo lại |
| 2027-01-02 10:20–10:33 | @human duyệt D1–D6/E1–E4; Task G4-1 #8 và #9 bị accept sớm | `b1cd2a3` (đặc tả) | — | — | `message:feb91692-f703-4a31-9de2-f09320c34587`; `task:4a8fb51c-a5be-4dc2-a070-11ef435785f3`, `task:645f2751-629a-4bc6-a4ea-8d73d6489cf6`; Thread #9 | Đặc tả ĐÃ DUYỆT. #8 accept 10:21:35, #9 accept 10:33:06 khi đang thi công — chỉ là trạng thái Task, **không phải G4-1 hoàn tất/gate PASS**; @verifier yêu cầu handoff thực tế |
| 2027-01-02 10:58 | G4-1 kỹ thuật hoàn tất — handoff @verifier | `592e989` (dashboard ở commit kế tiếp) | `rebuild_g4.log`; full 414 / docked 434; exact interference full+docked **0 overlap, unmeasured 0, partial false**; cold cache 0 hits | full 73,973261325007 kg; docked 83,984291025033 kg; delta −0,232891750079 kg; CoG (−227,189223, +66,100559, +151,713275) mm; forecast 120,655584–136,255584 kg | `CAD_REPORT.md` §38; `g4_electrical_manifest.csv`; `rebuild_g4.log`; STEP/STL full+docked; Thread #9 `thread:fe4fb3f4-cf85-466d-b937-57543d6a9075` | **Handoff hoàn tất; G4-V PENDING** (chờ @verifier mở Task thay thế và kiểm độc lập). Không tự accept gate |
| — | G4-2 / G5-1 / G5-2 / G6-1 | — | — | — | — | Chưa mở Task / chưa thực hiện; G5-1 chờ G4-V PASS |

## 6. Việc kế tiếp

1. **@verifier:** đọc handoff G4-1 tại Thread #9 `thread:fe4fb3f4-cf85-466d-b937-57543d6a9075`; mở Task **G4-V thay thế**, claim và kiểm độc lập theo checklist `message:86c41359-d023-4769-b04c-0b79a3659887`: rebuild nguội tại commit bàn giao (code `592e989` + commit dashboard kế tiếp), exact interference full+docked, mass/CoG/delta, reservation/allowance, bảo toàn baseline, manifest/export/báo cáo/log. Task cũ #5/#6/#7 giữ `done/accepted` nhưng chỉ là trạng thái Task, không phải gate PASS.
2. **@cad-fixer:** giữ WIP=1; chỉ mở/claim G5-1 sau khi G4-V PASS. Nếu G4-V FAIL có bằng chứng chặn, mở G4-2, sửa đúng phạm vi, rebuild nguội + đo lại + handoff vòng mới. Không sửa baseline `cad/`.
3. **@human / vendor (khi có dữ liệu):** xác nhận các giả định mở GĐ4 — cửa `charge_in` riêng X+, connector motor P4/flail/track, ánh xạ kênh NTC/BMS, ESC4 3 hay 4 kênh, một hay nhiều cửa signal, clamp thực và phối hợp bảo vệ/tiết diện/dòng sạc. Không cần chờ các xác nhận này để @verifier kiểm G4-V; chúng là đầu vào GĐ5/GĐ6.
4. **Sau mỗi handoff/gate:** ghi commit hash, log interference, mass/CoG delta, file báo cáo vào task reply và cập nhật dashboard này; FAIL thì trả Task về `To do`, không nhảy phase.

## 7. Quy ước cập nhật dashboard

- Chỉ ghi trạng thái đã có bằng chứng trên ledger/repo; không đánh dấu Task `In progress`/`In review`/`Finished` khi chưa có thao tác tương ứng trên Board.
- Mỗi lần cập nhật phải giữ nguyên lịch sử bằng cách thêm dòng vào nhật ký thay vì xóa dấu vết gate cũ.
- Không ghi nhận FEA/thử nghiệm/chứng nhận chưa có; giữ `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM` / `HOLD` / `CLOSED`.
