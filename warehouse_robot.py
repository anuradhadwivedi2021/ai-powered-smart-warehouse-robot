from dotenv import load_dotenv
from cyberwave import Cyberwave
import time

load_dotenv()

cw = Cyberwave()
cw.affect("playground")

robot = cw.twin(
    twin_id="44378a19-81e7-43df-917c-e66c0b744e9a"
)

print("Automatic Robot Started!")

movements = [
    ("Rotate right", {"shoulder_pan": 0.5}),
    ("Rotate left", {"shoulder_pan": -0.5}),
    ("Open gripper", {"gripper": 0.8}),
    ("Close gripper", {"gripper": 0.0}),
    ("Return to center", {"shoulder_pan": 0.0})
]

for name, joints in movements:
    print(name)
    robot.set_joints(joints)
    time.sleep(3)

print("Automatic movement completed!")

cw.disconnect()