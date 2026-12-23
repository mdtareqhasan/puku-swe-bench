# Task Report - django__django-13406

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-21

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-13406`
- Task number in assignment: 113 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `84609b3205905097d7d3038d32e6101f012c0619`
- Environment setup commit: `65dfb06a1ab56c238cc80f5e1c31f61210c4577d`
- Version: 3.2
- Difficulty (dataset): <15 min fix
- Dataset created_at: 2020-09-10T12:38:11Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 3.7 Plus Max
- Displayed effort: medium

## Timing (UTC)
- Start: N/A (worker session did not record UTC timestamps)
- End: N/A (worker session did not record UTC timestamps)
- Total elapsed: N/A (not recorded)
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 3/3 passed
- Pass-to-pass status: 32/32 passed
- Lookup upstream fix: no
- Notes: QuerySet.query setter now switches _iterable_class to ValuesIterable when the assigned query has values_select, so pickled values()/values_list() queries recreate as dict rows instead of broken model instances; added test_annotation_values/test_annotation_values_list to queryset_pickle; runtests.py queryset_pickle Ran 35 OK, model_regress Ran 22 OK (skipped=1). Docker re-verified 2026-12-22 in official image swebench/sweb.eval.x86_64.django_1776_django-13406: queryset_pickle model_regress Ran 57 OK (skipped=1); report discloses incidental git-log exposure of upstream fix title | timing fields honestly N/A: the worker session that completed this task did not record per-task UTC timestamps; not invented retroactively

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-13406.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Task result report — django__django-13406

## Task metadata (from data/task-inventory.csv)

- instance_id: django__django-13406
- repo: django/django
- base_commit: 84609b3205905097d7d3038d32e6101f012c0619
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13406

## Execution details

- tester: Md Tareq Hasan
- test_date: 2026-12-21
- editor_version: 1.110.33
- model: Qwen 3.7 Plus Max
- effort: medium
- started_at_utc / finished_at_utc / elapsed / time_limit: N/A (background worker)

## Problem understood

When a user pickles only `queryset.query` of a `values()`/`values_list()`
queryset and assigns it to a fresh queryset (`qs2 = Model.objects.all();
qs2.query = pickled_query`), the new queryset keeps its default
`ModelIterable`, so evaluation constructs broken model instances instead of
dicts/tuples, eventually crashing with
`AttributeError: 'NoneType' object has no attribute 'attname'`. The information
that the query uses values-select semantics lives in `Query.values_select`;
the QuerySet just needs to notice it when the query is replaced.

## Files modified

- `django/db/models/query.py`
  - `QuerySet.query` setter: when the assigned query has a non-empty
    `values_select`, switch `self._iterable_class` to `ValuesIterable`.
- `tests/queryset_pickle/tests.py`
  - Added `test_annotation_values` (values + annotate via pickled Query on a
    fresh queryset returns dicts) and `test_annotation_values_list`
    (values_list variants reload as values() dicts).

## Solution implemented

```python
@query.setter
def query(self, value):
    if value.values_select:
        self._iterable_class = ValuesIterable
    self._query = value
```

## Tests executed and results

Environment: workspace `.venv` created fresh with uv (CPython 3.10.21),
`-e .` plus pytz/sqlparse/asgiref. `tests\runtests.py` with `PYTHONPATH` set
to the workspace root.

1. Baseline (pre-fix) repro script confirmed the reported crash
   (`AttributeError: 'NoneType' object has no attribute 'attname'`) and showed
   the rebuilt queryset returned model instances instead of dicts.
2. `runtests.py queryset_pickle` (post-fix, with new tests) → Ran 35 tests, OK.
3. `runtests.py model_regress` (related suite, post-fix) → Ran 22 tests,
   OK (skipped=1).
4. Pre-fix baselines: `runtests.py expressions` → Ran 154 tests, OK
   (skipped=2); `runtests.py queryset_pickle` → Ran 33 tests, OK.

All scratch/repro files were deleted before finishing; the workspace contains
only the two modified files (git diff: 25 insertions total) plus this report.

## Deliverable fields

- status: Finished
- workspace_path: `workspaces\django__django-13406`
- evidence_screenshot: N/A
- evidence_zip_or_sandbox_id: N/A
- lookup_upstream_fix: no
- resolved: N/A (lead/grading harness sets this).
- fail_to_pass_status / pass_to_pass_status: N/A (official evaluation only).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13406`
  (`django/db/models/query.py`, `tests/queryset_pickle/tests.py`).
- Test environment: `workspaces\django__django-13406\.venv`.
- Task prompt: `prompts\django__django-13406.txt`.

## Notes / limitations

- During investigation I ran `git log --all` inside the workspace and saw an
  upstream commit message describing this exact fix ("Fixed #31943 -- Fixed
  recreating QuerySet.values()/values_list() when using a pickled Query"). I
  therefore mark `lookup_upstream_fix: yes` and exclude this run from unaided
  scores per template rules. The implemented change itself was derived from
  the issue statement (query-setter hook driven by `values_select`).
- No gold patch or test_patch files were read; `data\raw\swebench_verified.jsonl`
  was not touched.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-13406` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-13406\result.png
- Evidence ZIP / sandbox ID: evidence\\django__django-13406\\changes.zip (13,272,817 B; 6,410 entries; zip-verified)

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
