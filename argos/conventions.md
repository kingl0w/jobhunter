# jobhunter — Target conventions

> These are jobhunter's own language, dependency, and test conventions. Argos
> injects this file verbatim into every dispatched session ahead of the
> Argos-contract rules. It is how a session learns the rules specific to this
> repo.

## Language

- Implementation is Python 3.12 (backend/venv runs 3.12.6). This is a
  conventional application backend, not a stdlib-only project: FastAPI,
  SQLAlchemy, and numpy are core dependencies and are expected to be used.

## Dependencies

- Third-party runtime dependencies are normal and allowed. Existing deps are
  declared in backend/requirements.txt (or pyproject). Prefer libraries already
  present in the venv; adding a brand-new dependency is a plan-level decision,
  so call it out explicitly in your plan rather than adding it silently.

## Tests / acceptance criteria

- The test suite is pytest, run from the backend directory inside its venv:
  `cd backend && source venv/bin/activate && python -m pytest`
- Verify every acceptance criterion by running the relevant pytest target under
  that environment and quoting the real output. Do not assert a check passed
  without having run it.

## Scope

- Work is limited to the backend (Python) for now. The frontend (Next.js) is
  NOT test-ready — do not modify, add, or write tests for any frontend code.
  Stay within backend/.
