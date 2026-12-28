<h1 align="center">Task 288 · <code>mwaskom__seaborn-3069</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 94/94 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `mwaskom/seaborn` @ `54cab15bda` |
| **Project version** | 0.12 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T13:07:17Z
FINISH   2026-12-28T13:15:02Z
ELAPSED  7m 44s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **94/94** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `tests/_core/test_plot.py::TestScaling::test_nominal_x_axis_tweaks`
- ✅ `tests/_core/test_plot.py::TestScaling::test_nominal_y_axis_tweaks`

</details>

<details><summary><b>Regression tests</b> — 94 passed, 0 failed</summary>

- ✅ `tests/_core/test_plot.py::TestInit::test_empty`
- ✅ `tests/_core/test_plot.py::TestInit::test_data_only`
- ✅ `tests/_core/test_plot.py::TestInit::test_df_and_named_variables`
- ✅ `tests/_core/test_plot.py::TestInit::test_df_and_mixed_variables`
- ✅ `tests/_core/test_plot.py::TestInit::test_vector_variables_only`
- ✅ `tests/_core/test_plot.py::TestInit::test_vector_variables_no_index`
- ✅ `tests/_core/test_plot.py::TestInit::test_data_only_named`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_data`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_xy[x]`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_and_named_xy[y]`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_data_x_y`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_x_y`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_data_x`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_x`
- ✅ `tests/_core/test_plot.py::TestInit::test_positional_too_many`
- ✅ `tests/_core/test_plot.py::TestInit::test_unknown_keywords`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_stat_nondefault`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_variable_list`
- ✅ `tests/_core/test_plot.py::TestLayerAddition::test_type_checks`
- ✅ `tests/_core/test_plot.py::TestScaling::test_faceted_log_scale`
- ✅ `tests/_core/test_plot.py::TestScaling::test_paired_single_log_scale`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_matplotlib_object_creation`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_empty`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_default`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_params`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_theme_error`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_methods_clone`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_default_is_no_pyplot`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_with_pyplot`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_show`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_png_repr`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_save`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_layout_size`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_type_check`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_axes_with_subplots_error`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_on_disables_layout_algo`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_axis_labels_from_constructor`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_limits`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_labels_axis`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_labels_facets`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_title_single`
- ✅ `tests/_core/test_plot.py::TestPlotting::test_title_facet_function`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d[row]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_as_vector[row]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d[col]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_as_vector[col]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[subset]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[col-expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_1d_with_order[row-expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[expand]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d_with_order[reverse]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_2d`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_layout_algo[tight]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_layout_algo[constrained]`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_axis_sharing`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_col_wrapping`
- ✅ `tests/_core/test_plot.py::TestFacetInterface::test_row_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_all_numeric[list]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_all_numeric[Index]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_variable_key_raises`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_dimension[x]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_single_dimension[y]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_non_cross`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_list_of_vectors`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_with_no_variables`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_with_facets`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_facet_overlap[variables0]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_facet_overlap[variables1]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_wrap_overlap[variables0]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_error_on_wrap_overlap[variables1]`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_axis_sharing`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_axis_sharing_with_facets`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_x_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_y_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_non_cross_wrapping`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_cross_mismatched_lengths`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_two_variables_single_order_error`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_limits`
- ✅ `tests/_core/test_plot.py::TestPairInterface::test_labels`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_single_subplot`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column[facet_kws0-pair_kws0]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column[facet_kws1-pair_kws1]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row[facet_kws0-pair_kws0]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row[facet_kws1-pair_kws1]`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column_wrapped`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_row_wrapped`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_1d_column_wrapped_non_cross`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_2d`
- ✅ `tests/_core/test_plot.py::TestLabelVisibility::test_2d_unshared`
- ✅ `tests/_core/test_plot.py::TestDefaultObject::test_default_repr`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `seaborn/_core/plot.py` | +15 | −1 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

In the objects interface, a Nominal (categorical) scale on a coordinate axis was rendered like a normal numeric scale: limits used matplotlib's default margin logic, the theme grid was drawn on that axis, and a y axis was not inverted. Classic categorical plots instead extend the axis to +/- 0.5 around the outer ticks, disable the grid on the categorical axis, and invert the y axis. The request is for so.Nominal scales, including inferred ones, to be drawn the same way.

