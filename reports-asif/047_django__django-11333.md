# RESULT — django__django-11333

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11333 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11333:latest`, digest sha256:ac29b993…, `/testbed` @ 11e1927cf5 |

## Problem

The URL resolver cache was keyed on the *pre-resolution* argument of
`get_resolver`: calling `get_resolver()` with no argument cached under key
`None`, so it returned a different object than `get_resolver(settings.ROOT_URLCONF)`
even though they resolve the same URLconf. F2P test asserts they must be the
same cached instance.

## Root cause / Fix (matches upstream)

- `django/urls/resolvers.py`: moved `@functools.lru_cache` off public
  `get_resolver(urlconf=None)` onto a new private `_get_cached_resolver`;
  `get_resolver` resolves `urlconf = settings.ROOT_URLCONF` first and delegates,
  so the cache is keyed by the actual URLconf string.
- `django/urls/base.py::clear_url_caches`: clears `_get_cached_resolver` instead.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11333:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `urlpatterns.test_resolvers`
  **Ran 3 — FAILED (failures=1)** — exactly the F2P
  `ResolverCacheTests.test_resolver_cache_default__root_urlconf` → confirmed.
- With fix:
  - `urlpatterns`: **Ran 27 — OK** (covers F2P + both P2P entries).
  - Regression `resolve_url urlpatterns_reverse`: Ran 106 — OK.
  - Sweep note: labels `urlreverse`, `decorator_patterns`, `redirect_checks`
    don't exist in this tree (loader errors); valid equivalents used above.
- Cleanup: patches reverted, pristine egg reinstalled, container `t047` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 47 → Finished / resolved true.