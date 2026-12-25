import time
from pathlib import Path
import numpy as np

import mujoco
import mujoco.viewer

SCENE = Path(__file__).parent / "robotstudio_so101" / "scene.xml"


class SimArm:
    def __init__(self):
        self.model = mujoco.MjModel.from_xml_path(str(SCENE))
        self.data = mujoco.MjData(self.model)
        self.viewer = mujoco.viewer.launch_passive(self.model, self.data)

    def move(self, joints, gripper, seconds):
        goal = np.array([*joints, gripper])
        start = self.data.ctrl.copy()
        steps = int(seconds / self.model.opt.timestep)

        for i in range(steps):
            part = (i + 1) / steps
            self.data.ctrl[:] = start + (goal - start) * part
            mujoco.mj_step(self.model, self.data)
            self.viewer.sync()
            time.sleep(self.model.opt.timestep)

    def joints(self):
        return self.data.qpos[:5].copy()


if __name__ == "__main__":
    arm = SimArm()
    arm.move([0.5, 0, 0, 0, 0], 0, 1)
    print(arm.joints())
    arm.move([-0.5, 0, 0, 0, 0], 1, 2)
    arm.move([0, 0, 0, 0, 0], 0, 1)
    arm.viewer.close()