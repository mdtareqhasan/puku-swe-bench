# Task Report - django__django-13964

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-22

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-13964`
- Task number in assignment: 137 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `f39634ff229887bf7790c069d0c411b38494ca38`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-02-02T17:07:43Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-22T12:44:00Z
- End: 2026-12-22T12:47:43Z
- Total elapsed: 0h 3m 43s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 1/1 passed
- Pass-to-pass status: 36/36 passed
- Lookup upstream fix: no
- Notes: forward FK assignment refreshes empty-string pk attname from related object; model_fields 420 OK, model_inheritance*+delete 133 OK, model_formsets_regress 22 OK

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-13964.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Result Report — django__django-13964

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13964
- repo: django/django
- base_commit: f39634ff229887bf7790c069d0c411b38494ca38
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13964

## Execution details

- started_at_utc: 2026-12-22T12:44:00Z
- finished_at_utc: 2026-12-22T12:47:43Z
- elapsed: 0h 3m 43s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

When a child model's FK is assigned an unsaved related instance whose primary
key is set AFTER the assignment (common with non-numeric/CharField pks:
`order.product = Product(); order.product.sku = 'foo'; order.product.save();
order.save()`), the child's `product_id` was populated from the related
instance at ASSIGNMENT time (empty string for a fresh CharField pk) and never
refreshed at save time, because `Model._save_table()` only refreshed the FK
attname when `getattr(self, field.attname) is None`. An empty-string attname
kept the stale empty value, so `order.save()` persisted `product_id=''` —
silent data loss (the FK violation only surfaced at transaction commit).

## Files modified

- `django/db/models/base.py` — in `_save_table()`, the "use pk from related
  object if it has been saved after an assignment" branch now also refreshes
  when the attname is an empty string (`in (None, '')`) instead of only
  `is None` (+4/−2, single file).

## Solution implemented

```python
elif getattr(self, field.attname) in (None, ''):
    # Use pk from related object if it has been saved after
    # an assignment. An empty-string attname (possible for a
    # CharField pk on the related model) is refreshed the same
    # way, preventing silent data loss.
    setattr(self, field.attname, obj.pk)
```

`obj` here is the cached related instance (set at assignment by
`ForwardManyToOneDescriptor.__set__`), whose pk is correct after the related
object was saved with the late-set CharField pk.

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-13964`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `model_fields` → **Ran 420 tests, OK (skipped=10)**.
2. `model_inheritance model_inheritance_regress delete` → **Ran 133 tests, OK
   (skipped=1, expected failures=1)**.
3. `model_formsets_regress` → **Ran 22 tests, OK**.

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13964` (single file).
- Evidence: `evidence\django__django-13964\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-13964.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- The exact scenario from the report was traced through the code paths
  (assignment-time copy vs save-time refresh); the fix extends the existing
  save-time refresh to empty-string attnames.
- Container `qwen-django__django-13964` and its image deleted after evidence.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-13964` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-13964\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-13964\changes.zip (zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
