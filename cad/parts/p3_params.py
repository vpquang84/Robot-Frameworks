"""Shared parameters for P3 rear mower deck (mm).

World frame matches P1/P2: +X forward, +Y left, +Z up, ground Z=0.
The deck group is built at the lowered cutting state and translated to the
raised state by (DECK_SHIFT_X, 0, DECK_SHIFT_Z).
"""

import math

# ---- rear chassis interface (P2) ---------------------------------------
CH_X = -550.0                 # X of the four-bar chassis pivots
CH_Z_LOWER = 170.0
CH_Z_UPPER = 230.0
LINK_Y = 315.0                # link plane, left; right is -315
LINK_LENGTH = 200.0
LINK_WIDTH = 20.0
LINK_THICK = 10.0
LOWER_DZ = -60.0              # deck pivot relative to chassis at lowered
UPPER_DZ = 50.0               # deck pivot relative to chassis at raised
DX_LOW = -math.sqrt(LINK_LENGTH**2 - LOWER_DZ**2)   # -190.787
DX_UP = -math.sqrt(LINK_LENGTH**2 - UPPER_DZ**2)     # -193.649
DECK_PIVOT_X_LOW = CH_X + DX_LOW                     # -740.787
DECK_PIVOT_X_UP = CH_X + DX_UP                       # -743.649
DECK_SHIFT_X = DX_UP - DX_LOW                        # -2.862
DECK_SHIFT_Z = UPPER_DZ - LOWER_DZ                   # +110.0

# ---- deck shell ---------------------------------------------------------
DECK_X0, DECK_X1 = -840.0, -540.0
DECK_Y0, DECK_Y1 = -300.0, 300.0
DECK_BOTTOM, DECK_TOP = 40.0, 140.0
TOP_T = 6.0
TOP_Z0, TOP_Z1 = DECK_TOP - TOP_T, DECK_TOP          # 134..140
SKIRT_T = 3.0
LIP_Z0, LIP_Z1 = 108.0, TOP_Z0                       # front/rear upper lips

# ---- cutting heads ------------------------------------------------------
DISC_X = -690.0
DISC_R = 150.0
DISC_T = 5.0
DISC_Y_LEFT = 140.0
DISC_Y_RIGHT = -140.0
DISC_Z_LOWER = 55.0
DISC_Z_UPPER = 73.0
DISC_HOLE_R = 10.0
BLADE_OFFSET = 70.0
BLADE_LENGTH = 75.0
BLADE_WIDTH = 24.0
BLADE_THICK = 4.0

# ---- spindles -----------------------------------------------------------
SPINDLE_HOUSING_R = 45.0
SPINDLE_HOUSING_BORE_R = 15.0
SPINDLE_HOUSING_Z0, SPINDLE_HOUSING_Z1 = 140.0, 197.0
SPINDLE_SHAFT_R = 10.0
SPINDLE_SHAFT_Z0, SPINDLE_SHAFT_Z1 = 47.0, 215.0
PULLEY_R = 30.0
PULLEY_T = 15.0
PULLEY_Z = 205.0

# ---- motors -------------------------------------------------------------
MOTOR_X = -585.0
MOTOR_Y_LEFT = 140.0
MOTOR_Y_RIGHT = -140.0
MOTOR_FLANGE = 86.0
MOTOR_FLANGE_Z0, MOTOR_FLANGE_Z1 = 230.0, 238.0
MOTOR_BODY_R = 40.0
MOTOR_BODY_BORE_R = 30.0
MOTOR_BODY_Z0, MOTOR_BODY_Z1 = 238.0, 338.0
MOTOR_SHAFT_R = 6.0
MOTOR_SHAFT_Z0, MOTOR_SHAFT_Z1 = 190.0, 230.0

# ---- timing belts / guard ----------------------------------------------
BELT_Z0, BELT_Z1 = 202.0, 208.0
BELT_R_IN = 30.5
BELT_R_OUT = 36.0
BELT_CENTERS_X = (MOTOR_X, DISC_X)      # -585, -690
BELT_CENTER_DIST = abs(DISC_X - MOTOR_X)  # 105
GUARD_X0, GUARD_X1 = -730.0, -550.0
GUARD_Y0, GUARD_Y1 = -215.0, 215.0
GUARD_Z0, GUARD_Z1 = 220.0, 225.0
STANDOFF_X = (-720.0, -560.0)
STANDOFF_Y = (200.0, -200.0)

# ---- adapters / brackets / pins ----------------------------------------
ADAPTER_X0, ADAPTER_X1 = -585.0, -515.0
ADAPTER_Z0, ADAPTER_Z1 = 150.0, 250.0
ADAPTER_T = 6.0
DECK_BRACKET_X0 = DECK_PIVOT_X_LOW - 40.0
DECK_BRACKET_X1 = DECK_PIVOT_X_LOW + 40.0
DECK_BRACKET_Z0, DECK_BRACKET_Z1 = 80.0, 200.0
PIN_R = 5.6
HOLE_R = 6.0

# ---- lever and actuator ------------------------------------------------
LEVER_DX = -80.0
LEVER_DZ = 100.0
LEVER_WIDTH = 16.0
LEVER_HOLE_R = 7.0
ACT_ANCHOR_X, ACT_ANCHOR_Z = -380.0, 340.0
ACT_Y = 330.0
ACT_BODY_R = 22.0
ACT_BODY_LEN = 160.0
ACT_ROD_R = 5.0
ACT_EYE_R = 12.0
ACT_EYE_T = 12.0

TOWER_X0, TOWER_X1 = -585.0, -360.0
TOWER_POST_Y0, TOWER_POST_Y1 = 300.0, 306.0
TOWER_Y0, TOWER_Y1 = 360.0, 370.0
TOWER_Z0, TOWER_Z1 = 250.0, 380.0
TOWER_BRIDGE_Z0, TOWER_BRIDGE_Z1 = 370.0, 380.0
TOWER_SLOT_X = ACT_ANCHOR_X
TOWER_SLOT_Z = ACT_ANCHOR_Z
TOWER_SLOT_LEN = 60.0
TOWER_SLOT_W = 14.0

# ---- anti-scalp wheels --------------------------------------------------
WHEEL_X = -800.0
WHEEL_R = 40.0
WHEEL_WIDTH = 30.0
WHEEL_Z_LOW = 40.0
WHEEL_Y_LEFT = 321.0
WHEEL_Y_RIGHT = -321.0
WHEEL_BRACKET_X0, WHEEL_BRACKET_X1 = -820.0, -781.0
WHEEL_BRACKET_Z0, WHEEL_BRACKET_Z1 = 30.0, 140.0


def rotate_xz(dx, dz, deg):
    a = math.radians(deg)
    return dx * math.cos(a) - dz * math.sin(a), dx * math.sin(a) + dz * math.cos(a)


def link_rotation_deg():
    """Rotation in the XZ plane (standard CCW) from lowered to raised link."""
    low = math.degrees(math.atan2(LOWER_DZ, DX_LOW))
    up = math.degrees(math.atan2(UPPER_DZ, DX_UP))
    d = (up - low + 180.0) % 360.0 - 180.0
    return d


LEVER_ROT_DEG = link_rotation_deg()
LEVER_TIP_LOW = (CH_X + LEVER_DX, CH_Z_LOWER + LEVER_DZ)
_ldx, _ldz = rotate_xz(LEVER_DX, LEVER_DZ, LEVER_ROT_DEG)
LEVER_TIP_RAISED = (CH_X + _ldx, CH_Z_LOWER + _ldz)
