"""
Model: Database handler for face embeddings storage.
Reads/writes user face data to a local JSON file.
"""

import json
import os
import numpy as np
from config import settings


class Database:
    def __init__(self, db_path=None):
        self.db_path = db_path or settings.FACE_DB_PATH
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        if not os.path.exists(self.db_path):
            self._write([])

    def _write(self, data):
        with open(self.db_path, "w") as f:
            json.dump(data, f, indent=2)

    def load_all_users(self):
        """Return list of dicts: [{name, encodings}, ...]"""
        with open(self.db_path, "r") as f:
            raw = json.load(f)
        users = []
        for entry in raw:
            users.append({
                "name": entry["name"],
                "encodings": [np.array(enc) for enc in entry["encodings"]],
            })
        return users

    def add_user(self, name, encodings):
        """
        Add a new user with their face encodings.
        encodings: list of numpy arrays (face embeddings).
        """
        with open(self.db_path, "r") as f:
            data = json.load(f)

        serialized = [enc.tolist() for enc in encodings]
        data.append({"name": name, "encodings": serialized})
        self._write(data)

    def remove_user(self, name):
        """Remove a user by name."""
        with open(self.db_path, "r") as f:
            data = json.load(f)
        data = [u for u in data if u["name"] != name]
        self._write(data)

    def list_users(self):
        """Return list of registered user names."""
        with open(self.db_path, "r") as f:
            data = json.load(f)
        return [u["name"] for u in data]

    def user_count(self):
        return len(self.list_users())
