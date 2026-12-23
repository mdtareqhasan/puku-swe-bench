# Result Report — django__django-15278

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15278
- repo: django/django
- base_commit: 0ab58c120939093fea90822f376e1866fc714d1f
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15278

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:07:00Z
- finished_at_utc: 2026-12-23T21:11:16Z
- elapsed: 0h 4m 16s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

Adding a nullable unique field (e.g. OneToOneField null=True) via migrations on SQLite failed with 'sqlite3.OperationalError: Cannot add a UNIQUE column' because SQLiteSchemaEditor.add_field only fell back to table remake for non-null/defaulted fields.

## Files modified

django/db/backends/sqlite3/schema.py | 13 +++++++++----
 tests/schema/tests.py                | 12 ++++++++++++
 2 files changed, 21 insertions(+), 4 deletions(-)

## Solution implemented

Extended the add_field condition in django/db/backends/sqlite3/schema.py to also route primary_key and unique fields through _remake_table so ALTER TABLE ADD COLUMN is never used for them. Added test_add_field_o2o_nullable to tests/schema/tests.py verifying a nullable OneToOneField can be added and the column exists with expected introspection info.

## Tests executed and results (official Docker container)

New regression test Ran 1 OK with the fix. Red check in container (unique/pk branch removed): FAILED (errors=1) with sqlite3.OperationalError: Cannot add a UNIQUE column; fix restored afterwards. schema + migrations.test_operations Ran 294 OK (skipped=29).

Latest test-output excerpt:

```
(no test output recorded — run workflow test phase first)
```

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (lead grading only)
- pass_to_pass_status: N/A (lead grading only)
- resolved: N/A (lead grading)

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- changes.zip: evidence\django__django-15278\changes.zip (13,701,454 B, 6592 entries, testzip OK)
- fix-only.patch: evidence\django__django-15278\fix-only.patch
- test-output.txt: evidence\django__django-15278\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15278\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15278.
