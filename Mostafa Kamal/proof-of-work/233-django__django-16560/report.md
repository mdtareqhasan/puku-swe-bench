<h1 align="center">Task 233 · <code>django__django-16560</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Error-orange?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Error). Error: Grading did not produce report.json

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `51c9bb7cd1` |
| **Project version** | 5.0 |
| **Difficulty** | 1-4 hours |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T01:58:43Z
FINISH   2026-12-23T02:04:09Z
ELAPSED  5m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | no |
| Target tests (FAIL → PASS) | **N/A** |
| Regression tests (PASS → PASS) | **N/A** |
| Final verdict | **Error** |

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/postgres/constraints.py` | +20 | −4 |
| `django/db/models/constraints.py` | +63 | −11 |
| `docs/ref/contrib/postgres/constraints.txt` | +10 | −1 |
| `docs/ref/models/constraints.txt` | +26 | −3 |
| `tests/constraints/tests.py` | +28 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Constraints (CheckConstraint, UniqueConstraint, postgres ExclusionConstraint) could customize the message of the ValidationError raised during full_clean() via violation_error_message, but not its error code; users had to subclass constraints to change it. The issue asks for a way to set the code, mirroring the form-validation recommendation of providing a descriptive error code.

**Solution**

django/db/models/constraints.py: added violation_error_code keyword parameter and attribute to BaseConstraint (default 'invalid'), threaded through CheckConstraint and UniqueConstraint constructors; deconstruct() now includes violation_error_code when it differs from the default; __eq__ and __repr__ account for it; validate() raises ValidationError(message, code=self.violation_error_code). get_violation_error_message() was intentionally left returning a plain string because existing tests treat it as a message getter. django/contrib/postgres/constraints.py: same treatment for ExclusionConstraint (__init__, __eq__, __repr__, validate raising with the custom code). docs/ref/models/constraints.txt and docs/ref/contrib/postgres/constraints.txt: documented the new violation_error_code parameter/attribute. tests/constraints/tests.py: added one regression test test_custom_violation_error_code (CheckConstraintTests) verifying the raised error code, the default code, and deconstruct roundtrip.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 233 'constraints.tests' -> Ran 73 tests, OK (skipped=4). After fix: 'constraints.tests' -> Ran 74 tests, OK (skipped=4), including the new test_custom_violation_error_code. Related suites also run: migrations.test_operations + migrations.test_state -> OK; validation.tests and validation.test_constraints -> OK; check_framework.tests with migrations.test_operations -> OK; postgres_tests.test_constraints -> all skipped (no PostgreSQL server in container), syntax verified via py_compile. Note: an intermediate iteration that made get_violation_error_message() return a ValidationError broke 4 pre-existing tests; reverted so the method still returns a string and the code is applied at raise sites.

**Notes**

No interruptions. Pre-existing environment quirks only: some guessed test labels don't exist in this checkout (e.g. model_validation.tests, checks_tests), so equivalent real suites were used instead. No upstream sources were consulted.


## Screenshots

**233.png**

![233.png](233.png)

**233.1.png**

![233.1.png](233.1.png)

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
diff --git a/django/contrib/postgres/constraints.py b/django/contrib/postgres/constraints.py
index ad3a5f6..67ae84e 100644
--- a/django/contrib/postgres/constraints.py
+++ b/django/contrib/postgres/constraints.py
@@ -33,6 +33,7 @@ class ExclusionConstraint(BaseConstraint):
         deferrable=None,
         include=None,
         violation_error_message=None,
+        violation_error_code=None,
     ):
         if index_type and index_type.lower() not in {"gist", "spgist"}:
             raise ValueError(
@@ -60,7 +61,11 @@ class ExclusionConstraint(BaseConstraint):
         self.condition = condition
         self.deferrable = deferrable
         self.include = tuple(include) if include else ()
-        super().__init__(name=name, violation_error_message=violation_error_message)
+        super().__init__(
+            name=name,
+            violation_error_message=violation_error_message,
+            violation_error_code=violation_error_code,
+        )
 
     def _get_expressions(self, schema_editor, query):
         expressions = []
@@ -150,11 +155,12 @@ class ExclusionConstraint(BaseConstraint):
                 and self.deferrable == other.deferrable
                 and self.include == other.include
                 and self.violation_error_message == other.violation_error_message
+                and self.violation_error_code == other.violation_error_code
             )
         return super().__eq__(other)
 
     def __repr__(self):
-        return "<%s: index_type=%s expressions=%s name=%s%s%s%s%s>" % (
+        return "<%s: index_type=%s expressions=%s name=%s%s%s%s%s%s>" % (
             self.__class__.__qualname__,
             repr(self.index_type),
             repr(self.expressions),
@@ -168,6 +174,12 @@ class ExclusionConstraint(BaseConstraint):
                 or self.violation_error_message == self.default_violation_error_message
                 else " violation_error_message=%r" % self.violation_error_message
             ),
+            (
+                ""
+                if self.violation_error_code is None
+                or self.violation_error_code == self.default_violation_error_code
+                else " violation_error_code=%r" % self.violation_error_code
+            ),
         )
 
     def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS):
@@ -204,9 +216,13 @@ class ExclusionConstraint(BaseConstraint):
             queryset = queryset.exclude(pk=model_class_pk)
         if not self.condition:
             if queryset.exists():
-                raise ValidationError(self.get_violation_error_message())
+                raise ValidationError(
+                    self.get_violation_error_message(), code=self.violation_error_code
+                )
         else:
             if (self.condition & Exists(queryset.filter(self.condition))).check(
                 replacement_map, using=using
             ):
-                raise ValidationError(self.get_violation_error_message())
+                raise ValidationError(
+                    self.get_violation_error_message(), code=self.violation_error_code
+                )
diff --git a/django/db/models/constraints.py b/django/db/models/constraints.py
index 075ecee..57ebb00 100644
--- a/django/db/models/constraints.py
+++ b/django/db/models/constraints.py
@@ -18,11 +18,19 @@ __all__ = ["BaseConstraint", "CheckConstraint", "Deferrable", "UniqueConstraint"
 
 class BaseConstraint:
     default_violation_error_message = _("Constraint “%(name)s” is violated.")
+    default_violation_error_code = "invalid"
     violation_error_message = None
+    violation_error_code = None
 
     # RemovedInDjango60Warning: When the deprecation ends, replace with:
-    # def __init__(self, *, name, violation_error_message=None):
-    def __init__(self, *args, name=None, violation_error_message=None):
+    # def __init__(self, *, name, violation_error_message=None, violation_error_code=None):
+    def __init__(
+        self,
+        *args,
+        name=None,
+        violation_error_message=None,
+        violation_error_code=None,
+    ):
         # RemovedInDjango60Warning.
         if name is None and not args:
             raise TypeError(
@@ -34,6 +42,10 @@ class BaseConstraint:
             self.violation_error_message = violation_error_message
         else:
             self.violation_error_message = self.default_violation_error_message
+        if violation_error_code is not None:
+            self.violation_error_code = violation_error_code
+        else:
+            self.violation_error_code = self.default_violation_error_code
         # RemovedInDjango60Warning.
         if args:
             warnings.warn(
@@ -42,7 +54,9 @@ class BaseConstraint:
                 RemovedInDjango60Warning,
                 stacklevel=2,
             )
-            for arg, attr in zip(args, ["name", "violation_error_message"]):
+            for arg, attr in zip(
+                args, ["name", "violation_error_message", "violation_error_code"]
+            ):
                 if arg:
                     setattr(self, attr, arg)
 
@@ -74,6 +88,11 @@ class BaseConstraint:
             and self.violation_error_message != self.default_violation_error_message
         ):
             kwargs["violation_error_message"] = self.violation_error_message
+        if (
+            self.violation_error_code is not None
+            and self.violation_error_code != self.default_violation_error_code
+        ):
+            kwargs["violation_error_code"] = self.violation_error_code
         return (path, (), kwargs)
 
     def clone(self):
@@ -82,13 +101,19 @@ class BaseConstraint:
 
 
 class CheckConstraint(BaseConstraint):
-    def __init__(self, *, check, name, violation_error_message=None):
+    def __init__(
+        self, *, check, name, violation_error_message=None, violation_error_code=None
+    ):
         self.check = check
         if not getattr(check, "conditional", False):
             raise TypeError(
                 "CheckConstraint.check must be a Q instance or boolean expression."
             )
-        super().__init__(name=name, violation_error_message=violation_error_message)
+        super().__init__(
+            name=name,
+            violation_error_message=violation_error_message,
+            violation_error_code=violation_error_code,
+        )
 
     def _get_check_sql(self, model, schema_editor):
         query = Query(model=model, alias_cols=False)
@@ -112,12 +137,14 @@ class CheckConstraint(BaseConstraint):
         against = instance._get_field_value_map(meta=model._meta, exclude=exclude)
         try:
             if not Q(self.check).check(against, using=using):
-                raise ValidationError(self.get_violation_error_message())
+                raise ValidationError(
+                    self.get_violation_error_message(), code=self.violation_error_code
+                )
         except FieldError:
             pass
 
     def __repr__(self):
-        return "<%s: check=%s name=%s%s>" % (
+        return "<%s: check=%s name=%s%s%s>" % (
             self.__class__.__qualname__,
             self.check,
             repr(self.name),
@@ -127,6 +154,12 @@ class CheckConstraint(BaseConstraint):
                 or self.violation_error_message == self.default_violation_error_message
                 else " violation_error_message=%r" % self.violation_error_message
             ),
+            (
+                ""
+                if self.violation_error_code is None
+                or self.violation_error_code == self.default_violation_error_code
+                else " violation_error_code=%r" % self.violation_error_code
+            ),
         )
 
     def __eq__(self, other):
@@ -135,6 +168,7 @@ class CheckConstraint(BaseConstraint):
                 self.name == other.name
                 and self.check == other.check
                 and self.violation_error_message == other.violation_error_message
+                and self.violation_error_code == other.violation_error_code
             )
         return super().__eq__(other)
 
@@ -164,6 +198,7 @@ class UniqueConstraint(BaseConstraint):
         include=None,
         opclasses=(),
         violation_error_message=None,
+        violation_error_code=None,
     ):
         if not name:
             raise ValueError("A unique constraint must be named.")
@@ -213,7 +248,11 @@ class UniqueConstraint(BaseConstraint):
             F(expression) if isinstance(expression, str) else expression
             for expression in expressions
         )
-        super().__init__(name=name, violation_error_message=violation_error_message)
+        super().__init__(
+            name=name,
+            violation_error_message=violation_error_message,
+            violation_error_code=violation_error_code,
+        )
 
     @property
     def contains_expressions(self):
@@ -293,7 +332,7 @@ class UniqueConstraint(BaseConstraint):
         )
 
     def __repr__(self):
-        return "<%s:%s%s%s%s%s%s%s%s>" % (
+        return "<%s:%s%s%s%s%s%s%s%s%s>" % (
             self.__class__.__qualname__,
             "" if not self.fields else " fields=%s" % repr(self.fields),
             "" if not self.expressions else " expressions=%s" % repr(self.expressions),
@@ -308,6 +347,12 @@ class UniqueConstraint(BaseConstraint):
                 or self.violation_error_message == self.default_violation_error_message
                 else " violation_error_message=%r" % self.violation_error_message
             ),
+            (
+                ""
+                if self.violation_error_code is None
+                or self.violation_error_code == self.default_violation_error_code
+                else " violation_error_code=%r" % self.violation_error_code
+            ),
         )
 
     def __eq__(self, other):
@@ -321,6 +366,7 @@ class UniqueConstraint(BaseConstraint):
                 and self.opclasses == other.opclasses
                 and self.expressions == other.expressions
                 and self.violation_error_message == other.violation_error_message
+                and self.violation_error_code == other.violation_error_code
             )
         return super().__eq__(other)
 
@@ -385,7 +431,10 @@ class UniqueConstraint(BaseConstraint):
         if not self.condition:
             if queryset.exists():
                 if self.expressions:
-                    raise ValidationError(self.get_violation_error_message())
+                    raise ValidationError(
+                        self.get_violation_error_message(),
+                        code=self.violation_error_code,
+                    )
                 # When fields are defined, use the unique_error_message() for
                 # backward compatibility.
                 for model, constraints in instance.get_constraints():
@@ -400,6 +449,9 @@ class UniqueConstraint(BaseConstraint):
                 if (self.condition & Exists(queryset.filter(self.condition))).check(
                     against, using=using
                 ):
-                    raise ValidationError(self.get_violation_error_message())
+                    raise ValidationError(
+                        self.get_violation_error_message(),
+                        code=self.violation_error_code,
+                    )
             except FieldError:
                 pass
diff --git a/docs/ref/contrib/postgres/constraints.txt b/docs/ref/contrib/postgres/constraints.txt
index fcf50b8..db93bc6 100644
--- a/docs/ref/contrib/postgres/constraints.txt
+++ b/docs/ref/contrib/postgres/constraints.txt
@@ -12,7 +12,7 @@ PostgreSQL supports additional data integrity constraints available from the
 ``ExclusionConstraint``
 =======================
 
-.. class:: ExclusionConstraint(*, name, expressions, index_type=None, condition=None, deferrable=None, include=None, violation_error_message=None)
+.. class:: ExclusionConstraint(*, name, expressions, index_type=None, condition=None, deferrable=None, include=None, violation_error_message=None, violation_error_code=None)
 
     Creates an exclusion constraint in the database. Internally, PostgreSQL
     implements exclusion constraints using indexes. The default index type is
@@ -140,6 +140,15 @@ The error message used when ``ValidationError`` is raised during
 :ref:`model validation <validating-objects>`. Defaults to
 :attr:`.BaseConstraint.violation_error_message`.
 
+``violation_error_code``
+------------------------
+
+.. attribute:: ExclusionConstraint.violation_error_code
+
+The error code used when ``ValidationError`` is raised during
+:ref:`model validation <validating-objects>`. Defaults to
+:attr:`.BaseConstraint.violation_error_code`.
+
 Examples
 --------
 
diff --git a/docs/ref/models/constraints.txt b/docs/ref/models/constraints.txt
index baaacd8..62ceb9e 100644
--- a/docs/ref/models/constraints.txt
+++ b/docs/ref/models/constraints.txt
@@ -48,7 +48,7 @@ option.
 ``BaseConstraint``
 ==================
 
-.. class:: BaseConstraint(*, name, violation_error_message=None)
+.. class:: BaseConstraint(*, name, violation_error_message=None, violation_error_code=None)
 
     Base class for all constraints. Subclasses must implement
     ``constraint_sql()``, ``create_sql()``, ``remove_sql()`` and
@@ -77,6 +77,20 @@ The error message used when ``ValidationError`` is raised during
 :ref:`model validation <validating-objects>`. Defaults to
 ``"Constraint “%(name)s” is violated."``.
 
+.. versionadded:: 5.0
+
+    Customizable error messages were added.
+
+``violation_error_code``
+------------------------
+
+.. attribute:: BaseConstraint.violation_error_code
+
+The error code used when ``ValidationError`` is raised during
+:ref:`model validation <validating-objects>`. Defaults to ``"invalid"``.
+
+.. versionadded:: 5.1
+
 ``validate()``
 --------------
 
@@ -94,7 +108,7 @@ This method must be implemented by a subclass.
 ``CheckConstraint``
 ===================
 
-.. class:: CheckConstraint(*, check, name, violation_error_message=None)
+.. class:: CheckConstraint(*, check, name, violation_error_message=None, violation_error_code=None)
 
     Creates a check constraint in the database.
 
@@ -121,7 +135,7 @@ ensures the age field is never less than 18.
 ``UniqueConstraint``
 ====================
 
-.. class:: UniqueConstraint(*expressions, fields=(), name=None, condition=None, deferrable=None, include=None, opclasses=(), violation_error_message=None)
+.. class:: UniqueConstraint(*expressions, fields=(), name=None, condition=None, deferrable=None, include=None, opclasses=(), violation_error_message=None, violation_error_code=None)
 
     Creates a unique constraint in the database.
 
@@ -257,3 +271,12 @@ This message is *not used* for :class:`UniqueConstraint`\s with
 same message as constraints defined with
 :attr:`.Field.unique` or in
 :attr:`Meta.unique_together <django.db.models.Options.constraints>`.
+
+``violation_error_code``
+------------------------
+
+.. attribute:: UniqueConstraint.violation_error_code
+
+The error code used when ``ValidationError`` is raised during
+:ref:`model validation <validating-objects>`. Defaults to
+:attr:`.BaseConstraint.violation_error_code`.
diff --git a/tests/constraints/tests.py b/tests/constraints/tests.py
index b45dc64..bde97de 100644
--- a/tests/constraints/tests.py
+++ b/tests/constraints/tests.py
@@ -9,6 +9,7 @@ from django.db.transaction import atomic
 from django.test import SimpleTestCase, TestCase, skipIfDBFeature, skipUnlessDBFeature
 from django.test.utils import ignore_warnings
 from django.utils.deprecation import RemovedInDjango60Warning
+from django.utils.module_loading import import_string
 
 from .models import (
     ChildModel,
@@ -109,6 +110,33 @@ class BaseConstraintTests(SimpleTestCase):
 
 
 class CheckConstraintTests(TestCase):
+    def test_custom_violation_error_code(self):
+        check = models.CheckConstraint(
+            check=models.Q(price__lt=models.F("discounted_price")),
+            name="price_check",
+            violation_error_code="my_code",
+        )
+        self.assertEqual(check.violation_error_code, "my_code")
+        product = Product(price=20, discounted_price=10)
+        # Violations are raised with the custom error code.
+        try:
+            check.validate(Product, product)
+        except ValidationError as error:
+            self.assertEqual(error.code, "my_code")
+        else:
+            self.fail("ValidationError not raised.")
+        # The default code is preserved when none is specified.
+        plain = models.CheckConstraint(
+            check=models.Q(price__lt=models.F("discounted_price")),
+            name="price_check_plain",
+        )
+        self.assertEqual(plain.violation_error_code, "invalid")
+        # Deconstruction roundtrip includes the custom code.
+        path, args, kwargs = check.deconstruct()
+        self.assertEqual(kwargs["violation_error_code"], "my_code")
+        cls = import_string(path)
+        self.assertEqual(cls(*args, **kwargs), check)
+
     def test_eq(self):
         check1 = models.Q(price__gt=models.F("discounted_price"))
         check2 = models.Q(price__lt=models.F("discounted_price"))
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Allow to customize the code attribute of ValidationError raised by BaseConstraint.validate
Description
	
It is currently possible to customize the violation_error_message of a ValidationError raised by a constraint but not the code.
I'd like to add a new violation_error_message parameter to BaseConstraint to allow to easily add one.
Currently, to achieve the same result, you have to subclass the constraint to tweak validate to catch and reraise the ValidationError.
Since the documentation recommends to Provide a descriptive error code to the constructor: when raising a ValidationError in ​https://docs.djangoproject.com/en/4.1/ref/forms/validation/#raising-validationerror , I think it would make sense to provide this possibility for errors raised by constraints.
If you think it would be a good idea, I'd be happy to work on a PR.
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
