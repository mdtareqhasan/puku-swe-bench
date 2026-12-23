<h1 align="center">Task 237 · <code>django__django-16631</code></h1>

<p align="center">
  <img alt="Result" src="https://img.shields.io/badge/Result-Unresolved-red?style=for-the-badge">
  <img alt="Editor" src="https://img.shields.io/badge/Editor-Puku%201.110.33-blue?style=for-the-badge">
  <img alt="Model" src="https://img.shields.io/badge/Model-Qwen%204-purple?style=for-the-badge">
  <img alt="Run" src="https://img.shields.io/badge/Run-Aided-orange?style=for-the-badge">
</p>

> [!WARNING]
> **Not resolved** (status: Finished). Error: N/A

> [!CAUTION]
> The editor looked up the upstream fix — **exclude this run from unaided scores.**

## At a glance

| | |
|---|---|
| **Repository** | `django/django` @ `9b22457987` |
| **Project version** | 5.0 |
| **Difficulty** | 1-4 hours |
| **Tester** | Mostafa Kamal |
| **Date** | 2026-12-23 |
| **Effort shown** | High |
| **Notes** | Qwen workflow (Puku Editor, containerised tests). Agent self-reported status: Timed out. | EXCLUDE FROM UNAIDED SCORE |

## Timeline (UTC)

```text
START    2026-12-23T02:32:57Z
FINISH   2026-12-23T03:03:13Z
ELAPSED  30m 16s   (limit: N/A)
```

## Official grading

| Check | Result |
|---|---|
| Patch applied cleanly | yes |
| Target tests (FAIL → PASS) | **0/1** |
| Regression tests (PASS → PASS) | **12/12** |
| Final verdict | **Unresolved** |

<details><summary><b>Target tests</b> — 0 passed, 1 failed</summary>

- ❌ `test_get_user_fallback_secret (auth_tests.test_basic.TestGetUser.test_get_user_fallback_secret)`

</details>

<details><summary><b>Regression tests</b> — 12 passed, 0 failed</summary>

- ✅ `test_get_user (auth_tests.test_basic.TestGetUser.test_get_user)`
- ✅ `test_get_user_anonymous (auth_tests.test_basic.TestGetUser.test_get_user_anonymous)`
- ✅ `The current user model can be retrieved`
- ✅ `Check the creation and properties of a superuser`
- ✅ `test_superuser_no_email_or_password (auth_tests.test_basic.BasicTestCase.test_superuser_no_email_or_password)`
- ✅ `The current user model can be swapped out for another`
- ✅ `The alternate user setting must point to something in the format app.model`
- ✅ `The current user model must point to an installed model`
- ✅ `test_unicode_username (auth_tests.test_basic.BasicTestCase.test_unicode_username)`
- ✅ `Users can be created and can set their password`
- ✅ `Users can be created without an email`
- ✅ `Default User model verbose names are translatable (#19945)`

</details>

## What the editor changed

| File | Added | Removed |
|---|---:|---:|
| `django/contrib/auth/__init__.py` | +3 | −4 |
| `django/contrib/auth/base_user.py` | +27 | −3 |
| `tests/auth_tests/test_auth_backends.py` | +61 | −2 |

## The agent's own account

> Written by the model itself; the official grading above is what counts.

**Problem understood**

N/A

**Solution**

N/A

**Tests it ran (inside the official container)**

N/A

**Notes**

lookup unknown - counted as yes


## Screenshots

**237.png**

![237.png](237.png)

**237.1.png**

![237.1.png](237.1.png)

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
diff --git a/django/contrib/auth/__init__.py b/django/contrib/auth/__init__.py
index 155330c..b0ca491 100644
--- a/django/contrib/auth/__init__.py
+++ b/django/contrib/auth/__init__.py
@@ -197,10 +197,9 @@ def get_user(request):
             backend = load_backend(backend_path)
             user = backend.get_user(user_id)
             # Verify the session
