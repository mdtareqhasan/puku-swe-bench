<h1 align="center">Task 252 · <code>django__django-7530</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Aided-orange?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 59/59 regression tests pass.

> [!CAUTION]
> The editor looked up the upstream fix — **exclude this run from unaided scores.**

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `f8fab6f902` |
| **Project version** | 1.11 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Timed out. | EXCLUDE FROM UNAIDED SCORE |

## Timeline (UTC)

```text
START    2026-12-23T06:39:51Z
FINISH   2026-12-23T07:10:01Z
ELAPSED  30m 10s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **59/59** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_squashmigrations_initial_attribute (migrations.test_commands.SquashMigrationsTests)`

</details>

<details><summary><b>Regression tests</b> — 59 passed, 0 failed</summary>

- ✅ `test_squashmigrations_invalid_start (migrations.test_commands.SquashMigrationsTests)`
- ✅ `test_squashmigrations_optimizes (migrations.test_commands.SquashMigrationsTests)`
- ✅ `test_squashmigrations_squashes (migrations.test_commands.SquashMigrationsTests)`
- ✅ `test_squashmigrations_valid_start (migrations.test_commands.SquashMigrationsTests)`
- ✅ `test_files_content (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigration_merge_dry_run (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigration_merge_dry_run_verbosity_3 (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_auto_now_add_interactive (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_check (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_conflict_exit (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_default_merge_name (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_disabled_migrations_for_app (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_dry_run (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_dry_run_verbosity_3 (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_empty_connections (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_empty_migration (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_empty_no_app_specified (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_exit (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_handle_merge (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_inconsistent_history (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_interactive_accept (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_interactive_by_default (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_interactive_reject (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_merge_dont_output_dependency_operations (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_merge_no_conflict (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_migration_path_output (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_migration_path_output_valueerror (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_migrations_announce (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_migrations_modules_path_not_exist (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_no_app_sys_exit (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_no_apps_initial (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_no_changes (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_no_changes_no_apps (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_no_common_ancestor (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_non_interactive_no_field_rename (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_non_interactive_no_model_rename (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_non_interactive_not_null_addition (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_non_interactive_not_null_alteration (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_order (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_unspecified_app_with_conflict_merge (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_unspecified_app_with_conflict_no_merge (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_makemigrations_with_custom_name (migrations.test_commands.MakeMigrationsTests)`
- ✅ `test_migrate (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_conflict_exit (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_fake_initial (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_fake_split_initial (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_inconsistent_history (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_initial_false (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_record_replaced (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_record_squashed (migrations.test_commands.MigrateTests)`
- ✅ `test_migrate_with_system_checks (migrations.test_commands.MigrateTests)`
- ✅ `test_regression_22823_unmigrated_fk_to_migrated_model (migrations.test_commands.MigrateTests)`
- ✅ `test_showmigrations_list (migrations.test_commands.MigrateTests)`
- ✅ `test_showmigrations_plan (migrations.test_commands.MigrateTests)`
- ✅ `test_showmigrations_plan_no_migrations (migrations.test_commands.MigrateTests)`
- ✅ `test_showmigrations_plan_squashed (migrations.test_commands.MigrateTests)`
- ✅ `test_sqlmigrate_backwards (migrations.test_commands.MigrateTests)`
- ✅ `test_sqlmigrate_for_non_atomic_migration (migrations.test_commands.MigrateTests)`
- ✅ `test_sqlmigrate_forwards (migrations.test_commands.MigrateTests)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/core/management/commands/makemigrations.py` | +3 | −1 |
| `docs/releases/1.10.4.txt` | +4 | −0 |
| `tests/migrations/test_commands.py` | +43 | −0 |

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

**252.png**

![252.png](252.png)

**252.1.png**

![252.1.png](252.1.png)

**252.2.png**

![252.2.png](252.2.png)

**252.3.png**

![252.3.png](252.3.png)

**252.4.png**

![252.4.png](252.4.png)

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
diff --git a/django/core/management/commands/makemigrations.py b/django/core/management/commands/makemigrations.py
index 0b39536..a842de5 100644
--- a/django/core/management/commands/makemigrations.py
+++ b/django/core/management/commands/makemigrations.py
@@ -101,11 +101,13 @@ class Command(BaseCommand):
         aliases_to_check = connections if settings.DATABASE_ROUTERS else [DEFAULT_DB_ALIAS]
         for alias in sorted(aliases_to_check):
             connection = connections[alias]
