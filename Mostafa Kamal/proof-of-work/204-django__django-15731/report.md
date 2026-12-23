<h1 align="center">Task 204 · <code>django__django-15731</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 58/58 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `93cedc82f2` |
| **Project version** | 4.2 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T19:27:35Z
FINISH   2026-12-22T19:29:42Z
ELAPSED  2m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **58/58** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_manager_method_signature (basic.tests.ManagerTest)`

</details>

<details><summary><b>Regression tests</b> — 58 passed, 0 failed</summary>

- ✅ `test_autofields_generate_different_values_for_each_instance (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_can_create_instance_using_kwargs (basic.tests.ModelInstanceCreationTests)`
- ✅ `You can initialize a model instance using positional arguments,`
- ✅ `You can leave off the value for an AutoField when creating an`
- ✅ `test_can_mix_and_match_position_and_kwargs (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_cannot_create_instance_with_invalid_kwargs (basic.tests.ModelInstanceCreationTests)`
- ✅ `as much precision in *seconds*`
- ✅ `test_leaving_off_a_field_with_default_set_the_default_will_be_saved (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_object_is_not_written_to_database_until_save_was_called (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_positional_and_keyword_args_for_the_same_field (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_querysets_checking_for_membership (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_save_parent_primary_with_default (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_save_primary_with_default (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_saving_an_object_again_does_not_create_a_new_object (basic.tests.ModelInstanceCreationTests)`
- ✅ `test_manager_method_attributes (basic.tests.ManagerTest)`
- ✅ `This test ensures that the correct set of methods from `QuerySet``
- ✅ `test_select_on_save (basic.tests.SelectOnSaveTests)`
- ✅ `select_on_save works correctly if the database doesn't return correct`
- ✅ `test_all_lookup (basic.tests.ModelLookupTest)`
- ✅ `test_does_not_exist (basic.tests.ModelLookupTest)`
- ✅ `test_equal_lookup (basic.tests.ModelLookupTest)`
- ✅ `test_lookup_by_primary_key (basic.tests.ModelLookupTest)`
- ✅ `test_rich_lookup (basic.tests.ModelLookupTest)`
- ✅ `test_too_many (basic.tests.ModelLookupTest)`
- ✅ `test_lookup_in_fields (basic.tests.ModelRefreshTests)`
- ✅ `test_prefetched_cache_cleared (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh_clears_one_to_one_field (basic.tests.ModelRefreshTests)`
- ✅ `refresh_from_db() clear cached reverse relations.`
- ✅ `test_refresh_fk (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh_fk_on_delete_set_null (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh_no_fields (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh_null_fk (basic.tests.ModelRefreshTests)`
- ✅ `test_refresh_unsaved (basic.tests.ModelRefreshTests)`
- ✅ `test_unknown_kwarg (basic.tests.ModelRefreshTests)`
- ✅ `test_create_method (basic.tests.ModelTest)`
- ✅ `gettext_lazy objects work when saving model instances`
- ✅ `test_delete_and_access_field (basic.tests.ModelTest)`
- ✅ `test_emptyqs (basic.tests.ModelTest)`
- ✅ `test_emptyqs_customqs (basic.tests.ModelTest)`
- ✅ `test_emptyqs_values (basic.tests.ModelTest)`
- ✅ `test_emptyqs_values_order (basic.tests.ModelTest)`
- ✅ `test_eq (basic.tests.ModelTest)`
- ✅ `test_extra_method_select_argument_with_dashes (basic.tests.ModelTest)`
- ✅ `test_extra_method_select_argument_with_dashes_and_values (basic.tests.ModelTest)`
- ✅ `test_hash (basic.tests.ModelTest)`
- ✅ `test_hash_function (basic.tests.ModelTest)`
- ✅ `test_manually_specify_primary_key (basic.tests.ModelTest)`
- ✅ `test_microsecond_precision (basic.tests.ModelTest)`
- ✅ `test_missing_hash_not_inherited (basic.tests.ModelTest)`
- ✅ `test_multiple_objects_max_num_fetched (basic.tests.ModelTest)`
- ✅ `test_not_equal_and_equal_operators_behave_as_expected_on_instances (basic.tests.ModelTest)`
- ✅ `test_objects_attribute_is_only_available_on_the_class_itself (basic.tests.ModelTest)`
- ✅ `test_queryset_delete_removes_all_items_in_that_queryset (basic.tests.ModelTest)`
- ✅ `test_specified_parent_hash_inherited (basic.tests.ModelTest)`
- ✅ `test_ticket_20278 (basic.tests.ModelTest)`
- ✅ `test_unicode_data (basic.tests.ModelTest)`
- ✅ `test_year_lookup_edge_case (basic.tests.ModelTest)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/manager.py` | +2 | −3 |
| `tests/custom_managers/models.py` | +3 | −0 |
| `tests/custom_managers/tests.py` | +17 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Manager._get_queryset_methods copies QuerySet methods onto the manager via a wrapper created by create_method(), but it manually assigned only __name__ and __doc__. The remaining metadata (__module__, __qualname__, __dict__, __wrapped__) was lost, so inspect.signature() on a manager method reported (*args, **kwargs) instead of the underlying QuerySet method's real signature.

**Solution**

django/db/models/manager.py: replaced the manual __name__/__doc__ assignment in create_method() with functools.update_wrapper(manager_method, method), which copies all standard function metadata (including __wrapped__, enabling inspect.signature to unwrap correctly); added `import functools`. Tests: added one regression test tests/custom_managers/tests.py::CustomManagerTests::test_copy_queryset_method_signature_to_manager asserting inspect.signature() of a copied queryset method keeps parameters and defaults; added a foo(a='foo', b=42, c=None) method to CustomQuerySet in tests/custom_managers/models.py as its fixture.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 204 'managers_regress custom_managers' -> Ran 55 tests, OK. After fix: 'custom_managers.tests managers_regress' -> Ran 49 tests, OK (includes new test_copy_queryset_method_signature_to_manager). Also ran a 105-test bulk_create + managers subset: all ok except intermediate syntax errors in my own newly added test while iterating; final run green. Several skips in bulk_create are feature-based (MySQL-only conflict features) on SQLite, not caused by the change.

**Notes**

Working tree was clean at start. Intermediate failures were bugs in my own new test code (a stray undefined name and an incorrect comprehension over a dict), fixed before the final green run. Only the prescribed container runner was used.


## Screenshots

**204.png**

![204.png](204.png)

**204.1.png**

![204.1.png](204.1.png)

## Files in this folder

| File | What it is |
|---|---|
| [fix.diff](fix.diff) | the exact patch the editor produced |
| [official-report.json](official-report.json) | raw SWE-bench grading output |
| [changes.zip](changes.zip) | the changed files |
| [test-output.txt](test-output.txt) | every test run the agent made, with exit codes |
| [fix-only.patch](fix-only.patch) | source-only part of the patch |

<details><summary><b>Patch produced by the editor</b></summary>

```diff
diff --git a/django/db/models/manager.py b/django/db/models/manager.py
index e37e56c..a48ddd5 100644
--- a/django/db/models/manager.py
+++ b/django/db/models/manager.py
@@ -1,4 +1,5 @@
 import copy
+import functools
 import inspect
 from importlib import import_module
 
@@ -84,9 +85,7 @@ class BaseManager:
             def manager_method(self, *args, **kwargs):
                 return getattr(self.get_queryset(), name)(*args, **kwargs)
 
-            manager_method.__name__ = method.__name__
-            manager_method.__doc__ = method.__doc__
-            return manager_method
+            return functools.update_wrapper(manager_method, method)
 
         new_methods = {}
         for name, method in inspect.getmembers(
diff --git a/tests/custom_managers/models.py b/tests/custom_managers/models.py
index 56448b4..9a142c0 100644
--- a/tests/custom_managers/models.py
+++ b/tests/custom_managers/models.py
@@ -38,6 +38,9 @@ class CustomQuerySet(models.QuerySet):
         queryset._filter_CustomQuerySet = True
         return queryset
 
+    def foo(self, a="foo", b=42, c=None):
+        pass
+
     def public_method(self, *args, **kwargs):
         return self.all()
 
diff --git a/tests/custom_managers/tests.py b/tests/custom_managers/tests.py
index 6b90a6c..41bfa86 100644
--- a/tests/custom_managers/tests.py
+++ b/tests/custom_managers/tests.py
@@ -1,3 +1,5 @@
+import inspect
+
 from django.db import models
 from django.test import TestCase
 
@@ -41,6 +43,21 @@ class CustomManagerTests(TestCase):
             first_name="Droopy", last_name="Dog", fun=False
         )
 
+    def test_copy_queryset_method_signature_to_manager(self):
+        # QuerySet methods copied onto the manager should keep their full
+        # metadata so inspect.signature() returns the expected signature.
+        manager_class = PersonManager.from_queryset(CustomQuerySet)
+        signature = inspect.signature(manager_class.foo)
+        self.assertEqual(
+            [(p.name, p.default) for p in signature.parameters.values()],
+            [
+                ("self", inspect.Parameter.empty),
+                ("a", "foo"),
+                ("b", 42),
+                ("c", None),
+            ],
+        )
+
     def test_custom_manager_basic(self):
         """
         Test a custom Manager method.
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
inspect.signature() returns incorrect signature on manager methods.
Description
	 
		(last modified by Shiva Kumar)
	 
inspect.signature returns incorrect signature information when used on queryset methods
import inspect
from django.db import models
class Person(models.Model):
	name = models.CharField(max_length=100)
print(inspect.signature(Person.objects.bulk_create))
# actual: (*args, **kwargs)
# expected: (objs, batch_size=None, ignore_conflicts=False)
ipython and jupyter seem to internally use inspect.signature to show documentation when using the <obj>? command and they too show incorrect signature information:
 
The issue is due to the code at ​https://github.com/django/django/blob/fe2e1478464846638082219c933a4302e5cf3037/django/db/models/manager.py#L84
Although we are ensuring the decorated method has the right name and docstring on lines 87 and 88, complete metadata is not copied.
The fix is to use functools.wraps instead of manually assigning name and docstring. wraps will take care of all the metadata and inspect.signature will return the expected output.
If the bug is acknowledged please assign the ticket to me, I would like to raise a PR for this.
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
