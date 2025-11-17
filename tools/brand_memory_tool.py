# Simple JSON-backed memory for brand voice and preferences.

import json
from pathlib import Path

class BrandMemory:
    def __init__(self, path: str = "memory/memory_bank.json"):
        self.path = Path(path)
        self.data = {}
        if self.path.exists():
            try:
                self.data = json.load(self.path.open())
            except Exception:
                self.data = {}
        else:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.save()

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value):
        self.data[key] = value
        self.save()

    def save(self):
        with self.path.open('w') as f:
            json.dump(self.data, f, indent=2)
