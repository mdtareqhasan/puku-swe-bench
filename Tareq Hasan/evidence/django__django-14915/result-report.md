# Result Report — django__django-14915

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14915
- repo: django/django
- base_commit: 903aaa35e5ceaa33bfc9b19b7f6da65ce5a91dd4
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14915

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T19:16:00Z
- finished_at_utc: 2026-12-23T19:21:30Z
- elapsed: 0h 5m 30s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

ModelChoiceIteratorValue defined __eq__ but no __hash__, so Python set __hash__ to None and instances were unhashable. Widget create_option overrides that use the choice value as a dict key (e.g. self.show_fields[value]) raised TypeError: unhashable type: 'ModelChoiceIteratorValue'.

## Files modified

django/forms/models.py                     | 3 +++
 tests/model_forms/test_modelchoicefield.py | 8 +++++++-
 2 files changed, 10 insertions(+), 1 deletion(-)

## Solution implemented

Added __hash__ returning hash(self.value) to ModelChoiceIteratorValue in django/forms/models.py, keeping equality semantics (__eq__ compares against other's .value). Added test_choice_value_hash to tests/model_forms/test_modelchoicefield.py verifying equal values hash equally even with different instances and different values hash differently.

## Tests executed and results (official Docker container)

model_forms.test_modelchoicefield Ran 24 OK; full model_forms suite Ran 177 OK. Red-green proven in-container: deleting __hash__ made test_choice_value_hash error with unhashable type; restoring it passed.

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

- changes.zip: evidence\django__django-14915\changes.zip (13,477,128 B, 6526 entries, testzip OK)
- fix-only.patch: evidence\django__django-14915\fix-only.patch
- test-output.txt: evidence\django__django-14915\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14915\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14915.
