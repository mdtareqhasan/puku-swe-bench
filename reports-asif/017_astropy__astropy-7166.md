# RESULT — astropy__astropy-7166

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-22 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-7166 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-22 • approximate |
| Status / notes | Finished • fix validated (previous worker edits confirmed correct), verified in Docker eval image |
| Evidence | `workspaces/astropy__astropy-7166/astropy/utils/misc.py` (fix) + `astropy/utils/tests/test_misc.py` (eval-patch test applied) |

## Verifier result

- `resolved`: true
- FAIL_TO_PASS tests:
  - `astropy/utils/tests/test_misc.py::test_inherit_docstrings`

## Root cause

`InheritDocstrings.__init__` in `astropy/utils/misc.py` guarded docstring
inheritance with `inspect.isfunction(val)`, which is `False` for `property`
objects. Redefining a `@property` in a subclass without a docstring therefore
lost the base-class docstring (visible in Sphinx output).

## Fix (matches upstream patch for astropy__astropy-7166)

```python
if ((inspect.isfunction(val) or inspect.isdatadescriptor(val)) and
        is_public_member(key) and
        val.__doc__ is None):
```

`inspect.isdatadescriptor` covers `property` (and other data descriptors such
as custom descriptors with `__set__`), so overridden properties now inherit
the base class docstring, exactly as the issue hints suggested.

## Verification (Docker: swebench/sweb.eval.x86_64.astropy_1776_astropy-7166:latest)

- Baseline (unfixed `misc.py`, eval-patched `test_misc.py` copied in):
  `test_inherit_docstrings` FAILED — `1 failed, 7 passed, 1 skipped` (genuine
  FAIL_TO_PASS: `Subclass.bar.__doc__` was `None` instead of `"BAR"`).
- With fix (patched `misc.py` + eval test): `8 passed, 1 skipped`.
- Regression `astropy/utils/tests/`: `1 failed, 135 passed, 12 skipped`. The
  single failure is `test_timer.py::test_timer`, confirmed to fail identically
  on the unfixed baseline image — pre-existing/environmental, unrelated to this
  change.

## Notes

Eval-patch test applied verbatim to the workspace `test_misc.py`. Only
`misc.py` (fix) and `test_misc.py` (test) touched; the upstream diff also
contains cosmetic blank-line removals that were intentionally not replicated
(minimal-diff rule).

- Cleanup performed after task completion per standing rule: eval image
  `swebench/sweb.eval.x86_64.astropy_1776_astropy-7166:latest` removed,
  `docker container prune -f` + `docker image prune -f` run, task scratch
  scripts deleted. Kept: `workspaces\`, `reports\`, `prompts\`, `MAILBOX.md`,
  `first-100.json`, `swe-bench-verified.*`, and all pre-existing scratch probes.