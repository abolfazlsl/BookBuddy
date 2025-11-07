from colorama import init, Fore, Style
from storage.json_handler import JSONStorage
from services.reading_tracker import ReadingTracker
from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook
from storage.data_exporter import export_json, export_pickle
from storage.pickle_handler import PickleStorage
from services.progress_manager import summarize_progress

init(autoreset=True)

MENU = f"""
{Fore.GREEN}🖥️ BookBuddy{Style.RESET_ALL}
Track your reading, log progress, and manage your personal library.

Main Menu:
1. Add a new book
2. View all books
3. Log reading progress
4. View reading progress
5. Export book data
6. Import book data
7. Exit
"""

def prompt(prompt_text: str) -> str:
    return input(prompt_text).strip()

def add_book_flow(tracker: ReadingTracker):
    print(f"\n{Fore.BLUE}📘 Add a New Book{Style.RESET_ALL}")
    typ = prompt("Type (1=Book,2=EBook,3=AudioBook): ")
    title = prompt("Enter book title: ")
    author = prompt("Enter author name: ")
    genre = prompt("Enter genre: ")
    pages = int(prompt("Enter total pages: "))
    if typ == "2":
        size = float(prompt("Enter file size (MB): "))
        tracker.add_book(EBook(title, author, genre, pages, size))
    elif typ == "3":
        dur = int(prompt("Enter duration (minutes): "))
        tracker.add_book(AudioBook(title, author, genre, pages, dur))
    else:
        tracker.add_book(Book(title, author, genre, pages))
    print(f"{Fore.GREEN}✅ Book '{title}' added successfully!{Style.RESET_ALL}")
    print("Returning to main menu...")

def view_books_flow(tracker: ReadingTracker):
    print(f"\n{Fore.CYAN}📚 Your Library:{Style.RESET_ALL}")
    lines = tracker.list_books()
    if not lines:
        print("No books in library.")
    else:
        for i, line in enumerate(lines, 1):
            print(f"{i}. {line}")
    print("Returning to main menu...")

def log_progress_flow(tracker: ReadingTracker):
    print(f"\n{Fore.BLUE}📖 Log Reading Progress{Style.RESET_ALL}")
    title = prompt("Enter book title: ")
    pages = int(prompt("Enter pages read: "))
    notes = prompt("Enter notes (optional): ")
    ok = tracker.log_progress(title, pages, notes)
    if ok:
        print(f"{Fore.GREEN}✅ Reading log added!{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ Book not found.{Style.RESET_ALL}")
    print("Returning to main menu...")

def view_progress_flow(tracker: ReadingTracker):
    print(f"\n{Fore.MAGENTA}📈 Reading Progress:{Style.RESET_ALL}")
    summary = summarize_progress(tracker.books)
    if not summary:
        print("No books.")
    else:
        for s in summary:
            pct = s["progress_percent"]
            print(f"{s['title']} - {s['read_pages']}/{s['total_pages']} pages read ({pct}%)")
    print("Returning to main menu...")

def export_flow(tracker: ReadingTracker):
    print(f"\n{Fore.YELLOW}📤 Export Book Data{Style.RESET_ALL}")
    print("Choose format:\n1. JSON\n2. Pickle")
    choice = prompt("Choice: ")
    fname = prompt("Enter filename (without extension ok): ")
    try:
        if choice == "1":
            # export JSON: use to_dict for each book
            export_json(fname if fname.lower().endswith(".json") else fname + ".json",
                        [b.to_dict() for b in tracker.books])
        else:
            # export pickle: data_exporter will append .pickle if needed and convert objects to dicts
            export_pickle(fname if (fname.lower().endswith(".pickle") or fname.lower().endswith(".pkl")) else fname + ".pickle",
                          tracker.books)
        print(f"{Fore.GREEN}✅ Data exported to '{fname}'{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}❌ Export failed: {e}{Style.RESET_ALL}")
    print("Returning to main menu...")

def import_flow(tracker: ReadingTracker):
    print(f"\n{Fore.YELLOW}📥 Import Book Data{Style.RESET_ALL}")
    fname = prompt("Enter filename (with or without extension): ")
    # Try JSON first, then pickle. Be permissive about extensions.
    candidates = [fname]
    if not any(fname.lower().endswith(ext) for ext in (".json", ".pickle", ".pkl")):
        candidates = [fname + ".json", fname + ".pickle", fname + ".pkl", fname]

    imported = None
    import_err = None

    # try JSON candidates
    for c in candidates:
        try:
            import json
            with open(c, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                # list of dicts expected
                tracker.books = [Book.from_dict(d) for d in data]
                tracker.save()
                imported = c
                break
        except Exception as e:
            import_err = e
            continue

    # if not imported yet, try pickle
    if not imported:
        for c in candidates:
            try:
                pk = PickleStorage(c)
                obj = pk.load()
                if obj is None:
                    continue
                if isinstance(obj, list):
                    # if list of dicts -> convert; if list of Book objects -> accept
                    if obj and isinstance(obj[0], dict):
                        tracker.books = [Book.from_dict(d) for d in obj]
                    elif obj and hasattr(obj[0], "to_dict"):
                        tracker.books = obj
                    else:
                        # empty list or unknown content -> try to interpret as dicts
                        tracker.books = []
                    tracker.save()
                    imported = c
                    break
            except Exception as e:
                import_err = e
                continue

    if imported:
        print(f"{Fore.GREEN}✅ Data imported from '{imported}'{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ Import failed. Last error: {import_err}{Style.RESET_ALL}")
    print("Returning to main menu...")


def main():
    storage = JSONStorage("library.json")
    tracker = ReadingTracker(storage)
    while True:
        print(MENU)
        choice = prompt("Enter your choice (1-7): ")
        if choice == "1":
            add_book_flow(tracker)
        elif choice == "2":
            view_books_flow(tracker)
        elif choice == "3":
            log_progress_flow(tracker)
        elif choice == "4":
            view_progress_flow(tracker)
        elif choice == "5":
            export_flow(tracker)
        elif choice == "6":
            import_flow(tracker)
        elif choice == "7":
            print(f"{Fore.CYAN}👋 Goodbye!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Invalid choice (1-7).{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
