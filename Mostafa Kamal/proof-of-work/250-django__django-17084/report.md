<h1 align="center">Task 250 · <code>django__django-17084</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 107/107 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `f8c43aca46` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T06:13:03Z
FINISH   2026-12-23T06:21:10Z
ELAPSED  8m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **107/107** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_referenced_window_requires_wrapping (aggregation.tests.AggregateAnnotationPruningTests.test_referenced_window_requires_wrapping)`

</details>

<details><summary><b>Regression tests</b> — 107 passed, 0 failed</summary>

- ✅ `test_non_aggregate_annotation_pruned (aggregation.tests.AggregateAnnotationPruningTests.test_non_aggregate_annotation_pruned)`
- ✅ `test_referenced_aggregate_annotation_kept (aggregation.tests.AggregateAnnotationPruningTests.test_referenced_aggregate_annotation_kept)`
- ✅ `test_referenced_group_by_annotation_kept (aggregation.tests.AggregateAnnotationPruningTests.test_referenced_group_by_annotation_kept)`
- ✅ `test_referenced_subquery_requires_wrapping (aggregation.tests.AggregateAnnotationPruningTests.test_referenced_subquery_requires_wrapping)`
- ✅ `test_unreferenced_aggregate_annotation_pruned (aggregation.tests.AggregateAnnotationPruningTests.test_unreferenced_aggregate_annotation_pruned)`
- ✅ `test_unused_aliased_aggregate_pruned (aggregation.tests.AggregateAnnotationPruningTests.test_unused_aliased_aggregate_pruned)`
- ✅ `test_add_implementation (aggregation.tests.AggregateTestCase.test_add_implementation)`
- ✅ `test_aggregate_alias (aggregation.tests.AggregateTestCase.test_aggregate_alias)`
- ✅ `test_aggregate_annotation (aggregation.tests.AggregateTestCase.test_aggregate_annotation)`
- ✅ `test_aggregate_in_order_by (aggregation.tests.AggregateTestCase.test_aggregate_in_order_by)`
- ✅ `test_aggregate_join_transform (aggregation.tests.AggregateTestCase.test_aggregate_join_transform)`
- ✅ `test_aggregate_multi_join (aggregation.tests.AggregateTestCase.test_aggregate_multi_join)`
- ✅ `test_aggregate_over_aggregate (aggregation.tests.AggregateTestCase.test_aggregate_over_aggregate)`
- ✅ `test_aggregate_over_complex_annotation (aggregation.tests.AggregateTestCase.test_aggregate_over_complex_annotation)`
- ✅ `test_aggregate_transform (aggregation.tests.AggregateTestCase.test_aggregate_transform)`
- ✅ `test_aggregation_default_after_annotation (aggregation.tests.AggregateTestCase.test_aggregation_default_after_annotation)`
- ✅ `test_aggregation_default_compound_expression (aggregation.tests.AggregateTestCase.test_aggregation_default_compound_expression)`
- ✅ `test_aggregation_default_expression (aggregation.tests.AggregateTestCase.test_aggregation_default_expression)`
- ✅ `test_aggregation_default_group_by (aggregation.tests.AggregateTestCase.test_aggregation_default_group_by)`
- ✅ `test_aggregation_default_integer (aggregation.tests.AggregateTestCase.test_aggregation_default_integer)`
- ✅ `test_aggregation_default_not_in_aggregate (aggregation.tests.AggregateTestCase.test_aggregation_default_not_in_aggregate)`
- ✅ `test_aggregation_default_passed_another_aggregate (aggregation.tests.AggregateTestCase.test_aggregation_default_passed_another_aggregate)`
- ✅ `test_aggregation_default_unset (aggregation.tests.AggregateTestCase.test_aggregation_default_unset)`
- ✅ `test_aggregation_default_unsupported_by_count (aggregation.tests.AggregateTestCase.test_aggregation_default_unsupported_by_count)`
- ✅ `test_aggregation_default_using_date_from_database (aggregation.tests.AggregateTestCase.test_aggregation_default_using_date_from_database)`
- ✅ `test_aggregation_default_using_date_from_python (aggregation.tests.AggregateTestCase.test_aggregation_default_using_date_from_python)`
- ✅ `test_aggregation_default_using_datetime_from_database (aggregation.tests.AggregateTestCase.test_aggregation_default_using_datetime_from_database)`
- ✅ `test_aggregation_default_using_datetime_from_python (aggregation.tests.AggregateTestCase.test_aggregation_default_using_datetime_from_python)`
- ✅ `test_aggregation_default_using_decimal_from_database (aggregation.tests.AggregateTestCase.test_aggregation_default_using_decimal_from_database)`
- ✅ `test_aggregation_default_using_decimal_from_python (aggregation.tests.AggregateTestCase.test_aggregation_default_using_decimal_from_python)`
- ✅ `test_aggregation_default_using_duration_from_database (aggregation.tests.AggregateTestCase.test_aggregation_default_using_duration_from_database)`
- ✅ `test_aggregation_default_using_duration_from_python (aggregation.tests.AggregateTestCase.test_aggregation_default_using_duration_from_python)`
- ✅ `test_aggregation_default_using_time_from_database (aggregation.tests.AggregateTestCase.test_aggregation_default_using_time_from_database)`
- ✅ `test_aggregation_default_using_time_from_python (aggregation.tests.AggregateTestCase.test_aggregation_default_using_time_from_python)`
- ✅ `test_aggregation_default_zero (aggregation.tests.AggregateTestCase.test_aggregation_default_zero)`
- ✅ `test_aggregation_exists_annotation (aggregation.tests.AggregateTestCase.test_aggregation_exists_annotation)`
- ✅ `test_aggregation_exists_multivalued_outeref (aggregation.tests.AggregateTestCase.test_aggregation_exists_multivalued_outeref)`
- ✅ `test_aggregation_expressions (aggregation.tests.AggregateTestCase.test_aggregation_expressions)`
- ✅ `test_aggregation_filter_exists (aggregation.tests.AggregateTestCase.test_aggregation_filter_exists)`
- ✅ `test_aggregation_nested_subquery_outerref (aggregation.tests.AggregateTestCase.test_aggregation_nested_subquery_outerref)`
- ✅ `test_aggregation_order_by_not_selected_annotation_values (aggregation.tests.AggregateTestCase.test_aggregation_order_by_not_selected_annotation_values)`
- ✅ `Random() is not included in the GROUP BY when used for ordering.`
- ✅ `Subquery annotations are excluded from the GROUP BY if they are`
- ✅ `test_aggregation_subquery_annotation_exists (aggregation.tests.AggregateTestCase.test_aggregation_subquery_annotation_exists)`
- ✅ `Subquery annotations must be included in the GROUP BY if they use`
- ✅ `test_aggregation_subquery_annotation_related_field (aggregation.tests.AggregateTestCase.test_aggregation_subquery_annotation_related_field)`
- ✅ `Subquery annotations and external aliases are excluded from the GROUP`
- ✅ `test_aggregation_subquery_annotation_values_collision (aggregation.tests.AggregateTestCase.test_aggregation_subquery_annotation_values_collision)`
- ✅ `test_alias_sql_injection (aggregation.tests.AggregateTestCase.test_alias_sql_injection)`
- ✅ `test_annotate_basic (aggregation.tests.AggregateTestCase.test_annotate_basic)`
- ✅ `test_annotate_defer (aggregation.tests.AggregateTestCase.test_annotate_defer)`
- ✅ `test_annotate_defer_select_related (aggregation.tests.AggregateTestCase.test_annotate_defer_select_related)`
- ✅ `test_annotate_m2m (aggregation.tests.AggregateTestCase.test_annotate_m2m)`
- ✅ `test_annotate_ordering (aggregation.tests.AggregateTestCase.test_annotate_ordering)`
- ✅ `test_annotate_over_annotate (aggregation.tests.AggregateTestCase.test_annotate_over_annotate)`
- ✅ `test_annotate_values (aggregation.tests.AggregateTestCase.test_annotate_values)`
- ✅ `test_annotate_values_aggregate (aggregation.tests.AggregateTestCase.test_annotate_values_aggregate)`
- ✅ `test_annotate_values_list (aggregation.tests.AggregateTestCase.test_annotate_values_list)`
- ✅ `test_annotated_aggregate_over_annotated_aggregate (aggregation.tests.AggregateTestCase.test_annotated_aggregate_over_annotated_aggregate)`
- ✅ `test_annotation (aggregation.tests.AggregateTestCase.test_annotation)`
- ✅ `test_annotation_expressions (aggregation.tests.AggregateTestCase.test_annotation_expressions)`
- ✅ `test_arguments_must_be_expressions (aggregation.tests.AggregateTestCase.test_arguments_must_be_expressions)`
- ✅ `test_avg_decimal_field (aggregation.tests.AggregateTestCase.test_avg_decimal_field)`
- ✅ `test_avg_duration_field (aggregation.tests.AggregateTestCase.test_avg_duration_field)`
- ✅ `test_backwards_m2m_annotate (aggregation.tests.AggregateTestCase.test_backwards_m2m_annotate)`
- ✅ `test_coalesced_empty_result_set (aggregation.tests.AggregateTestCase.test_coalesced_empty_result_set)`
- ✅ `test_combine_different_types (aggregation.tests.AggregateTestCase.test_combine_different_types)`
- ✅ `test_complex_aggregations_require_kwarg (aggregation.tests.AggregateTestCase.test_complex_aggregations_require_kwarg)`
- ✅ `test_complex_values_aggregation (aggregation.tests.AggregateTestCase.test_complex_values_aggregation)`
- ✅ `test_count (aggregation.tests.AggregateTestCase.test_count)`
- ✅ `test_count_distinct_expression (aggregation.tests.AggregateTestCase.test_count_distinct_expression)`
- ✅ `test_count_star (aggregation.tests.AggregateTestCase.test_count_star)`
- ✅ `.dates() returns a distinct set of dates when applied to a`
- ✅ `test_decimal_max_digits_has_no_effect (aggregation.tests.AggregateTestCase.test_decimal_max_digits_has_no_effect)`
- ✅ `test_distinct_on_aggregate (aggregation.tests.AggregateTestCase.test_distinct_on_aggregate)`
- ✅ `test_empty_aggregate (aggregation.tests.AggregateTestCase.test_empty_aggregate)`
- ✅ `test_empty_result_optimization (aggregation.tests.AggregateTestCase.test_empty_result_optimization)`
- ✅ `test_even_more_aggregate (aggregation.tests.AggregateTestCase.test_even_more_aggregate)`
- ✅ `test_exists_extra_where_with_aggregate (aggregation.tests.AggregateTestCase.test_exists_extra_where_with_aggregate)`
- ✅ `test_exists_none_with_aggregate (aggregation.tests.AggregateTestCase.test_exists_none_with_aggregate)`
- ✅ `test_expression_on_aggregation (aggregation.tests.AggregateTestCase.test_expression_on_aggregation)`
- ✅ `test_filter_aggregate (aggregation.tests.AggregateTestCase.test_filter_aggregate)`
- ✅ `Filtering against an aggregate requires the usage of the HAVING clause.`
- ✅ `test_filtering (aggregation.tests.AggregateTestCase.test_filtering)`
- ✅ `test_fkey_aggregate (aggregation.tests.AggregateTestCase.test_fkey_aggregate)`
- ✅ `Exists annotations are included in the GROUP BY if they are`
- ✅ `test_group_by_nested_expression_with_params (aggregation.tests.AggregateTestCase.test_group_by_nested_expression_with_params)`
- ✅ `Subquery annotations are included in the GROUP BY if they are`
- ✅ `An annotation included in values() before an aggregate should be`
- ✅ `test_more_aggregation (aggregation.tests.AggregateTestCase.test_more_aggregation)`
- ✅ `test_multi_arg_aggregate (aggregation.tests.AggregateTestCase.test_multi_arg_aggregate)`
- ✅ `test_multiple_aggregate_references (aggregation.tests.AggregateTestCase.test_multiple_aggregate_references)`
- ✅ `test_multiple_aggregates (aggregation.tests.AggregateTestCase.test_multiple_aggregates)`
- ✅ `An annotation not included in values() before an aggregate should be`
- ✅ `test_nonaggregate_aggregation_throws (aggregation.tests.AggregateTestCase.test_nonaggregate_aggregation_throws)`
- ✅ `test_nonfield_annotation (aggregation.tests.AggregateTestCase.test_nonfield_annotation)`
- ✅ `test_order_of_precedence (aggregation.tests.AggregateTestCase.test_order_of_precedence)`
- ✅ `test_related_aggregate (aggregation.tests.AggregateTestCase.test_related_aggregate)`
- ✅ `test_reverse_fkey_annotate (aggregation.tests.AggregateTestCase.test_reverse_fkey_annotate)`
- ✅ `test_single_aggregate (aggregation.tests.AggregateTestCase.test_single_aggregate)`
- ✅ `Sum on a distinct() QuerySet should aggregate only the distinct items.`
- ✅ `test_sum_duration_field (aggregation.tests.AggregateTestCase.test_sum_duration_field)`
- ✅ `Subqueries do not needlessly contain ORDER BY, SELECT FOR UPDATE or`
- ✅ `Aggregation over sliced queryset works correctly.`
- ✅ `Doing exclude() on a foreign model after annotate() doesn't crash.`
- ✅ `test_values_aggregation (aggregation.tests.AggregateTestCase.test_values_aggregation)`
- ✅ `test_values_annotation_with_expression (aggregation.tests.AggregateTestCase.test_values_annotation_with_expression)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/sql/query.py` | +8 | −0 |
| `tests/aggregation_regress/tests.py` | +30 | −2 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

