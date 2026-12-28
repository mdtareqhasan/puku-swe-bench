<h1 align="center">Task 274 · <code>matplotlib__matplotlib-24870</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Unresolved-red?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Finished). Error: N/A

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `6091437be9` |
| **Project version** | 3.6 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T10:12:24Z
FINISH   2026-12-28T10:16:19Z
ELAPSED  3m 54s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **65/65** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `lib/matplotlib/tests/test_contour.py::test_bool_autolevel`

</details>

<details><summary><b>Regression tests</b> — 65 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_1d_valid`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_2d_valid`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args0-Length`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args1-Length`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args2-Number`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args3-Number`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args4-Shapes`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args5-Shapes`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args6-Inputs`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args7-Input`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args8-Input`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_shape_error[args9-Input`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_empty_levels`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_Nlevels`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_badlevel_fmt`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_uniform_z`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_manual_labels[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_manual_labels[pdf]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_given_colors_levels_and_extends[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_datetime_axis[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_labels[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_corner_mask[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contourf_decreasing_levels`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contourf_symmetric_locator`
- ✅ `lib/matplotlib/tests/test_contour.py::test_circular_contour_warning`
- ✅ `lib/matplotlib/tests/test_contour.py::test_clabel_zorder[True-123-1234]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_clabel_zorder[False-123-1234]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_clabel_zorder[True-123-None]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_clabel_zorder[False-123-None]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contourf_log_extension[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_addlines[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_uneven[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_linewidth[1.23-None-None-1.23]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_linewidth[1.23-4.24-None-4.24]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_linewidth[1.23-4.24-5.02-5.02]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_label_nonagg`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_closed_line_loop[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_quadcontourset_reuse`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_manual[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_line_start_on_corner_edge[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_find_nearest_contour`
- ✅ `lib/matplotlib/tests/test_contour.py::test_find_nearest_contour_no_filled`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_autolabel_beyond_powerlimits`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contourf_legend_elements`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_legend_elements`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_name[mpl2005-Mpl2005ContourGenerator]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_name[mpl2014-Mpl2014ContourGenerator]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_name[serial-SerialContourGenerator]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_name[threaded-ThreadedContourGenerator]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_name[invalid-None]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_supports_corner_mask[mpl2005]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_supports_corner_mask[mpl2014]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_supports_corner_mask[serial]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_algorithm_supports_corner_mask[threaded]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_all_algorithms[png]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_subfigure_clabel`
- ✅ `lib/matplotlib/tests/test_contour.py::test_linestyles[solid]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_linestyles[dashed]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_linestyles[dashdot]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_linestyles[dotted]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_negative_linestyles[solid]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_negative_linestyles[dashed]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_negative_linestyles[dashdot]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_negative_linestyles[dotted]`
- ✅ `lib/matplotlib/tests/test_contour.py::test_contour_remove`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/contour.py` | +9 | −1 |
| `lib/matplotlib/tests/test_contour.py` | +15 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

contour()/contourf() cast z to float64 before inspecting it, so default level generation always used 7 auto levels. For a boolean 2D array those levels collapse onto the same False/True boundary, producing stacked contour lines. The requested behavior is to auto-detect boolean z input and default to the single level 0.5.

**Solution**

lib/matplotlib/contour.py: ContourSet.__init__ initializes self._boolean_z = False; QuadContourSet._contour_args records the original z dtype (before float conversion) for both the z-only and (x, y, z) signatures; _process_contour_level_args uses levels [0.5] instead of 7 when no levels were given, z is boolean and the set is not filled. Explicit levels, positional levels and non-boolean data are unchanged. lib/matplotlib/tests/test_contour.py: added test_contour_bool_autolevels covering z-only, x/y/z, explicit levels and float-cast input.

**Tests it ran (inside the official container)**

python3 /home/punisher/swe/pb/qwen_workflow.py test 274 "lib/matplotlib/tests/test_contour.py" — baseline: 65 passed, 1 skipped. After the fix with the new regression test: 66 passed, 1 skipped.

**Notes**

The first run of the new test failed because my test passed x/y with swapped lengths (test bug, not a source bug); corrected and re-run green. One SVG-comparison test is skipped because Inkscape is not installed (pre-existing). Filled contours intentionally keep default auto levels.


## Screenshots

**274.png**

![274.png](274.png)

**274.1.png**

![274.1.png](274.1.png)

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
diff --git a/lib/matplotlib/contour.py b/lib/matplotlib/contour.py
index 144eade..d0f8773 100644
--- a/lib/matplotlib/contour.py
+++ b/lib/matplotlib/contour.py
@@ -740,6 +740,7 @@ class ContourSet(cm.ScalarMappable, ContourLabeler):
 
         self.nchunk = nchunk
         self.locator = locator
+        self._boolean_z = False
         if (isinstance(norm, mcolors.LogNorm)
                 or isinstance(self.locator, ticker.LogLocator)):
             self.logscale = True
@@ -1123,7 +1124,12 @@ class ContourSet(cm.ScalarMappable, ContourLabeler):
         """
         if self.levels is None:
             if len(args) == 0:
-                levels_arg = 7  # Default, hard-wired.
+                if self._boolean_z and not self.filled:
+                    # The only meaningful level for boolean data is the
+                    # boundary between False and True.
+                    levels_arg = [0.5]
+                else:
+                    levels_arg = 7  # Default, hard-wired.
             else:
                 levels_arg = args[0]
         else:
@@ -1447,10 +1453,12 @@ class QuadContourSet(ContourSet):
             fn = 'contour'
         nargs = len(args)
         if nargs <= 2:
+            self._boolean_z = np.asarray(args[0]).dtype == bool
             z = ma.asarray(args[0], dtype=np.float64)
             x, y = self._initialize_x_y(z)
             args = args[1:]
         elif nargs <= 4:
+            self._boolean_z = np.asarray(args[2]).dtype == bool
             x, y, z = self._check_xyz(args[:3], kwargs)
             args = args[3:]
         else:
diff --git a/lib/matplotlib/tests/test_contour.py b/lib/matplotlib/tests/test_contour.py
index e42206b..b8e8725 100644
--- a/lib/matplotlib/tests/test_contour.py
+++ b/lib/matplotlib/tests/test_contour.py
@@ -84,6 +84,21 @@ def test_contour_Nlevels():
     assert (cs1.levels == cs2.levels).all()
 
 
+
+def test_contour_bool_autolevels():
+    # Boolean input should default to the boundary between False and True.
+    z = (np.arange(12).reshape((3, 4)) % 2).astype(bool)
+    fig, ax = plt.subplots()
+    cs = ax.contour(z)
+    assert cs.levels.tolist() == [0.5]
+    cs = ax.contour(np.arange(4), np.arange(3), z)
+    assert cs.levels.tolist() == [0.5]
+    # Explicit levels and non-boolean input must be unaffected.
+    cs = ax.contour(z, levels=[0.25, 0.75])
+    assert cs.levels.tolist() == [0.25, 0.75]
+    cs = ax.contour(z.astype(float))
+    assert len(cs.levels) > 1
+
 def test_contour_badlevel_fmt():
     # Test edge case from https://github.com/matplotlib/matplotlib/issues/9742
     # User supplied fmt for each level as a dictionary, but Matplotlib changed
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[ENH]: Auto-detect bool arrays passed to contour()?
### Problem

I find myself fairly regularly calling
```python
plt.contour(boolean_2d_array, levels=[.5], ...)
```
to draw the boundary line between True and False regions on a boolean 2d array.  Without `levels=[.5]`, one gets the default 8 levels which go at 0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05 resulting in all the contour lines being drawn on top of one another; but clearly(?), for boolean inputs, the only choice that makes sense is to have a single level at 0.5 (or rather, anywhere between 0 and 1).
```python
from pylab import *
ii, jj = np.ogrid[:100, :100]; im = (ii+jj) % 20 < 10; subplot(121).contour(im); subplot(122).contour(im, levels=[.5])
```
![test](https://user-images.githubusercontent.com/1322974/199115826-8746ebbc-e469-48fa-a7f0-d302750018b5.png)


### Proposed solution

Autodetect boolean inputs to contour, and default levels to [0.5] in that case.

I guess the closest similar kind of autodetection in the library is for imshow, which auto-switches between 0-1 float RGBA arrays and 0-255 uint8 RGBA arrays (when given a 3D array as input).

Thoughts?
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
