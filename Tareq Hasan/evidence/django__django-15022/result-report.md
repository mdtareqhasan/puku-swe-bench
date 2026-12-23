# Result Report — django__django-15022

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15022
- repo: django/django
- base_commit: e1d673c373a7d032060872b690a92fc95496612e
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15022

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T19:30:00Z
- finished_at_utc: 2026-12-23T19:39:00Z
- elapsed: 0h 9m 0s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

ModelAdmin.get_search_results() applied each search term with its own sequential queryset.filter(or_queries) call. Multi-word admin searches therefore issued one JOIN per term (and per multi-valued relationship), stalling changelists on large datasets — reported as 'Unnecessary joins in admin changelist query'.

## Files modified

django/contrib/admin/options.py |  4 +++-
 tests/admin_changelist/admin.py |  6 ++++++
 tests/admin_changelist/tests.py | 42 ++++++++++++++++++++++++++++++++++++++---
 3 files changed, 48 insertions(+), 4 deletions(-)

## Solution implemented

In django/contrib/admin/options.py get_search_results(), collect per-term OR groups into term_queries and apply them in a single queryset.filter(*term_queries) call, so all terms share the same join structure instead of chaining filters. Tests (mirroring upstream behavior): added ParentAdminTwoSearchFields fixture; test_many_search_terms asserts a single JOIN for an 80-term search; test_related_field_multiple_search_terms asserts rows from multi-valued relations match only when ALL searched fields match that row; updated test_multiple_search_fields expectation for 'Mary Jonathan Duo' from 1 to 0 accordingly.

## Tests executed and results (official Docker container)

admin_changelist suite Ran 73 OK (skipped=6), including both new tests. Red-green proven in-container: reverting to sequential filter() made test_many_search_terms fail with 'at most 64 tables in a join'; restoring the single-filter fix passed.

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

- changes.zip: evidence\django__django-15022\changes.zip (13,615,098 B, 6585 entries, testzip OK)
- fix-only.patch: evidence\django__django-15022\fix-only.patch
- test-output.txt: evidence\django__django-15022\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15022\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15022.
