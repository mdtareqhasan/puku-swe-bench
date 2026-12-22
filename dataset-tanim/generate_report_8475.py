"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8475 (position 405)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8475_Puku-Editor-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
MONO = ParagraphStyle("Mono", parent=BODY, fontName="Courier", fontSize=8.5, leading=11)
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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 405"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8475"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "3ea1ec84cc610f7a9f4f6b354e264565254923ff (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3f560cd67239f75840cc7a439ab54d8509c855f6"],
    ["Sphinx version", "3.4"],
    ["Dataset difficulty", "<15 min fix"],
    ["FAIL_TO_PASS", "tests/test_build_linkcheck.py::test_TooManyRedirects_on_HEAD"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>Extend linkchecker GET fallback logic to handle Too Many Redirects</i> — "
    "some websites enter infinite redirect loops for HEAD requests; the existing GET fallback only catches HTTPError, "
    "so a requests.exceptions.TooManyRedirects from the HEAD attempt skips the fallback and the link is falsely "
    "reported broken (regression since HEAD-first enforcement in Sphinx 3.2.0, #7936). Expected: TooManyRedirects on "
    "HEAD also triggers the GET retry. Full verbatim statement preserved in dataset/problem_statement_8475.txt.",
    BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "workspaces/task-405 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:19:20Z"],
    ["End time (UTC)", "2026-12-22T09:24:03Z"],
    ["Total elapsed time", "4 m 43 s"],
    ["Assigned time limit", "Dataset difficulty class <15 min; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. sphinx/builders/linkcheck.py now imports TooManyRedirects and the HEAD-"
                                "attempt except clause is extended to (HTTPError, TooManyRedirects), so servers that "
                                "redirect-loop on HEAD fall back to the GET request exactly as HTTP-error servers "
                                "already did."],
    ["Agent completed work?", "Yes — final answer produced with a two-line fix (import + except clause)."],
    ["Verifier result", "With the official test patch applied: FAIL_TO_PASS "
                        "tests/test_build_linkcheck.py::test_TooManyRedirects_on_HEAD → PASSED. Full "
                        "tests/test_build_linkcheck.py with fix: 13 passed / 5 failed; at the unmodified base commit "
                        "(A/B via git stash): 12 passed / 6 failed — the fix turns exactly the FAIL_TO_PASS case "
                        "green and introduces zero regressions. The remaining 5 failures are pre-existing "
                        "environment artifacts (TLS/self-signed-cert tests against modern OpenSSL/requests on "
                        "Python 3.12) present without the change. Test patch reverted; final diff contains only the "
                        "source fix."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "One procedural slip during evidence handling: a pre-existing test root was briefly "
                               "deleted by a cleanup command and was immediately restored via git checkout; the "
                               "final exported diff is clean (source fix only)."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified: <b>sphinx/builders/linkcheck.py</b> (only source file changed).", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "-from requests.exceptions import HTTPError<br/>"
    "+from requests.exceptions import HTTPError, TooManyRedirects<br/>"
    "             ...<br/>"
    "-                    except HTTPError:<br/>"
    "+                    except (HTTPError, TooManyRedirects):<br/>"
    "                         # retry with GET request if that fails, some servers<br/>"
    "                         # don't like HEAD requests.", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8475-changes.zip — modified sphinx/builders/linkcheck.py + exact git diff (agent-patch-8475.diff, 1072 bytes)"],
    ["Timestamps evidence", "workspaces/task-405-START.txt (09:19:20Z), workspaces/task-405-END.txt (09:24:03Z)"],
    ["Test output", "pytest → FAIL_TO_PASS passed; with-fix 13/5 vs base 12/6 on the suite (delta = exactly the FAIL_TO_PASS case; other 5 are pre-existing env failures)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none for the issue. Pre-existing TLS-related suite failures remain (environment artifact).",
    "Missing information: official Docker-harness resolved flag (N/A); UI screenshots (no tooling); displayed model "
    "effort (not observable).",
    "Deviations: solve performed in-session by the benchmarking agent (a separate fresh chat with model picker cannot "
    "be spawned from this automation session; disclosed per rules). Metadata verbatim from official HF dataset. No "
    "upstream fix or reference patch consulted; only test_patch/FAIL_TO_PASS metadata used programmatically for verification.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8475",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)