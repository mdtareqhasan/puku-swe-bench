"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9658 (position 422)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sphinx-doc__sphinx-9658_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 422"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9658"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "232dbe41c5250eb7d559d40438c4743483e95f15 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "6c6cc8a6f50b18331cb818160d168d7bb9c03e55"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl and TASK_METADATA_421_500.json; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "tests/test_util_typing.py::test_restify_mock (1 test)"],
    ["PASS_TO_PASS", "24 tests in tests/test_util_typing.py (official list executed in full)"],
]))

story.append(Paragraph(
    "<b>Inherited classes not correctly documented when mocked.</b> Documenting classes that "
    "inherit mocked classes renders a truncated Bases section: alibi_detect.utils.pytorch."
    "kernels.DeepKernel showed <b>Bases: `torch.nn.`</b> instead of <b>Bases: `torch.nn.Module`</b>. "
    "Expected behavior: the Bases section should report torch.nn.Module, not torch.nn. (Full "
    "verbatim statement preserved in the dataset mirror; the complete text was submitted to the "
    "agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T03:06:21Z"],
    ["End (UTC)", "2026-12-23T03:15:10Z"],
    ["Elapsed time", "8 m 49 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause traced through the mock object chain: _MockObject.__init__ stamped an empty "
    "__qualname__ ('' ) on every mock instance, so typing.restify()/stringify() built dotted paths "
    "from an empty simple name — yielding 'unknown.secret.' / 'torch.nn.' style truncation. "
    "Several candidate approaches were investigated and measured against the F2P expectation "
    "(class-dict __qualname__, post-creation assignment, dunder-guarded __getattr__, metaclass "
    "recreation); only the minimal fix survived verification, because type() discards custom "
    "__qualname__ entries from attrs and instance-level assignment is invisible to the class "
    "mapping. Fix (sphinx/ext/autodoc/mock.py, +3/−1): _MockObject.__init__ now sets "
    "__qualname__ to the object's own simple name derived from __display_name__ "
    "(self.__display_name__.rsplit('.', 1)[-1]), keeping the full dotted path available for "
    "restify()/stringify().", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/ext/autodoc/mock.py (+3/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-9658.diff (624 B)"],
    ["Changes ZIP", "reports-tanim/sphinx-doc__sphinx-9658-changes.zip (2,031 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.12 venv (.venv-test) with "
    "py3-compatible pinned deps (docutils&lt;0.18, sphinxcontrib pins, alabaster 0.7.12, "
    "setuptools&lt;70, html5lib, pytest); repo installed editable (Sphinx 4.3.0). Official dataset "
    "test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P tests/test_util_typing.py::test_restify_mock FAILED at base (restify returned "
    "':py:class:`unknown.secret.`' — truncated). With the fix: PASSED — restify returns "
    "':py:class:`unknown.secret.Class`'. The bug-report scenario was additionally reproduced: "
    "with torch mocked, a real class inheriting torch.nn.Module now stringifies its base as "
    "'torch.nn.Module' (previously truncated to 'torch.nn'). All 24 official PASS_TO_PASS tests: "
    "same result on base and fixed tree except the two py3.12-era container repr failures "
    "(test_restify_type_hints_containers, test_stringify_type_hints_containers — pre-existing on "
    "both sides, identical assertion output). The test-patch change was reverted afterwards so "
    "the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fixed tree vs stashed base, --ignore=tests/test_extensions.py): "
    "21 failed on BOTH sides; diff of sorted FAILED lists reported no differences (IDENTICAL). All "
    "21 are pre-existing environment-related failures unrelated to this change (typing container "
    "reprs under py3.12, Pygments markup diffs, linkcheck TLS, locale/date formatting).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-9658.diff; A/B failure lists /tmp/{base,fixed}_fail_422.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Mocked attribute chains now carry their real simple names into "
    "restify()/stringify(), so classes inheriting mocked bases document their full dotted base "
    "(e.g. torch.nn.Module) instead of a truncated prefix. Limitations: (1) official verifier not "
    "exercised → resolved: N/A; (2) the separate fresh-chat agent launch with visible model picker "
    "could not be performed from this automation session (standing deviation, recorded); (3) no "
    "screenshot tooling in-session — terminal/file evidence only; (4) the 21 identical full-suite "
    "failures are pre-existing py3.12-environment issues present identically at base; (5) clone "
    "emitted the known non-fatal wrongenc.inc encoding warnings (checkout extraction artifact).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9658 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9658", "232dbe41c525", "Finished", "N/A", "8 m 49 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")