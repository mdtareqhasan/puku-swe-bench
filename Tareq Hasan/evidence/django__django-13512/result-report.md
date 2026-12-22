# Task result report — django__django-13512

| Field | Value |
|---|---|
| instance_id | django__django-13512 |
| repo | django/django |
| base_commit | b79088306513d5ed76d31ac40ab3c15f8589446ea |
| tester | Md Tareq Hasan |
| test_date | 2026-12-21 |
| editor_version | 1.110.33 |
| model | Qwen 3.7 Plus Max |
| effort | medium |
| status | Finished |
| started_at_utc | N/A |
| finished_at_utc | N/A |
| elapsed | N/A |
| time_limit | N/A |
| workspace_path | workspaces\django__django-13512 |
| evidence_screenshot | N/A |
| evidence_zip_or_sandbox_id | N/A |
| lookup_upstream_fix | no |
| resolved | N/A (lead grading only) |
| fail_to_pass_status | N/A (official evaluation only) |
| pass_to_pass_status | N/A (official evaluation only) |
| error_message | N/A |

## Problem

The admin did not display unicode characters (e.g. Chinese) stored in JSONFields
properly: values were serialized with `json.dumps` default ASCII encoding, so
they appeared as `\uXXXX` escapes.

## Fix

Passed `ensure_ascii=False` wherever JSONField values are serialized for form
display / admin rendering, so non-ASCII characters are preserved as-is:

- `django/forms/fields.py` — `JSONField.prepare_value()` and
  `JSONField.has_changed()`.
- `django/db/models/fields/json.py` — `JSONField.get_prep_value()` (also used
  by admin's `display_for_field` for readonly JSONField display).

## Tests

Environment: created `.venv` with uv (Python 3.10.21), `uv pip install -e .`
(installed django 3.2.dev, asgiref, sqlparse, typing-extensions).

Commands (from `workspaces\django__django-13512`, `PYTHONPATH` set to workspace root):

1. `tests\runtests.py forms_tests.field_tests.test_jsonfield`
   → Ran 12 tests — OK (all pass with the fix).
2. `tests\runtests.py admin_utils`
   → Ran 36 tests — OK (includes `test_json_display_for_field`, JSONField admin
   readonly display).
3. `tests\runtests.py utils_tests.test_html` (closely related suite)
   → Ran 16 tests — FAILED (failures=1): `test_strip_tags` subtest with a
   long `'>'` value. Verified pre-existing: `git stash` back to base commit and
   running `utils_tests.test_html.TestUtilsHtml.test_strip_tags` also FAILED.
   Unrelated to this change (HTML tag stripping vs Python stdlib behavior).

## Notes

- No scratch/repro files remain in the workspace.
- Changes verified via `git status`: only `django/db/models/fields/json.py` and
  `django/forms/fields.py` modified.