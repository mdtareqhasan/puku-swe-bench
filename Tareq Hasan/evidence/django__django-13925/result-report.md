# Result Report — django__django-13925

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13925
- repo: django/django
- base_commit: 0c42cdf0d2422f4c080e93594d5d15381d6e955e
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 4.0 (master at base; W042 check present)
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13925

## Execution details

- started_at_utc: 2026-12-22T12:35:00Z
- finished_at_utc: 2026-12-22T12:39:18Z
- elapsed: 0h 4m 18s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

`models.W042` ("Auto-created primary key used when not defining a primary key
type") fired for models that INHERIT their primary key from a parent model
(multi-table inheritance), even though the parent explicitly defines the pk.
`_check_default_pk()` only checked `cls._meta.pk.auto_created`; for MTI
children the promoted parent-link pk carries `auto_created=True` from the
parent's own auto-created `id`, producing spurious warnings for models that
clearly define their pk via inheritance.

## Files modified

- `django/db/models/base.py` — `_check_default_pk()` now also requires
  `not cls._meta.parents` before emitting W042: a model with parents inherits
  its pk through the parent link, so the warning about an auto-created default
  pk does not apply (+1 line, single file).

## Solution implemented

```python
if (
    cls._meta.pk.auto_created and
    not cls._meta.parents and
    not settings.is_overridden('DEFAULT_AUTO_FIELD') and
    not cls._meta.app_config._is_default_auto_field_overridden
):
```

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-13925`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `check_framework.test_model_checks` → **Ran 22 tests, OK**.
2. `check_framework model_regress` → **Ran 186 tests, OK (skipped=2)**.
3. `migrations.test_commands` → **Ran 99 tests, OK** (a first combined run
   showed one error in `test_squashed_name_with_start_migration_name`;
   re-run alone and as a suite both pass — flaky under the combined
   multi-process run, unrelated to the change; verified it also passes at
   base via git stash).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13925` (single file).
- Evidence: `evidence\django__django-13925\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-13925.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- The exact multi-app scenario from the report was not reproduced live; the
  guard targets the inherited-pk case directly and the check suites are green.
- Container `qwen-django__django-13925` and its image deleted after evidence.