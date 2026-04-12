from src.pipeline import fetch_prices, transform


def test_transform():
    raw = fetch_prices("ABI.BR")
    result = transform(raw)
    assert result["ticker"] == "ABI.BR"
    assert isinstance(result["close_price"], float)
