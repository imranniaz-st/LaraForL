import json
from pathlib import Path
import subprocess

CONFIG_PATH = Path(__file__).parent.parent / "config/settings.json"

def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=2)

def add_project(name, path):
    config = load_config()
    config["projects"].append({"name": name, "path": path})
    save_config(config)

def run_artisan(project_path, command):
    return subprocess.check_output(f"php artisan {command}", shell=True, cwd=project_path).decode()
