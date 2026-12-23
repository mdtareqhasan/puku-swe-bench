<h1 align="center">Task 238 · <code>django__django-16642</code></h1>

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
| **Repository** | `django/django` @ `fbe850106b` |
| **Project version** | 5.0 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T03:09:07Z
FINISH   2026-12-23T03:18:34Z
ELAPSED  9m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **21/21** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `If compressed responses are served with the uncompressed Content-Type`

</details>

<details><summary><b>Regression tests</b> — 21 passed, 0 failed</summary>

- ✅ `Headers are set correctly with a buffer when an absolute filename is`
- ✅ `test_content_disposition_buffer (responses.test_fileresponse.FileResponseTests.test_content_disposition_buffer)`
- ✅ `test_content_disposition_buffer_attachment (responses.test_fileresponse.FileResponseTests.test_content_disposition_buffer_attachment)`
- ✅ `test_content_disposition_buffer_explicit_filename (responses.test_fileresponse.FileResponseTests.test_content_disposition_buffer_explicit_filename)`
- ✅ `test_content_disposition_escaping (responses.test_fileresponse.FileResponseTests.test_content_disposition_escaping)`
- ✅ `test_content_disposition_file (responses.test_fileresponse.FileResponseTests.test_content_disposition_file)`
- ✅ `test_content_length_buffer (responses.test_fileresponse.FileResponseTests.test_content_length_buffer)`
- ✅ `test_content_length_file (responses.test_fileresponse.FileResponseTests.test_content_length_file)`
- ✅ `test_content_length_nonzero_starting_position_buffer (responses.test_fileresponse.FileResponseTests.test_content_length_nonzero_starting_position_buffer)`
- ✅ `test_content_length_nonzero_starting_position_file (responses.test_fileresponse.FileResponseTests.test_content_length_nonzero_starting_position_file)`
- ✅ `test_content_length_nonzero_starting_position_file_seekable_no_tell (responses.test_fileresponse.FileResponseTests.test_content_length_nonzero_starting_position_file_seekable_no_tell)`
- ✅ `test_content_type_buffer (responses.test_fileresponse.FileResponseTests.test_content_type_buffer)`
- ✅ `test_content_type_buffer_explicit (responses.test_fileresponse.FileResponseTests.test_content_type_buffer_explicit)`
- ✅ `test_content_type_buffer_explicit_default (responses.test_fileresponse.FileResponseTests.test_content_type_buffer_explicit_default)`
- ✅ `test_content_type_buffer_named (responses.test_fileresponse.FileResponseTests.test_content_type_buffer_named)`
- ✅ `test_content_type_file (responses.test_fileresponse.FileResponseTests.test_content_type_file)`
- ✅ `test_file_from_named_pipe_response (responses.test_fileresponse.FileResponseTests.test_file_from_named_pipe_response)`
- ✅ `test_repr (responses.test_fileresponse.FileResponseTests.test_repr)`
- ✅ `test_response_buffer (responses.test_fileresponse.FileResponseTests.test_response_buffer)`
- ✅ `test_response_nonzero_starting_position (responses.test_fileresponse.FileResponseTests.test_response_nonzero_starting_position)`
- ✅ `test_unicode_attachment (responses.test_fileresponse.FileResponseTests.test_unicode_attachment)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/http/response.py` | +35 | −1 |
| `docs/releases/5.0.txt` | +6 | −1 |
| `tests/responses/test_fileresponse.py` | +17 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

FileResponse() guessed the Content-Type from the filename with mimetypes.guess_type(). For names ending in a compression suffix such as test.html.br or test.html.Z, guess_type() returns the MIME type of the underlying uncompressed file (e.g. text/html) together with the encoding, so Django served compressed data labeled as text/html. The fix must stop reporting the underlying format for trailing compression extensions while preserving the detected encoding and existing behavior for normal files.

**Solution**

django/http/response.py: added a module-level COMPRESSION_EXTENSIONS map (.br/.bz2/.gz/.xz/.z/.zst -> mimetypes encoding name) and a small guess_type() helper that checks the last extension itself; when it is a compression suffix it returns (None, encoding) instead of delegating to mimetypes.guess_type(), which otherwise reports the underlying file's MIME type. FileResponse.__init__ now calls this helper instead of mimetypes.guess_type(), so such responses get application/octet-stream (or an encoding-derived type such as application/gzip). tests/responses/test_fileresponse.py: added one regression test asserting .br/.Z buffered filenames are served as application/octet-stream. docs/releases/5.0.txt: documented the behavior change under Requests and Responses.

**Tests it ran (inside the official container)**

Baseline before editing: python3 /home/punisher/swe/pb/qwen_workflow.py test 238 "responses.test_fileresponse" -> 22 tests OK. After the fix: same suite plus view_tests.tests.test_static (StaticTests+StaticHelperTest), middleware.tests.GZipMiddlewareTest, asgi.tests.ASGITest and mail.tests.MailTests -> all pass (the new test_content_type_compressed_suffix passes); a wider run including the whole MailTests class shows only mail.tests.MailTests.test_dont_base64_encode failing, which fails identically on unmodified code paths (surrogate UTF-8 encode error in SafeMIMEText.set_payload) and is unrelated to this change.

