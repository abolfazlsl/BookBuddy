from typing import List, Dict
from models.book import Book

def summarize_progress(books: List[Book]) -> List[Dict]:
    """Return list of dicts with progress summaries."""
    out = []
    for b in books:
        out.append({
            "title": b.title,
            "read_pages": b.read_pages,
            "total_pages": b.pages,
            "progress_percent": b.progress_percent()
        })
    return out
