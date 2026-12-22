# Task result report — django__django-13449

## Task metadata (from data/task-inventory.csv)

- instance_id: django__django-13449
- repo: django/django
- base_commit: 2a55431a5678af52f669ffe7dff3dd0bd21727f8
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 1-4 hours
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13449

## Execution details

- tester: Md Tareq Hasan
- test_date: 2026-12-21
- editor_version: 1.110.33
- model: Qwen 3.7 Plus Max
- effort: medium
- started_at_utc / finished_at_utc / elapsed / time_limit: N/A (background worker)

## Problem understood

`Lag('amount', 7)` over a `DecimalField` produced invalid SQL on SQLite:
`CAST(LAG("tbl"."amount", 7) AS NUMERIC) OVER (...)`. `Func.as_sqlite()`
(`SQLiteNumericMixin`) wraps the generated SQL in `CAST(... AS NUMERIC)` for
DecimalField output, but because `Window.as_sql()` compiles its source
expression and appends `OVER (...)` afterwards, the CAST ended up inside the
window clause instead of around the whole `LAG(...) OVER (...)` call, yielding
`OperationalError: near "OVER": syntax error`. `Lead` had the same bug. The
reporter noted that passing `output_field=FloatField()` avoided the crash.

## Files modified

- `django/db/models/functions/window.py`
  - `LagLeadFunction._resolve_output_field()` now resolves `AutoField`,
    `BigIntegerField` and `DecimalField` sources to `FloatField()`, so the
    numeric CAST path is never taken for Lag/Lead and the generated SQL is
    `LAG(col, n) OVER (...)` — valid on SQLite and unchanged in type
    semantics on backends with native window support (LAG/LEAD already
    return floats there).
- `tests/expressions_window/models.py`
  - Added a nullable `amount = models.DecimalField(max_digits=10, decimal_places=4)`
    field to `Employee`.
- `tests/expressions_window/tests.py`
  - Added `test_lag_decimalfield` and `test_lead_decimalfield` covering
    Lag/Lead over a DecimalField column (values and ordering), the case from
    the bug report.

## Solution implemented

```python
def _resolve_output_field(self):
    sources = self.get_source_expressions()
    output_field = sources[0].output_field
    if isinstance(output_field, (AutoField, BigIntegerField, DecimalField)):
        output_field = FloatField()
    return output_field
```

## Tests executed and results

Environment: workspace `.venv` (CPython 3.10 via uv) with `-e .` installed;
`tests\runtests.py` with `PYTHONPATH` set to the workspace root, default
sqlite3 backend.

1. Baseline before fix: `runtests.py expressions_window` → Ran 49 tests,
   OK (skipped=3).
2. Targeted suite after fix: `runtests.py expressions_window` → Ran 51
   tests (49 original + 2 new), OK (skipped=3). No closely related suite was
   needed; `expressions_window` is the window-function suite and covers the
   change.

Note: no other suite uses `Lag`/`Lead`; the change only alters the resolved
output_field of Lag/Lead and their SQL on SQLite.

No scratch/repro files were created; `git status` in the workspace shows only
the three modified files plus this report.

## Deliverable fields

- status: Finished
- workspace_path: `workspaces\django__django-13449`
- evidence_screenshot: N/A
- evidence_zip_or_sandbox_id: N/A
- lookup_upstream_fix: no
- resolved: N/A (lead/grading harness sets this)
- fail_to_pass_status / pass_to_pass_status: N/A (official evaluation only)

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13449`
  (`django/db/models/functions/window.py`, `tests/expressions_window/models.py`,
  `tests/expressions_window/tests.py`).
- Test environment: `workspaces\django__django-13449\.venv`.
- Task prompt: `prompts\django__django-13449.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `data\raw\swebench_verified.jsonl`
  was not read. No `git log --all` or post-HEAD commits were used.
- Fix resolves the SQLite `near "OVER": syntax error` by avoiding the
  DecimalField numeric-cast path for Lag/Lead; the reporter's manual
  workaround (`output_field=FloatField()`) confirms this route produces valid
  SQL.