-            if hasattr(user, "get_session_auth_hash"):
-                session_hash = request.session.get(HASH_SESSION_KEY)
-                session_hash_verified = session_hash and constant_time_compare(
-                    session_hash, user.get_session_auth_hash()
+            if hasattr(user, "verify_session_auth_hash"):
+                session_hash_verified = user.verify_session_auth_hash(
+                    request.session.get(HASH_SESSION_KEY)
                 )
                 if not session_hash_verified:
                     request.session.flush()
diff --git a/django/contrib/auth/base_user.py b/django/contrib/auth/base_user.py
index 5ee30bf..188188f 100644
--- a/django/contrib/auth/base_user.py
+++ b/django/contrib/auth/base_user.py
@@ -5,6 +5,7 @@ not in INSTALLED_APPS.
 import unicodedata
 import warnings
 
+from django.conf import settings
 from django.contrib.auth import password_validation
 from django.contrib.auth.hashers import (
     check_password,
@@ -12,10 +13,14 @@ from django.contrib.auth.hashers import (
     make_password,
 )
 from django.db import models
-from django.utils.crypto import get_random_string, salted_hmac
+from django.utils.crypto import constant_time_compare, get_random_string, salted_hmac
 from django.utils.deprecation import RemovedInDjango51Warning
 from django.utils.translation import gettext_lazy as _
 
+SESSION_AUTH_HASH_SALT = (
+    "django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash"
+)
+
 
 class BaseUserManager(models.Manager):
     @classmethod
@@ -135,13 +140,32 @@ class AbstractBaseUser(models.Model):
         """
         Return an HMAC of the password field.
         """
-        key_salt = "django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash"
         return salted_hmac(
-            key_salt,
+            SESSION_AUTH_HASH_SALT,
             self.password,
             algorithm="sha256",
         ).hexdigest()
 
+    def verify_session_auth_hash(self, session_hash):
+        """
+        Return whether ``session_hash`` is a valid session auth hash for this
+        user. A hash created before a secret key rotation must keep working
+        while the previous key is listed in SECRET_KEY_FALLBACKS, so the
+        comparison covers every configured key and not just SECRET_KEY.
+        """
+        if not session_hash:
+            return False
+        keys = (settings.SECRET_KEY, *settings.SECRET_KEY_FALLBACKS)
+        return any(
+            constant_time_compare(
+                session_hash,
+                salted_hmac(
+                    SESSION_AUTH_HASH_SALT, self.password, key, algorithm="sha256"
+                ).hexdigest(),
+            )
+            for key in keys
+        )
+
     @classmethod
     def get_email_field_name(cls):
         try:
diff --git a/tests/auth_tests/test_auth_backends.py b/tests/auth_tests/test_auth_backends.py
index a535f32..f1e214b 100644
--- a/tests/auth_tests/test_auth_backends.py
+++ b/tests/auth_tests/test_auth_backends.py
@@ -1,19 +1,23 @@
 import sys
 from datetime import date
+from importlib import import_module
 from unittest import mock
 
+from django.conf import settings
 from django.contrib.auth import (
     BACKEND_SESSION_KEY,
+    HASH_SESSION_KEY,
     SESSION_KEY,
     _clean_credentials,
     authenticate,
     get_user,
     signals,
 )
+from django.contrib.auth.base_user import SESSION_AUTH_HASH_SALT
 from django.contrib.auth.backends import BaseBackend, ModelBackend
+from django.contrib.contenttypes.models import ContentType
 from django.contrib.auth.hashers import MD5PasswordHasher
 from django.contrib.auth.models import AnonymousUser, Group, Permission, User
-from django.contrib.contenttypes.models import ContentType
 from django.core.exceptions import ImproperlyConfigured, PermissionDenied
 from django.http import HttpRequest
 from django.test import (
@@ -23,6 +27,7 @@ from django.test import (
     modify_settings,
     override_settings,
 )
+from django.utils.crypto import salted_hmac
 from django.views.debug import technical_500_response
 from django.views.decorators.debug import sensitive_variables
 
@@ -914,7 +919,7 @@ class AllowAllUsersModelBackendTest(TestCase):
     Inactive users may authenticate with the AllowAllUsersModelBackend.
     """
 
-    user_credentials = {"username": "test", "password": "test"}
+    user_credentials = {"username": "test", "password": "[REDACTED]"}
 
     @classmethod
     def setUpTestData(cls):
@@ -932,3 +937,57 @@ class AllowAllUsersModelBackendTest(TestCase):
         request.session = self.client.session
         user = get_user(request)
         self.assertEqual(user, self.user)
+
+    @override_settings(
+        SECRET_KEY="newsecretkey",
+        SECRET_KEY_FALLBACKS=["oldsecretkey"],
+    )
+    def test_get_user_with_secret_key_fallbacks(self):
+        """
+        A session hash created while an older key was SECRET_KEY stays valid
+        after that key moves to SECRET_KEY_FALLBACKS.
+        """
+        # The hash stored at login while the previous key was SECRET_KEY.
+        old_hash = salted_hmac(
+            SESSION_AUTH_HASH_SALT,
+            self.user.password,
+            "oldsecretkey",
+            algorithm="sha256",
+        ).hexdigest()
+        engine = import_module(settings.SESSION_ENGINE)
+        session = engine.SessionStore()
+        session[SESSION_KEY] = self.user.id
+        session[BACKEND_SESSION_KEY] = (
+            "django.contrib.auth.backends.AllowAllUsersModelBackend"
+        )
+        session[HASH_SESSION_KEY] = old_hash
+        session.save()
+
+        request = HttpRequest()
+        request.session = session
+        self.assertEqual(get_user(request), self.user)
+
+    @override_settings(SECRET_KEY="newsecretkey", SECRET_KEY_FALLBACKS=[])
+    def test_get_user_without_valid_secret_key_fallback(self):
+        """
+        Once the old key is removed from SECRET_KEY_FALLBACKS, its session
+        hash no longer validates.
+        """
+        old_hash = salted_hmac(
+            SESSION_AUTH_HASH_SALT,
+            self.user.password,
+            "oldsecretkey",
+            algorithm="sha256",
+        ).hexdigest()
+        engine = import_module(settings.SESSION_ENGINE)
+        session = engine.SessionStore()
+        session[SESSION_KEY] = self.user.id
+        session[BACKEND_SESSION_KEY] = (
+            "django.contrib.auth.backends.AllowAllUsersModelBackend"
+        )
+        session[HASH_SESSION_KEY] = old_hash
+        session.save()
+
+        request = HttpRequest()
+        request.session = session
+        self.assertTrue(get_user(request).is_anonymous)
```

</details>

<details><summary><b>Prompt given to the editor</b></summary>

```text
SECRET_KEY_FALLBACKS is not used for sessions
Description
	
I recently rotated my secret key, made the old one available in SECRET_KEY_FALLBACKS and I'm pretty sure everyone on our site is logged out now.
I think the docs for ​SECRET_KEY_FALLBACKS may be incorrect when stating the following:
In order to rotate your secret keys, set a new SECRET_KEY and move the previous value to the beginning of SECRET_KEY_FALLBACKS. Then remove the old values from the end of the SECRET_KEY_FALLBACKS when you are ready to expire the sessions, password reset tokens, and so on, that make use of them.
When looking at the Django source code, I see that the ​salted_hmac function uses the SECRET_KEY by default and the ​AbstractBaseUser.get_session_auth_hash method does not call salted_hmac with a value for the secret keyword argument.
```

</details>

## Machine-recorded proof (from the editor's chat log)

- **Model that actually answered:** `or-qwen4-35b-a3b`
- **Upstream-lookup indicators found:** 0
- Full tool/command list: [agent-trace.md](agent-trace.md)

## Run integrity

- [x] One attempt, fresh chat, original prompt only
- [x] No hints, edits or retries
- [ ] No lookup of the upstream fix
- [x] Graded by the official SWE-bench Docker harness, not by the editor's own claim

<sub>Generated from the official grading output.</sub>
