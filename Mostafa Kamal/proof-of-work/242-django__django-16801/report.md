<h1 align="center">Task 242 · <code>django__django-16801</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 17/17 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `3b62d8c83e` |
| **Project version** | 5.0 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T04:17:04Z
FINISH   2026-12-23T04:28:11Z
ELAPSED  11m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **17/17** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_post_init_not_connected (model_fields.test_imagefield.ImageFieldNoDimensionsTests.test_post_init_not_connected)`

</details>

<details><summary><b>Regression tests</b> — 17 passed, 0 failed</summary>

- ✅ `Assigning ImageField to None clears dimensions.`
- ✅ `Tests assigning an image field through the model's constructor.`
- ✅ `Tests assigning an image in Manager.create().`
- ✅ `The default value for an ImageField is an instance of`
- ✅ `Dimensions are updated correctly in various situations.`
- ✅ `Tests assignment using the field's save method and deletion using`
- ✅ `Tests behavior when image is not passed in constructor.`
- ✅ `test_assignment (model_fields.test_imagefield.TwoImageFieldTests.test_assignment)`
- ✅ `test_constructor (model_fields.test_imagefield.TwoImageFieldTests.test_constructor)`
- ✅ `test_create (model_fields.test_imagefield.TwoImageFieldTests.test_create)`
- ✅ `test_field_save_and_delete_methods (model_fields.test_imagefield.TwoImageFieldTests.test_field_save_and_delete_methods)`
- ✅ `test_defer (model_fields.test_imagefield.ImageFieldTests.test_defer)`
- ✅ `Bug #8175: correctly delete an object where the file no longer`
- ✅ `Bug #9786: Ensure '==' and '!=' work correctly.`
- ✅ `If the underlying file is unavailable, still create instantiate the`
- ✅ `ImageField can be pickled, unpickled, and that the image of`
- ✅ `Bug #8534: FileField.size should not leave the file open.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/fields/files.py` | +13 | −6 |
| `docs/releases/5.0.txt` | +5 | −0 |
| `tests/model_fields/test_imagefield.py` | +39 | −1 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

ImageField.contribute_to_class() unconditionally connected its update_dimension_fields method to the model's post_init signal, even when neither width_field nor height_field was declared. Without dimension fields the handler returns immediately (a noop), yet it still ran on every Model.__init__(), which measurably slowed down model instantiation in applications using ImageField.

**Solution**

django/db/models/fields/files.py: wrapped the signals.post_init.connect(self.update_dimension_fields, sender=cls) call in contribute_to_class() with an additional condition that the field has self.width_field or self.height_field; behavior for fields with dimension fields is unchanged. docs/releases/5.0.txt: added a Models-section note describing the change. tests/model_fields/test_imagefield.py: added one regression test class ImageFieldSignalTests verifying no post_init receiver is registered for an ImageField without dimension fields and one IS registered when width_field/height_field are given (models created inside isolate_apps).

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 242 'model_fields.test_imagefield' -> 46 tests OK before edits. After fix: same command plus related labels all pass: 'model_fields.test_imagefield' (48 tests incl. new ones, OK), 'signals.tests forms_tests.field_tests.test_imagefield invalid_models_tests.test_ordinary_fields field_deconstruction.tests model_forms.tests' (322 tests, OK skipped=2), 'admin_widgets.tests file_storage bulk_create.tests' (315 tests, OK skipped=24). Two intermediate runs used wrong test labels (model_fields.test_filefields, bare 'tests', model_forms.tests.test_modelsetup) which produced ModuleNotFoundError loader errors from my own label typos, not from code failures; corrected labels all pass.

**Notes**

No interruptions. During test development I iterated on how to build throwaway models inside the test (isolate_apps variants); final version uses 'with isolate_apps(...)' context managers and inspects _make_id(sender) keys of signals.post_init.receivers. All existing tests were left untouched except appending the new regression test class and its imports.


## Screenshots

**242.png**

![242.png](242.png)

**242.1.png**

![242.1.png](242.1.png)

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
diff --git a/django/db/models/fields/files.py b/django/db/models/fields/files.py
index 7f8eb12..7c0e83b 100644
--- a/django/db/models/fields/files.py
+++ b/django/db/models/fields/files.py
@@ -437,12 +437,19 @@ class ImageField(FileField):
 
     def contribute_to_class(self, cls, name, **kwargs):
         super().contribute_to_class(cls, name, **kwargs)
