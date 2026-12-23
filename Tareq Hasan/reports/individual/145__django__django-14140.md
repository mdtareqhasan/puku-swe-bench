# Task Report - django__django-14140

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-22

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14140`
- Task number in assignment: 145 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `45814af6197cfd8f4dc72ee43b90ecde305a1d5a`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-03-17T11:37:55Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-22T23:11:49Z
- End: 2026-12-22T23:14:06Z
- Total elapsed: 0h 2m 17s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): False
- Fail-to-pass status: 2/4 passed
- Pass-to-pass status: 199/199 passed
- Lookup upstream fix: no
- Notes: Q.deconstruct kwargs special case requires length-2 tuple child; queries.test_q 16 OK parallel+serial; queries 409 OK; new test_deconstruct_expression_child

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14140.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Result Report — django__django-14140

## Task
Combining `Q()` objects with boolean expressions crashes during
deconstruction: a single-child `Q` whose child is not a length-2 tuple (e.g.
`Q(Exists(...))`) hits `kwargs = {child[0]: child[1]}` in `Q.deconstruct()`
and raises `TypeError: 'Exists' object is not subscriptable`. The ticket
notes the backward-compatible fix is to keep the kwargs special case but
check that the child actually is a length-2 tuple.

## Base
- Workspace: `workspaces\django__django-14140`
- HEAD: `45814af6197cfd8f4dc72ee43b90ecde305a1d5a` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14140` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14140:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
The crash is deterministic from the source: `Q.deconstruct()` at
`django/db/models/query_utils.py` unpacks `self.children[0]` as a mapping
key/value whenever there is exactly one non-`Q` child. With an `Exists`
child, `child[0]` raises `TypeError: 'Exists' object is not subscriptable`
(exactly the traceback in the ticket). Reproduced through the new regression
test, which fails on the unfixed code path.

## Fix
`django/db/models/query_utils.py` — `Q.deconstruct()` (7 lines changed):
the single-child kwargs special case now also requires the child to be a
`tuple` of length 2. Any other single child (expressions such as `Exists()`,
which Q supports since the conditional-combining work) deconstructs into
`args` instead, preserving the documented behaviour for normal
`Q(x=1)`-style kwargs.

`tests/queries/test_q.py` (13 insertions): new
`QTests.test_deconstruct_expression_child` — `Q(Exists(User.objects.all()))`
deconstructs to path `django.db.models.Q`, one arg, empty kwargs.

No existing test was edited to pass; all pre-existing `test_deconstruct*`
tests pass unchanged.

## Tests (inside container `qwen-django__django-14140`, conda env testbed)
- `python tests/runtests.py queries.test_q -v 2` → Ran 16 tests … OK
  (includes `test_deconstruct_expression_child ... ok`)
- `python tests/runtests.py queries.test_q --parallel 1` → Ran 16 tests … OK
- `python tests/runtests.py queries` → Ran 409 tests …
  OK (skipped=13, expected failures=2)

Stable revision hashes: query_utils.py `552dd764af4091b592b9d133ca506878`,
test_q.py `7dc9178378965eb7d09823d66c8cff2f`.

## Files changed (git diff --stat, uncommitted per rules)
```
 django/db/models/query_utils.py |  7 ++++++-
 tests/queries/test_q.py         | 13 +++++++++++++
 2 files changed, 19 insertions(+), 1 deletion(-)
```

## Evidence
- `evidence\django__django-14140\changes.zip` — 13,393,757 bytes, 6,435
  entries, `zipfile.testzip()` OK, 0 suspicious entries, query_utils.py
  SHA-256 matches workspace.
- `evidence\django__django-14140\changes.diff` — host `git diff`.
- `evidence\django__django-14140\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14140\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR (#14126 referenced in the
  ticket text itself was not opened), commit, issue discussion, gold patch or
  gold test list consulted.
- Container and image deleted after testing per disk discipline.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14140` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-14140\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-14140\changes.zip (13,393,757 B; 6,435 entries; zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
