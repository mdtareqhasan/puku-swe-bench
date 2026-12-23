<h1 align="center">Task 208 · <code>django__django-15851</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 8/8 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `b4817d20b9` |
| **Project version** | 4.2 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T20:16:58Z
FINISH   2026-12-22T20:18:14Z
ELAPSED  1m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **8/8** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_parameters (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`

</details>

<details><summary><b>Regression tests</b> — 8 passed, 0 failed</summary>

- ✅ `test_accent (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_basic (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_column (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_crash_password_does_not_leak (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_nopass (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_passfile (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_service (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`
- ✅ `test_ssl_certificate (dbshell.test_postgresql.PostgreSqlDbshellCommandTestCase)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/db/backends/postgresql/client.py` | +4 | −2 |
| `tests/dbshell/test_postgresql.py` | +15 | −1 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Django's PostgreSQL dbshell client built the psql argument list as [psql, <options>, dbname, ...parameters]. psql requires options to come before the database name; with e.g. manage.py dbshell -- -c "select ...", the dbname appeared before -c so psql ignored the extra arguments and just opened an interactive prompt on the default database.

**Solution**

django/db/backends/postgresql/client.py: in settings_to_cmd_args_env(), parameters are now appended right after the option flags and the dbname is appended last, so all psql options precede the database name. tests/dbshell/test_postgresql.py: updated test_parameters to expect the corrected order (["psql", "--help", "dbname"]) and added regression test test_parameters_before_dbname asserting full args order with -U/-h/-p plus user parameters ending with dbname.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 208 "dbshell.test_postgresql" -> Ran 10 tests, OK (skipped=1). After fix: "dbshell.test_postgresql dbshell.test_mysql backends.base.test_client" -> Ran 23 tests, OK (skipped=2), including new test_parameters_before_dbname. Also "dbshell.test_sqlite dbshell.test_oracle dbshell.tests" -> Ran 6 tests, OK (skipped=3). All green.

**Notes**

Initial attempt used label dbshell.test_psql which does not exist in this tree (module is test_postgresql). Pre-existing environment notes only: one SIGINT test skipped because it requires a live PostgreSQL connection, oracle tests skipped (no cx_Oracle). The existing test_parameters asserted the buggy order, so its expectation had to change alongside the source fix.


## Screenshots

**208.png**

![208.png](208.png)

**208.1.png**

![208.1.png](208.1.png)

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
diff --git a/django/db/backends/postgresql/client.py b/django/db/backends/postgresql/client.py
index 4c9bd63..f2aa5f0 100644
--- a/django/db/backends/postgresql/client.py
+++ b/django/db/backends/postgresql/client.py
@@ -32,9 +32,11 @@ class DatabaseClient(BaseDatabaseClient):
             args += ["-h", host]
         if port:
             args += ["-p", str(port)]
-        if dbname:
-            args += [dbname]
         args.extend(parameters)
+        if dbname:
+            # Database name must appear at the end so psql doesn't treat the
+            # remaining arguments as extra positional operands.
+            args.append(dbname)
 
         env = {}
         if passwd:
diff --git a/tests/dbshell/test_postgresql.py b/tests/dbshell/test_postgresql.py
index 02924d0..c7a9413 100644
--- a/tests/dbshell/test_postgresql.py
+++ b/tests/dbshell/test_postgresql.py
@@ -154,9 +154,23 @@ class PostgreSqlDbshellCommandTestCase(SimpleTestCase):
     def test_parameters(self):
         self.assertEqual(
             self.settings_to_cmd_args_env({"NAME": "dbname"}, ["--help"]),
-            (["psql", "dbname", "--help"], None),
+            (["psql", "--help", "dbname"], None),
         )
 
+    def test_parameters_before_dbname(self):
+        # Options must precede the database name so psql parses them.
+        args, env = self.settings_to_cmd_args_env(
+            {
+                "NAME": "dbname",
+                "USER": "someuser",
+                "HOST": "somehost",
+                "PORT": "444",
+            },
+            ["-c", "select * from some_table;"],
+        )
+        self.assertEqual(args, ["psql", "-U", "someuser", "-h", "somehost", "-p", "444", "-c", "select * from some_table;", "dbname"])
+        self.assertIsNone(env)
+
     @skipUnless(connection.vendor == "postgresql", "Requires a PostgreSQL connection")
     def test_sigint_handler(self):
         """SIGINT is ignored in Python and passed to psql to abort queries."""
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
dbshell additional parameters should be passed before dbname on PostgreSQL.
Description
	
psql expects all options to proceed the database name, if provided. So, if doing something like `./manage.py dbshell -- -c "select * from some_table;" one will get this:
$ ./manage.py dbshell -- -c "select * from some_table;"
psql: warning: extra command-line argument "-c" ignored
psql: warning: extra command-line argument "select * from some_table;" ignored
psql (10.21)
Type "help" for help.
some_database=>
It appears the args list just need to be constructed in the proper order, leaving the database name for the end of the args list.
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
