# BOM & mass audit

| File | Nội dung |
|---|---|
| `cad_part_masses_p5.csv` | **141 leaf part** của P5 robot: path, part, material, CAD material mass, note (CAD tạm / không gán vật liệu / datasheet) |
| `mass_audit_key_items.csv` | Đối chiếu CAD ↔ datasheet/BOM cho motor BLDC 86 mm, actuator, lò xo, pin 23 kg, hộp điều khiển 8 kg, xích, P3/P4 part nặng |
| `mass_reduction_targets.csv` | Ngân sách 80 kg stretch: hiện tại → mục tiêu → cắt → hành động/trade-off |
| `cad_part_masses_90kg_no_alu.csv` | Cùng 141 leaf part + cột `steel_equivalent_kg` cho ràng buộc không nhôm (32 part Alu 8,166 kg → +15,58 kg nếu thay thép cùng hình học) |
| `mass_90kg_feasibility.csv` | Các kịch bản khối lượng 90 kg: hiện tại không nhôm ≈211,7 kg; thép tối ưu thực tế ≈174,5 kg; lower-bound cực đoan ≈141,0 kg |

Chi tiết phân tích: [docs/mass-audit-reduction.md](../docs/mass-audit-reduction.md).
Kiểm tra cấu hình chốt 90 kg (không nhôm, hộp in 3D): [docs/mass-audit-90kg.md](../docs/mass-audit-90kg.md).

Tái lập: `cad run cad/checks/export_mass_audit.py` (cần PYTHONPATH cad/parts;cad/assemblies) và
`python cad/checks/balance_calc.py`.

Chưa có `mechanical-bom.csv` / `electrical-bom.csv` chính thức; cần chốt trade-off khối lượng
(T1/T2/T3) trước P6.
