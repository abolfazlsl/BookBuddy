import json
from typing import List, Dict, Any
from pathlib import Path

class JSONStorage:
    """Context manager for loading/saving library to JSON."""
    def __init__(self, filename: str = "library.json"):
        self.path = Path(filename)

    def load(self) -> List[Dict[str, Any]]:
        try:
            with self.path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save(self, data: List[Dict[str, Any]]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
