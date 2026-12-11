"""Read config/config.json; environment variables override it (BASE_URL, BROWSER, HEADLESS)."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def get_config() -> dict:
    with open(ROOT / "config" / "config.json", encoding="utf-8") as f:
        config = json.load(f)
    config["base_url"] = os.getenv("BASE_URL", config["base_url"])
    config["browser"] = os.getenv("BROWSER", config["browser"]).lower()
    config["headless"] = os.getenv("HEADLESS", "0") == "1"
    return config
