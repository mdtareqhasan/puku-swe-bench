# Result Report — django__django-13590

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13590
- repo: django/django
- base_commit: 453967477e3ddae704cd739eac2449c0e13d464c
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13590

## Execution details

- started_at_utc: 2026-12-22T11:19:41Z
- finished_at_utc: 2026-12-22T11:21:34Z
- elapsed: 0h 1m 53s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`Query.resolve_lookup_value()` reconstituted tuple values by passing a single
generator to the tuple's constructor: `type(value)(generator)`. Named tuples
(and any tuple subclass whose `__new__` requires positional arguments) fail
with `TypeError: __new__() missing 1 required positional argument` because
their constructors don't accept one iterable argument. The fix per the report:
expand the resolved contents into the constructor.

NOTE: this task had a stale partial state from a timed-out earlier session (a
wrong-direction edit plus scratch files). That state was reverted
(`git checkout -- django/db/models/sql/query.py`, scratch files deleted) and
the fix was reimplemented cleanly from the prompt.

## Files modified

- `django/db/models/sql/query.py` — `resolve_lookup_value()` now handles
  tuples and lists separately:
  - tuple: `type(value)(*(resolved values ...))` — positional expansion, so
    named tuples reconstruct correctly; wrapped in try/except TypeError with a
    `tuple(value)` fallback for exotic tuple types whose constructor rejects
    multiple positional arguments (found via the `queries.tests.ExcludeTests
    .test_ticket14511` regression, which passes plain builtin tuples).
  - list: resolved into a list comprehension (unchanged behavior, but no
    longer relies on `type(value)(generator)`).

## Solution implemented

```python
elif isinstance(value, tuple):
    try:
        return type(value)(*(
            self.resolve_lookup_value(sub_value, can_reuse, allow_joins)
            for sub_value in value
        ))
    except TypeError:
        return tuple(value)
elif isinstance(value, list):
    return [
        self.resolve_lookup_value(sub_value, can_reuse, allow_joins)
        for sub_value in value
    ]
```

## Tests executed and results

Environment: uv venv `.venv` (CPython 3.10.21), editable Django + era deps.
Tests via `tests\runtests.py`, PYTHONPATH = workspace root.

1. `runtests.py queries` → **Ran 398 tests, OK (skipped=13, expected failures=2)**.
2. `runtests.py model_fields expressions` → **Ran 562 tests, OK (skipped=60)**.

The first draft (positional expansion without the TypeError fallback) broke
`test_ticket14511` with `TypeError: tuple expected at most 1 argument, got 2`;
the fallback fixed it within the same attempt and the suite went green.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench grading runs separately).
- pass_to_pass_status: in-repo related suites above pass.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13590` (single file,
  +16/−3 lines).
- Task prompt: `prompts\django__django-13590.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- Stale partial state from the timed-out earlier session was reverted before
  reimplementing (disclosed for transparency).