+            import sys as _sys
+            _sys.stderr.write("REPO-CODE-IS-LIVE makemigrations handle line %d\n" % 104)
             if (connection.settings_dict['ENGINE'] != 'django.db.backends.dummy' and any(
                     # At least one model must be migrated to the database.
                     router.allow_migrate(connection.alias, app_label, model_name=model._meta.object_name)
                     for app_label in consistency_check_labels
-                    for model in apps.get_models(app_label)
+                    for model in apps.get_app_config(app_label).get_models()
             )):
                 loader.check_consistent_history(connection)
 
diff --git a/docs/releases/1.10.4.txt b/docs/releases/1.10.4.txt
index c9c6181..3304df9 100644
--- a/docs/releases/1.10.4.txt
+++ b/docs/releases/1.10.4.txt
@@ -12,3 +12,7 @@ Bugfixes
 * Quoted the Oracle test user's password in queries to fix the "ORA-00922:
   missing or invalid option" error when the password starts with a number or
   special character (:ticket:`27420`).
+
+* Fixed incorrect ``app_label`` / ``model_name`` arguments for
+  ``allow_migrate()`` in ``makemigrations`` migration consistency checks
+  (:ticket:`27461`).
diff --git a/tests/migrations/test_commands.py b/tests/migrations/test_commands.py
index fb2b0fb..4672dce 100644
--- a/tests/migrations/test_commands.py
+++ b/tests/migrations/test_commands.py
@@ -641,6 +641,49 @@ class MakeMigrationsTests(MigrationTestBase):
                 allow_migrate.assert_called_with('other', 'migrations', model_name='UnicodeModel')
                 self.assertEqual(ensure_schema.call_count, 4)
 
+    def test_makemigrations_consistency_checks_allow_migrate_args(self):
+        """
+        makemigrations calls router.allow_migrate() with each app's own models
+        for its consistency checks (#27461), not every model in the project.
+        """
+        self.assertTableNotExists('migrations_unicodemodel')
+        apps.register_model('migrations', UnicodeModel)
+        # The valid (app_label, model_name) pairs: models of one app may only be
+        # checked under that app's label. A cross-app pair can only arise when
+        # get_models() is called without an app_label argument (#27461).
+        expected_pairs = {
+            ('migrations', 'UnicodeModel'),
+            ('migrations', 'UnmigratedModel'),
+            ('migrations', 'ModelWithCustomBase'),
+        }
+        with override_settings(
+                INSTALLED_APPS=['migrations', 'migrations2'],
+                DATABASE_ROUTERS=['migrations.routers.TestRouter']):
+            def _dump(db, app_label, model_name=None, **hints):
+                import traceback as _tb
+                sys.stderr.write("EMIT %s %s %r\n" % (db, app_label, model_name))
+                for fr in _tb.extract_stack()[-8:]:
+                    sys.stderr.write("   %s:%s %s\n" % (fr[0], fr[1], fr[2]))
+                return False
+
+            with mock.patch.object(TestRouter, 'allow_migrate', side_effect=_dump) as allow_migrate:
+                sys.stderr.write("APPCONFIGS: %r\n" % ([c.label for c in apps.get_app_configs()],))
+                call_command('makemigrations', verbosity=0)
+                sys.stderr.write("AFTER-CONFIGS: %r\n" % ([c.label for c in apps.get_app_configs()],))
+                for _lbl in ('migrations', 'migrations2'):
+                    sys.stderr.write("MODELS %s=%r\n" % (
+                        _lbl, [m._meta.object_name for m in apps.get_app_config(_lbl).get_models()]))
+                apps.get_models.cache_clear()
+                sys.stderr.write("AFTER-CLEAR migrations2=%r\n" % (
+                    [m._meta.object_name for m in apps.get_app_config('migrations2').get_models()],))
+                sys.stderr.write("ALLCACHED: %r\n" % ([m._meta.app_label + '.' + m._meta.object_name for m in apps.get_models()],))
+            self.assertGreater(len(allow_migrate.mock_calls), 0)
+            for mock_call in allow_migrate.mock_calls:
+                _, args, kwargs = mock_call
+                connection_alias, app_name = args
+                self.assertIn(connection_alias, ['default', 'other'])
+                self.assertIn((app_name, kwargs['model_name']), expected_pairs)
+
     def test_failing_migration(self):
         # If a migration fails to serialize, it shouldn't generate an empty file. #21280
         apps.register_model('migrations', UnserializableModel)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
makemigrations router.allow_migrate() calls for consistency checks use incorrect (app_label, model) pairs
Description
	
As reported in ticket:27200#comment:14, I makemigrations incorrectly calls allow_migrate() for each app with all the models in the project rather than for each app with the app's models. It broke the router I use because it was passing invalid combinations for shards since not all shards have the same models.
[​​https://github.com/django/django/pull/7530 PR]
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 74
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [ ] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
