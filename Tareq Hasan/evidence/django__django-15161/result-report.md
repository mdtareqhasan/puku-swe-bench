# Result Report — django__django-15161

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15161
- repo: django/django
- base_commit: 96e7ff5e9ff6362d9a886545869ce4496ca4b0fb
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15161

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T20:35:00Z
- finished_at_utc: 2026-12-23T20:53:14Z
- elapsed: 0h 18m 14s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

Expressions Func, Value, ExpressionWrapper, When, Case and OrderBy deconstructed to verbose django.db.models.expressions.* paths, making generated migrations noisier than the simplified django.db.models.F style introduced earlier.

## Files modified

django/db/models/expressions.py |  6 ++++++
 tests/expressions/tests.py      |  4 ++--
 tests/migrations/test_writer.py | 27 +++++++++++++++++++++++++++
 3 files changed, 35 insertions(+), 2 deletions(-)

## Solution implemented

Added @deconstructible(path='django.db.models.<Name>') decorators to Func, Value, ExpressionWrapper, When, Case and OrderBy in django/db/models/expressions.py. Updated tests/expressions/tests.py Value deconstruct expectations to the simplified path and added WriterTests.test_serialize_complex_func_index to tests/migrations/test_writer.py asserting a complex func index serializes entirely with 'from django.db import models' imports.

## Tests executed and results (official Docker container)

Targeted tests (ValueTests.test_deconstruct, test_deconstruct_output_field, WriterTests.test_serialize_complex_func_index) Ran 3 OK. Red check in container (all 6 decorators removed): test_deconstruct FAILED with 'django.db.models.expressions.Value' != 'django.db.models.Value'; fix restored. expressions + migrations.test_writer Ran 219 OK (skipped=1, expected failures=1).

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

- changes.zip: evidence\django__django-15161\changes.zip (13,708,134 B, 6595 entries, testzip OK)
- fix-only.patch: evidence\django__django-15161\fix-only.patch
- test-output.txt: evidence\django__django-15161\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15161\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15161.
