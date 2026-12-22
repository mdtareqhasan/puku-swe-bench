# Result Report — django__django-13158

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13158
- repo: django/django
- base_commit: 7af8f4127397279d19ef7c7899e93018274e2f9b
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13158

## Execution details

- started_at_utc: 2026-12-22T00:50Z (approx.; resumed a timed-out worker's partial edit)
- finished_at_utc: 2026-12-22T01:25Z (approx.)
- elapsed: N/A
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`QuerySet.none()` (which calls `query.set_empty()`, adding a `NothingNode`
predicate) applied to a combined queryset (result of `union()`,
`intersection()`, `difference()`) had no effect: the empty marker was simply
ignored when the query was compiled via `get_combinator_sql()`, so e.g. a
`ModelMultipleChoiceField` with an `.none()`-ed union queryset treated an empty
form submission as "select all matching objects" instead of selecting nothing.
A plain OR-filtered queryset correctly returned nothing in that scenario, so
the behavior was inconsistent.

## Files modified

- `django/db/models/sql/compiler.py` — one file; two added lines in
  `SQLCompiler.get_combinator_sql()`:
  ```python
  if self.query.is_empty():
      raise EmptyResultSet
  ```
  (The partial edit left by the previous timed-out worker was assessed, found
  correct and minimal, and kept as-is. Its stray `repro13158.py` scratch file
  was deleted.)

## Solution implemented

At the start of `get_combinator_sql()`, if the outer combined query is empty
(`NothingNode` in its WHERE, i.e. produced by `none()`), raise
`EmptyResultSet`. Existing callers (e.g. `QuerySet.count()`/`get_aggregation`,
`__iter__`) already handle `EmptyResultSet` by returning zero rows, so
`none()` on a combined queryset now yields an empty result set consistently
with `none()` on ordinary querysets. No other files changed; `git status`
shows only this modification.

## Tests executed and results

Environment: system Python 3.15 incompatible with Django 3.2. Existing uv venv
`.venv` (CPython 3.10.21, Django 3.2 alpha from the checkout) in the task
workspace; deps asgiref/sqlparse/pytz already installed. Tests via
`tests\runtests.py` with PYTHONPATH set to the workspace root.

1. Manual repro (sqlite in-memory, DiscoverRunner setup): with the fix,
   `union(...).none()` → `count() == 0`, `list() == []`; a
   `ModelMultipleChoiceField` bound with that queryset and an empty submission
   is valid with `cleaned_data` = empty queryset (matches the issue's expected
   OR-query behavior).
2. After fix: `runtests.py queries.test_qs_combinators filtered_relation` →
   **Ran 65 tests, OK (skipped=3)**.
3. After fix: `runtests.py model_fields model_forms` → **Ran 569 tests, OK
   (skipped=54)**.
4. After fix: `runtests.py queries.test_qs_combinators filtered_relation
   model_forms` → **Ran 239 tests, OK (skipped=4)**.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench test patch not available; not fetched).
- pass_to_pass_status: All in-repo related suites above pass.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13158` (single file,
  2 added lines).
- Test environment: `workspaces\django__django-13158\.venv`.
- Task prompt: `prompts\django__django-13158.txt`.
- Terminal transcripts of all runs retained in the chat session.

## Notes / limitations

- The partial compiler edit came from the previous (timed-out) worker; it was
  reviewed against the issue and kept unchanged. No gold patch or upstream fix
  consulted.
- Official F2P tests not run (fetching them would violate task rules).
- SQLite backend only; other DB backends not exercised.
- Note: an ordered union under `.count()` still raises the pre-existing
  DatabaseError about ORDER BY in compound subqueries (unrelated to this fix;
  occurs at base commit too).