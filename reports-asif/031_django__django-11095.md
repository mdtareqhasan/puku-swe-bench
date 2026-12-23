# RESULT — django__django-11095

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11095 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11095:latest`, digest sha256:0d2973f2…, `/testbed` @ 800c244a12 |

## Problem

`ModelAdmin` had no `get_inlines()` hook — `get_inline_instances` always
iterated the static `self.inlines` tuple, so inlines could not be chosen
dynamically per request (e.g. different inline sets depending on request
state). Upstream PR #11095 adds the hook.

## Root cause / Fix (matches upstream PR #11095)

`django/contrib/admin/options.py`:
- New hook `get_inlines(self, request, obj)` returning `self.inlines`.
- `get_inline_instances` iterates `self.get_inlines(request, obj)` instead of
  `self.inlines`.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11095:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `generic_inline_admin`
  **Ran 20 — FAILED (failures=1)** — exactly the F2P
  `test_get_inline_instances_override_get_inlines` → confirmed.
- With fix:
  - `generic_inline_admin`: **Ran 20 — OK** (covers F2P + all 19 P2P).
  - Regression `admin_inlines admin_views admin_docs`: Ran 465 — OK
    (skipped=21).
  - Sweep note: labels `inline_admin`, `admin_view_on_site`, `admin_default`
    do not exist in this test tree (loader errors); the valid equivalents were
    used above.
- Cleanup: patches reverted, pristine egg reinstalled, container `t031` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 31 → Finished / resolved true.