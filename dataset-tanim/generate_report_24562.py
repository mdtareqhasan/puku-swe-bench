"""Generate the SWE-bench Verified report PDF for sympy__sympy-24562 (position 499)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-499-Report.pdf"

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
    wrapped_rows = []
    for label, value in rows:
        wrapped_rows.append([
            Paragraph(escape(str(label)), BODY),
            Paragraph(escape(str(value)), BODY),
        ])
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


problem = """Rational calc value error
python 3.11, sympy 1.11.1

when calc Rational('0.5', '100'), the value is 1/100100; but Rational(0.5, 100) the value is 1/200, this value is the true value, and the version of sympy 1.8 is normal
"""

story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 499"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-24562"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "b1cb676cf92dd1a48365b731979833375b188bf2 (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified API row 498 / position 499. Problem statement SHA-256: b0d650e7d0c5a65c71332089cc3c86f85c07ab1175b3847c401d8e328c520f1c."],
        ["FAIL_TO_PASS", "test_issue_24543"],
        ["PASS_TO_PASS", "105 tests; full identifiers preserved in reports-tanim/evidence-24562/meta.json"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24562:latest"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(problem).replace("\n", "<br/>"), CODE),
    Paragraph(
        "The complete verbatim statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-499/problem_statement.txt</font> and "
        "<font face='Courier'>reports-tanim/evidence-24562/problem_statement.txt</font>. "
        "No hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-499/repo — fresh isolated clone"],
        ["Checkout", "b1cb676cf92dd1a48365b731979833375b188bf2; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, hypothesis 6.82.0, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "puku-ai-2.8 (actual active model); displayed effort was not programmatically observable. The requested Puku-ai 2.7 Auto selection was not available or verified in this execution session."],
        ["Agent execution", "Solved in-session by the Puku Agent operating on the isolated repository path. A separate visible fresh editor window could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T10:29:41Z"],
        ["End (UTC)", "2026-12-29T10:30:57Z"],
        ["Elapsed", "1m16s from problem reproduction through the agent's final source patch; local and official verification followed after the timer stopped"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/core/numbers.py</font> "
        "(+3/−0). <font face='Courier'>Rational.__new__</font> normalized a non-integer "
        "<font face='Courier'>p</font> before normalizing a non-integer "
        "<font face='Courier'>q</font>. When both were decimal strings, normalization of "
        "<font face='Courier'>p</font> recursively concatenated it with the unnormalized "
        "<font face='Courier'>q</font>, producing invalid input such as "
        "<font face='Courier'>1.51.5</font>; numeric decimal input could also skew the denominator. "
        "The fix first converts a non-integer <font face='Courier'>q</font> to a Rational, then "
        "applies the existing numerator/denominator scaling to both operands.", BODY),
    kv_table([
        ["Modified files", "sympy/core/numbers.py (+3/−0)"],
        ["Patch", "reports-tanim/agent-patch-24562.diff; source-only; MD5 cf2b4df6d2a36f9cc9b1c79cff5f5ef5; SHA-256 34c1a432e543eb6257ec7b8c23358ff24017448639e2aa0bf202bbdd9128a87a"],
        ["Sandbox identifier", "task-499"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "The pristine base reproduced the report: "
        "<font face='Courier'>Rational('0.5', '100')</font> returned "
        "<font face='Courier'>1/100100</font>, while <font face='Courier'>Rational(0.5, 100)</font> "
        "returned <font face='Courier'>1/200</font>. With the official test patch and pristine "
        "source, the target file produced 1 failed, 106 passed, 1 skipped, 1 xfailed, process exit "
        "1; the failure was <font face='Courier'>test_issue_24543</font>. With the fix and official "
        "test patch, the same file produced 107 passed, 1 skipped, 1 xfailed, process exit 0. The "
        "reported expression now returns <font face='Courier'>1/200</font>.", BODY),
    Paragraph(
        "Wider A/B over <font face='Courier'>sympy/core</font>: base source with the official test "
        "patch produced 1 failed, 1910 passed, 76 skipped, 24 xfailed, process exit 1; fixed source "
        "without the official test patch produced 1910 passed, 76 skipped, 24 xfailed, process exit "
        "0. The source-only fixed target file produced 106 passed, 1 skipped, 1 xfailed, process "
        "exit 0. The wider fixed run had no failures or regressions in the measured package.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku499"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24562:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 105/105; patch_successfully_applied true; infra_failure false; in-image 107 passed, 1 skipped, 1 expected failure; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-24562/"],
    ]),
    Paragraph("G. Outcome, Blockers, and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The official SWE-bench verifier reports resolved: true. Limitations: "
        "no separately spawned editor window or visible model picker was available; displayed "
        "effort was not observable; no screenshot tooling was available; editor version is "
        "tester-recorded; the requested Puku-ai 2.7 Auto selection was not available or verified; "
        "no browser journey was requested or performed. The verifier retained its Docker "
        "evaluation image, which did not affect the result. No interruption occurred during the "
        "timed span.", SMALL),
]

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=20 * mm,
    rightMargin=20 * mm,
    topMargin=13 * mm,
    bottomMargin=15 * mm,
    title="SWE-bench Verified — sympy__sympy-24562 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-24562",
    "b1cb676cf92d",
    "Finished",
    "resolved: true",
    "1m16s",
    "1.110.29",
    "puku-ai-2.8",
    "puku499",
    "test_issue_24543",
    "1910 passed",
    "PASS_TO_PASS 105/105",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
