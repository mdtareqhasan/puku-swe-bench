<h1 align="center">Task 210 · <code>django__django-15916</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Unresolved-red?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Finished). Error: N/A

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `88e67a54b7` |
| **Project version** | 4.2 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T20:35:47Z
FINISH   2026-12-22T20:38:33Z
ELAPSED  2m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/2** |
| Regression tests (PASS → PASS) | **149/149** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 1 passed, 1 failed</summary>

- ✅ `test_custom_callback_from_base_form_meta (model_forms.tests.FormFieldCallbackTests)`
- ❌ `test_custom_callback_in_meta (model_forms.tests.FormFieldCallbackTests)`

</details>

<details><summary><b>Regression tests</b> — 149 passed, 0 failed</summary>

- ✅ `test_modelform_factory_metaclass (model_forms.tests.CustomMetaclassTestCase)`
- ✅ `Regression test for #12960. Make sure the cleaned_data returned from`
- ✅ `Regression for #12596: Calling super from ModelForm.clean() should be`
- ✅ `test_bad_callback (model_forms.tests.FormFieldCallbackTests)`
- ✅ `Using base forms with widgets defined in Meta should not raise errors.`
- ✅ `A custom formfield_callback is used if provided`
- ✅ `Regression for #15315: modelform_factory should accept widgets`
- ✅ `test_inherit_after_custom_callback (model_forms.tests.FormFieldCallbackTests)`
- ✅ `Regression for #19733`
- ✅ `A model ValidationError using the dict form should put the error`
- ✅ `A model ValidationError not using the dict form should put the error`
- ✅ `test_notrequired_overrides_notblank (model_forms.tests.ValidationTest)`
- ✅ `test_validates_with_replaced_field_excluded (model_forms.tests.ValidationTest)`
- ✅ `test_validates_with_replaced_field_not_specified (model_forms.tests.ValidationTest)`
- ✅ `test_field_removal (model_forms.tests.ModelFormInheritanceTests)`
- ✅ `Form fields can be removed in subclasses by setting them to None`
- ✅ `test_form_subclass_inheritance (model_forms.tests.ModelFormInheritanceTests)`
- ✅ `Data for a ManyToManyField is a list rather than a lazy QuerySet.`
- ✅ `test_model_form_applies_localize_to_all_fields (model_forms.tests.LocalizedModelFormTest)`
- ✅ `test_model_form_applies_localize_to_some_fields (model_forms.tests.LocalizedModelFormTest)`
- ✅ `test_model_form_refuses_arbitrary_string (model_forms.tests.LocalizedModelFormTest)`
- ✅ `test_callable_called_each_time_form_is_instantiated (model_forms.tests.LimitChoicesToTests)`
- ✅ `A custom field with a `queryset` attribute but no `limit_choices_to``
- ✅ `test_fields_for_model_applies_limit_choices_to (model_forms.tests.LimitChoicesToTests)`
- ✅ `A ForeignKey can use limit_choices_to as a callable (#2554).`
- ✅ `A ManyToManyField can use limit_choices_to as a callable (#2554).`
- ✅ `test_limit_choices_to_m2m_through (model_forms.tests.LimitChoicesToTests)`
- ✅ `test_limit_choices_to_no_duplicates (model_forms.tests.LimitChoicesToTests)`
- ✅ `test_error_messages_overrides (model_forms.tests.TestFieldOverridesByFormMeta)`
- ✅ `test_field_type_overrides (model_forms.tests.TestFieldOverridesByFormMeta)`
- ✅ `test_help_text_overrides (model_forms.tests.TestFieldOverridesByFormMeta)`
- ✅ `test_label_overrides (model_forms.tests.TestFieldOverridesByFormMeta)`
- ✅ `test_widget_overrides (model_forms.tests.TestFieldOverridesByFormMeta)`
- ✅ `test_big_integer_field (model_forms.tests.ModelOtherFieldTests)`
- ✅ `If the http:// prefix is omitted on form input, the field adds it again.`
- ✅ `When explicitly including a non-editable field in a ModelForm, the`
- ✅ `Check basic URL field validation on model forms`
- ✅ `test_custom_error_messages (model_forms.tests.ModelFormCustomErrorTests)`
- ✅ `test_model_clean_error_messages (model_forms.tests.ModelFormCustomErrorTests)`
- ✅ `test_assignment_of_none (model_forms.tests.ModelOneToOneFieldTests)`
- ✅ `test_assignment_of_none_null_false (model_forms.tests.ModelOneToOneFieldTests)`
- ✅ `test_modelform_onetoonefield (model_forms.tests.ModelOneToOneFieldTests)`
- ✅ `test_modelform_subclassed_model (model_forms.tests.ModelOneToOneFieldTests)`
- ✅ `test_onetoonefield (model_forms.tests.ModelOneToOneFieldTests)`
- ✅ `test_article_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_bad_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_base_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `A ModelForm with a model having ForeignKey(blank=False, null=True)`
- ✅ `test_blank_foreign_key_with_radio (model_forms.tests.ModelFormBaseTest)`
- ✅ `#13776 -- ModelForm's with models having a FK set to null=False and`
- ✅ `test_confused_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_filefield (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_not_populated_on_checkboxselectmultiple (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_not_populated_on_non_empty_value_in_cleaned_data (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_not_populated_on_optional_checkbox_input (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_not_populated_on_selectmultiple (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_populated_on_optional_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_selectdatewidget (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_default_splitdatetime_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `No fields on a ModelForm should actually result in no fields.`
- ✅ `No fields should be set on a model instance if construct_instance`
- ✅ `An argument of fields=() to fields_for_model should return an empty dictionary`
- ✅ `test_exclude_and_validation (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_exclude_fields (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_exclude_fields_with_string (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_exclude_nonexistent_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_extra_declared_field_model_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_extra_field_model_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_extra_field_modelform_factory (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_extra_fields (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_invalid_meta_model (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_limit_fields_with_string (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_limit_nonexistent_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_missing_fields_attribute (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_mixmodel_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_no_model_class (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_non_blank_foreign_key_with_radio (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_orderfields2_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_orderfields_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_override_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_prefixed_form_with_default_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_renderer_kwarg (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_replace_field (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_replace_field_variant_2 (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_replace_field_variant_3 (model_forms.tests.ModelFormBaseTest)`
- ✅ `A ModelForm with a model with a field set to blank=False and the form`
- ✅ `test_save_blank_null_unique_charfield_saves_null (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_subcategory_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_subclassmeta_form (model_forms.tests.ModelFormBaseTest)`
- ✅ `test_abstract_inherited_unique (model_forms.tests.UniqueTest)`
- ✅ `test_abstract_inherited_unique_together (model_forms.tests.UniqueTest)`
- ✅ `Ensure keys and blank character strings are tested for uniqueness.`
- ✅ `Test for primary_key being in the form and failing validation.`
- ✅ `test_inherited_unique (model_forms.tests.UniqueTest)`
- ✅ `test_inherited_unique_for_date (model_forms.tests.UniqueTest)`
- ✅ `test_inherited_unique_together (model_forms.tests.UniqueTest)`
- ✅ `When the same field is involved in multiple unique_together`
- ✅ `test_override_unique_for_date_message (model_forms.tests.UniqueTest)`
- ✅ `test_override_unique_message (model_forms.tests.UniqueTest)`
- ✅ `test_override_unique_together_message (model_forms.tests.UniqueTest)`
- ✅ `test_simple_unique (model_forms.tests.UniqueTest)`
- ✅ `test_unique_for_date (model_forms.tests.UniqueTest)`
- ✅ `If the date for unique_for_* constraints is excluded from the`
- ✅ `test_unique_for_date_with_nullable_date (model_forms.tests.UniqueTest)`
- ✅ `test_unique_null (model_forms.tests.UniqueTest)`
- ✅ `ModelForm test of unique_together constraint`
- ✅ `Forms don't validate unique_together constraints when only part of the`
- ✅ `test_callable_field_default (model_forms.tests.OtherModelFormTests)`
- ✅ `test_choices_type (model_forms.tests.OtherModelFormTests)`
- ✅ `test_foreignkeys_which_use_to_field (model_forms.tests.OtherModelFormTests)`
- ✅ `test_iterable_model_m2m (model_forms.tests.OtherModelFormTests)`
- ✅ `test_media_on_modelform (model_forms.tests.OtherModelFormTests)`
- ✅ `test_model_field_that_returns_none_to_exclude_itself_with_explicit_fields (model_forms.tests.OtherModelFormTests)`
- ✅ `ModelChoiceField should respect a prefetch_related() on its queryset.`
- ✅ `test_clean_does_deduplicate_values (model_forms.tests.ModelMultipleChoiceFieldTests)`
- ✅ `test_model_multiple_choice_field (model_forms.tests.ModelMultipleChoiceFieldTests)`
- ✅ `#22745 -- Make sure that ModelMultipleChoiceField with`
- ✅ `ModelMultipleChoiceField does O(1) queries instead of O(n) (#10156).`
- ✅ `test_model_multiple_choice_required_false (model_forms.tests.ModelMultipleChoiceFieldTests)`
- ✅ `ModelMultipleChoiceField run given validators (#14144).`
- ✅ `Test support of show_hidden_initial by ModelMultipleChoiceField.`
- ✅ `test_show_hidden_initial_changed_queries_efficiently (model_forms.tests.ModelMultipleChoiceFieldTests)`
- ✅ `test_to_field_name_with_initial_data (model_forms.tests.ModelMultipleChoiceFieldTests)`
- ✅ `test_auto_id (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_base_form (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_basic_creation (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_custom_form_fields (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_initial_values (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_m2m_editing (model_forms.tests.ModelFormBasicTests)`
- ✅ `A callable can be provided as the initial value for an m2m field.`
- ✅ `test_multi_fields (model_forms.tests.ModelFormBasicTests)`
- ✅ `Re-cleaning an instance that was added via a ModelForm shouldn't raise`
- ✅ `test_runtime_choicefield_populated (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_save_commit_false (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_save_with_data_errors (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_subset_fields (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_validate_foreign_key_to_model_with_overridden_manager (model_forms.tests.ModelFormBasicTests)`
- ✅ `test_validate_foreign_key_uses_default_manager (model_forms.tests.ModelFormBasicTests)`
- ✅ `If the ``clean`` method on a non-required FileField receives False as`
- ✅ `If the ``clean`` method on a required FileField receives False as the`
- ✅ `If the user submits a new file upload AND checks the clear checkbox,`
- ✅ `Regression for #11149: save_form_data should be called only once`
- ✅ `test_file_field_data (model_forms.tests.FileAndImageFieldTests)`
- ✅ `Simulate a file upload and check how many times Model.save() gets`
- ✅ `FilePathField(blank=True) includes the empty option.`
- ✅ `test_filefield_required_false (model_forms.tests.FileAndImageFieldTests)`
- ✅ `Integration happy-path test that a model FileField can actually be set`
- ✅ `test_image_field (model_forms.tests.FileAndImageFieldTests)`
- ✅ `test_render_empty_file_field (model_forms.tests.FileAndImageFieldTests)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/forms/models.py` | +3 | −1 |
| `tests/model_forms/tests.py` | +24 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

modelform_factory() always put a 'formfield_callback' entry into the new form class's attributes, even when the argument defaulted to None. This overrode any formfield_callback inherited from the base form's Meta, because BaseFormMetaclass pops 'formfield_callback' from attrs before falling back to base Meta values. As a result, a base ModelForm that declares Meta.formfield_callback lost it when passed to modelform_factory without an explicit formfield_callback argument.

**Solution**

django/forms/models.py: in modelform_factory(), only set the 'formfield_callback' key in form_class_attrs when a callback was actually provided (mirroring the existing guard used for Meta.formfield_callback), so the metaclass fallback to the base form's Meta.formfield_callback works. tests/model_forms/tests.py: added one regression test FormFieldCallbackTests.test_meta_callback verifying that a callback declared on a base form's Meta is invoked when modelform_factory is called without an explicit formfield_callback.

**Tests it ran (inside the official container)**

Baseline attempt used a wrong label (ModelformFactoryTests does not exist; the class is FormFieldCallbackTests), so the pre-edit baseline of the new test was not captured separately. After the fix: 'qwen_workflow.py test 210 model_forms.tests.FormFieldCallbackTests model_formsets_regress.tests.FormfieldCallbackTests' -> 12 tests OK (includes new test_meta_callback). Full suites: 'qwen_workflow.py test 210 model_forms model_formsets_regress' -> 200 tests OK.

**Notes**

The first test run failed only because of the incorrect test label in my command; no pre-existing failures observed. modelformset_factory and inlineformset_factory delegate to modelform_factory, so they inherit the fix; their FormfieldCallbackTests all pass.


## Screenshots

**210.png**

![210.png](210.png)

**210.1.png**

![210.1.png](210.1.png)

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
diff --git a/django/forms/models.py b/django/forms/models.py
index 192d9fa..9ae84af 100644
--- a/django/forms/models.py
+++ b/django/forms/models.py
@@ -636,7 +636,9 @@ def modelform_factory(
     class_name = model.__name__ + "Form"
 
     # Class attributes for the new form class.
-    form_class_attrs = {"Meta": Meta, "formfield_callback": formfield_callback}
+    form_class_attrs = {"Meta": Meta}
+    if formfield_callback:
+        form_class_attrs["formfield_callback"] = formfield_callback
 
     if getattr(Meta, "fields", None) is None and getattr(Meta, "exclude", None) is None:
         raise ImproperlyConfigured(
diff --git a/tests/model_forms/tests.py b/tests/model_forms/tests.py
index d2ce334..1284941 100644
--- a/tests/model_forms/tests.py
+++ b/tests/model_forms/tests.py
@@ -3465,6 +3465,30 @@ class FormFieldCallbackTests(SimpleTestCase):
             callback_args, [(id_field, {}), (name_field, {"widget": widget})]
         )
 
+    def test_meta_callback(self):
+        """A callback is taken from the base form's Meta if not overridden"""
+        callback_args = []
+
+        def callback(db_field, **kwargs):
+            callback_args.append((db_field, kwargs))
+            return db_field.formfield(**kwargs)
+
+        widget = forms.Textarea()
+
+        class BaseForm(forms.ModelForm):
+            class Meta:
+                model = Person
+                widgets = {"name": widget}
+                fields = "__all__"
+                formfield_callback = callback
+
+        NewForm = modelform_factory(Person, form=BaseForm)
+        id_field, name_field = Person._meta.fields
+
+        self.assertEqual(
+            callback_args, [(id_field, {}), (name_field, {"widget": widget})]
+        )
+
     def test_bad_callback(self):
         # A bad callback provided by user still gives an error
         with self.assertRaises(TypeError):
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Allow ModelForm meta to specify formfield_callback.
Description
	 
		(last modified by Klaas-Jan Gorter)
	 
The function django.forms.modelform_factory returns a form class based on the class it recieves as form argument. As an additional argument it accepts a formfield_callback function. When no callback is provided the class uses no callback instead of the formfield_callback of the base form provided.
Example:
from django import forms
form django.db import models
class MyModel(forms.Model):
	active = models.BooleanField()
	name = models.CharField(max_length=64, blank=True, null=True)
	
def all_required(field, **kwargs):
	formfield = field.formfield(**kwargs)
	formfield.required = True
	return formfield
class MyForm(forms.ModelForm):
	formfield_callback = all_required
	class Meta:
		model = MyModel
		formfield_callback = all_required
		fields = ['active', 'name']
FactoryForm = forms.modelform_factory(MyModel, form=MyForm)
The expected behavior would be that the FactoryForm uses the formfield_callback specified in the Meta attribute of MyForm and that therefore the fields would be required in both the FactoryForm and MyForm. However, under the current behavior of modelform_factory the formfield_callback is overwritten (with the default argument None) before the new class is constructed and in FactoryForm the fields are not required.
I believe this is a bug, because this behavior has been observed before in Ticket #18573 in Django 1.3. The test that was proposed there was incorrect, because under the expected behavior the callback should have been called four times not two times as was asserted. (I believe this test has been removed from version 2, because I find no equivalent test in tests/model_formsets_regress.)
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
