from typing import Dict
from datetime import datetime

class ReadingLog:
    """A small record for each reading session."""
    def __init__(self, book_title: str, pages_read: int, notes: str = ""):
        self.book_title = book_title
        self.pages_read = int(pages_read)
        self.notes = notes
        self.timestamp = datetime.utcnow().isoformat() + "Z"

    def to_dict(self) -> Dict:
        return {
            "book_title": self.book_title,
            "pages_read": self.pages_read,
            "notes": self.notes,
            "timestamp": self.timestamp
        }
