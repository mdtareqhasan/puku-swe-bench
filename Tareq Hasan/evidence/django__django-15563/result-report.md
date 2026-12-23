# Result Report — django__django-15563

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15563
- repo: django/django
- base_commit: 9ffd4eae2ce7a7100c98f681e2b6ab818df384a4
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15563

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T22:32:00Z
- finished_at_utc: 2026-12-23T22:35:31Z
- elapsed: 0h 3m 31s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

SQLUpdateCompiler.pre_sql_setup collected only the child model's pk values into query.related_ids, and UpdateQuery.get_related_updates applied that same list to every ancestor UPDATE; for MTI trees where an updated field lives on a parent not in the primary-key chain, the wrong pk column was matched and updates hit unrelated rows of another parent table.

## Files modified

django/db/models/sql/compiler.py         | 23 +++++++++++++++++++++--
 django/db/models/sql/subqueries.py       |  2 +-
 tests/model_inheritance_regress/tests.py | 12 ++++++++++++
 3 files changed, 34 insertions(+), 3 deletions(-)

## Solution implemented

Changed django/db/models/sql/compiler.py pre_sql_setup to build per-model related_ids (collections.defaultdict(list)): each related_updates model gets either index 0 (pk chain exists) or an extra selected parent pk column appended to fields via related._meta.pk.name. Updated django/db/models/sql/subqueries.py get_related_updates to filter with self.related_ids[model]. Added test_mti_update_parent_through_child and test_mti_update_grand_parent_through_child to tests/model_inheritance_regress/tests.py.

## Tests executed and results (official Docker container)

New tests Ran 2 OK with the fix. Red check in container (related_ids reverted to flat list): both FAILED with AssertionError '' != 'senator 1'; sources restored afterwards (grep confirmed). model_inheritance_regress + model_inheritance + update Ran 106 OK (skipped=4, xfail=1).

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

- changes.zip: evidence\django__django-15563\changes.zip (14,030,881 B, 6623 entries, testzip OK)
- fix-only.patch: evidence\django__django-15563\fix-only.patch
- test-output.txt: evidence\django__django-15563\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15563\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15563.
