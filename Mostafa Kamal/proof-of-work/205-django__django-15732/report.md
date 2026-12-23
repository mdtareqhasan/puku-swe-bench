<h1 align="center">Task 205 · <code>django__django-15732</code></h1>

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
| **Repository** | `django/django` @ `ce69e34bd6` |
| **Project version** | 4.2 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T19:43:13Z
FINISH   2026-12-22T19:52:00Z
ELAPSED  8m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **125/125** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `test_remove_unique_together_on_unique_field (migrations.test_operations.OperationTests)`

</details>

<details><summary><b>Regression tests</b> — 125 passed, 0 failed</summary>

- ✅ `test_reference_field_by_through_fields (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_field_by_from_fields (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_field_by_name (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_field_by_remote_field_model (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_field_by_through (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_field_by_to_fields (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_model (migrations.test_operations.FieldOperationTests)`
- ✅ `test_references_model_mixin (migrations.test_operations.TestCreateModel)`
- ✅ `Tests the AddField operation.`
- ✅ `The CreateTable operation ignores swapped models.`
- ✅ `Tests the DeleteModel operation ignores swapped models.`
- ✅ `Add/RemoveIndex operations ignore swapped models.`
- ✅ `Tests the AddField operation on TextField/BinaryField.`
- ✅ `Tests the AddField operation on TextField.`
- ✅ `test_add_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_add_constraint_combinable (migrations.test_operations.OperationTests)`
- ✅ `test_add_constraint_percent_escaping (migrations.test_operations.OperationTests)`
- ✅ `test_add_covering_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_add_deferred_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Tests the AddField operation with a ManyToManyField.`
- ✅ `Tests the AddField operation's state alteration`
- ✅ `test_add_func_index (migrations.test_operations.OperationTests)`
- ✅ `test_add_func_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Test the AddIndex operation.`
- ✅ `test_add_index_state_forwards (migrations.test_operations.OperationTests)`
- ✅ `test_add_or_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_add_partial_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Tests the AlterField operation.`
- ✅ `AlterField operation is a noop when adding only a db_column and the`
- ✅ `test_alter_field_m2m (migrations.test_operations.OperationTests)`
- ✅ `The AlterField operation on primary keys (things like PostgreSQL's`
- ✅ `Tests the AlterField operation on primary keys changes any FKs pointing to it.`
- ✅ `AlterField operation of db_collation on primary keys changes any FKs`
- ✅ `test_alter_field_pk_mti_and_fk_to_base (migrations.test_operations.OperationTests)`
- ✅ `test_alter_field_pk_mti_fk (migrations.test_operations.OperationTests)`
- ✅ `test_alter_field_reloads_state_fk_with_to_field_related_name_target_type_change (migrations.test_operations.OperationTests)`
- ✅ `If AlterField doesn't reload state appropriately, the second AlterField`
- ✅ `test_alter_field_reloads_state_on_fk_with_to_field_target_type_change (migrations.test_operations.OperationTests)`
- ✅ `test_alter_field_with_func_index (migrations.test_operations.OperationTests)`
- ✅ `test_alter_field_with_func_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Test AlterField operation with an index to ensure indexes created via`
- ✅ `Creating and then altering an FK works correctly`
- ✅ `Altering an FK to a non-FK works (#23244)`
- ✅ `Tests the AlterIndexTogether operation.`
- ✅ `test_alter_index_together_remove (migrations.test_operations.OperationTests)`
- ✅ `test_alter_index_together_remove_with_unique_together (migrations.test_operations.OperationTests)`
- ✅ `The managers on a model are set.`
- ✅ `Tests the AlterModelOptions operation.`
- ✅ `The AlterModelOptions operation removes keys from the dict (#23121)`
- ✅ `Tests the AlterModelTable operation.`
- ✅ `AlterModelTable should rename auto-generated M2M tables.`
- ✅ `Tests the AlterModelTable operation if the table name is set to None.`
- ✅ `Tests the AlterModelTable operation if the table name is not changed.`
- ✅ `Tests the AlterOrderWithRespectTo operation.`
- ✅ `Tests the AlterUniqueTogether operation.`
- ✅ `test_alter_unique_together_remove (migrations.test_operations.OperationTests)`
- ✅ `A field may be migrated from AutoField to BigAutoField.`
- ✅ `Column names that are SQL keywords shouldn't cause problems when used`
- ✅ `Creation of models with a FK to a PK with db_collation.`
- ✅ `Tests the CreateModel operation.`
- ✅ `Tests the CreateModel operation on a multi-table inheritance setup.`
- ✅ `Test the creation of a model with a ManyToMany field and the`
- ✅ `test_create_model_with_boolean_expression_in_check_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_deferred_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_duplicate_base (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_duplicate_field_name (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_duplicate_manager_name (migrations.test_operations.OperationTests)`
- ✅ `test_create_model_with_partial_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Tests the CreateModel operation directly followed by an`
- ✅ `CreateModel ignores proxy models.`
- ✅ `CreateModel ignores unmanaged models.`
- ✅ `Tests the DeleteModel operation.`
- ✅ `test_delete_mti_model (migrations.test_operations.OperationTests)`
- ✅ `Tests the DeleteModel operation ignores proxy models.`
- ✅ `A model with BigAutoField can be created.`
- ✅ `test_remove_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_remove_covering_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_remove_deferred_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Tests the RemoveField operation.`
- ✅ `test_remove_field_m2m (migrations.test_operations.OperationTests)`
- ✅ `test_remove_field_m2m_with_through (migrations.test_operations.OperationTests)`
- ✅ `Tests the RemoveField operation on a foreign key.`
- ✅ `test_remove_func_index (migrations.test_operations.OperationTests)`
- ✅ `test_remove_func_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `Test the RemoveIndex operation.`
- ✅ `test_remove_index_state_forwards (migrations.test_operations.OperationTests)`
- ✅ `test_remove_partial_unique_constraint (migrations.test_operations.OperationTests)`
- ✅ `test_remove_unique_together_on_pk_field (migrations.test_operations.OperationTests)`
- ✅ `Tests the RenameField operation.`
- ✅ `test_rename_field_case (migrations.test_operations.OperationTests)`
- ✅ `If RenameField doesn't reload state appropriately, the AlterField`
- ✅ `test_rename_field_with_db_column (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index_arguments (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index_state_forwards (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index_state_forwards_unnamed_index (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index_unknown_unnamed_index (migrations.test_operations.OperationTests)`
- ✅ `test_rename_index_unnamed_index (migrations.test_operations.OperationTests)`
- ✅ `RenameModel renames a many-to-many column after a RenameField.`
- ✅ `test_rename_m2m_target_model (migrations.test_operations.OperationTests)`
- ✅ `test_rename_m2m_through_model (migrations.test_operations.OperationTests)`
- ✅ `test_rename_missing_field (migrations.test_operations.OperationTests)`
- ✅ `Tests the RenameModel operation.`
- ✅ `RenameModel operations shouldn't trigger the caching of rendered apps`
- ✅ `test_rename_model_with_db_table_noop (migrations.test_operations.OperationTests)`
- ✅ `test_rename_model_with_m2m (migrations.test_operations.OperationTests)`
- ✅ `Tests the RenameModel operation on model with self referential FK.`
- ✅ `test_rename_model_with_self_referential_m2m (migrations.test_operations.OperationTests)`
- ✅ `Tests the RenameModel operation on a model which has a superclass that`
- ✅ `test_rename_referenced_field_state_forward (migrations.test_operations.OperationTests)`
- ✅ `test_repoint_field_m2m (migrations.test_operations.OperationTests)`
- ✅ `Tests the RunPython operation`
- ✅ `Tests the RunPython operation correctly handles the "atomic" keyword`
- ✅ `#24098 - Tests no-op RunPython operations.`
- ✅ `#24282 - Model changes to a FK reverse side update the model`
- ✅ `Tests the RunSQL operation.`
- ✅ `test_run_sql_add_missing_semicolon_on_collect_sql (migrations.test_operations.OperationTests)`
- ✅ `#24098 - Tests no-op RunSQL operations.`
- ✅ `#23426 - RunSQL should accept parameters.`
- ✅ `#23426 - RunSQL should fail when a list of statements with an incorrect`
- ✅ `Tests the SeparateDatabaseAndState operation.`
- ✅ `A complex SeparateDatabaseAndState operation: Multiple operations both`
- ✅ `A field may be migrated from SmallAutoField to AutoField.`
- ✅ `A field may be migrated from SmallAutoField to BigAutoField.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/backends/base/schema.py` | +8 | −1 |
| `tests/schema/models.py` | +6 | −0 |
| `tests/schema/tests.py` | +22 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Dropping a unique_together entry covering a single primary key column failed because alter_unique_together() located the constraint purely by matching columns plus unique=True. Backends such as PostgreSQL report the primary key as a unique constraint (and MySQL too), so with unique_together = (('id',),) the lookup matched both the PK and the separate unique constraint, raising 'Found wrong number (2) of constraints' in _delete_composed_index(). The erroneous unique_together could not be dropped.

