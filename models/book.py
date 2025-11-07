from typing import Dict
from colorama import Fore, Style

class Book:
    """Base class for a generic book."""
    def __init__(self, title: str, author: str, genre: str, pages: int):
        self.title = title
        self.author = author
        self.genre = genre
        self.pages = int(pages)
        self.read_pages = 0

    # instance method
    def read(self, pages: int) -> None:
        """Add pages to read progress (clamped to total pages)."""
        self.read_pages += int(pages)
        if self.read_pages > self.pages:
            self.read_pages = self.pages

    def progress_percent(self) -> float:
        if self.pages == 0:
            return 0.0
        return round((self.read_pages / self.pages) * 100, 2)

    def info(self) -> str:
        return f"{Fore.CYAN}{self.title}{Style.RESET_ALL} by {self.author} [{self.genre}] - {self.pages} pages"

    def to_dict(self) -> Dict:
        return {
            "type": self.__class__.__name__,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "pages": self.pages,
            "read_pages": self.read_pages
        }

    @classmethod
    def from_dict(cls, data: Dict):
        t = data.get("type", "Book")
        if t == "EBook":
            from .ebook import EBook
            b = EBook(data["title"], data["author"], data["genre"], data["pages"], data.get("file_size", 0.0))
        elif t == "AudioBook":
            from .audiobook import AudioBook
            b = AudioBook(data["title"], data["author"], data["genre"], data["pages"], data.get("duration", 0))
        else:
            b = Book(data["title"], data["author"], data["genre"], data["pages"])
        b.read_pages = data.get("read_pages", 0)
        return b
