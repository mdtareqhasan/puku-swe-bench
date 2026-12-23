<h1 align="center">Task 244 · <code>django__django-16877</code></h1>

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
| **Repository** | `django/django` @ `98f6ada0e2` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T04:47:45Z
FINISH   2026-12-23T04:49:51Z
ELAPSED  2m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/4** |
| Regression tests (PASS → PASS) | **0/0** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 4 failed</summary>

- ❌ `test_autoescape_off (template_tests.filter_tests.test_escapeseq.EscapeseqTests.test_autoescape_off)`
- ❌ `test_basic (template_tests.filter_tests.test_escapeseq.EscapeseqTests.test_basic)`
- ❌ `test_chain_join (template_tests.filter_tests.test_escapeseq.EscapeseqTests.test_chain_join)`
- ❌ `test_chain_join_autoescape_off (template_tests.filter_tests.test_escapeseq.EscapeseqTests.test_chain_join_autoescape_off)`

</details>

<details><summary><b>Regression tests</b> — 0 passed, 0 failed</summary>


</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/template/defaultfilters.py` | +9 | −0 |
| `docs/ref/templates/builtins.txt` | +18 | −0 |
| `tests/template_tests/filter_tests/test_escapeseq.py` | +23 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Django lacked a template filter to escape each element of a sequence, so constructs like {{ some_list|join:"," }} with autoescape off could not safely join items (the escape filter would first str() the whole sequence). The requested new escapeseq filter is the inverse of safeseq: apply django.utils.html.escape to every element of the input sequence.

**Solution**

django/template/defaultfilters.py: added an escapeseq filter registered with is_safe=False that returns [escape(obj) for obj in value], placed right after safeseq; escape was already imported. docs/ref/templates/builtins.txt: added an 'escapeseq' templatefilter section (alphabetically before escapejs) documenting usage such as {{ some_list|escapeseq|join:", " }} in autoescape-off contexts. tests/template_tests/filter_tests/test_escapeseq.py: new regression test mirroring test_safeseq.py, checking escaped output both under normal autoescaping and with {% autoescape off %}.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 244 'template_tests.filter_tests.test_safeseq' -> 2 tests OK (pre-fix sanity). After fix: python3 qwen_workflow.py test 244 'template_tests.filter_tests.test_escapeseq template_tests.filter_tests.test_safeseq template_tests.filter_tests' -> 452 tests, all OK (includes both new escapeseq tests and all existing filter tests).

**Notes**

Working tree was clean at start. No interruptions or pre-existing failures observed.


## Screenshots

**244.png**

![244.png](244.png)

**244.1.png**

![244.1.png](244.1.png)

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
diff --git a/django/template/defaultfilters.py b/django/template/defaultfilters.py
index 5289ef3..73a68a8 100644
--- a/django/template/defaultfilters.py
+++ b/django/template/defaultfilters.py
@@ -498,6 +498,15 @@ def safeseq(value):
     return [mark_safe(obj) for obj in value]
 
 
+@register.filter(is_safe=False)
+def escapeseq(value):
+    """
+    An "unsafe" filter for sequences. Apply escape() to each element in the
+    sequence, individually. Return a list with the results.
+    """
+    return [escape(obj) for obj in value]
+
+
 @register.filter(is_safe=True)
 @stringfilter
 def striptags(value):
diff --git a/docs/ref/templates/builtins.txt b/docs/ref/templates/builtins.txt
index 3aa20df..7a84a1b 100644
--- a/docs/ref/templates/builtins.txt
+++ b/docs/ref/templates/builtins.txt
@@ -1831,6 +1831,24 @@ For example, you can apply ``escape`` to fields when :ttag:`autoescape` is off:
         {{ title|escape }}
     {% endautoescape %}
 
+.. templatefilter:: escapeseq
+
+``escapeseq``
+-------------
+
+Applies the :tfilter:`escape` filter to each element of a sequence. Useful in
+conjunction with other filters that operate on sequences, such as
+:tfilter:`join`. For example:
+
+.. code-block:: html+django
+
+    {{ some_list|escapeseq|join:", " }}
+
+This makes sense in a context where autoescaping is off. You couldn't use the
+:tfilter:`escape` filter directly in this case, as it would first convert the
+variable into a string, rather than working with the individual elements of
+the sequence.
+
 .. templatefilter:: escapejs
 
 ``escapejs``
diff --git a/tests/template_tests/filter_tests/test_escapeseq.py b/tests/template_tests/filter_tests/test_escapeseq.py
new file mode 100644
index 0000000..e110870
--- /dev/null
+++ b/tests/template_tests/filter_tests/test_escapeseq.py
@@ -0,0 +1,23 @@
+from django.test import SimpleTestCase
+
+from ..utils import setup
+
+
+class EscapeseqTests(SimpleTestCase):
+    @setup({"escapeseq01": '{{ a|join:", " }} -- {{ a|escapeseq|join:", " }}'})
+    def test_escapeseq01(self):
+        output = self.engine.render_to_string("escapeseq01", {"a": ["&", "<"]})
+        self.assertEqual(output, "&amp;, &lt; -- &amp;, &lt;")
+
+    @setup(
+        {
+            "escapeseq02": (
+                '{% autoescape off %}{{ a|join:", " }} -- '
+                "{{ a|escapeseq|join:\", \" }}"
+                "{% endautoescape %}"
+            )
+        }
+    )
+    def test_escapeseq02(self):
+        output = self.engine.render_to_string("escapeseq02", {"a": ["&", "<"]})
+        self.assertEqual(output, "&, < -- &amp;, &lt;")
\ No newline at end of file
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
New template filter `escapeseq`
Description
	
Following #34574, and after some conversations within the security team, it seems appropriate to provide a new template filter escapeseq which would be to escape what safeseq is to safe. An example of usage would be:
{{ some_list|escapeseq|join:"," }}
where each item of some_list is escaped before applying the join operation. This usage makes sense in a context where autoescape is off.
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
