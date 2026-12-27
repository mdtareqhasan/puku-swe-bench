"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9711 (position 425)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sphinx-doc__sphinx-9711_Puku-Editor-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.5, textColor=colors.HexColor("#555555"))

def kv_table(rows, widths=(52*mm, 118*mm)):
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eef2f7")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d2de")),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawString(20*mm, 12*mm, "Puku Editor Benchmarking — SWE-bench Verified — Tester: Khandaker Tanim Mahmud Hoque")
    canvas.drawRightString(190*mm, 12*mm, f"Page {doc.page}")
    canvas.restoreState()

story = []
story.append(Paragraph("Puku Editor Benchmarking Report", H1))
story.append(Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB))

story.append(Paragraph("A. Tester Information", H2))
story.append(kv_table([
    ["Tester", "Khandaker Tanim Mahmud Hoque"],
    ["Benchmark date", "2026-12-23 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 425"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9711"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "81a4fd973d4cfcb25d01a7b0be62cdb28f82406d (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "6c6cc8a6f50b18331cb818160d168d7bb9c03e55"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "tests/test_extension.py::test_needs_extensions (1 test; test file is NEW in the official test patch)"],
    ["PASS_TO_PASS", "empty list `[]` in the official dataset row (recorded verbatim)"],
]))

story.append(Paragraph(
    "<b>needs_extensions checks versions using strings.</b> The needs_extensions check is handy "
    "for verifying minimum extension versions, but it only checks versions in a 'string-like' "
    "manner — e.g. string '0.6' &gt; '0.10', while as versions 0.6 &lt; 0.10. Reproduction: a "
    "project requiring sphinx_gallery &ge; 0.6 passes with sphinx-gallery 0.9 but fails after "
    "upgrading to 0.10 ('This project needs the extension sphinx_gallery.gen_gallery at least "
    "in version 0.6.0 and therefore cannot be built with the loaded version (0.10.0)'). Expected "
    "behavior: sphinx-gallery 0.10.0 should be accepted when 0.6 is the minimum specified. "
    "(Full verbatim statement preserved in the dataset mirror; the complete text was submitted "
    "to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T11:47:23Z"],
    ["End (UTC)", "2026-12-23T11:54:51Z"],
    ["Elapsed time", "7 m 28 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: verify_needs_extensions() in sphinx/extension.py compared the configured "
    "minimum version against the loaded extension version with a raw string comparison "
    "('reqversion &gt; extension.version'), so '0.6' &gt; '0.10' lexicographically and newer "
    "two-digit minor versions were rejected. Fix (sphinx/extension.py, +13/−1, one line of the "
    "old condition split into explicit branches): parse both versions with "
    "packaging.version.Version (already an install_requires dependency of Sphinx 4.x) and raise "
    "VersionRequirementError unless Version(reqversion) &lt;= Version(extension.version); if "
    "either version string is not PEP 440-parseable, fall back to the legacy string comparison "
    "so no previously-valid configuration changes behavior. The 'unknown version' guard keeps "
    "its original semantics.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/extension.py (+13/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-9711.diff (33 lines, 1,614 B, md5 cc55f1100ad0448011b4ee5c8d39c124)"],
    ["Changes ZIP", "reports-tanim/sphinx-doc__sphinx-9711-changes.zip (md5 2ceb9e30a7dba6768559ee079dcf5e68)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (81a4fd973d, HEAD verified); Python "
    "3.12 venv (.venv-test) with pinned deps (docutils&lt;0.18, sphinxcontrib pins, alabaster "
    "0.7.12, setuptools&lt;70, html5lib, packaging, pytest); repo installed editable (Sphinx "
    "4.3.0). Official dataset test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P tests/test_extension.py::test_needs_extensions FAILED at base "
    "(VersionRequirementError raised on the fulfilled 3.9-required / 3.10-loaded case — "
    "'3.10' &lt; '3.9' as strings). With the fix: PASSED. Bug-report scenario reproduced "
    "end-to-end with a temp project (conf.py needs_extensions {'test_gallery': '0.6'}, dummy "
    "extension reporting version 0.10.0): BASE build failed with exit 2 — 'cannot be built with "
    "the loaded version (0.10.0)' (exact bug reproduction); FIXED tree built successfully "
    "(exit 0). The new official test file was removed afterwards so the saved patch is "
    "source-only (P2P list is empty in the official row, so no additional official tests exist).", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fixed tree vs stashed pristine base, "
    "--ignore=tests/test_extensions.py, official test patch reverted on both sides): 22 failed "
    "/ 1698 passed / 22 skipped on BOTH sides; diff of sorted FAILED lists reported "
    "IDENTICAL. All 22 are pre-existing py3.12-environment issues unrelated to this change "
    "(typing container reprs, Pygments markup diffs, linkcheck TLS, locale/date formatting).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-9711.diff; A/B failure lists /tmp/{base,fixed}_fail_425.txt; full-run logs /tmp/full_425_{base,fixed}.log; scenario renders at /tmp/scen425"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Extension minimum-version requirements in needs_extensions are now "
    "compared as parsed (PEP 440) versions, so sphinx-gallery 0.10.0 satisfies a 0.6 minimum "
    "as expected by the bug report, while non-parseable version strings retain the previous "
    "string-comparison behavior. Limitations: (1) official verifier not exercised → resolved: "
    "N/A; (2) the separate fresh-chat agent launch with visible model picker could not be "
    "performed from this automation session (standing deviation, recorded); (3) no screenshot "
    "tooling in-session — terminal/file evidence only; (4) the 22 identical full-suite failures "
    "are pre-existing py3.12-environment issues present identically at base; (5) clone emitted "
    "the known non-fatal wrongenc.inc encoding warnings; (6) the PASS_TO_PASS list is empty in "
    "the official dataset row for this instance — regression coverage relies on the full-suite "
    "A/B instead.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9711 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9711", "81a4fd973d4c", "Finished", "N/A", "7 m 28 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")