# Bao hình học robot so với môi trường

- Bánh: bán kính **0.075 m**, khoảng cách tâm bánh trái–phải **0.670 m**
- Bề rộng thân (chassis mesh): **0.800 x 0.600 x 0.100 m**
- Tay cắt: gốc tại y = ±0.26 m, z = 0.10 m; rotor lệch 0.075/0.155 m
- Tâm rotor cách tim: **0.415 m** (tay đóng), **0.431 m** (tay mở 0.35 rad)
- **Bề rộng ngoài cùng (mép rotor): 0.963 m**
- Chiều cao: thân ~0.30 m; tán cây đặt ở z = 0.85 m (robot chui dưới)

## So với môi trường (bố cục 10 luống, cách 1.5 m)

- Lối đi thông thuỷ: **1.38 m** (1.5 − 2×0.06 thân)
- Lề mỗi bên khi robot ở giữa lối: **±0.209 m**
- Mương: rộng 0.8 m, sâu 0.8 m
- Bề rộng robot 0.96 m **>** khẩu độ mương 0.8 m => robot BẮC NGANG qua mương, không rơi hẳn

## Kết luận cho thiết kế

- Robot muốn đi trong lối 1.38 m thì bề rộng ngoài cùng phải **≤ 1.18 m** (chừa ≥0.10 m mỗi bên).
- Bề rộng hiện tại 0.96 m => **đã sát trần**, KHÔNG được nới rộng thêm tay cắt.
- Muốn một lượt cắt sát cả 2 hàng thì mép rotor phải tới y = ±(0.75−0.11) = ±0.64 m; hiện chỉ 0.48 m => **thiếu 0.16 m** và không thể bù bằng cách nới rộng (đã sát trần) => phải đi **2 lượt mỗi lối** (đã áp dụng).
