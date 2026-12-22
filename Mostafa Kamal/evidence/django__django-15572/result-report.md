# Result Report — django__django-15572

## Task metadata

- instance_id: django__django-15572
- task_number: 201 (SWE-bench Verified, dataset order)
- repo: django/django
- base_commit: 0b31e024873681e187b574fe1c4afe5e48aeeecf
- suite: SWE-bench Verified
- workspace_path: tasks/201_django__django-15572/repo

## Execution details

- tester: Mostafa Kamal
- test_date: 2026-12-22
- editor_version: 1.110.33
- model: Qwen 4
- effort: High (as displayed in model picker: Qwen 4 High)
- started_at_utc: 2026-12-22T11:17:00Z
- finished_at_utc: 2026-12-22T11:20:00Z
- elapsed: ~3m (approx)
- time_limit: N/A
- status: Finished
- lookup_upstream_fix: no
- error_message: N/A
- notes: No interruptions; start/end noted by hand (17:17 to about 17:20 UTC+6) before automation existed

## Official grading (SWE-bench Docker harness)

- resolved: True
- patch_successfully_applied: True
- FAIL_TO_PASS: 1/1
- PASS_TO_PASS: 10/10

### FAIL_TO_PASS

Passed (1):

- `test_template_dirs_ignore_empty_path (template_tests.test_autoreloader.TemplateReloadTests)`

Failed (0):

- none

### PASS_TO_PASS

Passed (10):

- `test_get_template_directories (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- `test_reset_all_loaders (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- `test_watch_for_template_changes (template_tests.test_autoreloader.Jinja2TemplateReloadTests)`
- `test_get_template_directories (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_non_template_changed (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_non_template_changed_in_template_directory (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_reset_all_loaders (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_template_changed (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_template_dirs_normalized_to_paths (template_tests.test_autoreloader.TemplateReloadTests)`
- `test_watch_for_template_changes (template_tests.test_autoreloader.TemplateReloadTests)`

Failed (0):

- none

## Files modified

- 2  2  django/template/autoreload.py
- 14  0  tests/template_tests/test_autoreloader.py

## Evidence

![2-final.png](2-final.png)

- Patch file: `fix.diff`
- Official grading JSON: `official-report.json`

## Patch produced by the editor (fix.diff)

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

## Prompt given to the editor (prompt.txt)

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
