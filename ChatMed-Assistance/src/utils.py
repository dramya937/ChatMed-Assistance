import json
import os

def load_config():
    """Load config/settings.json"""
    config_path = os.path.join("config", "settings.json")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)
