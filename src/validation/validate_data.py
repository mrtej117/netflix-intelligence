
import pandas as pd


def validate_ratings(ratings: pd.DataFrame) -> None:
    required = {
        "user_id",
        "movie_id",
        "rating",
        "timestamp",
    }

    assert required.issubset(ratings.columns)
    assert ratings["user_id"].notna().all()
    assert ratings["movie_id"].notna().all()
    assert ratings["rating"].between(1, 5).all()
    assert ratings["timestamp"].notna().all()


def validate_movies(movies: pd.DataFrame) -> None:
    required = {"movie_id", "title", "genres"}

    assert required.issubset(movies.columns)
    assert movies["movie_id"].is_unique
    assert movies["title"].notna().all()


def validate_users(users: pd.DataFrame) -> None:
    required = {"user_id", "gender", "age", "occupation"}

    assert required.issubset(users.columns)
    assert users["user_id"].is_unique
    assert users["age"].between(1, 100).all()


def validate_relationships(
    ratings: pd.DataFrame,
    movies: pd.DataFrame,
    users: pd.DataFrame,
) -> None:
    assert ratings["user_id"].isin(users["user_id"]).all()
    assert ratings["movie_id"].isin(movies["movie_id"]).all()
