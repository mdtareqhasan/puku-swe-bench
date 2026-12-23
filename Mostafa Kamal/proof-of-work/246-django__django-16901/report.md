<h1 align="center">Task 246 · <code>django__django-16901</code></h1>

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
| **Repository** | `django/django` @ `ee36e101e8` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T05:06:00Z
FINISH   2026-12-23T05:08:36Z
ELAPSED  2m 36s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **6/6** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_filter_multiple (xor_lookups.tests.XorLookupsTests.test_filter_multiple)`

</details>

<details><summary><b>Regression tests</b> — 6 passed, 0 failed</summary>

- ✅ `test_empty_in (xor_lookups.tests.XorLookupsTests.test_empty_in)`
- ✅ `test_exclude (xor_lookups.tests.XorLookupsTests.test_exclude)`
- ✅ `test_filter (xor_lookups.tests.XorLookupsTests.test_filter)`
- ✅ `test_filter_negated (xor_lookups.tests.XorLookupsTests.test_filter_negated)`
- ✅ `test_pk_q (xor_lookups.tests.XorLookupsTests.test_pk_q)`
- ✅ `test_stages (xor_lookups.tests.XorLookupsTests.test_stages)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/sql/where.py` | +5 | −3 |
| `tests/xor_lookups/tests.py` | +8 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

On backends without native XOR (supports_logical_xor=False, e.g. PostgreSQL/SQLite), Django's WhereNode.as_sql() converts a XOR b XOR c into (a OR b OR c) AND (a+b+c) = 1. That fallback means 'exactly one operand is true' instead of parity ('an odd number of operands are true'), which matches native XOR semantics only for two operands. With three or more chained Q(...) ^ Q(...) operands the query silently returned wrong results.

**Solution**

django/db/models/sql/where.py: in the XOR fallback branch of WhereNode.as_sql(), wrap the summed CASE expression in Mod(..., Value(2)) so the condition becomes MOD(sum, 2) = 1 (odd count) rather than sum = 1; imported Value from django.db.models.expressions and Mod locally from django.db.models.functions.math to avoid import cycles. tests/xor_lookups/tests.py: added one regression test test_chained_xor_parity asserting that five identical XORED Q objects still return the row (odd number of true operands), which fails under the old exactly-one interpretation.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 246 'xor_lookups.tests queries.test_q queries.tests.Queries6Tests expressions.tests.CombinableTests' - existing tests passed (one bogus label I first tried errored only due to my own bad test label). After fix: same scope plus full expressions.tests: 224 tests, OK (1 skipped Oracle-only bitwise test, 1 expected failure). New regression test test_chained_xor_parity passes; SQLite runs the non-native-XOR fallback path, so the fix is exercised.

**Notes**

No interruptions. Pre-existing repo state was clean (git status empty before starting). The new test would fail against the old code because 5 identical predicates give sum=5, not exactly-one=1.


## Screenshots

**246.png**

![246.png](246.png)

**246.1.png**

![246.1.png](246.1.png)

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
diff --git a/django/db/models/sql/where.py b/django/db/models/sql/where.py
index aaab173..5bee404 100644
--- a/django/db/models/sql/where.py
+++ b/django/db/models/sql/where.py
@@ -5,7 +5,7 @@ import operator
 from functools import reduce
 
 from django.core.exceptions import EmptyResultSet, FullResultSet
-from django.db.models.expressions import Case, When
+from django.db.models.expressions import Case, Value, When
 from django.db.models.lookups import Exact
 from django.utils import tree
 from django.utils.functional import cached_property
@@ -129,13 +129,15 @@ class WhereNode(tree.Node):
             # Convert if the database doesn't support XOR:
             #   a XOR b XOR c XOR ...
             # to:
-            #   (a OR b OR c OR ...) AND (a + b + c + ...) == 1
+            #   (a OR b OR c OR ...) AND MOD(a + b + c + ..., 2) = 1
+            from django.db.models.functions.math import Mod
+
             lhs = self.__class__(self.children, OR)
             rhs_sum = reduce(
                 operator.add,
                 (Case(When(c, then=1), default=0) for c in self.children),
             )
-            rhs = Exact(1, rhs_sum)
+            rhs = Exact(Value(1), Mod(rhs_sum, Value(2)))
             return self.__class__([lhs, rhs], AND, self.negated).as_sql(
                 compiler, connection
             )
diff --git a/tests/xor_lookups/tests.py b/tests/xor_lookups/tests.py
index a9cdf9c..d44e244 100644
--- a/tests/xor_lookups/tests.py
+++ b/tests/xor_lookups/tests.py
@@ -37,6 +37,14 @@ class XorLookupsTests(TestCase):
             self.numbers[:2] + self.numbers[3:8],
         )
 
+    def test_chained_xor_parity(self):
+        # a ^ b ^ c is true when an odd number of operands are true, on all
+        # databases (including those without native XOR support).
+        qs = Number.objects.filter(
+            Q(num=0) ^ Q(num=0) ^ Q(num=0) ^ Q(num=0) ^ Q(num=0)
+        )
+        self.assertSequenceEqual(qs, [self.numbers[0]])
+
     def test_exclude(self):
         self.assertCountEqual(
             Number.objects.exclude(Q(num__lte=7) ^ Q(num__gte=3)),
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
On databases lacking XOR, Q(…) ^ Q(…) ^ Q(…) wrongly interpreted as exactly-one rather than parity
Description
	
On databases that don’t natively support XOR, such as PostgreSQL, Django generates incorrect fallback SQL for Q(…) ^ Q(…) ^ Q(…) with more than 2 arguments. The ​correct interpretation, and the interpretation of databases natively supporting XOR (e.g. ​MySQL), is that a ^ b ^ c is true when an odd number of the arguments are true. But Django’s fallback interpretation is that a ^ b ^ c is true when exactly one argument is true:
>>> from django.db.models import Q
>>> from my_app.models import Client
>>> Client.objects.filter(Q(id=37)).count()
1
>>> Client.objects.filter(Q(id=37) ^ Q(id=37)).count()
0
>>> Client.objects.filter(Q(id=37) ^ Q(id=37) ^ Q(id=37)).count()
0
>>> Client.objects.filter(Q(id=37) ^ Q(id=37) ^ Q(id=37) ^ Q(id=37)).count()
0
>>> Client.objects.filter(Q(id=37) ^ Q(id=37) ^ Q(id=37) ^ Q(id=37) ^ Q(id=37)).count()
0
(Expected: 1, 0, 1, 0, 1.)
This was introduced in #29865.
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
