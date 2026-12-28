<h1 align="center">Task 281 · <code>matplotlib__matplotlib-25775</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Opus%204.8-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 7/7 target tests and 89/89 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `matplotlib/matplotlib` @ `26224d9606` |
| **Project version** | 3.7 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-28 |
| **Effort shown** | Auto |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-28T11:42:06Z
FINISH   2026-12-28T11:47:21Z
ELAPSED  5m 14s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **7/7** |
| Regression tests (PASS → PASS) | **89/89** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 7 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_text.py::test_set_antialiased`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_antialiased`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_antialiased`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_antialiased_off_default_vs_manual[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_antialiased_off_default_vs_manual[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_antialiased_on_default_vs_manual[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_antialiased_on_default_vs_manual[pdf]`

</details>

<details><summary><b>Regression tests</b> — 89 passed, 0 failed</summary>

- ✅ `lib/matplotlib/tests/test_text.py::test_font_styles[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_font_styles[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_multiline[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_multiline[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_multiline2[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_multiline2[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_antialiasing[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_afm_kerning`
- ✅ `lib/matplotlib/tests/test_text.py::test_contains[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_contains`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[TypeError-print-xycoords`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[TypeError-xycoords1-'xycoords'`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[ValueError-foo-'foo'`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[ValueError-foo`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[ValueError-offset`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_errors[ValueError-axes`
- ✅ `lib/matplotlib/tests/test_text.py::test_titles[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_titles[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_alignment[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_alignment[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_axes_titles[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_set_position`
- ✅ `lib/matplotlib/tests/test_text.py::test_char_index_at`
- ✅ `lib/matplotlib/tests/test_text.py::test_non_default_dpi[empty]`
- ✅ `lib/matplotlib/tests/test_text.py::test_non_default_dpi[non-empty]`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_string`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_float`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_int`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_raises`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_none`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_rotation_mod360`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center-center]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[top-center]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[top-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[top-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[bottom-center]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[bottom-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[bottom-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[baseline-center]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[baseline-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[baseline-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center_baseline-center]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center_baseline-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_null_rotation_with_rotation_mode[center_baseline-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_bbox_clipping[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_bbox_clipping[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_negative_ax_coords[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_negative_fig_coords[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_stale`
- ✅ `lib/matplotlib/tests/test_text.py::test_agg_text_clip[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_size_binding`
- ✅ `lib/matplotlib/tests/test_text.py::test_font_scaling[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_two_2line_texts[0.4-2]`
- ✅ `lib/matplotlib/tests/test_text.py::test_two_2line_texts[2-0.4]`
- ✅ `lib/matplotlib/tests/test_text.py::test_two_2line_texts[2-2]`
- ✅ `lib/matplotlib/tests/test_text.py::test_validate_linespacing`
- ✅ `lib/matplotlib/tests/test_text.py::test_nonfinite_pos`
- ✅ `lib/matplotlib/tests/test_text.py::test_hinting_factor_backends`
- ✅ `lib/matplotlib/tests/test_text.py::test_single_artist_usenotex[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_single_artist_usenotex[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_single_artist_usenotex[svg]`
- ✅ `lib/matplotlib/tests/test_text.py::test_text_repr`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_update`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotation_units[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_large_subscript_title[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_wrap[0.7-0-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_wrap[0.5-95-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_wrap[0.3-0-right]`
- ✅ `lib/matplotlib/tests/test_text.py::test_wrap[0.3-185-left]`
- ✅ `lib/matplotlib/tests/test_text.py::test_mathwrap`
- ✅ `lib/matplotlib/tests/test_text.py::test_get_window_extent_wrapped`
- ✅ `lib/matplotlib/tests/test_text.py::test_long_word_wrap`
- ✅ `lib/matplotlib/tests/test_text.py::test_wrap_no_wrap`
- ✅ `lib/matplotlib/tests/test_text.py::test_buffer_size[png]`
- ✅ `lib/matplotlib/tests/test_text.py::test_fontproperties_kwarg_precedence`
- ✅ `lib/matplotlib/tests/test_text.py::test_transform_rotates_text`
- ✅ `lib/matplotlib/tests/test_text.py::test_update_mutate_input`
- ✅ `lib/matplotlib/tests/test_text.py::test_invalid_rotation_values[invalid`
- ✅ `lib/matplotlib/tests/test_text.py::test_invalid_rotation_values[rotation1]`
- ✅ `lib/matplotlib/tests/test_text.py::test_invalid_color`
- ✅ `lib/matplotlib/tests/test_text.py::test_pdf_kerning[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_unsupported_script`
- ✅ `lib/matplotlib/tests/test_text.py::test_parse_math`
- ✅ `lib/matplotlib/tests/test_text.py::test_parse_math_rcparams`
- ✅ `lib/matplotlib/tests/test_text.py::test_pdf_font42_kerning[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_pdf_chars_beyond_bmp[pdf]`
- ✅ `lib/matplotlib/tests/test_text.py::test_annotate_offset_fontsize`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `lib/matplotlib/_mathtext.py` | +2 | −2 |
| `lib/matplotlib/backends/backend_agg.py` | +3 | −3 |
| `lib/matplotlib/backends/backend_cairo.py` | +6 | −1 |
| `lib/matplotlib/mathtext.py` | +7 | −4 |
| `lib/matplotlib/tests/test_text_antialiased.py` | +40 | −0 |
| `lib/matplotlib/text.py` | +23 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

Text objects had no per-artist antialiasing state; the agg and cairo backends read rcParams["text.antialiased"] directly at draw time, and mathtext rasterization also read the rcParam, so a single Text could not opt in or out of antialiasing. The requested fix is to add an antialiased property (constructor kwarg plus getter/setter) on Text (inherited by Annotation) and to route it through the GraphicsContext used at draw time.

**Solution**

lib/matplotlib/text.py: added antialiased=None kwarg to Text.__init__ and _reset_visual_defaults (defaulting to rcParams["text.antialiased"]), new get_antialiased()/set_antialiased() methods, copy in update_from, and gc.set_antialiased(self._antialiased) in Text.draw. lib/matplotlib/mathtext.py + _mathtext.py: MathTextParser.parse accepts keyword-only antialiased (defaulting to the rcParam) and passes it through the lru_cache key to RasterParse.to_raster. lib/matplotlib/backends/backend_agg.py: plain text and mathtext use gc.get_antialiased(). lib/matplotlib/backends/backend_cairo.py: plain text and mathtext set cairo font antialias options from gc.get_antialiased(). Added lib/matplotlib/tests/test_text_antialiased.py regression test.

**Tests it ran (inside the official container)**

Baseline: python3 /home/punisher/swe/pb/qwen_workflow.py test 281 "lib/matplotlib/tests/test_text.py" -> 92 passed, 8 skipped. After fix: same command -> 92 passed, 8 skipped. New regression test -> 2 passed. Related mathtext/agg/cairo suites -> 1114 passed, 522 skipped.

**Notes**

No web, upstream repo, git history or gold patch was consulted. Cairo mathtext antialiasing was only verified via the existing backend_cairo test.


## Screenshots

**281.png**

![281.png](281.png)

**281.1.png**

![281.1.png](281.1.png)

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
diff --git a/lib/matplotlib/_mathtext.py b/lib/matplotlib/_mathtext.py
index 09f5c61..e7cb78a 100644
--- a/lib/matplotlib/_mathtext.py
+++ b/lib/matplotlib/_mathtext.py
@@ -99,7 +99,7 @@ class Output:
               for x1, y1, x2, y2 in self.rects]
         return VectorParse(w, h + d, d, gs, rs)
 
-    def to_raster(self):
+    def to_raster(self, antialiased=True):
         # Metrics y's and mathtext y's are oriented in opposite directions,
         # hence the switch between ymin and ymax.
         xmin = min([*[ox + info.metrics.xmin for ox, oy, info in self.glyphs],
@@ -124,7 +124,7 @@ class Output:
         for ox, oy, info in shifted.glyphs:
             info.font.draw_glyph_to_bitmap(
                 image, ox, oy - info.metrics.iceberg, info.glyph,
-                antialiased=mpl.rcParams['text.antialiased'])
+                antialiased=antialiased)
         for x1, y1, x2, y2 in shifted.rects:
             height = max(int(y2 - y1) - 1, 0)
             if height == 0:
diff --git a/lib/matplotlib/backends/backend_agg.py b/lib/matplotlib/backends/backend_agg.py
index 7d038a9..d7ed7b1 100644
--- a/lib/matplotlib/backends/backend_agg.py
+++ b/lib/matplotlib/backends/backend_agg.py
@@ -189,7 +189,8 @@ class RendererAgg(RendererBase):
     def draw_mathtext(self, gc, x, y, s, prop, angle):
         """Draw mathtext using :mod:`matplotlib.mathtext`."""
         ox, oy, width, height, descent, font_image = \
-            self.mathtext_parser.parse(s, self.dpi, prop)
+            self.mathtext_parser.parse(
+                s, self.dpi, prop, antialiased=gc.get_antialiased())
 
         xd = descent * sin(radians(angle))
         yd = descent * cos(radians(angle))
@@ -205,8 +206,7 @@ class RendererAgg(RendererBase):
         # We pass '0' for angle here, since it will be rotated (in raster
         # space) in the following call to draw_text_image).
         font.set_text(s, 0, flags=get_hinting_flag())
-        font.draw_glyphs_to_bitmap(
-            antialiased=mpl.rcParams['text.antialiased'])
+        font.draw_glyphs_to_bitmap(antialiased=gc.get_antialiased())
         d = font.get_descent() / 64.0
         # The descent needs to be adjusted for the angle.
         xo, yo = font.get_bitmap_offset()
diff --git a/lib/matplotlib/backends/backend_cairo.py b/lib/matplotlib/backends/backend_cairo.py
index 9ccadcd..d19ab24 100644
--- a/lib/matplotlib/backends/backend_cairo.py
+++ b/lib/matplotlib/backends/backend_cairo.py
@@ -205,7 +205,7 @@ class RendererCairo(RendererBase):
             ctx.set_font_size(self.points_to_pixels(prop.get_size_in_points()))
             opts = cairo.FontOptions()
             opts.set_antialias(
-                cairo.ANTIALIAS_DEFAULT if mpl.rcParams["text.antialiased"]
+                cairo.ANTIALIAS_DEFAULT if gc.get_antialiased()
                 else cairo.ANTIALIAS_NONE)
             ctx.set_font_options(opts)
             if angle:
@@ -220,6 +220,11 @@ class RendererCairo(RendererBase):
 
         ctx.save()
         ctx.translate(x, y)
+        opts = cairo.FontOptions()
+        opts.set_antialias(
+            cairo.ANTIALIAS_DEFAULT if gc.get_antialiased()
+            else cairo.ANTIALIAS_NONE)
+        ctx.set_font_options(opts)
         if angle:
             ctx.rotate(np.deg2rad(-angle))
 
diff --git a/lib/matplotlib/mathtext.py b/lib/matplotlib/mathtext.py
index e538d45..ff9af8b 100644
--- a/lib/matplotlib/mathtext.py
+++ b/lib/matplotlib/mathtext.py
@@ -18,6 +18,7 @@ metrics for those fonts.
 import functools
 import logging
 
+import matplotlib as mpl
 from matplotlib import _api, _mathtext
 from matplotlib.ft2font import LOAD_NO_HINTING
 from matplotlib.font_manager import FontProperties
@@ -58,7 +59,7 @@ class MathTextParser:
             {"path": "vector", "agg": "raster", "macosx": "raster"},
             output=output.lower())
 
-    def parse(self, s, dpi=72, prop=None):
+    def parse(self, s, dpi=72, prop=None, *, antialiased=None):
         """
         Parse the given math expression *s* at the given *dpi*.  If *prop* is
         provided, it is a `.FontProperties` object specifying the "default"
@@ -74,10 +75,12 @@ class MathTextParser:
         # is mutable; key the cache using an internal copy (see
         # text._get_text_metrics_with_cache for a similar case).
         prop = prop.copy() if prop is not None else None
-        return self._parse_cached(s, dpi, prop)
+        if antialiased is None:
+            antialiased = mpl.rcParams["text.antialiased"]
+        return self._parse_cached(s, dpi, prop, antialiased)
 
     @functools.lru_cache(50)
-    def _parse_cached(self, s, dpi, prop):
+    def _parse_cached(self, s, dpi, prop, antialiased):
         from matplotlib.backends import backend_agg
 
         if prop is None:
@@ -100,7 +103,7 @@ class MathTextParser:
         if self._output_type == "vector":
             return output.to_vector()
         elif self._output_type == "raster":
-            return output.to_raster()
+            return output.to_raster(antialiased)
 
 
 def math_to_image(s, filename_or_obj, prop=None, dpi=None, format=None,
diff --git a/lib/matplotlib/tests/test_text_antialiased.py b/lib/matplotlib/tests/test_text_antialiased.py
new file mode 100644
index 0000000..8af2588
--- /dev/null
+++ b/lib/matplotlib/tests/test_text_antialiased.py
@@ -0,0 +1,40 @@
+import matplotlib as mpl
+import matplotlib.pyplot as plt
+
+from matplotlib.text import Annotation, Text
+
+
+def test_text_antialiased_getter_setter():
+    with mpl.rc_context({"text.antialiased": True}):
+        assert Text().get_antialiased() is True
+        assert Text(antialiased=False).get_antialiased() is False
+    with mpl.rc_context({"text.antialiased": False}):
+        assert Text().get_antialiased() is False
+        assert Text(antialiased=True).get_antialiased() is True
+
+    t = Text(antialiased=True)
+    t.set_antialiased(False)
+    assert t.get_antialiased() is False
+
+    ann = Annotation("a", (0, 0), antialiased=False)
+    assert ann.get_antialiased() is False
+    ann.set_antialiased(True)
+    assert ann.get_antialiased() is True
+
+
+def test_text_antialiased_used_by_gc(monkeypatch):
+    seen = []
+    fig = plt.figure()
+    t = fig.text(0.5, 0.5, "text", antialiased=False)
+    renderer = fig.canvas.get_renderer()
+    monkeypatch.setattr(
+        renderer, "draw_text",
+        lambda gc, *args, **kwargs: seen.append(gc.get_antialiased()))
+
+    t.draw(renderer)
+    assert seen == [0]
+
+    seen.clear()
+    t.set_antialiased(True)
+    t.draw(renderer)
+    assert seen == [1]
diff --git a/lib/matplotlib/text.py b/lib/matplotlib/text.py
index 4591316..0d2a1ae 100644
--- a/lib/matplotlib/text.py
+++ b/lib/matplotlib/text.py
@@ -115,6 +115,7 @@ class Text(Artist):
                  wrap=False,
                  transform_rotates_text=False,
                  parse_math=None,    # defaults to rcParams['text.parse_math']
+                 antialiased=None,   # defaults to rcParams['text.antialiased']
                  **kwargs
                  ):
         """
@@ -149,6 +150,7 @@ class Text(Artist):
             transform_rotates_text=transform_rotates_text,
             linespacing=linespacing,
             rotation_mode=rotation_mode,
+            antialiased=antialiased,
         )
         self.update(kwargs)
 
@@ -167,6 +169,7 @@ class Text(Artist):
         transform_rotates_text=False,
         linespacing=None,
         rotation_mode=None,
+        antialiased=None,
     ):
         self.set_text(text)
         self.set_color(
@@ -187,6 +190,9 @@ class Text(Artist):
             linespacing = 1.2  # Maybe use rcParam later.
         self.set_linespacing(linespacing)
         self.set_rotation_mode(rotation_mode)
+        self.set_antialiased(
+            antialiased if antialiased is not None
+            else mpl.rcParams["text.antialiased"])
 
     def update(self, kwargs):
         # docstring inherited
@@ -322,6 +328,7 @@ class Text(Artist):
         self._transform_rotates_text = other._transform_rotates_text
         self._picker = other._picker
         self._linespacing = other._linespacing
+        self._antialiased = other._antialiased
         self.stale = True
 
     def _get_layout(self, renderer):
@@ -735,6 +742,7 @@ class Text(Artist):
 
             gc = renderer.new_gc()
             gc.set_foreground(self.get_color())
+            gc.set_antialiased(self._antialiased)
             gc.set_alpha(self.get_alpha())
             gc.set_url(self._url)
             self._set_gc_clip(gc)
@@ -774,6 +782,21 @@ class Text(Artist):
         """Return the color of the text."""
         return self._color
 
+    def get_antialiased(self):
+        """Return whether the text is antialiased."""
+        return self._antialiased
+
+    def set_antialiased(self, antialiased):
+        """
+        Set whether the text is antialiased.
+
+        Parameters
+        ----------
+        antialiased : bool
+        """
+        self._antialiased = bool(antialiased)
+        self.stale = True
+
     def get_fontproperties(self):
         """Return the `.font_manager.FontProperties`."""
         return self._fontproperties
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
[ENH]: Add get/set_antialiased to Text objects
### Problem

Currently, Text objects always retrieve their antialiasing state via the global rcParams["text.antialias"], unlike other artists for which this can be configured on a per-artist basis via `set_antialiased` (and read via `set_antialiased`).

### Proposed solution

Add similar getters/setters on Text objects (also adjusting Annotations accordingly, if needed) and use that info in the drawing stage.

Should be relatively easy to implement, except that the slight fiddling needed with backends requires some understanding of backend code (I think we need to replace the access to `rcParams["text.antialiased"]` by going through the GraphicsContext state).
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
