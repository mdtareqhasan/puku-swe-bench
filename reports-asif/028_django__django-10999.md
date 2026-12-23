# RESULT — django__django-10999

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-10999 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-10999:latest`, digest sha256:22a35ae…, `/testbed` @ 48fd17329a |

## Problem

`parse_duration` mishandled negative durations with hours/minutes components:
the regex allowed a leading `-` on the hours group only, so `-15:30` parsed as
`timedelta(minutes=-15, seconds=+30)` instead of negating all components, and
mixed forms like `-00:01:01` or `-01:-01` were mis-parsed or accepted when they
should be rejected. Request (upstream PR #10999): make a single leading sign
negate days, hours, minutes and seconds together, and reject intra-string minus
signs such as `-01:-01`.

## Root cause / Fix (matches upstream PR #10999)

`django/utils/dateparse.py` — `standard_duration_re`: replaced per-group
optional minus signs (`(?P<hours>-?\d+)` etc.) with one shared capture group
`(?P<sign>-?)` placed before the time component groups, leaving the numeric
groups unsigned. The existing consumer applies the sign uniformly.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-10999:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Eval test patch (`tests/utils_tests/test_dateparse.py::DurationParseTests.test_negative`)
  extended to 8 subTest cases; applied in-image: clean.
- Baseline (pristine source + patched test): `utils_tests.test_dateparse`
  **Ran 12 — FAILED (failures=5)** — subTests `'-15:30'`, `'-1:15:30'`,
  `'-00:01:01'`, `'-01:01'`, `'-01:-01'` all fail → F2P confirmed.
- With fix:
  - `utils_tests.test_dateparse`: **Ran 12 — OK** (covers both F2P tests:
    `test_negative`, `test_parse_postgresql_format`, plus all 10 P2P entries in
    DateParseTests/DurationParseTests).
  - Regression `utils_tests` package: Ran 550 — errors=1, skipped=23; the lone
    error `utils_tests.test_html.TestUtilsHtml.test_strip_tags_files
    (strip_tags1.html)` reproduced **identically on the pristine baseline**
    (git stash, Ran 16 — FAILED (errors=1)) → pre-existing environment noise,
    unrelated to the fix.
- Cleanup: patches reverted, pristine egg reinstalled, container `t028`
  removed, image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 28 → Finished / resolved true.