from math import pi
from pathlib import Path

import mujoco

from kinematics import side

SCENE = Path(__file__).parent / "robotstudio_so101" / "scene.xml"
model = mujoco.MjModel.from_xml_path(str(SCENE))
data = mujoco.MjData(model)

for lift, elbow in [(0, 0), (0.5, 0), (0.5, 0.5), (-0.5, 1.0)]:
    wrist = pi / 2 - lift - elbow
    data.qpos[:] = [0, lift, elbow, wrist, 0, 0]
    mujoco.mj_forward(model, data)
    x, y, z = data.site("gripperframe").xpos
    mine = side(lift, elbow)
    print("MuJoCo:", round(x - 0.0388, 3), round(z, 3), " ich:", round(mine[0], 3), round(mine[1], 3))