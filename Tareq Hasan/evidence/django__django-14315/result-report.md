# django__django-14315 — dbshell ignores os.environ when backend env is empty (result-report)

- **Task:** `tests/backends/base/test_client.py::SimpleDatabaseClientTests::test_runshell_env_inherits_os_environ` (new) — `runshell()` must always inherit `os.environ`.
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14315` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

`BaseDatabaseClient.runshell()` merged the inherited environment only when the backend returned a non-empty dict: `if env: env = {**os.environ, **env}`. The PostgreSQL client returns `{}` when no password/service/SSL options are set, so `psql` was launched with `env={}` — a completely empty environment instead of inheriting `os.environ` (e.g. `PGSERVICE`, `PATH`, locale). The SQLite client additionally returned `None` as its env, which the truthiness check silently swallowed for the same reason.

## Fix (2 source files)

1. `django/db/backends/base/client.py` (−1/+1): merge unconditionally —
   ```python
   env = {**os.environ, **env}
   ```
2. `django/db/backends/sqlite3/client.py` (+1/−1): return `{}` instead of `None` so the mapping merge (`{**env}`) never receives `None` (this also restores `dbshell.tests.DbshellCommandTestCase.test_command_missing`, which mocks `subprocess.run` and previously crashed on `TypeError: 'NoneType' object is not a mapping`).

## Regression test

New `test_runshell_env_inherits_os_environ` with a `DummyClient` whose `settings_to_cmd_args_env` returns `([], {})`: patches `subprocess.run` and `os.environ`, asserts the passed `env` contains the inherited variable `DJANGO_RUNSHELL_TEST=1`.

## Verification (all via `docker exec qwen-django__django-14315` + `conda run -n testbed`)

- `backends dbshell`: 277 tests OK (skipped=89), combined; `backends` 252 OK serial, `dbshell` 25 OK serial.
- Test updates: `dbshell/test_sqlite.py` expectations `None` → `{}` (contract change).
- `inspectdb.test_custom_fields` fails identically at the base commit with the change stashed on the host → pre-existing, unrelated.
- Final `git diff --stat`: 4 files, 26 insertions, 5 deletions.

## Evidence

- `changes.zip` — 13,438,363 B / 6,447 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 3,379 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14315/result.png`.

## Teardown

Container `qwen-django__django-14315` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14315:latest` deleted (both confirmed absent). No commits; no upstream lookup.