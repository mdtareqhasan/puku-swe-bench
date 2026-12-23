# Result Report — django__django-14034

## Task
`MultiValueField` ignores a required value of a sub field: with
`require_all_fields=False` and `required=False`, submitting empty values for
all sub fields made `form.is_valid()` return `True` even though one sub field
was `required=True`. Expected: invalid with an 'incomplete' style error.

## Base
- Workspace: `workspaces\django__django-14034`
- HEAD: `db1fc5cd3c5d36cdb5d0fe4404efd6623dd3e8fb` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14034` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14034:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
Scratch script inside the container (ticket example: two CharFields,
`require_all_fields=False`, `required=False`, one sub field required):
`is_valid: True` — bug confirmed. Script deleted before packaging.

## Fix
`django/forms/fields.py` — `MultiValueField.clean()` (8 lines changed):
the early `return self.compress([])` for fully empty input now only fires
when `self.require_all_fields` or the value is falsy. With
`require_all_fields=False` and a list of (empty) values, execution falls
through to the per-field loop, where a `required` sub field contributes its
'incomplete' error. This keeps the documented behaviours of
`test_multivalue_optional_subfields` (optional MultiValueField +
require_all_fields=False still compresses `''`/`None`/`[]` to the empty
result) while fixing the ticket case.

`tests/forms_tests/tests/test_forms.py` (31 insertions, 3 deletions):
- New `FormsTestCase.test_multivalue_required_subfield_empty_value` reproduces
  the ticket: `MFForm({'mf_0': '', 'mf_1': ''})` must be invalid with
  `{'mf': ['Enter a complete value.']}`. Uses the ticket's MultiWidget setup.
- Added `MultiWidget` to the `django.forms` import list.

No existing test was edited to pass; the pre-existing
`test_multivalue_optional_subfields` passes unchanged.

## Tests (inside container `qwen-django__django-14034`, conda env testbed)
- `python tests/runtests.py forms_tests.tests.test_forms.FormsTestCase.test_multivalue_required_subfield_empty_value -v 2` → ok
- `python tests/runtests.py forms_tests` → Ran 697 tests … OK (skipped=1)
- `python tests/runtests.py forms_tests --parallel 1` → Ran 697 tests …
  OK (skipped=1)
- Repro script after fix: `is_valid: False`, errors
  `mf: Enter a complete value.` → PASS

Note: many intermediate fix variants were tried in this session because the
empty-value short-circuit interacts with the documented optional-field
behaviour; the final variant above is the one with recorded passing runs
(md5 `2ef0925a07eee12695edad98755d3da1` for fields.py,
`8933c54b4afcddf8b2c6328edf772bc5` for test_forms.py).

## Files changed (git diff --stat, uncommitted per rules)
```
 django/forms/fields.py                |  8 +++++++-
 tests/forms_tests/tests/test_forms.py | 31 ++++++++++++++++++++++++++++---
 2 files changed, 35 insertions(+), 4 deletions(-)
```

## Evidence
- `evidence\django__django-14034\changes.zip` — 13,509,857 bytes, 6,478
  entries, `zipfile.testzip()` OK, 0 suspicious entries, fields.py SHA-256
  matches workspace.
- `evidence\django__django-14034\changes.diff` — 3,477 bytes.
- `evidence\django__django-14034\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14034\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR, commit, issue discussion,
  gold patch or gold test list consulted.
- Container and image deleted after testing per disk discipline.