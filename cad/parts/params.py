"""Shared parameters for robot-v2 CAD (mm).

Coordinate system: +X forward, +Y left, +Z up, Z = 0 ground.
"""

# ---- track 180 x 60 x 36 ------------------------------------------------
TRACK_WIDTH = 180.0
TRACK_PITCH = 60.0
TRACK_LINKS = 36
TRACK_LENGTH = TRACK_PITCH * TRACK_LINKS          # 2160 mm pitch length
TRACK_THICKNESS = 12.0

SPROCKET_TEETH = 9
SPROCKET_PITCH_R = 87.7                            # 9T, pitch 60 -> 175.4 dia
SPROCKET_WIDTH = 70.0
IDLER_R = 65.0                                     # idler dia 130
IDLER_WIDTH = 70.0
TRACK_CENTER_DISTANCE = 840.0
SPROCKET_X = -TRACK_CENTER_DISTANCE / 2.0          # -420
IDLER_X = TRACK_CENTER_DISTANCE / 2.0              # +420
SPROCKET_Z = TRACK_THICKNESS + SPROCKET_PITCH_R    # 99.7 (outer bottom at Z=0)
IDLER_Z = TRACK_THICKNESS + IDLER_R                # 77.0

ROAD_WHEEL_R = 50.0
ROAD_WHEEL_WIDTH = 80.0
ROAD_WHEEL_X = (-200.0, 0.0, 200.0)
ROAD_WHEEL_Z = TRACK_THICKNESS + ROAD_WHEEL_R      # 62.0

TRACK_FRAME_THICK = 5.0
TRACK_FRAME_PLATE_Y = 67.5                         # center of each side plate
TRACK_FRAME_X_MIN = -460.0
TRACK_FRAME_X_MAX = 430.0
TRACK_FRAME_Z_MIN = 24.0
TRACK_FRAME_Z_MAX = 130.0

TENSIONER_X = 460.0
TENSIONER_Y = 80.0
TENSIONER_Z = 80.0

# ---- placement in robot ------------------------------------------------
TRACK_CENTRE_Y = 295.0                             # outer edge +/-385 -> width 770

# ---- chassis / battery / rear mower ------------------------------------
CHASSIS_Z0 = 200.0
CHASSIS_Z1 = 240.0
CHASSIS_X0 = -500.0
CHASSIS_X1 = 500.0
BATTERY_X0, BATTERY_X1 = -250.0, 150.0
BATTERY_Y0, BATTERY_Y1 = -150.0, 150.0
BATTERY_Z0, BATTERY_Z1 = 250.0, 390.0

REAR_DECK_X0, REAR_DECK_X1 = -840.0, -540.0
REAR_DECK_Y0, REAR_DECK_Y1 = -300.0, 300.0
REAR_DECK_Z0, REAR_DECK_Z1 = 60.0, 160.0

LIDAR_X = 480.0
LIDAR_CENTRE_Z = 700.0
RTK_X = -300.0
RTK_TOP_Z = 800.0
