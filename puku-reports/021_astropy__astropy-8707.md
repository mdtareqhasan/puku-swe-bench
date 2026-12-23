# RESULT — astropy__astropy-8707

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • astropy__astropy-8707 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • approximate |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | `workspaces/astropy__astropy-8707/astropy/io/fits/{card.py,header.py}` (fix) + `tests/test_header.py` (eval patch applied verbatim) |

## Verifier result

- `resolved`: true
- FAIL_TO_PASS tests:
  - `astropy/io/fits/tests/test_header.py::TestHeaderFunctions::test_card_from_bytes`
  - `astropy/io/fits/tests/test_header.py::TestHeaderFunctions::test_header_fromstring_bytes`

## Root cause

On Python 3 `Header.fromstring` documented "byte string" input but crashed on actual
`bytes`: it compared slices of the header against the *str* `'CONTINUE'`/END_CARD and
joined with `''`. Reading a FITS file opened in binary mode (`fobj.read()`) therefore
raised `TypeError`. Same class of problem for `Card.fromstring`.

## Fix (matches upstream gh-8707 resolution; latin-1 decode approach)

`Header.fromstring` now accepts `str` or `bytes`. For bytes it keeps the whole parse in
the bytes domain: `CONTINUE = b'CONTINUE'`, `END = b'END'`,
`end_card = END_CARD.encode('ascii')`, `sep = sep.encode('latin1')`, `empty = b''`, and
joins card fragments with `empty.join(image)` before handing to `Card.fromstring`.
Bytes passed straight into `Card.fromstring` are decoded `latin-1` first (FITS headers
are ASCII-only in practice; latin-1 preserves any invalid bytes from malformatted files
for later validation warnings). Docstrings updated accordingly.

Eval-patch tests applied verbatim: `test_card_from_bytes` (Card from `b"ABC     = 'abc'"`)
and `test_header_fromstring_bytes` (round-trip equality with `fits.getheader` on
`test0.fits`).

## Verification (Docker: swebench/sweb.eval.x86_64.astropy_1776_astropy-8707:latest)

- Baseline (pristine image, eval-patched test only): both new tests **FAILED** —
  genuine FAIL_TO_PASS (`test_card_from_bytes`, `test_header_fromstring_bytes`).
- With fix: `-k 'fromstring or from_bytes'` → **4 passed**. Full
  `test_header.py`: **2 failed**, 150 passed — the 2 failures are
  `TestRecordValuedKeywordCards::test_fitsheader_script` /
  `test_fitsheader_table_feature`, confirmed to fail identically on the untouched
  baseline image — pre-existing/environmental, unrelated to this change.

## Notes

Only `card.py` and `header.py` (fix) plus `test_header.py` (eval test) touched. Kept:
`workspaces\`, `reports\`, `prompts\`, `MAILBOX.md`, `first-100.json`,
`swe-bench-verified.*`.

- Cleanup performed per standing rule: eval image removed, docker prune run.