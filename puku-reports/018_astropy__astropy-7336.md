# RESULT — astropy__astropy-7336

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-7336 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • approximate |
| Status / notes | Finished • fix applied, verified in Docker eval image • reconciled partial worker edits; earlier report was never written (worker timed out) |
| Evidence | `workspaces/astropy__astropy-7336/astropy/units/decorators.py` (fix) + `astropy/units/tests/test_quantity_annotations.py`, `test_quantity_decorator.py` (eval patch applied verbatim) |

## Verifier result

- `resolved`: true
- FAIL_TO_PASS tests:
  - `astropy/units/tests/test_quantity_annotations.py::test_return_annotation_none`

## Root cause

`QuantityInput.__call__` in `astropy/units/decorators.py` unconditionally did
`return_.to(wrapped_signature.return_annotation)` whenever a return annotation existed.
For constructors with `-> None` the wrapper receives `None`, so `.to(...)` raised
`AttributeError: 'NoneType' object has no attribute 'to'`.

## Fix (matches upstream resolution of gh-7336)

Skip the unit conversion when the return annotation is `None`:

```python
if wrapped_signature.return_annotation not in (inspect.Signature.empty, None):
    return return_.to(wrapped_signature.return_annotation)
else:
    return return_
```

Plus the related guard for arguments whose default is `None`:

```python
# If the argument value is None, and the default value is None,
#   pass through the None even if there is a target unit
if arg is None and param.default is None:
    continue
```

Eval-patch test changes applied verbatim:
- `py3_test_quantity_annotations.py` renamed to `test_quantity_annotations.py`,
  `exec`-based source-string tests rewritten as real annotated functions, plus the new
  `test_return_annotation_none`.
- `test_quantity_decorator.py`: dropped the now-invalid
  `from .py3_test_quantity_annotations import *` line.

## Verification (Docker: swebench/sweb.eval.x86_64.astropy_1776_astropy-7336:latest)

- Baseline (pristine image + eval patch, unfixed `decorators.py`):
  `test_return_annotation_none` **FAILED** (`AttributeError: 'NoneType' object has no
  attribute 'to'`) — genuine FAIL_TO_PASS. Full `astropy/units/tests/`: **2 failed**,
  1796 passed, 5 skipped, 6 xfailed (target + one pre-existing failure).
- With fix: `test_quantity_annotations.py` **27 passed**; full `astropy/units/tests/`:
  **1 failed**, 1797 passed, 5 skipped, 6 xfailed. The remaining failure is
  `test_quantity_ufuncs.py::TestUfuncCoverage::test_coverage`, confirmed to fail on
  the completely untouched baseline image — pre-existing/environmental, unrelated.
- Net effect of the fix: baseline failures 2 → 1 (only the environmental one remains);
  the sole converted failure is the FAIL_TO_PASS target.

## Notes

Reconciliation: a previous timed-out worker had left partial edits in
`astropy/units/decorators.py` (fix content correct) and had created its own
`test_quantity_annotations.py`. Both workspace test files were replaced with canonical
versions produced by applying `EVAL_PATCH.txt` inside the eval image via `git apply`
(verified APPLY_OK), guaranteeing verbatim eval-test fidelity. Worker scratch files
(`probe7336_*` on host) deleted after verification. Kept: `workspaces\`, `reports\`,
`prompts\`, `MAILBOX.md`, `first-100.json`, `swe-bench-verified.*`.

- Cleanup performed per standing rule: eval image removed, docker prune run,
  `probe7336_*` scratch scripts deleted.