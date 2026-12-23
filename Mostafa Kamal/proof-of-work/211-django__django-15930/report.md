<h1 align="center">Task 211 · <code>django__django-15930</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 88/88 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `63884829ac` |
| **Project version** | 4.2 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T20:41:24Z
FINISH   2026-12-22T20:54:10Z
ELAPSED  12m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **88/88** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_annotate_with_full_when (expressions_case.tests.CaseExpressionTests)`

</details>

<details><summary><b>Regression tests</b> — 88 passed, 0 failed</summary>

- ✅ `test_empty_q_object (expressions_case.tests.CaseWhenTests)`
- ✅ `test_invalid_when_constructor_args (expressions_case.tests.CaseWhenTests)`
- ✅ `test_only_when_arguments (expressions_case.tests.CaseWhenTests)`
- ✅ `test_conditional_aggregation_example (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_conditional_update_example (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_filter_example (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_hash (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_lookup_example (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_simple_example (expressions_case.tests.CaseDocumentationExamples)`
- ✅ `test_aggregate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_aggregate_with_expression_as_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_aggregate_with_expression_as_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_aggregation_empty_cases (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_exclude (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_filter_decimal (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_values_not_in_order_by (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_aggregation_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_aggregation_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_aggregation_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_annotation_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_annotation_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_annotation_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_empty_when (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_expression_as_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_expression_as_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_in_clause (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_join_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_join_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_with_join_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_annotate_without_default (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_case_reuse (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_combined_expression (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_combined_q_object (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_condition_with_lookups (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_aggregation_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_aggregation_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_aggregation_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_annotation_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_annotation_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_annotation_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_expression_as_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_expression_as_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_join_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_join_in_predicate (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_with_join_in_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_filter_without_default (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_in_subquery (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_join_promotion (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_join_promotion_multiple_annotations (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_lookup_different_fields (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_lookup_in_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_m2m_exclude (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_m2m_reuse (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_order_by_conditional_explicit (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_order_by_conditional_implicit (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_big_integer (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_binary (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_boolean (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_date (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_date_time (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_decimal (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_duration (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_email (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_file (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_file_path (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_fk (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_float (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_generic_ip_address (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_image (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_null_boolean (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_positive_big_integer (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_positive_integer (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_positive_small_integer (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_slug (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_small_integer (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_string (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_text (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_time (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_url (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_uuid (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_with_expression_as_condition (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_with_expression_as_value (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_with_join_in_condition_raise_field_error (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_with_join_in_predicate_raise_field_error (expressions_case.tests.CaseExpressionTests)`
- ✅ `test_update_without_default (expressions_case.tests.CaseExpressionTests)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/expressions.py` | +5 | −0 |
| `tests/expressions_case/tests.py` | +12 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Case(When(~Q(pk__in=[]), then=Value(True)), ...) produced invalid SQL CASE WHEN THEN true .... The negated Q resolves to a WhereNode whose only child (In with empty rhs) raises EmptyResultSet at compile time; WhereNode.as_sql turns that into an empty string for the negated all-empty case, and When.as_sql pasted it into the WHEN template, yielding WHEN THEN which backends reject. Positive Case(When(Q(pk__in=[]), ...)) already worked because Case.as_sql catches EmptyResultSet and drops the whole branch.

**Solution**

django/db/models/expressions.py: in When.as_sql(), if the compiled condition SQL is empty (the resolved WHERE condition matches every row, e.g. ~Q(pk__in=[])), substitute 1 = 1 so the generated CASE expression stays syntactically valid and the branch fires for every row. tests/expressions_case/tests.py: added one regression test test_case_with_negated_empty_q_annotation replicating the issue. Final diff touches only these two files.

**Tests it ran (inside the official container)**

Baseline: annotations expressions_case queries -> Ran 629 tests OK; targeted empty-Q tests OK. Repro: new test failed pre-fix with sqlite3 OperationalError near THEN. After fix: repro test passes; combined targeted run OK; broad runs (1706 tests incl. expressions_case, annotations, queries, or_lookups, xor_lookups, expressions, aggregation, lookup, basic, ordering, dates, db_functions, delete, model_inheritance, select_related, prefetch_related) OK; final 700-test confirmation OK. Only failures were ModuleNotFoundError loader errors from nonexistent test labels I guessed, not code failures.

**Notes**

Existing ExpressionWrapper(~Q(pk__in=[])) annotation path already worked; bug was specific to When()/CASE contexts. Verified normal WHERE-clause elision unchanged; 1 = 1 mirrors the compiler existing hardcoded 0 = 1 always-false predicate. All runs through qwen_workflow.py container script; no git mutations.


## Screenshots

**211.png**

![211.png](211.png)

**211.1.png**

![211.1.png](211.1.png)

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
diff --git a/django/db/models/expressions.py b/django/db/models/expressions.py
index 822968e..25876da 100644
--- a/django/db/models/expressions.py
+++ b/django/db/models/expressions.py
@@ -1299,6 +1299,11 @@ class When(Expression):
         template_params = extra_context
         sql_params = []
         condition_sql, condition_params = compiler.compile(self.condition)
+        if not condition_sql:
+            # An empty condition means the Q matches every row (e.g. a
+            # negated filter such as ~Q(pk__in=[])). Emit valid always-true
+            # SQL instead of an invalid "WHEN THEN ..." expression.
+            condition_sql = "1 = 1"
         template_params["condition"] = condition_sql
         sql_params.extend(condition_params)
         result_sql, result_params = compiler.compile(self.result)
diff --git a/tests/expressions_case/tests.py b/tests/expressions_case/tests.py
index 9bad0b8..cf90dd7 100644
--- a/tests/expressions_case/tests.py
+++ b/tests/expressions_case/tests.py
@@ -415,6 +415,18 @@ class CaseExpressionTests(TestCase):
         self.assertEqual(len(objects), CaseTestModel.objects.count())
         self.assertTrue(all(obj.selected == "not selected" for obj in objects))
 
+    def test_case_with_negated_empty_q_annotation(self):
+        # ~Q(pk__in=[]) matches every row (ticket #34276).
+        objects = CaseTestModel.objects.annotate(
+            selected=Case(
+                When(~Q(pk__in=[]), then=Value(True)),
+                default=Value(False),
+                output_field=BooleanField(),
+            )
+        ).order_by("-selected", "pk")
+        self.assertEqual(len(objects), CaseTestModel.objects.count())
+        self.assertTrue(all(obj.selected for obj in objects))
+
     def test_combined_expression(self):
         self.assertQuerysetEqual(
             CaseTestModel.objects.annotate(
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Case() crashes with ~Q(pk__in=[]).
Description
	
The following code generates a syntax error. 
User.objects.annotate(
	_a=Case(
		When(~Q(pk__in=[]), then=Value(True)),
		default=Value(False),
		output_field=BooleanField(),
	)
).order_by("-a").values("pk")
The error is: 
ProgrammingError: syntax error at or near "THEN"
LINE 1: ..._user"."id" FROM "users_user" ORDER BY CASE WHEN THEN true ...
The generated SQL is: 
SELECT "users_user"."id" FROM "users_user" ORDER BY CASE WHEN THEN True ELSE False END ASC
I expected behavior to annotate all rows with the value True since they all match.
Relevant because ~Q(pkin=[]) is a sentinel value that is sometimes returned by application code.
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
