<h1 align="center">Task 241 · <code>django__django-16667</code></h1>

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
| **Repository** | `django/django` @ `02c356f2f3` |
| **Project version** | 5.0 |
| **Difficulty** | 15 min - 1 hour |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T04:09:39Z
FINISH   2026-12-23T04:11:06Z
ELAPSED  1m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/2** |
| Regression tests (PASS → PASS) | **24/24** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 1 passed, 1 failed</summary>

- ✅ `test_form_field (forms_tests.field_tests.test_datefield.DateFieldTest.test_form_field)`
- ❌ `test_value_from_datadict (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_value_from_datadict)`

</details>

<details><summary><b>Regression tests</b> — 24 passed, 0 failed</summary>

- ✅ `test_datefield_1 (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_1)`
- ✅ `test_datefield_2 (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_2)`
- ✅ `test_datefield_3 (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_3)`
- ✅ `test_datefield_4 (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_4)`
- ✅ `test_datefield_5 (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_5)`
- ✅ `test_datefield_changed (forms_tests.field_tests.test_datefield.DateFieldTest.test_datefield_changed)`
- ✅ `field.strptime() doesn't raise a UnicodeEncodeError (#16123)`
- ✅ `test_form_label_association (forms_tests.field_tests.test_datefield.DateFieldTest.test_form_label_association)`
- ✅ `DateField.has_changed() with SelectDateWidget works with a localized`
- ✅ `test_l10n_invalid_date_in (forms_tests.field_tests.test_datefield.DateFieldTest.test_l10n_invalid_date_in)`
- ✅ `test_custom_input_format (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_custom_input_format)`
- ✅ `test_custom_months (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_custom_months)`
- ✅ `test_fieldset (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_fieldset)`
- ✅ `test_format_value (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_format_value)`
- ✅ `test_l10n (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_l10n)`
- ✅ `test_render_datetime (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_render_datetime)`
- ✅ `test_render_empty (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_render_empty)`
- ✅ `Invalid dates should still render the failed date.`
- ✅ `Rendering the None or '' values should yield the same output.`
- ✅ `test_render_string (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_render_string)`
- ✅ `test_selectdate_empty_label (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_selectdate_empty_label)`
- ✅ `test_selectdate_required (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_selectdate_required)`
- ✅ `test_value_omitted_from_data (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_value_omitted_from_data)`
- ✅ `test_years_rendered_without_separator (forms_tests.widget_tests.test_selectdatewidget.SelectDateWidgetTest.test_years_rendered_without_separator)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/forms/widgets.py` | +1 | −1 |
| `tests/forms_tests/widget_tests/test_selectdatewidget.py` | +14 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

SelectDateWidget.value_from_datadict builds a datetime.date from user-controlled year/month/day strings without guarding against OverflowError. When a value such as 1234567821345678 (larger than sys.maxsize) is submitted, datetime.date(int(y), int(m), int(d)) raises OverflowError: signed integer is greater than maximum, crashing form validation with a 500 instead of returning an invalid-value error.

**Solution**

django/forms/widgets.py: in SelectDateWidget.value_from_datadict, widened the existing 'except ValueError' around the datetime.date(...) construction to 'except (ValueError, OverflowError)', so overflowing integers fall back to the pseudo-ISO string path ('%s-%s-%s'), which DateField validation then rejects cleanly. tests/forms_tests/widget_tests/test_selectdatewidget.py: added one regression test, test_value_from_datadict_overflow, submitting year=str(sys.maxsize+1) and asserting no crash and the expected pseudo-ISO return value; added 'import sys'.

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 241 forms_tests.widget_tests.test_selectdatewidget -> 15 tests OK before edits. After fix: same label plus forms_tests.tests -> Ran 539 tests, OK (skipped=1), including the new test_value_from_datadict_overflow. An intermediate run had my own test bug ('%s-1-1' % sys.maxsize + 1 -> TypeError); fixed to '%d-1-1' % (sys.maxsize + 1) before the passing run.

