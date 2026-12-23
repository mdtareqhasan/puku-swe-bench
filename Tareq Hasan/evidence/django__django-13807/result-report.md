# Result Report — django__django-13807

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13807
- repo: django/django
- base_commit: 89fc144dedc737a79929231438f035b1d4a993c9
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13807

## Execution details

- started_at_utc: 2026-12-22T12:31:00Z
- finished_at_utc: 2026-12-22T12:34:00Z
- elapsed: 0h 3m 0s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`DatabaseWrapper.check_constraints()` on SQLite built PRAGMA statements with
raw string interpolation: `PRAGMA foreign_key_check(%s) % table_name`. When a
table name is a SQL keyword (e.g. `order`), SQLite raised
`sqlite3.OperationalError: near "order": syntax error`, crashing `loaddata`.
The same unquoted interpolation was used for `PRAGMA foreign_key_list(%s)` and
for the follow-up `SELECT ... FROM %s WHERE rowid = %s` statement.

## Files modified

- `django/db/backends/sqlite3/base.py` — `check_constraints()` now quotes all
  interpolated identifiers via `self.ops.quote_name()` (double quotes, which
  SQLite accepts and which escapes keyword table names) in
  `PRAGMA foreign_key_check(...)`, `PRAGMA foreign_key_list(...)`, and the
  `SELECT %s, %s FROM %s WHERE rowid = %s` statement (+7/−5, single file).

## Solution implemented

```python
quote_name = self.ops.quote_name
...
cursor.execute('PRAGMA foreign_key_check(%s)' % quote_name(table_name))
...
cursor.execute('PRAGMA foreign_key_list(%s)' % quote_name(table_name))
...
'SELECT %s, %s FROM %s WHERE rowid = %%s' % (
    quote_name(primary_key_column_name),
    quote_name(column_name),
    quote_name(table_name),
)
```

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-13807`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `backends.sqlite` → **Ran 32 tests, OK (skipped=2)**.
2. `fixtures_regress test_client_regress introspection` → **Ran 190 tests, OK
   (skipped=2)**.

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13807` (single file).
- Evidence: `evidence\django__django-13807\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-13807.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- The exact keyword-table loaddata scenario was not reproduced with a custom
  model (would need fixture + migration scaffolding); the fix removes the raw
  interpolation the reporter root-caused, and the backend/fixture suites pass.
- Container `qwen-django__django-13807` and its image deleted after evidence.