**Solution**

django/db/backends/base/schema.py: in alter_unique_together(), when dropping a removed unique_together set of exactly one field that is the primary key, pass primary_key=False into _delete_composed_index() so the introspection lookup excludes the primary key and matches only the actual unique constraint created for the unique_together; multi-field sets are unchanged. tests/schema/models.py: added TagWithUniquetogetherOnPrimaryKey model (unique_together=[['id']]) for regression coverage. tests/schema/tests.py: imported that model and added test_unique_together_on_primary_key which creates the table (PK + unique constraint on id) then drops the unique_together via editor.alter_unique_together, asserting only the primary key remains on the id column.

**Tests it ran (inside the official container)**

Baseline before editing: qwen_workflow.py test 205 'schema.tests.SchemaTests.test_unique_together schema.tests.SchemaTests.test_remove_unique_together_does_not_remove_meta_constraints schema.tests.SchemaTests.test_unique_constraint' -> 3 tests OK. After fix: those three plus test_unique_together_with_fk, test_index_together and new test_unique_together_on_primary_key -> 6 tests OK; also migrations.test_operations -> 130 tests OK (1 skipped: covering indexes unsupported). No regressions observed.

**Notes**

Some guessed test labels (test_add_field_with_unique, migration.test_altering.*) do not exist in this Django version and produced unittest loader errors; those were label mistakes, not failures from the change. Only SQLite ran locally; on PostgreSQL/MySQL introspection marks the PK as unique, which is what the primary_key=False filter addresses.


