"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8551 (position 407)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8551_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 407"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8551"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "57ed10c68057c96491acbd3e62254ccfaf9e3861 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3f560cd67239f75840cc7a439ab54d8509c855f6"],
    ["Sphinx version", "3.4"],
    ["Dataset difficulty", "15 min – 1 hour"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_info_field_list"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>:type: and :rtype: gives false ambiguous class lookup warnings</i> — the "
    "implicit xrefs created by the info-field types :type:/:rtype: (via the Python domain's PyXrefMixin) do not carry "
    "the current py:module/py:class context, so unqualified type names are searched across every (sub)module and "
    "produce \"more than one target found for cross-reference 'A'\" warnings, resolving to the wrong module. Expected: "
    "field types resolve in the current module namespaces exactly like explicit xref roles. Full verbatim statement "
    "preserved in dataset/problem_statement_8551.txt.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "workspaces/task-407 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:34:13Z"],
    ["End time (UTC)", "2026-12-22T09:42:40Z"],
    ["Total elapsed time", "8 m 27 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. PyXrefMixin.make_xref (shared by :param type/, :type/, :rtype:, "
                                ":vartype: fields) now stamps the produced pending_xref with the current "
                                "py:module and py:class context from env.ref_context — mirroring what "
                                "PyXRefRole.process_link already does for explicit roles. resolve_xref/find_obj then "
                                "search the current module first, eliminating the false ambiguity warnings and "
                                "selecting the right class."],
    ["Agent completed work?", "Yes — final answer produced with a six-line fix after one failed intermediate "
                              "iteration (context stamped in the wrong methods; reverted and re-applied at the "
                              "shared mixin level within the same single attempt)."],
    ["Verifier result", "With the official test patch applied: FAIL_TO_PASS "
                        "tests/test_domain_py.py::test_info_field_list → PASSED; full tests/test_domain_py.py → "
                        "33 passed / 0 failed (all PASS_TO_PASS + new test green). Test patch reverted afterwards; "
                        "final diff is source-only."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "One intermediate patch placement was wrong (subclass overrides instead of the shared "
                               "PyXrefMixin); reverted via git checkout and corrected within the same attempt. No "
                               "hints or external edits used."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified: <b>sphinx/domains/python.py</b> (only source file changed) — <b>PyXrefMixin.make_xref</b>.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "        result['refspecific'] = True<br/>"
    "+       # carry the current module/class context so implicit xrefs created by<br/>"
    "+       # info fields resolve in the same namespaces as explicit xref roles<br/>"
    "+       if env is not None:<br/>"
    "+           result['py:module'] = env.ref_context.get('py:module')<br/>"
    "+           result['py:class'] = env.ref_context.get('py:class')", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8551-changes.zip — modified sphinx/domains/python.py + exact git diff (agent-patch-8551.diff, 915 bytes)"],
    ["Timestamps evidence", "workspaces/task-407-START.txt (09:34:13Z), workspaces/task-407-END.txt (09:42:40Z)"],
    ["Test output", "pytest tests/test_domain_py.py → 33 passed / 0 failed with official test patch applied"],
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
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8551",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)