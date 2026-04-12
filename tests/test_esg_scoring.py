"""Tests for ESG scoring module."""

from src.esg_scoring import calculate_esg_score


def test_equal_scores():
    """Test that equal pillar scores produce expected composite."""
    result = calculate_esg_score(80.0, 80.0, 80.0)
    assert result == 80.0


def test_weighted_scores():
    """Test that weights are applied correctly."""
    result = calculate_esg_score(100.0, 0.0, 100.0)
    expected = 100.0 * 0.35 + 0.0 * 0.30 + 100.0 * 0.35
    assert result == expected
