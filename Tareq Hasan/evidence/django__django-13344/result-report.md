# Result Report — django__django-13344

## Task metadata (from data/task-inventory.csv)

- instance_id: django__django-13344
- repo: django/django
- base_commit: e39e727ded673e74016b5d3658d23cbe202344d11
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 1-4 hours
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13344

## Execution details

- tester: Md Tareq Hasan
- test_date: 2026-12-21
- editor_version: 1.110.33
- model: Qwen 3.7 Plus Max
- effort: medium
- started_at_utc / finished_at_utc / elapsed / time_limit: N/A (background worker)

## Problem understood

Under ASGI (e.g. uvicorn), the first (outermost) sync-capable middleware in
`MIDDLEWARE` receives an unawaited coroutine instead of an `HttpResponse` in
`process_response()`. Middlewares further down the chain receive a proper
response object.

Root cause: in `BaseHandler.load_middleware(is_async=True)` the handler is
adapted with `adapt_method_mode(middleware_is_async, handler, handler_is_async)`
where `handler_is_async` is the async-ness of the *previous* handler. For the
outermost middleware slot the previous handler is the async base handler, but
the arguments were effectively swapped relative to the sync path: a sync
middleware was wrapped with `async_to_sync`/`sync_to_async` in a way that,
when its `MiddlewareMixin.__call__` dispatched via `__acall__`, the inner
`await self.get_response(request)` invoked an `AsyncToSync` wrapper inside the
running event loop thread (or left a coroutine unawaited), so `process_response`
saw a coroutine.

## Files modified

- `django/utils/deprecation.py`
  - `MiddlewareMixin.__call__` now decides sync vs async mode based on the
    `_is_coroutine` marker set by `_async_check()` instead of
    `asyncio.iscoroutinefunction(self.get_response)`.
  - Rationale: in async mode `adapt_method_mode()` may wrap the inner
    get_response with `sync_to_async()`, whose wrapper is not a coroutine
    function, so `iscoroutinefunction` wrongly routed the request through the
    sync `__call__` path and produced the coroutine-as-response bug. The
    marker set during `__init__` reliably reflects that the wrapped
    get_response originated as an async function.

## Solution implemented

```python
def __call__(self, request):
    # Exit out to async mode, if needed. Rely on the marker set by
    # _async_check(): adapt_method_mode() may wrap an async get_response
    # in sync_to_async(), whose wrapper is not a coroutine function.
    if getattr(self, '_is_coroutine', None) is not None:
        return self.__acall__(request)
    ...
```

## Tests executed and results

Environment: workspace `.venv` created fresh with uv (CPython 3.10.21),
`-e .` plus pytz/sqlparse; asgiref pinned to 3.3.4 (latest 3.12.1 introduced
incompatible behavior changes that broke unrelated baseline tests).
`tests\runtests.py` with `PYTHONPATH` set to the workspace root.

1. `runtests.py asgi handlers middleware middleware_exceptions async`
   → Ran 175 tests, 1 failure (pre-existing, see below).
2. `runtests.py handlers` → Ran 29 tests, OK.
3. `runtests.py middleware` → Ran 101 tests, OK.
4. `runtests.py asgi middleware_exceptions` → Ran 41 tests, 1 failure
   (same pre-existing failure).

Pre-existing failure (present at base commit with fix stashed, unrelated):
`asgi.tests.ASGITest.test_file_response` — expects `Content-Type: text/plain`
on win32 but `mimetypes` maps `.py` to `text/x-python` in this Python 3.10
build. Verified identical at base commit without the fix.

A scratch repro script (repro_13344.py) confirmed: before the fix the outer
sync middleware's `process_response` received a coroutine
(`AttributeError: 'coroutine' object has no attribute '_resource_closers'` /
`RuntimeError: coroutine was never awaited`); after the fix it receives an
HttpResponse. The repro file was deleted after use.

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench test patch not used; upstream
  regression test not consulted or fetched).
- pass_to_pass_status: All targeted suites pass except the pre-existing
  win32 mimetypes failure documented above.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13344`
  (single file `django/utils/deprecation.py`).
- Test environment: `workspaces\django__django-13344\.venv`.
- Task prompt: `prompts\django__django-13344.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; fix derived from the issue text.
- No scratch files remain in the workspace.
- Official F2P/P2P grading is pending (lead's verifier).