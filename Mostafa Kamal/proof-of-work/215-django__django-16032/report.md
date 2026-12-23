<h1 align="center">Task 215 · <code>django__django-16032</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 77/77 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `0c3981eb50` |
| **Project version** | 4.2 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T22:21:31Z
FINISH   2026-12-22T22:31:17Z
ELAPSED  9m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **77/77** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `test_annotation_and_alias_filter_in_subquery (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_and_alias_filter_related_in_subquery (annotations.tests.NonAggregateAnnotationTestCase)`

</details>

<details><summary><b>Regression tests</b> — 77 passed, 0 failed</summary>

- ✅ `test_aggregate_alias (annotations.tests.AliasTests)`
- ✅ `test_alias_after_annotation (annotations.tests.AliasTests)`
- ✅ `test_alias_annotate_with_aggregation (annotations.tests.AliasTests)`
- ✅ `test_alias_annotation_expression (annotations.tests.AliasTests)`
- ✅ `test_alias_default_alias_expression (annotations.tests.AliasTests)`
- ✅ `test_alias_sql_injection (annotations.tests.AliasTests)`
- ✅ `test_basic_alias (annotations.tests.AliasTests)`
- ✅ `test_basic_alias_annotation (annotations.tests.AliasTests)`
- ✅ `test_basic_alias_f_annotation (annotations.tests.AliasTests)`
- ✅ `test_basic_alias_f_transform_annotation (annotations.tests.AliasTests)`
- ✅ `test_dates_alias (annotations.tests.AliasTests)`
- ✅ `test_datetimes_alias (annotations.tests.AliasTests)`
- ✅ `test_defer_only_alias (annotations.tests.AliasTests)`
- ✅ `test_filter_alias_agg_with_double_f (annotations.tests.AliasTests)`
- ✅ `test_filter_alias_with_double_f (annotations.tests.AliasTests)`
- ✅ `test_filter_alias_with_f (annotations.tests.AliasTests)`
- ✅ `test_joined_alias_annotation (annotations.tests.AliasTests)`
- ✅ `test_order_by_alias (annotations.tests.AliasTests)`
- ✅ `test_order_by_alias_aggregate (annotations.tests.AliasTests)`
- ✅ `test_overwrite_alias_with_annotation (annotations.tests.AliasTests)`
- ✅ `test_overwrite_annotation_with_alias (annotations.tests.AliasTests)`
- ✅ `test_update_with_alias (annotations.tests.AliasTests)`
- ✅ `test_values_alias (annotations.tests.AliasTests)`
- ✅ `test_aggregate_over_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_aggregate_over_full_expression_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_alias_forbidden_chars (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_alias_sql_injection (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotate_exists (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotate_with_aggregation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_aggregate_with_m2o (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_exists_aggregate_values_chaining (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_filter_with_subquery (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_in_f_grouped_by_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_reverse_m2m (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_subquery_and_aggregate_values_chaining (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_subquery_outerref_transform (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_annotation_with_m2m (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_arguments_must_be_expressions (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_basic_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_basic_f_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_boolean_value_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_chaining_annotation_filter_with_m2m (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_chaining_transforms (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `Columns are aligned in the correct order for resolve_columns. This test`
- ✅ `test_column_field_ordering_with_deferred (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_combined_annotation_commutative (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_combined_expression_annotation_with_aggregation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_combined_f_expression_annotation_with_aggregation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_custom_functions (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_custom_functions_can_ref_other_functions (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_custom_transform_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_decimal_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `Deferred attributes can be referenced by an annotation,`
- ✅ `test_empty_expression_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_empty_queryset_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_agg_with_double_f (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_annotation_with_double_f (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_annotation_with_f (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_decimal_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_filter_wrong_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_full_expression_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_full_expression_annotation_with_aggregation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_grouping_by_q_expression_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_joined_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_joined_transformed_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_mixed_type_annotation_date_interval (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_mixed_type_annotation_numbers (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `Fields on an inherited model can be referenced by an`
- ✅ `Annotating None onto a model round-trips`
- ✅ `test_order_by_aggregate (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_order_by_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_q_expression_annotation_with_aggregation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_raw_sql_with_inherited_field (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `test_update_with_annotation (annotations.tests.NonAggregateAnnotationTestCase)`
- ✅ `Annotations can reference fields in a values clause,`
- ✅ `test_values_with_pk_annotation (annotations.tests.NonAggregateAnnotationTestCase)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/sql/query.py` | +3 | −1 |
| `tests/annotations/tests.py` | +21 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Filtering with field__in=<QuerySet> on a queryset that used both annotate() and alias() produced 'sub-select returns 10 columns - expected 1'. Root cause: alias() calls Query.set_annotation_mask(), materializing annotation_select_mask from None into a non-empty set, while annotate(select=True) leaves it None via append_annotation_mask(). Query.has_select_fields flipped to True only in the annotate+alias case, so In/Exact/RelatedIn.get_prep_lookup skipped clearing the RHS select clause to the join column, leaving all 10 default model columns plus the selected annotation in the subquery.

**Solution**

django/db/models/sql/query.py: in Query.has_select_fields, only count annotation_select_mask when default_cols is False. When the query still selects all default model columns, an annotation mask is not a genuine field-selection restriction, so the scalar-subquery reduction to the join key in lookups.py (In/Exact.get_prep_lookup) and related_lookups.py (RelatedIn) now happens for annotate+alias querysets. Values()/explicit-select queries are unaffected (they set self.select and default_cols=False). tests/annotations/tests.py: added regression test NonAggregateAnnotationTestCase.test_annotation_and_alias_filter_in_subquery reproducing the issue example.

**Tests it ran (inside the official container)**

Baseline: annotations suite (80 tests) OK before adding the test; new test reproduced 'sub-select returns 10 columns - expected 1' pre-fix; diagnostics confirmed plain/annotate/alias-only variants passed while annotate+alias failed. After fix: annotations suite 81 tests OK; expressions.tests, queries.tests, expressions.test_queryset_values, aggregation.tests, aggregation_regress.tests, delete.tests, defer, defer_regress, select_related, select_related_regress, select_related_onetoone, delete_regress, model_inheritance all OK; new regression test passes.

**Notes**

The workflow script rejects labels that do not resolve to installed test modules (e.g. bare model_in, expressions_aggregation, values, transforms, modeladmin_inlines, deferred); those are runner label/naming issues, not code failures - correct module labels (e.g. defer.tests) pass. Git status was clean before starting. Changes left uncommitted per instructions.


## Screenshots

**215.png**

![215.png](215.png)

**215.1.png**

![215.1.png](215.1.png)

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
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index 8419dc0..fd3aa09 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -266,7 +266,9 @@ class Query(BaseExpression):
     @property
     def has_select_fields(self):
         return bool(
-            self.select or self.annotation_select_mask or self.extra_select_mask
+            self.select
+            or (self.annotation_select_mask and not self.default_cols)
+            or self.extra_select_mask
         )
 
     @cached_property
diff --git a/tests/annotations/tests.py b/tests/annotations/tests.py
index 8de2bf1..27b3767 100644
--- a/tests/annotations/tests.py
+++ b/tests/annotations/tests.py
@@ -41,6 +41,27 @@ from .models import (
 
 
 class NonAggregateAnnotationTestCase(TestCase):
+    def test_annotation_and_alias_filter_in_subquery(self):
+        long_books_qs = (
+            Book.objects.filter(
+                pages__gt=400,
+            )
+            .annotate(book_annotate=Value(1))
+            .alias(book_alias=Value(1))
+        )
+        publisher_books_qs = (
+            Publisher.objects.filter(book__in=long_books_qs).values("name")
+        )
+        self.assertCountEqual(
+            publisher_books_qs,
+            [
+                {"name": "Apress"},
+                {"name": "Sams"},
+                {"name": "Prentice Hall"},
+                {"name": "Morgan Kaufmann"},
+            ],
+        )
+
     @classmethod
     def setUpTestData(cls):
         cls.a1 = Author.objects.create(name="Adrian Holovaty", age=34)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
__in doesn't clear selected fields on the RHS when QuerySet.alias() is used after annotate().
Description
	
Here is a test case to reproduce the bug, you can add this in tests/annotations/tests.py
	def test_annotation_and_alias_filter_in_subquery(self):
		long_books_qs = (
			Book.objects.filter(
				pages__gt=400,
			)
			.annotate(book_annotate=Value(1))
			.alias(book_alias=Value(1))
		)
		publisher_books_qs = (
			Publisher.objects.filter(
				book__in=long_books_qs
			)
			.values("name")
		)
		self.assertCountEqual(
			publisher_books_qs,
			[
				{'name': 'Apress'},
				{'name': 'Sams'},
				{'name': 'Prentice Hall'},
				{'name': 'Morgan Kaufmann'}
			]
		)
You should get this error:
django.db.utils.OperationalError: sub-select returns 10 columns - expected 1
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
