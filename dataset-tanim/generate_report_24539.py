"""Generate the SWE-bench Verified report PDF for sympy__sympy-24539 (position 498)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-498-Report.pdf"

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


problem = """`PolyElement.as_expr()` not accepting symbols
The method `PolyElement.as_expr()`

https://github.com/sympy/sympy/blob/193e3825645d93c73e31cdceb6d742cc6919624d/sympy/polys/rings.py#L618-L624

is supposed to let you set the symbols you want to use, but, as it stands, either you pass the wrong number of symbols, and get an error message, or you pass the right number of symbols, and it ignores them, using `self.ring.symbols` instead:

```python
>>> from sympy import ring, ZZ, symbols
>>> R, x, y, z = ring("x,y,z", ZZ)
>>> f = 3*x**2*y - x*y*z + 7*z**3 + 1
>>> U, V, W = symbols("u,v,w")
>>> f.as_expr(U, V, W)
3*x**2*y - x*y*z + 7*z**3 + 1
```
"""

story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 498"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-24539"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "193e3825645d93c73e31cdceb6d742cc6919624d (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified API row 497 / position 498. Problem statement SHA-256: c45c55bcffb2b526d21ed6b0c8d19976455280d6ce9343f7f2d62d96c3d3e037."],
        ["FAIL_TO_PASS", "test_PolyElement_as_expr"],
        ["PASS_TO_PASS", "62 tests; full identifiers preserved in reports-tanim/evidence-24539/meta.json"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24539:latest"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(problem).replace("\n", "<br/>"), CODE),
    Paragraph(
        "The complete verbatim statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-498/problem_statement.txt</font> and "
        "<font face='Courier'>reports-tanim/evidence-24539/problem_statement.txt</font>. "
        "No hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-498/repo — fresh isolated clone"],
        ["Checkout", "193e3825645d93c73e31cdceb6d742cc6919624d; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, hypothesis 6.82.0, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "puku-ai-2.8 (actual active model); displayed effort was not programmatically observable. The requested Puku-ai 2.7 Auto selection was not available or verified in this execution session."],
        ["Agent execution", "Solved in-session by the Puku Agent operating on the isolated repository path. A separate visible fresh editor window could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T10:10:57Z"],
        ["End (UTC)", "2026-12-29T10:11:14Z"],
        ["Elapsed", "17s from problem reproduction through the agent's final source patch; local and official verification followed after the timer stopped"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/polys/rings.py</font> "
        "(+3/−2). <font face='Courier'>PolyElement.as_expr</font> combined the symbol-count "
        "validation and default-symbol selection in one conditional: a correctly sized explicit "
        "argument tuple entered the <font face='Courier'>else</font> branch and was overwritten by "
        "<font face='Courier'>self.ring.symbols</font>. The fix nests length validation under the "
        "truthy-symbol branch, so valid explicit symbols are retained while an invalid count still "
        "raises and an empty argument list still selects ring symbols.", BODY),
    kv_table([
        ["Modified files", "sympy/polys/rings.py (+3/−2)"],
        ["Patch", "reports-tanim/agent-patch-24539.diff; source-only; MD5 5d56ec7e6ab97a64a1102b0e306caff0; SHA-256 1fb2903c7c2193ac0565ef2ab2b1d654b4af14d5d5c75677f59ba6cd10f09edd"],
        ["Sandbox identifier", "task-498"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "The pristine base reproduced the report exactly: "
        "<font face='Courier'>f.as_expr(U, V, W)</font> returned "
        "<font face='Courier'>3*x**2*y - x*y*z + 7*z**3 + 1</font> instead of using U, V, W. "
        "With the official test patch and pristine source, the target file produced 1 failed, "
        "63 passed, process exit 1; the failure was "
        "<font face='Courier'>test_PolyElement_as_expr</font>. With the fix and official test patch, "
        "the same file produced 64 passed, process exit 0. The reported expression returned "
        "<font face='Courier'>3*u**2*v - u*v*w + 7*w**3 + 1</font>.", BODY),
    Paragraph(
        "Wider A/B over <font face='Courier'>sympy/polys</font>: base source with the official "
        "test patch produced 1 failed, 1229 passed, 3 xfailed, process exit 1; fixed source without "
        "the official test patch produced 1230 passed, 3 xfailed, process exit 0. The source-only "
        "fixed target file produced 64 passed, process exit 0. The wider fixed run had no failures "
        "or regressions in the measured package.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku498"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24539:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 62/62; patch_successfully_applied true; infra_failure false; in-image 64 passed; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-24539/"],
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
    title="SWE-bench Verified — sympy__sympy-24539 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-24539",
    "193e3825645d",
    "Finished",
    "resolved: true",
    "17s",
    "1.110.29",
    "puku-ai-2.8",
    "puku498",
    "test_PolyElement_as_expr",
    "1230 passed",
    "PASS_TO_PASS 62/62",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
