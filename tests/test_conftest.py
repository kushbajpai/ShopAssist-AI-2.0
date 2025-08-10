"""Test configuration for ShopAssist AI."""

from pathlib import Path

import pytest

# Test data directory
TEST_DATA_DIR = Path(__file__).parent / "data"


@pytest.fixture
def test_data_file():
    """Provide path to test data file."""
    return TEST_DATA_DIR / "test_laptops.csv"


@pytest.fixture
def sample_user_requirements():
    """Provide sample user requirements."""
    return {
        "gpu intensity": "high",
        "display quality": "medium",
        "portability": "medium",
        "multitasking": "high",
        "processing speed": "high",
        "budget": 100000,
    }
