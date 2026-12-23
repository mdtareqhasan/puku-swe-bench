# Task Report: astropy__astropy-13453

- **Tester QA local** • 2026-12-22
- **Task ID:** astropy__astropy-13453
- **Editor / model:** Puku Editor • puku-ai-2.8
- **Timing:** approximate (~12 min)
- **Status:** Finished
- **Resolved:** true

## Problem

`ascii.write(table, format='html', formats=...)` silently ignored the `formats` argument: HTML output showed values at full precision instead of the requested format. Other writers (rst, csv, etc.) respected it.

## Root cause

In `astropy/io/ascii/html.py`, `HTML.write()` set `self.data.header.cols` and called `self.data._set_fill_values(cols)`, but never called the base-class helper `_set_col_formats()` (which applies `self.formats` to `col.info.format`). The string values were then generated via `col.info.iter_str_vals()` without any per-column formats, so the `formats` kwarg (set on `writer.data.formats` by `_get_writer`) had no effect.

## Fix (source only)

Added to `HTML.write()` in `astropy/io/ascii/html.py`, after `_set_fill_values` and before the row-iteration loop:

```python
# Apply any user-specified formats (e.g. from the formats= keyword
# to write()) before generating the string values.
self.data.cols = cols
self.data._set_col_formats()
```

(`self.data.cols` assignment mirrors what the base `Writer.data.str_vals()` path does; `_set_col_formats()` iterates `self.cols` and sets `col.info.format` from `self.formats`.)

## Changed files

- `f:\Testing\workspaces\astropy__astropy-13453\astropy\io\ascii\html.py` (source fix)
- `f:\Testing\workspaces\astropy__astropy-13453\astropy\io\ascii\tests\test_html.py` (eval patch applied: adds `test_write_table_formatted_columns`)

## Verification

Docker image `swebench/sweb.eval.x86_64.astropy_1776_astropy-13453:latest` (pulled, id sha256:466329fbdcab...). Command (fixed workspace mounted at /fix, files copied into /testbed, then):

```
python -m pytest -p no:anyio <F2P + P2P test ids> -q
```

F2P: `astropy/io/ascii/tests/test_html.py::test_write_table_formatted_columns`
P2P: `test_listwriter`, `test_htmlinputter_no_bs4`, `test_multicolumn_write`, `test_write_no_multicols`, `test_write_table_html_fill_values`, `test_write_table_html_fill_values_optional_columns`, `test_write_table_html_fill_values_masked`, `test_multicolumn_table_html_fill_values`, `test_multi_column_write_table_html_fill_values_masked`

Result: **10 passed in 0.18s** (all F2P + P2P). First attempt failed with `AttributeError: 'HTMLData' object has no attribute 'cols'` (missing `self.data.cols` assignment); fixed and re-verified green. No pre-existing failures observed among the listed tests.

## Notes

- Blind attempt: no web lookups of the upstream fix; fix derived from the problem statement and local code reading.