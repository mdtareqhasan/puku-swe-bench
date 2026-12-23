# RESULT — django__django-11206

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11206 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11206:latest`, digest sha256:1478ff09…, `/testbed` @ 119d1c4c3a |

## Problem

`django.utils.numberformat.format()` on tiny Decimals produced bogus output:
a Decimal smaller than every visible decimal place (e.g. 1.234e-300 with
decimal_pos=3) was formatted as `'1.234e-300'` instead of being treated as
zero (`'0.000'`).

## Root cause / Fix (matches upstream)

`django/utils/numberformat.py::format`: before the scientific-notation path,
when `decimal_pos is not None`, clamp any Decimal whose absolute value is
below `0.1^decimal_pos` cutoff to `Decimal('0')`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11206:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P subTest inside
  `utils_tests.test_numberformat.TestNumberFormat.test_decimal_numbers`
  **FAIL** (module Ran 6 — failures=1) → confirmed.
- With fix:
  - `utils_tests.test_numberformat`: **Ran 6 — OK** (covers both F2P tests and
    all 4 P2P entries in the module).
  - Regression sweep `utils_tests.test_dateparse`: combined run Ran 18 — OK.
- Cleanup: patches reverted, pristine egg reinstalled, container `t040` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 40 → Finished / resolved true.