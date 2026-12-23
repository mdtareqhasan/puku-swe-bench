# Result Report — django__django-15569

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15569
- repo: django/django
- base_commit: 884b4c27f506b3c29d58509fc83a35c30ea10d94
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15569

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T22:38:00Z
- finished_at_utc: 2026-12-23T22:42:47Z
- elapsed: 0h 4m 47s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

RegisterLookupMixin._unregister_lookup() deleted the entry from class_lookups but never called _clear_cached_lookups(), so previously cached get_lookups() results kept serving the removed lookup (register cleared the cache; unregister did not).

## Files modified

django/db/models/query_utils.py      | 1 +
 tests/custom_lookups/tests.py        | 2 ++
 tests/model_fields/test_jsonfield.py | 1 -
 tests/schema/tests.py                | 5 +++--
 4 files changed, 6 insertions(+), 3 deletions(-)

## Solution implemented

Added cls._clear_cached_lookups() after del cls.class_lookups[lookup_name] in django/db/models/query_utils.py. Test updates mirroring the change: tests/custom_lookups/tests.py test_lookups_caching now asserts 'exactly' is gone after the register context exits; tests/model_fields/test_jsonfield.py dropped the now-redundant manual _clear_cached_lookups() call after _unregister_lookup(MyTransform); tests/schema/tests.py test_func_unique_constraint_lookups wraps remove_constraint back inside register_lookup(CharField, Lower)/register_lookup(IntegerField, Abs) since the constraint expression needs those lookups resolvable during removal.

## Tests executed and results (official Docker container)

Red check in container (cache clear removed): test_lookups_caching FAILED with AssertionError 'exactly' unexpectedly found; restored afterwards (grep confirmed). Affected trio + suites custom_lookups model_fields.test_jsonfield schema.tests.SchemaTests.test_func_unique_constraint_lookups Ran 115 OK (skipped=12); schema + expressions + model_fields + custom_lookups Ran 812 OK (skipped=42, xfail=1).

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

- changes.zip: evidence\django__django-15569\changes.zip (14,034,007 B, 6624 entries, testzip OK)
- fix-only.patch: evidence\django__django-15569\fix-only.patch
- test-output.txt: evidence\django__django-15569\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15569\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15569.
