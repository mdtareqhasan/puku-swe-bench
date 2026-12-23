# django__django-14155 — ResolverMatch repr shows functools.partial objects (result-report)

- **Task:** `tests/urlpatterns_reverse/tests.py::ResolverMatchTests::test_repr_partial` (new) — `repr(ResolverMatch)` must show the unwrapped view for `functools.partial`-wrapped views.
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14155` (conda `testbed`, Python 3.12.4). **lookup_upstream_fix:** no.
- **Base commit:** `2f13c476abe4ba787b6cb71131818341911f43cc`.

## Root cause

`ResolverMatch.__init__` stored the view exactly as routed, so for `functools.partial(view)` the `func_name`/`func` repr surfaced the `functools.partial` wrapper (`functools.partial(<function view>, …)`) instead of the callable name, e.g. in debug views and error pages.

## Fix (`django/urls/resolvers.py`, +4)

`ResolverMatch.__init__` now unwraps partial objects before deriving `func_name`/`url_name`:

```python
while isinstance(func, functools.partial):
    func = func.func
```

The original callable remains reachable for URL reversing via the stored `func` argument; only the introspected name and the repr change.

## Regression test

`ResolverMatchTests.test_repr_partial` routes `partial(reverse_view)` (decorated with `register_reverse`), asserts `match.func_name == 'reverse_view'` and `repr(match) == "ResolverMatch(func=reverse_view, args=(), kwargs={'pk': 1}, url_name='reverse_view', app_names=[], namespaces=[], route='reverse/<int:pk>/')"`, and confirms `reverse('reverse_view', args=[1])` still returns `/reverse/1/`.

## Verification (all via `docker exec qwen-django__django-14155` + `conda run -n testbed`)

- Pre-fix baseline: the repr contained `functools.partial` and the test failed (confirmed before the patch).
- New test: `ok`.
- `urlpatterns_reverse`: 103 tests OK (parallel), serial 12.523 s OK.
- `reverse_tests`: not runnable in this image (`_FailedTest` import error occurs identically at the base commit — pre-existing).
- `test_client`: 2 errors (`ModuleNotFoundError: No module named 'tests'` in the middleware-urlconf test) — confirmed pre-existing: the identical failure reproduces at the base commit with the fix stashed on the host.
- Final `git diff --stat`: 2 files, 19 insertions.

## Evidence

- `changes.zip` — 13,402,357 B / 6,437 entries (verified, hash match).
- `changes.diff` — 2,439 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14155/result.png`.

## Teardown

Container `qwen-django__django-14155` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14155:latest` deleted (both confirmed absent). No commits; no upstream lookup.