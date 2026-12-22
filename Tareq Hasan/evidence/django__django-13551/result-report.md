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