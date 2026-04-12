"""Data validation module for pipeline inputs."""


def validate_ticker(ticker: str) -> bool:
    """Validate that a ticker symbol follows exchange conventions."""
    if not ticker or not isinstance(ticker, str):
        return False
    parts = ticker.split(".")
    return len(parts) <= 2 and all(p.isalpha() for p in parts)


def validate_price(price: float) -> bool:
    """Validate that a price value is positive and within reasonable bounds."""
    return isinstance(price, (int, float)) and 0 < price < 1_000_000
