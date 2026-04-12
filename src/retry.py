"""Retry decorator for flaky API calls."""

import time
from functools import wraps


def retry(max_attempts: int = 3, delay: float = 1.0):
    """Retry a function call on failure with exponential backoff."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts:
                        raise
                    time.sleep(delay * (2 ** (attempt - 1)))

        return wrapper

    return decorator
