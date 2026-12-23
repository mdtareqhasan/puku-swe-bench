# Task Report - django__django-14787

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-23

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14787`
- Task number in assignment: 170 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `004b4620f6f4ad87261e149898940f2dcd5757ef`
- Environment setup commit: `647480166bfe7532e8c471fef0146e3a17e6c0c9`
- Version: 4.1
- Difficulty (dataset): <15 min fix
- Dataset created_at: 2021-08-23T12:59:59Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-23T18:48:00Z
- End: 2026-12-23T18:58:30Z
- Total elapsed: 0h 10m 30s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 1/1 passed
- Pass-to-pass status: 20/20 passed
- Lookup upstream fix: no
- Notes: Verified in official image container qwen-django__django-14787.

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14787.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Result Report — django__django-14787

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14787
- repo: django/django
- base_commit: 004b4620f6f4ad87261e149898940f2dcd5757ef
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14787

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T18:48:00Z
- finished_at_utc: 2026-12-23T18:58:30Z
- elapsed: 0h 10m 30s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

method_decorator() bound the instance method with bare functools.partial(), which has no __name__/__module__ attributes. Any decorator that applies @wraps(func) (e.g. a logging wrapper reading func.__name__) raised AttributeError: 'functools.partial' object has no attribute '__name__'. Regression of f434f5b8.

## Files modified

django/utils/decorators.py |  2 +-
 tests/decorators/tests.py  | 23 +++++++++++++++++++++++
 2 files changed, 24 insertions(+), 1 deletion(-)

## Solution implemented

In django/utils/decorators.py _multi_decorate, wrapped the partial in functools.wraps(method): bound_method = wraps(method)(partial(method.__get__(self, type(self)))). The wrapper function carries __name__, __module__ and other WRAPPER_ASSIGNMENTS from the original method so downstream @wraps-based decorators see real function attributes. Added test_wrapper_assignments to MethodDecoratorTests verifying __name__ == 'method' and non-empty __module__ are visible inside a @wraps-based decorator applied via method_decorator().

## Tests executed and results (official Docker container)

decorators suite Ran 21 OK; decorators.tests.MethodDecoratorTests Ran 11 OK (includes new test_wrapper_assignments). Verified inside official container qwen-django__django-14787.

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

- changes.zip: evidence\django__django-14787\changes.zip (13,488,633 B, 6540 entries, testzip OK)
- fix-only.patch: evidence\django__django-14787\fix-only.patch
- test-output.txt: evidence\django__django-14787\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14787\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14787.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14787` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-14787\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-14787\changes.zip (13,488,633 B; 6540 entries; zip-verified) + fix-only.patch

---
*Report generated 2026-12-23T16:53:34Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
