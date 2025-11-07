from functools import wraps
from datetime import datetime
from typing import Callable
from config.logger import log_to_file
from colorama import Fore, Style

def log_action(action: str) -> Callable:
    """Decorator to log an action (writes to log and prints small message)."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            res = func(*args, **kwargs)
            msg = f"{action} - func:{func.__name__}"
            log_to_file(f"[{datetime.utcnow().isoformat()}] {msg}")
            print(f"{Fore.YELLOW}📝 {action}{Style.RESET_ALL}")
            return res
        return wrapper
    return decorator
