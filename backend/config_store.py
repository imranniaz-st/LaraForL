import json
from pathlib import Path

CONFIG_PATH = Path(__file__).parent.parent / "config/settings.json"

def load_config():
    if not CONFIG_PATH.exists() or CONFIG_PATH.stat().st_size == 0:
        config = {"php_versions": [], "projects": []}
        save_config(config)
        return config
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=2)
