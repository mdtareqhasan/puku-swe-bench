# RESULT — django__django-11299

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11299 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11299:latest`, digest sha256:e43ae327…, `/testbed` @ 862fa64a88 |

## Problem

`Query._add_q` dropped the `simple_col` flag when recursing into child Q-node
groups, so F-to-column references nested inside OR/AND sub-Q objects were built
as resolved expressions instead of `SimpleCol`. This broke CheckConstraint
expressions with grouped Q objects (`Q(a) | Q(b)` with F-references), e.g.
migrations generating check constraints on SQLite raised wrong-SQL errors.

## Root cause / Fix (matches upstream)

`django/db/models/sql/query.py::_add_q`: pass `simple_col` through to the
recursive `_add_q(child, ...)` call.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11299:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json). Test patch adds F2P `queries.test_query.TestQuery.test_simplecol_query`
and `migrations.test_operations.OperationTests.test_add_or_constraint`.

- Baseline (pristine source + patched test): Ran 93 — **FAILED (failures=1)** —
  exactly the F2P `test_simplecol_query` → confirmed (the constraint test is
  skipped on this sqlite config since it requires table-check-constraint support).
- With fix:
  - Same combined module run: **Ran 93 — OK**.
  - Regression `queries expressions`: Ran 490 — OK (skipped=10, xfailed=2);
    covers the bulk of the 103 P2P entries plus surrounding query machinery.
- Cleanup: patches reverted, pristine egg reinstalled, container `t046` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 46 → Finished / resolved true.