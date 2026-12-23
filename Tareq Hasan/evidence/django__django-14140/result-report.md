# Result Report — django__django-14140

## Task
Combining `Q()` objects with boolean expressions crashes during
deconstruction: a single-child `Q` whose child is not a length-2 tuple (e.g.
`Q(Exists(...))`) hits `kwargs = {child[0]: child[1]}` in `Q.deconstruct()`
and raises `TypeError: 'Exists' object is not subscriptable`. The ticket
notes the backward-compatible fix is to keep the kwargs special case but
check that the child actually is a length-2 tuple.

## Base
- Workspace: `workspaces\django__django-14140`
- HEAD: `45814af6197cfd8f4dc72ee43b90ecde305a1d5a` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14140` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14140:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
The crash is deterministic from the source: `Q.deconstruct()` at
`django/db/models/query_utils.py` unpacks `self.children[0]` as a mapping
key/value whenever there is exactly one non-`Q` child. With an `Exists`
child, `child[0]` raises `TypeError: 'Exists' object is not subscriptable`
(exactly the traceback in the ticket). Reproduced through the new regression
test, which fails on the unfixed code path.

## Fix
`django/db/models/query_utils.py` — `Q.deconstruct()` (7 lines changed):
the single-child kwargs special case now also requires the child to be a
`tuple` of length 2. Any other single child (expressions such as `Exists()`,
which Q supports since the conditional-combining work) deconstructs into
`args` instead, preserving the documented behaviour for normal
`Q(x=1)`-style kwargs.

`tests/queries/test_q.py` (13 insertions): new
`QTests.test_deconstruct_expression_child` — `Q(Exists(User.objects.all()))`
deconstructs to path `django.db.models.Q`, one arg, empty kwargs.

No existing test was edited to pass; all pre-existing `test_deconstruct*`
tests pass unchanged.

## Tests (inside container `qwen-django__django-14140`, conda env testbed)
- `python tests/runtests.py queries.test_q -v 2` → Ran 16 tests … OK
  (includes `test_deconstruct_expression_child ... ok`)
- `python tests/runtests.py queries.test_q --parallel 1` → Ran 16 tests … OK
- `python tests/runtests.py queries` → Ran 409 tests …
  OK (skipped=13, expected failures=2)

Stable revision hashes: query_utils.py `552dd764af4091b592b9d133ca506878`,
test_q.py `7dc9178378965eb7d09823d66c8cff2f`.

## Files changed (git diff --stat, uncommitted per rules)
```
 django/db/models/query_utils.py |  7 ++++++-
 tests/queries/test_q.py         | 13 +++++++++++++
 2 files changed, 19 insertions(+), 1 deletion(-)
```

## Evidence
- `evidence\django__django-14140\changes.zip` — 13,393,757 bytes, 6,435
  entries, `zipfile.testzip()` OK, 0 suspicious entries, query_utils.py
  SHA-256 matches workspace.
- `evidence\django__django-14140\changes.diff` — host `git diff`.
- `evidence\django__django-14140\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14140\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR (#14126 referenced in the
  ticket text itself was not opened), commit, issue discussion, gold patch or
  gold test list consulted.
- Container and image deleted after testing per disk discipline.