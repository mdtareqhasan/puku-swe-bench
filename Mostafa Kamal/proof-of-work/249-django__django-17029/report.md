<h1 align="center">Task 249 · <code>django__django-17029</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 43/43 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `953f29f700` |
| **Project version** | 5.0 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T06:03:55Z
FINISH   2026-12-23T06:07:11Z
ELAPSED  3m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **43/43** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_clear_cache (apps.tests.AppsTests.test_clear_cache)`

</details>

<details><summary><b>Regression tests</b> — 43 passed, 0 failed</summary>

- ✅ `test_app_default_auto_field (apps.tests.AppConfigTests.test_app_default_auto_field)`
- ✅ `test_default_auto_field_setting (apps.tests.AppConfigTests.test_default_auto_field_setting)`
- ✅ `If single element in __path__, use it (in preference to __file__).`
- ✅ `If the __path__ attr contains duplicate paths and there is no`
- ✅ `If the __path__ attr is empty, use __file__ if set.`
- ✅ `If the __path__ attr is empty and there is no __file__, raise.`
- ✅ `If path set as class attr, overrides __path__ and __file__.`
- ✅ `test_invalid_label (apps.tests.AppConfigTests.test_invalid_label)`
- ✅ `If the __path__ attr is length>1, use __file__ if set.`
- ✅ `If the __path__ attr is length>1 and there is no __file__, raise.`
- ✅ `If there is no __path__ attr, use __file__.`
- ✅ `If there is no __path__ or __file__, raise ImproperlyConfigured.`
- ✅ `If subclass sets path as class attr, no module attributes needed.`
- ✅ `test_repr (apps.tests.AppConfigTests.test_repr)`
- ✅ `A Py3.3+ namespace package with multiple locations cannot be an app.`
- ✅ `Multiple locations are ok only if app-config has explicit path.`
- ✅ `A Py3.3+ namespace package can be an app if it has only one path.`
- ✅ `Tests when INSTALLED_APPS contains an incorrect app config.`
- ✅ `test_duplicate_labels (apps.tests.AppsTests.test_duplicate_labels)`
- ✅ `test_duplicate_names (apps.tests.AppsTests.test_duplicate_names)`
- ✅ `Makes a new model at runtime and ensures it goes into the right place.`
- ✅ `Tests apps.get_app_config().`
- ✅ `Tests apps.get_app_configs().`
- ✅ `apps.get_containing_app_config() should raise an exception if`
- ✅ `Tests apps.get_model().`
- ✅ `App discovery should preserve stack traces. Regression test for #22920.`
- ✅ `Tests apps.is_installed().`
- ✅ `Tests apps.lazy_model_operation().`
- ✅ `Test for behavior when two models clash in the app registry.`
- ✅ `apps.get_models() raises an exception if apps.models_ready isn't True.`
- ✅ `The models in the models.py file were loaded correctly.`
- ✅ `Load an app that doesn't provide an AppConfig class.`
- ✅ `Tests when INSTALLED_APPS contains an app that doesn't exist, either`
- ✅ `test_no_such_app_config (apps.tests.AppsTests.test_no_such_app_config)`
- ✅ `test_no_such_app_config_with_choices (apps.tests.AppsTests.test_no_such_app_config_with_choices)`
- ✅ `Tests when INSTALLED_APPS contains a class that isn't an app config.`
- ✅ `Load an app that provides an AppConfig class.`
- ✅ `Tests the ready property of the main registry.`
- ✅ `test_relabeling (apps.tests.AppsTests.test_relabeling)`
- ✅ `Only one main registry can exist.`
- ✅ `Load an app that provides two AppConfig classes.`
- ✅ `Load an app that provides two AppConfig classes, one being the default.`
- ✅ `Load an app that provides two default AppConfig classes.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/apps/registry.py` | +1 | −0 |
| `tests/apps/tests.py` | +17 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Apps.clear_cache() is documented as clearing all internal caches of the app registry, but it only cleared get_models.cache_clear() and per-model meta caches. Apps.get_swappable_settings_name() is decorated with functools.cache, so its memoized results survived clear_cache(), leaving stale swappable-setting lookups after the registry was altered or reset.

**Solution**

