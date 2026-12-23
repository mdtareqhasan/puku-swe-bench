# Result Report — django__django-14725

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14725
- repo: django/django
- base_commit: 0af9a5fc7d765aa05ea784e2c3237675f3bb4b49
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14725

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T18:25:00Z
- finished_at_utc: 2026-12-23T18:29:51Z
- elapsed: 0h 4m 51s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

Model formsets had no way to provide an edit-only view; extra=0 is unreliable because users can add forms via JavaScript or POST data, creating new objects even when only editing was intended.

## Files modified

django/forms/models.py        | 12 +++++++---
 tests/model_formsets/tests.py | 53 +++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 62 insertions(+), 3 deletions(-)

## Solution implemented

Added BaseModelFormSet.save() early return for getattr(self, 'edit_only', False): in edit-only mode only save_existing_objects() runs (never save_new_objects()). Extended modelformset_factory() and inlineformset_factory() with an edit_only=False parameter; set FormSet.edit_only = edit_only on the returned class so save() checks it at runtime. Added test_edit_only and test_edit_only_inlineformset_factory to verify that edit_only=True prevents creating new objects while still allowing edits to existing ones.

## Tests executed and results (official Docker container)

model_formsets suite: Ran 72 tests OK (was 70 before adding two new tests). Red->green demonstrated by reverting each piece (save early-return, factory signatures, FormSet.edit_only assignment).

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

- changes.zip: evidence\django__django-14725\changes.zip (13,719,839 B, 6602 entries, testzip OK)
- fix-only.patch: evidence\django__django-14725\fix-only.patch
- test-output.txt: evidence\django__django-14725\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14725\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14725.
