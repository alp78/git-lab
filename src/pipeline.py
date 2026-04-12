"""Stock data pipeline — daily ingestion and transformation."""

import logging

logger = logging.getLogger(__name__)


def fetch_prices(ticker: str) -> dict:
    """Fetch end-of-day prices for a given ticker."""
    logger.info("Fetching prices for %s", ticker)
    return {"ticker": ticker, "close": 42.50, "volume": 1_200_000}


def transform(raw: dict) -> dict:
    """Normalize and validate raw price data."""
    return {
        "ticker": raw["ticker"],
        "close_price": float(raw["close"]),
        "volume": int(raw["volume"]),
    }


def validate(record: dict) -> bool:
    """Validate a transformed record before loading."""
    required = {"ticker", "close_price", "volume"}
    return required.issubset(record.keys()) and record["close_price"] > 0
