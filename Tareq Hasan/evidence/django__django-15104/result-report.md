# Result Report — django__django-15104

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15104
- repo: django/django
- base_commit: a7e7043c8746933dafce652507d3b821801cdc7d
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15104

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T19:58:00Z
- finished_at_utc: 2026-12-23T20:11:42Z
- elapsed: 0h 13m 42s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

MigrationAutodetector.only_relation_agnostic_fields crashed with KeyError: 'to' when a custom ForeignKey hardcodes its 'to' argument and removes it from deconstruct() kwargs; the autodetector's del deconstruction[2]['to'] assumed the key was always present.

## Files modified

django/db/migrations/autodetector.py  |  2 +-
 tests/migrations/test_autodetector.py | 22 ++++++++++++++++++++++
 2 files changed, 23 insertions(+), 1 deletion(-)

## Solution implemented

Changed django/db/migrations/autodetector.py only_relation_agnostic_fields to use deconstruction[2].pop('to', None) instead of del deconstruction[2]['to'], tolerating fields whose deconstruction omits 'to'. Added test_add_custom_fk_with_hardcoded_to to tests/migrations/test_autodetector.py using a HardcodedForeignKey that pins kwargs['to'] and deletes it in deconstruct().

## Tests executed and results (official Docker container)

New regression test Ran 1 OK with the fix. Red check in container (fix reverted via sed to del deconstruction[2]['to']) produced ERROR KeyError: 'to' at autodetector.py:99, then restored. migrations.test_autodetector + migrations.test_operations Ran 259 OK (skipped=1); full migrations suite Ran 618 OK (skipped=1).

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

- changes.zip: evidence\django__django-15104\changes.zip (13,579,614 B, 6552 entries, testzip OK)
- fix-only.patch: evidence\django__django-15104\fix-only.patch
- test-output.txt: evidence\django__django-15104\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15104\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15104.
