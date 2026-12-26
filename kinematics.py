from math import cos, sin, radians


def tip(shoulder, elbow, l1, l2):
    xs = cos(shoulder) * l1
    zs = sin(shoulder) * l1
    relbow = shoulder + elbow
    xe = cos(relbow) * l2
    ze = sin(relbow) * l2
    x = xs + xe
    z = zs + ze
    return x, z


def side(lift, elbow):
    shoulder = 1.3273 - lift
    bend = -1.2888 - elbow
    x, z = tip(shoulder, bend, 0.1160, 0.1350)
    x = x + 0.0304 + 0.0121
    z = z + 0.1166 - 0.1592
    return x, z 