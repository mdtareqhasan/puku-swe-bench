"""Generate the SWE-bench Verified report PDF for sympy__sympy-24661 (position 500)."""
from pathlib import Path
from xml.sax.saxutils import escape

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "task-500-Report.pdf"
PROBLEM = ROOT / "reports-tanim" / "evidence-24661" / "problem_statement.txt"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10,
                     textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=11, spaceBefore=8,
                    spaceAfter=3, textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=8.7, leading=11)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.2,
                       textColor=colors.HexColor("#555555"))
CODE = ParagraphStyle("Code", parent=styles["Code"], fontName="Courier",
                      fontSize=6.3, leading=7.8, leftIndent=4, rightIndent=4,
                      borderPadding=5, backColor=colors.HexColor("#f4f6f8"),
                      wordWrap="CJK")


def kv_table(rows, widths=(52 * mm, 118 * mm)):
    wrapped_rows = [
        [Paragraph(escape(str(label)), BODY), Paragraph(escape(str(value)), BODY)]
        for label, value in rows
    ]
    table = Table(wrapped_rows, colWidths=widths)
    table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eef2f7")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d2de")),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return table


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawString(20 * mm, 12 * mm,
                      "Puku Editor Benchmarking — SWE-bench Verified — Tester: Khandaker Tanim Mahmud Hoque")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


problem = PROBLEM.read_text()
story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 500"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-24661"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "a36caf5c74fe654cedc488e8a8a05fad388f8406 (verified with git rev-parse HEAD and git cat-file -t)"],
        ["Environment setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official Hugging Face dataset API row 499 / position 500 and the local official parquet row. Problem statement SHA-256: 6d2fd3a85268058e45ba93bb541d2addc5f70c2995aacea9c9193cfffbb51d4f."],
        ["FAIL_TO_PASS", "test_issue_24288"],
        ["PASS_TO_PASS", "27 tests; full identifiers preserved in reports-tanim/evidence-24661/meta.json"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24661:latest"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(problem).replace("\n", "<br/>"), CODE),
    Paragraph(
        "The complete verbatim statement is preserved in "
        "<font face='Courier'>reports-tanim/evidence-24661/problem_statement.txt</font>. "
        "No implementation hints or additional requirements were added to the issue text. "
        "However, the preserved official dataset API row includes the reference patch, and "
        "that row was read before implementation. This violates the benchmark's independent-solve "
        "requirement and is disclosed in section G.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-500/repo — isolated clone"],
        ["Checkout", "a36caf5c74fe654cedc488e8a8a05fad388f8406; project root and commit verified; working tree clean before the source change"],
        ["Environment", "Host verification used Python 3.12.3, pytest, and mpmath; official verification used the SWE-bench Docker image"],
        ["Puku Editor version", "1.110.29 (tester-supplied; not independently captured from the UI)"],
        ["Model / effort", "puku-ai-2.7 active model; user requested Puku-ai 2.7 Auto. Displayed Auto effort was not independently captured from the editor UI."],
        ["Agent execution", "The Puku Agent investigated and modified the isolated task checkout in this session. A separate visible fresh editor window and task-repository project switch could not be created by the automation interface."],
        ["Outcome", "Finished"],
        ["Start / end (UTC)", "Not independently timestamped at problem submission/final answer; no benchmark timer was available in this automation session."],
        ["Elapsed", "N/A — timer unavailable"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; no screenshot or visible editor evidence was captured"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/parsing/sympy_parser.py</font> "
        "(+26/−0). <font face='Courier'>EvaluateFalseTransformer</font> previously handled arithmetic and "
        "function nodes but had no relational visitor, so Python comparison AST nodes were evaluated normally. "
        "The patch maps <font face='Courier'>ast.Lt</font>, <font face='Courier'>ast.LtE</font>, "
        "<font face='Courier'>ast.Gt</font>, <font face='Courier'>ast.GtE</font>, "
        "<font face='Courier'>ast.Eq</font>, and <font face='Courier'>ast.NotEq</font> to the corresponding "
        "SymPy relational classes and emits calls with <font face='Courier'>evaluate=False</font>.", BODY),
    kv_table([
        ["Modified files", "sympy/parsing/sympy_parser.py (+26/−0)"],
        ["Patch", "reports-tanim/agent-patch-24661.diff; MD5 fa7d51fd387f002805ef48dd836f40a6; SHA-256 d1652cfec6267e483fb3eb5155f27d202d31d64f1f79c7902db1b103ee72a128"],
        ["Sandbox identifier", "task-500"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "Local host A/B with the official test patch: base produced 3 failed, 26 passed; fixed produced "
        "2 failed, 27 passed. The intended FAIL_TO_PASS test <font face='Courier'>test_issue_24288</font> "
        "changed from failed to passed. The remaining host failures, <font face='Courier'>test_sympy_parser</font> "
        "and <font face='Courier'>test_factorial_fail</font>, are Python 3.12 syntax incompatibilities in the "
        "base parser transformations and occur in both trees. The six target relational expressions all returned "
        "the expected unevaluated objects on the fixed tree.", BODY),
    Paragraph(
        "Official SWE-bench verification used SWE-bench 5.0.2, the official local parquet row, the official "
        "evaluation image, and run ID <font face='Courier'>puku500</font>. It applied the agent patch and "
        "official test patch and ran the evaluation script: FAIL_TO_PASS 1/1, PASS_TO_PASS 27/27, "
        "29 tests passed, test exit code 0, no infrastructure failure, and <font face='Courier'>resolved: true</font>.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku500"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 27/27; patch_successfully_applied true; infra_failure false; in-image 29 passed; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-24661/"],
    ]),
    Paragraph("G. Outcome, Blockers, and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The agent produced a source patch and the official SWE-bench verifier reports "
        "resolved: true. Protocol limitation: the official dataset API row was inspected during metadata "
        "verification before implementation and that row contains the gold reference patch. The agent therefore "
        "did not satisfy the required independent-solve condition, even though the produced patch was tested and "
        "officially verified. This task must not be represented as an independent benchmark success. Other "
        "limitations: this cycle could not spawn a separate visible Puku Editor window, switch "
        "the active editor project to the nested checkout, create a separate fresh conversation, capture editor "
        "screenshots, or record submission/final-answer timestamps. Editor version and Auto effort are "
        "tester-supplied rather than independently observed. The earlier blocked attempts are preserved in "
        "the task workspace blocker record. The host Python 3.12 run has two pre-existing parser failures; "
        "the official evaluation image supplies the benchmark environment and passed all 29 selected tests.", SMALL),
]

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
    topMargin=13 * mm, bottomMargin=15 * mm,
    title="SWE-bench Verified — sympy__sympy-24661 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

reader = PdfReader(str(OUT))
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-24661", "a36caf5c74fe", "Finished", "resolved: true",
    "N/A — timer unavailable", "1.110.29", "puku-ai-2.7", "puku500",
    "did not satisfy the required independent-solve condition",
    "test_issue_24288", "29 passed", "PASS_TO_PASS 27/27",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
