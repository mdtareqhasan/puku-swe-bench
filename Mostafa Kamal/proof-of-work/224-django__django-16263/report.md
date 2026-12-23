<h1 align="center">Task 224 · <code>django__django-16263</code></h1>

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
| **Repository** | `django/django` @ `321ecb40f4` |
| **Project version** | 4.2 |
| **Difficulty** | 1-4 hours |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Timed out. | EXCLUDE FROM UNAIDED SCORE |

## Timeline (UTC)

```text
START    2026-12-23T00:07:30Z
FINISH   2026-12-23T00:37:46Z
ELAPSED  30m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/3** |
| Regression tests (PASS → PASS) | **100/100** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 3 failed</summary>

- ❌ `test_non_aggregate_annotation_pruned (aggregation.tests.AggregateAnnotationPruningTests)`
- ❌ `test_unreferenced_aggregate_annotation_pruned (aggregation.tests.AggregateAnnotationPruningTests)`
- ❌ `test_unused_aliased_aggregate_pruned (aggregation.tests.AggregateAnnotationPruningTests)`

</details>

<details><summary><b>Regression tests</b> — 100 passed, 0 failed</summary>

- ✅ `test_referenced_aggregate_annotation_kept (aggregation.tests.AggregateAnnotationPruningTests)`
- ✅ `test_add_implementation (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_alias (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_in_order_by (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_join_transform (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_multi_join (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_over_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_over_complex_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregate_transform (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_after_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_compound_expression (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_expression (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_group_by (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_integer (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_not_in_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_passed_another_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_unset (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_unsupported_by_count (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_date_from_database (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_date_from_python (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_datetime_from_database (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_datetime_from_python (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_decimal_from_database (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_decimal_from_python (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_duration_from_database (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_duration_from_python (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_time_from_database (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_using_time_from_python (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_default_zero (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_exists_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_exists_multivalued_outeref (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_expressions (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_filter_exists (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_nested_subquery_outerref (aggregation.tests.AggregateTestCase)`
- ✅ `test_aggregation_order_by_not_selected_annotation_values (aggregation.tests.AggregateTestCase)`
- ✅ `Random() is not included in the GROUP BY when used for ordering.`
- ✅ `Subquery annotations are excluded from the GROUP BY if they are`
- ✅ `test_aggregation_subquery_annotation_exists (aggregation.tests.AggregateTestCase)`
- ✅ `Subquery annotations must be included in the GROUP BY if they use`
- ✅ `test_aggregation_subquery_annotation_related_field (aggregation.tests.AggregateTestCase)`
- ✅ `Subquery annotations and external aliases are excluded from the GROUP`
- ✅ `test_aggregation_subquery_annotation_values_collision (aggregation.tests.AggregateTestCase)`
- ✅ `test_alias_sql_injection (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_basic (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_defer (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_defer_select_related (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_m2m (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_ordering (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_over_annotate (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_values (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_values_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotate_values_list (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotated_aggregate_over_annotated_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_annotation_expressions (aggregation.tests.AggregateTestCase)`
- ✅ `test_arguments_must_be_expressions (aggregation.tests.AggregateTestCase)`
- ✅ `test_avg_decimal_field (aggregation.tests.AggregateTestCase)`
- ✅ `test_avg_duration_field (aggregation.tests.AggregateTestCase)`
- ✅ `test_backwards_m2m_annotate (aggregation.tests.AggregateTestCase)`
- ✅ `test_coalesced_empty_result_set (aggregation.tests.AggregateTestCase)`
- ✅ `test_combine_different_types (aggregation.tests.AggregateTestCase)`
- ✅ `test_complex_aggregations_require_kwarg (aggregation.tests.AggregateTestCase)`
- ✅ `test_complex_values_aggregation (aggregation.tests.AggregateTestCase)`
- ✅ `test_count (aggregation.tests.AggregateTestCase)`
- ✅ `test_count_distinct_expression (aggregation.tests.AggregateTestCase)`
- ✅ `test_count_star (aggregation.tests.AggregateTestCase)`
- ✅ `.dates() returns a distinct set of dates when applied to a`
- ✅ `test_decimal_max_digits_has_no_effect (aggregation.tests.AggregateTestCase)`
- ✅ `test_distinct_on_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_empty_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_empty_result_optimization (aggregation.tests.AggregateTestCase)`
- ✅ `test_even_more_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_exists_extra_where_with_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_exists_none_with_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_expression_on_aggregation (aggregation.tests.AggregateTestCase)`
- ✅ `test_filter_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `Filtering against an aggregate requires the usage of the HAVING clause.`
- ✅ `test_filtering (aggregation.tests.AggregateTestCase)`
- ✅ `test_fkey_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `Exists annotations are included in the GROUP BY if they are`
- ✅ `Subquery annotations are included in the GROUP BY if they are`
- ✅ `An annotation included in values() before an aggregate should be`
- ✅ `test_more_aggregation (aggregation.tests.AggregateTestCase)`
- ✅ `test_multi_arg_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_multiple_aggregates (aggregation.tests.AggregateTestCase)`
- ✅ `An annotation not included in values() before an aggregate should be`
- ✅ `test_nonaggregate_aggregation_throws (aggregation.tests.AggregateTestCase)`
- ✅ `test_nonfield_annotation (aggregation.tests.AggregateTestCase)`
- ✅ `test_order_of_precedence (aggregation.tests.AggregateTestCase)`
- ✅ `test_related_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `test_reverse_fkey_annotate (aggregation.tests.AggregateTestCase)`
- ✅ `test_single_aggregate (aggregation.tests.AggregateTestCase)`
- ✅ `Sum on a distinct() QuerySet should aggregate only the distinct items.`
- ✅ `test_sum_duration_field (aggregation.tests.AggregateTestCase)`
- ✅ `Subqueries do not needlessly contain ORDER BY, SELECT FOR UPDATE or`
- ✅ `Aggregation over sliced queryset works correctly.`
- ✅ `Doing exclude() on a foreign model after annotate() doesn't crash.`
- ✅ `test_values_aggregation (aggregation.tests.AggregateTestCase)`
- ✅ `test_values_annotation_with_expression (aggregation.tests.AggregateTestCase)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/sql/query.py` | +37 | −0 |
| `tests/aggregation/tests.py` | +24 | −0 |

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

**224.png**

![224.png](224.png)

**224.1.png**

![224.1.png](224.1.png)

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
index 9735ce1..17740d3 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -550,6 +550,43 @@ class Query(BaseExpression):
         Perform a COUNT() query using the current filter constraints.
         """
         obj = self.clone()
+        # Strip unused annotations from the count query. An annotation is
+        # kept when it is referenced by a filter, an ordering, another kept
+        # annotation, or when removing it would change which rows are
+        # counted (GROUP BY, values(), sliced or distinct queries),
+        # avoiding the cost of computing aggregates that don't affect the
+        # count result.
+        if (
+            self.annotations
+            and obj.group_by is None
+            and not obj.values_select
+            and not obj.is_sliced
+            and not obj.distinct
+            and not self.has_select_fields
+        ):
+            annotations_filter = {
+                col.alias for col in self._gen_cols(obj.where.children)
+            }
+            annotations_ordering = {
+                col.alias
+                for col in self._gen_cols(obj.order_by + obj.extra_order_by)
+            }
+            kept_annotations = annotations_filter | annotations_ordering
+            changed = True
+            while changed:
+                changed = False
+                for alias in set(obj.annotations) - kept_annotations:
+                    refs = {
+                        source.refs
+                        for source in obj.annotations[alias].get_source_expressions()
+                        if isinstance(source, Ref)
+                    }
+                    if refs & kept_annotations:
+                        kept_annotations.add(alias)
+                        changed = True
+            obj.set_annotation_mask(
+                (kept_annotations | {"__count"}) & set(obj.annotations)
+            )
         obj.add_annotation(Count("*"), alias="__count", is_summary=True)
         return obj.get_aggregation(using, ["__count"])["__count"]
 
diff --git a/tests/aggregation/tests.py b/tests/aggregation/tests.py
index 39c8a45..7da7450 100644
--- a/tests/aggregation/tests.py
+++ b/tests/aggregation/tests.py
@@ -541,6 +541,30 @@ class AggregateTestCase(TestCase):
         sql = ctx.captured_queries[0]["sql"]
         self.assertIn("SELECT COUNT(*) ", sql)
 
+    def test_count_unused_annotation_stripped(self):
+        # Unused annotations are stripped from count() queries, so that
+        # they don't force expensive GROUP BY queries.
+        with self.assertNumQueries(1) as ctx:
+            count = Book.objects.annotate(
+                num_authors=Count("authors"),
+            ).count()
+        self.assertEqual(count, 6)
+        sql = ctx.captured_queries[0]["sql"]
+        self.assertNotIn("num_authors", sql)
+        self.assertNotIn("GROUP BY", sql)
+        # Annotations referenced by filters are kept.
+        with self.assertNumQueries(1) as ctx:
+            count = (
+                Book.objects.annotate(
+                    num_authors=Count("authors"),
+                )
+                .filter(num_authors__gt=1)
+                .count()
+            )
+        self.assertEqual(count, 4)
+        sql = ctx.captured_queries[0]["sql"]
+        self.assertIn("num_authors", sql)
+
     def test_count_distinct_expression(self):
         aggs = Book.objects.aggregate(
             distinct_ratings=Count(
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Strip unused annotations from count queries
Description
	
The query below produces a SQL statement that includes the Count('chapters'), despite not not being used in any filter operations.
Book.objects.annotate(Count('chapters')).count()
It produces the same results as:
Book.objects.count()
Django could be more intelligent about what annotations to include in the query produced by queryset.count(), stripping out any annotations that are not referenced by filters, other annotations or ordering. This should speed up calls to count() with complex annotations.
There seems to be precedent for this: select_related calls are ignored with count() queries.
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
