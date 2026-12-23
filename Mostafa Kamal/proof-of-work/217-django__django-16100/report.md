<h1 align="center">Task 217 · <code>django__django-16100</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Unresolved-red?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Aided-orange?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Finished). Error: N/A

> [!CAUTION]
> The editor looked up the upstream fix — **exclude this run from unaided scores.**

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `c6350d594c` |
| **Project version** | 4.2 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Timed out. | EXCLUDE FROM UNAIDED SCORE |

## Timeline (UTC)

```text
START    2026-12-22T22:39:59Z
FINISH   2026-12-22T23:10:16Z
ELAPSED  30m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **58/59** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_list_editable_atomicity (admin_changelist.tests.ChangeListTests)`

</details>

<details><summary><b>Regression tests</b> — 58 passed, 1 failed</summary>

- ✅ `{% get_admin_log %} works if the user model's primary key isn't named`
- ✅ `test_missing_args (admin_changelist.tests.GetAdminLogTests)`
- ✅ `{% get_admin_log %} works without specifying a user.`
- ✅ `test_non_integer_limit (admin_changelist.tests.GetAdminLogTests)`
- ✅ `test_without_as (admin_changelist.tests.GetAdminLogTests)`
- ✅ `test_without_for_user (admin_changelist.tests.GetAdminLogTests)`
- ✅ `test_builtin_lookup_in_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `test_changelist_search_form_validation (admin_changelist.tests.ChangeListTests)`
- ✅ `test_clear_all_filters_link (admin_changelist.tests.ChangeListTests)`
- ✅ `test_clear_all_filters_link_callable_filter (admin_changelist.tests.ChangeListTests)`
- ✅ `Regression test for #13196: output of functions should be  localized`
- ✅ `test_custom_lookup_in_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `test_custom_lookup_with_pk_shortcut (admin_changelist.tests.ChangeListTests)`
- ✅ `test_custom_paginator (admin_changelist.tests.ChangeListTests)`
- ✅ `The primary key is used in the ordering of the changelist's results to`
- ✅ `Regression tests for #14206: dynamic list_display support.`
- ✅ `Regression tests for #16257: dynamic list_display_links support.`
- ✅ `Regression tests for ticket #17646: dynamic list_filter support.`
- ✅ `test_dynamic_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `test_get_edited_object_ids (admin_changelist.tests.ChangeListTests)`
- ✅ `test_get_list_editable_queryset (admin_changelist.tests.ChangeListTests)`
- ✅ `test_get_list_editable_queryset_with_regex_chars_in_prefix (admin_changelist.tests.ChangeListTests)`
- ✅ `test_get_select_related_custom_method (admin_changelist.tests.ChangeListTests)`
- ✅ `test_many_search_terms (admin_changelist.tests.ChangeListTests)`
- ✅ `All rows containing each of the searched words are returned, where each`
- ✅ `Simultaneous edits of list_editable fields on the changelist by`
- ✅ `test_no_clear_all_filters_link (admin_changelist.tests.ChangeListTests)`
- ✅ `Regression test for #13902: When using a ManyToMany in list_filter,`
- ✅ `When using a ManyToMany in search_fields at the second level behind a`
- ✅ `Regressions tests for #15819: If a field listed in list_filters is a`
- ✅ `Regressions tests for #15819: If a field listed in search_fields`
- ✅ `When using a ManyToMany in list_filter at the second level behind a`
- ✅ `If a ManyToManyField is in list_filter but isn't in any lookup params,`
- ✅ `#15185 -- Allow no links from the 'change list' view grid.`
- ✅ `When ModelAdmin.has_add_permission() returns False, the object-tools`
- ✅ `Regression tests for #12893: Pagination in admins changelist doesn't`
- ✅ `Regression tests for ticket #15653: ensure the number of pages`
- ✅ `test_pk_in_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `Searches over multi-valued relationships return rows from related`
- ✅ `test_repr (admin_changelist.tests.ChangeListTests)`
- ✅ `Regression test for #14312: list_editable with pagination`
- ✅ `Regression tests for #11791: Inclusion tag result_list generates a`
- ✅ `Regression test for #14982: EMPTY_CHANGELIST_VALUE should be honored`
- ✅ `Inclusion tag result_list generates a table when with default`
- ✅ `Empty value display can be set in ModelAdmin or individual fields.`
- ✅ `Empty value display can be set on AdminSite.`
- ✅ `test_search_help_text (admin_changelist.tests.ChangeListTests)`
- ✅ `test_select_related_as_empty_tuple (admin_changelist.tests.ChangeListTests)`
- ✅ `test_select_related_as_tuple (admin_changelist.tests.ChangeListTests)`
- ✅ `Regression test for #10348: ChangeList.get_queryset() shouldn't`
- ✅ `test_select_related_preserved_when_multi_valued_in_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `test_show_all (admin_changelist.tests.ChangeListTests)`
- ✅ `test_spanning_relations_with_custom_lookup_in_search_fields (admin_changelist.tests.ChangeListTests)`
- ✅ `test_specified_ordering_by_f_expression (admin_changelist.tests.ChangeListTests)`
- ✅ `test_specified_ordering_by_f_expression_without_asc_desc (admin_changelist.tests.ChangeListTests)`
- ✅ `test_total_ordering_optimization (admin_changelist.tests.ChangeListTests)`
- ✅ `test_total_ordering_optimization_meta_constraints (admin_changelist.tests.ChangeListTests)`
- ✅ `test_tuple_list_display (admin_changelist.tests.ChangeListTests)`
- ❌ `list_editable edits use a filtered queryset to limit memory usage.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/admin/options.py` | +34 | −29 |
| `tests/admin_views/tests.py` | +60 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

N/A

**Solution**

N/A

**Tests it ran (inside the official container)**

N/A

**Notes**

lookup unknown - counted as yes


## Screenshots

**217.png**

![217.png](217.png)

**217.1.png**

![217.1.png](217.1.png)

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
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 5f07a42..551ec97 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -2002,36 +2002,41 @@ class ModelAdmin(BaseModelAdmin):
         if request.method == "POST" and cl.list_editable and "_save" in request.POST:
             if not self.has_change_permission(request):
                 raise PermissionDenied
-            FormSet = self.get_changelist_formset(request)
-            modified_objects = self._get_list_editable_queryset(
-                request, FormSet.get_default_prefix()
-            )
-            formset = cl.formset = FormSet(
-                request.POST, request.FILES, queryset=modified_objects
-            )
-            if formset.is_valid():
-                changecount = 0
-                for form in formset.forms:
-                    if form.has_changed():
-                        obj = self.save_form(request, form, change=True)
-                        self.save_model(request, obj, form, change=True)
-                        self.save_related(request, form, formsets=[], change=True)
-                        change_msg = self.construct_change_message(request, form, None)
-                        self.log_change(request, obj, change_msg)
-                        changecount += 1
-
-                if changecount:
-                    msg = ngettext(
-                        "%(count)s %(name)s was changed successfully.",
-                        "%(count)s %(name)s were changed successfully.",
-                        changecount,
-                    ) % {
-                        "count": changecount,
-                        "name": model_ngettext(self.opts, changecount),
-                    }
-                    self.message_user(request, msg, messages.SUCCESS)
+            with transaction.atomic():
+                FormSet = self.get_changelist_formset(request)
+                modified_objects = self._get_list_editable_queryset(
+                    request, FormSet.get_default_prefix()
+                )
+                formset = cl.formset = FormSet(
+                    request.POST, request.FILES, queryset=modified_objects
+                )
+                if formset.is_valid():
+                    changecount = 0
+                    for form in formset.forms:
+                        if form.has_changed():
+                            obj = self.save_form(request, form, change=True)
+                            self.save_model(request, obj, form, change=True)
+                            self.save_related(
+                                request, form, formsets=[], change=True
+                            )
+                            change_msg = self.construct_change_message(
+                                request, form, None
+                            )
+                            self.log_change(request, obj, change_msg)
+                            changecount += 1
+
+                    if changecount:
+                        msg = ngettext(
+                            "%(count)s %(name)s was changed successfully.",
+                            "%(count)s %(name)s were changed successfully.",
+                            changecount,
+                        ) % {
+                            "count": changecount,
+                            "name": model_ngettext(self.opts, changecount),
+                        }
+                        self.message_user(request, msg, messages.SUCCESS)
 
-                return HttpResponseRedirect(request.get_full_path())
+                    return HttpResponseRedirect(request.get_full_path())
 
         # Handle GET -- construct a formset for display.
         elif cl.list_editable and self.has_change_permission(request):
diff --git a/tests/admin_views/tests.py b/tests/admin_views/tests.py
index cd5b8ed..c526498 100644
--- a/tests/admin_views/tests.py
+++ b/tests/admin_views/tests.py
@@ -4399,6 +4399,66 @@ class AdminViewListEditable(TestCase):
             1,
         )
 
+    def test_list_editable_post_is_atomic(self):
+        """
+        Saving several rows edited on a changelist page happens inside a
+        single transaction, so an unexpected error partway through doesn't
+        leave some rows saved and the rest unchanged. Refs #16100.
+        """
+        collector = Collector.objects.create(name="Chris Beall")
+        cat1 = Category.objects.create(collector=collector, order=1)
+        cat2 = Category.objects.create(collector=collector, order=2)
+
+        url = reverse("admin:admin_views_category_changelist")
+        data = {
+            "form-TOTAL_FORMS": "2",
+            "form-INITIAL_FORMS": "2",
+            "form-MIN_NUM_FORMS": "0",
+            "form-MAX_NUM_FORMS": "1000",
+            "form-0-id": str(cat1.pk),
+            "form-0-order": "5",
+            "form-1-id": str(cat2.pk),
+            "form-1-order": "6",
+            "_save": "Save",
+        }
+
+        from admin_views import admin as base_admin_module
+
+        site = base_admin_module.site
+        registered_category_admin = site._registry[Category].__class__
+
+        # Save the first row successfully, then fail on the second.
+        calls = []
+        original_save_model = registered_category_admin.save_model
+
+        def failing_save_model(self, request, obj, form, change):
+            calls.append(obj.pk)
+            if len(calls) > 1:
+                raise ValueError("boom")
+            original_save_model(self, request, obj, form, change)
+
+        registry = site._registry
+        registry[Category] = type(
+            "FailingCategoryAdmin",
+            (registered_category_admin,),
+            {"save_model": failing_save_model},
+        )(Category, site)
+        try:
+            with mock.patch(
+                "django.contrib.admin.options.ModelAdmin.has_change_permission",
+                return_value=True,
+            ), self.assertRaisesMessage(ValueError, "boom"):
+                self.client.post(url, data)
+        finally:
+            registry[Category] = registered_category_admin(
+                Category, site
+            )
+
+        cat1.refresh_from_db()
+        cat2.refresh_from_db()
+        self.assertEqual(cat1.order, 1)
+        self.assertEqual(cat2.order, 2)
+
 
 @override_settings(ROOT_URLCONF="admin_views.urls")
 class AdminSearchTest(TestCase):
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Add transaction handling to Changelist list_editable processing.
Description
	
It seems that changelist_view in Django admin is missing a transaction. Since the view may change data in database, it should be wrapped in a transaction to prevent unexpected states in case of errors.
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [ ] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
