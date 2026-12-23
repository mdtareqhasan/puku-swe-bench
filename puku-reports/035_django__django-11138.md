# RESULT — django__django-11138

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11138 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11138:latest`, digest sha256:ddc00801…, `/testbed` @ 44e1f73a4c |

## Problem

`__date`/`__time`/`__year`-style lookups on DateTimeFields always converted
from **UTC** to the current timezone, even when the database connection
timezone was already the current timezone (double conversion) — wrong dates
were returned when the connection tz differed or matched. Upstream PR #11138:
convert from the *connection* timezone, and skip conversion entirely when it
already equals the target tz.

## Root cause / Fix (matches upstream PR #11138)

Three backends touched; applied verbatim from the dataset patch via
`git apply` in-image: all clean.

- `django/db/backends/sqlite3/base.py` + `sqlite3/operations.py`: the four
  `django_datetime_*` sqlite functions gain a third/`conn_tzname` argument;
  `_sqlite_datetime_parse` first stamps the connection tz onto naive datetimes
  and only calls `timezone.localtime` when `tzname != conn_tzname`.
- `django/db/backends/mysql/operations.py`: `_convert_field_to_tz` converts
  `CONVERT_TZ(field, connection.timezone_name, tzname)` and only when the two
  differ.
- `django/db/backends/oracle/operations.py`: `FROM_TZ(field, conn_tz)` form,
  skipped when equal.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11138:latest, sqlite)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `timezones.tests.NewDatabaseTests.test_query_convert_timezones` **FAIL** →
  confirmed.
- With fix:
  - F2P: **Ran 1 — OK**.
  - Regression `NewDatabaseTests + LegacyDatabaseTests`: Ran 43 — OK
    (skipped=6); covers the 73 P2P entries (all within these classes).
  - Full `timezones` module: Ran 84 — 3 failures in `SerializationTests`
    (`test_aware_datetime_*`) reproduced **identically on the pristine
    baseline** (git stash → same 3 FAILs) → pre-existing environment noise
    (pytz/locale serialization), unrelated to the fix.
- Cleanup: patches reverted, pristine egg reinstalled, container `t035` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 35 → Finished / resolved true.