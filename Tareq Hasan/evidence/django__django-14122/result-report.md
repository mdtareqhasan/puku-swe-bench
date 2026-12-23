# Result Report — django__django-14122

## Task
`Meta.ordering` fields must not be included in the GROUP BY clause. Commit
0ddb4ebf removed ORDER BY when Meta.ordering is used with GROUP BY, but the
GROUP BY clause still contained the Meta.ordering fields, producing wrong
aggregation results (continuation of closed ticket #14357).

## Base
- Workspace: `workspaces\django__django-14122`
- HEAD: `bc04941bf811d1ea2c79fb7fc20457ed2c7e3410` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14122` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14122:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
Scratch script in the container set `Book._meta.ordering = ('rating',)` and
compiled `Book.objects.values('publisher').annotate(cnt=Count('id'))`:

```
GROUP BY "aggregation_book"."publisher_id", "aggregation_book"."rating"
CHECK: rating in group by? True
```

Bug confirmed — the Meta.ordering field `rating` leaked into GROUP BY.

## Fix
`django/db/models/sql/compiler.py` — `SQLCompiler.get_group_by()` (4 lines
changed, 1 insertion in effect): when adding order_by expressions to the
GROUP BY, skip them when `self._meta_ordering` is set. `_meta_ordering` is
only assigned in `get_order_by()` when the ordering came from
`Meta.ordering` (not an explicit `.order_by()`), and `as_sql()` already
suppresses the ORDER BY in that case, so the GROUP BY must not include those
fields either. Explicit `.order_by()` behaviour is untouched.

`tests/aggregation/tests.py` (29 insertions): new
`AggregateTestCase.test_aggregation_meta_ordering` — sets
`Book._meta.ordering = ('rating',)` (restored in `finally`), asserts the
compiled SQL has GROUP BY without `rating`, that `.values('publisher').annotate()`
returns one row per distinct publisher, and that `.aggregate(Count('authors'))`
sums all authors rather than counting grouped subsets.

No existing test was edited to pass.

## Tests (inside container `qwen-django__django-14122`, conda env testbed)
- `python tests/runtests.py aggregation.tests.AggregateTestCase.test_aggregation_meta_ordering -v 2` → ok
- `python tests/runtests.py aggregation` → Ran 86 tests … OK
- `python tests/runtests.py aggregation --parallel 1` → Ran 86 tests … OK
- `python tests/runtests.py queries model_fields` → Ran 829 tests …
  OK (skipped=23, expected failures=2)

Stable revision hashes: compiler.py `83d66e7a9c7f246f033cc9fc971f0f79`,
tests.py `0439d9bfbee02479fbd27de276a0148f`.

## Files changed (git diff --stat, uncommitted per rules)
```
 django/db/models/sql/compiler.py |  4 +++-
 tests/aggregation/tests.py       | 29 +++++++++++++++++++++++++++++
 2 files changed, 32 insertions(+), 1 deletion(-)
```

## Evidence
- `evidence\django__django-14122\changes.zip` — 13,393,371 bytes, 6,435
  entries, `zipfile.testzip()` OK, 0 suspicious entries, compiler.py SHA-256
  matches workspace.
- `evidence\django__django-14122\changes.diff` — 2,435 bytes.
- `evidence\django__django-14122\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14122\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR, commit, issue discussion,
  gold patch or gold test list consulted.
- Container and image deleted after testing per disk discipline.