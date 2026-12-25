"""P2 sensor mast: LiDAR 2D at z = 700 mm centre, RTK flexible mast top 800 mm."""

import build123d as bd
from cad import model

from params import LIDAR_X, LIDAR_CENTRE_Z, RTK_X, RTK_TOP_Z


@model
def sensor_mast():
    parts = []

    # LiDAR mast on the front crossmember, from chassis top 240 to LiDAR bottom 665
    lidar_bottom = LIDAR_CENTRE_Z - 35.0
    lidar_top = LIDAR_CENTRE_Z + 35.0
    mast = bd.Box(30.0, 30.0, lidar_bottom - 240.0)
    mast = bd.Pos(LIDAR_X, 0, (240.0 + lidar_bottom) / 2.0) * mast
    mast.label = "lidar_mast"
    mast.color = "#374151"
    parts.append(mast)

    lidar = bd.Box(90.0, 90.0, 70.0)
    lidar = bd.Pos(LIDAR_X, 0, LIDAR_CENTRE_Z) * lidar
    lidar.label = "lidar_2d_z700"
    lidar.color = "#111827"
    parts.append(lidar)

    # RTK flexible mast: thin tube, base on the battery tray rear edge, top 800
    rtk_height = RTK_TOP_Z - 20.0 - 250.0
    rtk = bd.Pos(RTK_X, 0, (250.0 + RTK_TOP_Z - 20.0) / 2.0) * bd.Cylinder(
        8.0, rtk_height
    )
    rtk.label = "rtk_flex_mast"
    rtk.color = "#374151"
    parts.append(rtk)

    antenna = bd.Pos(RTK_X, 0, RTK_TOP_Z - 10.0) * bd.Box(50.0, 50.0, 20.0)
    antenna.label = "rtk_antenna"
    antenna.color = "#111827"
    parts.append(antenna)

    result = bd.Compound(children=parts, label="sensor_mast")
    return result


if __name__ == "__main__":
    sensor_mast()
