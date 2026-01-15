import subprocess
import json
from pathlib import Path

CONFIG_PATH = Path(__file__).parent.parent / "config/settings.json"

def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=2)

def detect_php_versions():
    try:
        output = subprocess.check_output("ls /usr/bin/php*", shell=True).decode()
        versions = [v.strip() for v in output.split("\n") if "php" in v]
        result = []
        for v in versions:
            try:
                ver = subprocess.check_output(f"{v} -v | head -n 1", shell=True).decode().strip()
                result.append({"path": v, "version": ver})
            except:
                continue
        return result
    except:
        return []

def add_php_path(path):
    config = load_config()
    if path not in config["php_versions"]:
        config["php_versions"].append(path)
        save_config(config)

