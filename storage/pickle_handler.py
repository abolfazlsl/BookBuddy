import pickle
from pathlib import Path
from typing import Any

class PickleStorage:
    def __init__(self, filename: str = "library.pickle"):
        self.path = Path(filename)

    def save(self, obj: Any) -> None:
        with self.path.open("wb") as f:
            pickle.dump(obj, f)

    def load(self) -> Any:
        try:
            with self.path.open("rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return None
