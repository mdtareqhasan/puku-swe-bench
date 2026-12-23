# Result Report — django__django-14787

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14787
- repo: django/django
- base_commit: 004b4620f6f4ad87261e149898940f2dcd5757ef
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14787

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T18:48:00Z
- finished_at_utc: 2026-12-23T18:58:30Z
- elapsed: 0h 10m 30s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

method_decorator() bound the instance method with bare functools.partial(), which has no __name__/__module__ attributes. Any decorator that applies @wraps(func) (e.g. a logging wrapper reading func.__name__) raised AttributeError: 'functools.partial' object has no attribute '__name__'. Regression of f434f5b8.

## Files modified

django/utils/decorators.py |  2 +-
 tests/decorators/tests.py  | 23 +++++++++++++++++++++++
 2 files changed, 24 insertions(+), 1 deletion(-)

## Solution implemented

In django/utils/decorators.py _multi_decorate, wrapped the partial in functools.wraps(method): bound_method = wraps(method)(partial(method.__get__(self, type(self)))). The wrapper function carries __name__, __module__ and other WRAPPER_ASSIGNMENTS from the original method so downstream @wraps-based decorators see real function attributes. Added test_wrapper_assignments to MethodDecoratorTests verifying __name__ == 'method' and non-empty __module__ are visible inside a @wraps-based decorator applied via method_decorator().

## Tests executed and results (official Docker container)

decorators suite Ran 21 OK; decorators.tests.MethodDecoratorTests Ran 11 OK (includes new test_wrapper_assignments). Verified inside official container qwen-django__django-14787.

Latest test-output excerpt:

```
(no test output recorded — run workflow test phase first)
```

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (lead grading only)
- pass_to_pass_status: N/A (lead grading only)
- resolved: N/A (lead grading)

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- changes.zip: evidence\django__django-14787\changes.zip (13,488,633 B, 6540 entries, testzip OK)
- fix-only.patch: evidence\django__django-14787\fix-only.patch
- test-output.txt: evidence\django__django-14787\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14787\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14787.
