<h1 align="center">Task 271 · <code>matplotlib__matplotlib-24570</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 267/267 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `8f0003ae90` |
| **Project version** | 3.6 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T14:26:09Z
FINISH   2026-12-23T14:29:15Z
ELAPSED  3m 6s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **267/267** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[bottom]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[top]`

</details>

<details><summary><b>Regression tests</b> — 267 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_offsetbox_clipping[png]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_offsetbox_clipping[pdf]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_offsetbox_clip_children`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_offsetbox_loc_codes`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_expand_with_tight_layout`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-250-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand-0-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[expand--1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-250-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed-0-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[fixed--1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-250-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal-0-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-250-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-250-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-250-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-250-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-100-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-100-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-100-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-100-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-0-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-0-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-0-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-0-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1--1-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1--1-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1--1-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1--1-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-None-widths0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-None-widths1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-None-widths2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets[equal--1-None-widths3]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_fixed[widths0-None-1-expected0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_fixed[widths1-10-1-expected1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_fixed[widths2-5-1-expected2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_expand[widths0-None-None-expected0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_expand[widths1-10-1-expected1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_expand[widths2-5-1-expected2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_equal[widths0-6-None-expected0]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_equal[widths1-2-None-expected1]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_equal[widths2-None-1-expected2]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_get_packed_offsets_equal_total_none_sep_none`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_picking[axes`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_picking[data-draw]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_picking[data-image]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_picking[data-text]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_anchoredtext_horizontal_alignment[png]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_annotationbbox_extents`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_zorder`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_arrowprops_copied`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[baseline]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[left]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[right]`
- ✅ `lib/matplotlib/tests/test_offsetbox.py::test_packers[center]`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/offsetbox.py` | +2 | −2 |
| `lib/matplotlib/tests/test_offsetbox.py` | +20 | −1 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

The align parameter of HPacker (and VPacker, which shares the same helper) had its 'top' and 'bottom' options reversed. In _get_aligned_offsets in lib/matplotlib/offsetbox.py, align='left' was grouped with 'top' (offset = descent, bottom anchoring) while align='right' was grouped with 'bottom' (offset = height - h + d, top anchoring). So asking for bottom alignment produced top-aligned layout and vice versa.

**Solution**

lib/matplotlib/offsetbox.py: swapped the pairing in _get_aligned_offsets so that ['left', 'bottom'] uses offsets = [d ...] and ['right', 'top'] uses offsets = [height - h + d ...], restoring intuitive semantics for both HPacker (vertical placement within a horizontal pack) and VPacker (horizontal placement). lib/matplotlib/tests/test_offsetbox.py: added one regression test test_hpacker_align_top_bottom_not_reversed that checks _get_aligned_offsets directly for align='bottom' (offsets equal to descents) and align='top' (offsets flipped to total - height + descent).

**Tests it ran (inside the official container)**

Baseline before editing: python3 /home/punisher/swe/pb/qwen_workflow.py test 271 lib/matplotlib/tests/test_offsetbox.py -> 271 passed, 1 skipped (Inkscape svg comparison). After fix: same command plus new test -> 272 passed, 1 skipped. Also ran lib/matplotlib/tests/test_tightlayout.py (34 passed, 10 skipped) and lib/matplotlib/tests/test_colorbar.py (69 passed, 1 skipped), both green.

**Notes**

No pre-existing failures encountered; workspace was clean before starting. The only skips are SVG image comparisons requiring Inkscape, which is not installed in the container. No upstream repository, git history, or gold patch were consulted.


## Screenshots

**271.png**

![271.png](271.png)

**271.1.png**

![271.1.png](271.1.png)

## Files in this folder

| File | What it is |
|---|---|
| [fix.diff](fix.diff) | the exact patch the editor produced |
| [official-report.json](official-report.json) | raw SWE-bench grading output |
| [changes.zip](changes.zip) | the changed files |
| [test-output.txt](test-output.txt) | every test run the agent made, with exit codes |
| [fix-only.patch](fix-only.patch) | source-only part of the patch |

<details><summary><b>Patch produced by the editor</b></summary>

```diff
diff --git a/lib/matplotlib/offsetbox.py b/lib/matplotlib/offsetbox.py
index 3a50654..059a6c8 100644
--- a/lib/matplotlib/offsetbox.py
+++ b/lib/matplotlib/offsetbox.py
@@ -166,10 +166,10 @@ def _get_aligned_offsets(hd_list, height, align="baseline"):
         descent = max(d for h, d in hd_list)
         height = height_descent + descent
         offsets = [0. for h, d in hd_list]
-    elif align in ["left", "top"]:
+    elif align in ["left", "bottom"]:
         descent = 0.
         offsets = [d for h, d in hd_list]
-    elif align in ["right", "bottom"]:
+    elif align in ["right", "top"]:
         descent = 0.
         offsets = [height - h + d for h, d in hd_list]
     elif align == "center":
diff --git a/lib/matplotlib/tests/test_offsetbox.py b/lib/matplotlib/tests/test_offsetbox.py
index 02756ff..2da64fb 100644
--- a/lib/matplotlib/tests/test_offsetbox.py
+++ b/lib/matplotlib/tests/test_offsetbox.py
@@ -13,7 +13,7 @@ from matplotlib.backend_bases import MouseButton, MouseEvent
 
 from matplotlib.offsetbox import (
     AnchoredOffsetbox, AnnotationBbox, AnchoredText, DrawingArea, OffsetBox,
-    OffsetImage, TextArea, _get_packed_offsets)
+    OffsetImage, TextArea, _get_aligned_offsets, _get_packed_offsets)
 
 
 @image_comparison(['offsetbox_clipping'], remove_text=True)
@@ -335,3 +335,22 @@ def test_arrowprops_copied():
                         arrowprops=arrowprops)
     assert ab.arrowprops is not ab
     assert arrowprops["relpos"] == (.3, .7)
+
+
+def test_hpacker_align_top_bottom_not_reversed():
+    # gh-24569: align="bottom" must anchor boxes at the bottom edge
+    # (offset equal to their descent), while align="top" anchors them at
+    # the top edge. The two options were swapped before the fix.
+    heights = [(20., 0.), (30., 5.)]
+    total_height = None  # defaults to max height (30)
+
+    height, descent, offsets = _get_aligned_offsets(heights, total_height,
+                                                    align="bottom")
+    assert height == 30.
+    assert offsets == [0., 5.]  # each offset equals its own descent
+
+    height, descent, offsets = _get_aligned_offsets(heights, total_height,
+                                                    align="top")
+    assert height == 30.
+    # shorter box sits at the top: offset = total - own height + descent
+    assert offsets == [10., 5.]
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[Bug]: `align` in `HPacker` is reversed
### Bug summary

For the `align` parameter in `HPacker`, the options `top` and `bottom` seems reversed

### Code for reproduction

```python
import matplotlib.pyplot as plt
from matplotlib.offsetbox import DrawingArea, HPacker, VPacker, AnchoredOffsetbox, TextArea
from matplotlib.patches import Rectangle

da1 = DrawingArea(10, 20)
rect1 = Rectangle((0, 0), 10, 20)
da1.add_artist(rect1)

da2 = DrawingArea(10, 30)
rect2 = Rectangle((0, 0), 10, 30)
da2.add_artist(rect2)

align = "bottom"

pack = HPacker(children=[da1, da2], pad=10, sep=10, align=align)
title = TextArea(f"align='{align}'")
pack = VPacker(children=[title, pack], sep=10, pad=10, align="center")

box = AnchoredOffsetbox(child=pack, loc="center")

_, ax = plt.subplots()
ax.add_artist(box)
```


### Actual outcome

![download](https://user-images.githubusercontent.com/23433306/200162888-702626bf-ad47-40e2-8751-7dffe91df85c.png)


### Expected outcome

![download](https://user-images.githubusercontent.com/23433306/200162908-e0e9dfd5-6f8b-4aac-975e-bb363d809c41.png)


### Additional information

_No response_

### Operating system

_No response_

### Matplotlib Version

3.6.2

### Matplotlib Backend

_No response_

### Python version

_No response_

### Jupyter version

_No response_

### Installation

_No response_
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
