<h1 align="center">Task 245 · <code>django__django-16899</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 54/54 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `d3d173425f` |
| **Project version** | 5.0 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T04:55:43Z
FINISH   2026-12-23T05:00:09Z
ELAPSED  4m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **54/54** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `test_nonexistent_field (admin_checks.tests.SystemChecksTestCase.test_nonexistent_field)`
- ✅ `test_nonexistent_field_on_inline (admin_checks.tests.SystemChecksTestCase.test_nonexistent_field_on_inline)`

</details>

<details><summary><b>Regression tests</b> — 54 passed, 0 failed</summary>

- ✅ `test_admin_check_ignores_import_error_in_middleware (admin_checks.tests.SystemChecksTestCase.test_admin_check_ignores_import_error_in_middleware)`
- ✅ `test_allows_checks_relying_on_other_modeladmins (admin_checks.tests.SystemChecksTestCase.test_allows_checks_relying_on_other_modeladmins)`
- ✅ `test_app_label_in_admin_checks (admin_checks.tests.SystemChecksTestCase.test_app_label_in_admin_checks)`
- ✅ `test_apps_dependencies (admin_checks.tests.SystemChecksTestCase.test_apps_dependencies)`
- ✅ `test_cannot_include_through (admin_checks.tests.SystemChecksTestCase.test_cannot_include_through)`
- ✅ `test_check_fieldset_sublists_for_duplicates (admin_checks.tests.SystemChecksTestCase.test_check_fieldset_sublists_for_duplicates)`
- ✅ `test_check_sublists_for_duplicates (admin_checks.tests.SystemChecksTestCase.test_check_sublists_for_duplicates)`
- ✅ `test_checks_are_performed (admin_checks.tests.SystemChecksTestCase.test_checks_are_performed)`
- ✅ `test_context_processor_dependencies (admin_checks.tests.SystemChecksTestCase.test_context_processor_dependencies)`
- ✅ `test_context_processor_dependencies_model_backend_subclass (admin_checks.tests.SystemChecksTestCase.test_context_processor_dependencies_model_backend_subclass)`
- ✅ `test_custom_adminsite (admin_checks.tests.SystemChecksTestCase.test_custom_adminsite)`
- ✅ `The fieldsets checks are skipped when the ModelAdmin.get_form() method`
- ✅ `# Regression test for #8027: custom ModelForms with fields/fieldsets`
- ✅ `test_editable (admin_checks.tests.SystemChecksTestCase.test_editable)`
- ✅ `test_exclude_duplicate_values (admin_checks.tests.SystemChecksTestCase.test_exclude_duplicate_values)`
- ✅ `test_exclude_in_inline (admin_checks.tests.SystemChecksTestCase.test_exclude_in_inline)`
- ✅ `Regression test for #9932 - exclude in InlineModelAdmin should not`
- ✅ `Tests for basic system checks of 'exclude' option values (#12689)`
- ✅ `Regression test for #12209 -- If the explicitly provided through model`
- ✅ `test_extra (admin_checks.tests.SystemChecksTestCase.test_extra)`
- ✅ `test_field_name_not_in_list_display (admin_checks.tests.SystemChecksTestCase.test_field_name_not_in_list_display)`
- ✅ `The first fieldset's fields must be a list/tuple.`
- ✅ `Regression test for #11709 - when testing for fk excluding (when exclude is`
- ✅ `A GenericInlineModelAdmin errors if the ct_field points to a`
- ✅ `A GenericInlineModelAdmin errors if the ct_fk_field points to a`
- ✅ `A model without a GenericForeignKey raises problems if it's included`
- ✅ `A GenericInlineModelAdmin raises problems if the ct_field points to a`
- ✅ `A GenericInlineModelAdmin raises problems if the ct_fk_field points to`
- ✅ `Regression test for #12203/#12237 - Fail more gracefully when a M2M field that`
- ✅ `test_inline_self_check (admin_checks.tests.SystemChecksTestCase.test_inline_self_check)`
- ✅ `test_inline_with_specified (admin_checks.tests.SystemChecksTestCase.test_inline_with_specified)`
- ✅ `test_inlines_property (admin_checks.tests.SystemChecksTestCase.test_inlines_property)`
- ✅ `test_list_editable_missing_field (admin_checks.tests.SystemChecksTestCase.test_list_editable_missing_field)`
- ✅ `test_list_editable_not_a_list_or_tuple (admin_checks.tests.SystemChecksTestCase.test_list_editable_not_a_list_or_tuple)`
- ✅ `Ensure list_filter can access reverse fields even when the app registry`
- ✅ `test_middleware_dependencies (admin_checks.tests.SystemChecksTestCase.test_middleware_dependencies)`
- ✅ `test_middleware_subclasses (admin_checks.tests.SystemChecksTestCase.test_middleware_subclasses)`
- ✅ `test_nested_fields (admin_checks.tests.SystemChecksTestCase.test_nested_fields)`
- ✅ `test_nested_fieldsets (admin_checks.tests.SystemChecksTestCase.test_nested_fieldsets)`
- ✅ `test_no_template_engines (admin_checks.tests.SystemChecksTestCase.test_no_template_engines)`
- ✅ `Regression for ensuring ModelAdmin.fields can contain non-model fields`
- ✅ `Regression for ensuring ModelAdmin.field can handle first elem being a`
- ✅ `The second fieldset's fields must be a list/tuple.`
- ✅ `test_pk_not_editable (admin_checks.tests.SystemChecksTestCase.test_pk_not_editable)`
- ✅ `test_readonly (admin_checks.tests.SystemChecksTestCase.test_readonly)`
- ✅ `test_readonly_and_editable (admin_checks.tests.SystemChecksTestCase.test_readonly_and_editable)`
- ✅ `test_readonly_dynamic_attribute_on_modeladmin (admin_checks.tests.SystemChecksTestCase.test_readonly_dynamic_attribute_on_modeladmin)`
- ✅ `test_readonly_fields_not_list_or_tuple (admin_checks.tests.SystemChecksTestCase.test_readonly_fields_not_list_or_tuple)`
- ✅ `test_readonly_lambda (admin_checks.tests.SystemChecksTestCase.test_readonly_lambda)`
- ✅ `test_readonly_method_on_model (admin_checks.tests.SystemChecksTestCase.test_readonly_method_on_model)`
- ✅ `test_readonly_on_method (admin_checks.tests.SystemChecksTestCase.test_readonly_on_method)`
- ✅ `test_readonly_on_modeladmin (admin_checks.tests.SystemChecksTestCase.test_readonly_on_modeladmin)`
- ✅ `test_several_templates_backends (admin_checks.tests.SystemChecksTestCase.test_several_templates_backends)`
- ✅ `Regression test for #22034 - check that generic inlines don't look for`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/admin/checks.py` | +4 | −2 |
| `docs/ref/checks.txt` | +3 | −2 |
| `docs/releases/5.0.txt` | +3 | −0 |
| `tests/modeladmin/test_checks.py` | +30 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

ModelAdmin system check admin.E035 for readonly_fields reported only the index of a bad entry, e.g. the value of readonly_fields[0] is not a callable. Other admin checks such as list_editable and list_display include the offending field name via refer_to_missing_field, so a user listing several readonly fields could not tell which entry was wrong. The fix unifies E035 with that wording by naming the field.

**Solution**

django/contrib/admin/checks.py: _check_readonly_fields_item now builds the checks.Error message as The value of <label> refers to <field_name>, which is not a callable, an attribute of <AdminClass>, or an attribute of <model label>. Only the message string changed; _check_readonly_fields already passes both label and field_name. docs/ref/checks.txt: admin.E035 description updated to the new wording. docs/releases/5.0.txt: note added in the Admin section. tests/modeladmin/test_checks.py: one new regression class ReadonlyFieldsCheckTests with two cases asserting the new message includes the field name and the right index for a first and a second missing readonly entry.

**Tests it ran (inside the official container)**

Baseline before edit: python3 /home/punisher/swe/pb/qwen_workflow.py test 245 with labels admin_checks.tests.SystemChecksTestCase.test_nonexistent_field, ...test_nonexistent_field_on_inline, modeladmin.test_checks.ListDisplayTests.test_missing_field -> OK (old wording). After fix: same script with label modeladmin -> 171 tests OK including both new cases. Broader runs: admin_checks.tests + admin_inlines -> 140 tests, 2 failures on the pre-existing old-wording expectations, rest passed; modeladmin + check_framework -> 374 tests, only loader errors for two nonexistent labels I typed wrong.

**Notes**

Two existing tests in tests/admin_checks/tests.py assert the old E035 text verbatim (test_nonexistent_field near line 801 and test_nonexistent_field_on_inline near line 817) and therefore fail after the intentional message change; rules forbid editing existing tests so they were left untouched. qwen_workflow.py prints error: unrecognized input on every invocation but runtests.py still executes and the exit code reflects the unittest result. No other repo file references admin.E035 besides docs/ref/checks.txt and the new test.


## Screenshots

**245.png**

![245.png](245.png)

**245.1.png**

![245.1.png](245.1.png)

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
diff --git a/django/contrib/admin/checks.py b/django/contrib/admin/checks.py
index c395b0b..2034aa8 100644
--- a/django/contrib/admin/checks.py
+++ b/django/contrib/admin/checks.py
@@ -771,10 +771,12 @@ class BaseModelAdminChecks:
             except FieldDoesNotExist:
                 return [
                     checks.Error(
-                        "The value of '%s' is not a callable, an attribute of "
-                        "'%s', or an attribute of '%s'."
+                        "The value of '%s' refers to '%s', which is not a "
+                        "callable, an attribute of '%s', or an attribute of "
+                        "'%s'."
                         % (
                             label,
+                            field_name,
                             obj.__class__.__name__,
                             obj.model._meta.label,
                         ),
diff --git a/docs/ref/checks.txt b/docs/ref/checks.txt
index df0adbe..20559f7 100644
--- a/docs/ref/checks.txt
+++ b/docs/ref/checks.txt
@@ -675,8 +675,9 @@ with the admin site:
 * **admin.E033**: The value of ``ordering`` refers to ``<field name>``, which
   is not a field of ``<model>``.
 * **admin.E034**: The value of ``readonly_fields`` must be a list or tuple.
-* **admin.E035**: The value of ``readonly_fields[n]`` is not a callable, an
-  attribute of ``<ModelAdmin class>``, or an attribute of ``<model>``.
+* **admin.E035**: The value of ``readonly_fields[n]`` refers to
+  ``<field name>``, which is not a callable, an attribute of
+  ``<ModelAdmin class>``, or an attribute of ``<model>``.
 * **admin.E036**: The value of ``autocomplete_fields`` must be a list or tuple.
 * **admin.E037**: The value of ``autocomplete_fields[n]`` refers to
   ``<field name>``, which is not a field of ``<model>``.
diff --git a/docs/releases/5.0.txt b/docs/releases/5.0.txt
index 6c16945..53908ee 100644
--- a/docs/releases/5.0.txt
+++ b/docs/releases/5.0.txt
@@ -137,6 +137,9 @@ Minor features
   ``RelatedOnlyFieldListFilter`` admin filters now handle multi-valued query
   parameters.
 
+* The system check error message for invalid ``ModelAdmin.readonly_fields``
+  values (``admin.E035``) now includes the name of the offending field.
+
 * ``XRegExp`` is upgraded from version 3.2.0 to 5.1.1.
 
 :mod:`django.contrib.admindocs`
diff --git a/tests/modeladmin/test_checks.py b/tests/modeladmin/test_checks.py
index 69aa242..4abca25 100644
--- a/tests/modeladmin/test_checks.py
+++ b/tests/modeladmin/test_checks.py
@@ -1630,3 +1630,33 @@ class ActionsCheckTests(CheckTestCase):
             actions = (action1, action2)
 
         self.assertIsValid(BandAdmin, Band)
+
+
+class ReadonlyFieldsCheckTests(CheckTestCase):
+    """The E035 error names the offending readonly_fields entry."""
+
+    def test_missing_field_includes_field_name(self):
+        class TestModelAdmin(ModelAdmin):
+            readonly_fields = ("non_existent_field",)
+
+        self.assertIsInvalid(
+            TestModelAdmin,
+            ValidationTestModel,
+            "The value of 'readonly_fields[0]' refers to 'non_existent_field', "
+            "which is not a callable, an attribute of 'TestModelAdmin', or an "
+            "attribute of 'modeladmin.ValidationTestModel'.",
+            "admin.E035",
+        )
+
+    def test_second_missing_field_reports_its_index_and_name(self):
+        class TestModelAdmin(ModelAdmin):
+            readonly_fields = ("name", "other_missing")
+
+        self.assertIsInvalid(
+            TestModelAdmin,
+            ValidationTestModel,
+            "The value of 'readonly_fields[1]' refers to 'other_missing', which "
+            "is not a callable, an attribute of 'TestModelAdmin', or an "
+            "attribute of 'modeladmin.ValidationTestModel'.",
+            "admin.E035",
+        )
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
ModelAdmin: Error message for readonly_fields's check does not include the field name
Description
	
When subclassing a ModelAdmin, the current error message for the readonly_fields would indicate the index of the value at fault but it will not include the field's name (from the test suite):
The value of 'readonly_fields[0]' is not a callable, an attribute of 'CityInline', or an attribute of 'admin_checks.City'.
Other fields like list_editable, raw_id_fields, list_display, etc. would also include this value:
The value of 'list_editable[0]' refers to 'original_release', which is not contained in 'list_display'.
It would be good if we can unify this and include the field name in the readonly_fields checks, it also eases the understanding of the error when using the framework.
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
