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


