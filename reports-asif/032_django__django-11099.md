# RESULT — django__django-11099

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11099 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11099:latest`, digest sha256:cca30293…, `/testbed` @ 04df050ee9 |

## Problem

Username validators accepted usernames with a trailing newline because their
regex ended with `$`, which matches before a final `\n` in Python.
`'trailingnewline\n'` was wrongly considered a valid username.

## Root cause / Fix (matches upstream)

`django/contrib/auth/validators.py`: end-of-string anchor `$` → `\Z` in both
`ASCIIUsernameValidator` and `UnicodeUsernameValidator` regexes
(`r'^[\w.@+-]+\Z'`). `\Z` matches only at the absolute end of the string.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11099:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `auth_tests.test_validators`
  **Ran 22 — FAILED (failures=2)** — subTests `invalid='trailingnewline\n'` in
  `test_ascii_validator` and `test_unicode_validator` → F2P confirmed.
- With fix:
  - `auth_tests.test_validators`: **Ran 22 — OK** (covers both F2P and the
    `test_help_text` F2P plus 19 P2P in this module).
  - Regression `auth_tests` package: Ran 494 — OK.
- Cleanup: patches reverted, pristine egg reinstalled, container `t032` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 32 → Finished / resolved true.