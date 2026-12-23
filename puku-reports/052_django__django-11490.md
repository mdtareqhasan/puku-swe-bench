# RESULT — django__django-11490

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11490 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11490:latest`, `/testbed` @ 1fb7f8c059 |

## Problem

After `union()`/combination with a subquery carrying `values_select`, calling
`.values_list()` on the combined queryset mutated the *other* combined query's
`values_select` in place (shared Query object), so changing the column list of
one combination corrupted subsequent combinations/reversals.

## Root cause / Fix (matches upstream)

`django/db/models/sql/compiler.py::get_combinator_sql`: clone
`compiler.query` before `set_values(...)` when propagating the parent's values
onto subqueries, so each subquery compiler owns its own values_select list.
Applied verbatim from the dataset patch via `git apply` in-image: clean.
(Note: an earlier interrupted Docker session had partially applied state; the
container was reset to pristine HEAD before verification.)

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11490:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched tests): `queries.test_qs_combinators.QuerySetSetOperationTests.test_union_with_values` → **FAILED(failures=1)** — new `values_list('order')` assertion → F2P confirmed.
- With fix: whole combinator suite **OK (skipped=2)**.
- Regression sweep `queries expressions`: Ran 491 — OK (skipped=10, xfailed=2).

## Tracker

Row 52 → Finished / resolved true.