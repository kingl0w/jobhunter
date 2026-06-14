from datetime import date, datetime

import pandas as pd

from fetcher import _coerce_date_posted


def test_coerce_parses_iso_date_string():
    assert _coerce_date_posted("2024-01-15") == datetime(2024, 1, 15)


def test_coerce_unparseable_string_returns_none():
    assert _coerce_date_posted("not a date") is None


def test_coerce_empty_string_returns_none():
    assert _coerce_date_posted("") is None


def test_coerce_none_returns_none():
    assert _coerce_date_posted(None) is None


def test_coerce_nan_float_returns_none():
    assert _coerce_date_posted(float("nan")) is None


def test_coerce_pd_timestamp_returns_pydatetime():
    assert _coerce_date_posted(pd.Timestamp("2024-03-02")) == datetime(2024, 3, 2)


def test_coerce_datetime_passthrough():
    assert _coerce_date_posted(datetime(2024, 5, 6, 7, 8)) == datetime(2024, 5, 6, 7, 8)


def test_coerce_date_like_with_year():
    assert _coerce_date_posted(date(2024, 7, 8)) == datetime(2024, 7, 8)
