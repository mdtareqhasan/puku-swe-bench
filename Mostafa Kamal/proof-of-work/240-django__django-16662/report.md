<h1 align="center">Task 240 · <code>django__django-16662</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 51/51 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `0eb3e9bd75` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T04:00:51Z
FINISH   2026-12-23T04:03:17Z
ELAPSED  2m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **51/51** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `#24155 - Tests ordering of imports.`

</details>

<details><summary><b>Regression tests</b> — 51 passed, 0 failed</summary>

- ✅ `test_args_kwargs_signature (migrations.test_writer.OperationWriterTests.test_args_kwargs_signature)`
- ✅ `test_args_signature (migrations.test_writer.OperationWriterTests.test_args_signature)`
- ✅ `test_empty_signature (migrations.test_writer.OperationWriterTests.test_empty_signature)`
- ✅ `test_expand_args_signature (migrations.test_writer.OperationWriterTests.test_expand_args_signature)`
- ✅ `test_kwargs_signature (migrations.test_writer.OperationWriterTests.test_kwargs_signature)`
- ✅ `test_multiline_args_signature (migrations.test_writer.OperationWriterTests.test_multiline_args_signature)`
- ✅ `test_nested_args_signature (migrations.test_writer.OperationWriterTests.test_nested_args_signature)`
- ✅ `test_nested_operation_expand_args_signature (migrations.test_writer.OperationWriterTests.test_nested_operation_expand_args_signature)`
- ✅ `test_custom_operation (migrations.test_writer.WriterTests.test_custom_operation)`
- ✅ `test_deconstruct_class_arguments (migrations.test_writer.WriterTests.test_deconstruct_class_arguments)`
- ✅ `Test comments at top of file.`
- ✅ `test_migration_path (migrations.test_writer.WriterTests.test_migration_path)`
- ✅ `django.db.models shouldn't be imported if unused.`
- ✅ `test_register_non_serializer (migrations.test_writer.WriterTests.test_register_non_serializer)`
- ✅ `test_register_serializer (migrations.test_writer.WriterTests.test_register_serializer)`
- ✅ `test_serialize_builtin_types (migrations.test_writer.WriterTests.test_serialize_builtin_types)`
- ✅ `test_serialize_builtins (migrations.test_writer.WriterTests.test_serialize_builtins)`
- ✅ `test_serialize_choices (migrations.test_writer.WriterTests.test_serialize_choices)`
- ✅ `Ticket #22943: Test serialization of class-based validators, including`
- ✅ `test_serialize_collections (migrations.test_writer.WriterTests.test_serialize_collections)`
- ✅ `Make sure compiled regex can be serialized.`
- ✅ `test_serialize_complex_func_index (migrations.test_writer.WriterTests.test_serialize_complex_func_index)`
- ✅ `test_serialize_constants (migrations.test_writer.WriterTests.test_serialize_constants)`
- ✅ `test_serialize_datetime (migrations.test_writer.WriterTests.test_serialize_datetime)`
- ✅ `Ticket #22679: makemigrations generates invalid code for (an empty`
- ✅ `test_serialize_enum_flags (migrations.test_writer.WriterTests.test_serialize_enum_flags)`
- ✅ `test_serialize_enums (migrations.test_writer.WriterTests.test_serialize_enums)`
- ✅ `test_serialize_fields (migrations.test_writer.WriterTests.test_serialize_fields)`
- ✅ `test_serialize_frozensets (migrations.test_writer.WriterTests.test_serialize_frozensets)`
- ✅ `test_serialize_functions (migrations.test_writer.WriterTests.test_serialize_functions)`
- ✅ `test_serialize_functools_partial (migrations.test_writer.WriterTests.test_serialize_functools_partial)`
- ✅ `test_serialize_functools_partialmethod (migrations.test_writer.WriterTests.test_serialize_functools_partialmethod)`
- ✅ `test_serialize_iterators (migrations.test_writer.WriterTests.test_serialize_iterators)`
- ✅ `test_serialize_lazy_objects (migrations.test_writer.WriterTests.test_serialize_lazy_objects)`
- ✅ `A reference in a local scope can't be serialized.`
- ✅ `test_serialize_managers (migrations.test_writer.WriterTests.test_serialize_managers)`
- ✅ `test_serialize_multiline_strings (migrations.test_writer.WriterTests.test_serialize_multiline_strings)`
- ✅ `test_serialize_nested_class (migrations.test_writer.WriterTests.test_serialize_nested_class)`
- ✅ `test_serialize_numbers (migrations.test_writer.WriterTests.test_serialize_numbers)`
- ✅ `test_serialize_path_like (migrations.test_writer.WriterTests.test_serialize_path_like)`
- ✅ `test_serialize_pathlib (migrations.test_writer.WriterTests.test_serialize_pathlib)`
- ✅ `test_serialize_range (migrations.test_writer.WriterTests.test_serialize_range)`
- ✅ `test_serialize_set (migrations.test_writer.WriterTests.test_serialize_set)`
- ✅ `test_serialize_settings (migrations.test_writer.WriterTests.test_serialize_settings)`
- ✅ `test_serialize_strings (migrations.test_writer.WriterTests.test_serialize_strings)`
- ✅ `test_serialize_timedelta (migrations.test_writer.WriterTests.test_serialize_timedelta)`
- ✅ `test_serialize_type_model (migrations.test_writer.WriterTests.test_serialize_type_model)`
- ✅ `test_serialize_type_none (migrations.test_writer.WriterTests.test_serialize_type_none)`
- ✅ `An unbound method used within a class body can be serialized.`
- ✅ `test_serialize_uuid (migrations.test_writer.WriterTests.test_serialize_uuid)`
- ✅ `Tests serializing a simple migration.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/migrations/writer.py` | +7 | −3 |
| `tests/migrations/test_writer.py` | +8 | −1 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

