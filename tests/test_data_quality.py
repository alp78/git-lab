"""Data quality checks for pipeline validation."""


def test_no_null_tickers(sample_data):
    """Verify no NULL ticker values in daily prices."""
    nulls = [r for r in sample_data if r["ticker"] is None]
    assert len(nulls) == 0, f"Found {len(nulls)} NULL tickers"


def test_positive_volume(sample_data):
    """Verify all volume values are positive."""
    invalid = [r for r in sample_data if r["volume"] <= 0]
    assert len(invalid) == 0, f"Found {len(invalid)} non-positive volumes"


def test_ohlc_ordering(sample_data):
    """Verify low <= open, close <= high for each row."""
    violations = []
    for r in sample_data:
        if r["low"] > min(r["open"], r["close"]):
            violations.append(r)
        if r["high"] < max(r["open"], r["close"]):
            violations.append(r)
    assert len(violations) == 0, f"Found {len(violations)} OHLC ordering violations"
