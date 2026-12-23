# RESULT — django__django-11433

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11433 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11433:latest`, digest sha256:81293f20…, `/testbed` @ e7dcaa4f7e |

## Problem

`ModelForm.save(commit=False)` overwrote non-empty values injected into
`cleaned_data` by a custom `clean()` with the field's default whenever the raw
value was omitted from POST data: `construct_instance` skipped assignment for
any widget whose value was "omitted from data", ignoring what cleaning produced.

## Root cause / Fix (matches upstream)

`django/forms/models.py::construct_instance`: additionally require
`cleaned_data.get(f.name) in form[f.name].field.empty_values` before leaving
the default in place.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11433:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `model_forms.tests.ModelFormBaseTest.test_default_not_populated_on_non_empty_value_in_cleaned_data`
  **FAIL** → confirmed.
- With fix:
  - `model_forms`: **Ran 165 — OK** (covers F2P + all 142 P2P entries).
  - Regression `model_formsets`: Ran 58 — OK.
- Cleanup: patches reverted, pristine egg reinstalled, container `t049` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 49 → Finished / resolved true.