from src.market_hours import EXCHANGES


def test_exchanges_have_required_keys():
    for name, config in EXCHANGES.items():
        assert "tz" in config
        assert "open" in config
        assert "close" in config
