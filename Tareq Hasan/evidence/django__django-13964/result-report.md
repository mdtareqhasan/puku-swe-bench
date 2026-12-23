# Result Report — django__django-13964

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13964
- repo: django/django
- base_commit: f39634ff229887bf7790c069d0c411b38494ca38
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13964

## Execution details

- started_at_utc: 2026-12-22T12:44:00Z
- finished_at_utc: 2026-12-22T12:47:43Z
- elapsed: 0h 3m 43s
- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester)
- effort: N/A
- time_limit: N/A

## Problem understood

When a child model's FK is assigned an unsaved related instance whose primary
key is set AFTER the assignment (common with non-numeric/CharField pks:
`order.product = Product(); order.product.sku = 'foo'; order.product.save();
order.save()`), the child's `product_id` was populated from the related
instance at ASSIGNMENT time (empty string for a fresh CharField pk) and never
refreshed at save time, because `Model._save_table()` only refreshed the FK
attname when `getattr(self, field.attname) is None`. An empty-string attname
kept the stale empty value, so `order.save()` persisted `product_id=''` —
silent data loss (the FK violation only surfaced at transaction commit).

## Files modified

- `django/db/models/base.py` — in `_save_table()`, the "use pk from related
  object if it has been saved after an assignment" branch now also refreshes
  when the attname is an empty string (`in (None, '')`) instead of only
  `is None` (+4/−2, single file).

## Solution implemented

```python
elif getattr(self, field.attname) in (None, ''):
    # Use pk from related object if it has been saved after
    # an assignment. An empty-string attname (possible for a
    # CharField pk on the related model) is refreshed the same
    # way, preventing silent data loss.
    setattr(self, field.attname, obj.pk)
```

`obj` here is the cached related instance (set at assignment by
`ForwardManyToOneDescriptor.__set__`), whose pk is correct after the related
object was saved with the late-set CharField pk.

## Tests executed and results

Environment: pre-started Docker container `qwen-django__django-13964`
(conda env `testbed`), workspace at /testbed, tests via
`conda run -n testbed python tests/runtests.py`.

1. `model_fields` → **Ran 420 tests, OK (skipped=10)**.
2. `model_inheritance model_inheritance_regress delete` → **Ran 133 tests, OK
   (skipped=1, expected failures=1)**.
3. `model_formsets_regress` → **Ran 22 tests, OK**.

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13964` (single file).
- Evidence: `evidence\django__django-13964\changes.zip` + `changes.diff`.
- Task prompt: `prompts\django__django-13964.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; `lookup_upstream_fix: no`.
- The exact scenario from the report was traced through the code paths
  (assignment-time copy vs save-time refresh); the fix extends the existing
  save-time refresh to empty-string attnames.
- Container `qwen-django__django-13964` and its image deleted after evidence.