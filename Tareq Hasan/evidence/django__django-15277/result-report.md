# Result Report — django__django-15277

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15277
- repo: django/django
- base_commit: 30613d6a748fce18919ff8b0da166d9fda2ed9bc
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15277

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:03:30Z
- finished_at_utc: 2026-12-23T21:06:38Z
- elapsed: 0h 3m 8s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

CharField.__init__ unconditionally appended MaxLengthValidator(self.max_length), so Value('str')._resolve_output_field() built a broken MaxLengthValidator(None) whose clean() raised TypeError ('>' not supported between int and NoneType).

## Files modified

django/db/models/fields/__init__.py |  3 ++-
 tests/expressions/tests.py          | 16 ++++++++++++++++
 2 files changed, 18 insertions(+), 1 deletion(-)

## Solution implemented

Guarded the validator creation in django/db/models/fields/__init__.py CharField.__init__ with 'if self.max_length is not None:' (mirroring BinaryField precedent). Added test_output_field_does_not_create_broken_validators to tests/expressions/tests.py exercising Value.clean over str, bool, int, float, date/datetime/time/timedelta, Decimal, bytes and UUID values.

## Tests executed and results (official Docker container)

New regression test Ran 1 OK. Red check in container (guard replaced by 'if True'): FAILED (errors=1) with TypeError '>' not supported between instances of 'int' and 'NoneType'; guard restored afterwards. expressions + model_fields Ran 595 OK (skipped=10, expected failures=1).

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

- changes.zip: evidence\django__django-15277\changes.zip (13,701,674 B, 6592 entries, testzip OK)
- fix-only.patch: evidence\django__django-15277\fix-only.patch
- test-output.txt: evidence\django__django-15277\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15277\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15277.