In Django 4.2, QuerySet.aggregate() over an annotation that contains a window function (e.g. Sum('cumul') where cumul=Coalesce(Window(Sum(...)), ...)) generated a single-level query that inlined the window function into the outer aggregate, producing SQL like SUM(COALESCE(SUM(x) OVER (...), 0)) which PostgreSQL rejects with 'aggregate function calls cannot contain window function calls'. get_aggregation() only wrapped the query in a subquery when an existing aggregation, slice, distinct, group_by tuple, subquery ref, qualify or combinator was present; window annotations alone did not trigger the wrap.

**Solution**

django/db/models/sql/query.py: in Query.get_aggregation(), added has_aggregate_over_window = any(aggregate.contains_over_clause for aggregate in aggregates.values()) and included it in the condition that forces execution via AggregateQuery (inner subquery + outer aggregate). The window annotation is then selected in the inner query and the outer aggregate references it through the existing Ref/__col mechanism, so the window function stays at the inner query level and no longer nests inside the outer aggregate. tests/aggregation_regress/tests.py: added one regression test AggregationTests.test_aggregate_over_window_annotation that annotates Book with a Coalesce(Window(Sum('price'), order_by='id')) expression and asserts aggregate(total=Sum('cumul')) succeeds and equals a triangular-sum computation done in Python.

