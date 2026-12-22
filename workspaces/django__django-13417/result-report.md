# Result Report — django__django-13417 (SWE-bench #115)

- Tester: Md Tareq Hasan
- Date: 2026-12-21
- Editor version: 1.110.33
- Model label: Qwen 3.7 Plus Max
- Effort: medium
- Status: Resolved

## Problem
`QuerySet.ordered` returned `True` for GROUP BY queries on models with
`Meta.ordering` (e.g. `Foo.objects.annotate(Count('pk'))`), even though the
compiler emits no ORDER BY clause for such grouped queries. The `ordered`
property only checked `default_ordering` and `Meta.ordering`, ignoring the
query's `group_by` state, which the SQL compiler uses to drop default ordering
in grouped queries.

## Fix
`django/db/models/query.py` — `QuerySet.ordered` property:

```python
elif self.query.default_ordering and self.query.get_meta().ordering:
    # A GROUP BY query doesn't produce an ORDER BY clause even when
    # the model defines Meta.ordering (the compiler drops the default
    # ordering for grouped queries), so it isn't ordered.
    return not self.query.group_by
else:
    return False
```

Explicit `order_by()`/`extra(order_by=...)` still report `ordered == True`
(unchanged first branch), and grouped queries with an explicit ordering still
emit ORDER BY (verified). Models without `Meta.ordering` and cleared
ordering are unaffected.

## Verification
- Repro check (scratch script, since deleted): `annotate(Count('pk'))` on a
  model with `Meta.ordering = ['name']` now reports `ordered == False` and
  generated SQL has no ORDER BY; plain queryset still `True` with ORDER BY;
  `order_by('name')` after annotate stays `True`.
- Targeted suites:
  `PYTHONPATH=<repo>\tests; .venv\Scripts\python.exe tests\runtests.py queries.tests aggregation.tests model_meta.tests`
  → Ran 378 tests — OK (3 skipped, 2 expected failures).
- Scratch file `_scratch_repro_13417.py` deleted; working tree contains only
  the `django/db/models/query.py` change.

## Changes
- `d:\Poridhi Lab\SWE-bench\Puku-Benchmark\workspaces\django__django-13417\django\db\models\query.py` (ordered property, +4/-1)

## Notes
- Two earlier timed-out runs left partial edits; `django/db/models/sql/query.py`
  ended unmodified, and the salvageable `query.py` edit was completed as above.
- Official F2P/P2P grading pending.