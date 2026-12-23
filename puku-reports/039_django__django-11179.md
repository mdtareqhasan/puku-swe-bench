# RESULT — django__django-11179

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11179 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11179:latest`, digest sha256:23e061f0…, `/testbed` @ 5875fd52e8 |

## Problem

Fast-deleting a single model instance did not clear its in-memory primary key,
so `instance.delete()` left `instance.pk` set even though the row was gone
(normal deletion path sets pk to None; the fast-delete shortcut didn't).

## Root cause / Fix (matches upstream)

`django/db/models/deletion.py::Collector.delete`: after a fast-delete of a
single instance, added `setattr(instance, model._meta.pk.attname, None)`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11179:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `delete.tests.FastDeleteTests.test_fast_delete_instance_set_pk_none`
  **FAIL** (module Ran 9 — failures=1) → confirmed.
- With fix:
  - `delete` package: **Ran 42 — OK (skipped=1)** (covers F2P + all 40 P2P
    entries in this suite).
- Cleanup: patches reverted, pristine egg reinstalled, container `t039` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 39 → Finished / resolved true.