"""Generate the SWE-bench Verified report PDF for sympy__sympy-23950 (position 494)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-494-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10,
                     textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12,
                    spaceAfter=4, textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.5,
                       textColor=colors.HexColor("#555555"))


def kv_table(rows, widths=(52 * mm, 118 * mm)):
    table = Table(rows, colWidths=widths)
    table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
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


story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 494"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-23950"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "88664e6e0b781d0a8b5347896af74b555e92891e (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified mirror: 500 unique, instance_id-sorted rows; position 494 is sympy__sympy-23950. Problem statement: 766 bytes, SHA-256 b56221e6a6bb28b09a09c076fdba0cbf1cb9d256956c52345ec825ccd52f61db."],
        ["FAIL_TO_PASS", "test_as_set"],
        ["PASS_TO_PASS", "test_contains_basic, test_issue_6194, test_issue_10326, test_binary_symbols"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(
        "Contains.as_set returns Contains. Contains(x, Reals).as_set() returns Contains(x, Reals). "
        "This is wrong because Contains is not a set (it is a boolean). It results in failures in "
        "other places because it does not have as_relational (since it is not a set). For instance, "
        "Piecewise((6, Contains(x, Reals)), (7, True)) raises AttributeError: 'Contains' object has "
        "no attribute 'as_relational'."), BODY),
    Paragraph(
        "The complete verbatim 766-byte statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-494/problem_statement.txt</font> and used "
        "unmodified; no hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-494/repo — fresh isolated clone"],
        ["Checkout", "88664e6e0b781d0a8b5347896af74b555e92891e; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "Puku-ai 2.7 Auto (tester-recorded); displayed effort was not programmatically observable"],
        ["Agent execution", "Solved in-session by the Puku Agent. A separate fresh chat and visible model picker could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T08:08:17Z"],
        ["End (UTC)", "2026-12-29T08:11:23Z"],
        ["Elapsed", "3m06s covering reproduction, root-cause analysis, implementation, local tests, wider regression, and the official verifier"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/sets/contains.py</font> (+1/−1). "
        "<font face='Courier'>Contains.as_set()</font> previously raised "
        "<font face='Courier'>NotImplementedError</font>. A symbolic "
        "<font face='Courier'>Contains(x, set)</font> expresses that the free symbol ranges over "
        "that set, so its set representation is the second argument. The method now returns "
        "<font face='Courier'>self.args[1]</font>; set construction and Boolean evaluation are "
        "otherwise unchanged.", BODY),
    kv_table([
        ["Modified files", "sympy/sets/contains.py (+1/−1)"],
        ["Patch", "reports-tanim/agent-patch-23950.diff; source-only; MD5 a3d8167965b901510f41cabed2cafbb0"],
        ["Sandbox identifier", "task-494"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "Base reproduction with the official test patch: "
        "<font face='Courier'>test_contains.py</font> produced 1 failed, 5 passed, process exit 1; "
        "<font face='Courier'>test_as_set</font> raised the existing "
        "<font face='Courier'>NotImplementedError</font>. With the fix and official test patch, the "
        "file produced 6 passed and process exit 0. Direct reproduction returned "
        "<font face='Courier'>Reals</font> for <font face='Courier'>Contains(x, Reals).as_set()</font>, "
        "<font face='Courier'>{y}</font> for the finite-set case, and constructed "
        "<font face='Courier'>Piecewise((6, Contains(x, Reals)), (7, True))</font> without error.", BODY),
    Paragraph(
        "Wider fixed-tree regression over <font face='Courier'>sympy/sets/tests</font>, "
        "<font face='Courier'>sympy/functions/elementary/tests/test_piecewise.py</font>, and "
        "<font face='Courier'>sympy/core/tests/test_relational.py</font>: 338 passed, 8 xfailed, "
        "1 xpassed, 0 failed, process exit 0. With the official test patch reverted, the old shipped "
        "assertion still expects NotImplementedError and therefore fails as expected (1 failed, "
        "5 passed); this does not affect the archived source-only patch or official verification.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku494"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-23950:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 4/4; patch_successfully_applied true; infra_failure false; in-image 6 passed; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-23950/"],
    ]),
    Paragraph("G. Outcome, Blockers, and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The official SWE-bench verifier reports resolved: true. Limitations: no "
        "separate fresh agent chat or visible model picker was available; displayed effort was not "
        "observable; no screenshot tooling was available; editor version and model are tester-recorded; "
        "no browser journey was requested or performed. The verifier retained its Docker evaluation "
        "image, which did not affect the result. No interruption occurred during the timed span.", SMALL),
]

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=20 * mm,
    rightMargin=20 * mm,
    topMargin=16 * mm,
    bottomMargin=18 * mm,
    title="SWE-bench Verified — sympy__sympy-23950 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-23950",
    "88664e6e0b78",
    "Finished",
    "resolved: true",
    "3m06s",
    "1.110.29",
    "Puku-ai 2.7 Auto",
    "puku494",
    "test_as_set",
    "338 passed",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
