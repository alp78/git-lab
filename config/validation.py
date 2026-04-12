"""Configuration validation utilities."""


def validate_ticker(ticker: str) -> bool:
    """Validate stock ticker format (1-5 uppercase letters)."""
    if not ticker:
        return False
    return ticker.isalpha() and ticker.isupper() and 1 <= len(ticker) <= 5


def validate_date_range(start: str, end: str) -> bool:
    """Validate date range format and ordering."""
    from datetime import datetime

    try:
        s = datetime.strptime(start, "%Y-%m-%d")
        e = datetime.strptime(end, "%Y-%m-%d")
        return s <= e
    except ValueError:
        return False
