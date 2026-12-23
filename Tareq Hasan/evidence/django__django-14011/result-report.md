# Result Report — django__django-14011

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14011
- repo: django/django
- base_commit: e4430f22c8e3d29ce5d9d0263fba57121938d06d
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: 1-4 hours
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14011

## Execution details

- tester: Md Tareq Hasan (benchmark assignment)
- editor_version: 1.110.33
- model: Qwen 4 (as recorded by tester; matches the assignment convention used
  in data\results.csv)
- effort: N/A
- time_limit: N/A
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)

## Original host attempt (2026-12-22, BEFORE correction) — INVALID VERIFICATION

- Original attempt times: not precisely recorded; do not backdate.
- Fix attempted: `block_on_close = True` on `ThreadedWSGIServer`, relying on
  `socketserver.ThreadingMixIn` to join handler threads in `server_close()`.
- Verification: host `.venv310` (CPython 3.10.21) only. `servers` suite passed
  4/4 runs on the host.
- Independent verification result: **FAILED** in the official Docker container
  (Python 3.8.20). `test_server_waits_for_request_threads` failed with
  `AssertionError: close_thread.is_alive()`.
- Root cause: on Python 3.8, `ThreadingMixIn._Threads.append()` ignores daemon
  threads; with `daemon_threads = True`, `block_on_close = True` tracked
  nothing, so `server_close()` returned immediately without joining handler
  threads. The host-only 3.10 run masked this. Host venv verification does not
  count; `.venv310` was deleted during the correction.

## Correction session (container verification)

- Correction start (UTC, `date -u`): 2026-12-22T20:21:07Z
- Correction finish (UTC, `date -u`): 2026-12-22T21:12:42Z
- Correction elapsed: 0h 51m 35s
- Container: `qwen-django__django-14011`
  (image `swebench/sweb.eval.x86_64.django_1776_django-14011:latest`,
  Python 3.8.20, conda env `testbed`).
- All test runs in this correction were executed inside the container only:
  `conda run -n testbed python tests/runtests.py servers ...`

## Problem understood

`LiveServerTestCase`'s `ThreadedWSGIServer` did not wait for its request
handler threads on shutdown. With `daemon_threads = True` and (on Python 3.8)
`ThreadingMixIn._Threads` ignoring daemon threads, `server_close()` returned
while handlers could still run, so their database connections were not closed
before `destroy_test_db()` — intermittent `OperationalError: database "test_
myapp" is being accessed by other users` (regression of #22414, root cause
#32411).

## Files modified

- `django/core/servers/basehttp.py` — `ThreadedWSGIServer` now tracks request
  handler threads explicitly:
  - `__init__`: `_request_threads` set + lock.
  - `process_request()`: creates and registers the handler thread under the
    lock **before** `thread.start()` (no in-flight handler can be missed by a
    concurrent `server_close()`), daemon flag from `self.daemon_threads`.
  - `process_request_thread()`: delegates to
    `socketserver.ThreadingMixIn.process_request_thread()` and discards the
    thread from the set in a `finally` once the request is fully served.
  - `server_close()`: joins all registered in-flight handler threads
    (skipping the current thread).
  - Edge cases: zero requests → empty set, no error; many sequential requests
    → finished handlers self-unregister, set stays bounded; second
    `server_close()` → set already empty / joins on dead threads return
    immediately, safe no-op.
- `tests/servers/tests.py` — regression test
  `LiveServerThreadedTests.test_server_waits_for_request_threads`, de-raced:
  - the handler thread signals (`handler_tracked`) before blocking, and the
    test waits on that Event (not on `is_alive()` right after `Thread.start()`);
  - `server_close()` is wrapped to signal entry (`close_entered`) before
    joining, so the `close_thread.is_alive()` assertion happens while the
    handler is provably still blocked;
  - asserts the tracking set contains exactly the one handler;
  - asserts a second `server_close()` is safe;
  - afterwards restarts a replacement `LiveServerThread` on a fresh port so
    the rest of the test class still passes.

## Solution implemented

Explicit thread tracking + join in `server_close()` (replaces the failed
`block_on_close`-only approach). `block_on_close` is NOT used; `daemon_threads
= True` is kept because `server_close()` now deterministically joins the
tracked handler threads itself, so no hang risk remains for
`LiveServerTestCase` usage (the join only waits for request handlers that are
already running; nothing new is spawned by the join).

## Tests executed and results (container, Python 3.8.20)

Command: `docker exec qwen-django__django-14011 bash -lc "cd /testbed &&
conda run -n testbed python tests/runtests.py servers -v 2"` (plus
`--parallel 1` variant).

1. Default parallel run: **Ran 26 tests — OK (skipped=1)** (1 known skip:
   sqlite in-memory `test_closes_connections`).
2. Serial run (`--parallel 1`): **Ran 26 tests — OK (skipped=1)**.
3. Repeat default parallel run: **Ran 26 tests — OK (skipped=1)**.
4. Repeat serial run: **Ran 26 tests — OK (skipped=1)**.
   (All four runs in the container; no host venv used.)

Reproducibility note: the container and image were deleted after these runs
per disk discipline, so the 26-OK x4 results cannot be rerun now. The four
outputs were observed live during the correction session (transcripts in the
chat session); the tester may rerun the suite in a fresh container of the same
image if an independent rerun is required.

Screenshot: pending — tester to capture the final screen as
`evidence\django__django-14011\result.png`.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: not officially graded (no GitHub/Docker F2P run; per
  task rules resolved is left for lead grading).
- pass_to_pass_status: full in-repo `servers` suite passes in the container
  (26/26 incl. 1 documented skip) in both parallel and serial modes.
- resolved: left for lead/independent grading.

## Final status

- status: Finished (container-verified)
- error_message: N/A

## Evidence locations

- Source-only patch: `evidence\django__django-14011\basehttp.patch`
  (`git diff -- django/core/servers/basehttp.py`).
- Full changes archive: `evidence\django__django-14011\changes.zip`
  (workspace tree minus `.git`/`.venv*`/`__pycache__`; validated with
  `zipfile.testzip()` → OK; zero leaked `.git`/`.venv*`/`__pycache__`
  entries; key files hash-match the workspace; exact entry count and byte size
  are recorded in `data\results.csv`).
- Task prompt: `prompts\django__django-14011.txt`.
- Container test transcripts retained in the chat session.

## Notes / limitations

- No gold patch, upstream fix, or official F2P/P2P list consulted.
- SQLite backend in container; the PostgreSQL/MySQL "database is being
  accessed by other users" scenario itself was not exercised (no DB servers),
  but the join-before-close mechanism is backend-agnostic.
- Host `.venv310` deleted per correction instructions; original host-based
  verification is recorded as invalid above.