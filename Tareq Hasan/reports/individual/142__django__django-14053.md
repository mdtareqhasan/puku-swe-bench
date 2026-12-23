# Task Report - django__django-14053

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-22

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14053`
- Task number in assignment: 142 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `179ee13eb37348cd87169a198aec18fedccc8668`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-02-25T23:57:27Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-22T22:44:58Z
- End: 2026-12-22T23:00:02Z
- Total elapsed: 0h 15m 4s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 1/1 passed
- Pass-to-pass status: 31/31 passed
- Lookup upstream fix: no
- Notes: post_process yields each original file once via yield_once guard; staticfiles_tests 153 OK parallel and serial; new test_post_processing_yields_each_file_once

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14053.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# Result Report — django__django-14053

## Task
`HashedFilesMixin.post_process()` yields the same original file multiple times
during the multi-pass post-processing (first pass + up to
`max_post_process_passes` adjustment passes). This breaks collectstatic's
"X copied, Y post-processed" stats and makes subclasses such as WhiteNoise
re-process (compress/upload) the same file repeatedly.

## Base
- Workspace: `workspaces\django__django-14053`
- HEAD: `179ee13eb37348cd87169a198aec18fedccc8668` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14053` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14053:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
Scratch script inside the container (workspace bind-mounted at /testbed) built
a `ManifestStaticFilesStorage` over a.css importing b.css referencing img.png
and collected the generator output:

```
yields: ['a.css', 'a.css', 'b.css', 'img.png', 'a.css', 'b.css', 'a.css', 'b.css']
duplicates: {'a.css': 4, 'b.css': 3}
AssertionError: BUG: duplicate yields
```

Bug confirmed. The script (`repro_14053.py`) was deleted before packaging so
it cannot leak into `changes.zip`.

## Fix
`django/contrib/staticfiles/storage.py` — `HashedFilesMixin.post_process()`
(22 insertions, 3 deletions): a `yield_once()` guard tracks original names in
a `set`; the first pass and all adjustment passes only yield a name the first
time it appears. The multi-pass substitution behaviour itself is unchanged
(`substitutions` is still accumulated across passes, and the max-passes
`RuntimeError` is preserved), so nested references still resolve — only the
duplicate yields to callers are removed.

`tests/staticfiles_tests/test_storage.py` (23 insertions): new
`test_post_processing_yields_each_file_once` on the `TestHashedFiles` mixin
(run via `TestCollectionManifestStorage`): builds the same `paths` mapping
collectstatic uses from the finders, runs `post_process()` on a fresh storage
instance and asserts no original name is yielded more than once.

No existing test was edited to pass; `test_post_processing` and the rest of
the suite pass unchanged.

## Tests (inside container `qwen-django__django-14053`, conda env testbed)
- `python tests/runtests.py staticfiles_tests.test_storage.TestCollectionManifestStorage.test_post_processing_yields_each_file_once -v 2` → ok
- `python tests/runtests.py staticfiles_tests` → Ran 153 tests … OK
- `python tests/runtests.py staticfiles_tests --parallel 1` → Ran 153 tests …
  OK
- Repro script after fix: `yields: ['a.css', 'b.css', 'img.png']`,
  `duplicates: {}` → PASS

Stable revision hashes: storage.py `1c3ec1b19ec9155d48ece00fc9e7bba3`,
test_storage.py `2f3e4e6a101b1ac377f37d3ea4aaf91d`.

## Files changed (git diff --stat, uncommitted per rules)
```
 django/contrib/staticfiles/storage.py   | 22 +++++++++++++++++++---
 tests/staticfiles_tests/test_storage.py | 23 +++++++++++++++++++++++
 2 files changed, 42 insertions(+), 3 deletions(-)
```

## Evidence
- `evidence\django__django-14053\changes.zip` — 13,387,622 bytes, 6,433
  entries, `zipfile.testzip()` OK, 0 suspicious entries, storage.py SHA-256
  matches workspace.
- `evidence\django__django-14053\changes.diff` — host `git diff`.
- `evidence\django__django-14053\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14053\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR, commit, issue discussion,
  gold patch or gold test list consulted.
- Container and image deleted after testing per disk discipline.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14053` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\django__django-14053\result.png
- Evidence ZIP / sandbox ID: evidence\django__django-14053\changes.zip (13,387,622 B; 6,433 entries; zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
