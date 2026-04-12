"""Risk metrics for portfolio analysis."""

import math


def calculate_volatility(returns: list[float]) -> float:
    """Calculate annualized volatility from daily returns."""
    if len(returns) < 2:
        return 0.0
    mean = sum(returns) / len(returns)
    variance = sum((r - mean) ** 2 for r in returns) / (len(returns) - 1)
    daily_vol = math.sqrt(variance)
    return daily_vol * math.sqrt(252)
