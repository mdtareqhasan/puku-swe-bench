"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8269 (position 403)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8269_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 403"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8269"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "1e2ccd8f0eca0870cf6f8fce6934e2da8eba9b72 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3b85187ffa3401e88582073c23188c147857a8a3"],
    ["Sphinx version", "3.3"],
    ["Dataset difficulty", "<15 min fix"],
    ["FAIL_TO_PASS", "tests/test_build_linkcheck.py::test_raises_for_invalid_status"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>Linkcheck should report HTTP errors instead of Anchor not found</i> — with "
    "linkcheck_anchors=True, a URL whose server replies with an error status (e.g. 404/500) is reported as \"Anchor "
    "'test' not found\" instead of the HTTP error. Expected: the same \"404 Client Error: Not Found for url: …\" "
    "report shown when linkcheck_anchors=False. Full verbatim statement preserved in dataset/problem_statement_8269.txt.",
    BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "workspaces/task-403 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:08:07Z"],
    ["End time (UTC)", "2026-12-22T09:10:34Z"],
    ["Total elapsed time", "2 m 27 s"],
    ["Assigned time limit", "Dataset difficulty class <15 min; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. In the anchor-checking branch of CheckExternalLinksBuilder.check_uri, "
                                "the response from the anchor fetch now has response.raise_for_status() called before "
                                "check_anchor; the resulting HTTPError is caught by the existing 'except HTTPError' "
                                "handler, which reports the precise server error (e.g. '500 Server Error: Internal "
                                "Server Error for url: …') exactly as the non-anchor path does."],
    ["Agent completed work?", "Yes — final answer produced with a one-line fix."],
    ["Verifier result", "With the official test patch applied: FAIL_TO_PASS "
                        "tests/test_build_linkcheck.py::test_raises_for_invalid_status → PASSED; full "
                        "tests/test_build_linkcheck.py → 6 passed, 0 failed (all PASS_TO_PASS cases green). "
                        "Test patch and new test roots reverted afterwards; final diff contains only the one-line fix."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "None. Era-pinned dependencies installed (jinja2<3.1, docutils<0.18, alabaster 0.7.12, "
                               "sphinxcontrib-* era versions, setuptools<70)."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified: <b>sphinx/builders/linkcheck.py</b> (only source file changed). One line added in the "
    "linkcheck_anchors branch so HTTP error statuses raise before anchor parsing.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "             response = requests.get(req_url, stream=True, config=self.app.config,<br/>"
    "                                     auth=auth_info, **kwargs)<br/>"
    "+            response.raise_for_status()<br/>"
    "             found = check_anchor(response, unquote(anchor))", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8269-changes.zip — modified sphinx/builders/linkcheck.py + exact git diff (agent-patch-8269.diff, 629 bytes)"],
    ["Timestamps evidence", "workspaces/task-403-START.txt (09:08:07Z), workspaces/task-403-END.txt (09:10:34Z)"],
    ["Test output", "pytest tests/test_build_linkcheck.py → 6 passed (FAIL_TO_PASS + all PASS_TO_PASS)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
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
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8269",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)