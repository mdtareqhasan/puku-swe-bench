# Result Report — django__django-14765

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14765
- repo: django/django
- base_commit: 4e8121e8e42a24acc3565851c9ef50ca8322b15c
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14765

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T18:35:00Z
- finished_at_utc: 2026-12-23T18:40:41Z
- elapsed: 0h 5m 41s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

Since PR #14760 all internal calls to ProjectState.__init__() pass real_apps as a set, so the isinstance/set() conversion branch in __init__ is dead weight; the ticket asks for an assertion instead.

## Files modified

django/db/migrations/state.py  | 3 ++-
 tests/migrations/test_state.py | 5 +++++
 2 files changed, 7 insertions(+), 1 deletion(-)

## Solution implemented

In django/db/migrations/state.py ProjectState.__init__, replaced 'self.real_apps = real_apps if isinstance(real_apps, set) else set(real_apps)' with 'assert isinstance(real_apps, set), "real_apps must be a set"; self.real_apps = real_apps'. All callers verified to already pass sets (MigrationExecutor passes loader.unmigrated_apps which is built with .add(); graph.make_state passes it through; tests pass {'contenttypes'}). Added test_real_apps_must_be_a_set asserting the AssertionError for list input.

## Tests executed and results (official Docker container)

migrations.test_state: Ran 65 tests OK (including new test_real_apps_must_be_a_set); migrations.test_autodetector + auth_tests.test_management combined: Ran 253 tests OK.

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

- changes.zip: evidence\django__django-14765\changes.zip (13,515,828 B, 6485 entries, testzip OK)
- fix-only.patch: evidence\django__django-14765\fix-only.patch
- test-output.txt: evidence\django__django-14765\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14765\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14765.
