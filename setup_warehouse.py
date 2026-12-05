from dotenv import load_dotenv
from cyberwave import Cyberwave

from cyberwave.rest.models.environment_procedural_primitive_create_schema import (
    EnvironmentProceduralPrimitiveCreateSchema as Create
)

from cyberwave.rest.models.environment_procedural_primitive_patch_schema import (
    EnvironmentProceduralPrimitivePatchSchema as Patch
)

from cyberwave.rest.models.position import Position
from cyberwave.rest.models.size import Size

load_dotenv()
cw = Cyberwave()

# Existing warehouse environment
env = cw.environments.get(
    "anuradhas-workspace/envs/quickstart-environment"
)

print("Environment:", env.name)

# Find existing scene objects
def find_objects(data):
    if isinstance(data, dict):
        if "name" in data and "template_key" in data:
            if data.get("id"):
                yield data

        for value in data.values():
            yield from find_objects(value)

    elif isinstance(data, list):
        for item in data:
            yield from find_objects(item)


objects = {
    obj["name"]: obj
    for obj in find_objects(env.model_dump())
}

red = objects.get("Warehouse Package")
blue = objects.get("Blue Package")

if not red or not blue:
    raise SystemExit(
        "Existing packages not found in environment data. "
        "No changes made."
    )

if not red.get("template_key"):
    raise SystemExit("Cube template not found.")

packages = [
    ("Blue Package", 0.08, "#0000FF"),
    ("Green Package", -0.08, "#00FF00")
]

for name, y, color in packages:

    position = Position(
        actual_instance={
            "x": 0.20,
            "y": y,
            "z": 0.015
        }
    )

    size = Size(
        actual_instance={
            "x": 0.03,
            "y": 0.03,
            "z": 0.03
        }
    )

    existing = objects.get(name)

    if existing:
        primitive_id = existing["id"]

    else:
        result = cw.api.src_app_api_environments_create_environment_procedural_primitive(
            env.uuid,
            Create(
                template_key=red["template_key"],
                name=name,
                parameters=red.get("parameters"),
                position=position,
                fixed_base=False
            )
        )

        primitive_id = result.id

    cw.api.src_app_api_environments_update_environment_procedural_primitive(
        env.uuid,
        primitive_id,
        Patch(
            name=name,
            position=position,
            size=size,
            color=color,
            fixed_base=False
        )
    )

    print(name, "configured successfully!")

print("Warehouse setup completed!")
cw.disconnect()