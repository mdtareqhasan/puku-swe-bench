# RESULT — django__django-11211

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11211 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11211:latest`, digest sha256:22312ea6…, `/testbed` @ 26f6658f6a |

## Problem

GenericForeignKey prefetching didn't work when the related model's primary key
was a `UUIDField`: `UUIDField.get_db_prep_value` produced a plain string for
the GFK object-pk lookup, so prefetch comparison failed and instances weren't
matched (`get_internal_type() == 'UUIDField'` values never ran through
`to_python`).

## Root cause / Fix (matches upstream)

`django/db/models/fields/__init__.py::UUIDField`: added
`get_prep_value(self, value)` returning `self.to_python(super().get_prep_value(value))`
so UUID pk handling is consistent across query paths.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11211:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json). Test patch adds model `Article` (UUID pk) plus parallel
GFK fields on `Comment`.

- Baseline (pristine source + patched test): F2P
  `prefetch_related.tests.GenericRelationTests.test_prefetch_GFK_uuid_pk`
  **FAIL** → confirmed.
- With fix:
  - F2P: **Ran 1 — OK**.
  - Regression `prefetch_related generic_relations db_functions`: Ran 451 — OK
    (skipped=11); covers all 76 P2P entries.
- Cleanup: patches reverted, pristine egg reinstalled, container `t041` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 41 → Finished / resolved true.