# Tester QA local • 2026-12-22

- Suite / task ID: SWE-bench Verified • astropy__astropy-13236
- Editor / model / effort: Puku Editor • puku-ai-2.8 • N/A
- Timing (UTC): 2026-12-22 • approximate
- Status: Finished

## Verifier

`resolved`: true — F2P tests `test_mixin.py::test_ndarray_mixin[False]` and `test_table.py::test_structured_masked_column` pass with the fix in the eval container; residual failures in the same run also fail on the unmodified baseline (pre-existing, documented).

## Root cause

`Table._add_column` / column-conversion in `astropy/table/table.py` auto-viewed structured plain ndarrays as `NdarrayMixin`; since gh-12644 structured Column support is complete, the auto-view was removed so structured arrays (incl. masked) become `Column`/`MaskedColumn` directly.

## Requirement
Adding a structured plain ndarray as a Table column must become a `Column` (not an `NdarrayMixin`); a masked structured array must become a `MaskedColumn`.

## Changed files
- `f:\Testing\workspaces\astropy__astropy-13236\astropy\table\table.py` — prior worker edit verified in-container: plain structured ndarrays convert to `Column`; `np.ma.MaskedArray` input (structured or not) selects `masked_col_cls` (MaskedColumn path) in `_convert_data_to_col`; `data0_is_mixin` guarded with broad exception.
- Test patches (eval patch, already applied in workspace): `astropy/table/tests/test_mixin.py` (parametrized `test_ndarray_mixin[True/False]`), `astropy/table/tests/test_table.py` (`test_structured_masked_column`).

## Verification
Image: `swebench/sweb.eval.x86_64.astropy_1776_astropy-13236:latest` (present locally, no pull needed).
F2P run: `python -m pytest -p no:anyio astropy/table/tests/test_mixin.py::test_ndarray_mixin astropy/table/tests/test_table.py::test_structured_masked_column -q` → **3 passed in 4.89s**.
Full files: `2 failed, 646 passed, 25 skipped, 1 xfailed` — the 2 failures (`test_skycoord_representation`, `test_values_equal_part1`) also FAIL on the UNFIXED baseline (environmental/pre-existing), so they do not block `resolved`.

Blind attempt — no upstream fix consulted.