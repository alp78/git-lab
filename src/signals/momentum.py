"""Momentum signal — rate-of-change and RSI for daily close prices."""

import logging

logger = logging.getLogger(__name__)


def rate_of_change(prices: list[float], period: int = 14) -> float:
    """Calculate rate of change over the given period."""
    if len(prices) < period + 1:
        raise ValueError(f"Need at least {period + 1} prices, got {len(prices)}")
    return (prices[-1] - prices[-period - 1]) / prices[-period - 1] * 100


def rsi(prices: list[float], period: int = 14) -> float:
    """Calculate Relative Strength Index over the given period."""
    if len(prices) < period + 1:
        raise ValueError(f"Need at least {period + 1} prices, got {len(prices)}")
    deltas = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
    gains = [d for d in deltas[-period:] if d > 0]
    losses = [-d for d in deltas[-period:] if d < 0]
    avg_gain = sum(gains) / period if gains else 0
    avg_loss = sum(losses) / period if losses else 0
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def moving_average(prices: list[float], window: int = 20) -> float:
    """Calculate simple moving average over the given window."""
    if len(prices) < window:
        raise ValueError(f"Need at least {window} prices, got {len(prices)}")
    return sum(prices[-window:]) / window