django/apps/registry.py: added self.get_swappable_settings_name.cache_clear() inside Apps.clear_cache(), right after self.get_models.cache_clear(). tests/apps/tests.py: added one new regression test AppsTests.test_clear_cache_clears_swappable_settings_name_cache which builds a fresh Apps registry, confirms calling get_swappable_settings_name() fills the cache (currsize == 1), calls clear_cache(), and asserts the cache is empty afterwards.

**Tests it ran (inside the official container)**

Baseline before editing: apps.tests ran 43 tests, OK (no pre-existing failures). After the fix: apps.tests ran 44 tests, OK (new regression test passes). Related suites re-run after the fix: migrations.test_autodetector, field_deconstruction.tests, migrations.test_executor, migrations.test_writer -> 286 tests, OK. All runs executed via python3 /home/punisher/swe/pb/qwen_workflow.py test 249 '<labels>' inside the official container.

**Notes**

Two early baseline invocations used invalid Django labels ('apps.test_apps', 'apps.registry_tests') producing unittest loader ModuleNotFoundError noise; corrected to the real label 'apps.tests'. The first draft of the regression test asserted a truthy swappable result for auth.user and failed because get_swappable_settings_name returns None for non-swapped models in that configuration; the final version avoids relying on that value and verifies cache population/clearing instead. No commits made; working tree contains only the two intended file changes.


## Screenshots

**249.png**

![249.png](249.png)

**249.1.png**

![249.1.png](249.1.png)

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
diff --git a/django/apps/registry.py b/django/apps/registry.py
index 0683f3a..481dd1f 100644
--- a/django/apps/registry.py
+++ b/django/apps/registry.py
@@ -376,6 +376,7 @@ class Apps:
         # Call expire cache on each model. This will purge
         # the relation tree and the fields cache.
         self.get_models.cache_clear()
+        self.get_swappable_settings_name.cache_clear()
         if self.ready:
             # Circumvent self.get_models() to prevent that the cache is refilled.
             # This particularly prevents that an empty value is cached while cloning.
diff --git a/tests/apps/tests.py b/tests/apps/tests.py
index 9f989c5..09169d6 100644
--- a/tests/apps/tests.py
+++ b/tests/apps/tests.py
@@ -237,6 +237,23 @@ class AppsTests(SimpleTestCase):
             new_apps.get_model("apps", "TotallyNormal")
         self.assertEqual(new_apps.get_model("apps", "SoAlternative"), SoAlternative)
 
+    def test_clear_cache_clears_swappable_settings_name_cache(self):
+        """
+        Apps.clear_cache() also clears the cached swappable settings names.
+        """
+        registry = Apps(SOME_INSTALLED_APPS_NAMES)
+        self.assertEqual(
+            registry.get_swappable_settings_name.cache_info().currsize, 0
+        )
+        result = registry.get_swappable_settings_name("auth.user")
+        self.assertEqual(result, None)
+        cache_info_after_call = registry.get_swappable_settings_name.cache_info()
+        self.assertEqual(cache_info_after_call.currsize, 1)
+        registry.clear_cache()
+        self.assertEqual(
+            registry.get_swappable_settings_name.cache_info().currsize, 0
+        )
+
     def test_models_not_loaded(self):
         """
         apps.get_models() raises an exception if apps.models_ready isn't True.
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Apps.clear_cache() does not clear get_swappable_settings_name cache.
Description
	
We use apps.clear_cache() in django-stubs to be able to reset the previous state on consequential mypy runs.
Code: ​https://github.com/typeddjango/django-stubs/pull/1601/files#diff-c49d8fe2cd0a58fad3c36ab3a88c7745e9622f3098e60cd512953eb17b8a1994R63-R64
But, looks like we don't clear all the object's cache this way, because get_swappable_settings_name (which is a functools._lru_cache_wrapper) is not cleared.
I think that this is not correct. .clear_cache doc states: Clear all internal caches, for methods that alter the app registry.
Looks like that is not the case.
I propose to add: self.get_swappable_settings_name.cache_clear() line to def clear_cache.
If others agree, I will make a PR.
Original discussion: ​https://github.com/typeddjango/django-stubs/pull/1601#discussion_r1246344533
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
