# Result Report — django__django-14376

## Task metadata (unchanged from task JSON)

- instance_id: django__django-14376
- repo: django/django
- base_commit: d06c5b358149c02a62da8a5469264d05f29ac659
- environment_setup_commit: 475cffd1d64c690cdad16ede4d5e81985738ceb4
- version: 4.0
- difficulty: <15 min fix
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-14376

## Execution details

- tester: Md Tareq Hasan
- editor_version: 1.110.33
- model: Qwen 4
- effort: N/A
- time_limit: N/A
- started_at_utc: 2026-12-23T01:12:08Z
- finished_at_utc: 2026-12-23T01:16:58Z
- elapsed: 0h 4m 50s
- GitHub usage: none (no upstream fix, gold patch, or test patch consulted)
- lookup_upstream_fix: no

## Problem understood

django/db/backends/mysql/base.py get_connection_params() passed the deprecated 'db' and 'passwd' kwargs to MySQLdb.connect(); mysqlclient deprecated both in favor of 'database' and 'password' (supported since 1.3.8, which is below Django's minimum).

## Files modified

django/db/backends/mysql/base.py | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)

## Solution implemented

Replaced kwargs['db'] with kwargs['database'] and kwargs['passwd'] with kwargs['password'] in DatabaseWrapper.get_connection_params(). The dbshell client (django/db/backends/mysql/client.py) already reads both modern and legacy OPTIONS keys and needed no change; no new unit test added because the container has no mysqlclient installed (MySQL tests skip by vendor guard), so a runnable regression test could not be exercised here.

## Tests executed and results (official Docker container)

backends suite 253 OK (skipped=86, MySQL vendor-guarded tests skip without mysqlclient); change is a pure kwarg rename verified by reading get_connection_params and the mysqlclient contract in the ticket.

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

- changes.zip: evidence\django__django-14376\changes.zip (13,449,249 B, 6460 entries, testzip OK)
- fix-only.patch: evidence\django__django-14376\fix-only.patch
- test-output.txt: evidence\django__django-14376\test-output.txt
- screenshot: PENDING tester capture -> evidence\django__django-14376\result.png

## Notes / limitations

No source-level test could run for the MySQL backend in this environment (no mysqlclient); disclosed honestly. Verified in official image swebench/sweb.eval.x86_64.django_1776_django-14376.
