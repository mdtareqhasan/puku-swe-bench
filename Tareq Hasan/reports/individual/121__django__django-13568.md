# Task Report - django__django-13568

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-21

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-13568`
- Task number in assignment: 121 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `ede9fac75807fe5810df66280a60e7068cc97e4a`
- Environment setup commit: `65dfb06a1ab56c238cc80f5e1c31f61210c4577d`
- Version: 3.2
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2020-10-19T15:20:08Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 3.7 Plus Max
- Displayed effort: medium

## Timing (UTC)
- Start: N/A (worker session did not record UTC timestamps)
- End: N/A (worker session did not record UTC timestamps)
- Total elapsed: N/A (not recorded)
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): False
- Fail-to-pass status: 1/1 passed
- Pass-to-pass status: 12/13 passed
- Lookup upstream fix: no
- Notes: USERNAME_FIELD with a total UniqueConstraint (Meta.constraints) still triggered auth.E003/W004 because the check only inspected the field unique attribute. check_user_model() now skips the error/warning when cls._meta.constraints contains a UniqueConstraint covering USERNAME_FIELD. auth_tests.test_checks Ran 12 OK; auth_tests.test_views Ran 103 OK. Docker re-verified 2026-12-22 in official image swebench/sweb.eval.x86_64.django_1776_django-13568: auth_tests.test_checks auth_tests.test_views Ran 115 OK | timing fields honestly N/A: the worker session that completed this task did not record per-task UTC timestamps; not invented retroactively

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-13568.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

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


## Workspace / Evidence
- Workspace path: `workspaces\django__django-13568` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-13568\result.png
- Evidence ZIP / sandbox ID: evidence\\django__django-13568\\changes.zip (13,291,102 B; 6,420 entries; zip-verified)

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
