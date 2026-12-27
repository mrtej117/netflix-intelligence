import pandas as pd
import pytest

from src.validation.validate_data import validate_ratings


def test_valid_ratings():
    data = pd.DataFrame({
        "user_id": [1],
        "movie_id": [10],
        "rating": [5.0],
        "timestamp": [pd.Timestamp(
            "2000-01-01", tz="UTC"
        )],
    })

    validate_ratings(data)


def test_invalid_rating():
    data = pd.DataFrame({
        "user_id": [1],
        "movie_id": [10],
        "rating": [8.0],
        "timestamp": [pd.Timestamp(
            "2000-01-01", tz="UTC"
        )],
    })

    with pytest.raises(AssertionError):
        validate_ratings(data)