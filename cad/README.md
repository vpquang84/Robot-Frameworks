# CAD — text-to-cad (build123d)

Công cụ: `cad` CLI 0.11.30. Mỗi model là một hàm Python trả về shape build123d; xem
`cad/assemblies/p0_envelope.py` làm ví dụ.

## Cấu trúc

```
cad/
  parts/        # P1–P6: part theo nhóm (chassis, track, mower, battery, dock...)
  assemblies/   # P0 envelope; sau này robot_assembly.py, dock.py
  checks/       # script kiểm tra/kích thước/va chạm (nếu cần)
  exports/      # PNG/STEP/STL/DXF xuất khi được yêu cầu
```

## Chạy P0

```powershell
cad run cad/assemblies/p0_envelope.py
cad model inspect 7811dd19-ffc0-56a0-9437-320abec53e40
cad model interference 7811dd19-ffc0-56a0-9437-320abec53e40
```

Model P0 dùng đúng các giá trị đã chốt (phủ bì 1 150 × 770 mm, track 180×60×36, track unit 920 mm,
mower trung tâm 600 mm, khối lượng mục tiêu 95–105 kg) và **cố ý** cho thấy xung đột C-01:
cụm mower 600 mm chồng vào 2 track 180 mm khi phủ bì chỉ 770 mm. `cad model interference` báo
2 cặp chồng, 4,75 L mỗi bên; không có cặp chồng ngoài ý muốn khác.

## Lưu ý trước P1

- Giải C-01 (bề rộng) và C-02 (vòng xích 2 160 mm vs track unit 0,92 m) trước khi dựng track/khung.
- Giải C-03 (600 mm vs đĩa Ø300) trước khi dựng mower.
- Không dùng khối bao P0 làm bản vẽ chế tạo; P0 chỉ chốt phủ bì/vị trí khái niệm.
