
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "ml-1m"


def load_ratings(path: Path = DATA_DIR / "ratings.dat") -> pd.DataFrame:
    """Load MovieLens ratings data."""
    return pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=["user_id", "movie_id", "rating", "timestamp"],
        dtype={
            "user_id": "int32",
            "movie_id": "int32",
            "rating": "float32",
            "timestamp": "int64",
        },
    )


def load_movies(path: Path = DATA_DIR / "movies.dat") -> pd.DataFrame:
    """Load MovieLens movie metadata."""
    return pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=["movie_id", "title", "genres"],
        encoding="latin-1",
        dtype={
            "movie_id": "int32",
            "title": "string",
            "genres": "string",
        },
    )


def load_users(path: Path = DATA_DIR / "users.dat") -> pd.DataFrame:
    """Load MovieLens user metadata."""
    return pd.read_csv(
        path,
        sep="::",
        engine="python",
        names=[
            "user_id",
            "gender",
            "age",
            "occupation",
            "zip_code",
        ],
        dtype={
            "user_id": "int32",
            "gender": "string",
            "age": "int32",
            "occupation": "int32",
            "zip_code": "string",
        },
    )


def load_all_data():
    """Load all three MovieLens datasets."""
    ratings = load_ratings()
    movies = load_movies()
    users = load_users()

    return ratings, movies, users


