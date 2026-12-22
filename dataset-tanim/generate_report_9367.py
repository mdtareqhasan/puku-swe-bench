"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9367 (position 418)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9367_Puku-Editor-Report.pdf"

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
    ["Benchmark date", "2026-12-22 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 418"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9367"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "6918e69600810a4664e53653d6ff0290c3c4a788 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_pycode_ast.py::test_unparse[(1,)-(1,)]"],
    ["PASS_TO_PASS", "25 tests in tests/test_pycode_ast.py (test_unparse parametrizations: a, os.path, 1, b'bytes', object(), 1234_0, dict, ..., Tuple[int, ...], ~, lambda, [1, 2], ... plus the suite's other cases; 41 collected at base all passed)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "<b>1-element tuple rendered incorrectly.</b> Followup to #7964 (addressed in #8265): the "
    "special case of a 1-element tuple is still not handled correctly — <b>(1,)</b> is rendered as "
    "<b>(1)</b>, but should keep the trailing comma. To reproduce, add the testcase "
    "<b>\"(1,)\", \"(1,)\"</b> (Tuple (single element)) to tests/test_pycode_ast.py. (Full verbatim "
    "statement preserved in the dataset mirror; the complete text was submitted to the agent "
    "unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:56:09Z"],
    ["End (UTC)", "2026-12-22T12:04:39Z"],
    ["Elapsed time", "8 m 30 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: sphinx.pycode.ast.Unparser.visit_Tuple joined all elements with ', ' and wrapped "
    "them in parentheses, so a 1-element tuple (1,) unparse-rendered as (1) — a parenthesised "
    "scalar, not a tuple. Fix (sphinx/pycode/ast.py, +5/−1): a leading len(node.elts) == 1 branch "
    "emits the trailing comma — '(1,)' — keeping the empty () and multi-element cases unchanged.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/pycode/ast.py (+5/−1)"],
    ["Patch artifact", "reports/agent-patch-9367.diff (737 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9367-changes.zip (2557 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned deps "
    "(docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60); repo "
    "installed editable. Baseline tests/test_pycode_ast.py: 41 passed at base. Note: an early "
    "probe called unparse('(1,)') on the raw string, which parses to a Str node and therefore "
    "already round-tripped '(1,)' — the real bug lives in the AST path used by the official test "
    "(ast.parse → unparse(module.body[0].value, source)); the official-shaped temp test reproduced "
    "it exactly ('+ (1)' diff at base).", BODY))
story.append(Paragraph(
    "F2P-equivalent temp test (official parametrized shape ('(1,)', '(1,)')): FAILED at base with "
    "rendered '(1)' → PASSED with the fix. A/B via git stash confirmed. With the fix, "
    "test_pycode_ast + test_pycode_parser + test_pycode: 79 passed (all official P2P included).", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fix vs stashed base, excluding network-flaky "
    "test_ext_extlinks.py; a venv-local _testcapi shim was added for uv's stripped CPython 3.9 so "
    "test_util_inspect.py can collect — env-only, not a repo change). After excluding the "
    "network-flaky linkcheck cases the FAILED lists are byte-identical: 'NON-LINKCHECK FAILURE SETS "
    "IDENTICAL' — the same 9 pre-existing failures on both sides (test_config.py::test_needs_sphinx, "
    "test_directive_code.py::test_literal_include_linenos, ::test_linenothreshold, "
    "test_ext_viewcode.py::test_viewcode, test_highlighting.py::test_default_highlight, two "
    "test_intl.py translation tests, test_theming.py::test_theme_api, test_util_i18n.py::"
    "test_format_date).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9367.diff; A/B failure diffs in /tmp/f418-{fix,base}.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. 1-element tuples now render with the trailing comma ((1,) stays (1,)) in "
    "sphinx's AST unparser. Limitations: (1) official verifier not runnable locally → resolved: N/A; "
    "(2) the official F2P parametrized case does not exist at the base commit and no test_patch "
    "mirror is available locally — the exact official-shaped case was used as a temporary test and "
    "removed after A/B; (3) a venv-local _testcapi shim was required for full-suite collection "
    "(env-only); (4) the separate fresh-chat agent launch with visible model picker could not be "
    "performed from this automation session (standing deviation, recorded).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9367 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9367", "6918e6960081", "Finished", "N/A", "(1,)", "8 m 30 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")