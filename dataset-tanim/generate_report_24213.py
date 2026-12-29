"""Generate the SWE-bench Verified report PDF for sympy__sympy-24213 (position 496)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-496-Report.pdf"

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


problem = """collect_factor_and_dimension does not detect equivalent dimensions in addition
Code to reproduce:

```python
from sympy.physics import units
from sympy.physics.units.systems.si import SI

v1 = units.Quantity('v1')
SI.set_quantity_dimension(v1, units.velocity)
SI.set_quantity_scale_factor(v1, 2 * units.meter / units.second)

a1 = units.Quantity('a1')
SI.set_quantity_dimension(a1, units.acceleration)
SI.set_quantity_scale_factor(a1, -9.8 * units.meter / units.second**2)

t1 = units.Quantity('t1')
SI.set_quantity_dimension(t1, units.time)
SI.set_quantity_scale_factor(t1, 5 * units.second)

expr1 = a1*t1 + v1
SI._collect_factor_and_dimension(expr1)
```

Results in:

```text
ValueError: Dimension of "v1" is Dimension(velocity), but it should be Dimension(acceleration*time)
```"""

story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 496"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-24213"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "e8c22f6eac7314be8d92590bfff92ced79ee03e2 (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified row 496 of 500 in instance_id order. Problem statement: 1023 bytes, SHA-256 643ce391df54dc5676bb5ccb2bc1f1a1963be8b0f54cee9bc816a1fe1ca2310b."],
        ["FAIL_TO_PASS", "test_issue_24211"],
        ["PASS_TO_PASS", "31 tests; full identifiers are preserved in reports-tanim/evidence-24213/meta.json"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(problem).replace("\n", "<br/>"), CODE),
    Paragraph(
        "The complete verbatim 1023-byte statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-496/problem_statement.txt</font> and "
        "<font face='Courier'>reports-tanim/evidence-24213/problem_statement.txt</font>. "
        "No hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-496/repo — fresh isolated clone"],
        ["Checkout", "e8c22f6eac7314be8d92590bfff92ced79ee03e2; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, hypothesis 6.82.0, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "puku-ai-2.8 (actual active model); displayed effort was not programmatically observable. The requested Puku-ai 2.7 Auto selection was not available or verified in this execution session."],
        ["Agent execution", "Solved in-session by the Puku Agent. A separate fresh chat and visible model picker could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T09:33:46Z"],
        ["End (UTC)", "2026-12-29T09:35:28Z"],
        ["Elapsed", "1m42s covering reproduction, root-cause analysis, implementation, local tests, wider regression, and the official verifier"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/physics/units/unitsystem.py</font> "
        "(+1/−1). The Add branch of "
        "<font face='Courier'>UnitSystem._collect_factor_and_dimension</font> compared collected "
        "dimensions with structural equality. "
        "<font face='Courier'>Dimension(velocity)</font> and "
        "<font face='Courier'>Dimension(acceleration*time)</font> are different expressions but "
        "have identical dimensional dependencies. The branch now uses "
        "<font face='Courier'>DimensionSystem.equivalent_dims</font>, which compares those "
        "dependencies; factor accumulation and the error for genuinely different dimensions are "
        "unchanged.", BODY),
    kv_table([
        ["Modified files", "sympy/physics/units/unitsystem.py (+1/−1)"],
        ["Patch", "reports-tanim/agent-patch-24213.diff; source-only; MD5 6ddd2dbefda9c9381a69e5b6b522e44c"],
        ["Sandbox identifier", "task-496"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "The base reproduction matched the reported failure exactly: collecting "
        "<font face='Courier'>a1*t1 + v1</font> raised "
        "<font face='Courier'>ValueError: Dimension of \"v1\" is Dimension(velocity), but it "
        "should be Dimension(acceleration*time)</font>. With the official test patch and pristine "
        "source, the target file produced 1 failed, 32 passed, 1 xfailed, process exit 1; the "
        "failure was <font face='Courier'>test_issue_24211</font>. With the fix and official test "
        "patch, the same file produced 33 passed, 1 xfailed, process exit 0.", BODY),
    Paragraph(
        "Wider A/B over <font face='Courier'>sympy/physics/units</font>: base source produced "
        "1 failed, 71 passed, 1 xfailed, process exit 1; fixed source produced 72 passed, "
        "1 xfailed, process exit 0. The failure-set delta is exactly the target test. With the "
        "official test patch reverted, the source-only fixed tree produced 32 passed, 1 xfailed, "
        "process exit 0. The reported expression now returns "
        "<font face='Courier'>(-47.0000000000000, Dimension(acceleration*time))</font>.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku496"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24213:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 31/31; patch_successfully_applied true; infra_failure false; in-image 33 passed, 1 expected to fail; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-24213/"],
    ]),
    Paragraph("G. Outcome, Blockers, and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The official SWE-bench verifier reports resolved: true. Limitations: "
        "no separate fresh agent chat or visible model picker was available; displayed effort was "
        "not observable; no screenshot tooling was available; editor version is tester-recorded; "
        "the requested Puku-ai 2.7 Auto selection was not available or verified; no browser "
        "journey was requested or performed. The verifier retained its Docker evaluation image, "
        "which did not affect the result. No interruption occurred during the timed span.", SMALL),
]

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=20 * mm,
    rightMargin=20 * mm,
    topMargin=13 * mm,
    bottomMargin=15 * mm,
    title="SWE-bench Verified — sympy__sympy-24213 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-24213",
    "e8c22f6eac73",
    "Finished",
    "resolved: true",
    "1m42s",
    "1.110.29",
    "puku-ai-2.8",
    "puku496",
    "test_issue_24211",
    "72 passed",
    "PASS_TO_PASS 31/31",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
