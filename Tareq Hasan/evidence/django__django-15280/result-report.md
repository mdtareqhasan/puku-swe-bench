# Result Report — django__django-15280

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15280
- repo: django/django
- base_commit: 973fa566521037ac140dcece73fceae50ee522f1
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15280

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:11:45Z
- finished_at_utc: 2026-12-23T21:15:44Z
- elapsed: 0h 3m 59s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

During nested prefetch_related, the reverse relation was overwritten on child objects with the outer queryset's (deferred/only) parent instance even when the child queryset itself had already prefetched that relation back, causing extra queries and wrong deferred-fields state.

## Files modified

django/db/models/fields/related_descriptors.py |  5 +++--
 tests/prefetch_related/tests.py                | 26 ++++++++++++++++++++++++++
 2 files changed, 29 insertions(+), 2 deletions(-)

## Solution implemented

In django/db/models/fields/related_descriptors.py ReverseManyToOneDescriptor.get_prefetch_queryset manual relation assignment now skips rel_obj instances where self.field.is_cached(rel_obj), preserving an existing prefetched/cached parent. Added NestedPrefetchTests.test_nested_prefetch_is_not_overwritten_by_related_object to tests/prefetch_related/tests.py using House.only('name') -> Prefetch('rooms', Room.objects.prefetch_related(Prefetch('house', House.only('address')))) asserting 3 + 0 queries.

## Tests executed and results (official Docker container)

New regression test Ran 1 OK with the fix. Red check in container (is_cached guard replaced by 'if True'): FAILED (failures=1) with AssertionError: 1 != 0 : 1 queries executed, 0 expected; guard restored afterwards. Full prefetch_related suite Ran 106 OK.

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

- changes.zip: evidence\django__django-15280\changes.zip (13,707,019 B, 6595 entries, testzip OK)
- fix-only.patch: evidence\django__django-15280\fix-only.patch
- test-output.txt: evidence\django__django-15280\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15280\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15280.
