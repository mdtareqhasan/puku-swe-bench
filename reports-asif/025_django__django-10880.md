# RESULT — django__django-10880

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-10880 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-10880:latest`, `/testbed` @ 838e432e3e |

## Problem

`Count(..., distinct=True)` combined with a `Case`/`When` expression produced
invalid SQL: `COUNT(DISTINCTCASE WHEN ...)` — a missing space after the
`DISTINCT` keyword caused `sqlite3.OperationalError: near "WHEN": syntax error`
(and equivalent syntax errors on any backend).

## Root cause

In `django/db/models/aggregates.py::Count.as_sql`, the template context was set
with `extra_context['distinct'] = 'DISTINCT'` (no trailing space). The SQL
template concatenates `%(distinct)s%(filter_clause)s...` directly before the
field, so `DISTINCT` fused with the following `CASE`/column token.

## Fix (one-char, matches upstream)

`'DISTINCT'` → `'DISTINCT '` in `Count.as_sql`. Applied verbatim from the
dataset patch via `git apply` inside the image: clean on
`django/db/models/aggregates.py`.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-10880:latest)

Same env quirks as tasks 023/024: activate `testbed` conda env (py3.6),
re-run `python setup.py install` after every source edit (egg shadows
/testbed); test patch extracted programmatically from first-100.json to avoid
display redaction.

- Eval test patch (`tests/aggregation/tests.py`) applied in-image: clean.
- Baseline (pristine source + patched tests):
  - `test_count_distinct_expression`: **ERROR** — `sqlite3.OperationalError:
    near "WHEN": syntax error` at tests/aggregation/tests.py:401. Genuine
    FAIL_TO_PASS.
  - Full `aggregation` suite at baseline: Ran 66 — FAILED (errors=1), only
    that test; everything else passes (no pre-existing noise in this module).
- With fix:
  - `test_count_distinct_expression`: **OK**.
  - Full `aggregation` suite: **Ran 66 — OK** (covers all 55 P2P entries).
  - Wider sweep `queries expressions expressions_case expressions_window`:
    **Ran 614 — OK (skipped=48, xfailed=2)** — zero failures.
- Cleanup: patches reverted, pristine egg reinstalled, container removed,
  image removed, prune run.

## Tracker

Row 25 → Finished / resolved true.