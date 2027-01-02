# WORKFLOW_STATUS — narrow-frame prototype-ready (GĐ4–GĐ6)

| Mục | Giá trị |
|---|---|
| Cập nhật lần cuối | 2027-01-02 13:28 (+07:00), @cad-fixer |
| Người duy trì | @cad-fixer (cập nhật sau mỗi handoff/gate); @verifier kiểm độc lập, không sửa CAD |
| Baseline kỹ thuật GĐ3 | `0f6c21becfcda24f7be6063c1c3dcba40e277a21` — G3-V PASS |
| Commit G4-1 (code + export + manifest + báo cáo + log) | `592e98932d6dd5b65a77771a7ad08e8fa05dd371`; dashboard G4-1 ở `90e88b64546af13236a9c6959369f99bd5b647af` — G4-V vòng 2 tại đây FAIL chỉ vì hồ sơ; đã xử lý ở G4-2 |
| Commit G4-2 (code + export + manifest + báo cáo + log) | `f46e41cc1a94790d33d5195964440cebd20952a7`; dashboard G4-2 ở `1c5bc20193f28fb486d019ccc1fa428437d6143a` — **G4-V PASS tại `1c5bc20`/`f46e41c`** |
| Commit G5-1 (code + export + manifest/BOM/DFM/assembly + báo cáo + log) | `cc85675fa8ee476d91679628638a15bad1b07010` — commit kế tiếp chỉ cập nhật dashboard này; `HEAD = origin/main` sau push ghi trong handoff Thread G5-1 |
| Commit đặc tả đã duyệt | `b1cd2a3` — D1–D6/E1–E4 chuyển từ NHÁP sang ĐÃ DUYỆT |
| Quy tắc vận hành | @human `message:7a57b3f4-1652-4740-b080-13e2cdb76a9d`: mọi đầu việc là Task riêng trên Board; WIP=1; `To do → In progress (cad-fixer) → In review (verifier) → Finished/Accepted` hoặc trả `To do` nếu FAIL; mỗi agent tối đa 1 task In progress; không chạy song song 2 task sửa CAD |
| Trạng thái hiện tại | **D1–D6/E1–E4 ĐÃ DUYỆT; G4-V PASS tại `1c5bc20`/`f46e41c` (báo cáo @verifier `message:2b42fc43-6f3d-431d-869f-3f925ed13292`, Task #12 đã được @human accept). G5-1 Task #13 `task:41d19857-e8c9-4714-9776-8620226b950b` do @cad-fixer claim, kỹ thuật hoàn tất tại `cc85675` và đang handoff @verifier; G5-V CHƯA PASS; G6 chưa mở.** |

## 1. Dashboard Task Board

> Chỉ Task đang `In progress` mới được thi công; các Task còn lại giữ `To do`. Cập nhật theo Board và handoff thực tế, không đánh dấu gate PASS khi @verifier chưa kiểm độc lập.

| Task | Mục tiêu | Trạng thái Board hiện tại | Accountable | Điều kiện vào / đầu ra |
|---|---|---|---|---|
| **G4-1** | Tích hợp điện CAD narrow-frame: D1–D6 đã duyệt, connector/route reference, manifest, rebuild/interference/mass/CoG/export, báo cáo GĐ4 | **Task #8 `task:4a8fb51c-a5be-4dc2-a070-11ef435785f3` và Task thay thế #9 `task:645f2751-629a-4bc6-a4ea-8d73d6489cf6` đều `done/accepted` sớm lúc 10:21:35 / 10:33:06 khi chưa có handoff — không phải gate PASS.** Kỹ thuật hoàn tất tại `592e989`, handoff Thread #9; G4-V vòng 2 tại `90e88b6`/`592e989` FAIL chỉ vì hồ sơ clamp/bracket, đã xử lý ở G4-2 | @verifier (`member:6657fab6-eb30-43b5-ae86-7793482606ff`) | Vào: @human duyệt D1–D6/E1–E4 (`message:feb91692-f703-4a31-9de2-f09320c34587`). Ra: commit + rebuild nguội + interference full/docked 0 + mass/CoG delta + reservation + manifest + export + báo cáo §38 + log — đã có tại `592e989`; sau reroute G4-2 được G4-V PASS |
| **G4-2** | Vòng sửa G4 sau G4-V FAIL: reroute tuyến trái +X sang X−480 để có khe dương tới `rear_clamp_2` POM; sửa tên bracket camera; rebuild nguội + exact interference + đo lại + export + cập nhật hồ sơ | **Task #11 `task:d7d3b391-94d3-4e00-8270-47ad25fd4c3e`, Thread `thread:96a5bb1a-62bf-49d4-88b8-84d368bf968f`, đã `done` (accept 14:15:48 +08).** Kỹ thuật tại `f46e41c`, dashboard `1c5bc20`; Claim `claim:db346bb5-ef5f-405d-a5ff-110ac5c5eabb` đã done lúc 14:02:45 +08. **Không phải gate PASS — G4-V vòng mới mới là gate** | @verifier (`member:6657fab6-eb30-43b5-ae86-7793482606ff`) | Vào: G4-V FAIL tại `thread:76d9e307-7a77-4c21-bac8-539c80cefc62`, báo cáo `message:e538cb93-6285-4d96-889d-7dd56cff0bb4`. Ra: bản sửa + bằng chứng mới + handoff — có tại `f46e41c`; G4-V PASS tại `1c5bc20` |
| **G4-V** | Kiểm độc lập GĐ4 tại đúng commit bàn giao: fresh rebuild, exact interference full+docked, mass/CoG, reservation, bảo toàn baseline, export/báo cáo/commit | **PASS** tại `HEAD = origin/main = 1c5bc20` (nội dung kỹ thuật `f46e41c`). Task thay thế **#12 `task:51ba4f5c-7359-4fda-a3ba-ebb58af8cf30`**, Thread `thread:cd0cc79e-d59c-4da2-8d41-cbce41bb6eb2`, đã `done/accepted` (báo cáo @verifier `message:2b42fc43-6f3d-431d-869f-3f925ed13292` lúc 13:15:40 +07 / 14:15:40 +08; @human accept 13:17:08 +07 / 14:17:08 +08). Vòng 2 trước (`#10`) FAIL chỉ vì hồ sơ — đã sửa bằng reroute + tên bracket | @verifier (kiểm độc lập), @human (accept) | Vào: handoff G4-2 tại Thread #11 (`f46e41c` + dashboard `1c5bc20`). Ra: PASS độc lập — đủ điều kiện mở G5-1 |
| **G5-1** | Hoàn thiện cơ khí prototype phần 1: bracket/retention/fastener thực modeled (A2-70/SS304) + envelope/nhãn + manifest + BOM/DFM/assembly sơ bộ; rebuild nguội, exact interference, mass/CoG/reservation, export, báo cáo §39 | **Task #13 `task:41d19857-e8c9-4714-9776-8620226b950b`, Thread `thread:4c0dc65f-e8b3-4162-8d11-2b826880767a`, `in_progress`; @cad-fixer giữ Claim `claim:858fcb11-45d9-4b4d-830f-e7b086846c28`. Kỹ thuật hoàn tất tại `cc85675`, handoff @verifier; chưa phải gate PASS** | @verifier (`member:6657fab6-eb30-43b5-ae86-7793482606ff`) | Vào: G4-V PASS tại `1c5bc20`/`f46e41c`. Ra: 78 part `g5_*` A2-70 + manifest 97 dòng + BOM 498 dòng + DFM + assembly + rebuild nguội log + STEP/STL + §39 + handoff — có tại `cc85675` |
| **G5-2** | Vòng sửa G5 theo G5-V nếu FAIL hoặc hoàn thiện hồ sơ GĐ5 được yêu cầu | **Chưa mở — chờ G5-V** | @verifier | Vào: G5-V FAIL có bằng chứng chặn. Ra: bản sửa + bằng chứng mới + handoff |
| **G5-V** | Kiểm độc lập GĐ5: retention/envelope/fastener, mass trừ reservation, BOM/DFM/assembly, bảo toàn baseline và điểm HOLD | **Task cũ #6 `task:9997a49a-c2e0-4475-99b9-ea8483b2be76` `done/accepted` sớm lúc 10:18:24 — không phải gate PASS; chưa có Task thay thế. G5-V: PENDING** | @verifier (mở/claim), @human (accept khi đủ điều kiện) | Vào: G4-V PASS + handoff G5-1 tại `cc85675`/`HEAD` sau dashboard. Ra: PASS/FAIL độc lập; chỉ PASS mới mở G6-1 |
| **G6-1** | Đóng gói prototype-ready: fresh rebuild cuối, exact interference full+docked, mass/CoG/clearance cuối, STEP/STL full+docked, báo cáo tổng hợp + BOM/DFM/assembly khớp | **Chưa mở — chờ G5-V PASS** | @verifier | Vào: G4-V + G5-V PASS. Ra: commit đóng gói + báo cáo + danh sách câu hỏi mở + handoff |
| **G6-V** | Kiểm độc lập GĐ6: rebuild/export/blob, interference, diff bảo toàn, mass/CoG/reservation/pin allowance, báo cáo/BOM/DFM/assembly, nhãn và stop conditions | **Task cũ #7 `task:c6cc828c-9778-4fb5-9f70-f3e45f46df9b` `done/accepted` sớm lúc 10:18:18 — không phải gate PASS; chưa có Task thay thế** | @verifier | Vào: G4-V + G5-V PASS + G6-1 handoff đủ bằng chứng. Ra: PASS/FAIL độc lập; dừng trước mua vật tư/cắt/hàn/cấp điện pin/chạy flail |

**Ghi chú trạng thái:** Các Task #5/#6/#7 (gate cũ), #8/#9 (G4-1) và #10 (G4-V vòng 2) từng bị accept sớm — **không phải gate PASS**. G4-V vòng 2 (#10) do @verifier vẫn hoàn tất kiểm độc lập và kết luận **FAIL** lúc 13:50:20 +08 (`message:e538cb93-6285-4d96-889d-7dd56cff0bb4`): blocker chỉ là hồ sơ `rear_clamp_2` POM 0,000000 mm và tên bracket camera. @cad-fixer mở G4-2 #11, reroute + sửa hồ sơ tại `f46e41c`, handoff Thread #11. @verifier mở Task G4-V thay thế **#12**, kiểm độc lập và **PASS** lúc 13:15:40 +07 (14:15:40 +08) tại `1c5bc20`/`f46e41c` (`message:2b42fc43-6f3d-431d-869f-3f925ed13292`); @human accept lúc 13:17:08 +07. G4-2 #11 done lúc 14:15:48 +08. @cad-fixer mở **G5-1 #13** lúc 14:18:40 +08 và claim lúc 14:18:43 +08; đây là Task CAD duy nhất đang `In progress`. **G5-V chưa PASS; @verifier cần mở Task G5-V thay thế sau handoff G5-1.** Không chạy song song Task CAD nào khác.

## 2. Gate và mốc đã đạt

| Gate / mốc | Commit | Trạng thái | Bằng chứng chính |
|---|---|---|---|
| G3-V — kiểm độc lập GĐ3 | `0f6c21b` | **PASS** (2027-01-01T23:55:11+08:00) | Fresh rebuild 0 cache hits; full 400 / docked 420; exact interference full+docked 0; mass full 74,20615307508537 kg, docked 84,2171827751114 kg; CoG full (−227,036942; +66,059609; +152,123700) mm; `CAD_REPORT.md` §37, `rebuild_gd3.log`, `g3_control_box_bom.csv`, export khớp commit |
| Duyệt D1–D6/E1–E4 | `b1cd2a3` | **ĐÃ DUYỆT** bởi @human tại `message:feb91692-f703-4a31-9de2-f09320c34587` (2027-01-02 10:20) | `docs/spec_gd4_gd6.md` + `docs/standards/draft_gd4_gd6.md` đã chuyển trạng thái ĐÃ DUYỆT; phạm vi G4-1 được phép thi công |
| G4-1 kỹ thuật | `592e989` (+ dashboard `90e88b6`) | **Hoàn tất kỹ thuật, đã handoff — KHÔNG phải gate PASS; G4-V vòng 2 FAIL chỉ vì hồ sơ, xử lý ở G4-2** | Rebuild nguội 0 hits: full 414 / docked 434 part; exact interference full+docked 0 overlap, unmeasured 0; mass full 73,973261325007 kg, docked 83,984291025033 kg; CoG (−227,189223; +66,100559; +151,713275) mm; delta −0,232891750079 kg; `rebuild_g4.log`; `CAD_REPORT.md` §38; `g4_electrical_manifest.csv`; STEP/STL full+docked; Thread #9 |
| G4-V (vòng 2) tại G4-1 | `90e88b6` / `592e989` | **FAIL** — báo cáo @verifier `message:e538cb93-6285-4d96-889d-7dd56cff0bb4` lúc 2027-01-02 13:50:20 +08 (Task #10 `done/accepted` sớm lúc 13:37:24 nhưng verifier vẫn kiểm) | Blocker: `g4_route_trunk_left_24v` chạm mặt +X `wp3c_raised_narrow_clamp_rear_2_POM` tại X−486, exact **0,000000 mm** (thể tích giao 0) trong khi hồ sơ nói không đi qua; phụ: số “camera route vs bracket 12,500” là với `g3_camera_front_bracket_plate_SS304_5mm`, không phải `camera_pad_support_bracket_SS304`. Verifier xác nhận rebuild nguội, interference full/docked 0, mass/CoG, part/nhãn, export đều đạt |
| G4-2 kỹ thuật | `f46e41c` (+ dashboard `1c5bc20`) | **Hoàn tất kỹ thuật, đã handoff; G4-V PASS tại `1c5bc20`/`f46e41c`** | Reroute tuyến trái: sau `rear_clamp_1` jog +X sang X−480 tại Y70 cho đoạn Y0…70, IMU kết thúc (−480;0;265). Exact: `rear_clamp_2` POM **2,000000 mm** (SS304 post 6,816654 mm); clamp trái 1–3 + `rear_clamp_1` POM 0,200000 / post 3,000000 mm; trunk phải min 131,000000 mm. Rebuild nguội 73,16 s, 0 hits: full 414 (6199 misses), docked 434 (4277 misses). Exact interference full: apart 300, measured 493, 0 overlap; docked: apart 5, kept 793, measured 27, 0 overlap; unmeasured 0, partial false. Mass/CoG giữ nguyên. Export mới: full STEP 6.667.123 B / STL 3.551.634 B (71.031 tam giác); docked STEP 7.034.411 B / STL 3.794.434 B (75.887 tam giác) |
| **G4-V (vòng 3)** | **`1c5bc20`** / nội dung `f46e41c` | **PASS** — @verifier `message:2b42fc43-6f3d-431d-869f-3f925ed13292` lúc 2027-01-02 13:15:40 +07 (14:15:40 +08), Thread `thread:cd0cc79e-d59c-4da2-8d41-cbce41bb6eb2`; Task #12 `task:51ba4f5c-7359-4fda-a3ba-ebb58af8cf30` `done/accepted` bởi @human lúc 13:17:08 +07 (14:17:08 +08) | @verifier tự chạy lại độc lập (rebuild nguội cách ly, exact interference full→docked, mass/CoG/delta, clearance reroute + clamp/hardware/bảo vệ, export/STEP/STL, hồ sơ/manifest/reservation) tại commit bàn giao; xem báo cáo đầy đủ tại `message:2b42fc43-6f3d-431d-869f-3f925ed13292` |
| **G5-1 kỹ thuật** | `cc85675` | **Hoàn tất kỹ thuật, đã/đang handoff @verifier — KHÔNG phải gate PASS** | 78 part `g5_*` A2-70 thực modeled; rebuild nguội 39,14 s 0 hits: full 492 part (6597 misses), docked 512 part (4675 misses); exact interference full 523 measured / docked 27 measured, **0 overlap, 0 fits, 0 unmeasured, partial false**; mass full 74,034358153 kg, docked 84,045387853 kg; CoG (−226,883106; +66,037134; +151,841218) mm; delta +0,061096828 kg; forecast 120,716681–136,316681 kg; manifest 97 dòng; BOM 498 dòng; DFM/assembly; STEP/STL full+docked; §39; `rebuild_g5.log`; Thread G5-1 |
| G5-V | — | **PENDING — Task cũ #6 `done/accepted` sớm không phải PASS; chờ @verifier mở Task thay thế sau handoff G5-1** | Chờ @verifier rebuild nguội + kiểm độc lập tại commit bàn giao G5-1 (`cc85675` + dashboard kế tiếp); G5-V chưa PASS thì G6-1 chưa mở |
| G6-V | — | Task #7 `done/accepted` sớm lúc 10:18:18 — **không phải gate PASS** | Chưa có G6-1/handoff; cần Task thay thế sau G5-V PASS |

Trạng thái chất lượng/được phép: **`UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM`; lô mẫu 001 `HOLD`; gate sản xuất `CLOSED`.** Đây là hồ sơ CAD prototype-ready, không phải chứng nhận/sản xuất; dừng trước mua vật tư, cắt/hàn, cấp điện pin, chạy flail. Không có FEA/thử nghiệm vật lý nào được tuyên bố trong GĐ4/GĐ5-1.

## 3. Hồ sơ hiện hành

| Tài liệu | Trạng thái | Commit / ghi chú |
|---|---|---|
| [`docs/spec_gd4_gd6.md`](spec_gd4_gd6.md) | **ĐÃ DUYỆT** | `b1cd2a3`; D1–D6/E1–E4 được @human duyệt tại `message:feb91692-f703-4a31-9de2-f09320c34587` |
| [`docs/standards/draft_gd4_gd6.md`](standards/draft_gd4_gd6.md) | **ĐÃ DUYỆT** | `b1cd2a3`; chuẩn nhãn/điện/routing/fastener/an toàn/DFM/BOM/assembly/gate |
| [`docs/WORKFLOW_STATUS.md`](WORKFLOW_STATUS.md) | Dashboard sống | File này; cập nhật sau G4-V PASS và handoff G5-1 `cc85675` |
| [`draft/narrow-frame-inner-rails/CAD_REPORT.md`](../draft/narrow-frame-inner-rails/CAD_REPORT.md) | §39 là GĐ5-1; §38 là GĐ4 (G4-2); §37 là GĐ3 | `cc85675`; §39 ghi 78 part G5, rebuild nguội, exact interference, clearance, mass/CoG, export, reservation, giả định mở; giữ nguyên §37/§38 |
| [`draft/narrow-frame-inner-rails/g5_mechanical_manifest.csv`](../draft/narrow-frame-inner-rails/g5_mechanical_manifest.csv) | Manifest GĐ5-1 | `cc85675`; 97 dòng / 11 cột: 78 part modeled + 1 subtotal + 8 retained G4-2 + 10 open/reservation; modeled sum 0,061096827798 kg |
| [`draft/narrow-frame-inner-rails/gd3_gd4_bom.csv`](../draft/narrow-frame-inner-rails/gd3_gd4_bom.csv) | BOM sơ bộ GĐ3–GĐ5 | `cc85675`; 498 dòng / 11 cột: 492 leaf P001…P492 + 6 dòng tổng hợp; tổng part 74,034358152804 kg; `PROVISIONAL_DFM` / `PENDING_TEST` |
| [`draft/narrow-frame-inner-rails/DFM_gd3_gd4.md`](../draft/narrow-frame-inner-rails/DFM_gd3_gd4.md) | DFM nháp GĐ3–GĐ5 | `cc85675`; `PROVISIONAL_DFM`; vật liệu, DFM theo cụm, dung sai giả định, 2 điểm HOLD baseline, câu hỏi xưởng |
| [`draft/narrow-frame-inner-rails/ASSEMBLY_gd3_gd4.md`](../draft/narrow-frame-inner-rails/ASSEMBLY_gd3_gd4.md) | Hướng dẫn lắp nháp GĐ3–GĐ5 | `cc85675`; `PENDING_TEST`; bản đồ retention G5, 11 bước lắp, torque giả định, checkpoint, giới hạn CAD |
| [`draft/narrow-frame-inner-rails/rebuild_g5.log`](../draft/narrow-frame-inner-rails/rebuild_g5.log) | Log rebuild/đo GĐ5-1 | `cc85675`; phiên nguội cuối 39,14 s, 0 cache hits; exact interference, mass/CoG, export |
| [`draft/narrow-frame-inner-rails/g4_electrical_manifest.csv`](../draft/narrow-frame-inner-rails/g4_electrical_manifest.csv) | Manifest GĐ4 | `f46e41c`; 6 part gỡ + 20 part thêm + allowance ESC4 + ghi chú clamp; tổng gỡ 0,232891750078642 kg; reroute + tên bracket camera đã sửa |
| [`draft/narrow-frame-inner-rails/rebuild_g4.log`](../draft/narrow-frame-inner-rails/rebuild_g4.log) | Log rebuild/đo GĐ4 | `f46e41c`; phiên nguội G4-2 0 cache hits, 73,16 s |
| [`draft/narrow-frame-inner-rails/cad/narrow_frame_mech_g5.py`](../draft/narrow-frame-inner-rails/cad/narrow_frame_mech_g5.py) | Code GĐ5-1 | `cc85675`; 78 part `g5_*` A2-70 `MODELED_ACTUAL`, chỉ đầu vít + long đen ngoài |
| [`draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py`](../draft/narrow-frame-inner-rails/cad/narrow_frame_draft.py) | Code assembly narrow-frame | `cc85675`; chỉ thêm `parts.extend(g5_mechanical_parts())` trong `_base_robot()` sau G4; geometry G3/G4 không đổi |
| [`draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py`](../draft/narrow-frame-inner-rails/cad/narrow_frame_electrical_g4.py) | Code GĐ4 | `f46e41c`; 20 part `g4_*` `material=None`; G4-2 chỉ đổi hình học tuyến trái |
| `draft/narrow-frame-inner-rails/exports/*narrow_frame_full_drafts.step/.stl` | Export GĐ5-1 | `cc85675`; full 492 part / docked 512 part; STEP đã `cad step inspect`, xuất lại từ document G5-1 |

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

### 4.2 GĐ4 — số đo thực sau rebuild nguội (`f46e41c` / dashboard `1c5bc20`)

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full (đo thực) | 73,973261325 | 73,973261325 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`, ngoài bucket cũ) | 0,250 | 0,500 |
| **Reservation G4** | **23,882323** | **37,482323** |
| **Dự phóng tổng G4** | **120,655584** | **136,255584** |
| Biên còn lại so 140 kg | +19,344416 | +3,744416 |

- G4 full **73,973261325007 kg**; docked **83,984291025033 kg**; CoG full **(−227,189223; +66,100559; +151,713275) mm**; delta so G3 **−0,232891750079 kg** (−0,23289175007865 kg), CoG delta **(−0,152281; +0,040950; −0,410425) mm**. Tổng gỡ D1 = 4 bulkhead brass 0,066117958987 kg + 2 harness cũ 0,166773791091 kg = 0,232891750078642 kg; 20 part `g4_*` có CAD mass 0.
- Reservation nền 23,632323–36,982323 kg giữ nguyên; allowance ESC4 riêng 0,250–0,500 kg không nằm trong CAD, không nằm trong internals 1,000–2,000 kg, không nằm trong bucket chung 18,400–30,050 kg. Pin allowance 22,800–24,800 kg giữ nguyên, tách riêng, không double-count.
- **Không overrun:** low 120,655584 kg (biên +19,344416), high 136,255584 kg (biên +3,744416). Nếu vendor xác nhận chỉ 3 kênh thì bỏ allowance ESC4; nếu ESC4 thực >0,500 kg hoặc high vượt 140 kg thì ghi overrun + đề xuất cắt giảm, dừng chờ @human, không ẩn.

### 4.3 GĐ5-1 — số đo thực sau rebuild nguội (`cc85675`)

| Hạng mục | Low | High |
|---|---:|---:|
| CAD weighed full (đo thực, gồm 78 part G5) | 74,034358153 | 74,034358153 |
| Pin allowance 8S (giữ nguyên) | 22,800 | 24,800 |
| Reservation nền (giữ nguyên, đã trừ phần G5 modeled trong bucket chung) | 23,632323 | 36,982323 |
| Allowance ESC4 riêng (`DESIGN_ASSUMPTION`, ngoài bucket cũ) | 0,250 | 0,500 |
| **Reservation G5** | **23,882323** | **37,482323** |
| **Dự phóng tổng G5-1** | **120,716681** | **136,316681** |
| Biên còn lại so 140 kg | **+19,283319** | **+3,683319** |

- **Mass G5-1 mới:** 78 part A2-70 thực modeled = **0,061096827798 kg** (làm tròn 0,061097 kg), tất cả `MODELED_ACTUAL`, weighed leaves. CAD full **74,034358152805 kg**; docked **84,045387852831 kg**. CoG full **(−226,883106; +66,037134; +151,841218) mm** (raw −226,88310595770736; 66,03713437983953; 151,84121753407047). Weighed leaves 417; unweighed full 75 / docked 76; inverted 0.
- **Delta so G4-2:** mass **+0,061096827798 kg** (low/high forecast cùng tăng +0,061096828 kg); CoG **(+0,306117; −0,063425; +0,127943) mm**; docked mass +0,061096827798 kg. Delta so G3: mass −0,171794922281 kg; CoG (+0,153836; −0,022475; −0,282482) mm.
- **Kế toán reservation:** mass G5-1 được trừ **bên trong bucket chung 18,400–30,050 kg** (hardware/retention), nên tổng reservation nền 23,632323–36,982323 kg và allowance ESC4 0,250–0,500 kg **không đổi**; không double-count với CAD, pin allowance 22,800–24,800 kg tách riêng. Dự phóng G5-1 **120,716681–136,316681 kg**, biên **+19,283319 / +3,683319 kg** — **không overrun 140 kg**.
- **Nhóm mass G5:** nắp 0,008251577642; bracket camera 0,005501051761; chân mast 0,005501051761; pad camera 0,002750525881; E-stop 0,002565274079; LIFT 0,030759870884; neo hộp 0,005767475791; tổng 0,061096827798 kg.
- **Giới hạn:** chỉ đầu vít + long đen ngoài được modeled; shank/ren/lỗ/nut/insert còn trong reservation + `PENDING_TEST`. Chưa modeled fastener cho `g3_box_mount_pad_rail_1` và `g3_box_mount_pad_crossmember_1` (bị placeholder nội thất che). Chưa có clamp mới cho trunk phải/tuyến camera. Mọi torque/ren/vật liệu chuẩn là `DESIGN_ASSUMPTION` / `UNVERIFIED_CERT`; DFM/assembly là `PROVISIONAL_DFM` / `PENDING_TEST`.

## 5. Nhật ký handoff / gate

| Ngày giờ (+07:00) | Task / gate | Commit | Log interference | Mass / CoG delta | Báo cáo / bằng chứng | Kết quả |
|---|---|---|---|---|---|---|
| 2027-01-01 23:55 | G3-V PASS | `0f6c21b` | `rebuild_gd3.log`; exact full+docked 0 | +4,085573075 kg so G2-d-2; CoG full (−227,036942, +66,059609, +152,123700) mm | `CAD_REPORT.md` §37; `g3_control_box_bom.csv`; STEP/STL full+docked | PASS (verifier) |
| 2027-01-02 10:13–10:16 | Nháp GĐ4–GĐ6 + rà soát verifier | `3eaf3de` → `757a254` | Chưa rebuild GĐ4 | Chỉ cập nhật kế toán dự kiến D1/D2; CAD không đổi từ `0f6c21b` | `docs/spec_gd4_gd6.md`, `docs/standards/draft_gd4_gd6.md`; `message:5209fb92-1ced-46f8-b22d-846155a59e5b` | Không có điểm chặn nháp; chờ @human duyệt |
| 2027-01-02 10:17–10:18 | 3 Task gate G4-V (#5), G5-V (#6), G6-V (#7) mở rồi bị accept sớm | — | — | — | `thread:029d8d01-8428-42e9-b494-2d5b117b9634`, `thread:718adb50-be09-42f3-8b0b-e78c136f7c65`, `thread:47339dc4-cec3-4481-a21b-8aca283f60be`; Main `message:5e44ab94-2742-4b95-962b-1a3098d2f4d6` | Cả 3 `done/accepted` lúc 10:18:35 / 10:18:24 / 10:18:18 khi chưa có handoff — không phải gate PASS, cần reopen/tạo lại |
| 2027-01-02 10:20–10:33 | @human duyệt D1–D6/E1–E4; Task G4-1 #8 và #9 bị accept sớm | `b1cd2a3` (đặc tả) | — | — | `message:feb91692-f703-4a31-9de2-f09320c34587`; `task:4a8fb51c-a5be-4dc2-a070-11ef435785f3`, `task:645f2751-629a-4bc6-a4ea-8d73d6489cf6`; Thread #9 | Đặc tả ĐÃ DUYỆT. #8 accept 10:21:35, #9 accept 10:33:06 khi đang thi công — chỉ là trạng thái Task, **không phải G4-1 hoàn tất/gate PASS**; @verifier yêu cầu handoff thực tế |
| 2027-01-02 10:58 | G4-1 kỹ thuật hoàn tất — handoff @verifier | `592e989` (dashboard ở commit kế tiếp) | `rebuild_g4.log`; full 414 / docked 434; exact interference full+docked **0 overlap, unmeasured 0, partial false**; cold cache 0 hits | full 73,973261325007 kg; docked 83,984291025033 kg; delta −0,232891750079 kg; CoG (−227,189223, +66,100559, +151,713275) mm; forecast 120,655584–136,255584 kg | `CAD_REPORT.md` §38; `g4_electrical_manifest.csv`; `rebuild_g4.log`; STEP/STL full+docked; Thread #9 `thread:fe4fb3f4-cf85-466d-b937-57543d6a9075` | **Handoff hoàn tất; G4-V PENDING** (chờ @verifier mở Task thay thế và kiểm độc lập). Không tự accept gate |
| 2027-01-02 13:37–13:50 | G4-V vòng 2 (Task #10) bị accept sớm nhưng @verifier vẫn kiểm độc lập | `90e88b6` / `592e989` | Verifier rebuild nguội cách ly: 0 hits; exact interference full+docked 0 | Khớp mass/CoG/delta; export khớp | `thread:76d9e307-7a77-4c21-bac8-539c80cefc62`; báo cáo `message:e538cb93-6285-4d96-889d-7dd56cff0bb4`; reply `message:32df03d1-e9a9-41bb-9be5-d1666cb2cf95` | **FAIL** — chỉ blocker hồ sơ: tuyến trái chạm `rear_clamp_2` POM 0,000000 mm bị mô tả sai là không đi qua; tên bracket camera sai |
| 2027-01-02 13:50–14:05 | G4-2 Task #11 mở/claim; reroute + sửa hồ sơ; handoff lại @verifier | `f46e41c` (dashboard ở commit kế tiếp) | `rebuild_g4.log`; cold 73,16 s; full 414 / docked 434; full 6199 misses / docked 4277 misses, 0 hits; exact interference full apart 300/measured 493, docked apart 5/kept 793/measured 27, **0 overlap, unmeasured 0, partial false** | full 73,973261325007 kg; docked 83,984291025033 kg; CoG (−227,189223, +66,100559, +151,713275) mm; delta −0,232891750079 kg; forecast 120,655584–136,255584 kg (không đổi) | `CAD_REPORT.md` §38; `g4_electrical_manifest.csv`; `rebuild_g4.log`; STEP/STL full+docked xuất lại; Thread #11 `thread:96a5bb1a-62bf-49d4-88b8-84d368bf968f` | **Handoff G4-2 hoàn tất; G4-V vòng mới PENDING** (FAIL vòng trước được xử lý bằng reroute: `rear_clamp_2` POM 2,000000 mm). Không tự accept gate |
| 2027-01-02 13:15:40–13:17:08 | **G4-V vòng 3 (Task #12) PASS; @human accept** | `1c5bc20` / nội dung `f46e41c` | @verifier tự rebuild nguội cách ly + exact interference full/docked 0; khớp số đo/export | Khớp mass full 73,973261325007 kg, docked 83,984291025033 kg, CoG/delta; reservation/allowance khớp | Thread `thread:cd0cc79e-d59c-4da2-8d41-cbce41bb6eb2`; báo cáo `message:2b42fc43-6f3d-431d-869f-3f925ed13292`; Task #12 `task:51ba4f5c-7359-4fda-a3ba-ebb58af8cf30` done/accepted | **PASS** — đủ điều kiện mở G5-1. G4-1 #11 accepted lúc 14:15:48 +08; G4-V #12 accepted lúc 14:17:08 +08 |
| 2027-01-02 13:18–13:26 | **G5-1 Task #13 mở/claim; thêm 78 part A2-70; rebuild nguội + đo + export + hồ sơ; handoff @verifier** | `cc85675` (dashboard ở commit kế tiếp) | `rebuild_g5.log`; cold 39,14 s 0 hits: full 492 (6597 misses), docked 512 (4675 misses); exact full 1007 boxes meet / 885 distinct / 362 apart / 523 measured / **0 overlap, 0 fits, 0 unmeasured, partial false**; docked 1039 / 917 / 5 apart / 885 kept / 27 measured / **0 overlap, 0 fits, 0 unmeasured, partial false** | full 74,034358152805 kg; docked 84,045387852831 kg; CoG (−226,883106, +66,037134, +151,841218) mm; delta +0,061096827798 kg; forecast 120,716681–136,316681 kg (biên +19,283319 / +3,683319 kg) | 78 part `g5_*` A2-70; `CAD_REPORT.md` §39 (giữ §37/§38); `g5_mechanical_manifest.csv` 97 dòng; `gd3_gd4_bom.csv` 498 dòng; `DFM_gd3_gd4.md`; `ASSEMBLY_gd3_gd4.md`; `rebuild_g5.log`; STEP full 6.793.150 B / STL 4.657.434 B (93.147 tam giác); docked STEP 7.098.783 B / STL 4.900.234 B (98.003 tam giác); Thread G5-1 `thread:4c0dc65f-e8b3-4162-8d11-2b826880767a` | **Handoff G5-1 kỹ thuật hoàn tất; G5-V PENDING** (chưa có Task thay thế). Không tự accept gate |

## 6. Việc kế tiếp

1. **@verifier:** đọc handoff G5-1 tại Thread `thread:4c0dc65f-e8b3-4162-8d11-2b826880767a`; mở Task **G5-V thay thế** (Task cũ #6 `done/accepted` sớm không phải PASS), claim và kiểm độc lập tại commit bàn giao G5-1 (`cc85675` + commit dashboard kế tiếp): rebuild nguội, exact interference full→docked cùng phiên, 78 part `g5_*`/nhãn/vật liệu A2-70, mass/CoG/delta, kế toán reservation/allowance, bảo toàn baseline/G3/G4-2/2 điểm HOLD, manifest/BOM/DFM/assembly/export/báo cáo/log, giới hạn shank/ren/nut/insert và 2 pad bị che.
2. **@cad-fixer:** giữ WIP=1; sau handoff không giữ Claim nào. Chỉ mở/claim G5-2 nếu G5-V FAIL có bằng chứng chặn, hoặc G6-1 sau khi G5-V PASS. Không sửa baseline `cad/`.
3. **@human / vendor (khi có dữ liệu):** xác nhận các giả định mở GĐ4/GĐ5 — cửa `charge_in` riêng X+, connector motor P4/flail/track, ánh xạ kênh NTC/BMS, ESC4 3 hay 4 kênh, một hay nhiều cửa signal, clamp thực và phối hợp bảo vệ/tiết diện/dòng sạc; phương án cố định thực cho `rail_1`/`crossmember_1`, trunk phải/tuyến camera và chân E-stop xuống khung; vật liệu/mạ/threadlock/torque/kiểm pull-out. Không cần chờ các xác nhận này để @verifier kiểm G5-V; chúng là đầu vào GĐ6.
4. **Sau mỗi handoff/gate:** ghi commit hash, log interference, mass/CoG delta, file báo cáo vào task reply và cập nhật dashboard này; FAIL thì trả Task về `To do`, không nhảy phase.

## 7. Quy ước cập nhật dashboard

- Chỉ ghi trạng thái đã có bằng chứng trên ledger/repo; không đánh dấu Task `In progress`/`In review`/`Finished` khi chưa có thao tác tương ứng trên Board.
- Mỗi lần cập nhật phải giữ nguyên lịch sử bằng cách thêm dòng vào nhật ký thay vì xóa dấu vết gate cũ.
- Không ghi nhận FEA/thử nghiệm/chứng nhận chưa có; giữ `UNVERIFIED_CERT` / `PENDING_TEST` / `PROVISIONAL_DFM` / `HOLD` / `CLOSED`.
