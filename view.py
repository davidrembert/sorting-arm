from pathlib import Path

import mujoco
import mujoco.viewer

SCENE = Path(__file__).parent / "robotstudio_so101" / "scene.xml"

model = mujoco.MjModel.from_xml_path(str(SCENE))
data = mujoco.MjData(model)

for i in range(model.njnt):
    print(model.joint(i).name)

mujoco.viewer.launch(model, data)
