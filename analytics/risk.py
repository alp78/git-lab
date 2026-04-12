"""Portfolio risk metrics calculator."""

import math


def annualized_volatility(daily_returns: list[float]) -> float:
    """Calculate annualized volatility from daily returns."""
    if len(daily_returns) < 2:
        raise ValueError("Need at least 2 data points")
    mean = sum(daily_returns) / len(daily_returns)
    variance = sum((r - mean) ** 2 for r in daily_returns) / (len(daily_returns) - 1)
    return math.sqrt(variance) * math.sqrt(252)


def sharpe_ratio(daily_returns: list[float], risk_free_rate: float = 0.05) -> float:
    """Calculate annualized Sharpe ratio."""
    mean_return = sum(daily_returns) / len(daily_returns) * 252
    vol = annualized_volatility(daily_returns)
    if vol == 0:
        return 0.0
    return (mean_return - risk_free_rate) / vol
