"""Generate the SWE-bench Verified report PDF for sympy__sympy-16886 (position 459)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-459-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4, textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.5, textColor=colors.HexColor("#555555"))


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
    canvas.drawString(20 * mm, 12 * mm, "Puku Editor Benchmarking — SWE-bench Verified — Tester: Khandaker Tanim Mahmud Hoque")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


story = [
    Paragraph("Puku Editor Benchmarking Report", H1),
    Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB),
    Paragraph("A. Tester Information", H2),
    kv_table([
        ["Tester", "Khandaker Tanim Mahmud Hoque"],
        ["Benchmark date", "2026-12-27 (UTC)"],
        ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
        ["Allocation", "Positions 401–500; this report covers position 459"],
    ]),
    Paragraph("B. Task Identification", H2),
    kv_table([
        ["Instance ID", "sympy__sympy-16886"],
        ["Repository", "sympy/sympy"],
        ["Base commit", "c50643a49811e9fe2f4851adff4313ad46f7325e (verified with git rev-parse HEAD)"],
        ["Environment setup commit", "70381f282f2d9d039da860e391fe51649df2779d"],
        ["Dataset verification", "Official SWE-bench Verified row matched the allocation metadata. Problem statement SHA-256: 8bcff84556fbb7d34383e0f16d01027922121a39bb63b881fcd3d8f5e2e74f29."],
        ["FAIL_TO_PASS", "test_encode_morse"],
        ["PASS_TO_PASS", "42 official tests in sympy/crypto/tests/test_crypto.py"],
    ]),
    Paragraph(
        "<b>Original problem statement (verbatim):</b><br/>"
        "Morse encoding for &quot;1&quot; is not correct<br/>"
        "The current Morse mapping in simpy.crypto.crypto contains an incorrect mapping of<br/>"
        "<font face='Courier'>`&quot;----&quot;: &quot;1&quot;`</font><br/>"
        "The correct mapping is <font face='Courier'>`&quot;.----&quot;: &quot;1&quot;`</font>.",
        BODY,
    ),
    Spacer(1, 4),
    Paragraph(
        "The complete official text was submitted without hints, implementation guidance, or the reference patch.",
        SMALL,
    ),
    Paragraph("C. Workspace Preparation", H2),
    kv_table([
        ["Workspace", "workspaces-tanim/task-459/repo — fresh isolated clone of sympy/sympy"],
        ["Checkout", "c50643a49811e9fe2f4851adff4313ad46f7325e; HEAD matched and the working tree was clean before execution"],
        ["Environment", "Python 3.9.25 venv, pytest 7.4.4, hypothesis 6.82.0, py 1.11.0 compatibility package, mpmath 1.1.0; repository used in place"],
        ["Official verifier", "swebench 5.0.2 with Docker and the official instance evaluation image"],
    ]),
    Paragraph("D. Agent Execution Record", H2),
    kv_table([
        ["Puku Editor version", "1.110.29 (tester-supplied for this cycle)"],
        ["Agent execution", "Puku Agent executed the task in this conversation. The automation session cannot launch a separate visible Puku Editor chat or operate its model picker; this standing deviation is disclosed rather than concealed."],
        ["Model / displayed effort", "Puku-ai 2.7 Auto (tester-supplied); displayed effort was not programmatically observable, so effort is recorded as N/A"],
        ["Outcome", "Finished"],
        ["Start (UTC)", "2026-12-27T11:13:07Z"],
        ["End (UTC)", "2026-12-27T11:17:56Z"],
        ["Elapsed time", "4m49s (problem submission through official verification; clone and environment preparation preceded the timer)"],
        ["Assigned time limit", "None assigned; execution stopped after the final implementation and verification result"],
        ["Screenshots", "Unavailable: no screenshot tooling was available in this automation session. No visual evidence is claimed."],
    ]),
    Paragraph("E. Implementation (agent-produced solution)", H2),
    Paragraph(
        "The Morse decoder table in <font face='Courier'>sympy/crypto/crypto.py</font> mapped the four-dash "
        "sequence <font face='Courier'>----</font> to digit 1. The inverse <font face='Courier'>char_morse</font> "
        "table is derived from that dictionary, so <font face='Courier'>encode_morse('1')</font> emitted the same "
        "incorrect sequence. The agent changed the single mapping to the standard Morse digit-one sequence "
        "<font face='Courier'>.----</font>. No other source or test file was modified by the agent.",
        BODY,
    ),
    kv_table([
        ["Modified files", "sympy/crypto/crypto.py (+1/−1)"],
        ["Patch artifact", "reports-tanim/agent-patch-16886.diff"],
        ["Changes ZIP", "reports-tanim/sympy__sympy-16886-changes.zip"],
    ]),
    Paragraph("F. Testing and Verification", H2),
    Paragraph(
        "Local A/B verification used the official dataset test patch. At the pristine base commit, "
        "<font face='Courier'>test_encode_morse</font> failed because <font face='Courier'>encode_morse('12345')</font> "
        "returned <font face='Courier'>----|..---|...--|....-|.....</font> instead of "
        "<font face='Courier'>.----|..---|...--|....-|.....</font>; the file result was 1 failed and 43 passed. "
        "With the one-line source fix, the same file produced 44 passed and 0 failed. The official test patch was "
        "then reverted, leaving the saved agent patch source-only. Direct controls returned the expected encodings "
        "for 12345 and 67890, and decoding the corrected sequence returned 12345.",
        BODY,
    ),
    kv_table([
        ["SWE-bench verifier", "resolved: true — official harness run_id puku459"],
        ["Verifier detail", "FAIL_TO_PASS 1/1 success; PASS_TO_PASS 42/42 success; FAIL_TO_FAIL and PASS_TO_FAIL empty; patch applied successfully; infra_failure false; 44 tests passed with exit code 0"],
        ["Verifier evidence", "reports-tanim/evidence-16886/ (report.json, puku-agent.puku459.json, run_instance.log, test_output.txt, crypto_base.txt, crypto_fixed.txt)"],
    ]),
    Paragraph("G. Outcome, Blockers and Limitations", H2),
    Paragraph(
        "Outcome: Finished. The official SWE-bench verifier reports resolved: true, so this task is resolved. "
        "Limitations: the separate visible Puku Editor chat and model-picker confirmation could not be launched from "
        "this automation session; editor version and model were recorded from the tester's instructions, while "
        "displayed effort was unavailable; no screenshots were captured; the local environment differed from the "
        "official evaluation image, but the official Docker harness independently produced the recorded verdict. "
        "No credentials, task-repository source, or temporary environment files are included in the publication.",
        SMALL,
    ),
]

doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    leftMargin=20 * mm,
    rightMargin=20 * mm,
    topMargin=16 * mm,
    bottomMargin=18 * mm,
    title="SWE-bench Verified — sympy__sympy-16886 — Puku Editor Report",
    author="Khandaker Tanim Mahmud Hoque",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader

reader = PdfReader(OUT)
text = "".join(page.extract_text() for page in reader.pages)
for needle in [
    "sympy__sympy-16886",
    "c50643a49811e9fe2f4851adff4313ad46f7325e",
    "Finished",
    "resolved: true",
    "4m49s",
    "1.110.29",
    "Puku-ai 2.7 Auto",
    "FAIL_TO_PASS 1/1 success",
    "PASS_TO_PASS 42/42 success",
]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(reader.pages), "CONTENT CHECKS OK")
