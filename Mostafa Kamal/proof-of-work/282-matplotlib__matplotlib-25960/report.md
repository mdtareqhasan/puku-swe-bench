<h1 align="center">Task 282 · <code>matplotlib__matplotlib-25960</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 137/137 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `1d0d255b79` |
| **Project version** | 3.7 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T11:53:24Z
FINISH   2026-12-28T12:01:19Z
ELAPSED  7m 54s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **137/137** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigures_wspace_hspace`

</details>

<details><summary><b>Regression tests</b> — 137 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_figure.py::test_align_labels[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_align_labels_stray_axes`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_label`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fignum_exists`
- ✅ `lib/matplotlib/tests/test_figure.py::test_clf_keyword`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_legend[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_legend[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_gca`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_subplot_subclass`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_subplot_invalid`
- ✅ `lib/matplotlib/tests/test_figure.py::test_suptitle[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_suptitle[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_suptitle_fontproperties`
- ✅ `lib/matplotlib/tests/test_figure.py::test_suptitle_subfigures`
- ✅ `lib/matplotlib/tests/test_figure.py::test_get_suptitle_supxlabel_supylabel`
- ✅ `lib/matplotlib/tests/test_figure.py::test_alpha[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_too_many_figures`
- ✅ `lib/matplotlib/tests/test_figure.py::test_iterability_axes_argument`
- ✅ `lib/matplotlib/tests/test_figure.py::test_set_fig_size`
- ✅ `lib/matplotlib/tests/test_figure.py::test_axes_remove`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figaspect`
- ✅ `lib/matplotlib/tests/test_figure.py::test_autofmt_xdate[both]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_autofmt_xdate[major]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_autofmt_xdate[minor]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_change_dpi`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_figure_size[1-nan]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_figure_size[-1-1]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_figure_size[inf-1]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_figure_add_axes`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subplots_shareax_loglabels`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_warns`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_backend`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_pixel_ratio[Agg]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_pixel_ratio[Cairo]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_preserve_layout_engine`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_locate_colorbar`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_transparent[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_repr`
- ✅ `lib/matplotlib/tests/test_figure.py::test_valid_layouts`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_layouts`
- ✅ `lib/matplotlib/tests/test_figure.py::test_tightlayout_autolayout_deconflict[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_layout_change_warning[constrained]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_layout_change_warning[compressed]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_artist[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_artist[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fspath[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fspath[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fspath[ps]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fspath[eps]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_fspath[svg]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_tightbbox`
- ✅ `lib/matplotlib/tests/test_figure.py::test_axes_removal`
- ✅ `lib/matplotlib/tests/test_figure.py::test_removed_axis`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_clear[clear]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_clear[clf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_clf_not_redefined`
- ✅ `lib/matplotlib/tests/test_figure.py::test_picking_does_not_stale`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_subplot_twotuple`
- ✅ `lib/matplotlib/tests/test_figure.py::test_animated_with_canvas_change[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_animated_with_canvas_change[eps]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_animated_with_canvas_change[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_basic[x0-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_basic[x1-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_basic[x2-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_basic[x3-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_all_nested[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested_tuple[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested_width_ratios`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested_height_ratios`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x0-None-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x1-SKIP-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x2-0-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x3-None-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x4-SKIP-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_empty[x5-0-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_fail_list_of_str`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_subplot_kw[subplot_kw0-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_subplot_kw[subplot_kw1-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_subplot_kw[None-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_per_subplot_kw[BC-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_per_subplot_kw[multi_value1-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_string_parser`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_per_subplot_kw_expander`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_extra_per_subplot_kw`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_single_str_input[AAA\nBBB-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_single_str_input[\nAAA\nBBB\n-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_single_str_input[ABC\nDEF-png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_fail[x0-(?m)we`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_fail[x1-There`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_fail[AAA\nc\nBBB-All`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_fail[x3-All`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_hashable_keys[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[abc]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[cab]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[bca]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[cba]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[acb]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_user_order[bac]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested_user_order`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_share_all`
- ✅ `lib/matplotlib/tests/test_figure.py::test_reused_gridspec`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_tightbbox`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_dpi`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_ss[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_double[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_spanning`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_ticks`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_scatter_size[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_subfigure_pdf`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_subplot_kwargs`
- ✅ `lib/matplotlib/tests/test_figure.py::test_add_axes_kwargs`
- ✅ `lib/matplotlib/tests/test_figure.py::test_ginput`
- ✅ `lib/matplotlib/tests/test_figure.py::test_waitforbuttonpress`
- ✅ `lib/matplotlib/tests/test_figure.py::test_kwargs_pass`
- ✅ `lib/matplotlib/tests/test_figure.py::test_rcparams[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_deepcopy`
- ✅ `lib/matplotlib/tests/test_figure.py::test_unpickle_with_device_pixel_ratio`
- ✅ `lib/matplotlib/tests/test_figure.py::test_gridspec_no_mutate_input`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[eps]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[pdf]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[ps]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[svg]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata[svgz]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[jpeg]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[jpg]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[tif]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[tiff]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[webp]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[raw]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_savefig_metadata_error[rgba]`
- ✅ `lib/matplotlib/tests/test_figure.py::test_get_constrained_layout_pads`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/figure.py` | +32 | −4 |
| `lib/matplotlib/tests/test_figure.py` | +24 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Figure.subfigures() forwards wspace/hspace to the GridSpec it creates, but SubFigure._redo_transform_rel_fig() computed each subfigure's bounding box purely from the gridspec width/height ratios, ignoring the gridspec spacing entirely. As a result every subfigure got an equal cell and the requested spacing had no visible effect.

**Solution**

lib/matplotlib/figure.py: SubFigure._redo_transform_rel_fig() now computes cell positions with the same spacing arithmetic as GridSpec.get_grid_positions (cell size = total / (n + space*(n-1)), separator = space * cell size), using the wspace/hspace explicitly set on the gridspec (wspace/hspace on GridSpec, _wspace/_hspace on GridSpecFromSubplotSpec; unset means 0 so existing layout is unchanged). Span/offset come from the accumulated cell boundaries. lib/matplotlib/tests/test_figure.py: added test_subfigure_wspace_hspace regression test asserting zero spacing gives touching subfigures and non-zero spacing gives a gap equal to space * average cell width/height.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 282 lib/matplotlib/tests/test_figure.py -> 137 passed, 7 skipped. After fix: same plus lib/matplotlib/tests/test_gridspec.py -> 142 passed, 7 skipped (includes new regression test). Also ran lib/matplotlib/tests/test_constrainedlayout.py and lib/matplotlib/tests/test_tightlayout.py -> 81 passed, 10 skipped.

**Notes**

An intermediate version using gs.get_subplot_params(self.figure) broke test_subfigure_spanning and image comparisons, because subfigures must not inherit the parent's default subplot margins/spacings; the final version only applies spacing explicitly set on the gridspec. No pre-existing failures. Skips are pre-existing (Inkscape/SVG unavailable).


## Screenshots

**282.png**

![282.png](282.png)

**282.1.png**

![282.1.png](282.1.png)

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
diff --git a/lib/matplotlib/figure.py b/lib/matplotlib/figure.py
index dab2bc4..fc0f2ca 100644
--- a/lib/matplotlib/figure.py
+++ b/lib/matplotlib/figure.py
@@ -2274,12 +2274,40 @@ class SubFigure(FigureBase):
             return
         # need to figure out *where* this subplotspec is.
         gs = self._subplotspec.get_gridspec()
+        nrows, ncols = gs.get_geometry()
         wr = np.asarray(gs.get_width_ratios())
         hr = np.asarray(gs.get_height_ratios())
-        dx = wr[self._subplotspec.colspan].sum() / wr.sum()
-        dy = hr[self._subplotspec.rowspan].sum() / hr.sum()
-        x0 = wr[:self._subplotspec.colspan.start].sum() / wr.sum()
-        y0 = 1 - hr[:self._subplotspec.rowspan.stop].sum() / hr.sum()
+        # Only spacing that was explicitly set on the gridspec is applied here;
+        # the subfigure grid spans the whole parent (sub)figure, so the
+        # margins and default spacings of the parent's subplot parameters are
+        # irrelevant.
+        wspace = getattr(gs, "wspace", None)
+        if wspace is None:
+            wspace = getattr(gs, "_wspace", None)
+        hspace = getattr(gs, "hspace", None)
+        if hspace is None:
+            hspace = getattr(gs, "_hspace", None)
+        wspace = wspace or 0
+        hspace = hspace or 0
+
+        # The subfigure grid spans the whole parent (sub)figure, so only the
+        # spacing between the cells has to be taken into account here.
+        cell_w = 1 / (ncols + wspace * (ncols - 1))
+        sep_w = wspace * cell_w
+        cell_widths = wr * (cell_w * ncols / wr.sum())
+        cell_ws = np.cumsum(np.column_stack(
+            [[0] + [sep_w] * (ncols - 1), cell_widths]).flat)
+
+        cell_h = 1 / (nrows + hspace * (nrows - 1))
+        sep_h = hspace * cell_h
+        cell_heights = hr * (cell_h * nrows / hr.sum())
+        cell_hs = np.cumsum(np.column_stack(
+            [[0] + [sep_h] * (nrows - 1), cell_heights]).flat)
+
+        x0 = cell_ws[2 * self._subplotspec.colspan.start]
+        dx = cell_ws[2 * self._subplotspec.colspan.stop - 1] - x0
+        y0 = 1 - cell_hs[2 * self._subplotspec.rowspan.stop - 1]
+        dy = 1 - cell_hs[2 * self._subplotspec.rowspan.start] - y0
         if self.bbox_relative is None:
             self.bbox_relative = Bbox.from_bounds(x0, y0, dx, dy)
         else:
diff --git a/lib/matplotlib/tests/test_figure.py b/lib/matplotlib/tests/test_figure.py
index 474331b..6033afa 100644
--- a/lib/matplotlib/tests/test_figure.py
+++ b/lib/matplotlib/tests/test_figure.py
@@ -1394,6 +1394,30 @@ def test_subfigure_spanning():
     fig.draw_without_rendering()
 
 
+def test_subfigure_wspace_hspace():
+    # wspace/hspace must actually separate the subfigures.
+    fig = plt.figure(figsize=(6.4, 4.8), dpi=100)
+    no_space = fig.subfigures(2, 2, wspace=0, hspace=0)
+    np.testing.assert_allclose(no_space[0, 0].bbox.max[0],
+                               no_space[0, 1].bbox.min[0])
+    np.testing.assert_allclose(no_space[0, 0].bbox.min[1],
+                               no_space[1, 0].bbox.max[1])
+
+    spaced = fig.subfigures(2, 2, wspace=0.5, hspace=0.5)
+    assert spaced[0, 0].bbox.max[0] < spaced[0, 1].bbox.min[0]
+    assert spaced[0, 0].bbox.min[1] > spaced[1, 0].bbox.max[1]
+
+    # The spacing is a fraction of the average subfigure width/height.
+    w = fig.bbox.width
+    h = fig.bbox.height
+    cell_w = w / (2 + 0.5)
+    cell_h = h / (2 + 0.5)
+    np.testing.assert_allclose(spaced[0, 1].bbox.min[0],
+                               spaced[0, 0].bbox.max[0] + 0.5 * cell_w)
+    np.testing.assert_allclose(spaced[1, 0].bbox.max[1],
+                               spaced[0, 0].bbox.min[1] - 0.5 * cell_h)
+
+
 @mpl.style.context('mpl20')
 def test_subfigure_ticks():
     # This tests a tick-spacing error that only seems applicable
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[Bug]: wspace and hspace in subfigures not working
### Bug summary

`wspace` and `hspace` in `Figure.subfigures` do nothing.

### Code for reproduction

```python
import matplotlib.pyplot as plt

figs = plt.figure().subfigures(2, 2, wspace=0, hspace=0)
for fig in figs.flat:
    fig.subplots().plot([1, 2])
plt.show()
```


### Actual outcome

Same figure independently of the values of hspace and wspace.

### Expected outcome

https://github.com/matplotlib/matplotlib/blob/b3bd929cf07ea35479fded8f739126ccc39edd6d/lib/matplotlib/figure.py#L1550-L1554

### Additional information

_No response_

### Operating system

OS/X

### Matplotlib Version

3.7.1

### Matplotlib Backend

MacOSX

### Python version

Python 3.10.9

### Jupyter version

_No response_

### Installation

conda
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `opus-4.8`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [x] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
