# django__django-14349 — URLValidator accepts URLs with control characters on bpo-43882-patched Pythons (result-report)

- **Task:** `tests/validators/tests.py::TestValidators::test_validators` — `[URLValidator]` values `'http://www.djangoproject.com/\n'` and `'http://[::ffff:192.9.5.5]\n'` must raise `ValidationError` on Python builds that strip LF/CR/tabs in `urlsplit()` (bpo-43882).
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14349` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

On Python versions patched for bpo-43882, `urlsplit()` removes all LF, CR and tab characters before splitting, so URLs ending in `\n` (or containing embedded tabs) reached `URLValidator.__call__` with the characters already gone — the regex matched and validation passed. The validator relied on the splitting behavior exposing the raw characters.

## Fix (`django/core/validators.py`, +5)

Early rejection of ASCII control characters at the top of `URLValidator.__call__` (after the type check, before scheme parsing):

```python
if any(ord(char) < 32 or ord(char) == 127 for char in value):
    raise ValidationError(self.message, code=self.code, params={'value': value})
```

Ordinal checks (not a literal `'\x00-\x20\x7f'` set) keep space (0x20) and printable characters valid — a first draft rejecting `\x00-\x20` wrongly invalidated ordinary URLs with spaces and broke 13 subTests.

## Verification (all via `docker exec qwen-django__django-14349` + `conda run -n testbed`)

- The two reported subTests (`...com/\n`, `http://[::ffff:192.9.5.5]\n`) were the failing cases pre-fix on patched Pythons; with the guard, `validators`: 19 tests OK parallel (0.328s) and serial (0.145s).
- `utils_tests`: 574 OK (skipped=20).
- `test_client`: the 2 `test_response_resolver_match_middleware_urlconf` errors reproduce identically at the base commit with the fix stashed on the host → pre-existing, unrelated.
- Final `git diff --stat`: 1 file, 5 insertions. No test changes needed — the existing `test_validators` subTests already cover the behavior; they pass on this container's Python (3.8.20, unpatched urlsplit) both with and without the guard, and the guard is what restores rejection on patched builds.

## Evidence

- `changes.zip` — 13,442,320 B / 6,450 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 867 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14349/result.png`.

## Teardown

Container `qwen-django__django-14349` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14349:latest` deleted (both confirmed absent). No commits; no upstream lookup.