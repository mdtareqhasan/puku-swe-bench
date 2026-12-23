# Result Report — django__django-13569

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13569
- repo: django/django
- base_commit: 257f8495d6c93e30ab0f52af4c488d7344bcf112
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13569

## Execution details

- started_at_utc: 2026-12-22T11:17:07Z
- finished_at_utc: 2026-12-22T11:19:21Z
- elapsed: 0h 2m 14s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`order_by('?')` (random ordering) broke queryset aggregation: with
`Thing.objects.annotate(rc=Count('related')).order_by('?')`, the compiler's
`get_group_by()` collected every non-ref order_by expression into the GROUP BY
clause, including the `Random()` expression, producing
`GROUP BY thing.id, RANDOM()` — which split the groups and returned per-row
counts instead of the aggregated count. Random ordering has nothing to do with
the aggregation and should not participate in grouping.

## Files modified

- `django/db/models/sql/compiler.py` — in `SQLCompiler.get_group_by()`, the
  order_by collection loop now skips an `OrderBy` whose expression is a
  `Random` instance (+7 lines). The random ordering stays in the ORDER BY
  clause (handled separately in `as_ordering`/`get_order_by`) but is no longer
  added to GROUP BY.

## Solution implemented

Minimal guard in the group-by assembly loop:

```python
if isinstance(expr, OrderBy) and isinstance(expr.expression, Random):
    continue
```

This mirrors the reporter's suggested approach (excluding `Random` from the
group-by expressions) without changing any other behavior. Explicit
`order_by('field')` grouping behavior is unchanged because only the random
ordering expression is skipped.

## Tests executed and results

Environment: uv venv `.venv` (CPython 3.10.21) in the task workspace, editable
Django install + asgiref/sqlparse/pytz. Tests via `tests\runtests.py` with
PYTHONPATH set to the workspace root.

1. `runtests.py db_functions` → **Ran 307 tests, OK (skipped=12)**.
2. `runtests.py expressions` → **Ran 154 tests, OK (skipped=2)**.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench grading runs separately).
- pass_to_pass_status: in-repo related suites above pass.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13569` (single file,
  +7 lines).
- Test environment: `workspaces\django__django-13569\.venv`.
- Task prompt: `prompts\django__django-13569.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- SQLite backend only; other DB backends not exercised.