-        # Attach update_dimension_fields so that dimension fields declared
-        # after their corresponding image field don't stay cleared by
-        # Model.__init__, see bug #11196.
-        # Only run post-initialization dimension update on non-abstract models
-        if not cls._meta.abstract:
-            signals.post_init.connect(self.update_dimension_fields, sender=cls)
+        # Add a post-init signal handler only when the field actually has
+        # width_field or height_field to keep updated. Without them, the
+        # handler is a noop that slows down every model instantiation.
+        if self.width_field or self.height_field:
+            # Attach update_dimension_fields so that dimension fields declared
+            # after their corresponding image field don't stay cleared by
+            # Model.__init__, see bug #11196.
+            # Only run post-initialization dimension update on non-abstract
+            # models.
+            if not cls._meta.abstract:
+                signals.post_init.connect(
+                    self.update_dimension_fields, sender=cls
+                )
 
     def update_dimension_fields(self, instance, force=False, *args, **kwargs):
         """
diff --git a/docs/releases/5.0.txt b/docs/releases/5.0.txt
index dafdc10..dd57efb 100644
--- a/docs/releases/5.0.txt
+++ b/docs/releases/5.0.txt
@@ -291,6 +291,11 @@ Models
   :ref:`Choices classes <field-choices-enum-types>` directly instead of
   requiring expansion with the ``choices`` attribute.
 
+* An :class:`~django.db.models.ImageField` without ``width_field`` or
+  ``height_field`` no longer connects a ``post_init`` signal handler to the
+  model, since that handler was a noop which slowed down the initialization
+  of every model instance.
+
 Pagination
 ~~~~~~~~~~
 
diff --git a/tests/model_fields/test_imagefield.py b/tests/model_fields/test_imagefield.py
index 6ef46ef..6416921 100644
--- a/tests/model_fields/test_imagefield.py
+++ b/tests/model_fields/test_imagefield.py
@@ -5,8 +5,12 @@ from unittest import skipIf
 from django.core.exceptions import ImproperlyConfigured
 from django.core.files import File
 from django.core.files.images import ImageFile
-from django.test import TestCase
+from django.db import models
+from django.db.models import signals
+from django.dispatch.dispatcher import _make_id
+from django.test import SimpleTestCase, TestCase
 from django.test.testcases import SerializeMixin
+from django.test.utils import isolate_apps
 
 try:
     from .models import Image
@@ -103,6 +107,40 @@ class ImageFieldTestMixin(SerializeMixin):
             self.assertEqual(getattr(instance, height_field_name), height)
 
 
+@skipIf(Image is None, "Pillow is required to test ImageField")
+class ImageFieldSignalTests(SimpleTestCase):
+    def test_post_init_signal_not_connected_without_dimension_fields(self):
+        # An ImageField without width_field/height_field must not connect a
+        # post_init handler, as it would be a noop on every model init.
+        with isolate_apps("model_fields"):
+            class ImageFieldNoDimensions(models.Model):
+                img = models.ImageField(upload_to="images")
+
+            self.assertFalse(
+                any(
+                    _make_id(sender) == _make_id(ImageFieldNoDimensions)
+                    for (_, sender), _, _ in signals.post_init.receivers
+                )
+            )
+
+    def test_post_init_signal_connected_with_dimension_fields(self):
+        with isolate_apps("model_fields"):
+            class ImageFieldWithDimensions(models.Model):
+                img = models.ImageField(
+                    upload_to="images", width_field="width", height_field="height"
+                )
+                width = models.PositiveIntegerField()
+                height = models.PositiveIntegerField()
+
+            self.assertTrue(
+                any(
+                    sender_key == _make_id(ImageFieldWithDimensions)
+                    for (receiver_key, sender_key), _, _
+                    in signals.post_init.receivers
+                )
+            )
+
+
 @skipIf(Image is None, "Pillow is required to test ImageField")
 class ImageFieldTests(ImageFieldTestMixin, TestCase):
     """
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
ImageField unnecessarily adds a post_init signal handler to the model
Description
	
While debugging some performance issues in a Django app, I found a codepath where most of the time was being spent on initializing Django models after fetching from the DB. It turns out that 30% of the time was being spent on evaluating post_init signals because we were using ImageField. However, the post_init signal handler is a noop because we don't use the width_field / height_field.
If width_field and height_field are not set, removing the post_init signal should have no effect since the signal handler will return right away. Removing this signal handler gave us a 30-40% speedup on initializing models where ImageField was used.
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
