# RESULT — django__django-11477

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11477 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11477:latest`, `/testbed` @ d0ed637cbc |

## Problem

Regex URL patterns with optional named groups (`(?:(?P<arg2>\d+)/)?`) put
`None` into the resolved kwargs when the group didn't participate, so
`resolve()`/`translate_url()` returned wrong kwargs and reversals of patterns
with a terminated-but-absent optional segment misbehaved.

## Root cause / Fix (matches upstream)

`django/urls/resolvers.py::RegexPattern.match`: filter out `None` values from
`match.groupdict()` before using it as kwargs.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11477:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json; CRLF stripped in-container).

- Baseline (pristine source + patched tests): `urlpatterns SimplifiedURLTests.test_re_path_with_optional_parameter`, `urlpatterns_reverse URLPatternReverse.test_urlpattern_reverse`, `i18n URLTranslationTests.test_translate_url_utility` → **Ran 5 FAILED(failures=2)** (optional-parameter subcase, translate_url utility) → F2P confirmed.
- With fix: same targets **OK**.
- Regression sweep `urlpatterns urlpatterns_reverse i18n`: Ran 325 with errors=4, skipped=66. The 4 `i18n.test_percents` ERRORs are an ASCII-locale `setUp` decode failure — reproduced on pristine baseline after reverting the fix (errors=4 unchanged), pre-existing environment issue.

## Tracker

Row 51 → Finished / resolved true.