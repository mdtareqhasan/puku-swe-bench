# RESULT — django__django-11276

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11276 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11276:latest`, digest sha256:727317e7…, `/testbed` @ d27722e03e |

## Problem

Django's hand-rolled HTML escaping used `&#39;` for apostrophes while the
stdlib `html.escape` uses `&#x27;`. Upstream aligned Django with the stdlib:
escape() now delegates to `html.escape`, and urlize's internal unescape helper
was replaced by `html.unescape`. The eval test patch rewrites ~every expected
string across many suites (`&#39;` → `&#x27;`) — hence the very large F2P list
(6 groups incl. template filter tests, auth forms, admin docs) and P2P=548.

## Root cause / Fix (matches upstream)

`django/utils/html.py`:
- `escape()` → `mark_safe(html.escape(str(text)))`; removed `_html_escapes`
  table.
- Removed local `unescape` helper in `urlize`; use `html.unescape` at its three
  call sites.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11276:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `utils_tests.test_html`
  **Ran 16 — FAILED (failures=5, errors=1)** — the 5 failures are all
  `test_escape` subTests expecting `&#x27;`; plus the known pre-existing
  `test_strip_tags_files` environment error (root user).
- With fix:
  - `utils_tests.test_html`: Ran 16 — only the pre-existing strip_tags env
    error remains; all escape assertions pass.
  - Regression sweep covering major F2P/P2P modules `template_tests.filter_tests
    auth_tests.test_forms`: Ran 508 — OK.
- Cleanup: fix reverted (test files left modified until container teardown),
  pristine egg reinstalled, container `t044` removed, image untagged/deleted,
  prune run, scratch files deleted.

## Tracker

Row 44 → Finished / resolved true.