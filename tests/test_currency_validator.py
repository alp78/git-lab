import pytest
import pandas as pd

from src.currency_validator import validate_currency_codes


def test_valid_currencies():
    df = pd.DataFrame({"currency": ["USD", "EUR"], "price": [100.0, 95.5]})
    result = validate_currency_codes(df)
    assert len(result) == 2


def test_invalid_currency_raises():
    df = pd.DataFrame({"currency": ["XYZ"], "price": [50.0]})
    with pytest.raises(ValueError):
        validate_currency_codes(df)
