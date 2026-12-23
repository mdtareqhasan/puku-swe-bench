# Result Report — django__django-14608

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14608
- repo: django/django
- base_commit: 7f33c1e22dbc34a7afae7967783725b10f1f13b1
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14608

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T17:36:30Z
- finished_at_utc: 2026-12-23T17:41:23Z
- elapsed: 0h 4m 53s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

FormSet non-form errors (from ValidationError raised during full_clean or clean) were built with the plain error_class, so their ErrorList rendered as 'errorlist' without the 'nonform' CSS class. Forms already mark non-field errors with error_class='nonfield'; FormSets had no equivalent 'nonform' marker, so custom ErrorLists could not distinguish formset-level errors.

## Files modified

django/forms/formsets.py                 | 6 ++++--
 tests/forms_tests/tests/test_formsets.py | 3 +++
 2 files changed, 7 insertions(+), 2 deletions(-)

## Solution implemented

In BaseFormSet.full_clean() both instantiations of self.error_class now pass error_class='nonform': the initial empty assignment in full_clean and the one in the except ValidationError handler, mirroring how Form.add_system_error/non-field errors use 'nonfield'. Extended test_non_form_errors to assert the ErrorList carries error_class 'errorlist nonform'.

## Tests executed and results (official Docker container)

forms_tests suite: Ran 693 tests OK (skipped=1), including the extended test_non_form_errors asserting error_class == 'errorlist nonform'.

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

- changes.zip: evidence\django__django-14608\changes.zip (13,499,482 B, 6486 entries, testzip OK)
- fix-only.patch: evidence\django__django-14608\fix-only.patch
- test-output.txt: evidence\django__django-14608\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14608\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14608.
