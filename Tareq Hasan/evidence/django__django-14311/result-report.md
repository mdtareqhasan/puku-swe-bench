# django__django-14311 — Autoreloader mangles `python -m pkg.mod` into `-m pkg` (result-report)

- **Task:** `tests/utils_tests/test_autoreload.py::TestChildArguments::test_run_as_dotted_non_django_module` (new) — `python -m foo.bar.baz` relaunch must preserve the full dotted module name.
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14311` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

`get_child_arguments()` (django/utils/autoreload.py) relaunched with `['-m', __main__.__spec__.parent]` — the parent *package* only. For `python -m foo.bar.baz` (a module, not a package `__main__`), the relaunch became `-m foo.bar`, losing the module (and its `runserver` dispatch). The old code was correct only for package `__main__` execution (e.g. `-m django`), where `__main__.__spec__.name == 'django.__main__'` and the parent `'django'` is the right relaunch target.

## Fix (django/utils/autoreload.py, +8/−1)

Relaunch with `__main__.__spec__.name`, stripping a trailing `.__main__` suffix when present:

```python
name = __main__.__spec__.name
if name.endswith('.__main__'):
    name = name[: -len('.__main__')]
args += ['-m', name]
```

- `-m django` → spec name `django.__main__` → strips to `django` (unchanged behavior).
- `-m foo.bar.baz` → spec name `foo.bar.baz` (no suffix) → preserved as-is.

## Regression test

New `test_run_as_dotted_non_django_module` in `TestChildArguments`: builds a fake `__main__` whose `__spec__` is `SimpleNamespace(name='utils_tests.test_module', parent='utils_tests')` and asserts `get_child_arguments()` yields `[sys.executable, '-m', 'utils_tests.test_module', 'runserver']` — pre-fix this produced `-m utils_tests`.

## Verification (all via `docker exec qwen-django__django-14311` + `conda run -n testbed`)

- Pre-fix: `test_run_as_module`/`test_run_as_non_django_module` and the new test fail with the mangled module name (observed on the first draft that used spec `.name` unconditionally — `django.__main__` instead of `django`; corrected).
- `utils_tests.test_autoreload`: 80 tests OK (skipped=20), parallel and `--parallel 1` (45.043s).
- `utils_tests`: 578 OK (skipped=20); `template_tests.test_autoreloader`: 9 OK.
- Final `git diff --stat`: 2 files, 24 insertions, 1 deletion.

## Evidence

- `changes.zip` — 13,456,361 B / 6,458 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 2,415 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14311/result.png`.

## Teardown

Container `qwen-django__django-14311` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14311:latest` deleted (both confirmed absent). No commits; no upstream lookup.