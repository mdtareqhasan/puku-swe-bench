# Result Report — django__django-13315

## Task metadata (unchanged from task JSON)

- instance_id: django__django-13315
- repo: django/django
- base_commit: 36bc47069ce071e80c8129500de3b8664d2058a7
- environment_setup_commit: 65dfb06a1ab56c238cc80f5e1c31f61210c4577d
- version: 3.2
- difficulty: 15 min - 1 hour
- suite: SWE-bench Verified
- workspace_path: workspaces\django__django-13315

## Execution details

- started_at_utc: 2026-12-21T05:10Z (approx.)
- finished_at_utc: 2026-12-21T05:40Z (approx.)
- elapsed: N/A
- tester: Md Tareq Hasan
- test_date: 2026-12-21
- editor_version: 1.110.33
- model: Qwen 3.7 Plus Max
- effort: medium
- time_limit: N/A

## Problem understood

If `limit_choices_to` on a ForeignKey is a Q object that traverses a join
(e.g. a reverse relation such as `Q(book__title__in=[...])`), the filtered
queryset can contain duplicate rows, so the rendered form field shows the same
option multiple times. The upstream ticket notes this appears whenever the Q
object spans a join; the natural expectation is one option per related object.

## Files modified

- `django/forms/models.py` — `apply_limit_choices_to_to_formfield()` now adds
  `.distinct()` to the filtered queryset when the complex filter introduced
  filters and no `distinct_fields` is already set, ensuring unique form
  choices without changing queryset semantics otherwise.

## Solution implemented

In `apply_limit_choices_to_to_formfield()`:

```python
qs = formfield.queryset.complex_filter(limit_choices_to)
# A Q object may traverse a join (e.g. a reverse relation), which
# can produce duplicate rows and hence duplicate form choices.
if qs.query.has_filters() and not qs.query.distinct_fields:
    qs = qs.distinct()
formfield.queryset = qs
```

Notes:
- A previous worker had left a more complex variant (also short-circuiting on
  `is_sliced` and assigning `formfield._queryset` directly plus re-wiring
  `formfield.widget.choices`). The state was kept conceptually but completed
  into the minimal form above; the queryset setter (`formfield.queryset = qs`)
  already refreshes the widget choices, so manual `_queryset`/widget juggling
  was removed.
- The `has_filters()` guard avoids altering the no-filter case; the
  `distinct_fields` guard avoids clobbering an explicit
  `Model.objects.distinct('field')` the user may have supplied.

## Tests executed and results

Environment: workspace `.venv` (pre-existing, CPython 3.10),
`tests\runtests.py` with `PYTHONPATH` set to the workspace root.

1. `runtests.py model_fields` → **Ran 408 tests, OK (skipped=58)**
2. `runtests.py model_forms` → **Ran 174 tests, OK (skipped=1)**
3. `runtests.py model_formsets` → **Ran 68 tests, OK**

## Fail-to-pass / pass-to-pass status

- fail_to_pass_status: N/A (official SWE-bench test patch not used; upstream
  regression test not consulted or fetched).
- pass_to_pass_status: All related in-repo suites above pass.
- resolved: N/A (lead/grading harness sets this).

## Final status

- status: Finished
- error_message: N/A

## Evidence locations

- Code diff: `git diff` in `workspaces\django__django-13315`
  (single file `django/forms/models.py`).
- Test environment: `workspaces\django__django-13315\.venv`.
- Task prompt: `prompts\django__django-13315.txt`.

## Notes / limitations

- No gold patch or upstream fix consulted; fix derived from the issue text
  (duplicate options via join in `limit_choices_to` Q objects).
- Leftover scratch files from the previous worker
  (`scratch_repro_13315.py`, `scratch_debug_13315.py`,
  `scratch_debug2_13315.py`, `scratch_trace_13315.py`,
  `scratch_verify_13315.py`, `scratch_repro_13315_pkg\`) were deleted;
  `git status` is clean apart from the single-file fix.
- Official F2P/P2P grading is pending (parent's verifier).