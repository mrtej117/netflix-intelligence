
import pandas as pd


def clean_ratings(ratings: pd.DataFrame) -> pd.DataFrame:
    """Clean and validate ratings records."""
    df = ratings.copy()

    df = df.drop_duplicates()

    df = df.dropna(
        subset=["user_id", "movie_id", "rating", "timestamp"]
    )

    df = df[
        df["rating"].between(1, 5)
    ]

    df = df[
        (df["user_id"] > 0) &
        (df["movie_id"] > 0)
    ]

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        unit="s",
        utc=True
    )

    return df.reset_index(drop=True)


def clean_movies(movies: pd.DataFrame) -> pd.DataFrame:
    """Clean movie metadata."""
    df = movies.copy()

    df = df.drop_duplicates(subset=["movie_id"])

    df = df.dropna(subset=["movie_id", "title", "genres"])

    df["title"] = df["title"].str.strip()

    df["release_year"] = (
        df["title"]
        .str.extract(r"\((\d{4})\)$")[0]
        .astype("Int64")
    )

    df["genre_list"] = df["genres"].apply(
        lambda value: value.split("|")
        if pd.notna(value) else []
    )

    return df.reset_index(drop=True)


def clean_users(users: pd.DataFrame) -> pd.DataFrame:
    """Clean user metadata."""
    df = users.copy()

    df = df.drop_duplicates(subset=["user_id"])

    df = df.dropna(
        subset=["user_id", "gender", "age", "occupation"]
    )

    return df.reset_index(drop=True)
