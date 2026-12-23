# Result Report — django__django-15037

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15037
- repo: django/django
- base_commit: dab48b7482295956973879d15bfd4d3bb0718772
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15037

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T19:40:00Z
- finished_at_utc: 2026-12-23T19:46:00Z
- elapsed: 0h 6m 0s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

inspectdb assumed every relation points at the target table's primary key. When a FOREIGN KEY references a non-primary unique column (e.g. FK(other_id) REFERENCES foo(other_id)), the generated model pointed at Foo instead of Foo.other_id — the referenced column was lost and rel_to used relations[column_name][1] without checking which column is referenced.

## Files modified

django/core/management/commands/inspectdb.py |  8 ++++++--
 tests/inspectdb/models.py                    |  6 ++++++
 tests/inspectdb/tests.py                     | 10 ++++++++++
 3 files changed, 22 insertions(+), 2 deletions(-)

## Solution implemented

In django/core/management/commands/inspectdb.py, unpack ref_db_column/ref_db_table from the relation, fetch the referenced table's primary key column, and when it differs from ref_db_column add to_field=ref_db_column to extra_params so ForeignKey(..., to_field='...') is emitted; rel_to now uses ref_db_table. Added ForeignKeyToField fixture (FK to PeopleMoreData.people_unique) and test_foreign_key_to_field asserting to_field='people_unique_id' in the output.

## Tests executed and results (official Docker container)

New test passes. inspectdb suite Ran 21 with one failure in test_custom_fields — confirmed pre-existing at base commit (fails identically with inspectdb.py reverted, i.e. environment sqlite column-type mapping noise, unrelated to this change). Red-green proven in-container: removing the to_field logic made the new test error; restoring it passed.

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

- changes.zip: evidence\django__django-15037\changes.zip (13,494,183 B, 6545 entries, testzip OK)
- fix-only.patch: evidence\django__django-15037\fix-only.patch
- test-output.txt: evidence\django__django-15037\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15037\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15037.
