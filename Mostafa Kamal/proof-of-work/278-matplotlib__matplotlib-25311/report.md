<h1 align="center">Task 278 · <code>matplotlib__matplotlib-25311</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 181/181 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `430fb1db88` |
| **Project version** | 3.7 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T10:53:57Z
FINISH   2026-12-28T11:06:43Z
ELAPSED  12m 46s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **181/181** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_pickle.py::test_complete[png]`

</details>

<details><summary><b>Regression tests</b> — 181 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_pickle.py::test_simple`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_gcf`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_no_pyplot`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_renderer`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_image`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_polar`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_transform`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_rrulewrapper`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_shared`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_inset_and_secondary`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap0]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap1]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap2]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap3]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap4]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap5]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap6]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap7]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap8]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap9]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap10]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap11]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap12]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap13]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap14]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap15]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap16]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap17]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap18]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap19]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap20]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap21]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap22]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap23]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap24]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap25]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap26]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap27]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap28]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap29]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap30]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap31]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap32]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap33]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap34]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap35]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap36]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap37]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap38]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap39]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap40]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap41]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap42]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap43]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap44]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap45]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap46]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap47]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap48]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap49]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap50]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap51]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap52]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap53]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap54]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap55]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap56]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap57]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap58]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap59]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap60]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap61]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap62]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap63]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap64]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap65]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap66]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap67]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap68]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap69]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap70]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap71]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap72]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap73]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap74]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap75]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap76]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap77]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap78]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap79]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap80]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap81]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap82]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap83]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap84]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap85]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap86]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap87]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap88]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap89]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap90]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap91]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap92]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap93]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap94]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap95]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap96]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap97]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap98]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap99]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap100]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap101]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap102]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap103]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap104]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap105]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap106]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap107]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap108]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap109]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap110]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap111]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap112]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap113]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap114]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap115]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap116]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap117]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap118]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap119]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap120]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap121]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap122]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap123]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap124]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap125]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap126]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap127]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap128]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap129]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap130]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap131]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap132]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap133]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap134]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap135]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap136]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap137]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap138]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap139]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap140]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap141]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap142]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap143]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap144]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap145]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap146]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap147]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap148]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap149]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap150]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap151]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap152]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap153]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap154]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap155]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap156]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap157]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap158]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap159]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap160]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap161]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap162]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap163]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap164]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_cmap[cmap165]`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_unpickle_canvas`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_mpl_toolkits`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_standard_norm`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_dynamic_norm`
- ✅ `lib/matplotlib/tests/test_pickle.py::test_vertexselector`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/offsetbox.py` | +17 | −1 |
| `lib/matplotlib/tests/test_pickle.py` | +20 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

DraggableBase.__init__ stored the figure's canvas object as self.canvas. A Figure deliberately drops its canvas when pickling (Figure.__getstate__ pops 'canvas' and FigureCanvasBase(self) recreates one on unpickle), so any artist holding a draggable helper kept a live reference to the unpicklable canvas (e.g. FigureCanvasQTAgg) and pickle.dumps(fig) raised TypeError. The same applies to draggable annotations, which use the same DraggableBase. The drag callbacks themselves already survive pickling because they are registered on Figure._canvas_callbacks via _connect_picklable; only the cached canvas attribute broke it.

**Solution**

lib/matplotlib/offsetbox.py (DraggableBase): removed the `self.canvas = self.ref_artist.figure.canvas` assignment and made `canvas` a read-only property that resolves `self.ref_artist.figure.canvas` on demand, so the unpicklable canvas is never part of the pickled state and the restored helper automatically uses the figure's new canvas. Added `DraggableBase.__getstate__` to drop transient per-drag state (`_c1`, `background`) and reset `got_artist` so an unpickled helper is not left in a half-drag state. lib/matplotlib/tests/test_pickle.py: added one new regression test `test_draggable` that pickles/unpickles a figure with a draggable legend and a draggable annotation and asserts both helpers survive and point at the new figure canvas. No existing test was modified.

**Tests it ran (inside the official container)**

Baseline before editing: `python3 /home/punisher/swe/pb/qwen_workflow.py test 278 "lib/matplotlib/tests/test_legend.py lib/matplotlib/tests/test_pickle.py"` -> 301 passed, 10 skipped, 0 failed. After the fix, same command -> 301 passed + new test_draggable passed, 1 failed: test_pickle_load_from_subprocess[png]. I verified this failure is pre-existing/environmental by temporarily reverting my patch (git apply -R of the diff; no checkout/reset) and re-running `... test 278 "lib/matplotlib/tests/test_pickle.py::test_pickle_load_from_subprocess"` on the unmodified sources: it fails identically with `UserWarning: This figure was saved with matplotlib version 3.8.0.dev442+g970355a1e5.d19700101 ...` raised as an error (the subprocess pickles under a different computed version than the parent process in this container). After re-applying the patch: `... test 278 "lib/matplotlib/tests/test_pickle.py::test_draggable lib/matplotlib/tests/test_legend.py lib/matplotlib/tests/test_offsetbox.py lib/matplotlib/tests/test_text.py"` -> 488 passed, 20 skipped, 0 failed. Full `lib/matplotlib/tests/test_pickle.py` -> 183 passed, 1 failed (the same pre-existing environmental failure).

**Notes**

The only remaining failure, test_pickle_load_from_subprocess[png], is unrelated to this change and reproduces on the pristine tree (matplotlib version mismatch warning inside the container); it is an environment artifact, not a regression. Working tree left with two modified source files (lib/matplotlib/offsetbox.py, lib/matplotlib/tests/test_pickle.py); nothing committed, no git checkout/stash/reset/branch/log used. The workflow script staged the changes as part of its test runs; content matches what I wrote. No upstream fix, web, or git history was consulted.


## Screenshots

**278.png**

![278.png](278.png)

**278.1.png**

![278.1.png](278.1.png)

**278.2.png**

![278.2.png](278.2.png)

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
index 1dee8a2..0d749ef 100644
--- a/lib/matplotlib/offsetbox.py
+++ b/lib/matplotlib/offsetbox.py
@@ -1505,7 +1505,6 @@ class DraggableBase:
         if not ref_artist.pickable():
             ref_artist.set_picker(True)
         self.got_artist = False
-        self.canvas = self.ref_artist.figure.canvas
         self._use_blit = use_blit and self.canvas.supports_blit
         self.cids = [
             self.canvas.callbacks._connect_picklable(
@@ -1514,6 +1513,23 @@ class DraggableBase:
                 'button_release_event', self.on_release),
         ]
 
+    @property
+    def canvas(self):
+        # Resolve the canvas through the reference artist rather than storing
+        # it: the canvas of a figure is not pickled (a new one is created upon
+        # unpickling), and the callbacks registered below live on the figure
+        # (see `Figure._canvas_callbacks`), so they survive pickling.
+        return self.ref_artist.figure.canvas
+
+    def __getstate__(self):
+        # Drop transient state that only makes sense for the canvas the drag
+        # was started on.
+        state = self.__dict__.copy()
+        state.pop("_c1", None)
+        state.pop("background", None)
+        state["got_artist"] = False
+        return state
+
     def on_motion(self, evt):
         if self._check_still_parented() and self.got_artist:
             dx = evt.x - self.mouse_x
diff --git a/lib/matplotlib/tests/test_pickle.py b/lib/matplotlib/tests/test_pickle.py
index ec6bdcc..557762f 100644
--- a/lib/matplotlib/tests/test_pickle.py
+++ b/lib/matplotlib/tests/test_pickle.py
@@ -282,3 +282,23 @@ def test_dynamic_norm():
 def test_vertexselector():
     line, = plt.plot([0, 1], picker=True)
     pickle.loads(pickle.dumps(VertexSelector(line)))
+
+
+def test_draggable():
+    fig, ax = plt.subplots()
+    ax.plot([0, 1], [0, 1], label="line")
+    leg = ax.legend()
+    leg.set_draggable(True)
+    ann = ax.annotate("annotation", (0.5, 0.5))
+    ann.draggable(True)
+
+    fig2 = pickle.loads(pickle.dumps(fig))
+
+    leg2 = fig2.axes[0].get_legend()
+    ann2 = fig2.axes[0].texts[0]
+    assert leg2.get_draggable()
+    assert ann2._draggable is not None
+    # The canvas is recreated on unpickling, so the draggable helpers must
+    # have re-connected to it.
+    assert leg2._draggable.canvas is fig2.canvas
+    assert ann2._draggable.canvas is fig2.canvas
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[Bug]: Unable to pickle figure with draggable legend
### Bug summary

I am unable to pickle figure with draggable legend. Same error comes for draggable annotations.





### Code for reproduction

```python
import matplotlib.pyplot as plt
import pickle

fig = plt.figure()
ax = fig.add_subplot(111)

time=[0,1,2,3,4]
speed=[40,43,45,47,48]

ax.plot(time,speed,label="speed")

leg=ax.legend()
leg.set_draggable(True) #pickling works after removing this line 

pickle.dumps(fig)
plt.show()
```


### Actual outcome

`TypeError: cannot pickle 'FigureCanvasQTAgg' object`

### Expected outcome

Pickling successful

### Additional information

_No response_

### Operating system

Windows 10

### Matplotlib Version

3.7.0

### Matplotlib Backend

_No response_

### Python version

3.10

### Jupyter version

_No response_

### Installation

pip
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
