import time
from pathlib import Path

import mujoco
import mujoco.viewer

SCENE = Path(__file__).parent / "robotstudio_so101" / "scene.xml"

model = mujoco.MjModel.from_xml_path(str(SCENE))
data = mujoco.MjData(model)


with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        if int(data.time) % 2 == 0:
            data.ctrl[0] = 0.5
        else:
            data.ctrl[0] = -0.5
        mujoco.mj_step(model, data)
        viewer.sync()
        time.sleep(model.opt.timestep)