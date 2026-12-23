# Result Report — django__django-14855

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14855
- repo: django/django
- base_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14855

## Execution details

- tester: Md Tareq Hasan
- editor_version: N/A
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T19:08:00Z
- finished_at_utc: 2026-12-23T19:15:30Z
- elapsed: 0h 7m 30s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

AdminFieldline.get_admin_url() reversed 'admin:<app>_<model>_change' without a current_app argument, so read-only ForeignKey links on change pages always pointed at the default /admin/ namespace even when the model was served by a custom AdminSite (e.g. /namespaced_admin/).

## Files modified

django/contrib/admin/helpers.py |  7 ++++++-
 tests/admin_views/admin.py      |  2 ++
 tests/admin_views/tests.py      | 14 ++++++++++----
 3 files changed, 18 insertions(+), 5 deletions(-)

## Solution implemented

In django/contrib/admin/helpers.py get_admin_url(), pass current_app=self.model_admin.admin_site.name to reverse() so the URL is resolved in the admin site serving the request. Registered ReadOnlyRelatedField and Language on the namespaced_admin test site and split test_readonly_foreignkey_links into _test_readonly_foreignkey_links(admin_site) plus test_readonly_foreignkey_links_default_admin_site ('admin') and test_readonly_foreignkey_links_custom_admin_site ('namespaced_admin').

## Tests executed and results (official Docker container)

admin_views suite Ran 422 OK (skipped=22), including the two new tests. Red-green proven in-container: removing the current_app keyword made the custom-site test fail; restoring it passed.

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

- changes.zip: evidence\django__django-14855\changes.zip (13,466,538 B, 6495 entries, testzip OK)
- fix-only.patch: evidence\django__django-14855\fix-only.patch
- test-output.txt: evidence\django__django-14855\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14855\result.png

## Notes / limitations

Verified in official image container qwen-django__django-14855.
