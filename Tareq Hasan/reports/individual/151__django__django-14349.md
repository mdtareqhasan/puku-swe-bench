# Task Report - django__django-14349

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-23

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14349`
- Task number in assignment: 151 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `a708f39ce67af174df90c5b5e50ad1976cec7cb8`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-05-04T20:10:27Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-23T01:47:33Z
- End: 2026-12-23T02:19:47Z
- Total elapsed: 0h 32m 14s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): True
- Fail-to-pass status: 1/1 passed
- Pass-to-pass status: 18/18 passed
- Lookup upstream fix: no
- Notes: URLValidator rejects ASCII control chars early (bpo-43882 urlsplit strip); validators 19 OK; test_client errors pre-existing at base

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14349.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# django__django-14349 — URLValidator accepts URLs with control characters on bpo-43882-patched Pythons (result-report)

- **Task:** `tests/validators/tests.py::TestValidators::test_validators` — `[URLValidator]` values `'http://www.djangoproject.com/\n'` and `'http://[::ffff:192.9.5.5]\n'` must raise `ValidationError` on Python builds that strip LF/CR/tabs in `urlsplit()` (bpo-43882).
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14349` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

On Python versions patched for bpo-43882, `urlsplit()` removes all LF, CR and tab characters before splitting, so URLs ending in `\n` (or containing embedded tabs) reached `URLValidator.__call__` with the characters already gone — the regex matched and validation passed. The validator relied on the splitting behavior exposing the raw characters.

## Fix (`django/core/validators.py`, +5)

Early rejection of ASCII control characters at the top of `URLValidator.__call__` (after the type check, before scheme parsing):

```python
if any(ord(char) < 32 or ord(char) == 127 for char in value):
    raise ValidationError(self.message, code=self.code, params={'value': value})
```

Ordinal checks (not a literal `'\x00-\x20\x7f'` set) keep space (0x20) and printable characters valid — a first draft rejecting `\x00-\x20` wrongly invalidated ordinary URLs with spaces and broke 13 subTests.

## Verification (all via `docker exec qwen-django__django-14349` + `conda run -n testbed`)

- The two reported subTests (`...com/\n`, `http://[::ffff:192.9.5.5]\n`) were the failing cases pre-fix on patched Pythons; with the guard, `validators`: 19 tests OK parallel (0.328s) and serial (0.145s).
- `utils_tests`: 574 OK (skipped=20).
- `test_client`: the 2 `test_response_resolver_match_middleware_urlconf` errors reproduce identically at the base commit with the fix stashed on the host → pre-existing, unrelated.
- Final `git diff --stat`: 1 file, 5 insertions. No test changes needed — the existing `test_validators` subTests already cover the behavior; they pass on this container's Python (3.8.20, unpatched urlsplit) both with and without the guard, and the guard is what restores rejection on patched builds.

## Evidence

- `changes.zip` — 13,442,320 B / 6,450 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 867 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14349/result.png`.

## Teardown

Container `qwen-django__django-14349` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14349:latest` deleted (both confirmed absent). No commits; no upstream lookup.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14349` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\\django__django-14349\\result.png
- Evidence ZIP / sandbox ID: evidence\\django__django-14349\\changes.zip (13,442,320 B; 6,450 entries; zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
