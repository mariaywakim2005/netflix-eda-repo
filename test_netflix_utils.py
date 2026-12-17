import pandas as pd
import pytest
from netflix_utils import fill_missing_country, count_by_type, add_year_added


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "type": ["Movie", "TV Show", "Movie"],
        "country": ["Egypt", None, "USA"],
    })


# Normal cases
def test_fill_missing_country_replaces_missing(sample_df):
    result = fill_missing_country(sample_df)
    assert result["country"].tolist() == ["Egypt", "Unknown", "USA"]


def test_count_movies(sample_df):
    assert count_by_type(sample_df)["Movie"] == 2


def test_count_tv_shows(sample_df):
    assert count_by_type(sample_df)["TV Show"] == 1


# Edge cases
def test_fill_missing_country_does_not_modify_original(sample_df):
    fill_missing_country(sample_df)
    assert sample_df["country"].isna().sum() == 1


def test_fill_missing_country_empty_dataframe():
    result = fill_missing_country(pd.DataFrame({"country": []}))
    assert result.empty


def test_count_by_type_empty_dataframe():
    assert count_by_type(pd.DataFrame({"type": []})).empty


@pytest.mark.parametrize("date, year", [
    ("September 25, 2021", 2021),
    (" January 1, 2020", 2020),
    ("March 3, 2015", 2015),
    (None, None),
])
def test_add_year_added(date, year):
    df = pd.DataFrame({"date_added": [date]})
    value = add_year_added(df)["year_added"].iloc[0]
    if year is None:
        assert pd.isna(value)
    else:
        assert value == year


# Exception cases
def test_count_by_type_missing_column_raises():
    with pytest.raises(KeyError):
        count_by_type(pd.DataFrame({"x": [1]}))


def test_add_year_added_missing_column_raises():
    with pytest.raises(KeyError):
        add_year_added(pd.DataFrame({"x": [1]}))


def test_fill_missing_country_leaves_no_missing_values(sample_df):
    result = fill_missing_country(sample_df)
    assert result["country"].isna().sum() == 0