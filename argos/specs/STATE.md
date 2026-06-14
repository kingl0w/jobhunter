# jobhunter — State

**Last updated:** 2026-06-14
**Updated by:** _verifier (automated) or human (on hotfix)_

This file is the project's short-term memory. Every subagent reads it first. Only the verifier writes it during the loop; humans write it on out-of-loop edits.

## Current focus

_One sentence. What is the single most important thing in flight right now? If you can't fit it in one sentence, you're focused on too many things._

## Queue

Tickets ready to be worked, in rough priority order. The planner picks the top one on `/next` unless told otherwise.

- JOBH-001 — digest salary display

## In progress

Tickets currently being executed by the loop or paused mid-cycle. At most one per operator.

- [ ] _none_

## Done this cycle

Tickets completed since the last cycle close. Cleared when you close a cycle (weekly, by default). Append-only within a cycle.

- _none yet_


<!-- argos:entry id=2026-06-14T16:20:26Z-JOBH-001-done ticket=JOBH-001 author=verifier session=argos-JOBH-001 -->
- JOBH-001 — digest salary display: `_render_digest` now shows a salary fragment in both text and HTML when `min_salary`/`max_salary` are set (`($120,000–$150,000)`, `($120,000+)`, `(up to $150,000)`), omitting it entirely when neither is set. En-dash U+2013 defined once as `digest.SALARY_ENDASH` and referenced by source and tests. Five new pure-renderer tests added to `tests/test_digest.py`; full digest file (10 tests) and full backend suite pass.
<!-- /argos:entry -->

## Open decisions

Product or architecture calls that are pending and block one or more queued tickets. Each becomes an ADR once decided.

- _none_

## Known drift

Places the code and `argos/specs/ARCHITECTURE.md` disagree. Each entry should name the file or module, one sentence on the mismatch, and a disposition (fix code, update docs, file ADR).

- _none_
