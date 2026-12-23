# RESULT — django__django-11141

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11141 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11141:latest`, digest sha256:f2decac6…, `/testbed` @ c6a03a7e45 |

## Problem

Migration directories without an `__init__.py` (namespace packages) were
rejected: `MigrationLoader.load_disk` treated any importable module with
`__file__ is None` as an "empty namespace" and marked the app unmigrated, so
migration files inside a directory-less `__init__.py` migrations package were
never loaded.

## Root cause / Fix (matches upstream)

`django/db/migrations/loader.py::load_disk`:
- Removed the namespace-package rejection block.
- Mark app migrated only when migration files were found (`migration_names or
  self.ignore_no_migrations`), else unmigrated.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11141:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Eval test patch adds `LoaderTests.test_loading_namespace_package` and fixture
  package `test_migrations_namespace_package/0001_initial.py`; applied clean.
- Baseline: `migrations.test_loader` **Ran 25 — FAILED (errors=1)** — the F2P
  test errors (app treated as unmigrated) → confirmed.
- With fix:
  - `migrations.test_loader`: **Ran 25 — OK**.
  - Regression `migrations` package: Ran 519 — OK (covers all 24 P2P).
- Cleanup: patches reverted, fixture dir removed, pristine egg reinstalled
  (tree clean), container `t036` removed, image untagged/deleted, prune run,
  scratch files deleted.

## Tracker

Row 36 → Finished / resolved true.