# Result Report — django__django-14089

## Task
`OrderedSet` isn't reversible — `reversed(ordered_set)` raises `TypeError`
because the class only implements `__iter__`. Adding `__reversed__` is the
natural fix given OrderedSet is ordered.

## Base
- Workspace: `workspaces\django__django-14089`
- HEAD: `d01709aae21de9cd2565b9c52f32732ea28a2d98` (base commit per task spec)
- `git status --porcelain` clean at start.
- Container: `qwen-django__django-14089` (pre-started by tester), image
  `swebench/sweb.eval.x86_64.django_1776_django-14089:latest`, conda env
  `testbed`. All git operations ran on the host (container git fails on the
  host worktree gitdir path).

## Reproduction (before fix)
`OrderedSet` in `django/utils/datastructures.py` defines `__iter__`,
`__contains__`, `__bool__`, `__len__` but no `__reversed__`, so
`reversed(OrderedSet(...))` raises `TypeError: 'OrderedSet' object is not
reversible` — confirmed by reading the class body in the container before
editing.

## Fix
`django/utils/datastructures.py` (3 insertions): added

```python
def __reversed__(self):
    return reversed(self.dict)
```

to `OrderedSet`. `self.dict` is a plain dict preserving insertion order, so
`reversed(self.dict)` yields the items in reverse insertion order.

`tests/utils_tests/test_datastructures.py` (4 insertions): new
`OrderedSetTests.test_reversed` asserting `list(reversed(OrderedSet([1, 2,
3]))) == [3, 2, 1]`.

No existing test was edited to pass.

## Tests (inside container `qwen-django__django-14089`, conda env testbed)
- `python tests/runtests.py utils_tests.test_datastructures.OrderedSetTests -v 2`
  → Ran 7 tests … OK (includes `test_reversed ... ok`)
- `python tests/runtests.py utils_tests` → Ran 569 tests … OK (skipped=20)
- `python tests/runtests.py utils_tests --parallel 1` → Ran 569 tests …
  OK (skipped=20)

Stable revision hashes: datastructures.py `21a0bd8bef28bf74fd836021277ea3b5`,
test_datastructures.py `e702a33637f78352388d19ba4e623db6`.

## Files changed (git diff --stat, uncommitted per rules)
```
 django/utils/datastructures.py           | 3 +++
 tests/utils_tests/test_datastructures.py | 4 ++++
 2 files changed, 7 insertions(+)
```

## Evidence
- `evidence\django__django-14089\changes.zip` — 13,391,562 bytes, 6,435
  entries, `zipfile.testzip()` OK, 0 suspicious entries, datastructures.py
  SHA-256 matches workspace.
- `evidence\django__django-14089\changes.diff` — 965 bytes.
- `evidence\django__django-14089\result-report.md` — this report.
- Screenshot: tester to capture final screen as
  `evidence\django__django-14089\result.png`.

## Notes
- `lookup_upstream_fix: no` — no upstream fix, PR, commit, issue discussion,
  gold patch or gold test list consulted.
- Container and image deleted after testing per disk discipline.