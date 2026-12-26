# Cân bằng khối lượng & CoG tổng (sau P4, trước P5)

Trạng thái: **đã chạy bài toán mass/CoG tổng** bằng `cad/checks/balance_calc.py`; đã bố trí lại pin/
hộp điều khiển sang phải và thêm đối trọng mỏng 8 kg. **Tổng khối lượng vượt xa mục tiêu 95–105 kg**
— cần quyết định lại mục tiêu hoặc thay đổi linh kiện.

## 1. Khối lượng datasheet / neo đã dùng

| Hạng mục | Khối lượng dùng | Nguồn / ghi chú |
|---|---:|---|
| Motor BLDC 86 mm, 24 V, 400 W | **2,9 kg/cái** | [S86BLS90-430 gross weight 2,9 kg](https://www.alibaba.com/product-detail/3-Phase-86series-Permanent-Magnet-Brushless_1600945913497.html); các listing 86 mm 400–500 W khác 1,8–3,0 kg |
| Xi lanh điện 24 V 1000 N, hành trình ~120 mm, IP65 | **1,2 kg** | [Aocet 1000 N ~0,53 kg](https://www.amazon.co.jp/-/en/dp/B09NLYS67Z); [PEACO compact 1–8 kg](https://peacosupport.com/compact-linear-actuator); chọn 1,2 kg cho cỡ công nghiệp |
| Pin 8S LFP 100 Ah, IP67 | **23,0 kg** | [LiTech LP8S1P100A100AF005 23 kg](https://www.everythingpe.com/products/electric-vehicle-batteries/litech-power/1068-2172-lp8s1p100a100af005); [Tycorun TC-24100 23 kg](https://www.tycorunenergy.com/products/24v-100ah-lithium-battery/); [Invicta Xero 23 kg](https://www.outbackmarine.com.au/invicta-xero-lithium-24v100ah) |
| Hộp điều khiển IP67 + driver/máy tính | **8,0 kg** | Hộp nhôm rỗng 400×300×150 ≈3 kg ([Joiwo](https://joiwo.com/ja/product/waterproof-junction-box-for-electrical-enclosures-jwax-01/)); nội dung/connector ~5 kg |
| Xích cao su 180×60×36 | **18,5 kg/cái** (dải 16,2–21,3) | [VemaTRACK 16,2 kg](https://www.verhoevenrijwerk.nl/product/vematrack-rubbertrack-180-60-36/); [Vanrock 21,28 kg](https://vanrocktracksolutions.com/en/part/rubber-track-sato-sc161dc); [Puyi 0,59 kg/mắt × 36](https://www.madeinchina.com/mall/show-Asphalt-Paver-Rubber-Tracks-for-Blaw-Knox-PF4410-PF5510-Ap1055_632465.html) |
| P3 | **38,329 kg** | CAD P3 thay 2 motor bằng 2,9 kg/cái, actuator 1,2 kg; CoG (−636,2; 53,1; 184,7) mm |
| P4 | **20,845 kg** | CAD P4 thay motor 2,9 kg + lò xo thực 0,15 kg; CoG làm việc (−654,9; 524,2; 169,4) mm |
| Khung/track unit không kể xích, motor di chuyển, harness, sensor/guard | ước tính kỹ thuật | chưa có datasheet; xem bảng dưới |

## 2. Bố trí cân bằng mới

| Khối | Kích thước / vị trí | Ghi chú |
|---|---|---|
| Pin 8S LFP 100 Ah IP67 | 520×240×220 mm; X −25…+495; Y −360…−120; Z 253…473; tâm (235; −240; 363) | **Dịch phải −240 mm và tiến +285 mm** so với tâm pin cũ (−50; 0; 320) |
| Hộp điều khiển IP67 | 300×220×150 mm; X −330…−30; Y −380…−160; Z 253…403; tâm (−180; −270; 328) | Mạn phải, phía sau pin, thấp |
| Khay pin phải | 3 mm thép; X −50…+500; Y −385…−120; Z 250…253 | Nằm trên khay cũ/side rail; không sửa P1/P3/P4 |
| Đối trọng phải | thép **400×25×102 mm ≈ 8,0 kg**; X −25…+375; Y −385…−360; Z 253…355; tâm (175; −372,5; 304) | Dải mỏng sát mạn phải, trên khay; chỉ dùng khi pin/layout chưa đủ bù |
| P5 sensor/guard | 6,0 kg ước tính; tâm (300; 0; 550) | LiDAR 2D z=700, RTK folding top 800, guard/rain cap |

## 3. Bảng mass/CoG tổng

Chạy: `python cad/checks/balance_calc.py`.

| Thành phần | Khối lượng (kg) | X (mm) | Y (mm) | Z (mm) |
|---|---:|---:|---:|---:|
| Xích + track unit (2 bộ) | 65,20 | −20,0 | 0,0 | 95,0 |
| Motor di chuyển 5GU + phanh (2) | 8,00 | −80,0 | 0,0 | 160,0 |
| Khung gầm/skid/fastener | 27,00 | −20,0 | 0,0 | 210,0 |
| Khay pin phải | 3,40 | 225,0 | −252,5 | 251,5 |
| P3 (datasheet motor/actuator) | 38,33 | −636,2 | 53,1 | 184,7 |
| P4 (datasheet motor + lò xo) | 20,85 | −654,9 | 524,2 | 169,4 |
| Pin 8S LFP 100 Ah IP67 | 23,00 | 235,0 | −240,0 | 363,0 |
| Hộp điều khiển IP67 + điện tử | 8,00 | −180,0 | −270,0 | 328,0 |
| P5 LiDAR/RTK mast + guard/caps | 6,00 | 300,0 | 0,0 | 550,0 |
| Harness/connector | 3,00 | −50,0 | 0,0 | 220,0 |
| Đối trọng phải 8 kg | 8,00 | 175,0 | −372,5 | 304,0 |
| **TỔNG** | **210,77** | **−155,3** | **+6,8** | **199,1** |

- Nếu bỏ đối trọng: tổng 202,77 kg; CoG Y ≈ **+21,6 mm**.
- Với đối trọng 8 kg: CoG Y = **+6,8 mm**; chia tải tĩnh trái/phải ≈ **51,2% / 48,8%** (gauge 590 mm).
- CoG X = −155,3 mm (lệch sau ~155 mm so với gốc robot), Z = 199,1 mm; nằm trong footprint xích
  (X −519,7…+497; Y ±295) nhưng cần kiểm ổn định động, phanh dốc, quay đầu.
- Khối lượng tăng ~8 kg do đối trọng; nếu chấp nhận CoG Y ≈ +22 mm có thể bỏ đối trọng để giảm tải.

## 4. Kết luận về mục tiêu khối lượng

**Tổng 210,8 kg, vượt mục tiêu 95–105 kg khoảng 2 lần.** Ngay cả khi dùng xích nhẹ nhất trong dải
(16,2 kg/cái thay vì 18,5) vẫn còn ~206 kg. Các khối chi phối:

- Xích + track unit 2 bộ: **65,2 kg** (xích ~37 kg; track unit khác ~28 kg).
- P3 + P4: **59,2 kg** (P3 38,3; P4 20,8).
- Pin 23 kg; khung 27 kg; motor/drive 8 kg; điện tử 8 kg; sensor/guard 6 kg; harness 3 kg.

Để tiến gần 95–105 kg phải thay đổi **linh kiện/lớp thiết kế**, không chỉ dịch chuyển:
chọn xích/track unit nhẹ hơn, giảm khối lượng P3/P4 (vật liệu/đường kính/guard mỏng hơn), hoặc
chấp nhận robot ~200 kg và nâng cấp track/drive/phanh tương ứng. Không nên thêm đối trọng lớn
để bù một thiết kế vốn đã nặng. Cần người dùng quyết định mục tiêu trước P6/BOM.

## 5. Ghi chú độ tin cậy

- Motor/actuator/pin/hộp điều khiển dùng số datasheet/listing tham khảo; chưa có mã nhà cung cấp
  chính thức cho dự án.
- Track unit khác xích, motor di chuyển, khung gầm, harness, sensor/guard là **ước tính kỹ thuật**,
  chưa phải BOM. Sai số tổng ước tính ±10–15%.
- P3/P4 khối lượng được điều chỉnh từ CAD bằng cách thay khối lượng motor/actuator/lò xo; hình học
  P3/P4 giữ nguyên (trừ chốt pivot P4 đổi sang Ø12 và hành trình nhả 20 mm).
- Chưa có FEA, chưa kiểm ổn định động, chưa kiểm phân bố tải động giữa 2 xích.
