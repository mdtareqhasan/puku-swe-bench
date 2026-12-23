# RESULT — django__django-11265

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11265 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11265:latest`, digest sha256:70a39003…, `/testbed` @ ad2b3670a7 |

## Problem

`.exclude()` over a `FilteredRelation` annotation returned wrong results
(crashed with unsupported-join errors): `split_exclude` built its inner query
without copying `_filtered_relations`, and `trim_start` could trim away the
INNER JOIN that carried the filtered relation's condition.

## Root cause / Fix (matches upstream)

`django/db/models/sql/query.py`:
- `split_exclude`: propagate `self._filtered_relations` into the generated
  inner `Query`.
- `trim_start`: never trim the first join when it comes from a filtered
  relation (`first_join.filtered_relation`).
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11265:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `filtered_relation.tests.FilteredRelationTests.test_with_exclude` **ERROR**
  (module Ran 31 — errors=1) → confirmed.
- With fix:
  - `filtered_relation`: **Ran 32 — OK (skipped=1)** (covers F2P + all 30 P2P).
  - Regression `queries expressions`: Ran 491 — OK (skipped=10, xfailed=2).
- Cleanup: patches reverted, pristine egg reinstalled, container `t043` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 43 → Finished / resolved true.