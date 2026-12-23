# RESULT — django__django-11149

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11149 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11149:latest`, digest sha256:275c2ed9…, `/testbed` @ 3283da1faf |

## Problem

Admin m2m inlines (auto-created through model) granted add/change/delete
rights to users holding only the **view** permission on the related model —
`has_add/change/delete_permission` all delegated to `has_view_permission`.
View-only users could therefore mutate m2m relationships through the inline.

## Root cause / Fix (matches upstream)

`django/contrib/admin/options.py::TabularInline/StackedInline` permission
methods (shared code in `BaseInlineFormSet`-owning ModelAdmin mixin):
- New helper `_has_any_perms_for_target_model(request, perms)` resolving the
  m2m target model from the auto-created through-model opts.
- `has_add/change/delete_permission` now require the **change** perm on the
  target model; `has_view_permission` accepts view or change.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11149:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): `TestInlinePermissions`
  **Ran 15 — FAILED (failures=2)** — exactly the two F2P view-only tests →
  confirmed.
- With fix:
  - `TestInlinePermissions`: **Ran 15 — OK**.
  - Regression `admin_inlines` package: Ran 55 — OK (skipped=6), covers all
    46 P2P entries.
- Cleanup: patches reverted, pristine egg reinstalled, container `t037` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 37 → Finished / resolved true.