from pathlib import Path
from backend.config_store import load_config, save_config

def add_project(path):
    path = str(Path(path).resolve())
    config = load_config()
    # Check if already added
    if any(p['path'] == path for p in config['projects']):
        return False
    # Detect Laravel project
    is_laravel = (Path(path) / "artisan").exists()
    config['projects'].append({
        "path": path,
        "laravel": is_laravel
    })
    save_config(config)
    return True

def get_projects():
    return load_config()['projects']
