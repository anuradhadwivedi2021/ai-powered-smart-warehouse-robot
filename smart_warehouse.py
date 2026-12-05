from dotenv import load_dotenv
from cyberwave import Cyberwave
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from cyberwave.rest.models.position import Position

from cyberwave.rest.models.environment_procedural_primitive_patch_schema import (
    EnvironmentProceduralPrimitivePatchSchema as Patch
)

import re

load_dotenv()

# Machine Learning training dataset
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
X = vectorizer.fit_transform(commands)

model = LogisticRegression(C=10, max_iter=1000)
model.fit(X, labels)

# Connect Cyberwave
cw = Cyberwave()

env = cw.environments.get(
    "anuradhas-workspace/envs/quickstart-environment"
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


print("=" * 45)
print("AI POWERED SMART WAREHOUSE")
print("Machine Learning model trained!")
print("Cyberwave connected!")
print("Type reset to restore packages.")
print("Type exit to stop.")
print("=" * 45)

try:
    while True:

        command = input("\nEnter AI command: ").strip().lower()

        if command == "exit":
            break

        if command == "reset":
            for color in packages:
                move_package(color, 0.20)

            print("All packages restored!")
            continue

        words = set(re.findall(r"\b\w+\b", command))
        colors = words.intersection(packages)

        if len(colors) != 1 or words.intersection(
            {"not", "never", "don't", "stop", "cancel"}
        ) or "don't" in command:
            print("Enter one valid package sorting command.")
            continue

        if not words.intersection(
            {"sort", "move", "send", "dispatch", "store", "pack"}
        ):
            print("Unknown sorting instruction.")
            continue

        features = vectorizer.transform([command])

        prediction = model.predict(features)[0]
        confidence = max(model.predict_proba(features)[0])

        print("AI Prediction:", prediction)
        print(f"Confidence: {confidence * 100:.2f}%")

        if confidence < 0.50 or prediction not in colors:
            print("Command unclear. Please try again.")
            continue

        name, zone, y = packages[prediction]

        print("Package:", name)
        print("Destination:", zone)

        move_package(prediction, -0.20)

        print("Virtual sorting completed!")

finally:
    cw.disconnect()