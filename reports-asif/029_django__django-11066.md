# RESULT — django__django-11066

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11066 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11066:latest`, digest sha256:533a239…, `/testbed` @ 65a5b35130 |

## Problem

The `rename_model` content-type management command renamed the ContentType row
of the moved model in the wrong database when a write router sent writes to
another database: `content_type.save(update_fields={'model'})` used the default
connection instead of the migration's `db`, so on multi-database setups the
ContentType row on the migrated database kept the old model name.

## Root cause / Fix (matches upstream PR #11066)

`django/contrib/contenttypes/management/__init__.py::_rename`:
`content_type.save(update_fields={'model'})` → `content_type.save(using=db, update_fields={'model'})`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11066:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Eval test patch (`tests/contenttypes_tests/test_operations.py`) adds
  `test_existing_content_type_rename_other_database` with a second ('other')
  database and a write router; applied in-image: clean.
- Baseline (pristine source + patched test): `contenttypes_tests.test_operations`
  **Ran 4 — FAILED (failures=1)** — exactly the F2P test → confirmed.
- With fix:
  - Same module: **Ran 4 — OK**.
  - Regression `contenttypes_tests` package: Ran 60 — OK (covers all 3 P2P
    entries and neighboring operations tests).
- Cleanup: patches reverted, pristine egg reinstalled, container `t029` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 29 → Finished / resolved true.