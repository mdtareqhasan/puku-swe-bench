# Task Result Report — django__django-13568

| Field | Value |
|---|---|
| instance_id | django__django-13568 |
| repo | django/django |
| base_commit | ede9fac75807fe5810df66280a60e7068cc97e4a |
| tester | Md Tareq Hasan |
| test_date | 2026-12-21 |
| editor_version | 1.110.33 |
| model_label | Qwen 3.7 Plus Max |
| effort | medium |
| status | Finished |
| started_at_utc | 2026-12-21 (single session) |
| finished_at_utc | 2026-12-21 (single session) |
| elapsed | within budget |
| time_limit | 15 min – 1 hour (inventory) |
| workspace_path | workspaces\django__django-13568 |
| evidence_screenshot | N/A |
| evidence_zip_or_sandbox_id | N/A |
| lookup_upstream_fix | no |
| resolved | (official evaluation only) |
| fail_to_pass_status | (official evaluation only) |
| pass_to_pass_status | (official evaluation only) |

## Problem

A custom user model declaring its `USERNAME_FIELD` via a total `UniqueConstraint`
(e.g. `Meta.constraints = [UniqueConstraint(fields=["username"], name=...)]`)
instead of `unique=True` still triggered the `auth.E003` system check error
(and `auth.W004` warning under non-default backends). The check only inspected
the field's `unique` attribute, ignoring model-level constraints, which forces
users to add a redundant `*_like` index on PostgreSQL when a UniqueConstraint
already covers the field.

## Fix

In `django/contrib/auth/checks.py`, `check_user_model()` now collects the
model's `UniqueConstraint` instances covering `USERNAME_FIELD` from
`cls._meta.constraints` and skips the E003/W004 branch when such a constraint
exists:

```python
unique_constraints = [
    constraint for constraint in cls._meta.constraints
    if isinstance(constraint, models.UniqueConstraint) and
    cls.USERNAME_FIELD in constraint.fields
]
if not cls._meta.get_field(cls.USERNAME_FIELD).unique and not unique_constraints:
```

Added `from django.db import models` import. Only this one file changed.

## Verification

Environment: created `.venv` via uv (Python 3.10.21), installed the repo
editable plus asgiref, sqlparse, pytz.

Repro (scratch script, deleted afterwards): configured a minimal Django setup
with in-memory sqlite; defined an AbstractBaseUser with a total
UniqueConstraint on its `USERNAME_FIELD` and ran `check_user_model()`. After
the fix: `E003 errors with UniqueConstraint on username: 0 (expect 0)`,
`W004 warnings with UniqueConstraint on username: 0 (expect 0)`; sanity case
without the constraint still reports `E003 errors: 1 (expect 1)`.

Test commands (run from workspace root):

1. `$env:PYTHONPATH = "<workspace root>:<workspace root>\tests"; .venv\Scripts\python.exe tests\runtests.py auth_tests.test_checks`
   - After fix: Ran 12 tests — OK (0.094s)
2. `$env:PYTHONPATH = "<workspace root>:<workspace root>\tests"; .venv\Scripts\python.exe tests\runtests.py auth_tests.test_views`
   - After fix: Ran 103 tests — OK (2.696s)

## Notes

- Only `django/contrib/auth/checks.py` modified; scratch repro file deleted.
- No commits made.