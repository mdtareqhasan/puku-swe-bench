# Task 006: astropy__astropy-13579 — Report

| Field | Value |
|---|---|
| Tester | QA local • 2026-12-22 |
| Benchmark | SWE-bench Verified |
| Task ID | `astropy__astropy-13579` |
| Editor / Model | Puku Editor • puku-ai-2.8 |
| Timing | ~50 min total across the session (multiple fix iterations + numeric probing) |
| Status | **Finished** |
| Resolved | **true** |
| Evidence | Terminal capture: `41 passed in 1.44s` on `swebench/sweb.eval.x86_64.astropy_1776_astropy-13579:latest` (full `test_sliced_wcs.py`, F2P included) |
| Base commit | `0df94ff709…` |
| Eval image | `swebench/sweb.eval.x86_64.astropy_1776_astropy-13579:latest` (digest sha256:f3dc11a37649…) |

## Problem statement
`SlicedLowLevelWCS.world_to_pixel_values` returned wrong pixel coordinates when world dimensions were dropped by the slice and the underlying WCS had axis correlations (e.g. a PC matrix coupling celestial and spectral axes). With a PC-coupled header (`PC2_3 = -1.0`), inverting a world tuple padded with the constant `1.` for the dropped dimension diverged (`out_pix[0]` came out ≈ 1.8e11 instead of 0).

## Root cause
`world_to_pixel_values` in `astropy/wcs/wcsapi/wrappers/sliced_wcs.py` appended the literal `1.` for each world dimension dropped by the slice. That padding is only valid when the dropped world coordinate is decoupled from the kept ones; with a PC-coupled matrix the dropped world coordinate is linearly coupled to the kept dimensions, so a constant value makes the inverse transform diverge by orders of magnitude.

## Fix
Estimate the underlying world→pixel transform as affine, `pixel = M @ world + c`, by finite sampling (one zero-world call + one unit-offset call per world dimension). Solve for the full-space world tuple on the pixel rows the slice dropped, against the slice's own fixed pixel values for those rows:

```
M[dropped_pixel, :] @ W = p_slice[dropped_pixel] - c[dropped_pixel]
```

kept-dimension world coordinates are taken from the caller; dropped ones come from the solve. The solved tuple is then fed through the normal inversion + slice-offset path. Verified exact numerically: for the PC-coupled header the recovered spectral world coordinate matches `pixel_to_world_values` to machine precision (err ≈ 0), and for the decoupled spectral cube the result is invariant (W = (0, 5.5, 0), giving pixels (29, 44) as expected).

## Changed files
- `astropy/wcs/wcsapi/wrappers/sliced_wcs.py` — `world_to_pixel_values` rewritten (affine solve replaces the `1.` padding)
- `astropy/wcs/wcsapi/wrappers/tests/test_sliced_wcs.py` — eval patch (`COUPLED_WCS_HEADER` + `test_coupled_world_slicing`)

## Verifier result
F2P `test_coupled_world_slicing`: **passes**. Full file run: **41 passed, 0 failed** (baseline without the fix: 40 passed — the eval test is the only delta). `test_spectral_slice` regression caught mid-development and resolved by the final algorithm.

## Problems faced
- Six earlier fix iterations failed (`IndexError`, dimension-mismatch `TypeError`, and a residual `1.8e11` divergence); several were algebraically wrong (homogeneous lstsq reducing to zero padding).
- Worker dispatches for this task returned read-only exploration reports instead of applying edits; the fix was applied and verified by the main agent with full terminal access.
- The task's Docker image was absent locally; a fresh `docker pull` (~75 MB delta) was required.
- `grep_search` repeatedly hit "Search deadline exceeded"; file locations were resolved by direct reads.
- Numeric amplification identified: a 2.7e-14 error in the dropped coordinate is amplified by M entries of ~1.8e11 into a 5e-3 pixel error — the final algorithm avoids this by solving against the slice's fixed pixel rows directly.
- Blind attempt: no upstream commit consulted; algorithm derived from in-container numeric probes.

## Notes
One attempt. The final implementation is minimal (≈30 lines) and keeps the original method structure (broadcast → invert → subtract slice offsets → assemble).