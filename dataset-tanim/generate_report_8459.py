"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8459 (position 404)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8459_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 404"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8459"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "68aa4fb29e7dfe521749e1e14f750d7afabb3481 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3f560cd67239f75840cc7a439ab54d8509c855f6"],
    ["Sphinx version", "3.4"],
    ["Dataset difficulty", "<15 min fix"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_configs.py::test_autodoc_typehints_description_and_type_aliases"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>autodoc_type_aliases doesn't work when autodoc_typehints is set to "
    "\"description\"</i> — with autodoc_typehints='description', type aliases configured via autodoc_type_aliases "
    "(e.g. JSONObject → types.JSONObject) are ignored in the Parameters/Return type descriptions; the raw annotation "
    "(Dict[str, Any]) is rendered instead of the alias. Expected: the aliased type name in both hint modes. Full "
    "verbatim statement preserved in dataset/problem_statement_8459.txt.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "workspaces/task-404 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:13:04Z"],
    ["End time (UTC)", "2026-12-22T09:16:33Z"],
    ["Total elapsed time", "3 m 29 s"],
    ["Assigned time limit", "Dataset difficulty class <15 min; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. In sphinx/ext/autodoc/typehints.py record_typehints (the "
                                "'autodoc-process-signature' hook that feeds the 'description' hint mode), the "
                                "signature is now captured via inspect.signature(obj, type_aliases="
                                "app.config.autodoc_type_aliases), mirroring how every other autodoc code path "
                                "already resolves aliases. Aliased annotations are therefore recorded verbatim "
                                "(e.g. 'myint') instead of the expanded raw type."],
    ["Agent completed work?", "Yes — final answer produced with a one-line fix."],
    ["Verifier result", "With the official test patch applied: FAIL_TO_PASS "
                        "test_autodoc_typehints_description_and_type_aliases → PASSED (together with "
                        "test_autodoc_type_aliases: 2 passed). Full tests/test_ext_autodoc_configs.py: 16 passed, "
                        "2 failed — the same 2 (test_autodoc_typehints_signature, test_autodoc_default_options) fail "
                        "identically at the unmodified base commit (A/B verified via git stash), i.e. pre-existing "
                        "Python 3.12 environment artifacts, not regressions. Test patch and new test root reverted; "
                        "final diff contains only the one-line fix."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "None in the solve. Era-pinned dependencies installed (jinja2<3.1, docutils<0.18, "
                               "alabaster 0.7.12, sphinxcontrib-* era versions, setuptools<70)."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified: <b>sphinx/ext/autodoc/typehints.py</b> (only source file changed).", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "-            sig = inspect.signature(obj)<br/>"
    "+            sig = inspect.signature(obj, type_aliases=app.config.autodoc_type_aliases)", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8459-changes.zip — modified sphinx/ext/autodoc/typehints.py + exact git diff (agent-patch-8459.diff, 767 bytes)"],
    ["Timestamps evidence", "workspaces/task-404-START.txt (09:13:04Z), workspaces/task-404-END.txt (09:16:33Z)"],
    ["Test output", "pytest → FAIL_TO_PASS passed; suite 16 passed / 2 pre-existing failures (baseline-verified identical at base commit)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none for the issue. The 2 suite failures are Python 3.12 environment artifacts present at "
    "the base commit without the fix.",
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
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8459",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)