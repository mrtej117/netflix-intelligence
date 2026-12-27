
from pathlib import Path

from src.data_ingestion.load_data import load_all_data
from src.preprocessing.clean_data import (
    clean_ratings,
    clean_movies,
    clean_users,
)
from src.validation.validate_data import (
    validate_ratings,
    validate_movies,
    validate_users,
    validate_relationships,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "data" / "processed"


def run_pipeline():
    print("Starting Netflix Intelligence data pipeline...")

    # 1. Ingestion
    ratings, movies, users = load_all_data()

    print("Raw datasets loaded.")
    print("Raw shapes:", ratings.shape, movies.shape, users.shape)

    # 2. Preprocessing
    ratings = clean_ratings(ratings)
    movies = clean_movies(movies)
    users = clean_users(users)

    print("Data cleaning completed.")

    # 3. Validation
    validate_ratings(ratings)
    validate_movies(movies)
    validate_users(users)

    validate_relationships(ratings, movies, users)

    print("All validation checks passed.")

    # 4. Save processed data
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    ratings.to_parquet(
        OUTPUT_DIR / "ratings.parquet",
        index=False,
    )

    movies.to_parquet(
        OUTPUT_DIR / "movies.parquet",
        index=False,
    )

    users.to_parquet(
        OUTPUT_DIR / "users.parquet",
        index=False,
    )

    print("Processed datasets saved successfully.")

    print("Final shapes:", ratings.shape, movies.shape, users.shape)
    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()
