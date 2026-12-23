# Result Report — django__django-13741

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13741
- repo: django/django
- base_commit: d746f28949c009251a8741ba03d156964050717f
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13741

## Execution details

- started_at_utc: 2026-12-22T11:25:56Z
- finished_at_utc: 2026-12-22T11:26:47Z
- elapsed: 0h 0m 51s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`ReadOnlyPasswordHashField` (used by `UserChangeForm` to display the password
hash) relied on a custom `clean_password()` method in every form to prevent
accidental password changes. The base `forms.Field` now supports a `disabled`
argument that ignores submitted values in favor of initial data — setting
`disabled=True` by default on this field removes the pitfall of using the
field without implementing `clean_password`.

## Files modified

- `django/contrib/auth/forms.py` — `ReadOnlyPasswordHashField.__init__` now
  does `kwargs.setdefault("disabled", True)` before calling super (1 line
  added).

## Solution implemented

```python
def __init__(self, *args, **kwargs):
    kwargs.setdefault("required", False)
    kwargs.setdefault("disabled", True)
    super().__init__(*args, **kwargs)
```

The field's existing `bound_data()`/`has_changed()` overrides already return
the initial value, so behavior is consistent; the `disabled` attribute also
renders the widget's input disabled in HTML, matching the field's read-only
intent.

## Tests executed and results

Environment: uv venv `.venv` (CPython 3.10.21), editable Django + era deps.
Tests via `tests\runtests.py`, PYTHONPATH = workspace root.

1. `runtests.py auth_tests.test_forms` → **Ran 83 tests, OK**.
2. `runtests.py auth_tests.test_checks auth_tests.test_views` →
   **Ran 117 tests, OK**.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench grading runs separately).
- pass_to_pass_status: in-repo auth suites above pass.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13741` (single file,
  +1 line).
- Task prompt: `prompts\django__django-13741.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- `UserChangeForm.clean_password()` was intentionally left in place (removing
  it would be a separate behavioral change beyond this request).
