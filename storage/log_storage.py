import json
from pathlib import Path
from typing import List, Dict, Any


class LogStorage:
    """Handles saving and loading of reading logs."""
    def __init__(self, filename: str = "reading_logs.json"):
        self.path = Path(filename)

    def load(self) -> List[Dict[str, Any]]:
        try:
            with self.path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def append(self, record: Dict[str, Any]) -> None:
        logs = self.load()
        logs.append(record)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(logs, f, indent=4)
