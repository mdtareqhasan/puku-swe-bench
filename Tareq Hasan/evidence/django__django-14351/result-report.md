# Result Report — django__django-14351

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14351
- repo: django/django
- base_commit: 06fd4df41afb5aa1d681b853c3c08d8c688ca3a5
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14351

## Execution details

- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T00:30:00Z
- finished_at_utc: 2026-12-23T01:07:31Z
- elapsed: 0h 37m 31s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

A queryset used as the rhs of an __in lookup inside an OR'd Q branch combined with an aggregate annotation compiled to a multi-column sub-select ('sub-select returns N columns - expected 1' / 'subquery must return only one column'). The single-column narrowing in RelatedIn/In.as_sql() runs at compile time, after the outer query's GROUP BY clause has already been collected, so the GROUP BY copy of the subquery kept all default columns.

## Files modified

django/db/models/sql/query.py | 21 +++++++++++++++++++++
 tests/queries/tests.py        | 17 +++++++++++++++++
 2 files changed, 38 insertions(+)

## Solution implemented

django/db/models/sql/query.py build_filter(): when an 'in' lookup's rhs is a Query without explicit select fields, narrow the rhs select clause to the single compared column at build time (mirroring the compile-time narrowing, with the same OneToOne pk special case). Added regression test test_values_in_subquery_or_annotation to tests/queries/tests.py ValuesSubqueryTests; the ticket-shape repro errors at base (OperationalError) and passes with the fix.

## Tests executed and results (official Docker container)

queries 415 OK (skipped=9, expected failures=2); expressions+aggregation+model_fields+queries combined 1084 OK (skipped=21, expected failures=2); base-commit comparison confirmed the new test fails without the fix.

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

- changes.zip: evidence\django__django-14351\changes.zip (13,445,929 B, 6457 entries, testzip OK)
- fix-only.patch: evidence\django__django-14351\fix-only.patch
- test-output.txt: evidence\django__django-14351\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14351\result.png

## Notes / limitations

Fix verified in official image swebench/sweb.eval.x86_64.django_1776_django-14351 via docker exec; container bind-mounted to the workspace. Debug scratch scripts removed before finish.
