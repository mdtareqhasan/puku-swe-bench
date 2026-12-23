# Result Report — django__django-15554

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15554
- repo: django/django
- base_commit: 59ab3fd0e9e606d7f0f7ca26609c06ee679ece97
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15554

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T22:23:00Z
- finished_at_utc: 2026-12-23T22:25:10Z
- elapsed: 0h 2m 10s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

After commit 0c71e0f9 removed the reuse_with_filtered_relation argument, Query.join() reused any equal join (j.equals(join)) regardless of FilteredRelation context, so two FilteredRelations on the same relation collapsed into one SQL JOIN and the second alias's condition was ignored.

## Files modified

django/db/models/sql/query.py    | 47 ++++++++++++++++++++++++++++++++--------
 tests/filtered_relation/tests.py | 28 ++++++++++++++++++++++++
 2 files changed, 66 insertions(+), 9 deletions(-)

## Solution implemented

Reintroduced reuse_with_filtered_relation threading through django/db/models/sql/query.py: join(), build_filter(), build_filtered_relation_q() (passes True) and setup_joins(); with the flag set only joins in can_reuse are reused and comparison uses j == join for the plain path. Added test_multiple to tests/filtered_relation/tests.py annotating two FilteredRelations ('book' with contains=Alice and icontains=Jane) and asserting per-alias titles.

## Tests executed and results (official Docker container)

New test Ran 1 OK with the fix. Red check in container (join reverted to unconditional equals-based reuse): FAILED with assertCountEqual element-count mismatch; source restored afterwards (grep confirmed flag present). filtered_relation + queries + expressions + aggregation Ran 774 OK (skipped=11, xfail=3).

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

- changes.zip: evidence\django__django-15554\changes.zip (14,019,018 B, 6619 entries, testzip OK)
- fix-only.patch: evidence\django__django-15554\fix-only.patch
- test-output.txt: evidence\django__django-15554\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15554\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15554.
