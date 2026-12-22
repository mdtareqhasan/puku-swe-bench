"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8548 (position 406)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8548_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 406"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8548"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "dd1615c59dc6fff633e27dbb3861f2d27e1fb976 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3f560cd67239f75840cc7a439ab54d8509c855f6"],
    ["Sphinx version", "3.4"],
    ["Dataset difficulty", "1-4 hours"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_autoclass.py::test_inherited_instance_variable"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement: <i>autodoc inherited-members won't work for inherited attributes (data members)</i> — "
    "autodoc searches for a cached docstring using (namespace, attrname) as the search key but never checks "
    "base-class namespaces, so instance attributes (self.attr) documented in a parent class __init__ are not "
    "documented even with the inherited-members option. (Imported Bitbucket issue #741.) Full verbatim statement "
    "preserved in dataset/problem_statement_8548.txt.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "workspaces/task-406 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:26:46Z"],
    ["End time (UTC)", "2026-12-22T09:32:33Z"],
    ["Total elapsed time", "5 m 47 s"],
    ["Assigned time limit", "Dataset difficulty class 1-4 hours; run stayed far within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. Two coordinated changes: (1) sphinx/ext/autodoc/importer.py — "
                                "get_class_members gained an inherited_members flag; when set, instance attributes "
                                "documented in base classes' analyzer namespaces (matched by __qualname__ across the "
                                "MRO) are merged into the member set as INSTANCEATTR entries with their docstrings. "
                                "(2) sphinx/ext/autodoc/__init__.py — ClassDocumenter.get_object_members passes "
                                "bool(self.options.inherited_members) through, and the inherited-members branch "
                                "returns all members (own + inherited) unfiltered by class_, restoring original "
                                "member ordering."],
    ["Agent completed work?", "Yes — final answer produced after several iterations; the final iteration sequence is "
                              "part of the single independent attempt."],
    ["Verifier result", "With the official test patch applied: tests/test_ext_autodoc_autoclass.py → 6 passed / 0 "
                        "failed, including FAIL_TO_PASS test_inherited_instance_variable and test_instance_variable "
                        "(the two new tests) plus all 4 pre-existing PASS_TO_PASS cases. Broader regression sweep "
                        "(pytest -k autodoc, 139 tests): with-fix 131 passed / 8 failed vs base-commit baseline 129 "
                        "passed / 8 failed — the exact same 8 failure names in both runs (pre-existing Python 3.12 "
                        "environment artifacts), delta = exactly the 2 new FAIL_TO_PASS/related cases turning green. "
                        "Zero regressions. Test patch and new test root reverted; final diff is source-only."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "Two failed intermediate iterations (a NameError from an unavailable inspect binding, "
                               "and an over-eager member filter that broke test_instance_variable) were fixed within "
                               "the same single attempt, before the final passing run. No hints or external edits "
                               "were used."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "Files modified: <b>sphinx/ext/autodoc/importer.py</b> and <b>sphinx/ext/autodoc/__init__.py</b>.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "importer.py: get_class_members(..., inherited_members: bool = False); when true, walks getmro(subject)[1:] and<br/>"
    "+   merges analyzer.attr_docs entries whose namespace matches a base class __qualname__ as INSTANCEATTR<br/>"
    "__init__.py: ClassDocumenter.get_object_members forwards inherited_members=bool(self.options.inherited_members)<br/>"
    "+   and the inherited-members branch returns all members instead of filtering by m.class_ == self.object", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8548-changes.zip — both modified source files + exact git diff (agent-patch-8548.diff, 2516 bytes)"],
    ["Timestamps evidence", "workspaces/task-406-START.txt (09:26:46Z), workspaces/task-406-END.txt (09:32:33Z)"],
    ["Test output", "autoclass suite 6/6 passed; -k autodoc sweep A/B: 131/8 (fix) vs 129/8 (base), same 8 pre-existing failure names"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none for the issue. The 8 sweep failures are pre-existing Python 3.12 environment artifacts.",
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
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8548",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)