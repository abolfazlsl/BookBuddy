import json
import pickle
from typing import List, Any

def export_json(filename: str, books: List[dict]) -> None:
    """Save list of book dicts to JSON (adds .json if needed)."""
    if not filename.lower().endswith(".json"):
        filename = filename + ".json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4)

def export_pickle(filename: str, books: List[Any]) -> None:
    """
    Save a list to pickle. If items are Book objects, convert to dict first.
    This makes pickle files stable across code restarts.
    """
    if not (filename.lower().endswith(".pkl") or filename.lower().endswith(".pickle")):
        filename = filename + ".pickle"
    to_dump = []
    for b in books:
        # if object has to_dict (Book objects), convert; if already dict, keep
        if hasattr(b, "to_dict"):
            to_dump.append(b.to_dict())
        else:
            to_dump.append(b)
    with open(filename, "wb") as f:
        pickle.dump(to_dump, f)
