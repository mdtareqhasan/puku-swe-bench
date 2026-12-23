# Task Report - django__django-14725

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-23

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14725`
- Task number in assignment: 166 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `0af9a5fc7d765aa05ea784e2c3237675f3bb4b49`
- Environment setup commit: `647480166bfe7532e8c471fef0146e3a17e6c0c9`
- Version: 4.1
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-08-01T21:24:36Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-23T18:25:00Z
- End: 2026-12-23T18:29:51Z
- Total elapsed: 0h 4m 51s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 3/3 passed
- Pass-to-pass status: 64/64 passed
- Lookup upstream fix: no
- Notes: Verified in official image container qwen-django__django-14725.

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14725.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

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


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14725` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-14725\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-14725\changes.zip (13,719,839 B; 6602 entries; zip-verified) + fix-only.patch

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
