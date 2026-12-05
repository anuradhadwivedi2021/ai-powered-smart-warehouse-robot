from cyberwave import Cyberwave
from dotenv import load_dotenv
from pathlib import Path
import os

env_path = Path(__file__).with_name(".env")
load_dotenv(env_path, override=True, encoding="utf-8-sig")

api_key = os.getenv("CYBERWAVE_API_KEY", "").strip()
print("API key length:", len(api_key))

if len(api_key) < 10:
    print("ERROR: .env khali hai, save nahi hui, ya naam galat hai")
    raise SystemExit

try:
    cw = Cyberwave(api_key=api_key)
    workspaces = cw.workspaces.list()
    print("Connection successful!")
    print(workspaces)
except Exception as e:
    print("Connection failed:")
    print(e)