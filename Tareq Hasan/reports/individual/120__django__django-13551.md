# Task Report - django__django-13551

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-21

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-13551`
- Task number in assignment: 120 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `7f9e4524d6b23424cf44fbe1bf1f4e70f6bb066e`
- Environment setup commit: `65dfb06a1ab56c238cc80f5e1c31f61210c4577d`
- Version: 3.2
- Difficulty (dataset): <15 min fix
- Dataset created_at: 2020-10-17T17:22:01Z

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
- Fail-to-pass status: 0/2 passed
- Pass-to-pass status: 56/56 passed
- Lookup upstream fix: no
- Notes: Changing a user email did not invalidate outstanding password reset tokens because _make_hash_value() hashed only pk/password/last_login. Now includes the email field in django/contrib/auth/tokens.py via getattr over [password, email], skipping missing fields (FieldDoesNotExist/ValueError) for custom user models. auth_tests.test_tokens Ran 7 OK; auth_tests.test_views Ran 103 OK. Docker re-verified 2026-12-22 in official image swebench/sweb.eval.x86_64.django_1776_django-13551: auth_tests.test_tokens auth_tests.test_views Ran 110 OK | timing fields honestly N/A: the worker session that completed this task did not record per-task UTC timestamps; not invented retroactively

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-13551.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Task Result Report — django__django-13551

| Field | Value |
|---|---|
| instance_id | django__django-13551 |
| repo | django/django |
| base_commit | 7f9e4524d6b23424cf44fbe1bf1f4e70f6bb0066e |
| tester | Md Tareq Hasan |
| test_date | 2026-12-21 |
| editor_version | 1.110.33 |
| model_label | Qwen 3.7 Plus Max |
| effort | medium |
| status | Finished |
| started_at_utc | 2026-12-21 (single session) |
| finished_at_utc | 2026-12-21 (single session) |
| elapsed | within budget |
| time_limit | <15 min fix (inventory) |
| workspace_path | workspaces\django__django-13551 |
| evidence_screenshot | N/A |
| evidence_zip_or_sandbox_id | N/A |
| lookup_upstream_fix | no |
| resolved | (official evaluation only) |
| fail_to_pass_status | (official evaluation only) |
| pass_to_pass_status | (official evaluation only) |

## Problem

Changing a user's email address did not invalidate outstanding password reset
tokens. `PasswordResetTokenGenerator._make_hash_value()` hashed only the
user pk, password and last_login, so a token issued before an email change
was still accepted after the user changed their email.

## Fix

In `django/contrib/auth/tokens.py`, `_make_hash_value()` now also includes the
user's email in the hashed value. It iterates over `['password', 'email']`
with `getattr`, silently skipping fields that don't exist (`FieldDoesNotExist`)
or raise `ValueError`, since custom user models are not required to have an
email field (per AbstractBaseUser). Added `from django.core import exceptions`
import. Only this one file changed.

## Verification

Environment: created `.venv` via uv (Python 3.10.21), installed the repo
editable plus asgiref, sqlparse, pytz.

Repro (scratch script, deleted afterwards): configured a minimal Django setup
with an in-memory sqlite DB; created a user, generated a token, then changed
the email and reloaded the user from DB. Before the fix the token would be
accepted; after the fix: `token valid before email change: True`,
`token valid after email change (expect False): False`.

Test commands (run from workspace root):

1. `$env:PYTHONPATH = "<workspace root>:<workspace root>\tests"; .venv\Scripts\python.exe tests\runtests.py auth_tests.test_tokens`
   - After fix: Ran 7 tests — OK (0.012s)
2. `$env:PYTHONPATH = "<workspace root>:<workspace root>\tests"; .venv\Scripts\python.exe tests\runtests.py auth_tests.test_views`
   - After fix: Ran 103 tests — OK (2.589s)

Note: dotted labels needed the workspace `tests` dir on PYTHONPATH (labels
without it fail discovery with ModuleNotFoundError).

## Notes

- Only `django/contrib/auth/tokens.py` modified; scratch repro file deleted.
- No commits made.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-13551` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-13551\result.png
- Evidence ZIP / sandbox ID: evidence\\django__django-13551\\changes.zip (13,291,542 B; 6,420 entries; zip-verified)

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