**Solution**

seaborn/_core/plot.py: imported Nominal alongside Scale and, in Plotter._finalize_figure, for each subplot axis whose variable is mapped by a Nominal scale, disabled that axis' grid and set the limits to (-.5, n - .5) with auto=None for x and the inverted (n - .5, -.5) for y, where n is the number of ticks on that axis, matching seaborn/categorical.py's adjust_cat_axis. The block runs before the existing p._limits handling so explicit .limit() calls still win, and it is skipped when the axis has no ticks.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 288 "tests/_core/test_plot.py tests/_core/test_scales.py" -> 74 failed, 176 passed, 6 xfailed. After the fix, same command -> 74 failed, 176 passed, 6 xfailed (identical). All 74 failures are pre-existing and environmental: every plot built in this container fails in Plotter._setup_split_generator at pd.option_context("mode.use_inf_as_null", True) with a pandas OptionError, so no test that renders a figure can run here. tests/_core/test_scales.py passes fully before and after.

**Notes**

No regression test was added: any new test that renders a plot would hit the same pre-existing pandas option failure in this container and could not be verified there. The behavior was instead checked with an ad-hoc throwaway script (not the project test suite) that stubbed pd.option_context: a Nominal x axis gave xlim (-0.5, 2.5) with its grid off while the numeric y axis kept margins and its grid, a Nominal y axis gave the inverted ylim (2.5, -0.5) with grid off, and a fully numeric plot was unchanged. git status --porcelain was clean at start; nothing was committed.


## Screenshots

**288.png**

![288.png](288.png)

**288.1.png**

![288.1.png](288.1.png)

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
diff --git a/seaborn/_core/plot.py b/seaborn/_core/plot.py
index 4f0290a..7cec1a7 100644
--- a/seaborn/_core/plot.py
+++ b/seaborn/_core/plot.py
@@ -25,7 +25,7 @@ from seaborn._marks.base import Mark
 from seaborn._stats.base import Stat
 from seaborn._core.data import PlotData
 from seaborn._core.moves import Move
-from seaborn._core.scales import Scale
+from seaborn._core.scales import Scale, Nominal
 from seaborn._core.subplots import Subplots
 from seaborn._core.groupby import GroupBy
 from seaborn._core.properties import PROPERTIES, Property
@@ -1632,6 +1632,20 @@ class Plotter:
             for axis in "xy":
                 axis_key = sub[axis]
 
+                # Nominal scales draw like the categorical axis in classic seaborn:
+                # no grid, limits at +/- .5 around the outer ticks, inverted y axis
+                if axis_key is not None and isinstance(
+                    self._scales.get(axis_key), Nominal
+                ):
+                    axis_obj = getattr(ax, f"{axis}axis")
+                    axis_obj.grid(False)
+                    n = len(getattr(ax, f"get_{axis}ticks")())
+                    if n:
+                        if axis == "x":
+                            ax.set_xlim(-.5, n - .5, auto=None)
+                        else:
+                            ax.set_ylim(n - .5, -.5, auto=None)
+
                 # Axis limits
                 if axis_key in p._limits:
                     convert_units = getattr(ax, f"{axis}axis").convert_units
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
Nominal scale should be drawn the same way as categorical scales
Three distinctive things happen on the categorical axis in seaborn's categorical plots:

1. The scale is drawn to +/- 0.5 from the first and last tick, rather than using the normal margin logic
2. A grid is not shown, even when it otherwise would be with the active style
3. If on the y axis, the axis is inverted

It probably makes sense to have `so.Nominal` scales (including inferred ones) do this too. Some comments on implementation:

1. This is actually trickier than you'd think; I may have posted an issue over in matplotlib about this at one point, or just discussed on their gitter. I believe the suggested approach is to add an invisible artist with sticky edges and set the margin to 0. Feels like a hack! I might have looked into setting the sticky edges _on the spine artist_ at one point?

2. Probably straightforward to do in `Plotter._finalize_figure`. Always a good idea? How do we defer to the theme if the user wants to force a grid? Should the grid be something that is set in the scale object itself

3. Probably straightforward to implement but I am not exactly sure where would be best.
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
