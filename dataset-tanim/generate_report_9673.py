"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9673 (position 423)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sphinx-doc__sphinx-9673_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 423"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9673"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "5fb51fb1467dc5eea7505402c3c5d9b378d3b441 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "6c6cc8a6f50b18331cb818160d168d7bb9c03e55"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl and TASK_METADATA_421_500.json; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_configs.py::test_autodoc_typehints_description_no_undoc (1 test)"],
    ["PASS_TO_PASS", "24 tests in tests/test_ext_autodoc_configs.py (official list executed in full)"],
]))

story.append(Paragraph(
    "<b>autodoc_typehints_description_target not working with Napoleon.</b> With "
    "<b>autodoc_typehints = \"description\"</b> and <b>autodoc_typehints_description_target = "
    "\"documented\"</b> combined with the Napoleon plugin (Google style, "
    "napoleon_numpy_docstring = False), the return types were missing from the resulting "
    "documentation. Expected behavior: as the return is specified, the return type should be "
    "present in the documentation, either as an rtype section or as part of the return "
    "description. (Full verbatim statement preserved in the dataset mirror; the complete text "
    "was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T03:23:59Z"],
    ["End (UTC)", "2026-12-23T03:39:32Z"],
    ["Elapsed time", "15 m 33 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause traced through the reproduction: Napoleon renders a Google-style 'Returns:' "
    "section as a ':returns:' field, but augment_descriptions_with_types() in "
    "sphinx/ext/autodoc/typehints.py only recognised the singular ':return:' spelling when "
    "deciding whether a documented description existed ('has_description'). A ':returns:' "
    "field therefore looked undocumented, and under description_target='documented' no rtype "
    "was injected for functions whose return WAS described in Napoleon style. Fix "
    "(sphinx/ext/autodoc/typehints.py, +4/−2): the field-name check accepts both spellings — "
    "parts[0] in ('return', 'returns') marks the return as described, and the symmetric "
    "('rtype', 'returntype') alias is accepted for declared types.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/ext/autodoc/typehints.py (+4/−2)"],
    ["Patch artifact", "reports-tanim/agent-patch-9673.diff (839 B)"],
    ["Changes ZIP", "reports-tanim/sphinx-doc__sphinx-9673-changes.zip (1,995 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.12 venv (.venv-test) with "
    "py-compatible pinned deps (docutils&lt;0.18, sphinxcontrib pins, alabaster 0.7.12, "
    "setuptools&lt;70, html5lib, pytest); repo installed editable (Sphinx 4.3.0). Official "
    "dataset test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P tests/test_ext_autodoc_configs.py::test_autodoc_typehints_description_no_undoc "
    "FAILED at base (the decr function's user-supplied ':returns:' description did not receive "
    "an injected 'Return type: int'; actual render captured ending at 'Returns: decremented "
    "number' with no Return type block). With the fix: PASSED — 'Return type: int' present. "
    "Bug-report scenario reproduced end-to-end with a temp project (Napoleon Google style, "
    "numpy off, autodoc_typehints=description + target=documented): BASE rendered Parameters + "
    "Returns with NO 'Return type' block; FIXED tree renders the same plus 'Return type: bool'. "
    "All 24 official PASS_TO_PASS tests run in full: only pre-existing environment failures "
    "remain (see regression below). The test-patch change was reverted afterwards so the saved "
    "patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fixed tree vs stashed pristine base, "
    "--ignore=tests/test_extensions.py): 21 failed on BOTH sides; diff of sorted FAILED lists "
    "reported IDENTICAL. All 21 are pre-existing py3.12-environment issues unrelated to this "
    "change (typing container reprs, Pygments markup diffs, linkcheck TLS, locale/date "
    "formatting). The configs suite alone: fixed tree 2 failed / 23 passed, same two "
    "(test_autodoc_typehints_signature, test_autodoc_default_options) fail at base — no delta.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-9673.diff; A/B failure lists /tmp/{base,fixed}_fail_423.txt; scenario renders /tmp/r_base.txt vs /tmp/r4.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Functions with Napoleon-style documented returns now receive their "
    "'Return type' under autodoc_typehints_description_target='documented', matching the "
    "expected behavior from the bug report. Limitations: (1) official verifier not exercised → "
    "resolved: N/A; (2) the separate fresh-chat agent launch with visible model picker could "
    "not be performed from this automation session (standing deviation, recorded); (3) no "
    "screenshot tooling in-session — terminal/file evidence only; (4) the 21 identical "
    "full-suite failures are pre-existing py3.12-environment issues present identically at "
    "base; (5) clone emitted the known non-fatal wrongenc.inc encoding warnings (checkout "
    "extraction artifact).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9673 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9673", "5fb51fb1467d", "Finished", "N/A", "15 m 33 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")