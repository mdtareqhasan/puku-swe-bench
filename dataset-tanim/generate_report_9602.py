"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9602 (position 421)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sphinx-doc__sphinx-9602_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 421"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9602"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "6c38f68dae221e8cfc70c137974b8b88bd3baaab (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "336605b8e4b14c5da9f4d872fb730dc6894edb77"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl and TASK_METADATA_421_500.json)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_parse_annotation_Literal (1 test)"],
    ["PASS_TO_PASS", "45 tests (official list executed in full)"],
]))

story.append(Paragraph(
    "<b>Nitpick warnings with typing.Literal.</b> When nitpicky mode is enabled, values inside "
    "typing.Literal[...] subscripts are treated as class references: Sphinx emits 'py:class "
    "reference target not found' warnings for literal values such as True, False and 0, and a "
    "quoted annotation like 'Literal[True]' collapses into one opaque cross-reference instead of "
    "the subscript structure. Expected: Literal[...] renders as a py:class reference to Literal "
    "with its arguments as plain text; quoted annotations render identically to unquoted ones; "
    "no spurious nitpick warnings for literal values. (Full verbatim statement preserved in the "
    "dataset mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T02:41:45Z"],
    ["End (UTC)", "2026-12-23T02:57:38Z"],
    ["Elapsed time", "15 m 53 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: _parse_annotation() in sphinx/domains/python.py unparsed every AST node "
    "including Constant literals inside Subscript slices, then converted ALL Text nodes to "
    "py:class pending_xrefs — so Literal values (True, False, 0, 'abc') became bogus class "
    "references. Quoted annotations ('Literal[True]') arrived as a string Constant whose value "
    "fell through to a single opaque xref. Fix (sphinx/domains/python.py, +87/−2): (1) added "
    "literal_subscript_names() to detect Literal / typing.Literal subscripts (incl. Attribute "
    "chains); (2) Literal element rendering via render_literal_value() — constants render as "
    "plain Text(repr(value)) marked keep-as-text (excluded from xref conversion), Name elements "
    "still become cross-references, other forms fall back to the previous single-xref behavior; "
    "(3) quoted forward-reference Constants re-parse their string value recursively so "
    "'Literal[True]' produces the same node structure as Literal[True].", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/domains/python.py (+87/−2)"],
    ["Patch artifact", "reports-tanim/agent-patch-9602.diff (6,622 B)"],
    ["Changes ZIP", "reports-tanim/sphinx-doc__sphinx-9602-changes.zip (13,541 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.12.3 (.venv-test) with pinned "
    "deps (docutils-compatible sphinxcontrib pins, alabaster 0.7.12, setuptools&lt;70, imagesize, "
    "html5lib). Official test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P tests/test_domain_py.py::test_parse_annotation_Literal FAILED at base "
    "('The node [2] is not True' — value rendered as a py:class xref). With the fix: PASSED. "
    "tests/test_domain_py.py: 46 passed. The test-patch change was reverted afterwards so the "
    "saved patch is source-only.", BODY))
story.append(Paragraph(
    "Nitpick A/B (temp project, three function signatures using bare, quoted and typing-qualified "
    "Literal): BASE tree with -n emitted 5 warnings ('py:class reference target not found: True', "
    "'Literal[False]', '0', '1', 'abc'); FIXED tree with -n -W: build succeeded, zero warnings "
    "(exit 0 under -W where base exits non-zero). Full regression A/B (complete tests/, fixed tree "
    "vs stashed base): 21 failed / 1692 passed / 22 skipped on BOTH sides; diff of FAILED lists: "
    "IDENTICAL FAILURE SETS — all 21 pre-existing environment-related failures (linkcheck TLS, "
    "Pygments markup, locale/date formatting, inspect signature repr) present identically without "
    "the fix.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-9602.diff; A/B failure lists /tmp/{base,fixed}_failures.txt; nitpick builds /tmp/nit421/out_{base,fixed}"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. typing.Literal[...] annotations now render with the Literal target as the "
    "only cross-reference and their arguments as plain literal text — bare, quoted and "
    "typing-qualified forms all behave identically, and nitpicky-mode builds are warning-free for "
    "these annotations. Limitations: (1) official verifier not exercised → resolved: N/A; (2) the "
    "separate fresh-chat agent launch with visible model picker could not be performed from this "
    "automation session (standing deviation, recorded); (3) no screenshot tooling in-session — "
    "terminal/file evidence only; (4) the 21 identical full-suite failures are pre-existing "
    "environment issues unrelated to this change (identical on base); (5) clone emitted the known "
    "non-fatal wrongenc.inc encoding warnings (checkout extraction artifact).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9602 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9602", "6c38f68dae221e", "Finished", "N/A", "15 m 53 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")