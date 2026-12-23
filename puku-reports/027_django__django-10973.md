# RESULT — django__django-10973

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-10973 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-10973:latest`, digest sha256:ed086ee…, `/testbed` @ add477eac8 (image HEAD; dataset base commit ddb2936852) |

## Problem

`psql dbshell` passed the password via a temporary `.pgpass` file built with a
hand-rolled escaping helper (`_escape_pgpass`). Escaping was incomplete and the
temp-file dance could raise `UnicodeEncodeError` under restrictive locales.
Request: drop the temp pgpass logic entirely and hand the password to `psql`
via the `PGPASSWORD` environment variable using `subprocess.run`.

## Root cause / Fix (matches upstream PR #10973)

`django/db/backends/postgresql/client.py`:
- Removed `_escape_pgpass` and all `NamedTemporaryFile` / `PGPASSFILE` logic.
- Copy `os.environ`, set `subprocess_env['PGPASSWORD'] = str(passwd)` when a
  password is present, and invoke `subprocess.run(args, check=True, env=subprocess_env)`
  instead of `subprocess.check_call(args)`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-10973:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json; CRLF stripped on copied files).

- Eval test patch (`tests/dbshell/test_postgresql.py`) rewritten to mock
  `subprocess.run` and assert on `PGPASSWORD`; applied in-image: clean.
  `test_escape_characters` deleted by the patch (no longer relevant behavior).
- Baseline (pristine source + patched test): `dbshell.test_postgresql`
  **Ran 5 — FAILED (errors=5)** — every F2P test errors at
  `client.py:61` `subprocess.check_call` → real `psql` invoked →
  `FileNotFoundError: 'psql'` (old code has no `subprocess.run` seam to mock).
  The old code also asserted on escaped pgpass strings that the new test
  replaces with plain `PGPASSWORD` values.
- With fix:
  - `dbshell.test_postgresql`: **Ran 5 — OK** (all 5 F2P: test_accent,
    test_basic, test_column, test_nopass, test_sigint_handler).
  - Regression `dbshell` package: Ran 12 — OK (skipped=2) — includes the 5
    F2P tests plus mysql/sqlite3 client tests.
  - Wider sweep `introspection dbshell`: Ran 31 — OK (skipped=3).
- Cleanup: fix reverted (`git checkout --`), pristine egg reinstalled, container
  `t027` removed, image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 27 → Finished / resolved true.