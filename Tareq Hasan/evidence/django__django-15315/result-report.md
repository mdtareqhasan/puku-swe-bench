# Result Report — django__django-15315

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15315
- repo: django/django
- base_commit: 652c68ffeebd510a6f59e1b56b3e007d07683ad8
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15315

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:16:30Z
- finished_at_utc: 2026-12-23T21:20:54Z
- elapsed: 0h 4m 24s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

Field.__hash__ changed value once a field was assigned to a model class (it mixed creation_counter with model app_label/model_name), so a Field used as a dict key before assignment ('f = CharField(...); d = {f: 1}') stopped being findable after class creation.

## Files modified

django/db/models/fields/__init__.py |  6 +-----
 tests/model_fields/tests.py         | 11 ++++++++---
 2 files changed, 9 insertions(+), 8 deletions(-)

## Solution implemented

Restored the immutable hash in django/db/models/fields/__init__.py Field.__hash__: return hash(self.creation_counter). Updated tests/model_fields/tests.py: removed the old assertNotEqual hash comparisons from test_abstract_inherited_fields and added BasicFieldTests.test_hash_immutability asserting hash(field) is unchanged when the same field instance is attached to a model class.

## Tests executed and results (official Docker container)

test_hash_immutability + test_abstract_inherited_fields Ran 2 OK with the fix. Red check in container (mutable hash restored by line swap): FAILED (failures=1) AssertionError: -6548337509991390561 != 8967602980384234141; fixed body restored afterwards. model_fields suite Ran 428 OK (skipped=9).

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

- changes.zip: evidence\django__django-15315\changes.zip (13,710,059 B, 6595 entries, testzip OK)
- fix-only.patch: evidence\django__django-15315\fix-only.patch
- test-output.txt: evidence\django__django-15315\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15315\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15315.
