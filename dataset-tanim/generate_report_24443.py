"""Generate the SWE-bench Verified report PDF for sympy__sympy-24443 (position 497)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-497-Report.pdf"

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


problem = """`_check_homomorphism` is broken on PermutationGroups
```python

In [1]: from sympy.combinatorics import *

   ...: from sympy.combinatorics.homomorphisms import homomorphism

   ...: D3 = DihedralGroup(3)

   ...: T = homomorphism(D3, D3, D3.generators, D3.generators)



ValueError: The given images do not define a homomorphism

```



The issue is in the internal `_image()` function, where it handles the case of a `PermutationGroup`:



https://github.com/sympy/sympy/blob/809c53c077485ca48a206cee78340389cb83b7f1/sympy/combinatorics/homomorphisms.py#L336-L337



When `r[i]` is an inverted generator, the `in gens` test fails.



I think the whole thing can be greatly simplified.
"""

story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-29 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 497"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-24443"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "809c53c077485ca48a206cee78340389cb83b7f1 (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified row 497 of 500 in instance_id order. Problem statement SHA-256: 465efb86a6aacc25222e99cb78b1cdd86248af5a67b27ae1c4a043c1c126c0d4."],
        ["FAIL_TO_PASS", "test_homomorphism"],
        ["PASS_TO_PASS", "test_isomorphisms"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24443:latest"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(problem).replace("\n", "<br/>"), CODE),
    Paragraph(
        "The complete verbatim statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-497/problem_statement.txt</font> and "
        "<font face='Courier'>reports-tanim/evidence-24443/problem_statement.txt</font>. "
        "No hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-497/repo — fresh isolated clone"],
        ["Checkout", "809c53c077485ca48a206cee78340389cb83b7f1; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, hypothesis 6.82.0, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "puku-ai-2.8 (actual active model); displayed effort was not programmatically observable. The requested Puku-ai 2.7 Auto selection was not available or verified in this execution session."],
        ["Agent execution", "Solved in-session by the Puku Agent operating on the isolated repository path. A separate visible fresh editor window could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T09:47:38Z"],
        ["End (UTC)", "2026-12-29T09:49:24Z"],
        ["Elapsed", "1m46s from problem reproduction through the agent's final source patch; local and official verification followed after the timer stopped"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/combinatorics/homomorphisms.py</font> "
        "(+2/−2). In <font face='Courier'>_check_homomorphism._image</font>, a relator symbol "
        "can be an inverse presentation generator. The old PermutationGroup branch only resolved "
        "a symbol when <font face='Courier'>r[i] in gens</font> and otherwise left the free-group "
        "symbol as <font face='Courier'>s</font>. The new branch always resolves the permutation "
        "generator by indexing with either <font face='Courier'>r[i]</font> or its inverse; the "
        "separate image-power branch retains the original exponent handling.", BODY),
    kv_table([
        ["Modified files", "sympy/combinatorics/homomorphisms.py (+2/−2)"],
        ["Patch", "reports-tanim/agent-patch-24443.diff; source-only; MD5 2a20f8dabd5ff2d54292efa7e0d7c1b1; SHA-256 a6e021beef451cbda00db46befbf08c8ba2b1338a7cc61d255adcaa1306dbc30"],
        ["Sandbox identifier", "task-497"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "The pristine base reproduced the reported "
        "<font face='Courier'>ValueError: The given images do not define a homomorphism</font>. "
        "With the official test patch and pristine source, the target file produced 1 failed, "
        "2 passed, process exit 1; the failure was <font face='Courier'>test_homomorphism</font>. "
        "With the fix and official test patch, the same file produced 3 passed, process exit 0. "
        "The reported expression returned <font face='Courier'>True</font> from "
        "<font face='Courier'>T.is_isomorphism()</font>.", BODY),
    Paragraph(
        "Wider A/B over <font face='Courier'>sympy/combinatorics</font>: base source with the "
        "official test patch produced 1 failed, 165 passed, 3 skipped, process exit 1; fixed source "
        "without the official test patch produced 166 passed, 3 skipped, process exit 0. The "
        "source-only fixed tree produced 3 passed, process exit 0. The wider fixed run therefore "
        "had no failures or regressions in the measured package.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku497"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-24443:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 1/1; patch_successfully_applied true; infra_failure false; in-image 3 passed; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-24443/"],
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
    title="SWE-bench Verified — sympy__sympy-24443 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-24443",
    "809c53c07748",
    "Finished",
    "resolved: true",
    "1m46s",
    "1.110.29",
    "puku-ai-2.8",
    "puku497",
    "test_homomorphism",
    "166 passed",
    "PASS_TO_PASS 1/1",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
