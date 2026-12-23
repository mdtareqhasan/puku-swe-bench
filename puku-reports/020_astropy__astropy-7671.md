# RESULT — astropy__astropy-7671

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-7671 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • approximate |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | `workspaces/astropy__astropy-7671/astropy/utils/introspection.py` (fix) + `astropy/utils/tests/test_introspection.py` (eval patch applied verbatim) |

## Verifier result

- `resolved`: true
- FAIL_TO_PASS tests:
  - `astropy/utils/tests/test_introspection.py::test_minversion`

## Root cause

PR #7647 removed the regex that stripped non-numeric suffixes before comparing with
`distutils.version.LooseVersion`. `LooseVersion('1.14') >= LooseVersion('1.14dev')`
mixes ints and strings in component comparison and raises
`TypeError: '<' not supported between instances of 'int' and 'str'`, so
`minversion('numpy', '1.14dev')` crashed.

## Fix (matches upstream PR #7671 by larrybradley)

Restored the PEP 440 Appendix-B regex normalization in `minversion()`:

```python
import re
...
# LooseVersion raises a TypeError when strings like dev, rc1 are part
# of the version number. Match the dotted numbers only. Regex taken
# from PEP440, https://www.python.org/dev/peps/pep-0440/, Appendix B
expr = '^([1-9]\\d*!)?(0|[1-9]\\d*)(\\.(0|[1-9]\\d*))*'
m = re.match(expr, version)
if m:
    version = m.group(0)
```

Eval-patch test applied verbatim: `good_versions` extended with `'0.12dev'`.

## Verification (Docker: swebench/sweb.eval.x86_64.astropy_1776_astropy-7671:latest)

- Baseline (pristine image, eval-patched test only): `test_minversion` **FAILED** —
  genuine FAIL_TO_PASS (`'0.12dev'` triggers the LooseVersion TypeError).
- With fix: `test_minversion` **passed**; full `test_introspection.py` **4 passed**.
- Regression `astropy/utils/tests/`: **1 failed**, 154 passed, 12 skipped. The single
  failure is `test_timer.py::test_timer`, confirmed to fail on the completely untouched
  baseline image — pre-existing/environmental (same failure documented in task 017's
  report), unrelated to this change.

## Notes

Only `introspection.py` (fix) and `test_introspection.py` (eval test) touched. Kept:
`workspaces\`, `reports\`, `prompts\`, `MAILBOX.md`, `first-100.json`,
`swe-bench-verified.*`.

- Cleanup performed per standing rule: eval image removed, docker prune run.