# Result Report — django__django-15375

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15375
- repo: django/django
- base_commit: beb7ddbcee03270e833b2f74927ccfc8027aa693
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15375

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:40:30Z
- finished_at_utc: 2026-12-23T21:42:57Z
- elapsed: 0h 2m 27s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

When an aggregate with default= was used in QuerySet.aggregate() after annotate(), Aggregate.resolve_expression wrapped the aggregate in Coalesce() without propagating is_summary, so get_aggregation() treated the Coalesce as a non-summary annotation and generated invalid SQL ('SELECT FROM (subquery)' - near "FROM": syntax error).

## Files modified

django/db/models/aggregates.py |  4 +++-
 tests/aggregation/tests.py     | 12 ++++++++++++
 2 files changed, 15 insertions(+), 1 deletion(-)

## Solution implemented

In django/db/models/aggregates.py resolve_expression, bind the Coalesce to a variable, set coalesce.is_summary = c.is_summary before returning it. Added test_aggregation_default_after_annotation and test_aggregation_default_not_in_aggregate to tests/aggregation/tests.py covering aggregate(default) over an annotated column and an annotated aggregate not used in the outer aggregate.

## Tests executed and results (official Docker container)

aggregation Ran 111 OK with the fix; queries + expressions + aggregation Ran 708 OK (skipped=10, xfail=3). Red check in container (is_summary propagation reverted): both new tests FAILED with sqlite3.OperationalError near "FROM": syntax error; fixed version restored afterwards (grep confirmed coalesce.is_summary present).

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

- changes.zip: evidence\django__django-15375\changes.zip (13,656,946 B, 6602 entries, testzip OK)
- fix-only.patch: evidence\django__django-15375\fix-only.patch
- test-output.txt: evidence\django__django-15375\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15375\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15375.
