import pandas as pd


def validate_currency_codes(df: pd.DataFrame) -> pd.DataFrame:
    """Validate ISO 4217 currency codes in price feed."""
    valid_codes = {"USD", "EUR", "GBP", "JPY", "CHF"}
    mask = df["currency"].isin(valid_codes)
    invalid = df[~mask]
    if len(invalid) > 0:
        raise ValueError(f"Invalid currency codes: {invalid['currency'].unique()}")
    return df[mask]
