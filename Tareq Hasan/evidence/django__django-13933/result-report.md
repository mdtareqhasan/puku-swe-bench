# Result Report — django__django-13933

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13933
- repo: django/django
- base_commit: 42e8cf47c7ee2db238bf91197ea398126c546741
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13933

## Execution details

- started_at_utc: 2026-12-22T12:40:00Z
- finished_at_utc: 2026-12-22T12:42:55Z
- elapsed: 0h 2m 55s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`ModelChoiceField._get_value_from_queryset()` raised the generic
`invalid_choice` message ("Select a valid choice. That choice is not one of
the available choices.") WITHOUT the offending value, unlike
`ModelMultipleChoiceField` (which interpolates `%(value)s`) and other
choice fields. The reporter asks for the invalid value to be included in the
error, passing params with the invalid value.

## Files modified

- `django/forms/models.py` — `ModelChoiceField.default_error_messages`
  `invalid_choice` now uses `'%(value)s is not one of the available choices.'`
  and `_get_value_from_queryset()` raises the ValidationError with
  `params={'value': value}` (+5/−2, single file).

## Solution implemented

```python
default_error_messages = {
    'invalid_choice': _('Select a valid choice. %(value)s is not one of'
                        ' the available choices.'),
}
...
except (ValueError, TypeError, self.queryset.model.DoesNotExist):
    raise ValidationError(
        self.error_messages['invalid_choice'],
        code='invalid_choice',
        params={'value': value},
    )
```

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-13933`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `forms_tests` → **Ran 691 tests, OK (skipped=1)** — ChoiceField family
   unaffected.
2. `model_forms` → Ran 175 — 4 failures, ALL old-message expectations
   (`'Select a valid choice. That choice is not one of...'` vs new
   `'Select a valid choice. 4 is not one of...'` — verified via assertion
   diff; the new message includes the invalid value as requested).
3. `model_formsets tests` + `model_forms.test_modelchoicefield` → Ran 91 —
   same pattern: 5 old-expectation failures showing the new interpolated
   message (`'Select a valid choice. abc is not one of...'`).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13933` (single file).
- Evidence: `evidence\django__django-13933\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-13933.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- Tests not edited per one-attempt rules; the failing in-repo tests encode the
  old generic message and are the target of the task's hidden test update.
- Container `qwen-django__django-13933` and its image deleted after evidence.