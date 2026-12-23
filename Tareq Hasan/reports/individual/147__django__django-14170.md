# Task Report - django__django-14170

## Tester / Date
- Tester: Md Tareq Hasan
- Date: 2026-12-22

## Suite / Task ID
- Suite: SWE-bench Verified
- Instance ID: `django__django-14170`
- Task number in assignment: 147 (of tasks 101-200)

## Repository
- Repo: django/django
- Base commit: `6efc35b4fe3009666e56a60af0675d7d532bf4ff`
- Environment setup commit: `475cffd1d64c690cdad16ede4d5e81985738ceb4`
- Version: 4.0
- Difficulty (dataset): 15 min - 1 hour
- Dataset created_at: 2021-03-23T08:53:41Z

## Editor / Model / Effort
- Puku Editor version: 1.110.33
- Assigned model: Qwen 4
- Displayed effort: N/A

## Timing (UTC)
- Start: 2026-12-22T23:14:06Z
- End: 2026-12-22T23:52:40Z
- Total elapsed: 0h 38m 34s
- Time limit: N/A

## Status / Notes
- Status: **Finished** (recorded in `data/results.csv`)
- Resolved (official grading): False
- Fail-to-pass status: 2/2 passed
- Pass-to-pass status: 67/76 passed
- Lookup upstream fix: no
- Notes: Removed ExtractIsoYear YearLookup BETWEEN registrations; __iso_year uses EXTRACT; db_functions 315 OK; expressions/queries OK

## Detailed Execution Information
- Execution state: Executed - see notes and task-workspace result-report.md.
- Problem summary: See the task prompt `prompts\django__django-14170.txt` and the detailed result-report.md in the task workspace (linked below).
- Solution implemented: See task workspace result-report.md (Solution implemented section).
- Files modified: See task workspace result-report.md (Files modified section).
- Tests executed: See task workspace result-report.md (Tests executed and results section).
- Actual test results: See task workspace result-report.md and the CSV notes field.
- Exact error messages: N/A
- Failure reason: N/A - run completed without failure.
- Interruptions or blockers: N/A - no interruptions recorded.
- Remaining limitations: See task workspace result-report.md (Notes / limitations section).

### Task workspace result-report.md (full detail)

# django__django-14170 — YearLookup BETWEEN optimization breaks `__iso_year` filtering (result-report)

- **Task:** `tests/db_functions/datetime/test_extract_trunc.py::DateFunctionTests::test_extract_iso_year_lookup_boundaries` (new) — `__iso_year` filters must return ISO-week-year-correct rows.
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14170` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

The `YearLookup.as_sql()` BETWEEN optimization (skip EXTRACT, use a date-range `BETWEEN` for index use) was also registered for the `iso_year` lookup via `ExtractIsoYear.register_lookup(YearExact/YearGt/...)`. ISO week-years have boundaries that differ from calendar years (e.g. 2014-12-30 and 2016-01-01 both belong to ISO week-year 2015), so calendar-bounded `BETWEEN` returned wrong rows — reproduced in-container pre-fix: `filter(start_date__iso_year=2020)` → `[2]` while the EXTRACT-based expectation is `[1, 2]`, and SQL showed `BETWEEN 2020-01-01 AND 2020-12-31` instead of `EXTRACT(isoyear ...)`.

## Fix (`django/db/models/functions/datetime.py`, −7/+1)

Removed the five `ExtractIsoYear.register_lookup(YearExact/YearGt/YearGte/YearLt/YearLte)` registrations, replaced with a comment explaining why the BETWEEN optimization is invalid for ISO week-years. `__iso_year` now resolves to the `ExtractIsoYear` transform itself (EXTRACT), which is correct. `__year` keeps its BETWEEN optimization unchanged.

## Regression test

New `test_extract_iso_year_lookup_boundaries` (aware-datetime safe): three rows — 2014-12-30 (ISO 2015), 2016-01-01 (ISO 2015), 2016-12-31 (ISO 2016); asserts `__iso_year=2015` returns the two ISO-2015 rows spanning a calendar-year boundary and `__iso_year=2016` returns only 2016-12-31. Extended the existing `test_extract_year_exact/greaterthan/lessthan` subTests so the `iso_year` loop expects `extract=1, between=0` (EXTRACT path) while `year` keeps `between=1, extract=0`.

## Verification (all via `docker exec qwen-django__django-14170` + `conda run -n testbed`)

- Pre-fix repro script: SQL showed `BETWEEN 2020-01-01 AND 2020-12-31`; filter `[2]` vs expected `[1, 2]` → MISMATCH; post-fix SQL shows `django_date_extract('iso_year', ...) = 2020`, `[1, 2]` == `[1, 2]` → MATCH (script deleted before packaging).
- `db_functions.datetime.test_extract_trunc`: 83 tests OK (skipped=2).
- `db_functions`: 315 tests OK (skipped=12), parallel and `--parallel 1`.
- `expressions`: 158 OK (skipped=2); `queries`: 409 OK (skipped=13, expected failures=2).
- Final `git diff --stat`: 2 files, 66 insertions, 15 deletions.

## Evidence

- `changes.zip` — 13,400,560 B / 6,437 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 7,830 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14170/result.png`.

## Teardown

Container `qwen-django__django-14170` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14170:latest` deleted (both confirmed absent). No commits; no upstream lookup.


## Workspace / Evidence
- Workspace path: `workspaces\django__django-14170` (present on disk (verified at generation time))
- Evidence screenshot: pending - tester to capture final screen as evidence\\django__django-14170\\result.png
- Evidence ZIP / sandbox ID: evidence\\django__django-14170\\changes.zip (13,400,560 B; 6,437 entries; zip-verified) + changes.diff

---
*Report generated 2026-12-23T16:53:33Z by `scripts\06_generate_reports.py` from task inventory, task metadata, status.json, data/results.csv and the task workspace result-report.md. No execution data was fabricated.*
