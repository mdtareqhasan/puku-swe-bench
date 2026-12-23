# RESULT — django__django-11239

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11239 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11239:latest`, digest sha256:e260b748…, `/testbed` @ 50071a8a4a |

## Problem

The PostgreSQL dbshell dropped SSL connection settings: `runshell_db` only
forwarded the password (`PGPASSWORD`) to psql's environment; `sslmode`,
`sslrootcert`, `sslcert` and `sslkey` from the connection params were ignored,
so `dbshell` could not connect to servers requiring client certificates or
specific CA verification.

Note: this task builds directly on row 27 (django__django-10973) — the
subprocess.run/PGPASSWORD infrastructure was introduced there; this PR adds the
SSL variables.

## Root cause / Fix (matches upstream)

`django/db/backends/postgresql/client.py::DatabaseClient.runshell_db`: reads
`sslmode`, `sslrootcert`, `sslcert`, `sslkey` from conn_params and, when
present, sets `PGSSLMODE`, `PGSSLROOTCERT`, `PGSSLCERT`, `PGSSLKEY` in the
environment passed to `subprocess.run`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11239:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json). Test patch reworks `_run_it` to capture all PG* env vars
and adds F2P `test_ssl_certificate`.

- Baseline (pristine source + patched test): `dbshell.test_postgresql`
  **Ran 6 — FAILED (failures=1)** — exactly the F2P `test_ssl_certificate`
  (no PGSSL* keys set) → confirmed.
- With fix:
  - `dbshell.test_postgresql`: **Ran 6 — OK** (covers F2P + 5 P2P).
  - Regression `dbshell` package: Ran 13 — OK (skipped=2).
- Cleanup: patches reverted, pristine egg reinstalled, container `t042` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 42 → Finished / resolved true.