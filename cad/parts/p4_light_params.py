"""Shared parameters for P4 rear-left root cutter arm (mm).

World frame matches P1/P2/P3: +X forward, +Y left, +Z up, ground Z=0.
"""

import math

# ---- pivot and arm reach ------------------------------------------------
PIVOT_X, PIVOT_Y, PIVOT_Z = -506.0, 350.0, 220.0
ARM_LENGTH = 250.0
ARM_Z0, ARM_Z1 = 200.0, 225.0
ARM_WIDTH = 8.0                 # horizontal width perpendicular to the arm
ARM_BOSS_R_OUT = 50.0
ARM_BOSS_R_IN = 20.0
ARM_PIVOT_HOLE_R = 6.1          # Ã˜12.2 hole for standard Ã˜12 pivot pin

# working stop: roller outer edge at Y=690 (nominal trunk surface, r=60 at Y=750)
WORK_HEAD_Y = 530.0
WORK_DY = WORK_HEAD_Y - PIVOT_Y            # 180
WORK_DX = -math.sqrt(ARM_LENGTH**2 - WORK_DY**2)  # -173.493
WORK_HEAD = (PIVOT_X + WORK_DX, WORK_HEAD_Y)

# spring-released state: guard/roller pushed inward 20 mm at the head.
# P3's left anti-scalp wheel occupies Y up to 336; guard min Y = 510-158 = 352,
# i.e. 16 mm mud/debris clearance (30 mm travel / 6 mm gap was rejected).
RETRACT_MM = 20.0
RET_HEAD_Y = WORK_HEAD_Y - RETRACT_MM      # 510
RET_DY = RET_HEAD_Y - PIVOT_Y             # 160
RET_DX = -math.sqrt(ARM_LENGTH**2 - RET_DY**2)    # -192.094
RET_HEAD = (PIVOT_X + RET_DX, RET_HEAD_Y)

# ---- pivot top plate / pin / torsion spring ----------------------------
TOP_X0, TOP_X1 = -540.0, -460.0
TOP_Y0, TOP_Y1 = 330.0, 385.0
TOP_Z0, TOP_Z1 = 240.0, 244.0
TOP_PIVOT_HOLE_R = 6.1          # Ã˜12.2 hole for standard Ã˜12 pivot pin
PIVOT_PIN_R = 6.0               # standard Ã˜12 pin
PIVOT_PIN_Z0, PIVOT_PIN_Z1 = 200.0, 262.0
PIVOT_HEAD_Z0, PIVOT_HEAD_Z1 = 262.0, 268.0
PIVOT_HEAD_R = 9.0
SPRING_MAJOR_R = 8.0
SPRING_MINOR_R = 1.2
SPRING_TURNS = 5
SPRING_Z_START = 245.2
SPRING_PITCH = 2.4

# ---- head carrier / bearing / disc -------------------------------------
CARRIER_X_LEN, CARRIER_Y_LEN = 180.0, 120.0
CARRIER_Z0, CARRIER_Z1 = 240.0, 244.0
CARRIER_CENTRE_OFFSET = 40.0     # +X from head centre
HEAD_SPINDLE_HOLE_R = 12.0
HEAD_MOTOR_HOLE_R = 7.0

BEARING_OUTER_R = 32.0
BEARING_BORE_R = 15.0
BEARING_Z0, BEARING_Z1 = 150.0, 195.0

SPINDLE_SHAFT_R = 8.0
SPINDLE_SHAFT_Z0, SPINDLE_SHAFT_Z1 = 47.0, 265.0
DISC_R = 150.0
DISC_T = 2.5
DISC_Z = 60.0
DISC_HOLE_R = 10.0
BLADE_OFFSET = 70.0
BLADE_LENGTH = 75.0
BLADE_WIDTH = 24.0
BLADE_THICK = 4.0

# ---- guard / contact roller --------------------------------------------
GUARD_OUTER_R = 158.0
GUARD_INNER_R = 156.5
GUARD_Z0, GUARD_Z1 = 40.0, 110.0
GUARD_TOP_R_OUT = 158.0
GUARD_TOP_R_IN = 45.0
GUARD_TOP_Z0, GUARD_TOP_Z1 = 110.0, 112.0
ROLLER_R = 12.0
ROLLER_OFFSET_Y = 148.0          # roller axis from head centre; outer radius 160
ROLLER_Z0, ROLLER_Z1 = 120.0, 170.0
ROLLER_BRACKET_Z0, ROLLER_BRACKET_Z1 = 170.0, 176.0
ROLLER_BRACKET_X_WIDTH = 20.0
ROLLER_BRACKET_START_R = 45.0

# ---- motor / belt / spindle pulley -------------------------------------
MOTOR_OFFSET_X = 80.0            # motor centre = head centre + (80, 0)
PULLEY_R = 30.0
PULLEY_Z0, PULLEY_Z1 = 250.0, 260.0
PULLEY_BORE_SPINDLE = 10.0
PULLEY_BORE_MOTOR = 6.0
BELT_Z0, BELT_Z1 = 253.0, 259.0
BELT_R_IN, BELT_R_OUT = 30.5, 36.0
BELT_CENTRE_DIST = MOTOR_OFFSET_X

MOTOR_FLANGE = 86.0
MOTOR_FLANGE_Z0, MOTOR_FLANGE_Z1 = 270.0, 278.0
MOTOR_BODY_R = 40.0
MOTOR_BODY_BORE_R = 30.0
MOTOR_BODY_Z0, MOTOR_BODY_Z1 = 278.0, 378.0
MOTOR_SHAFT_R = 6.0
MOTOR_SHAFT_Z0, MOTOR_SHAFT_Z1 = 245.0, 270.0

MOTOR_MOUNT_X = 110.0
MOTOR_MOUNT_Y = 110.0
MOTOR_MOUNT_Z0, MOTOR_MOUNT_Z1 = 267.0, 270.0
STANDOFF_OFFSET = 46.0
STANDOFF_R = 4.0

# ---- context reference trunk -------------------------------------------
TRUNK_CENTRE_Y = 750.0
TRUNK_R_WORK = 60.0
TRUNK_R_RET = 80.0
TRUNK_H = 550.0