**Tests it ran (inside the official container)**

Baseline (before fix): qwen_workflow.py test 250 'aggregation expressions_window' -> 186 tests OK (3 skipped); a temporary repro showed OperationalError 'misuse of window function SUM()' on sqlite and SQL dumps confirming the window function was inlined into the aggregate level. After fix: same repro returns correct results; qwen_workflow.py test 250 'aggregation aggregation_regress expressions_window lookup select_related' -> 374 tests OK (14 skipped); qwen_workflow.py test 250 'db_functions expressions' -> 531 tests OK (18 skipped, 1 expected failure).

**Notes**

Pre-fix failure on sqlite was 'OperationalError: misuse of window function SUM()' (sqlite's wording of the same restriction PostgreSQL reports as 'aggregate function calls cannot contain window function calls'); reproduced via a temporary test later replaced by the final regression test. No upstream sources consulted. Only the two files listed were modified; no commits made.


## Screenshots

**250.png**

![250.png](250.png)

**250.1.png**

![250.1.png](250.1.png)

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
index 13a6809..d9c12f3 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -429,6 +429,13 @@ class Query(BaseExpression):
         # Existing usage of aggregation can be determined by the presence of
         # selected aggregates but also by filters against aliased aggregates.
         _, having, qualify = self.where.split_having_qualify()
+        # Aggregates over window functions must be executed in a subquery
+        # since a database doesn't allow window functions to be used in the
+        # same query level as the outer aggregation (e.g. PostgreSQL raises
+        # "aggregate function calls cannot contain window function calls").
+        has_aggregate_over_window = any(
+            aggregate.contains_over_clause for aggregate in aggregates.values()
+        )
         has_existing_aggregation = (
             any(
                 getattr(annotation, "contains_aggregate", True)
@@ -452,6 +459,7 @@ class Query(BaseExpression):
             or has_existing_aggregation
             or refs_subquery
             or qualify
+            or has_aggregate_over_window
             or self.distinct
             or self.combinator
         ):
diff --git a/tests/aggregation_regress/tests.py b/tests/aggregation_regress/tests.py
index bfb3919..64edd1a 100644
--- a/tests/aggregation_regress/tests.py
+++ b/tests/aggregation_regress/tests.py
@@ -6,7 +6,7 @@ from unittest import mock
 
 from django.contrib.contenttypes.models import ContentType
 from django.core.exceptions import FieldError
-from django.db import connection
+from django.db import DatabaseError, connection
 from django.db.models import (
     Aggregate,
     Avg,
@@ -23,8 +23,9 @@ from django.db.models import (
     Value,
     Variance,
     When,
+    Window,
 )
-from django.db.models.functions import Cast, Concat
+from django.db.models.functions import Cast, Concat, Coalesce
 from django.test import TestCase, skipUnlessDBFeature
 from django.test.utils import Approximate
 
@@ -50,6 +51,33 @@ from .models import (
 
 
 class AggregationTests(TestCase):
+    def test_aggregate_over_window_annotation(self):
+        # Aggregating over a window function annotation must not inline the
+        # window function into the outer aggregate (databases reject
+        # "aggregate function calls cannot contain window function calls").
+        # Regression test for #17084.
+        qs = Book.objects.annotate(
+            cumul=Coalesce(
+                Window(Sum("price"), order_by="id"),
+                Value(0, output_field=DecimalField()),
+                output_field=DecimalField(),
+            ),
+        )
+        try:
+            result = qs.aggregate(total=Sum("cumul"))
+        except DatabaseError as exc:
+            self.fail(f"Aggregating over window functions failed: {exc}")
+        # Cumulative sum per row is the sum of prices of all preceding rows
+        # (including itself), so the total equals the sum of the triangular
+        # sums computed in Python on the same ordering.
+        prices = list(qs.order_by("id").values_list("price", flat=True))
+        expected = Decimal(0)
+        running = Decimal(0)
+        for price in prices:
+            running += price
+            expected += running
+        self.assertEqual(result["total"], expected)
+
     @classmethod
     def setUpTestData(cls):
         cls.a1 = Author.objects.create(name="Adrian Holovaty", age=34)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Cannot use aggregate over window functions since 4.2
Description
	 
		(last modified by younes-chaoui)
	 
After upgrading to Django 4.2, I encountered an exception when executing ORM queries that involve aggregates over Window functions. The specific error was psycopg2.errors.GroupingError: aggregate function calls cannot contain window function calls
Dependencies :
psycopg2 version: 2.9.3
django version: 4.2.3
PostgreSQL version: 13.4
Example Code:
queryset = queryset.annotate(
	cumul_DJR=Coalesce(Window(Sum("DJR"), order_by=F("date").asc()), 0.0)
)
aggregate = queryset.aggregate(
	DJR_total=Sum("DJR"),
	cumul_DJR_total=Sum("cumul_DJR")
)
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
