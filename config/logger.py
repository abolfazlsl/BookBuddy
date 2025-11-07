from datetime import datetime

LOGFILE = "bookbuddy.log"

def log_to_file(message: str) -> None:
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.utcnow().isoformat()} {message}\n")