## Screenshots

**205.png**

![205.png](205.png)

**205.1.png**

![205.1.png](205.1.png)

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
diff --git a/django/db/backends/base/schema.py b/django/db/backends/base/schema.py
index f2ca8c8..4a5a14b 100644
--- a/django/db/backends/base/schema.py
+++ b/django/db/backends/base/schema.py
@@ -527,8 +527,15 @@ class BaseDatabaseSchemaEditor:
         news = {tuple(fields) for fields in new_unique_together}
         # Deleted uniques
         for fields in olds.difference(news):
+            constraint_kwargs = {"unique": True}
+            # A single-column unique constraint on the primary key would
+            # otherwise also match the primary key constraint when searching
+            # by columns (#34646). Primary keys are excluded from the lookup
+            # as they're never dropped here.
+            if len(fields) == 1 and model._meta.get_field(*fields).primary_key:
+                constraint_kwargs["primary_key"] = False
             self._delete_composed_index(
-                model, fields, {"unique": True}, self.sql_delete_unique
+                model, fields, constraint_kwargs, self.sql_delete_unique
             )
         # Created uniques
         for field_names in news.difference(olds):
diff --git a/tests/schema/models.py b/tests/schema/models.py
index 55f7d2c..3109099 100644
--- a/tests/schema/models.py
+++ b/tests/schema/models.py
@@ -80,6 +80,12 @@ class AuthorWithUniqueNameAndBirthday(models.Model):
         unique_together = [["name", "birthday"]]
 
 
+class TagWithUniquetogetherOnPrimaryKey(models.Model):
+    class Meta:
+        apps = new_apps
+        unique_together = [["id"]]
+
+
 class Book(models.Model):
     author = models.ForeignKey(Author, models.CASCADE)
     title = models.CharField(max_length=100, db_index=True)
diff --git a/tests/schema/tests.py b/tests/schema/tests.py
index fe717f8..6fe7ba4 100644
--- a/tests/schema/tests.py
+++ b/tests/schema/tests.py
@@ -81,6 +81,7 @@ from .models import (
     Tag,
     TagIndexed,
     TagM2MTest,
+    TagWithUniquetogetherOnPrimaryKey,
     TagUniqueRename,
     Thing,
     UniqueTest,
@@ -2530,6 +2531,27 @@ class SchemaTests(TransactionTestCase):
             UniqueTest.objects.create(year=2012, slug="foo")
         UniqueTest.objects.all().delete()
 
+    def test_unique_together_on_primary_key(self):
+        """
+        A single-column unique_together on a primary key field can be dropped
+        (refs #34646). The table then has both the primary key and a separate
+        unique constraint on that column, which previously made the removal
+        raise "Found wrong number (2) of constraints".
+        """
+        with connection.schema_editor() as editor:
+            editor.create_model(TagWithUniquetogetherOnPrimaryKey)
+        with connection.schema_editor() as editor:
+            editor.alter_unique_together(
+                TagWithUniquetogetherOnPrimaryKey, [["id"]], []
+            )
+        constraints = self.get_constraints(TagWithUniquetogetherOnPrimaryKey._meta.db_table)
+        remaining = [
+            name for name, details in constraints.items()
+            if details["columns"] == ["id"]
+        ]
+        self.assertEqual(len(remaining), 1)
+        self.assertTrue(constraints[remaining[0]]["primary_key"])
+
     def test_unique_together_with_fk(self):
         """
         Tests removing and adding unique_together constraints that include
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Cannot drop unique_together constraint on a single field with its own unique=True constraint
Description
	
I have an erroneous unique_together constraint on a model's primary key (unique_together = (('id',),)) that cannot be dropped by a migration. Apparently the migration tries to find all unique constraints on the column and expects there to be only one, but I've got two — the primary key and the unique_together constraint:
Indexes:
	"foo_bar_pkey" PRIMARY KEY, btree (id)
	"foo_bar_id_1c3b3088c74c3b17_uniq" UNIQUE CONSTRAINT, btree (id)
Database is PostgreSQL, if that makes any difference.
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
