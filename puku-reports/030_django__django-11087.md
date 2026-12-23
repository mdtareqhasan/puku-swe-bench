# RESULT — django__django-11087

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11087 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11087:latest`, digest sha256:978680ec…, `/testbed` @ ae89b9020f |

## Problem

During cascade deletion, Django selected ALL fields of related rows even when
only the FK fields were needed for the next cascade step — wasteful on wide
tables. Upstream improvement (PR #11087): defer non-referenced fields via
`.only(*referenced_fields)` unless deletion signals are connected or a related
queryset uses select_related (instances must stay full-fetched when user code
or signals can observe them).

## Root cause / Fix (matches upstream PR #11087)

`django/db/models/deletion.py::Collector.collect`:
- New helper `_has_signal_listeners(model)` (pre_delete/post_delete listener check).
- In `collect()`, when no signal listeners exist on the related model and the
  sub-query isn't `select_related`, restrict fetched fields to the set of
  foreign-key attnames referenced by that model's relations:
  `sub_objs = sub_objs.only(*tuple(referenced_fields))` using
  `get_candidate_relations_to_delete(related_model._meta)`.
- `can_fast_delete` refactored onto the shared helper.
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11087:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json). Test patch adds models `Origin`/`Referrer`/
`SecondReferrer` and F2P test `DeletionTests.test_only_referenced_fields_selected`.

- Baseline (pristine source + patched test): F2P test **FAIL** → confirmed.
- With fix:
  - F2P test: **Ran 1 — OK**.
  - Regression `delete` suite: Ran 43 — OK (skipped=1), covers all 41 P2P entries.
  - Wider sweeps `model_inheritance invalid_models_tests`: Ran 234 — only
    loader errors for nonexistent label `delete_tests` (my typo, not a real
    module); all loadable modules pass. An attempt at a giant combined-label
    sweep produced unittest loader mangling noise (`tests.` prefix misresolution
    → 861 _FailedTest-style errors); abandoned as invalid methodology — the
    scoped packages above are the meaningful evidence.
- Cleanup: patches reverted, pristine egg reinstalled, container `t030` removed,
  image untagged/deleted, prune run, scratch files deleted.

## Tracker

Row 30 → Finished / resolved true.