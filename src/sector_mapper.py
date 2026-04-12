"""Map company tickers to GICS sectors."""

GICS_SECTORS = {
    "AAPL": "Information Technology",
    "MSFT": "Information Technology",
    "JPM": "Financials",
    "JNJ": "Health Care",
    "XOM": "Energy",
}


def get_sector(ticker: str) -> str:
    """Return the GICS sector for a given ticker."""
    return GICS_SECTORS.get(ticker, "Unknown")


def get_sector_weight(sector: str, holdings: dict[str, float]) -> float:
    """Calculate the weight of a sector in the portfolio."""
    return sum(w for t, w in holdings.items() if get_sector(t) == sector)
