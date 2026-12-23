<h1 align="center">Task 225 · <code>django__django-16315</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 42/42 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `7d5329852f` |
| **Project version** | 4.2 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T00:40:35Z
FINISH   2026-12-23T00:43:22Z
ELAPSED  2m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **42/42** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_update_conflicts_unique_fields_update_fields_db_column (bulk_create.tests.BulkCreateTests)`

</details>

<details><summary><b>Regression tests</b> — 42 passed, 0 failed</summary>

- ✅ `test_batch_same_vals (bulk_create.tests.BulkCreateTests)`
- ✅ `test_bulk_insert_expressions (bulk_create.tests.BulkCreateTests)`
- ✅ `test_bulk_insert_nullable_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_efficiency (bulk_create.tests.BulkCreateTests)`
- ✅ `test_empty_model (bulk_create.tests.BulkCreateTests)`
- ✅ `test_explicit_batch_size (bulk_create.tests.BulkCreateTests)`
- ✅ `test_explicit_batch_size_efficiency (bulk_create.tests.BulkCreateTests)`
- ✅ `test_explicit_batch_size_respects_max_batch_size (bulk_create.tests.BulkCreateTests)`
- ✅ `test_ignore_conflicts_ignore (bulk_create.tests.BulkCreateTests)`
- ✅ `test_ignore_update_conflicts_exclusive (bulk_create.tests.BulkCreateTests)`
- ✅ `test_invalid_batch_size_exception (bulk_create.tests.BulkCreateTests)`
- ✅ `test_large_batch (bulk_create.tests.BulkCreateTests)`
- ✅ `test_large_batch_efficiency (bulk_create.tests.BulkCreateTests)`
- ✅ `Test inserting a large batch with objects having primary key set`
- ✅ `test_large_single_field_batch (bulk_create.tests.BulkCreateTests)`
- ✅ `test_long_and_short_text (bulk_create.tests.BulkCreateTests)`
- ✅ `Inserting non-ASCII values with a length in the range 2001 to 4000`
- ✅ `test_multi_table_inheritance_unsupported (bulk_create.tests.BulkCreateTests)`
- ✅ `test_non_auto_increment_pk (bulk_create.tests.BulkCreateTests)`
- ✅ `test_non_auto_increment_pk_efficiency (bulk_create.tests.BulkCreateTests)`
- ✅ `test_nullable_fk_after_parent (bulk_create.tests.BulkCreateTests)`
- ✅ `test_nullable_fk_after_parent_bulk_create (bulk_create.tests.BulkCreateTests)`
- ✅ `test_proxy_inheritance_supported (bulk_create.tests.BulkCreateTests)`
- ✅ `test_set_pk_and_insert_single_item (bulk_create.tests.BulkCreateTests)`
- ✅ `test_set_pk_and_query_efficiency (bulk_create.tests.BulkCreateTests)`
- ✅ `test_set_state (bulk_create.tests.BulkCreateTests)`
- ✅ `test_set_state_with_pk_specified (bulk_create.tests.BulkCreateTests)`
- ✅ `test_simple (bulk_create.tests.BulkCreateTests)`
- ✅ `test_unsaved_parent (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_invalid_unique_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_invalid_update_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_no_update_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_nonexistent_update_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_pk_in_update_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_two_fields_unique_fields_both (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_two_fields_unique_fields_first (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_two_fields_unique_fields_second (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_unique_fields (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_unique_fields_pk (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_unique_fields_required (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_unique_two_fields_unique_fields_both (bulk_create.tests.BulkCreateTests)`
- ✅ `test_update_conflicts_unique_two_fields_unique_fields_one (bulk_create.tests.BulkCreateTests)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/models/query.py` | +5 | −5 |
| `django/db/models/sql/compiler.py` | +2 | −2 |
| `tests/bulk_create/models.py` | +14 | −0 |
| `tests/bulk_create/tests.py` | +38 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

QuerySet.bulk_create(update_conflicts=True, update_fields=[...], unique_fields=[...]) generated ON CONFLICT / DO UPDATE SQL using the model field names instead of their db_column values, so fields with a mixed-case or otherwise renamed column (db_column) produced invalid SQL on backends like PostgreSQL. SQLInsertCompiler.as_sql passed the raw string lists from InsertQuery to connection.ops.on_conflict_suffix_sql, where they were quoted directly as identifiers.

**Solution**

django/db/models/sql/compiler.py: in SQLInsertCompiler.as_sql, convert self.query.update_fields and self.query.unique_fields to their .column values ([field.column for field in ...]) before passing them to ops.on_conflict_suffix_sql. django/db/models/query.py: _check_bulk_create_options now converts both update_fields and unique_fields name lists into model Field objects (via self.model._meta.get_field) and returns an (on_conflict, update_fields, unique_fields) tuple; bulk_create unpacks the tuple so the compiler receives Field objects for both lists. This makes the existing quoting logic quote db_column everywhere. tests/bulk_create/models.py: added UpsertUniqueConstraint model with two IntegerFields whose db_column differs in case plus a UniqueConstraint. tests/bulk_create/tests.py: added regression test test_update_conflicts_mixed_case_columns which upserts conflicting rows through that model and asserts the row is updated.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 225 'bulk_create' -> 8 errors (existing unique-field upsert tests failed after partial patch, including new regression test). After fix: same command -> Ran 51 tests, OK (skipped=7); related run 'bulk_create async.test_async_queryset delete queries' -> Ran 605 tests, OK (skipped=23, expected failures=2).

**Notes**

Intermediate state briefly exposed that update_fields was converted to Field objects while unique_fields stayed strings; fixed by converting both symmetrically in _check_bulk_create_options and returning the converted values via a tuple. No interruptions; no pre-existing failures observed.


## Screenshots

**225.png**

![225.png](225.png)

**225.1.png**

![225.1.png](225.1.png)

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
diff --git a/django/db/models/query.py b/django/db/models/query.py
index be8580f..cb7029a 100644
--- a/django/db/models/query.py
+++ b/django/db/models/query.py
@@ -698,7 +698,7 @@ class QuerySet(AltersData):
                 raise NotSupportedError(
                     "This database backend does not support ignoring conflicts."
                 )
-            return OnConflict.IGNORE
+            return OnConflict.IGNORE, update_fields, unique_fields
         elif update_conflicts:
             if not db_features.supports_update_conflicts:
                 raise NotSupportedError(
@@ -719,7 +719,7 @@ class QuerySet(AltersData):
                 raise ValueError(
                     "Unique fields that can trigger the upsert must be provided."
                 )
-            # Updating primary keys and non-concrete fields is forbidden.
+            # Convert field names to model fields for later use.
             update_fields = [self.model._meta.get_field(name) for name in update_fields]
             if any(not f.concrete or f.many_to_many for f in update_fields):
                 raise ValueError(
@@ -740,8 +740,8 @@ class QuerySet(AltersData):
                         "bulk_create() can only be used with concrete fields "
                         "in unique_fields."
                     )
-            return OnConflict.UPDATE
-        return None
+            return OnConflict.UPDATE, update_fields, unique_fields
+        return None, update_fields, unique_fields
 
     def bulk_create(
         self,
@@ -788,7 +788,7 @@ class QuerySet(AltersData):
             unique_fields = [
                 opts.pk.name if name == "pk" else name for name in unique_fields
             ]
-        on_conflict = self._check_bulk_create_options(
+        on_conflict, update_fields, unique_fields = self._check_bulk_create_options(
             ignore_conflicts,
             update_conflicts,
             update_fields,
diff --git a/django/db/models/sql/compiler.py b/django/db/models/sql/compiler.py
index 0562a71..cf5b712 100644
--- a/django/db/models/sql/compiler.py
+++ b/django/db/models/sql/compiler.py
@@ -1725,8 +1725,8 @@ class SQLInsertCompiler(SQLCompiler):
         on_conflict_suffix_sql = self.connection.ops.on_conflict_suffix_sql(
             fields,
             self.query.on_conflict,
-            self.query.update_fields,
-            self.query.unique_fields,
+            [field.column for field in self.query.update_fields],
+            [field.column for field in self.query.unique_fields],
         )
         if (
             self.returning_fields
diff --git a/tests/bulk_create/models.py b/tests/bulk_create/models.py
index 27abc41..b8c8331 100644
--- a/tests/bulk_create/models.py
+++ b/tests/bulk_create/models.py
@@ -75,6 +75,20 @@ class UpsertConflict(models.Model):
     name = models.CharField(max_length=15)
 
 
+class UpsertUniqueConstraint(models.Model):
+    upsert_unique_constraint_field_1 = models.IntegerField(db_column="UpsertUniqueConstraintField1")
+    upsert_unique_constraint_field_2 = models.IntegerField(db_column="UpsertUniqueConstraintField2")
+    name = models.CharField(db_column="Name", max_length=15)
+
+    class Meta:
+        constraints = [
+            models.UniqueConstraint(
+                fields=("upsert_unique_constraint_field_1", "upsert_unique_constraint_field_2"),
+                name="upsertuniqueconstraint_upsert_unique_constraint_field_1_upsert_unique_constraint_field_2_uniq",
+            ),
+        ]
+
+
 class NoFields(models.Model):
     pass
 
diff --git a/tests/bulk_create/tests.py b/tests/bulk_create/tests.py
index 6c490d1..0eb3206 100644
--- a/tests/bulk_create/tests.py
+++ b/tests/bulk_create/tests.py
@@ -34,6 +34,7 @@ from .models import (
     State,
     TwoFields,
     UpsertConflict,
+    UpsertUniqueConstraint,
 )
 
 
@@ -772,3 +773,40 @@ class BulkCreateTests(TestCase):
     @skipIfDBFeature("supports_update_conflicts_with_target")
     def test_update_conflicts_no_unique_fields(self):
         self._test_update_conflicts([])
+
+    @skipUnlessDBFeature(
+        "supports_update_conflicts", "supports_update_conflicts_with_target"
+    )
+    def test_update_conflicts_mixed_case_columns(self):
+        """
+        Fields with db_column set that differs in case must be quoted using
+        their db_column in ON CONFLICT / DO UPDATE clauses (#34980).
+        """
+        UpsertUniqueConstraint.objects.bulk_create(
+            [
+                UpsertUniqueConstraint(
+                    upsert_unique_constraint_field_1=1,
+                    upsert_unique_constraint_field_2=2,
+                    name="John",
+                ),
+            ]
+        )
+        conflicting_objects = [
+            UpsertUniqueConstraint(
+                upsert_unique_constraint_field_1=1,
+                upsert_unique_constraint_field_2=2,
+                name="Steve",
+            ),
+        ]
+        UpsertUniqueConstraint.objects.bulk_create(
+            conflicting_objects,
+            update_conflicts=True,
+            update_fields=["name"],
+            unique_fields=[
+                "upsert_unique_constraint_field_1",
+                "upsert_unique_constraint_field_2",
+            ],
+        )
+        self.assertEqual(UpsertUniqueConstraint.objects.count(), 1)
+        obj = UpsertUniqueConstraint.objects.get()
+        self.assertEqual(obj.name, "Steve")
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
QuerySet.bulk_create() crashes on mixed case columns in unique_fields/update_fields.
Description
	
Not sure exactly how to phrase this, but when I I'm calling bulk_update on the manager for a class with db_column set on fields the SQL is invalid. Ellipses indicate other fields excluded for clarity.
class ActivityBlackListed(models.Model):
	"""
	Originally sourced from Activity_BlackListed in /home/josh/PNDS_Interim_MIS-Data.accdb (13 records)
	"""
	class Meta:
		db_table = "Activity_BlackListed"
	blacklistid = models.IntegerField(primary_key=True, db_column="BlacklistID")
	sectorid = models.IntegerField(null=True, blank=True, db_column="SectorID")
	...
qs.bulk_create(instances, update_conflicts=True, update_fields=["sectorid", ...], unique_fields=["blacklistid"])
The "INSERT" code does take into account the db_columns
INSERT INTO "Activity_BlackListed" ("BlacklistID",...) VALUES (%s, ...),
The code which is generated for "ON CONFLICT" uses the field name and not the db_column which leads to a syntax error
'ON CONFLICT("blacklistid") DO UPDATE SET "sectorid" = EXCLUDED."sectorid", ...
PostgreSQL returns ERROR: column "blacklistid" does not exist at character 1508
What should be generated is I think:
'ON CONFLICT("BlacklistID") DO UPDATE SET "SectorID" = EXCLUDED."SectorID", ...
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
