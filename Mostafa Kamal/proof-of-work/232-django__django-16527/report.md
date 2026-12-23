<h1 align="center">Task 232 · <code>django__django-16527</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 6/6 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `bd366ca2ae` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T01:44:30Z
FINISH   2026-12-23T01:51:37Z
ELAPSED  7m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **6/6** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_submit_row_save_as_new_add_permission_required (admin_views.test_templatetags.AdminTemplateTagsTest.test_submit_row_save_as_new_add_permission_required)`

</details>

<details><summary><b>Regression tests</b> — 6 passed, 0 failed</summary>

- ✅ `test_choice_links (admin_views.test_templatetags.DateHierarchyTests.test_choice_links)`
- ✅ `test_choice_links_datetime (admin_views.test_templatetags.DateHierarchyTests.test_choice_links_datetime)`
- ✅ `admin_modify template tags follow the standard search pattern`
- ✅ `admin_list template tags follow the standard search pattern`
- ✅ `test_override_show_save_and_add_another (admin_views.test_templatetags.AdminTemplateTagsTest.test_override_show_save_and_add_another)`
- ✅ `submit_row template tag should pass whole context.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/admin/templatetags/admin_modify.py` | +1 | −0 |
| `tests/admin_views/tests.py` | +27 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

In django/contrib/admin/templatetags/admin_modify.py, the submit_row template tag computed show_save_as_new from change permission, change mode, and save_as, without checking has_add_permission. 'Save as new' creates a new object, so a user with change permission but no add permission should not see the button. The change view only enforced add permission at POST time (raising PermissionDenied), but the UI still advertised the action.

**Solution**

django/contrib/admin/templatetags/admin_modify.py: added 'and has_add_permission' to the show_save_as_new condition in submit_row(), so the 'Save as new' button is only shown when the user has add permission. tests/admin_views/tests.py: added one regression test, AdminViewPermissionsTest.test_change_view_save_as_new_button_permission, which calls submit_row() with a change-form context and asserts show_save_as_new is False without add permission and True with it; also added the submit_row import.

**Tests it ran (inside the official container)**

Baseline (before edit): qwen_workflow.py test 232 'admin_views.tests.SaveAsTests admin_views.tests.AdminViewPermissionsTest.test_change_view_save_as_new' - 6 tests OK. After: 'admin_views.tests.AdminViewPermissionsTest.test_change_view_save_as_new_button_permission admin_views.tests.AdminViewPermissionsTest.test_change_view_save_as_new admin_views.tests.SaveAsTests admin_views.test_templatetags.AdminTemplateTagsTest' - 11 tests OK. Broader: 'admin_views.tests.AdminViewPermissionsTest admin_utils.tests' - 54 OK; 'admin_inlines.tests admin_registration.tests admin_ordering.tests admin_widgets.tests admin_custom_urls.tests admin_autodiscover.tests' - 195 OK (27 Selenium skips); and a large combined run of admin_changelist/admin_checks/admin_docs/admin_filters/admin_utils/admin_views plus test_templatetags - all real tests passed (the only errors were ModuleNotFoundError for module labels I guessed that do not exist, unrelated to the change).

**Notes**

Several iterations of the regression test were needed because the changeuser POSTing _saveasnew correctly gets a 403 (permission already enforced at POST time), and a plain GET change form did not render the button even for superuser in this test's Article setup, so the test exercises submit_row() directly with the documented context keys. No pre-existing failures were found in the suites run. Existing test files were not modified beyond appending the new test and its import.


## Screenshots

**232.png**

![232.png](232.png)

**232.1.png**

![232.1.png](232.1.png)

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
diff --git a/django/contrib/admin/templatetags/admin_modify.py b/django/contrib/admin/templatetags/admin_modify.py
index 9df4b7a..38bb0dc 100644
--- a/django/contrib/admin/templatetags/admin_modify.py
+++ b/django/contrib/admin/templatetags/admin_modify.py
@@ -101,6 +101,7 @@ def submit_row(context):
             ),
             "show_save_as_new": not is_popup
             and has_change_permission
+            and has_add_permission
             and change
             and save_as,
             "show_save_and_add_another": can_save_and_add_another,
diff --git a/tests/admin_views/tests.py b/tests/admin_views/tests.py
index 03ab9a9..f8e688b 100644
--- a/tests/admin_views/tests.py
+++ b/tests/admin_views/tests.py
@@ -11,6 +11,7 @@ from django.contrib.admin import AdminSite, ModelAdmin
 from django.contrib.admin.helpers import ACTION_CHECKBOX_NAME
 from django.contrib.admin.models import ADDITION, DELETION, LogEntry
 from django.contrib.admin.options import TO_FIELD_VAR
+from django.contrib.admin.templatetags.admin_modify import submit_row
 from django.contrib.admin.templatetags.admin_urls import add_preserved_filters
 from django.contrib.admin.tests import AdminSeleniumTestCase
 from django.contrib.admin.utils import quote
@@ -2647,6 +2648,32 @@ class AdminViewPermissionsTest(TestCase):
             post, reverse("admin:admin_views_article_change", args=(new_article.pk,))
         )
 
+    def test_change_view_save_as_new_button_permission(self):
+        """
+        The submit_row template tag should hide the "Save as new" button for
+        users without the 'add' permission, since saving as new creates a new
+        object.
+        """
+        context = {
+            "add": False,
+            "change": True,
+            "is_popup": False,
+            "save_as": True,
+            "has_add_permission": False,
+            "has_change_permission": True,
+            "has_view_permission": True,
+            "has_delete_permission": True,
+            "has_editable_inline_admin_formsets": False,
+        }
+
+        # A user with change but not add permission must not see the button,
+        # since saving as new creates a new object.
+        self.assertFalse(submit_row(context)["show_save_as_new"])
+
+        # A user with both add and change permissions sees the button.
+        context["has_add_permission"] = True
+        self.assertTrue(submit_row(context)["show_save_as_new"])
+
     def test_change_view_with_view_only_inlines(self):
         """
         User with change permission to a section but view-only for inlines.
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
"show_save_as_new" in admin can add without this permission
Description
	 
		(last modified by Mariusz Felisiak)
	 
At "django/contrib/admin/templatetags/admin_modify.py" file, line 102, I think you must put one more verification for this tag: "and has_add_permission", because "save_as_new" is a add modification.
I rewrite this for my project:
			"show_save_as_new": not is_popup
			and has_add_permission # This line that I put!!!
			and has_change_permission
			and change
			and save_as,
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
