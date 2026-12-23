# RESULT — django__django-11292

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11292 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11292:latest`, digest sha256:ed10ed40…, `/testbed` @ 9dddd47fd3 |

## Problem

The `--skip-checks` CLI option was a "stealth" internal option only settable
via the API (`skip_checks=True`); passing `--skip-checks` on the command line
was rejected by the parser. Upstream made it a real documented option for any
command that runs system checks.

## Root cause / Fix (matches upstream)

`django/core/management/base.py`:
- `skip_checks` removed from `base_stealth_options`; added as a real
  `--skip-checks` argparse flag in `create_parser` when
  `requires_system_checks`; listed in `DjangoHelpFormatter.show_last`.
- `execute()` reads `options['skip_checks']` directly (parser guarantees the
  key).
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11292:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `user_commands.tests.CommandRunTests.test_skip_checks` **FAIL** → confirmed.
- With fix:
  - `user_commands`: **Ran 32 — OK** (covers F2P + all 31 P2P entries).
  - Regression `check_framework`: Ran 133 — OK (skipped=1).
  - Sweep note: labels `management_commands`, `checks`, `commands` don't exist
    in this tree (loader errors); valid equivalents used above.
- Cleanup: patches reverted, pristine egg reinstalled, container `t045` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 45 → Finished / resolved true.