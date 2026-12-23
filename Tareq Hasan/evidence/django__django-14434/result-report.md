# Result Report — django__django-14434

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14434
- repo: django/django
- base_commit: 5e04e84d67da8163f365e9f5fcd169e2630e2873
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14434

## Execution details

- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T02:11:53Z
- finished_at_utc: 2026-12-23T02:16:38Z
- elapsed: 0h 4m 45s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

DatabaseSchemaEditor._create_unique_sql() built a Table instance and passed it as the first argument to self._index_columns(). Columns/TableColumns store that object as self.table and compare it with `self.table == table` in references_column(), so for statements created by _create_unique_sql the comparison is always False and the deferred unique statement was never recognised as referencing its own column (drop_column therefore kept stale deferred SQL around).

## Files modified

django/db/backends/base/schema.py | 10 ++++++----
 tests/schema/tests.py             | 15 +++++++++++++++
 2 files changed, 21 insertions(+), 4 deletions(-)

## Solution implemented

In django/db/backends/base/schema.py _create_unique_sql() the local `table` is now the plain table-name string, which is what IndexName/Expressions/_index_columns expect; the Table wrapper is only reconstructed for the Statement's `table=` part where quoting is required. Added regression test SchemaTests.test_unique_constraint in tests/schema/tests.py asserting the statement produced by UniqueConstraint.create_sql() reports references_table()/references_column() True for the model's table and column.

## Tests executed and results (official Docker container)

Inside container qwen-django__django-14434 (/testbed): schema suite Ran 169 tests OK (skipped=28); wider run 'schema migrations' Ran 746 tests OK (skipped=29). Base-revision check: with only the source change stashed, schema.tests.SchemaTests.test_unique_constraint fails ('False is not True'), confirming the new test is fail-to-pass.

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
Ran 746 tests in 25.733s

OK (skipped=29)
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

- changes.zip: evidence\django__django-14434\changes.zip (13,458,009 B, 6463 entries, testzip OK)
- fix-only.patch: evidence\django__django-14434\fix-only.patch
- test-output.txt: evidence\django__django-14434\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14434\result.png

## Notes / limitations

Verified in official image swebench/sweb.eval.x86_64.django_1776_django-14434 via docker exec; git driven from the host. No scratch files were created.
