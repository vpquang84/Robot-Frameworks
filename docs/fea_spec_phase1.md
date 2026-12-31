# FEA SPEC — PHASE 1 (TRACK BOX / LOWER RAIL / GUSSET)

## 1. Trạng thái và phạm vi
- Tài liệu này là **đặc tả đầu vào FEA**, không phải kết quả FEA. Uốn/xoắn/buckling/mỏi chân hàn: **UNVERIFIED_CERT**; thử vật lý: **PENDING_TEST**.
- Không dùng số liệu FEA/thử nghiệm suy đoán. Solver/thử vật lý nằm ngoài phạm vi agent CAD.

## 2. Hình học & vật liệu
- Track box long rails: RHS20×50×2,5 mm, thép carbon mạ kẽm (`CarbonSteel_Galvanized_Zn_DX51D`), ρ=7,85 g/cm³; khoảng X−315…335, hai bên localY±50…70, Z35…85.
- Track box cross tubes: RHS20×20×2,0 mm, 4 thanh tại X−280, −100, +100, +280.
- Lower rails: RHS40×30×2,0 mm, Y±185…225, Z45…75, X−315…340.
- Lower crossmembers: RHS 30/40×30×1,5 mm, Z45…75.
- Gussets: 8 cặp = 16 tấm, dày 10 mm; lower-rail 40×25 mm (Y×Z), long-rail 20×15 mm; tổng thép 0,8164 kg.
- Trụ vuông H-frame: RHS20×20×2,0 thép mạ kẽm, tại X−240, 0, +280; vertical Z75…200; top arm Z200…220.
- Upper rails: RHS40×30×1,2 thép mạ kẽm, Z200…230; upper crossmembers Z200…240/228.
- Floor bay: thép mạ kẽm 2,5 mm, Z75…77,5; 2 module 4S1P 320×180×235 mm, mass allowance 23 kg (dải 22,8–24,8 kg).

## 3. Load cases
### Tĩnh
- Trọng lượng robot hiện tại (CAD mass 64,797 kg × g=9,81 m/s²) + allowance pin 23 kg (dải 22,8–24,8 kg) + tải control box mới dự kiến (ESC/drivers, PC, BMS, fuse, quạt/heatsink, đầu nối; lấy mass BOM thực khi có).
- Phân bố tải: pin đặt trên floor bay X−285…35, Y−182…−2 và Y3…183; control box/upper accessories đặt trên upper rails; trọng lực −Z.
### Động
- Gia tốc ngang ±2g (Y), dọc ±3–4g (X), tổ hợp đổi dấu; trọng lực 1g đồng thời.
- Va đập bánh xích: xung lực tại track box/gusset/long rail theo hướng Z và X; biên tải phải chốt từ tiêu chuẩn/kinh nghiệm vận hành thực tế trước khi chạy solver.
### Mỏi
- Chu trình lặp theo tải ngang/dọc/va đập; đếm chu trình và S-N curve thép carbon mạ kẽm/weld toe phải lấy từ tiêu chuẩn hoặc nhà cung cấp.

## 4. Vị trí kiểm tra
- Chân trụ vuông tại X−240, 0, +280 (đỉnh/đáy, weld toe).
- Weld lower rail–track box tại các trạm gusset X−300, −100, +60, +220.
- 8 cặp gusset và mặt cắt long rail RHS20×50×2,5 gần gusset.
- Track box cross tubes và long rail vùng belt wrap.
- Lower rail giữa các trụ vuông; upper rails/top arm khu vực chịu tải control box.

## 5. Giả thiết mô hình
- Weld liên tục tại lower rail–long rail và gusset; không mô hình khuyết tật hàn; kiểm tra thêm trường hợp weld toe theo tiêu chuẩn nếu cần.
- Đơn giản hóa belt thành tải/phản lực tương đương hoặc bỏ khỏi FEA; bearing/sprocket/idler/road wheel là lực tập trung/ổ đỡ.
- Pin là khối mass phân bố trên floor bay; control box là mass phân bố trên upper rails.
- Gusset và RHS dùng chiều dày thực; thép mạ kẽm giữ tính chất thép carbon trừ khi có dữ liệu coating riêng.

## 6. Tiêu chí chấp nhận đề xuất (phải chốt với kỹ sư kết cấu trước khi kết luận)
- Ứng suất von Mises tĩnh ≤ 0,5×Re (hoặc hệ số an toàn ≥2 so với yield); tổ hợp động ≤0,8×Re hoặc theo tiêu chuẩn được duyệt.
- Độ võng track box/lower rail không làm đổi khe belt–long rail dưới 3 mm; không làm belt cạ/tăng tải bearing quá giới hạn.
- Buckling trụ vuông RHS20×20×2,0: hệ số an toàn Euler ≥3 hoặc theo tiêu chuẩn kết cấu.
- Mỏi chân hàn/gusset: tuổi thọ theo S-N và số chu trình thiết kế; không nứt tại weld toe.
- Mass gusset thực 0,8164 kg; tổng CAD 64,797 kg + pin allowance 23 kg = 87,797 kg ≤140 kg (dải 87,597–89,597 kg).

## 7. Điều kiện kích hoạt bổ sung cross tube/gusset giữa
- Chỉ thêm nếu FEA cho thấy vượt ngưỡng ứng suất/độ võng/buckling/mỏi ở trên.
- Sau khi thêm phải kiểm lại interference full + docked, khối lượng CAD, mass pin/allowance, khe belt và các gắn kết lower rail–track box.
