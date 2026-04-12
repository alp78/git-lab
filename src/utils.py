"""Utility functions for the stock pipeline."""


def load_symbols(path: str = "symbols.txt") -> list[str]:
    """Load ticker symbols from a text file, one per line."""
    with open(path) as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def chunk(items: list, size: int = 50) -> list[list]:
    """Split a list into chunks of the given size."""
    return [items[i : i + size] for i in range(0, len(items), size)]
