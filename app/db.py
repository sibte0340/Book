import json
import os

DB_PATH = "app/db.json"


def load_db():
    if not os.path.exists(DB_PATH):
        return {}

    try:
        with open(DB_PATH, "r") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)

    except json.JSONDecodeError:
        return {}


def save_db(db):
    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=4)