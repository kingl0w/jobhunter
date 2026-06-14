# JOBH-002 — fetcher parse ISO date strings

## Intent

`_coerce_date_posted(raw) -> datetime | None` in `backend/fetcher.py` normalizes
the heterogeneous `date_posted` values jobspy returns. It currently handles
`None`, `NaN` floats, `pd.Timestamp`, `datetime`, and date-like objects with a
`.year` attribute; anything else (including ISO date strings) falls through to
`return None`. Add a branch that parses ISO date strings (e.g. `"2024-01-15"`)
into a `datetime`. Every existing branch must keep returning exactly what it
returns today; unparseable strings return `None`.

## Context

`_coerce_date_posted` (`backend/fetcher.py:37`) is a pure helper called by
`_row_to_dict`. Current branch order:

1. `raw is None` or `isinstance(raw, float) and pd.isna(raw)` → `None`
2. `isinstance(raw, pd.Timestamp)` → `raw.to_pydatetime()`
3. `isinstance(raw, datetime)` → `raw`
4. `hasattr(raw, "year")` (date-like) → `datetime(raw.year, raw.month, raw.day)`
5. fallback → `None`

Strings match none of branches 1–4, so today they hit the fallback and return
`None`. The new branch slots in **before** the fallback: when `raw` is a `str`,
attempt `datetime.fromisoformat(raw)` (Python 3.12; parses `"2024-01-15"` to
`datetime(2024, 1, 15, 0, 0)`) inside a `try` and return `None` on `ValueError`.
Because the new branch only fires for `str`, no existing branch's behavior
changes — strings move from "always None" to "parsed when ISO, else None".

**HARD SCOPE FENCE:** this ticket is the pure helper ONLY. Do **not** touch
`scrape_jobs`, `_site_kwargs`, `_scrape_one`, `fetch_jobs`, `run_full_sync`,
`test_sources`, any network/threadpool code, or anything that imports or calls
jobspy. No DB, no network, no fixtures in the new tests — pure function calls
with literal expected values.

The new test file mirrors `backend/tests/conftest.py` import conventions
(`conftest.py` inserts `backend/` on `sys.path`, so `from fetcher import
_coerce_date_posted` resolves), uses `import pandas as pd` and
`from datetime import date, datetime`, and is structured as module-level test
functions like `backend/tests/test_digest.py`. The tests are pure and need no
`client` fixture.

## Acceptance criteria

Commands run from the repo root; the suite runs under the backend venv
(`cd backend && source venv/bin/activate && python -m pytest`). The new file is
`backend/tests/test_fetcher.py`.

- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_parses_iso_date_string -q` passes — `_coerce_date_posted("2024-01-15") == datetime(2024, 1, 15)`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_unparseable_string_returns_none -q` passes — `_coerce_date_posted("not a date") is None`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_empty_string_returns_none -q` passes — `_coerce_date_posted("") is None`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_none_returns_none -q` passes — `_coerce_date_posted(None) is None`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_nan_float_returns_none -q` passes — `_coerce_date_posted(float("nan")) is None`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_pd_timestamp_returns_pydatetime -q` passes — `_coerce_date_posted(pd.Timestamp("2024-03-02")) == datetime(2024, 3, 2)`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_datetime_passthrough -q` passes — `_coerce_date_posted(datetime(2024, 5, 6, 7, 8)) == datetime(2024, 5, 6, 7, 8)`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_fetcher.py::test_coerce_date_like_with_year -q` passes — `_coerce_date_posted(date(2024, 7, 8)) == datetime(2024, 7, 8)`.

## Touches

- `backend/fetcher.py` — `_coerce_date_posted` only; add the `str` → ISO-parse branch before the fallback.
- `backend/tests/test_fetcher.py` — new file with the eight pure tests above.

## Depends on

- (none)
