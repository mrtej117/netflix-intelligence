import pandas as pd

from src.preprocessing.clean_data import clean_ratings


def test_rating_cleaning():
    data = pd.DataFrame({
        "user_id": [1, 1, 2],
        "movie_id": [10, 10, 20],
        "rating": [5, 5, 8],
        "timestamp": [978300760, 978300760, 978300760],
    })

    result = clean_ratings(data)

    assert len(result) == 1
    assert result["rating"].between(1, 5).all()