**Notes**

git status was clean before starting. No interruptions or pre-existing failures observed.


## Screenshots

**241.png**

![241.png](241.png)

**241.1.png**

![241.1.png](241.1.png)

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
diff --git a/django/forms/widgets.py b/django/forms/widgets.py
index 842b73e..f4bc74b 100644
--- a/django/forms/widgets.py
+++ b/django/forms/widgets.py
@@ -1157,7 +1157,7 @@ class SelectDateWidget(Widget):
             input_format = formats.sanitize_strftime_format(input_format)
             try:
                 date_value = datetime.date(int(y), int(m), int(d))
-            except ValueError:
+            except (ValueError, OverflowError):
                 # Return pseudo-ISO dates with zeros for any unselected values,
                 # e.g. '2017-0-23'.
                 return "%s-%s-%s" % (y or 0, m or 0, d or 0)
diff --git a/tests/forms_tests/widget_tests/test_selectdatewidget.py b/tests/forms_tests/widget_tests/test_selectdatewidget.py
index cfcd037..e27d9b0 100644
--- a/tests/forms_tests/widget_tests/test_selectdatewidget.py
+++ b/tests/forms_tests/widget_tests/test_selectdatewidget.py
@@ -1,3 +1,4 @@
+import sys
 from datetime import date
 
 from django.forms import DateField, Form, SelectDateWidget
@@ -621,6 +622,19 @@ class SelectDateWidgetTest(WidgetTest):
                     self.widget.value_from_datadict(data, {}, "field"), expected
                 )
 
+    def test_value_from_datadict_overflow(self):
+        # Huge out-of-range integers should not raise OverflowError; they are
+        # returned as pseudo-ISO values so form validation rejects them.
+        data = {
+            "field_year": str(sys.maxsize + 1),
+            "field_month": "1",
+            "field_day": "1",
+        }
+        self.assertEqual(
+            self.widget.value_from_datadict(data, {}, "field"),
+            "%d-1-1" % (sys.maxsize + 1),
+        )
+
     def test_value_omitted_from_data(self):
         self.assertIs(self.widget.value_omitted_from_data({}, {}, "field"), True)
         self.assertIs(
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
SelectDateWidget can crash with OverflowError.
Description
	
Given a relatively common view like this:
from django import forms
from django.forms import SelectDateWidget
from django.http import HttpResponse
class ReproForm(forms.Form):
	 my_date = forms.DateField(widget=SelectDateWidget())
def repro_view(request):
	 form = ReproForm(request.GET) # for ease of reproducibility
	 if form.is_valid():
		 return HttpResponse("ok")
	 else:
		 return HttpResponse("not ok")
# urls.py
urlpatterns = [path('repro/', views.repro_view, name='repro')]
A user can trigger a server crash, reproducible by running locally and visiting ​http://127.0.0.1:8000/repro/?my_date_day=1&my_date_month=1&my_date_year=1234567821345678, which results in
[...] - ERROR - django.request: Internal Server Error: /repro/
Traceback (most recent call last):
[...]
 File "[...]/site-packages/django/forms/widgets.py", line 1160, in value_from_datadict
	date_value = datetime.date(int(y), int(m), int(d))
OverflowError: signed integer is greater than maximum
This can be triggered similarly for a post request.
The issue happens as part of the validation logic run in form.is_valid, specifically, when calling the SelectDateWidget.value_from_datadict, where the user-controlled value is converted into a date without guarding against a possible OverflowError.
Specifically, y, m and d are user controlled, and the code does this:
 date_value = datetime.date(int(y), int(m), int(d)) 
When large integers (larger than sys.maxsize) are supplied to date's constructor it will throw an OverflowError:
>>> import datetime, sys
>>> datetime.date(sys.maxsize+1, 3, 4)
Traceback (most recent call last):
 File "<stdin>", line 1, in <module>
OverflowError: Python int too large to convert to C long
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
