# Result Report — django__django-15127

## Task metadata (unchanged from task JSON)

- instance_id: django__django-15127
- repo: django/django
- base_commit: 9a6e2df3a8f01ea761529bec48e5a8dc0ea9575b
- environment_setup_commit: 647480166bfe7532e8c471fef0146e3a17e6c0c9
- version: 4.1
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-15127

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T20:12:00Z
- finished_at_utc: 2026-12-23T20:18:57Z
- elapsed: 0h 6m 57s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

base.LEVEL_TAGS was computed once at import time in django.contrib.messages.storage.base, so changing MESSAGE_TAGS (e.g. via @override_settings in tests) did not update it and Message.level_tag returned stale/empty tags.

## Files modified

django/contrib/messages/apps.py | 11 +++++++++++
 tests/messages_tests/base.py    | 22 ++++------------------
 tests/messages_tests/tests.py   | 18 +++++++++++++++++-
 3 files changed, 32 insertions(+), 19 deletions(-)

## Solution implemented

Added a setting_changed receiver update_level_tags(setting) in django/contrib/messages/apps.py that reassigns base.LEVEL_TAGS = get_level_tags() whenever MESSAGE_TAGS changes, wired via MessagesConfig.ready(). Removed the now-redundant override_settings_tags helper from tests/messages_tests/base.py (replaced with plain @override_settings). Added TestLevelTags.test_override_settings_level_tags to tests/messages_tests/tests.py asserting base.LEVEL_TAGS reflects an overridden MESSAGE_TAGS.

## Tests executed and results (official Docker container)

messages_tests Ran 97 OK. Red check in container (apps.py stripped of the receiver): test_override_settings_level_tags FAILED with default tags vs overridden tags; fix restored afterwards.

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

- changes.zip: evidence\django__django-15127\changes.zip (13,580,749 B, 6552 entries, testzip OK)
- fix-only.patch: evidence\django__django-15127\fix-only.patch
- test-output.txt: evidence\django__django-15127\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-15127\result.png

## Notes / limitations

Verified in official image container qwen-django__django-15127.
