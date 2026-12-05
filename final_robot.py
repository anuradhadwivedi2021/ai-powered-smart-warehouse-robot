from dotenv import load_dotenv
from cyberwave import Cyberwave
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from cyberwave.rest.models.position import Position
from cyberwave.rest.models.environment_procedural_primitive_patch_schema import (
    EnvironmentProceduralPrimitivePatchSchema as Patch
)

import time
import re

load_dotenv()

# AI training dataset
commands = [
    "sort red package",
    "move red box",
    "send red package to dispatch",
    "dispatch the red item",

    "sort blue package",
    "move blue box",
    "send blue package to storage",
    "store the blue item",

    "sort green package",
    "move green box",
    "send green package to packing",
    "pack the green item"
]

labels = ["red"] * 4 + ["blue"] * 4 + ["green"] * 4

vectorizer = TfidfVectorizer(ngram_range=(1, 2))

model = LogisticRegression(C=10, max_iter=1000)

model.fit(
    vectorizer.fit_transform(commands),
    labels
)

# Connect Cyberwave
cw = Cyberwave()

env = cw.environments.get(
    "anuradhas-workspace/envs/quickstart-environment"
)

cw.affect("playground")

robot = cw.twin(
    twin_id="44378a19-81e7-43df-917c-e66c0b744e9a"
)

packages = {
    "red": ("Warehouse Package", "Dispatch Zone", 0.00),
    "blue": ("Blue Package", "Storage Zone", 0.08),
    "green": ("Green Package", "Packing Zone", -0.08)
}


def find_objects(data):

    if isinstance(data, dict):

        if data.get("id") and "template_key" in data:
            yield data

        for value in data.values():
            yield from find_objects(value)

    elif isinstance(data, list):

        for item in data:
            yield from find_objects(item)


objects = {
    obj["name"]: obj
    for obj in find_objects(env.model_dump())
    if obj.get("name")
}


def move_package(color, x):

    name, zone, y = packages[color]

    cw.api.src_app_api_environments_update_environment_procedural_primitive(
        env.uuid,
        objects[name]["id"],
        Patch(
            position=Position(
                actual_instance={
                    "x": x,
                    "y": y,
                    "z": 0.015
                }
            )
        )
    )


def robot_demo(color):

    angles = {
        "red": 0.5,
        "blue": 0.8,
        "green": 0.2
    }

    movements = [
        ("Rotate arm", {"shoulder_pan": angles[color]}),
        ("Open gripper", {"gripper": 0.8}),
        ("Lower arm", {"shoulder_lift": 0.0}),
        ("Close gripper", {"gripper": 0.0}),
        ("Raise arm", {"shoulder_lift": 0.5}),
        ("Rotate arm", {"shoulder_pan": -0.5}),
        ("Open gripper", {"gripper": 0.8})
    ]

    for name, joints in movements:

        print("Robot:", name)

        robot.set_joints(joints)

        time.sleep(2)

    print("Robot movement sequence sent.")


print("=" * 45)
print("AI POWERED SMART WAREHOUSE ROBOT")
print("Machine Learning model ready!")
print("Cyberwave robot connected!")
print("Mode: Virtual demonstration")
print("Type reset or exit.")
print("=" * 45)

try:

    while True:

        command = input("\nEnter AI command: ").strip().lower()

        if command == "exit":
            break

        if command == "reset":

            for color in packages:
                move_package(color, 0.20)

            robot.set_joints({
                "shoulder_pan": 0.0,
                "shoulder_lift": 0.0,
                "elbow_flex": 0.0,
                "wrist_flex": 0.0,
                "wrist_roll": 0.0,
                "gripper": 0.0
            })

            print("Warehouse reset successfully!")
            continue

        words = set(re.findall(r"\b\w+\b", command))
        colors = words.intersection(packages)

        if len(colors) != 1:
            print("Enter one package colour.")
            continue

        if words.intersection({
            "not", "never", "stop", "cancel",
            "and", "then", "wrong"
        }) or "n't" in command:
            print("Invalid command.")
            continue

        if not words.intersection({
            "sort", "move", "send",
            "dispatch", "store", "pack"
        }):
            print("Unknown sorting instruction.")
            continue

        features = vectorizer.transform([command])

        prediction = model.predict(features)[0]
        confidence = max(model.predict_proba(features)[0])

        print("AI Prediction:", prediction)
        print(f"Confidence: {confidence * 100:.2f}%")

        if confidence < 0.50 or prediction not in colors:
            print("Command unclear.")
            continue

        name, zone, y = packages[prediction]

        print("Package:", name)
        print("Destination:", zone)

        # Demonstrate robotic movement
        robot_demo(prediction)

        # Update virtual package position
        move_package(prediction, -0.20)

        print("Virtual package relocated!")
        print("Sorting demonstration completed!")

finally:

    cw.disconnect()