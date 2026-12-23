# Result Report — django__django-14493

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14493
- repo: django/django
- base_commit: 7272e1963ffdf39c1d4fe225d5425a45dd095d11
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14493

## Execution details

- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T02:16:38Z
- finished_at_utc: 2026-12-23T02:21:38Z
- elapsed: 0h 5m 0s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

ManifestStaticFilesStorage.post_process() only bound the local variable `substitutions` inside the body of `for i in range(self.max_post_process_passes)`. With max_post_process_passes = 0 that loop never runs, so the later `if substitutions:` check raised UnboundLocalError and collectstatic crashed.

## Files modified

django/contrib/staticfiles/storage.py   |  2 ++
 tests/staticfiles_tests/storage.py      |  6 ++++++
 tests/staticfiles_tests/test_storage.py | 10 ++++++++++
 3 files changed, 18 insertions(+)

## Solution implemented

Initialised `substitutions = False` before the post-processing pass loop in django/contrib/staticfiles/storage.py so the flag is always bound, whatever max_post_process_passes is. Added a NoPostProcessPassesStorage subclass (max_post_process_passes = 0) to tests/staticfiles_tests/storage.py and TestNoPostProcessPasses.test_collectstatic_with_zero_passes in tests/staticfiles_tests/test_storage.py, which runs collectstatic end to end with zero passes.

## Tests executed and results (official Docker container)

Inside container qwen-django__django-14493 (/testbed): staticfiles_tests suite Ran 158 tests OK; new test alone Ran 1 test OK. Base-revision check: with only the source change stashed the new test errors with "UnboundLocalError: local variable 'substitutions' referenced before assignment", confirming fail-to-pass.

Latest test-output excerpt:

```
test_manifest_does_not_exist (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_manifest_does_not_ignore_permission_error (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_manifest_exists (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_missing_entry (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_module_import (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_parse_cache (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_path_ignored_completely (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_path_with_fragment (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_path_with_querystring (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_path_with_querystring_and_fragment (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_post_processing (staticfiles_tests.test_storage.TestCollectionManifestStorage)
post_processing behaves correctly. ... ok
test_post_processing_failure (staticfiles_tests.test_storage.TestCollectionManifestStorage)
post_processing indicates the origin of the error when it fails. ... ok
test_template_tag_absolute (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_template_tag_absolute_root (staticfiles_tests.test_storage.TestCollectionManifestStorage)
Like test_template_tag_absolute, but for a file in STATIC_ROOT (#26249). ... ok
test_template_tag_deep_relative (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_template_tag_relative (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_template_tag_return (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_template_tag_simple_content (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok
test_template_tag_url (staticfiles_tests.test_storage.TestCollectionManifestStorage) ... ok

----------------------------------------------------------------------
Ran 158 tests in 56.208s

OK
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
```

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (lead grading only)
- pass_to_pass_status: N/A (lead grading only)
- resolved: N/A (lead grading)

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- changes.zip: evidence\django__django-14493\changes.zip (13,469,043 B, 6474 entries, testzip OK)
- fix-only.patch: evidence\django__django-14493\fix-only.patch
- test-output.txt: evidence\django__django-14493\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14493\result.png

## Notes / limitations

Verified in official image swebench/sweb.eval.x86_64.django_1776_django-14493 via docker exec; git driven from the host. No scratch files were created.
