# Task Report - django__django-14034

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-22

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14034`
- Task number in assignment: 141 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `db1fc5cd3c5d36cdb5d0fe4404efd6623dd3e8fb`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-02-22T19:32:50Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-22T21:55:22Z
- End: 2026-12-22T22:44:29Z
- Total elapsed: 0h 49m 7s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): False
- Fail-to-pass status: 0/1 passed
- Pass-to-pass status: 12/12 passed
- Lookup upstream fix: no
- Notes: MultiValueField.clean no longer compresses away list input with require_all_fields=False; forms_tests 697 OK (skipped=1) parallel and serial; new test_multivalue_required_subfield_empty_value

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14034.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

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


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14034` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-14034\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-14034\changes.zip (13,509,857 B; 6,478 entries; zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
