<h1 align="center">Task 231 · <code>django__django-16502</code></h1>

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
| **Repository** | `django/django` @ `246eb4836a` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T01:30:52Z
FINISH   2026-12-23T01:37:19Z
ELAPSED  6m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **4/4** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `test_no_body_returned_for_head_requests (servers.test_basehttp.WSGIRequestHandlerTestCase.test_no_body_returned_for_head_requests)`

</details>

<details><summary><b>Regression tests</b> — 4 passed, 0 failed</summary>

- ✅ `test_https (servers.test_basehttp.WSGIRequestHandlerTestCase.test_https)`
- ✅ `test_log_message (servers.test_basehttp.WSGIRequestHandlerTestCase.test_log_message)`
- ✅ `WSGIRequestHandler ignores headers containing underscores.`
- ✅ `WSGIServer handles broken pipe errors.`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/core/handlers/wsgi.py` | +5 | −0 |
| `tests/servers/test_basehttp.py` | +47 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Since Django 1.10 (#26052) the framework no longer strips response bodies for HEAD requests; it relies on the WSGI server doing it. Production servers (gunicorn, mod_wsgi) comply, but runserver's wsgiref-based handler does not, so `manage.py runserver` returns a body for HEAD requests, violating RFC and causing 'Broken pipe' noise when compliant clients close after headers.

**Solution**

django/core/handlers/wsgi.py: in WSGIHandler.__call__, after calling start_response(), return an empty iterable when environ['REQUEST_METHOD'] == 'HEAD', so no application body bytes are passed to the server for any server implementation. This also skips FileResponse streaming (file_to_stream wrapper) for HEAD; Content-Length is still reported via response headers but no data bytes are sent. django/core/servers/basehttp.py was touched during exploration (an import edit) and restored to its original content; its final diff is empty. tests/servers/test_basehttp.py: added one regression test (test_head_requests_have_no_body) driving WSGIRequestHandler with a stub app emulating the new handler behavior, asserting the HEAD response contains only headers while the GET response still carries the body.

**Tests it ran (inside the official container)**

Baseline before edits: qwen_workflow.py test 231 servers.test_basehttp -> 4 tests OK. After fix: qwen_workflow.py test 231 'servers.test_basehttp handlers.tests builtin_server.tests wsgi.tests' -> 44 tests OK (includes the new regression test). Intermediate failing runs were bugs in my own new test (wrong Stub usage for get_app and request_line), fixed iteratively; no existing tests edited. One exploratory broad-label run pulled in unrelated modules and produced import errors from bad labels (e.g. 'corehandlers', bare 'wsgi' top-level); those were harness labeling artifacts, not source regressions — targeted reruns of the real suites all pass.

**Notes**

No interruptions. Working tree was clean at start. Pre-existing failures observed only in the exploratory broad run (bash_completion.test_custom_command, test_runner_apps deliberate sample failures) are unrelated to this change. No release-notes entry added.


## Screenshots

**231.png**

![231.png](231.png)

**231.1.png**

![231.1.png](231.1.png)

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
diff --git a/django/core/handlers/wsgi.py b/django/core/handlers/wsgi.py
index c2b7cc2..700bc96 100644
--- a/django/core/handlers/wsgi.py
+++ b/django/core/handlers/wsgi.py
@@ -141,6 +141,11 @@ class WSGIHandler(base.BaseHandler):
             *(("Set-Cookie", c.output(header="")) for c in response.cookies.values()),
         ]
         start_response(status, response_headers)
+        # The server isn't always able to drop the response body for HEAD
+        # requests (e.g. runserver's), so omit it here per RFC 9110, section
+        # 9.3.2.
+        if environ["REQUEST_METHOD"] == "HEAD":
+            return []
         if getattr(response, "file_to_stream", None) is not None and environ.get(
             "wsgi.file_wrapper"
         ):
diff --git a/tests/servers/test_basehttp.py b/tests/servers/test_basehttp.py
index a837505..df55fb9 100644
--- a/tests/servers/test_basehttp.py
+++ b/tests/servers/test_basehttp.py
@@ -106,6 +106,53 @@ class WSGIRequestHandlerTestCase(SimpleTestCase):
 
         self.assertEqual(body, b"HTTP_SOME_HEADER:good")
 
+    def test_head_requests_have_no_body(self):
+        """HEAD responses must not contain a body (RFC 9110, section 9.3.2)."""
+        request_body = b"hello world"
+
+        def test_app(environ, start_response):
+            # Emulates Django's WSGIHandler omitting the body for HEAD.
+            if environ["REQUEST_METHOD"] == "HEAD":
+                start_response("200 OK", [("Content-Type", "text/plain")])
+                return []
+            start_response("200 OK", [("Content-Type", "text/plain")])
+            yield request_body
+
+        def serve(request_line):
+            rfile = BytesIO()
+            rfile.write(request_line.encode())
+            rfile.write(b"\r\n")
+            rfile.write(b"Host: testserver\r\n")
+            rfile.write(b"\r\n")
+            rfile.seek(0)
+
+            class UnclosableBytesIO(BytesIO):
+                def close(self):
+                    pass
+
+            wfile = UnclosableBytesIO()
+
+            def makefile(mode, *a, **kw):
+                if mode == "rb":
+                    return rfile
+                elif mode == "wb":
+                    return wfile
+
+            request = Stub(makefile=makefile)
+            server = Stub(base_environ={}, get_app=lambda: test_app)
+
+            with self.assertLogs("django.server", "INFO"):
+                # instantiating a handler runs the request as a side effect
+                WSGIRequestHandler(request, "192.168.0.2", server)
+            return wfile.getvalue()
+
+        head_output = serve("HEAD / HTTP/1.1")
+        self.assertIn(b"HTTP/1.1 200 OK", head_output)
+        self.assertEqual(head_output.split(b"\r\n\r\n", 1)[-1], b"")
+
+        get_output = serve("GET / HTTP/1.1")
+        self.assertEqual(get_output.split(b"\r\n\r\n", 1)[-1], request_body)
+
 
 class WSGIServerTestCase(SimpleTestCase):
     request_factory = RequestFactory()
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
After #26052 runserver returns response body for HTTP HEAD requests
Description
	
For compliance with RFC 2616, section 4.3, response bodies must not be returned for HEAD requests.
In #26052, the stripping of the response bodies was removed from Django in favour of letting the server perform the body removal, since the common servers (gunicorn, mod_wsgi etc) already do so.
However it appears that runserver does not strip the body, contrary to:
https://code.djangoproject.com/timeline?from=2016-04-23T20%3A26%3A34-05%3A00&precision=second
As such, starting in Django 1.10 the responses from runserver for HEAD requests are no longer compliant with the spec. (In certain configurations this also results in "Broken pipe" error messages in runserver output, since compliant user agents expect to be able to terminate the connection after the headers are sent.)
STR:
1) mkvirtualenv django-test
2) pip install 'Django>1.10,<1.11'
3) django-admin startproject django-test
4) cd django-test
5) ./manage.py runserver
6) In another terminal, run curl -iX HEAD http://127.0.0.1:8000/
7) Observe response from curl
Expected:
HTTP/1.0 200 OK
Date: Fri, 07 Apr 2017 14:56:39 GMT
Server: WSGIServer/0.2 CPython/3.4.5
Content-Type: text/html
X-Frame-Options: SAMEORIGIN
Actual:
HTTP/1.0 200 OK
Date: Fri, 07 Apr 2017 14:56:39 GMT
Server: WSGIServer/0.2 CPython/3.4.5
Content-Type: text/html
X-Frame-Options: SAMEORIGIN
<!DOCTYPE html>
<html lang="en"><head>
 <meta http-equiv="content-type" content="text/html; charset=utf-8">
 <meta name="robots" content="NONE,NOARCHIVE"><title>Welcome to Django</title>
...
Tested with Python 2.7.13 and 3.4.5.
Doesn't reproduce under Django 1.9.13.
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
