<h1 align="center">Task 226 · <code>django__django-16333</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Resolved-brightgreen?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Unaided-success?style=for-the-badge">
</p>

> [!TIP]
> **Verified fix.** The official SWE-bench Docker harness reports `resolved: True` — 1/1 target tests and 87/87 regression tests pass.

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `60a7bd8986` |
| **Project version** | 4.2 |
| **Difficulty** | <15 min fix |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Finished. |

## Timeline (UTC)

```text
START    2026-12-23T00:46:03Z
FINISH   2026-12-23T00:52:30Z
ELAPSED  6m 26s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **1/1** |
| Regression tests (PASS → PASS) | **87/87** |
| Final verdict | **Resolved** |

<details><summary><b>Target tests</b> — 1 passed, 0 failed</summary>

- ✅ `test_custom_form_saves_many_to_many_field (auth_tests.test_forms.UserCreationFormTest)`

</details>

<details><summary><b>Regression tests</b> — 87 passed, 0 failed</summary>

- ✅ `test_field_order (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_incorrect_password (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_password_verification (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_password_whitespace_not_stripped (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_success (auth_tests.test_forms.PasswordChangeFormTest)`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_missing_passwords (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_non_matching_passwords (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_one_password (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_password_whitespace_not_stripped (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_success (auth_tests.test_forms.AdminPasswordChangeFormTest)`
- ✅ `test_both_passwords (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_custom_form (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_custom_form_hidden_username_field (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_custom_form_with_different_username_field (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `To prevent almost identical usernames, visually identical but differing`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_invalid_data (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_normalize_username (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_password_help_text (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_password_verification (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_password_whitespace_not_stripped (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_success (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_unicode_username (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_user_already_exists (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `UserCreationForm password validation uses all of the form's data.`
- ✅ `test_username_field_autocapitalize_none (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_validates_password (auth_tests.test_forms.UserCreationFormTest)`
- ✅ `test_bug_19349_render_with_none_value (auth_tests.test_forms.ReadOnlyPasswordHashTest)`
- ✅ `ReadOnlyPasswordHashWidget doesn't contain a for attribute in the`
- ✅ `test_readonly_field_has_changed (auth_tests.test_forms.ReadOnlyPasswordHashTest)`
- ✅ `test_render (auth_tests.test_forms.ReadOnlyPasswordHashTest)`
- ✅ `test_help_text_translation (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_no_password (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_password_verification (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_password_whitespace_not_stripped (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_success (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_validates_password (auth_tests.test_forms.SetPasswordFormTest)`
- ✅ `test_custom_login_allowed_policy (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_get_invalid_login_error (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_inactive_user (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_inactive_user_i18n (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `An invalid login doesn't leak the inactive status of a user.`
- ✅ `test_integer_username (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_invalid_username (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_login_failed (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_no_password (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_password_whitespace_not_stripped (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_success (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_unicode_username (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_autocapitalize_none (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_label (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_label_empty_string (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_label_not_set (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_max_length_defaults_to_254 (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_username_field_max_length_matches_user_model (auth_tests.test_forms.AuthenticationFormTest)`
- ✅ `test_cleaned_data (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_custom_email_constructor (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_custom_email_field (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_custom_email_subject (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_html_autocomplete_attributes (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `Inactive user cannot receive password reset email.`
- ✅ `test_invalid_email (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `Test nonexistent email address. This should not fail because it would`
- ✅ `Preserve the case of the user name (before the @ in the email address)`
- ✅ `Test the PasswordResetForm.save() method with html_email_template_name`
- ✅ `Test the PasswordResetForm.save() method with no html_email_template_name`
- ✅ `test_unusable_password (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_user_email_domain_unicode_collision (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_user_email_domain_unicode_collision_nonexistent (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_user_email_unicode_collision (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_user_email_unicode_collision_nonexistent (auth_tests.test_forms.PasswordResetFormTest)`
- ✅ `test_bug_14242 (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_bug_17944_empty_password (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_bug_17944_unknown_password_algorithm (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_bug_17944_unmanageable_password (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `The change form does not return the password value`
- ✅ `test_bug_19349_bound_password_field (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_custom_form (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_link_to_password_reset_in_helptext_via_to_field (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_password_excluded (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_unusable_password (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_username_field_autocapitalize_none (auth_tests.test_forms.UserChangeFormTest)`
- ✅ `test_username_validity (auth_tests.test_forms.UserChangeFormTest)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/auth/forms.py` | +1 | −0 |
| `tests/auth_tests/test_forms.py` | +22 | −0 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

UserCreationForm.save(commit=True) in django/contrib/auth/forms.py overrode the ModelForm.save() machinery: it called super().save(commit=False) and then user.save() directly, but never invoked self._save_m2m(). As a result, with a custom User model that has ManyToManyField fields (e.g. a ModelMultipleChoiceField in the form), submitted m2m data was silently discarded because _save_m2m() only runs via the deferred path in BaseModelForm.save() or an explicit call.

**Solution**

django/contrib/auth/forms.py: in UserCreationForm.save(), added a call to self._save_m2m() right after user.save() inside the commit branch, so m2m data is saved like ModelForm does. tests/auth_tests/test_forms.py: added one new regression test UserCreationFormTest.test_custom_form_with_many_to_many_field, which builds a subclass of UserCreationForm bound to the existing test model CustomUserWithM2M (with an 'orgs' m2m field) and asserts that orgs submitted via form data are saved after form.save().

**Tests it ran (inside the official container)**

Baseline: python3 qwen_workflow.py test 226 auth_tests.test_forms -> 87 tests, OK (before any edit). After the fix: auth_tests.test_forms -> 88 tests, OK; auth_tests.test_management auth_tests.test_views -> 178 tests, OK; model_forms model_formsets -> 253 tests, OK; validation -> 62 tests OK; admin_views.tests.UserAdminTest -> 9 tests, OK. Negative check: with the _save_m2m() line temporarily reverted, the new regression test fails (orgs not saved), then passes again after restoring the fix.

**Notes**

First attempt at the regression test used override_settings(AUTH_USER_MODEL=...) with a form whose Meta.model was a string-resolved User; that path hit an unrelated AttributeError in AbstractUser.clean() (manager swapped) and is not needed - a form subclass with an explicit model works cleanly and does not require touching shared test models or contrib/auth/models.py. All intermediate exploratory edits (a try/except in AbstractUser.clean and an extra manager on CustomUserWithM2M) were fully reverted; final diff touches only django/contrib/auth/forms.py and tests/auth_tests/test_forms.py. No pre-existing test failures observed in any suite run.


## Screenshots

**226.png**

![226.png](226.png)

**226.1.png**

![226.1.png](226.1.png)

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
diff --git a/django/contrib/auth/forms.py b/django/contrib/auth/forms.py
index d73d1c8..ffa9109 100644
--- a/django/contrib/auth/forms.py
+++ b/django/contrib/auth/forms.py
@@ -141,6 +141,7 @@ class UserCreationForm(forms.ModelForm):
         user.set_password(self.cleaned_data["password1"])
         if commit:
             user.save()
+            self._save_m2m()
         return user
 
 
diff --git a/tests/auth_tests/test_forms.py b/tests/auth_tests/test_forms.py
index 7807831..643fc02 100644
--- a/tests/auth_tests/test_forms.py
+++ b/tests/auth_tests/test_forms.py
@@ -35,6 +35,7 @@ from .models.custom_user import (
 )
 from .models.with_custom_email_field import CustomEmailField
 from .models.with_integer_username import IntegerUsernameUser
+from .models.with_many_to_many import CustomUserWithM2M, Organization
 from .settings import AUTH_TEMPLATES
 
 
@@ -238,6 +239,27 @@ class UserCreationFormTest(TestDataMixin, TestCase):
         form = CustomUserCreationForm(data)
         self.assertTrue(form.is_valid())
 
+    def test_custom_form_with_many_to_many_field(self):
+        # UserCreationForm must save data from ManyToMany form fields.
+        class CustomUserCreationForm(UserCreationForm):
+            class Meta(UserCreationForm.Meta):
+                model = CustomUserWithM2M
+                fields = UserCreationForm.Meta.fields + ("orgs",)
+
+        org = Organization.objects.create(name="test org")
+        org2 = Organization.objects.create(name="another org")
+        form = CustomUserCreationForm(
+            data={
+                "username": "test",
+                "password1": "7!e Dislikes Confession",
+                "password2": "7!e Dislikes Confession",
+                "orgs": [str(org.pk), str(org2.pk)],
+            }
+        )
+        self.assertTrue(form.is_valid(), msg=str(getattr(form, "errors", "")))
+        user = form.save()
+        self.assertCountEqual(user.orgs.all(), [org, org2])
+
     def test_custom_form_hidden_username_field(self):
         class CustomUserCreationForm(UserCreationForm):
             class Meta(UserCreationForm.Meta):
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
UserCreationForm should save data from ManyToMany form fields
Description
	
When using contrib.auth.forms.UserCreationForm with a custom User model which has ManyToManyField fields, the data in all related form fields (e.g. a ModelMultipleChoiceField) is not saved. 
This is because unlike its parent class django.forms.ModelForm, UserCreationForm.save(commit=True) omits to call self.save_m2m(). 
This has been discussed on the #django-developers mailing list ​https://groups.google.com/u/1/g/django-developers/c/2jj-ecoBwE4 and I'm ready to work on a PR.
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
