<h1 align="center">Task 201 · <code>django__django-15572</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 10/10 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `0b31e02487` |
| **Project version** | 4.1 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High (as displayed in model picker: Qwen 4 High) |
| **Notes** | No interruptions; start/end noted by hand (17:17 to about 17:20 UTC+6) before automation existed |

## Timeline (UTC)

```text
START    2026-12-22T11:17:00Z
FINISH   2026-12-22T11:20:00Z
ELAPSED  ~3m (approx)   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **10/10** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_template_dirs_ignore_empty_path (template_tests.test_autoreloader.TemplateReloadTests)`

</details>

<details><summary><b>Regression tests</b> — 10 passed, 0 failed</summary>

- ✅ `test_get_template_directories (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- ✅ `test_reset_all_loaders (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- ✅ `test_watch_for_template_changes (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- ✅ `test_get_template_directories (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_non_template_changed (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_non_template_changed_in_template_directory (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_reset_all_loaders (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_template_changed (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_template_dirs_normalized_to_paths (template_tests.test_autoreloader.TemplateReloadTests)`
- ✅ `test_watch_for_template_changes (template_tests.test_autoreloader.TemplateReloadTests)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/template/autoreload.py` | +2 | −2 |
| `tests/template_tests/test_autoreloader.py` | +14 | −0 |

## Screenshots

**2-final.png**

![2-final.png](2-final.png)

## Files in this folder

| File | What it is |
|---|---|
| [fix.diff](fix.diff) | the exact patch the editor produced |
| [official-report.json](official-report.json) | raw SWE-bench grading output |

<details><summary><b>Patch produced by the editor</b></summary>

```diff
diff --git a/django/template/autoreload.py b/django/template/autoreload.py
index 84c8554..f3fd704 100644
--- a/django/template/autoreload.py
+++ b/django/template/autoreload.py
@@ -17,7 +17,7 @@ def get_template_directories():
         if not isinstance(backend, DjangoTemplates):
             continue
 
-        items.update(cwd / to_path(dir) for dir in backend.engine.dirs)
+        items.update(cwd / to_path(dir) for dir in backend.engine.dirs if dir)
 
         for loader in backend.engine.template_loaders:
             if not hasattr(loader, "get_dirs"):
@@ -25,7 +25,7 @@ def get_template_directories():
             items.update(
                 cwd / to_path(directory)
                 for directory in loader.get_dirs()
-                if not is_django_path(directory)
+                if directory and not is_django_path(directory)
             )
     return items
 
diff --git a/tests/template_tests/test_autoreloader.py b/tests/template_tests/test_autoreloader.py
index cc2c3f5..ce7b8ee 100644
--- a/tests/template_tests/test_autoreloader.py
+++ b/tests/template_tests/test_autoreloader.py
@@ -76,6 +76,20 @@ class TemplateReloadTests(SimpleTestCase):
             },
         )
 
+    @override_settings(
+        TEMPLATES=[
+            {
+                "DIRS": [""],
+                "BACKEND": "django.template.backends.django.DjangoTemplates",
+            }
+        ]
+    )
+    @mock.patch("django.template.autoreload.reset_loaders")
+    def test_empty_template_dir_is_ignored(self, mock_reset):
+        self.assertIsNone(autoreload.template_changed(None, Path(__file__)))
+        mock_reset.assert_not_called()
+        self.assertNotIn(Path.cwd(), autoreload.get_template_directories())
+
     @mock.patch("django.template.loaders.base.Loader.reset")
     def test_reset_all_loaders(self, mock_reset):
         autoreload.reset_loaders()
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Django 3.2.4+ autoreload breaks on empty string in TEMPLATES DIRS.
Description
	
Django versions > 3.2.3 changes the way template dirs are handled, they are now normalized using pathlib.Path.
People having an invalid value in TEMPLATESDIRS? will notice that autoreload stops working.
"DIRS": os.getenv("TEMPLATES_DIRS", "").split(",") # wrong, should be filter(None, os.getenv("TEMPLATES_DIRS", "").split(","))
or anything else that produces this:
"DIRS": [''] # wrong
will break autoreload.
This happens because django/template/autoreload.py::template_changed was previously comparing the empty string to a directory, and would never match. Now the normalization transforms the empty string into the root of the project. The result is that template_changed() will now always return True, preventing the autoreload when the app code changes
Change that produced the regression
https://code.djangoproject.com/ticket/32744
Commits in main and stable/3.2.x:
​https://github.com/django/django/commit/68357b2ca9e88c40fc00d848799813241be39129
​https://github.com/django/django/commit/c0d506f5ef253f006dbff0b0092c8eecbd45eedf
Previous reports
[Server Reload Error...](https://code.djangoproject.com/ticket/33285)
[Auto-reload not detecting changes in Django 3.2](https://code.djangoproject.com/ticket/33266)
[Autoreloader doesn't work on Windows 10](https://code.djangoproject.com/ticket/32630)
```

</details>

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
