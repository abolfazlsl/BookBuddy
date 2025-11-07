from .book import Book
from colorama import Fore, Style

class EBook(Book):
    """Electronic book with file_size (MB)."""
    def __init__(self, title: str, author: str, genre: str, pages: int, file_size: float):
        super().__init__(title, author, genre, pages)
        self.file_size = float(file_size)

    def info(self) -> str:
        return f"{Fore.GREEN}[E-Book]{Style.RESET_ALL} {super().info()} ({self.file_size} MB)"
