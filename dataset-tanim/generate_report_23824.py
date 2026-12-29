"""Generate the SWE-bench Verified report PDF for sympy__sympy-23824 (position 493)."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-493-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10,
                     textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12,
                    spaceAfter=4, textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.5,
                       textColor=colors.HexColor("#555555"))
CODE = ParagraphStyle("Code", parent=BODY, fontName="Courier", fontSize=8.2, leading=10.5)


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
        ["Allocation", "Positions 401–500; this report covers position 493"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-23824"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "39de9a2698ad4bb90681c0fdb70b30a78233145f (verified in the fresh clone with git rev-parse HEAD and git cat-file -t)"],
        ["Env setup commit", "c6cb7c5602fa48034ab1bd43c2347a7e8488f12e"],
        ["Dataset version", "1.12"],
        ["Dataset source", "Official SWE-bench Verified mirror: 500 unique, instance_id-sorted rows; position 493 is sympy__sympy-23824. Problem statement: 2103 bytes, SHA-256 6e2c57adb3bb75a9841d6ebb74f72bd5f711a1a11df1ed32906681eb3613dabd."],
        ["FAIL_TO_PASS", "test_kahane_simplify1"],
        ["PASS_TO_PASS", "test_kahane_algorithm, test_gamma_matrix_class"],
    ]),
    Paragraph("C. Original Problem Statement", H2),
    Paragraph(escape(
        "physics.hep.kahane_simplify() incorrectly reverses order of leading uncontracted gamma matrices. "
        "The kahane_simplify() function applies identities such as gamma^mu gamma_mu = 4 I_4 to simplify "
        "products of gamma matrices in which contracted matrices occur. Leading gamma matrices without "
        "contractions should be unaffected, but a bug causes such leading terms to be prepended in reverse "
        "order. Both gamma^mu gamma_mu gamma^rho gamma^sigma and gamma^rho gamma^sigma gamma^mu gamma_mu "
        "should simplify to 4 gamma^rho gamma^sigma, but the order of gamma^rho and gamma^sigma is flipped "
        "in the second case."), BODY),
    Paragraph(
        "The complete verbatim 2103-byte statement was preserved in "
        "<font face='Courier'>workspaces-tanim/task-493/problem_statement.txt</font> and used unmodified; "
        "no hints, suggested implementation, or additional requirements were added.", BODY),
    Paragraph("D. Workspace and Agent Execution", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-493/repo — fresh isolated clone"],
        ["Checkout", "39de9a2698ad4bb90681c0fdb70b30a78233145f; project root and commit verified; working tree clean at checkout"],
        ["Environment", "Python 3.9.25 venv, SymPy 1.12.dev, pytest 7.4.4, mpmath 1.1.0"],
        ["Puku Editor version", "1.110.29 (tester-recorded for this cycle)"],
        ["Model / effort", "Puku-ai 2.7 Auto (tester-recorded); displayed effort was not programmatically observable"],
        ["Agent execution", "Solved in-session by the Puku Agent. A separate fresh chat and visible model picker could not be spawned from this automation session."],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-29T07:57:45Z"],
        ["End (UTC)", "2026-12-29T08:02:08Z"],
        ["Elapsed", "4m23s covering reproduction, root-cause analysis, implementation, local tests, wider regression, and the official verifier"],
        ["Assigned limit", "No explicit limit assigned for this cycle"],
        ["Screenshots", "Unavailable; terminal and file evidence only"],
    ]),
    Paragraph("E. Agent-Produced Implementation", H2),
    Paragraph(
        "Modified one file: <font face='Courier'>sympy/physics/hep/gamma_matrices.py</font> (+1/−1). "
        "At the end of <font face='Courier'>kahane_simplify()</font>, leading free gamma matrices are "
        "restored by inserting each matrix at position zero. Iterating from index zero upward therefore "
        "reverses their original order. The fix iterates over the same indices in reverse, so each insertion "
        "at position zero reconstructs the original left-to-right order. The contraction graph, coefficient, "
        "connected-component handling, and result construction are unchanged.", BODY),
    kv_table([
        ["Modified files", "sympy/physics/hep/gamma_matrices.py (+1/−1)"],
        ["Patch", "reports-tanim/agent-patch-23824.diff; source-only; MD5 2e4b638c5b6736ccb789a48ec115400d"],
        ["Sandbox identifier", "task-493"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "Base reproduction with the official test patch: "
        "<font face='Courier'>test_gamma_matrices.py</font> produced 1 failed, 3 passed. The failing "
        "FAIL_TO_PASS test was <font face='Courier'>test_kahane_simplify1</font>; the leading-free case "
        "returned <font face='Courier'>4*GammaMatrix(sigma)*GammaMatrix(rho)</font> instead of preserving "
        "<font face='Courier'>rho, sigma</font>. With the fix and official test patch, the file produced "
        "4 passed, process exit 0. Both problem-statement expressions then returned "
        "<font face='Courier'>4*GammaMatrix(rho)*GammaMatrix(sigma)</font>.", BODY),
    Paragraph(
        "Wider fixed-tree regression over <font face='Courier'>sympy/physics/hep/tests</font>, "
        "<font face='Courier'>sympy/tensor/tests</font>, and "
        "<font face='Courier'>sympy/physics/quantum/tests</font>: 382 passed, 16 skipped, 3 xfailed, "
        "0 failed, process exit 0. With the official test patch reverted, the source-only tree ran the "
        "touched test file with 4 passed and exit 0. The archived patch contains only the source change.", BODY),
    kv_table([
        ["Official verifier", "resolved: true — SWE-bench 5.0.2, run ID puku493"],
        ["Evaluation image", "swebench/sweb.eval.x86_64.sympy_1776_sympy-23824:latest"],
        ["Verifier detail", "FAIL_TO_PASS 1/1; PASS_TO_PASS 2/2; patch_successfully_applied true; infra_failure false; in-image 4 passed; test exit code 0"],
        ["Evidence", "reports-tanim/evidence-23824/"],
    ]),
    Paragraph("G. Outcome, Blockers, and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The official SWE-bench verifier reports resolved: true. Limitations: no separate "
        "fresh agent chat or visible model picker was available; displayed effort was not observable; no "
        "screenshot tooling was available; the editor version and model are tester-recorded; no browser "
        "journey was requested or performed. The verifier retained its Docker evaluation image, which did "
        "not affect the result. No interruption occurred during the timed span.", SMALL),
]

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=20 * mm,
    rightMargin=20 * mm,
    topMargin=16 * mm,
    bottomMargin=18 * mm,
    title="SWE-bench Verified — sympy__sympy-23824 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-23824",
    "39de9a2698ad",
    "Finished",
    "resolved: true",
    "4m23s",
    "1.110.29",
    "Puku-ai 2.7 Auto",
    "puku493",
    "test_kahane_simplify1",
    "382 passed",
]:
    assert needle in text, f"missing {needle}"
print("WROTE", OUT)
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
