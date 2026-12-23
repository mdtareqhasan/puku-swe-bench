# Result Report — django__django-15467

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15467
- repo: django/django
- base_commit: e0442a628eb480eac6a7888aed5a86f83499e299
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15467

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T21:55:00Z
- finished_at_utc: 2026-12-23T21:58:19Z
- elapsed: 0h 3m 19s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

ModelAdmin.formfield_for_foreignkey unconditionally set kwargs['empty_label'] = _('None') for radio_fields ForeignKey columns, discarding any empty_label supplied by formfield_overrides or by a custom formfield_for_foreignkey in kwargs.

## Files modified

django/contrib/admin/options.py |  4 +++-
 tests/admin_widgets/tests.py    | 12 ++++++++++++
 2 files changed, 15 insertions(+), 1 deletion(-)

## Solution implemented

Changed django/contrib/admin/options.py to respect an existing empty_label in kwargs: kwargs['empty_label'] = (kwargs.get('empty_label', _('None')) if db_field.blank else None). Added test_radio_fields_foreignkey_formfield_overrides_empty_label to tests/admin_widgets/tests.py asserting a formfield_overrides-provided 'Custom empty label' survives; widened the django.db.models import with ForeignKey.

## Tests executed and results (official Docker container)

New test + existing test_radio_fields_ForeignKey Ran 2 OK. Red check in container (unconditional assignment restored): FAILED with AssertionError 'None' != 'Custom empty label'; source restored afterwards (grep confirmed kwargs.get). admin_widgets + admin_filters Ran 133 OK (skipped=14); admin_widgets + admin_filters + admin_changelist + admin_views Ran 639 OK (skipped=52).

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

- changes.zip: evidence\django__django-15467\changes.zip (13,660,745 B, 6609 entries, testzip OK)
- fix-only.patch: evidence\django__django-15467\fix-only.patch
- test-output.txt: evidence\django__django-15467\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15467\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15467.
