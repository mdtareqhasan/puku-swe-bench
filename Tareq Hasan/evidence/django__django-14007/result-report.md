# Result Report — django__django-14007

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14007
- repo: django/django
- base_commit: 619f26d2895d121854b1bed1b535d42b722e2eba
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14007

## Execution details

- started_at_utc: 2026-12-22T12:48:30Z
- finished_at_utc: 2026-12-22T12:52:00Z
- elapsed: 0h 3m 30s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

On INSERT with `returning_fields` (backends that fetch returned columns/rows),
Django set the returned values directly on the instance without running the
field's database converters. A custom field subclass defining `from_db_value`
(e.g. a BigAutoField subclass wrapping ints) got plain ints after
`create()`/`bulk_create()` while queries returned wrapped values — inconsistent
converter application across query paths.

## Files modified

- `django/db/models/base.py` — `_save_table()` insert path: returned values
  are now passed through `field.get_db_converters(connection)` before
  `setattr` (+5, single hunk).
- `django/db/models/query.py` — `bulk_create()`: both returned-column loops
  (objs_with_pk and objs_without_pk) run `field.get_db_converters(connection)`
  before `setattr` (+8).

## Solution implemented

```python
for value, field in zip(results[0], returning_fields):
    for converter in field.get_db_converters(connection):
        value = converter(value, None, connection)
    setattr(self, field.attname, value)
```

`get_db_converters()` returns `[self.from_db_value]` when the field defines
it (and any expression-registered converters), so custom `from_db_value`
hooks now apply on the insert-returning path exactly as on SELECT.

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-14007`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `model_fields bulk_create` → **Ran 452 tests, OK (skipped=16)**.
2. `bulk_create` alone → **Ran 30 tests, OK (skipped=6)**.
3. `model_meta` → **Ran 26 tests, OK**.

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-14007` (two files).
- Evidence: `evidence\django__django-14007\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-14007.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- The from_db_value wrapping scenario was verified via the converter plumbing
  (get_db_converters) rather than a live custom-field insert test on SQLite
  (SQLite's returning path differs from PostgreSQL's).
- Container `qwen-django__django-14007` and its image deleted after evidence.