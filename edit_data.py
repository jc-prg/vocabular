import os
import json


DATA_FILE = "latein.json"


def load_text():
    """Load text from JSON file if it exists."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("text", "")
        except (json.JSONDecodeError, IOError):
            return ""
    return ""


def save_text(text):
    """Save text to JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"text": text}, f, ensure_ascii=False, indent=2)


def load_data():
    """Load text from JSON file if it exists."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                data["return"] = "OK"
                return data
        except (json.JSONDecodeError, IOError):
            return {"return": "ERROR"}
    return  {"return": "ERROR"}


def save_data(data):
    """Save text to JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


