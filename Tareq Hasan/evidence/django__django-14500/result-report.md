# Result Report — django__django-14500

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14500
- repo: django/django
- base_commit: 8c3bd0b708b488a1f6e8bd8cc6b96569904605be
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14500

## Execution details

- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T02:21:38Z
- finished_at_utc: 2026-12-23T02:25:11Z
- elapsed: 0h 3m 33s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

MigrationExecutor.unapply_migration() recorded the replaced migrations of a squash as unapplied but skipped the squashing migration itself (the `else` branch only ran for non-squash migrations). Unapplying while the replaced migration files still exist therefore left ('migrations', '0001_squashed_0002') marked applied in django_migrations.

## Files modified

django/db/migrations/executor.py  |  5 +++--
 tests/migrations/test_executor.py | 18 ++++++++++++++++++
 2 files changed, 21 insertions(+), 2 deletions(-)

## Solution implemented

In django/db/migrations/executor.py unapply_migration() the recorder now always records migration.app_label/migration.name as unapplied, in addition to each entry of migration.replaces. Added regression test ExecutorTests.test_migrate_marks_replacement_unapplied in tests/migrations/test_executor.py which applies the squashed migration, rebuilds the graph, unapplies everything and asserts the squash key is gone from applied_migrations().

## Tests executed and results (official Docker container)

Inside container qwen-django__django-14500 (/testbed): new test alone Ran 1 test OK; full migrations suite Ran 578 tests OK (skipped=1). Base-revision check: with only the source change stashed the new test fails with the squash key unexpectedly present in applied_migrations(), confirming fail-to-pass.

Latest test-output excerpt:

```
Undefined MIGRATION_MODULES implies default migration module. ... ok
test_marked_as_unmigrated (migrations.test_loader.LoaderTests)
MIGRATION_MODULES allows disabling of migrations for a particular app. ... ok
test_name_match (migrations.test_loader.LoaderTests)
Tests prefix name matching ... ok
test_plan_handles_repeated_migrations (migrations.test_loader.LoaderTests)
_generate_plan() doesn't readd migrations already in the plan (#29180). ... ok
test_run_before (migrations.test_loader.LoaderTests)
Makes sure the loader uses Migration.run_before. ... ok

----------------------------------------------------------------------
Ran 578 tests in 22.703s

OK (skipped=1)
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
Destroying test database for alias 'other' ('file:memorydb_other?mode=memory&cache=shared')...
```

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (lead grading only)
- pass_to_pass_status: N/A (lead grading only)
- resolved: N/A (lead grading)

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- changes.zip: evidence\django__django-14500\changes.zip (13,471,034 B, 6474 entries, testzip OK)
- fix-only.patch: evidence\django__django-14500\fix-only.patch
- test-output.txt: evidence\django__django-14500\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14500\result.png

## Notes / limitations

Verified in official image swebench/sweb.eval.x86_64.django_1776_django-14500 via docker exec; git driven from the host. No scratch files were created.
