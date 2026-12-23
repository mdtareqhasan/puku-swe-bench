# django__django-14238 — DEFAULT_AUTO_FIELD subclass check fails for BigAutoField/SmallAutoField subclasses (result-report)

- **Task:** `tests/model_options/test_default_pk.py::TestDefaultPK::test_default_auto_field_setting_subclass_of_big_auto_field` + `test_default_auto_field_setting_subclass_of_small_auto_field` (new) — `DEFAULT_AUTO_FIELD` may point to a user subclass of `BigAutoField`/`SmallAutoField`.
- **Tester:** Md Tareq Hasan. **Editor:** 1.110.33. **Container:** `qwen-django__django-14238` (conda `testbed`, Python 3.8.20). **lookup_upstream_fix:** no.

## Root cause

`AutoFieldMeta.__subclasscheck__` (django/db/models/fields/__init__.py) used membership testing: `subclass in self._subclasses or super().__subclasscheck__(subclass)` where `_subclasses` is the exact tuple `(BigAutoField, SmallAutoField)`. A user class `MyBigAutoField(models.BigAutoField)` is a subclass of `BigAutoField` but is not *in* the tuple, so `issubclass(MyBigAutoField, AutoField)` was False and `_get_default_pk_class()` raised `ValueError: Primary key ... must subclass AutoField`.

## Fix (django/db/models/fields/__init__.py, +4/−1)

```python
def __subclasscheck__(self, subclass):
    return (
        issubclass(subclass, self._subclasses)
        or super().__subclasscheck__(subclass)
    )
```

`issubclass` against the tuple now also accepts user subclasses of `BigAutoField`/`SmallAutoField`; `__instancecheck__` was already `isinstance`-based and consistent.

## Regression tests

Two new tests in `TestDefaultPK`, each with its own `@isolate_apps('model_options')` (separate tests, not subTests, because `isolate_apps` registry state is shared per class body): module-level `MyBigAutoField`/`MySmallAutoField` (required — `DEFAULT_AUTO_FIELD` is resolved by import string), each setting `DEFAULT_AUTO_FIELD='model_options.test_default_pk.My…AutoField'` and asserting `Model._meta.pk` is an instance of the custom class.

## Verification (all via `docker exec qwen-django__django-14238` + `conda run -n testbed`)

- Pre-fix behavior: the issue reproduces per report (ValueError at `_get_default_pk_class`).
- `model_options.test_default_pk`: 12 tests OK (was 11; 2 new).
- `model_options`: 24 tests OK (skipped=3), parallel and `--parallel 1`.
- `migrations`: 576 tests OK (skipped=1); `check_framework`: 179 OK (skipped=1). (`checks_models` label does not exist in this tree — `ModuleNotFoundError`, unrelated.)
- Final `git diff --stat`: 2 files, 32 insertions, 1 deletion.

## Evidence

- `changes.zip` — 13,431,114 B / 6,447 entries (verified, hash match, 0 suspicious).
- `changes.diff` — 2,619 B.
- `result.png` — pending – tester to capture final screen as `evidence/django__django-14238/result.png`.

## Teardown

Container `qwen-django__django-14238` removed; image `swebench/sweb.eval.x86_64.django_1776_django-14238:latest` deleted (both confirmed absent). No commits; no upstream lookup.