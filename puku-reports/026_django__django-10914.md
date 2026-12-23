# RESULT — django__django-10914

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-10914 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-10914:latest`, `/testbed` @ e7fd69d051 |

## Problem

Uploaded files could end up with inconsistent permissions (0o600 vs default)
because `FILE_UPLOAD_PERMISSIONS` defaulted to `None` (no chmod applied), and
Python's `tempfile.NamedTemporaryFile` + `os.rename` sequence produces 0o600
files on many systems. Request: set a safe default of 0o644.

## Root cause / Fix (one line, matches upstream)

`django/conf/global_settings.py`:
`FILE_UPLOAD_PERMISSIONS = None` → `FILE_UPLOAD_PERMISSIONS = 0o644`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-10914:latest)

Standard django-env procedure (conda activate testbed; reinstall egg after
each source edit; test patch extracted programmatically from first-100.json).

- Eval test patch (`tests/test_utils/tests.py` assertion flipped from
  `assertIsNone` to `assertEqual(..., 0o644)`) applied in-image: clean.
- Baseline (pristine source + patched test):
  - `test_override_file_upload_permissions`: **FAIL** (assertIsNone vs 0o644).
  - Full `test_utils` suite at baseline: Ran 110 — FAILED (failures=1,
    skipped=1) — only that test.
- With fix:
  - `test_utils` full suite: **Ran 110 — OK (skipped=1)** — F2P passes and all
    98 P2P entries in this module pass.
  - Wider sweep `files file_storage file_uploads` (Ran 196): single failure
    `file_uploads.tests.DirectoryCreationTests.test_readonly_root` —
    "PermissionError not raised" because the container runs as root, so chmod
    restrictions don't apply. Fails **identically on the pristine baseline**
    with the same command (Ran 196 — FAILED (failures=1), same single test) →
    pre-existing environment noise, unrelated to the fix.
- Cleanup: patches reverted, pristine egg reinstalled, container removed,
  image removed, prune run.

## Tracker

Row 26 → Finished / resolved true.