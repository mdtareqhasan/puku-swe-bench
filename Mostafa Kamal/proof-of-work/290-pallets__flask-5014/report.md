<h1 align="center">Task 290 · <code>pallets__flask-5014</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 59/59 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `pallets/flask` @ `7ee9ceb71e` |
| **Project version** | 2.3 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T13:36:37Z
FINISH   2026-12-28T13:37:31Z
ELAPSED  0m 54s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **59/59** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `tests/test_blueprints.py::test_empty_name_not_allowed`

</details>

<details><summary><b>Regression tests</b> — 59 passed, 0 failed</summary>

- ✅ `tests/test_blueprints.py::test_blueprint_specific_error_handling`
- ✅ `tests/test_blueprints.py::test_blueprint_specific_user_error_handling`
- ✅ `tests/test_blueprints.py::test_blueprint_app_error_handling`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[-/-/]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/--/]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/-/-/]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo--/foo]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo/--/foo/]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[-/bar-/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo/-/bar-/foo/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo/-bar-/foo/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo-/bar-/foo/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo/-//bar-/foo/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_prefix_slash[/foo//-/bar-/foo/bar]`
- ✅ `tests/test_blueprints.py::test_blueprint_url_defaults`
- ✅ `tests/test_blueprints.py::test_blueprint_url_processors`
- ✅ `tests/test_blueprints.py::test_templates_and_static`
- ✅ `tests/test_blueprints.py::test_default_static_max_age`
- ✅ `tests/test_blueprints.py::test_templates_list`
- ✅ `tests/test_blueprints.py::test_dotted_name_not_allowed`
- ✅ `tests/test_blueprints.py::test_dotted_names_from_app`
- ✅ `tests/test_blueprints.py::test_empty_url_defaults`
- ✅ `tests/test_blueprints.py::test_route_decorator_custom_endpoint`
- ✅ `tests/test_blueprints.py::test_route_decorator_custom_endpoint_with_dots`
- ✅ `tests/test_blueprints.py::test_endpoint_decorator`
- ✅ `tests/test_blueprints.py::test_template_filter`
- ✅ `tests/test_blueprints.py::test_add_template_filter`
- ✅ `tests/test_blueprints.py::test_template_filter_with_name`
- ✅ `tests/test_blueprints.py::test_add_template_filter_with_name`
- ✅ `tests/test_blueprints.py::test_template_filter_with_template`
- ✅ `tests/test_blueprints.py::test_template_filter_after_route_with_template`
- ✅ `tests/test_blueprints.py::test_add_template_filter_with_template`
- ✅ `tests/test_blueprints.py::test_template_filter_with_name_and_template`
- ✅ `tests/test_blueprints.py::test_add_template_filter_with_name_and_template`
- ✅ `tests/test_blueprints.py::test_template_test`
- ✅ `tests/test_blueprints.py::test_add_template_test`
- ✅ `tests/test_blueprints.py::test_template_test_with_name`
- ✅ `tests/test_blueprints.py::test_add_template_test_with_name`
- ✅ `tests/test_blueprints.py::test_template_test_with_template`
- ✅ `tests/test_blueprints.py::test_template_test_after_route_with_template`
- ✅ `tests/test_blueprints.py::test_add_template_test_with_template`
- ✅ `tests/test_blueprints.py::test_template_test_with_name_and_template`
- ✅ `tests/test_blueprints.py::test_add_template_test_with_name_and_template`
- ✅ `tests/test_blueprints.py::test_context_processing`
- ✅ `tests/test_blueprints.py::test_template_global`
- ✅ `tests/test_blueprints.py::test_request_processing`
- ✅ `tests/test_blueprints.py::test_app_request_processing`
- ✅ `tests/test_blueprints.py::test_app_url_processors`
- ✅ `tests/test_blueprints.py::test_nested_blueprint`
- ✅ `tests/test_blueprints.py::test_nested_callback_order`
- ✅ `tests/test_blueprints.py::test_nesting_url_prefixes[/parent-/child-None-None]`
- ✅ `tests/test_blueprints.py::test_nesting_url_prefixes[/parent-None-None-/child]`
- ✅ `tests/test_blueprints.py::test_nesting_url_prefixes[None-None-/parent-/child]`
- ✅ `tests/test_blueprints.py::test_nesting_url_prefixes[/other-/something-/parent-/child]`
- ✅ `tests/test_blueprints.py::test_nesting_subdomains`
- ✅ `tests/test_blueprints.py::test_child_and_parent_subdomain`
- ✅ `tests/test_blueprints.py::test_unique_blueprint_names`
- ✅ `tests/test_blueprints.py::test_self_registration`
- ✅ `tests/test_blueprints.py::test_blueprint_renaming`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `src/flask/blueprints.py` | +3 | −0 |
| `tests/test_blueprints.py` | +5 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Blueprint.__init__ accepted an empty name, which later breaks endpoint naming and registration (issue #4944) instead of failing early. The constructor already validated names containing dots but had no check for an empty name.

**Solution**

src/flask/blueprints.py: added a guard in Blueprint.__init__ raising ValueError when name is empty, before the existing dot check. tests/test_blueprints.py: added regression test test_empty_name_not_allowed.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 290 "tests/test_blueprints.py" -> 59 passed. After fix: same command plus tests/test_basic.py -> tests/test_blueprints.py 60 passed including the new test; tests/test_basic.py had 3 pre-existing unrelated session cookie-domain failures.

**Notes**

Working tree was clean at start. The 3 test_basic.py failures are environment/Werkzeug cookie-domain related and unrelated to this change.


## Screenshots

**290.png**

![290.png](290.png)

**290.1.png**

![290.1.png](290.1.png)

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
diff --git a/src/flask/blueprints.py b/src/flask/blueprints.py
index eb50585..1aa8256 100644
--- a/src/flask/blueprints.py
+++ b/src/flask/blueprints.py
@@ -190,6 +190,9 @@ class Blueprint(Scaffold):
             root_path=root_path,
         )
 
+        if not name:
+            raise ValueError("'name' may not be empty.")
+
         if "." in name:
             raise ValueError("'name' may not contain a dot '.' character.")
 
diff --git a/tests/test_blueprints.py b/tests/test_blueprints.py
index d46b769..57ff8d7 100644
--- a/tests/test_blueprints.py
+++ b/tests/test_blueprints.py
@@ -256,6 +256,11 @@ def test_dotted_name_not_allowed(app, client):
         flask.Blueprint("app.ui", __name__)
 
 
+def test_empty_name_not_allowed():
+    with pytest.raises(ValueError):
+        flask.Blueprint("", __name__)
+
+
 def test_dotted_names_from_app(app, client):
     test = flask.Blueprint("test", __name__)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Require a non-empty name for Blueprints
Things do not work correctly if a Blueprint is given an empty name (e.g. #4944).
It would be helpful if a `ValueError` was raised when trying to do that.
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `opus-4.8`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
