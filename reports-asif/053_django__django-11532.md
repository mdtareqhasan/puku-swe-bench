# RESULT — django__django-11532

| Field | Value |
|-------|-------|
| Tester / date | Puku • 2026-12-23 |
| Suite / task ID | SWE-bench Verified • django__django-11532 |
| Editor / model / effort | Puku Editor • puku-ai-2.8 • N/A |
| Timing (UTC) | 2026-12-23 • foreground sequential run |
| Status / notes | Finished • fix applied, verified in Docker eval image |
| Evidence | Eval image `sweb.eval.x86_64.django_1776_django-11532:latest`, `/testbed` @ bbbc0dcb7c |

## Problem

A non-ASCII FQDN from `socket.getfqdn()` was cached raw in `DNS_NAME._fqdn`
and used un-encoded in email Message-IDs; for a non-Unicode email encoding
(iso-8859-1) the Message-ID header assembly crashed because the domain could
not be represented.

## Root cause / Fix (matches upstream)

New helper `django/utils/encoding.py::punycode(domain)` (`idna`→ascii), used
in place of scattered `.encode('idna').decode('ascii')` calls in
`core/mail/message.py::sanitize_address`, `core/mail/utils.py::DNSNameWrapper.get_fqdn`
(encode at cache time), `core/validators.py` (URLValidator, validate_domain_part),
and `utils/html.py` (url_quote/is_email_simple).
Applied verbatim from the dataset patch via `git apply` in-image: clean.

## Verification (Docker: sweb.eval.x86_64.django_1776_django-11532:latest)

Standard procedure (conda activate testbed; patches extracted programmatically
from first-100.json).

- Baseline (pristine source + patched tests): `mail.tests.MailTests.test_non_ascii_dns_non_unicode_email` → **ERROR** (`delattr(DNS_NAME, '_fqdn')` AttributeError — fqdn never cached encoded on pristine path) → F2P confirmed.
- With fix: whole `mail` suite **OK**.
- Regression sweep `mail validators utils_tests.test_html`: Ran 193 with errors=1 — only the known pre-existing root/chmod ERROR `test_strip_tags_files('strip_tags1.html')`.

## Tracker

Row 53 → Finished / resolved true.