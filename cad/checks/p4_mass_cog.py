"""Read-only mass and CoG estimate for P4 working/retracted states."""

from p4_left_arm import p4_arm_working, p4_arm_retracted


def summarize(label, handle):
    total = 0.0
    sx = sy = sz = 0.0
    for part in handle.shape.children:
        m = part.mass() / 1000.0
        c = part.center()
        total += m
        sx += m * c.X
        sy += m * c.Y
        sz += m * c.Z
    print(f"{label}: mass {total:.2f} kg; CoG ({sx/total:.1f}, {sy/total:.1f}, {sz/total:.1f}) mm")
    return total, (sx / total, sy / total, sz / total)


if __name__ == "__main__":
    m_w, c_w = summarize("P4 working", p4_arm_working())
    m_r, c_r = summarize("P4 retracted", p4_arm_retracted())
    # P3 CAD values from cad/checks/p3_mass_cog.py
    m_p3, c_p3 = 37.70, (-634.6, 60.6, 184.0)
    mt = m_p3 + m_w
    print(f"P3 + P4 working combined: mass {mt:.2f} kg; CoG "
          f"({(m_p3*c_p3[0]+m_w*c_w[0])/mt:.1f}, "
          f"{(m_p3*c_p3[1]+m_w*c_w[1])/mt:.1f}, "
          f"{(m_p3*c_p3[2]+m_w*c_w[2])/mt:.1f}) mm")
    print("P3 values are the CAD material masses from the P3 report; P4 includes "
          "purchased motors as hollow steel envelopes and a tiny CAD torsion coil.")
