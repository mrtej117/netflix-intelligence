from src.data_ingestion.load_data import load_all_data


def test_dataset_loading():
    ratings, movies, users = load_all_data()

    assert len(ratings) == 1000209
    assert len(movies) == 3883
    assert len(users) == 6040