# RESULT — django__django-11163

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11163 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11163:latest`, digest sha256:22424bbf…, `/testbed` @ e5812cc2a6 |

## Problem

`model_to_dict(instance, fields=[])` returned **all** fields instead of none:
the truthiness check `if fields and f.name not in fields` treated an empty
list as "no field restriction".

## Root cause / Fix (matches upstream)

`django/forms/models.py::model_to_dict`:
`if fields and f.name not in fields` → `if fields is not None and f.name not in fields`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11163:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `model_forms.tests.ModelOneToOneFieldTests.test_modelform_subclassed_model`
  **FAIL** (module Ran 5 — failures=1) → confirmed.
- With fix:
  - `model_forms` package: **Ran 164 — OK** (covers F2P + all 141 P2P entries).
- Cleanup: patches reverted, pristine egg reinstalled, container `t038` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 38 → Finished / resolved true.