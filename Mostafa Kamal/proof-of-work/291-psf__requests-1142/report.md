<h1 align="center">Task 291 · <code>psf__requests-1142</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 5/5 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `psf/requests` @ `22623bd8c2` |
| **Project version** | 1.1 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T13:41:07Z
FINISH   2026-12-28T13:42:22Z
ELAPSED  1m 14s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **5/5** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_requests.py::RequestsTestCase::test_no_content_length`

</details>

<details><summary><b>Regression tests</b> — 5 passed, 0 failed</summary>

- ✅ `test_requests.py::RequestsTestCase::test_basic_building`
- ✅ `test_requests.py::RequestsTestCase::test_entry_points`
- ✅ `test_requests.py::RequestsTestCase::test_invalid_url`
- ✅ `test_requests.py::RequestsTestCase::test_params_are_added_before_fragment`
- ✅ `test_requests.py::RequestsTestCase::test_path_is_not_double_encoded`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `requests/models.py` | +6 | −2 |
| `test_requests.py` | +8 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

PreparedRequest.prepare_body() unconditionally called prepare_content_length(body), and prepare_content_length always set the Content-Length header (defaulting to '0') even when body was None. As a result every body-less request, including GET/HEAD, was sent with a Content-Length header, which some servers (e.g. amazon.com returning 503) reject. The same unconditional recompute happened in prepare_auth().

**Solution**

requests/models.py: in prepare_body(), only call prepare_content_length(body) when body is not None, so body-less requests get no Content-Length header (streamed bodies and file/data bodies keep their existing behaviour); in prepare_auth(), only recompute Content-Length when self.body is not None. test_requests.py: added one new regression test test_no_content_length_header_for_bodyless_requests asserting a prepared GET has no Content-Length while a prepared POST with data still does.

**Tests it ran (inside the official container)**

Command: python3 "/home/punisher/swe/pb/qwen_workflow.py" test 291 "test_requests.py". Baseline: 21 failed, 5 passed (all failures are pre-existing environment failures: TypeError: __init__() got an unexpected keyword argument 'strict' in requests/packages/urllib3/connectionpool.py:196, plus network-dependent httpbin tests). After fix: 21 failed, 6 passed - identical failure set, and the new regression test test_no_content_length_header_for_bodyless_requests passes along with the other previously passing offline tests.

**Notes**

Pre-existing failures unrelated to this change (vendored urllib3 incompatible with the container's Python 3.9 http.client, and network tests). No commit made; no upstream sources consulted.


## Screenshots

**291.png**

![291.png](291.png)

**291.1.png**

![291.1.png](291.1.png)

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
diff --git a/requests/models.py b/requests/models.py
index 9926045..0633034 100644
--- a/requests/models.py
+++ b/requests/models.py
@@ -377,7 +377,10 @@ class PreparedRequest(RequestEncodingMixin, RequestHooksMixin):
                     else:
                         content_type = 'application/x-www-form-urlencoded'
 
-            self.prepare_content_length(body)
+            # Only set Content-Length when there actually is a body, so that
+            # body-less requests (e.g. GET) don't gain a bogus header.
+            if body is not None:
+                self.prepare_content_length(body)
 
             # Add content-type if it wasn't explicitly provided.
             if (content_type) and (not 'content-type' in self.headers):
@@ -408,7 +411,8 @@ class PreparedRequest(RequestEncodingMixin, RequestHooksMixin):
             self.__dict__.update(r.__dict__)
 
             # Recompute Content-Length
-            self.prepare_content_length(self.body)
+            if self.body is not None:
+                self.prepare_content_length(self.body)
 
     def prepare_cookies(self, cookies):
         """Prepares the given HTTP cookie data."""
diff --git a/test_requests.py b/test_requests.py
index c974e98..79092b9 100644
--- a/test_requests.py
+++ b/test_requests.py
@@ -62,6 +62,14 @@ class RequestsTestCase(unittest.TestCase):
         request = requests.Request('GET', "http://0.0.0.0/get/test case").prepare()
 
         self.assertEqual(request.path_url, "/get/test%20case")
+    def test_no_content_length_header_for_bodyless_requests(self):
+        request = requests.Request('GET', 'http://example.com/').prepare()
+        self.assertNotIn('Content-Length', request.headers)
+
+        request = requests.Request('POST', 'http://example.com/',
+                                   data={'a': 'b'}).prepare()
+        self.assertIn('Content-Length', request.headers)
+
 
     def test_params_are_added_before_fragment(self):
         request = requests.Request('GET',
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
requests.get is ALWAYS sending content length
Hi,

It seems like that request.get always adds 'content-length' header to the request.
I think that the right behavior is not to add this header automatically in GET requests or add the possibility to not send it.

For example http://amazon.com returns 503 for every get request that contains 'content-length' header.

Thanks,

Oren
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
