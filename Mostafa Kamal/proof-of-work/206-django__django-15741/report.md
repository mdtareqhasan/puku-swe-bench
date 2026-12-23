<h1 align="center">Task 206 · <code>django__django-15741</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 2/2 target tests and 104/104 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `8c0886b068` |
| **Project version** | 4.2 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-22 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-22T19:54:33Z
FINISH   2026-12-22T19:57:50Z
ELAPSED  3m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **2/2** |
| Regression tests (PASS → PASS) | **104/104** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 2 passed, 0 failed</summary>

- ✅ `test_date_lazy (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_get_format_lazy_format (i18n.tests.FormattingTests)`

</details>

<details><summary><b>Regression tests</b> — 104 passed, 0 failed</summary>

- ✅ `test_lazy (i18n.tests.TestModels)`
- ✅ `test_safestr (i18n.tests.TestModels)`
- ✅ `get_language_info return the first fallback language info if the lang_info`
- ✅ `test_localized_language_info (i18n.tests.TestLanguageInfo)`
- ✅ `test_unknown_language_code (i18n.tests.TestLanguageInfo)`
- ✅ `test_unknown_language_code_and_country_code (i18n.tests.TestLanguageInfo)`
- ✅ `test_unknown_only_country_code (i18n.tests.TestLanguageInfo)`
- ✅ `test_check_for_language (i18n.tests.CountrySpecificLanguageTests)`
- ✅ `test_check_for_language_null (i18n.tests.CountrySpecificLanguageTests)`
- ✅ `test_get_language_from_request (i18n.tests.CountrySpecificLanguageTests)`
- ✅ `test_get_language_from_request_null (i18n.tests.CountrySpecificLanguageTests)`
- ✅ `test_specific_language_codes (i18n.tests.CountrySpecificLanguageTests)`
- ✅ `test_ignores_non_mo_files (i18n.tests.TranslationFileChangedTests)`
- ✅ `test_resets_cache_with_mo_files (i18n.tests.TranslationFileChangedTests)`
- ✅ `test_django_fallback (i18n.tests.DjangoFallbackResolutionOrderI18NTests)`
- ✅ `test_round_away_from_one (i18n.tests.UtilsTests)`
- ✅ `OSError is raised if the default language is unparseable.`
- ✅ `test_check_for_language (i18n.tests.NonDjangoLanguageTests)`
- ✅ `test_non_django_language (i18n.tests.NonDjangoLanguageTests)`
- ✅ `test_plural_non_django_language (i18n.tests.NonDjangoLanguageTests)`
- ✅ `test_locale_paths_override_app_translation (i18n.tests.LocalePathsResolutionOrderI18NTests)`
- ✅ `test_locale_paths_translation (i18n.tests.LocalePathsResolutionOrderI18NTests)`
- ✅ `test_app_translation (i18n.tests.AppResolutionOrderI18NTests)`
- ✅ `test_bug14894_translation_activate_thread_safety (i18n.tests.TranslationThreadSafetyTests)`
- ✅ `After setting LANGUAGE, the cache should be cleared and languages`
- ✅ `With a non-English LANGUAGE_CODE and if the active language is English`
- ✅ `test_get_language_from_path_null (i18n.tests.MiscTests)`
- ✅ `test_get_language_from_path_real (i18n.tests.MiscTests)`
- ✅ `test_get_supported_language_variant_null (i18n.tests.MiscTests)`
- ✅ `test_get_supported_language_variant_real (i18n.tests.MiscTests)`
- ✅ `test_i18n_patterns_returns_list (i18n.tests.MiscTests)`
- ✅ `Now test that we parse language preferences stored in a cookie correctly.`
- ✅ `Now test that we parse a literal HTTP header correctly.`
- ✅ `Testing HTTP header parsing. First, we test that we can parse the`
- ✅ `Some languages may have special fallbacks that don't follow the simple`
- ✅ `Subsequent language codes should be used when the language code is not`
- ✅ `Some browsers (Firefox, IE, etc.) use deprecated language codes. As these`
- ✅ `Untranslated strings for territorial language variants use the`
- ✅ `test_streaming_response (i18n.tests.LocaleMiddlewareTests)`
- ✅ `test_i18n_app_dirs (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_i18n_app_dirs_ignore_django_apps (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_i18n_disabled (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_i18n_enabled (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_i18n_local_locale (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_i18n_locale_paths (i18n.tests.WatchForTranslationChangesTests)`
- ✅ `test_date (template_tests.filter_tests.test_date.FunctionTests)`
- ✅ `test_escape_characters (template_tests.filter_tests.test_date.FunctionTests)`
- ✅ `test_no_args (template_tests.filter_tests.test_date.FunctionTests)`
- ✅ `"loading_app" does not have translations for all languages provided by`
- ✅ `With i18n_patterns(..., prefix_default_language=False), the default`
- ✅ `A request for a nonexistent URL shouldn't cause a redirect to`
- ✅ `test_other_lang_with_prefix (i18n.tests.UnprefixedDefaultLanguageTests)`
- ✅ `test_page_with_dash (i18n.tests.UnprefixedDefaultLanguageTests)`
- ✅ `test_unprefixed_language_other_than_accept_language (i18n.tests.UnprefixedDefaultLanguageTests)`
- ✅ `test_date01 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date02 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `Without arg, the active language's DATE_FORMAT is used.`
- ✅ `#9520: Make sure |date doesn't blow up on non-dates`
- ✅ `test_date04 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date05 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date06 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date07 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date08 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `test_date09 (template_tests.filter_tests.test_date.DateTests)`
- ✅ `Empty value must stay empty after being translated (#23196).`
- ✅ `test_language_bidi (i18n.tests.TranslationTests)`
- ✅ `test_language_bidi_null (i18n.tests.TranslationTests)`
- ✅ `Format string interpolation should work with *_lazy objects.`
- ✅ `test_lazy_pickle (i18n.tests.TranslationTests)`
- ✅ `Translations on files with Mac or DOS end of lines will be converted`
- ✅ `Normally, French has 2 plurals. As other/locale/fr/LC_MESSAGES/django.po`
- ✅ `test_ngettext_lazy (i18n.tests.TranslationTests)`
- ✅ `test_ngettext_lazy_bool (i18n.tests.TranslationTests)`
- ✅ `test_ngettext_lazy_format_style (i18n.tests.TranslationTests)`
- ✅ `test_ngettext_lazy_pickle (i18n.tests.TranslationTests)`
- ✅ `test_override (i18n.tests.TranslationTests)`
- ✅ `test_override_decorator (i18n.tests.TranslationTests)`
- ✅ `The language restored is the one used when the function was`
- ✅ `test_pgettext (i18n.tests.TranslationTests)`
- ✅ `Test plurals with ngettext. French differs from English in that 0 is singular.`
- ✅ `test_plural_null (i18n.tests.TranslationTests)`
- ✅ `Translating a string requiring no auto-escaping with gettext or pgettext`
- ✅ `test_to_language (i18n.tests.TranslationTests)`
- ✅ `test_to_locale (i18n.tests.TranslationTests)`
- ✅ `The first input format for DATE_INPUT_FORMATS, TIME_INPUT_FORMATS, and`
- ✅ `test_all_format_strings (i18n.tests.FormattingTests)`
- ✅ `The active locale's formats take precedence over the default settings`
- ✅ `test_format_arbitrary_settings (i18n.tests.FormattingTests)`
- ✅ `test_get_custom_format (i18n.tests.FormattingTests)`
- ✅ `test_get_format_modules_lang (i18n.tests.FormattingTests)`
- ✅ `Tests the iter_format_modules function.`
- ✅ `Tests the iter_format_modules function always yields format modules in`
- ✅ `Catalan locale with format i18n disabled translations will be used,`
- ✅ `test_l10n_enabled (i18n.tests.FormattingTests)`
- ✅ `Localization of numbers`
- ✅ `Test the {% localize %} templatetag and the localize/unlocalize filters.`
- ✅ `Form input with 'as_hidden' or 'as_text' is correctly localized.`
- ✅ `Tests if form input is correctly localized`
- ✅ `test_localized_input_func (i18n.tests.FormattingTests)`
- ✅ `A string representation is returned for unlocalized numbers.`
- ✅ `Tests django.utils.formats.sanitize_separators.`
- ✅ `test_sanitize_strftime_format (i18n.tests.FormattingTests)`
- ✅ `test_sanitize_strftime_format_with_escaped_percent (i18n.tests.FormattingTests)`
- ✅ `Check if sublocales fall back to the main locale`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/utils/formats.py` | +3 | −1 |
| `tests/template_tests/filter_tests/test_date.py` | +12 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

django.utils.formats.get_format() used its first argument (format_type) as a setting attribute name via getattr(settings, format_type), which raises 'TypeError: getattr(): attribute name must be string' when the caller passes a lazy string, e.g. the template filter some_date|date:_('Y-m-d'). Lazy proxies from gettext_lazy/lazy objects are not plain strings and cannot be used directly as attribute names or as dict keys in the format cache.

**Solution**

django/utils/formats.py: imported Promise from django.utils.functional and coerced format_type to str at the top of get_format() when it is a Promise, so getattr(settings, ...) lookups and the format cache key operate on real strings. tests/template_tests/filter_tests/test_date.py: added one regression test (test_date_lazy_format) rendering {{ d|date:lazy_format }} with translation.gettext_lazy('Y-m-d'), asserting output '2023-08-01'.

**Tests it ran (inside the official container)**

Baseline before edit: i18n.tests.FormattingTests 20/20 OK; template_tests.filter_tests.test_date 13/13 OK. After fix+test: template_tests.filter_tests.test_date 14/14 OK (including new test_date_lazy_format); i18n.tests.FormattingTests 20/20 OK; utils_tests.test_dateformat 25/25 OK; utils_tests.test_numberformat 6/6 OK; template_tests.filter_tests.test_time 10/10 OK; i18n.tests.TranslationTests 20/20 OK. Commands: python3 qwen_workflow.py test 206 <label>, one label per invocation (the script rejects multiple labels).

**Notes**

The workflow script accepts only one test label per run. utils_tests.test_lazyobject::SimpleLazyObjectPickleTestCase.test_pickle_model fails with 'settings.DATABASES is improperly configured' - an environment limitation of running without database setup, unrelated to this change (no formats code in the failing path).


## Screenshots

**206.png**

![206.png](206.png)

**206.1.png**

![206.1.png](206.1.png)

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
diff --git a/django/utils/formats.py b/django/utils/formats.py
index 3f38322..dbb2df4 100644
--- a/django/utils/formats.py
+++ b/django/utils/formats.py
@@ -7,7 +7,7 @@ from importlib import import_module
 
 from django.conf import settings
 from django.utils import dateformat, numberformat
-from django.utils.functional import lazy
+from django.utils.functional import Promise, lazy
 from django.utils.translation import check_for_language, get_language, to_locale
 
 # format_cache is a mapping from (format_type, lang) to the format string.
@@ -106,6 +106,8 @@ def get_format(format_type, lang=None, use_l10n=None):
     If use_l10n is provided and is not None, it forces the value to
     be localized (or not), overriding the value of settings.USE_L10N.
     """
+    if isinstance(format_type, Promise):
+        format_type = str(format_type)
     if use_l10n is None:
         try:
             use_l10n = settings._USE_L10N_INTERNAL
diff --git a/tests/template_tests/filter_tests/test_date.py b/tests/template_tests/filter_tests/test_date.py
index a7c694d..e0bb824 100644
--- a/tests/template_tests/filter_tests/test_date.py
+++ b/tests/template_tests/filter_tests/test_date.py
@@ -28,6 +28,18 @@ class DateTests(TimezoneTestCase):
             )
         self.assertEqual(output, "1 janvier 2008")
 
+    @setup({"date_lazy_format": "{{ d|date:lazy_format }}"})
+    def test_date_lazy_format(self):
+        """#34194: a lazy format argument works with the date filter."""
+        output = self.engine.render_to_string(
+            "date_lazy_format",
+            {
+                "d": datetime(2023, 8, 1),
+                "lazy_format": translation.gettext_lazy("Y-m-d"),
+            },
+        )
+        self.assertEqual(output, "2023-08-01")
+
     @setup({"date03": '{{ d|date:"m" }}'})
     def test_date03(self):
         """
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
django.utils.formats.get_format should allow lazy parameter
Description
	
Commit [659d2421c7adb] (fixing #20296) triggered a regression when the date template filter (possibly others are affected too) receives a lazy string, like in some_date|date:_('Y-m-d').
This fails with: TypeError: getattr(): attribute name must be string in django.utils.formats.get_format.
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
