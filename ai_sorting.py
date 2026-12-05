from dotenv import load_dotenv
from cyberwave import Cyberwave
from cyberwave.rest.models.position import Position

from cyberwave.rest.models.environment_procedural_primitive_patch_schema import (
    EnvironmentProceduralPrimitivePatchSchema as Patch
)

load_dotenv()
cw = Cyberwave()

env = cw.environments.get(
    "anuradhas-workspace/envs/quickstart-environment"
)

# Package sorting destinations
packages = {
    "red": {
        "name": "Warehouse Package",
        "zone": "Dispatch Zone",
        "position": [-0.20, 0.00, 0.015]
    },
    "blue": {
        "name": "Blue Package",
        "zone": "Storage Zone",
        "position": [-0.20, 0.08, 0.015]
    },
    "green": {
        "name": "Green Package",
        "zone": "Packing Zone",
        "position": [-0.20, -0.08, 0.015]
    }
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

print("\nSMART WAREHOUSE SORTING SYSTEM")
print("System connected successfully!")
print("Available packages: Red, Blue, Green")
print("Type exit to stop.")

try:
    while True:

        command = input("\nEnter package colour: ")
        command = command.strip().lower()

        if command == "exit":
            break

        if command not in packages:
            print("Invalid package colour.")
            continue

        package = packages[command]

        obj = objects.get(package["name"])

        if not obj:
            print("Package not found!")
            continue

        x, y, z = package["position"]

        print("Selected:", package["name"])
        print("Destination:", package["zone"])

        cw.api.src_app_api_environments_update_environment_procedural_primitive(
            env.uuid,
            obj["id"],
            Patch(
                position=Position(
                    actual_instance={
                        "x": x,
                        "y": y,
                        "z": z
                    }
                )
            )
        )

        print("Virtual package relocated successfully!")
        print("Sorting logic executed!")

finally:
    cw.disconnect()