# RESULT — django__django-11451

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11451 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11451:latest`, digest sha256:573a31e7…, `/testbed` @ 60eff05375 |

## Problem

`ModelBackend.authenticate()` ran a database query and password-hasher setup
even when username or password was None (missing credentials), violating the
auth backend contract of doing zero queries for incomplete credentials and
wasting work on anonymous/credential-less calls.

## Root cause / Fix (matches upstream)

`django/contrib/auth/backends.py::ModelBackend.authenticate`: early
`return` when `username is None or password is None`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11451:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `auth_tests.test_auth_backends`
  **Ran 57 — FAILED (failures=9)** — all `test_authentication_without_credentials`
  subTests across the three backend test classes → F2P confirmed.
- With fix:
  - Same module: **Ran 57 — OK**.
  - Regression `auth_tests` package: Ran 513 — OK (covers all 45 P2P entries).
- Cleanup: patches reverted, pristine egg reinstalled, container `t050` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 50 → Finished / resolved true.