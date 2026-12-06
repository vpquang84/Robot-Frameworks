# Khoảng cách mép rotor tới MẶT thân cây

`clear = |y_rotor − y_hàng| − r_thân(0.06) − r_rotor(0.05)`

y_hàng = 1.5 (hàng cây), robot chạy trong lối tâm y = 0.75

| tay cắt | độ dịch robot | y_rotor | clear | kết luận |
|---|---|---|---|---|
| 0.00 rad | +0.00 m | 1.165 | +22.5 cm | chưa tới gốc |
| 0.00 rad | +0.11 m | 1.275 | +11.5 cm | chưa tới gốc |
| 0.00 rad | +0.20 m | 1.365 | +2.5 cm | sát gốc (<3 cm) |
| 0.00 rad | +0.28 m | 1.445 | -5.5 cm | CHẠM THÂN |
| 0.35 rad | +0.00 m | 1.181 | +20.9 cm | chưa tới gốc |
| 0.35 rad | +0.11 m | 1.291 | +9.9 cm | chưa tới gốc |
| 0.35 rad | +0.20 m | 1.381 | +0.9 cm | sát gốc (<3 cm) |
| 0.35 rad | +0.28 m | 1.461 | -7.1 cm | CHẠM THÂN |

Ghi chú: độ dịch tối đa còn an toàn là **0.21 m**; vượt quá là mép robot chạm dải thân cây.
