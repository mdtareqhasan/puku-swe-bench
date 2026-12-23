# RESULT — django__django-11119

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11119 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11119:latest`, digest sha256:19e88bd6…, `/testbed` @ 89ecf3281b |

## Problem

`Engine.render_to_string` ignored the engine's `autoescape` setting: it always
wrapped a dict context in a default `Context(context)` (autoescape=True), so an
engine created with `autoescape=False` still escaped rendered output.

## Root cause / Fix (matches upstream)

`django/template/engine.py::Engine.render_to_string`:
`t.render(Context(context))` → `t.render(Context(context, autoescape=self.autoescape))`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11119:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): F2P
  `template_tests.test_engine.RenderToStringTest.test_autoescape_off`
  **FAIL** (module Ran 8 — failures=1) → confirmed.
- With fix:
  - `template_tests.test_engine`: **Ran 8 — OK**.
  - Regression `template_tests` package: Ran 1370 — failures=1, skipped=1; the
    lone failure `FileSystemLoaderTests.test_permissions_error` reproduced
    **identically on the pristine baseline** (git stash → same FAIL) →
    pre-existing environment noise (root user ignores chmod), unrelated.
- Cleanup: patches reverted, pristine egg reinstalled, container `t033` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 33 → Finished / resolved true.