MigrationWriter.as_string() sorted generated migration imports purely by module name, so a plain 'import time' line could land after a 'from django.db import migrations, models' line. The Django coding style (and isort defaults) require all 'import module' statements to come before 'from module import objects', so newly generated migrations could fail isort checks.

**Solution**

django/db/migrations/writer.py: changed the sort key in MigrationWriter.as_string() from lambda i: i.split()[1] to lambda i: (i.startswith('from'), i.split()[1]), which groups plain 'import ...' statements before 'from ... import ...' statements, each group still sorted by module path. tests/migrations/test_writer.py: extended test_sorted_imports with an extra RunPython(math.floor) operation so two stdlib modules ('datetime', 'math') plus the django 'from' import appear, and asserted the output contains 'import datetime\nimport math\nfrom django.db import migrations, models\n' proving plain imports precede the from-import.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 240 'migrations.test_writer migrations.test_autodetector' -> Ran 224 tests, OK. After fix: same command -> Ran 224 tests, OK (exit 0). Some extra labels tried mid-run (migrations.test_migration, tests.maker, migrations.test_commands.make_migrations) did not resolve as modules; no real tests failed other than my own regression test while iterating on it.

**Notes**

No pre-existing failures observed; baseline was green. git status --porcelain was empty before starting. While extending the regression test: functools.reduce serializes to the C-backed '_functools' module and functools.cmp_to_key(...) returns an unserializable KeyWrapper, so math.floor was used instead.


## Screenshots

**240.png**

![240.png](240.png)

**240.1.png**

![240.1.png](240.1.png)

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
diff --git a/django/db/migrations/writer.py b/django/db/migrations/writer.py
index a59f0c8..a6ab7b2 100644
--- a/django/db/migrations/writer.py
+++ b/django/db/migrations/writer.py
@@ -173,9 +173,13 @@ class MigrationWriter:
         else:
             imports.add("from django.db import migrations")
 
-        # Sort imports by the package / module to be imported (the part after
-        # "from" in "from ... import ..." or after "import" in "import ...").
-        sorted_imports = sorted(imports, key=lambda i: i.split()[1])
+        # Sort imports as per Django coding style and isort defaults: all
+        # "import module" statements before "from module import objects",
+        # each section sorted by its module name.
+        sorted_imports = sorted(
+            imports,
+            key=lambda i: (i.startswith("from"), i.split()[1]),
+        )
         items["imports"] = "\n".join(sorted_imports) + "\n" if imports else ""
         if migration_imports:
             items["imports"] += (
diff --git a/tests/migrations/test_writer.py b/tests/migrations/test_writer.py
index 1c11c68..d1ff5bb 100644
--- a/tests/migrations/test_writer.py
+++ b/tests/migrations/test_writer.py
@@ -915,10 +915,17 @@ class WriterTests(SimpleTestCase):
                 ]
             },
         )
+        # Add an operation referencing a second standard library module so
+        # that plain "import ..." statements can be checked for placement
+        # before "from ... import ..." statements.
+        migration.operations.append(
+            migrations.RunPython(code=math.floor),
+        )
         writer = MigrationWriter(migration)
         output = writer.as_string()
         self.assertIn(
-            "import datetime\nfrom django.db import migrations, models\n",
+            "import datetime\nimport math\n"
+            "from django.db import migrations, models\n",
             output,
         )
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Migration import ordering violates coding style and isort defaults
Description
	
New migration files are generated with imports sorted by module, independent of import style. For example:
import datetime
from django.db import migrations, models
import time
The ​Django coding style specifies:
Place all import module statements before from module import objects in each section.
This guidance is the same as what isort does by default, ​as documented here. Newly generated migrations can fail isort for this reason.
This would mean migration files should instead be generated like this:
import datetime
import time
from django.db import migrations, models
For reference, previous issues related to migration import sorting: #24155, #25384.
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
