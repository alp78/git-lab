"""Demo data pipeline module."""


def transform(data: list[dict]) -> list[dict]:
    """Apply transformations to raw data records."""
    return [
        {**record, "processed": True, "version": "1.0.0"}
        for record in data
        if record.get("valid", False)
    ]


def validate(record: dict) -> bool:
    """Validate a single data record."""
    required = ["id", "timestamp", "value"]
    return all(k in record for k in required)