**Notes**

No git history/branches/upstream repo consulted; lookup_upstream_fix=no. Pre-existing unrelated failure: mail.tests.MailTests.test_dont_base64_encode raises UnicodeEncodeError('utf-8' codec can't encode surrogates) from django/core/mail/message.py set_payload(); it does not involve FileResponse or the changed code path. Only source, one added regression test, and a release-notes line were touched; no existing tests were edited and nothing was committed.


## Screenshots

**238.png**

![238.png](238.png)

**238.1.png**

![238.1.png](238.1.png)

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
diff --git a/django/http/response.py b/django/http/response.py
index f62dec8..0f8add4 100644
--- a/django/http/response.py
+++ b/django/http/response.py
@@ -3,6 +3,7 @@ import io
 import json
 import mimetypes
 import os
+import posixpath
 import re
 import sys
 import time
@@ -28,6 +29,39 @@ _charset_from_content_type_re = _lazy_re_compile(
     r";\s*charset=(?P<charset>[^\s;]+)", re.I
 )
 
+# Lowercased file extensions that indicate a compressed file, mapped to the
+# compression encoding reported by mimetypes. Used to detect a trailing
+# compression suffix without relying on Python version specific behavior.
+COMPRESSION_EXTENSIONS = {
+    ".br": "br",
+    ".bz2": "bzip2",
+    ".gz": "gzip",
+    ".xz": "xz",
+    ".z": "compress",
+    ".zst": "zstd",
+}
+
+
+def guess_type(filename):
+    """Guess the MIME type and encoding of a filename.
+
+    mimetypes.guess_type() may report the MIME type of the underlying file
+    when the name carries a trailing compression suffix, e.g. it returns
+    ``("text/html", "br")`` for ``"test.html.br"``. That is misleading because
+    the response body is compressed data, not the underlying format.
+
+    This wrapper detects a trailing compression extension itself, keeps the
+    corresponding ``encoding``, and leaves the MIME type unset so callers fall
+    back to ``application/octet-stream`` (or a type derived from the encoding)
+    rather than serving the underlying format.
+    """
+    _, ext = posixpath.splitext(filename)
+    if ext.lower() in COMPRESSION_EXTENSIONS:
+        # The name ends with a compression suffix; don't report the MIME type
+        # of the underlying uncompressed file.
+        return None, COMPRESSION_EXTENSIONS[ext.lower()]
+    return mimetypes.guess_type(filename)
+
 
 class ResponseHeaders(CaseInsensitiveMapping):
     def __init__(self, data):
@@ -605,7 +639,7 @@ class FileResponse(StreamingHttpResponse):
         filename = os.path.basename(self.filename or filename)
         if self._no_explicit_content_type:
             if filename:
-                content_type, encoding = mimetypes.guess_type(filename)
+                content_type, encoding = guess_type(filename)
                 # Encoding isn't set to prevent browsers from automatically
                 # uncompressing files.
                 content_type = {
diff --git a/docs/releases/5.0.txt b/docs/releases/5.0.txt
index 53ceb5a..d3e6e90 100644
--- a/docs/releases/5.0.txt
+++ b/docs/releases/5.0.txt
@@ -206,7 +206,12 @@ Models
 Requests and Responses
 ~~~~~~~~~~~~~~~~~~~~~~
 
-* ...
+* :class:`~django.http.FileResponse` no longer guesses the MIME type of the
+  underlying uncompressed file when its name has a trailing compression
+  extension such as ``.br``, ``.gz``, or ``.Z``. Such responses are served as
+  ``application/octet-stream`` (or a type derived from the detected encoding,
+  e.g. ``application/gzip``) instead of e.g. ``text/html`` for
+  ``test.html.br``.
 
 Security
 ~~~~~~~~
diff --git a/tests/responses/test_fileresponse.py b/tests/responses/test_fileresponse.py
index 952fe4d..85f8a5d 100644
--- a/tests/responses/test_fileresponse.py
+++ b/tests/responses/test_fileresponse.py
@@ -245,6 +245,23 @@ class FileResponseTests(SimpleTestCase):
             self.assertEqual(response_content, [b"binary content"])
             self.assertFalse(response.has_header("Content-Length"))
 
+    def test_content_type_compressed_suffix(self):
+        """
+        Files whose name only carries a compression suffix (e.g. .br or .Z)
+        aren't served with the MIME type of the underlying file.
+        """
+        test_tuples = (
+            ("test.html.br", "application/octet-stream"),
+            ("test.html.Z", "application/octet-stream"),
+            ("test.bin.br", "application/octet-stream"),
+        )
+        for filename, content_type in test_tuples:
+            with self.subTest(filename=filename):
+                buffer = io.BytesIO(b"binary content")
+                buffer.name = filename
+                response = FileResponse(buffer)
+                self.assertEqual(response.headers["Content-Type"], content_type)
+
     def test_compressed_response(self):
         """
         If compressed responses are served with the uncompressed Content-Type
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Improper guessing of Mime Type for "br" and "Z" file types
Description
	
Below FileResponse will set the content type as text/html, even if the last file extension is "Z' or "br".
FileResponse(open('test.html.Z', 'rb'))
FileResponse(open('test.html.br', 'rb'))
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
