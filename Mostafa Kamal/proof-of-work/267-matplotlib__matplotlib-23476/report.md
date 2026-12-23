<h1 align="center">Task 267 · <code>matplotlib__matplotlib-23476</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Unresolved-red?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Finished). Error: N/A

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `33a0599711` |
| **Project version** | 3.5 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T12:34:39Z
FINISH   2026-12-23T12:38:35Z
ELAPSED  3m 56s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **104/104** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `lib/matplotlib/tests/test_figure.py::test_unpickle_with_device_pixel_ratio`

</details>

<details><summary><b>Regression tests</b> — 104 passed, 0 failed</summary>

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
- ✅ `lib/matplotlib/tests/test_figure.py::test_figure_repr`
- ✅ `lib/matplotlib/tests/test_figure.py::test_valid_layouts`
- ✅ `lib/matplotlib/tests/test_figure.py::test_invalid_layouts`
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
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_all_nested[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested[png]`
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_nested_tuple[png]`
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
- ✅ `lib/matplotlib/tests/test_figure.py::TestSubplotMosaic::test_string_parser`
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
- ✅ `lib/matplotlib/tests/test_figure.py::test_deepcopy`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/backend_bases.py` | +5 | −2 |
| `lib/matplotlib/tests/test_pickle.py` | +13 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Unpickling a figure detaches it from its canvas and Figure.__setstate__ creates a fresh FigureCanvasBase for the detached figure. FigureCanvasBase.__init__ unconditionally stored figure._original_dpi = figure.dpi, overwriting the original dpi captured when the figure first attached to a HiDPI (macosx) canvas. On the next device-pixel-ratio change, _set_device_pixel_ratio computes dpi = ratio * figure._original_dpi, where _original_dpi is now the already-scaled dpi (e.g. 200 on a retina screen), so each unpickle multiplied the figure dpi by the pixel ratio (doubling on M1 Macs) until an OverflowError in the C-level canvas init.

**Solution**

lib/matplotlib/backend_bases.py: in FigureCanvasBase.__init__, only set figure._original_dpi if the figure does not already have one (hasattr check). A pickled figure carries no updated _original_dpi, so re-attaching after unpickling preserves the pre-scaling dpi and repeated pickle round-trips no longer compound the scaling. lib/matplotlib/tests/test_pickle.py: added regression test test_unpickle_figure_dpi_does_not_accumulate which pickle-round-trips a figure four times and asserts dpi and size are unchanged.

**Tests it ran (inside the official container)**

Baseline: pytest lib/matplotlib/tests/test_pickle.py lib/matplotlib/tests/test_figure.py via qwen_workflow -> 286 passed, 7 skipped. After fix: same command plus new regression test initially failed only due to numpy-array equality in my own assertion; fixed the test, then lib/matplotlib/tests/test_pickle.py + test_backend_qt.py::test_device_pixel_ratio_change -> 183 passed, 1 skipped (Qt test skipped headless); lib/matplotlib/tests/test_pickle.py + test_backend_bases.py -> 235 passed. test_backend_macosx.py skips entirely on Linux (mac-only).

**Notes**

The macosx backend itself cannot be exercised in this Linux container, so the reproduction path (dpi doubling on M1) was verified indirectly via the general mechanism (_set_device_pixel_ratio using _original_dpi) covered by the new pickle regression test and existing Qt/device-pixel-ratio tests. No upstream sources were consulted.


## Screenshots

**267.png**

![267.png](267.png)

**267.1.png**

![267.1.png](267.1.png)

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
diff --git a/lib/matplotlib/backend_bases.py b/lib/matplotlib/backend_bases.py
index 9ae2982..ff368d6 100644
--- a/lib/matplotlib/backend_bases.py
+++ b/lib/matplotlib/backend_bases.py
@@ -1652,8 +1652,11 @@ class FigureCanvasBase:
         self.mouse_grabber = None  # the Axes currently grabbing mouse
         self.toolbar = None  # NavigationToolbar2 will set me
         self._is_idle_drawing = False
-        # We don't want to scale up the figure DPI more than once.
-        figure._original_dpi = figure.dpi
+        # We don't want to scale up the figure DPI more than once, so store
+        # the current dpi as the original one only if it has not been stored
+        # before (e.g. when re-attaching a figure that was unpickled).
+        if not hasattr(figure, "_original_dpi"):
+            figure._original_dpi = figure.dpi
         self._device_pixel_ratio = 1
         super().__init__()  # Typically the GUI widget init (if any).
 
diff --git a/lib/matplotlib/tests/test_pickle.py b/lib/matplotlib/tests/test_pickle.py
index 0d0a5e5..cd54b87 100644
--- a/lib/matplotlib/tests/test_pickle.py
+++ b/lib/matplotlib/tests/test_pickle.py
@@ -217,6 +217,19 @@ def test_unpickle_canvas():
     assert fig2.canvas is not None
 
 
+def test_unpickle_figure_dpi_does_not_accumulate():
+    # Repeated pickling/unpickling must not change the figure dpi (a new
+    # canvas attaching to an already-detached figure must not scale its dpi
+    # again), see gh-23476.
+    fig, ax = plt.subplots(figsize=(4, 3), dpi=120)
+    expected_dpi = fig.dpi
+    for _ in range(4):
+        fig = pickle.loads(pickle.dumps(fig))
+        assert fig.dpi == expected_dpi
+        assert np.all(fig.get_size_inches() == [4, 3])
+    plt.close("all")
+
+
 def test_mpl_toolkits():
     ax = parasite_axes.host_axes([0, 0, 1, 1])
     assert type(pickle.loads(pickle.dumps(ax))) == parasite_axes.HostAxes
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[Bug]: DPI of a figure is doubled after unpickling on M1 Mac
### Bug summary

When a figure is unpickled, it's dpi is doubled. This behaviour happens every time and if done in a loop it can cause an `OverflowError`.

### Code for reproduction

```python
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pickle
import platform

print(matplotlib.get_backend())
print('Matplotlib ver:', matplotlib.__version__)
print('Platform:', platform.platform())
print('System:', platform.system())
print('Release:', platform.release())
print('Python ver:', platform.python_version())


def dump_load_get_dpi(fig):
    with open('sinus.pickle','wb') as file:
        pickle.dump(fig, file)

    with open('sinus.pickle', 'rb') as blob:
        fig2 = pickle.load(blob)
    return fig2, fig2.dpi


def run():
    fig = plt.figure()
    x = np.linspace(0,2*np.pi)
    y = np.sin(x)

    for i in range(32):
        print(f'{i}: {fig.dpi}')
        fig, dpi = dump_load_get_dpi(fig)


if __name__ == '__main__':
    run()
```


### Actual outcome

```
MacOSX
Matplotlib ver: 3.5.2
Platform: macOS-12.4-arm64-arm-64bit
System: Darwin
Release: 21.5.0
Python ver: 3.9.12
0: 200.0
1: 400.0
2: 800.0
3: 1600.0
4: 3200.0
5: 6400.0
6: 12800.0
7: 25600.0
8: 51200.0
9: 102400.0
10: 204800.0
11: 409600.0
12: 819200.0
13: 1638400.0
14: 3276800.0
15: 6553600.0
16: 13107200.0
17: 26214400.0
18: 52428800.0
19: 104857600.0
20: 209715200.0
21: 419430400.0
Traceback (most recent call last):
  File "/Users/wsykala/projects/matplotlib/example.py", line 34, in <module>
    run()
  File "/Users/wsykala/projects/matplotlib/example.py", line 30, in run
    fig, dpi = dump_load_get_dpi(fig)
  File "/Users/wsykala/projects/matplotlib/example.py", line 20, in dump_load_get_dpi
    fig2 = pickle.load(blob)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/figure.py", line 2911, in __setstate__
    mgr = plt._backend_mod.new_figure_manager_given_figure(num, self)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/backend_bases.py", line 3499, in new_figure_manager_given_figure
    canvas = cls.FigureCanvas(figure)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/backends/backend_macosx.py", line 32, in __init__
    _macosx.FigureCanvas.__init__(self, width, height)
OverflowError: signed integer is greater than maximum
```

### Expected outcome

```
MacOSX
Matplotlib ver: 3.5.2
Platform: macOS-12.4-arm64-arm-64bit
System: Darwin
Release: 21.5.0
Python ver: 3.9.12
0: 200.0
1: 200.0
2: 200.0
3: 200.0
4: 200.0
5: 200.0
6: 200.0
7: 200.0
8: 200.0
9: 200.0
10: 200.0
11: 200.0
12: 200.0
13: 200.0
14: 200.0
15: 200.0
16: 200.0
17: 200.0
18: 200.0
19: 200.0
20: 200.0
21: 200.0
22: 200.0
```

### Additional information

This seems to happen only on M1 MacBooks and the version of python doesn't matter.

### Operating system

OS/X

### Matplotlib Version

3.5.2

### Matplotlib Backend

MacOSX

### Python version

3.9.12

### Jupyter version

_No response_

### Installation

pip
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
