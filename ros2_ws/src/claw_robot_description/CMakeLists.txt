cmake_minimum_required(VERSION 3.8)
project(claw_robot_description)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf meshes worlds launch
  DESTINATION share/${PROJECT_NAME}
)

# Script phụ trợ được launch gọi trực tiếp (ghép robot vào world trước khi chạy)
install(
  PROGRAMS scripts/compose_world.py
  DESTINATION share/${PROJECT_NAME}/scripts
)

# Node Python: chạy bằng `ros2 run claw_robot_description row_drive`
# RENAME: ros2 run tìm đúng tên file, nên cài thành "row_drive" (không có .py)
install(
  PROGRAMS scripts/row_drive.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME row_drive
)
# Mission nhiều luống (chạy hết luống -> quay đầu -> luống kế), module cắt bật/tắt
install(
  PROGRAMS scripts/mow_mission.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME mow_mission
)
# Bộ test cơ cấu chấp hành: chạy thẳng/rẽ + 6 khớp, có đo và kết luận ĐẠT/TRƯỢT
install(
  PROGRAMS scripts/simulation.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME simulation
)
# Đo khoảng cách 2 module cắt gốc tới thân cây (cắt sát mà không cắt vào thân)
install(
  PROGRAMS scripts/trimmer_test.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME trimmer_test
)
# Mô phỏng pin cho một ca làm việc (2 giờ) — tích phân công suất, không cần vật lý
install(
  PROGRAMS scripts/battery_sim.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME battery_sim
)

ament_package()
