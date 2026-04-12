"""Market hours utility for scheduling data pulls."""

from datetime import time, datetime
from zoneinfo import ZoneInfo

EXCHANGES = {
    "NYSE": {"tz": "America/New_York", "open": time(9, 30), "close": time(16, 0)},
    "LSE": {"tz": "Europe/London", "open": time(8, 0), "close": time(16, 30)},
    "TSE": {"tz": "Asia/Tokyo", "open": time(9, 0), "close": time(15, 0)},
}


def is_market_open(exchange: str) -> bool:
    """Check if a given exchange is currently in trading hours."""
    config = EXCHANGES[exchange]
    tz = ZoneInfo(config["tz"])
    now = datetime.now(tz).time()
    return config["open"] <= now <= config["close"]
