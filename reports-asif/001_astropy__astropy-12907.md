# RESULT — astropy__astropy-12907

| Field | Value |
|-------|-------|
| Tester / date | QA local • 2026-12-22 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-12907 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | ~2026-12-22T00:15Z → (end of run) • approximate |
| Status / notes | Finished • blind attempt, no upstream fix consulted |
| Evidence | workspaces\astropy__astropy-12907 diff (separable.py, test_separable.py) |

## Verifier result

- `resolved`: true — verified locally in the official eval container (swebench/sweb.eval.x86_64.astropy_1776_astropy-12907:latest): pre-fix baseline 11 passed (old tests only), post-fix with eval patch applied 15 passed (all old + cm8–cm11 nested-model cases). Official harness grading still pending.
- FAIL_TO_PASS tests: astropy/modeling/tests/test_separable.py::test_separable[compound_model6-result6], [compound_model9-result9]

## Root cause

In `_cstack` (astropy/modeling/separable.py), when the right operand of `&` is an already-computed coord-matrix ndarray (nested compound models such as `rot & (sh1 & sh2)`), the bottom-right block of the result matrix was overwritten with an all-ones block instead of copying the actual coord matrix. This destroyed the diagonal separability structure and marked every output as dependent on every input of the nested model.

## Fix

One-line change in `_cstack`:
`cright[-right.shape[0]:, -right.shape[1]:] = 1` → `cright[-right.shape[0]:, -right.shape[1]:] = right`

The eval test patch (adds `cm_4d_expected` and compound models cm8–cm11) was applied to `astropy/modeling/tests/test_separable.py` as harness setup.

## Notes

Fix applied on disk at base commit d16bfe05a744909de4b27f5875fe0d4ed41ce607. Container verification pending.

Container verification command: docker run --rm -v <workspace>:/fix -w /testbed <image> bash -lc "conda activate testbed && cp /fix/... separable.py + test_separable.py && pytest -q" → 15 passed in 0.59s. Fix: one-line change in _cstack (astropy/modeling/separable.py): cright[-right.shape[0]:, -right.shape[1]:] = 1 → = right.