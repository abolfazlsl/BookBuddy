from .book import Book
from colorama import Fore, Style

class AudioBook(Book):
    """Audio book with duration in minutes."""
    def __init__(self, title: str, author: str, genre: str, pages: int, duration: int):
        super().__init__(title, author, genre, pages)
        self.duration = int(duration)

    def info(self) -> str:
        return f"{Fore.MAGENTA}[AudioBook]{Style.RESET_ALL} {super().info()} ({self.duration} min)"
