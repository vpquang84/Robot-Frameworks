# Số đo hành vi đã kiểm chứng trong mô phỏng

| Hạng mục | Kết quả đo | Nguồn |
|---|---|---|
| Chạy thẳng (bám tim lối) | sai số quãng **0.0 %**, trượt ngang **0.000 m**, lệch hướng **0.000 rad** | `simulation` |
| Rung khi đứng yên | **0.00 mm** | `simulation` |
| Rẽ 90° | **1.600 rad** (kỳ vọng 1.571), trôi vị trí 0.000 m | `simulation` |
| Trượt khi quay tại chỗ (odom vs thật) | odom báo **quá 27 %** | đo trực tiếp |
| Trôi ngang mỗi cú quay tại chỗ | **0.2 – 1.0 m** | nhiều lần đo |
| Chuyển lối trong lối 1.5 m | sai số **0.2 – 0.4 m** > lề ±0.22 m ⇒ **va chạm** | mission |
| Cắt một lối + quay về | lệch **18.9 cm**, hướng **2.9°** | mission |
| Mương sâu 0.8 m | robot **bắc ngang**, chỉ tụt z ≈ −0.07…−0.47 | test |
| Rotor ↔ thân cây | **+22.5 cm** (giữa lối) → **0 cm** (dịch 0.12 m) | `trimmer_test` |
| RTF trên WSLg | **~0.3** | `stats` |

## Hệ quả cho thiết kế

1. Bề rộng ngoài cùng **không được tăng** (đang sát trần 1.38 m).
2. Cần **giảm trượt khi quay**: 6 bánh cứng cào ngang. Phương án: thu hẹp
   khoảng cách bánh (`wheel_separation` 0.670) hoặc chuyển sang 2 dải xích.
3. Khối lượng 60 kg hiện tại **đã nặng**; thêm pin 2 kWh (~11 kg) thành ~71 kg.
   Cần kiểm tra lại `max_wheel_torque` (hiện 25 N·m) và đường kính bánh.
4. Tay cắt cần **cơ cấu đàn hồi** nếu muốn "tì" vào thân — hiện là khớp cứng,
   chạm là bị chặn.
