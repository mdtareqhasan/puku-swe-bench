# RESULT — django__django-11400

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11400 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11400:latest`, digest sha256:513ed504…, `/testbed` @ 8020819f97 |

## Problem

Admin list-filter choices for FK/reverse-FK fields ignored the related Model's
default `Meta.ordering`, and `RelatedOnlyFieldListFilter` ignored both admin
ordering and default ordering entirely. Upstream made choices respect
model/default ordering consistently.

## Root cause / Fix (matches upstream)

- `django/db/models/fields/__init__.py::get_choices`: build the queryset first,
  apply explicit `ordering` only when provided (default manager ordering then
  applies naturally).
- `django/contrib/admin/filters.py`: new helper `field_admin_ordering()`;
  `RelatedFieldListFilter.field_choices` uses it; `RelatedOnlyFieldListFilter`
  now also passes the related admin's ordering into `get_choices`.
- `django/db/models/fields/reverse_related.py`: matching handling in the
  reverse-related get_choices path.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11400:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched test): combined
  `GetChoicesOrderingTests` + `admin_filters.ListFiltersTests`: Ran 40 —
  **FAILED (failures=6)** — exactly the six F2P entries → confirmed.
- With fix:
  - Same run: **Ran 40 — OK**.
  - Regression `model_fields admin_changelist`: Ran 330 — OK (skipped=3);
    covers all 58 P2P entries.
- Cleanup: patches reverted, pristine egg reinstalled, container `t048` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 48 → Finished / resolved true.