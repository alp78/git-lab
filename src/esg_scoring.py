"""ESG scoring module for stock index analysis."""


def calculate_esg_score(
    environmental: float, social: float, governance: float
) -> float:
    """Calculate weighted ESG composite score."""
    weights = {"E": 0.35, "S": 0.30, "G": 0.35}
    return (
        environmental * weights["E"] + social * weights["S"] + governance * weights["G"]
    )
