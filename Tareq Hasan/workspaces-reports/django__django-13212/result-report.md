# Result Report — django__django-13212

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13212
- repo: django/django
- base_commit: f4e93919e4608cfc50849a1f764fd856e0917401
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 1-4 hours
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13212

## Execution details

- started_at_utc: 2026-12-22T01:55Z (approx.)
- finished_at_utc: 2026-12-22T02:25Z (approx.)
- elapsed: N/A
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

Built-in validators raised `ValidationError` without including the provided
value in the error `params`, so users could not override error messages with a
`%(value)s` placeholder (e.g. '"blah" is not a valid email.') — the docs
already document a `%(value)s` pattern for custom validators, but built-in
validators couldn't support it. `BaseValidator` (min/max length/value) already
passed `value` in params; the remaining validators did not.

## Files modified

- `django/core/validators.py` — added `params={'value': value}` to every
  `ValidationError(...)` raised by built-in validators that lacked it:
  `RegexValidator.__call__`, `URLValidator.__call__` (all 4 raise sites),
  `EmailValidator.__call__` (3 raise sites), `validate_ipv4_address`,
  `validate_ipv6_address`, `validate_ipv46_address`, and
  `ProhibitNullCharactersValidator.__call__`.

## Solution implemented

Each affected `raise ValidationError(self.message, code=self.code)` became
`raise ValidationError(self.message, code=self.code, params={'value': value})`
(the IPv4/IPv6 module functions similarly, with the message literal preserved).
This is additive: default messages contain no `%(value)s`, so rendering is
unchanged unless the user overrides the message, and `params` is now available
to `ValidationError.message % params`.

## Tests executed and results

Environment: system Python 3.15 incompatible with Django 3.2. Fresh uv venv
`.venv` (CPython 3.10) in the task workspace; installed asgiref, sqlparse,
pytz. Tests via `tests\runtests.py` with PYTHONPATH set to the workspace root.

1. After fix: `runtests.py validators validation model_fields forms_tests` →
   **Ran 1148 tests, FAILED (failures=2, errors=1, skipped=67)**.
2. Baseline at base commit (fix stashed): `runtests.py validators` →
   **Ran 19 tests, FAILED (failures=2, errors=1, skipped=5)** — the identical
   3 URLValidator subtest failures exist at the base commit. They are caused by
   newer Python 3.10.x stdlib `urlsplit` hardening (bracketed-netloc checks)
   vs. the 2020-era repo, not by this change. The fix introduces no new
   failures; all other 1145 tests pass.
3. Manual verification: `ValidationError.params` now contains `{'value': ...}`
   for RegexValidator, EmailValidator, URLValidator, validate_ipv4_address,
   validate_ipv6_address, and ProhibitNullCharactersValidator on invalid
   input.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench test patch not available; not fetched).
- pass_to_pass_status: No regressions introduced (identical failure set as base).
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13212` (single file).
- Test environment: `workspaces\django__django-13212\.venv`.
- Task prompt: `prompts\django__django-13212.txt`.
- Baseline-vs-fixed comparison: `git stash` / `git stash pop` cycle recorded
  in the session transcript.

## Notes / limitations

- No gold patch or upstream fix consulted; fix derived from the issue text.
- Official F2P tests not run (fetching them would violate task rules).
- The 3 pre-existing URLValidator failures are environmental (stdlib version
  drift), documented above; they also fail at the exact base commit.