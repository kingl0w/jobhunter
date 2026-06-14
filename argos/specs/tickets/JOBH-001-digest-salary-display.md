# JOBH-001 — digest salary display

## Intent

`_render_digest(user, items) -> (text, html)` in `backend/digest.py` currently
renders each matched job as a score + title + company + URL, and never shows
salary. When a job has `min_salary` and/or `max_salary` set, show the salary in
**both** the text and HTML renderings. When neither is set, render exactly as
today — no empty brackets, no literal `None`. NOTE: the salary range uses an en-dash U+2013 (`–`), not a hyphen or em-dash. Source and tests must use the byte-identical character; define it once and reference it rather than re-typing, so the `in` assertions cannot fail on an invisible character mismatch.

## Context

`_render_digest` (`backend/digest.py:52`) builds the text body line-by-line and
the HTML body as a `<table>` of rows. Jobs carry `min_salary` / `max_salary`
(populated by `fetcher._row_to_dict`; either may be `None`). This ticket adds a
single salary fragment, formatted identically in both renderings, and asserted
exactly so the format is locked.

**Format (locked — assert verbatim):** integers are rendered with thousands
separators (`f"${n:,}"`) and the range uses an en-dash `–` (U+2013):

| min_salary | max_salary | salary fragment        |
|------------|------------|------------------------|
| 120000     | 150000     | `($120,000–$150,000)`  |
| 120000     | `None`     | `($120,000+)`          |
| `None`     | 150000     | `(up to $150,000)`     |
| `None`     | `None`     | _(omitted entirely)_   |

- **Text:** when the fragment is non-empty, append it to the title/company line
  separated by two spaces, e.g.
  `  [ 88.0]  Engineer — Acme  ($120,000–$150,000)`.
- **HTML:** when the fragment is non-empty, render it after the company in the
  same `<span style="color:#666;font-size:13px">…</span>` style, so the HTML
  body contains the exact substring `($120,000–$150,000)`.
- **Neither set:** the line/row is byte-for-byte what it is today; the strings
  `None`, `()`, `($` and the en-dash MUST be absent from any salary position.

**Testing note (read `backend/tests/test_digest.py` first):** the existing
tests in that file are DB-backed — they seed ORM rows via `_seed` and go through
`SessionLocal` and `_user_top_jobs`. The new tests for this ticket instead
exercise the **pure** renderer `_render_digest` directly, which intentionally
does NOT need a database. Construct lightweight stand-in objects — a simple
object with `.username` for the user, and objects with `.title`, `.company`,
`.job_url`, `.min_salary`, `.max_salary` for jobs (e.g. `types.SimpleNamespace`)
— and call `_render_digest(user, [(job, score), ...])` directly, asserting on
the returned `(text, html)` strings. Do **not** route the new tests through
`_user_top_jobs` or `SessionLocal`: that deviation from the file's existing DB
style is intentional and correct because the renderer is pure. Keep all existing
tests in the file untouched and passing. The import path
(`from digest import _render_digest`) and module-level test style are otherwise
mirrored from `backend/tests/test_digest.py`.

## Acceptance criteria

Commands run from the repo root; the suite runs under the backend venv
(`cd backend && source venv/bin/activate && python -m pytest`). Each new test
lives in `backend/tests/test_digest.py`.

- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py::test_render_digest_text_shows_full_salary_range -q` passes — `_render_digest(user, [(job, 88.0)])` with `job.min_salary=120000, job.max_salary=150000` returns `(text, html)` where `"($120,000–$150,000)" in text`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py::test_render_digest_html_shows_full_salary_range -q` passes — same inputs as above, and `"($120,000–$150,000)" in html`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py::test_render_digest_min_salary_only -q` passes — `job.min_salary=120000, job.max_salary=None` yields `"($120,000+)" in text` and `"($120,000+)" in html`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py::test_render_digest_max_salary_only -q` passes — `job.min_salary=None, job.max_salary=150000` yields `"(up to $150,000)" in text` and `"(up to $150,000)" in html`.
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py::test_render_digest_no_salary_unchanged -q` passes — `job.min_salary=None, job.max_salary=None` yields a `(text, html)` where `"None" not in text and "None" not in html`, `"()" not in text and "()" not in html`, and `"($" not in text and "($" not in html` (no empty brackets, no `None`, no orphan salary marker).
- [ ] `cd backend && source venv/bin/activate && python -m pytest tests/test_digest.py -q` passes — the five existing digest tests are unaffected (no regressions).

## Touches

- `backend/digest.py` — `_render_digest` only; add salary formatting to the text line and HTML row.
- `backend/tests/test_digest.py` — add the five pure stub-object tests above.

## Depends on

- (none)
