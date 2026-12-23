# Task 007: astropy__astropy-13977 — Report

| Field | Value |
|---|---|
| Tester | QA local • 2026-12-22 |
| Benchmark | SWE-bench Verified |
| Task ID | `astropy__astropy-13977` |
| Editor / Model | Puku Editor • puku-ai-2.8 |
| Timing | ~30 min (patch application this session; exploration/derivation earlier) |
| Status | **Finished** |
| Resolved | **true** |
| Evidence | Terminal capture: container run `342 passed, 4 skipped, 1 xfailed in 2.55s` on `swebench/sweb.eval.x86_64.astropy_1776_astropy-13977:latest`; source in `f:\Testing\workspaces\astropy__astropy-13977` |
| Base commit | `5250b2442501…` |
| Eval image | `swebench/sweb.eval.x86_64.astropy_1776_astropy-13977:latest` (digest sha256:ec43fcbcea2c…) |

## Problem statement
`np.add(Quantity(...), duck_typed_object)` where the duck type has a `.unit` attribute (e.g. a dataclass wrapping a Quantity) was misclassified as Quantity-like: `Quantity.__array_ufunc__` ran its unit-conversion machinery and raised `ValueError`/`TypeError` instead of returning `NotImplemented`, so the duck object's own `__array_ufunc__` never got a chance to handle the operation.

## Root cause
`Quantity.__array_ufunc__` (astropy/units/quantity.py, ~lines 620–682) accepted any operand exposing a `unit` attribute and forced the operation through `converters_and_unit` + `_condition_arg`; when coercion of a duck-typed operand failed it raised `TypeError`/`ValueError` instead of yielding with `NotImplemented`, hijacking ufunc dispatch that belonged to the other operand (numpy ≥1.21 protocol).

## Fix
Wrapped the coercion/ufunc body of `Quantity.__array_ufunc__` in `try:` and added an `except (TypeError, ValueError)` handler: build `inputs_and_outputs` from `inputs + kwargs.get("out", tuple())`; if any operand's type defines `__array_ufunc__` other than `None`, `np.ndarray.__array_ufunc__`, or `type(self).__array_ufunc__`, return `NotImplemented` (letting numpy re-dispatch); otherwise re-raise the original error. Docstring updated: `result : Quantity or NotImplemented`.

## Changed files
- `astropy/units/quantity.py` — fix (+19 lines)
- `astropy/units/tests/test_quantity.py` — eval patch (`test_non_number_type` relaxed to regex match)
- `astropy/units/tests/test_quantity_ufuncs.py` — eval patch (`DuckQuantity1/2/3`, `TestUfuncReturnsNotImplemented`, `import dataclasses`)

## Verifier result
F2P: the 20 `TestUfuncReturnsNotImplemented::*::test_full` tests — **all pass**. Full run of `test_quantity.py` + `test_quantity_ufuncs.py` in the task's eval image: **342 passed, 4 skipped, 1 xfailed, 0 failed** — zero failures, so all pass-to-pass tests hold as well. Syntax pre-check passed (`ast.parse`).

## Problems faced
- Initial worker dispatches for this task ran read-only (no write/shell access), producing a precise spec but no edits; patch applied manually by the main agent this session.
- Task's Docker image was absent locally; a fresh `docker pull` was required before verification (succeeded, ~79 MB delta).
- Blind attempt: fix derived entirely from the problem statement and library semantics; no upstream commit consulted.

## Notes
One attempt, no hints. The fix mirrors the numpy ≥1.21 cooperative `__array_ufunc__` contract: bail out with `NotImplemented` when an operand claims its own ufunc handling.