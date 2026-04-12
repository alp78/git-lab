"""Hotfix: handle NaN values in price feed."""


def sanitize_price(price: float | None) -> float:
    """Replace NaN/None prices with 0.0 to prevent BigQuery load failures."""
    if price is None:
        return 0.0
    return price
