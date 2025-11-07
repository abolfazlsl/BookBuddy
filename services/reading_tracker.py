from storage.log_storage import LogStorage
from models.reading_log import ReadingLog
from utils.decorators import log_action
from models.book import Book
from typing import List, Optional


class ReadingTracker:
    """Keeps books and reading logs, exposes library operations."""
    def __init__(self, storage):
        self.storage = storage  # JSONStorage instance
        self.books: List[Book] = []
        self.logs: List[ReadingLog] = []
        self.log_storage = LogStorage()
        self.load()

    def load(self):
        raw = self.storage.load()
        self.books = [Book.from_dict(b) for b in raw]

    def save(self):
        self.storage.save([b.to_dict() for b in self.books])

    @log_action("Add book")
    def add_book(self, book: Book) -> None:
        self.books.append(book)
        self.save()

    @log_action("Remove book")
    def remove_book(self, title: str) -> bool:
        for b in self.books:
            if b.title.lower() == title.lower():
                self.books.remove(b)
                self.save()
                return True
        return False

    def list_books(self) -> List[str]:
        return [b.info() + f" - {b.progress_percent()}% read" for b in self.books]

    def find_book(self, title: str) -> Optional[Book]:
        for b in self.books:
            if b.title.lower() == title.lower():
                return b
        return None

    @log_action("Log reading progress")
    def log_progress(self, title: str, pages: int, notes: str = "") -> bool:
        book = self.find_book(title)
        if not book:
            return False

        book.read(pages)
        self.save()

        # ✅ Create and persist reading log
        log = ReadingLog(book.title, pages, notes)
        self.logs.append(log)
        self.log_storage.append(log.to_dict())

        return True
