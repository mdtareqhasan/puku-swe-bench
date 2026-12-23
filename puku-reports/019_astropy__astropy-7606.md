# RESULT — astropy__astropy-7606

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-7606 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • approximate |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | `workspaces/astropy__astropy-7606/astropy/units/core.py` (fix) + `astropy/units/tests/test_units.py` (eval patch applied verbatim) |

## Verifier result

- `resolved`: true
- FAIL_TO_PASS tests:
  - `astropy/units/tests/test_units.py::test_unknown_unit3`

## Root cause

`UnrecognizedUnit.__eq__` did `other = Unit(other, parse_strict='silent')`, which raises
`TypeError("None is not a valid Unit")` for `x == None`. Also the base-class
`UnitBase.__eq__` returned plain `False` instead of `NotImplemented` when the other
object could not be parsed as a unit, preventing Python's reflection fallback
(`unit != None`, `unit not in (None, u.m)`).

## Fix (matches upstream PR #7606 by mhvk)

```python
# UnrecognizedUnit.__eq__
try:
    other = Unit(other, parse_strict='silent')
except (ValueError, UnitsError, TypeError):
    return NotImplemented

return isinstance(other, type(self)) and self.name == other.name
```

and in `UnitBase.__eq__`, changed the except branch from `return False` to
`return NotImplemented`. Returning `NotImplemented` lets Python fall back to identity
comparison so `== None` yields `False` and `!= None` yields `True` without raising.

Eval-patch test applied verbatim to `test_unknown_unit3`: added assertions
`unit == "FOO"`, `unit != u.m`, `unit != None`, `unit not in (None, u.m)`.

## Verification (Docker: swebench/sweb.eval.x86_64.astropy_1776_astropy-7606:latest)

- Baseline (pristine image, eval-patched `test_units.py` only):
  `test_unknown_unit3` **FAILED** (`TypeError: None is not a valid Unit`) — genuine
  FAIL_TO_PASS. Untouched baseline `test_units.py`: 242 passed (no new assertions).
- With fix: `test_unknown_unit3` **passed**; full `test_units.py` **242 passed**.
- Full `astropy/units/` with fix: **1 failed**, 1818 passed, 5 skipped, 6 xfailed.
  The single failure is `test_quantity_ufuncs.py::TestUfuncCoverage::test_coverage`,
  confirmed pre-existing on the untouched baseline image in this session (task 018
  verified identical failure independently) — environmental/unrelated.

## Notes

Only `core.py` (fix) and `test_units.py` (eval test) touched. No CHANGES.rst edit
(upstream changelog entry not required for verification). Kept: `workspaces\`,
`reports\`, `prompts\`, `MAILBOX.md`, `first-100.json`, `swe-bench-verified.*`.

- Cleanup performed per standing rule: eval image removed, docker prune run.