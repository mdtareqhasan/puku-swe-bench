"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8638 (position 411)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8638_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 411"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8638"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "4b452338f914d4f6b54704222d70ae8a746e3db5 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "8939a75efaa911a12dbe6edccedf261e88bf7eef"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_info_field_list_var (added by the official test patch; not present at base commit)"],
    ["PASS_TO_PASS", "33 tests/test_domain_py.py cases (test_function_signatures, test_info_field_list, test_pydata, test_pyattribute, "
                     "test_module_index*, test_warn_missing_reference and others)"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>Instance variables link to other variables of the same name in the "
    "project</i> — a :var:/:cvar:/:ivar: info field auto-links the documented variable name to an unrelated object "
    "of the same name elsewhere in the project (another class, subpackage, or a module-level variable), because "
    "the field name is rendered as a cross-reference like any :obj: target. Expected: the class variable "
    "documentation should not be linked to any other object with the same name; users who intend a link can write "
    "an explicit reference. Full verbatim statement preserved in the dataset row.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3; local venv workspaces/task-411/.venv-test with compatibility pins for this 2021-era Sphinx base (Jinja2&lt;3.1, docutils 0.16, setuptools 68, pinned sphinxcontrib-*, html5lib)"],
    ["Benchmark workspace", "workspaces/task-411 (fresh clone, detached HEAD at exact base commit, clean tree verified)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T10:44:46Z"],
    ["End time (UTC)", "2026-12-22T10:50:27Z"],
    ["Total elapsed time", "5 m 41 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed in PyTypedField (sphinx/domains/python.py), the field class handling "
                                ":var:/:cvar:/:ivar: plus their :vartype: entries. A new make_xrefs override detects "
                                "the variable-name field (rolename 'obj'/'data' with field name var/cvar/ivar) and "
                                "renders the variable name as plain text without a cross-reference, while the "
                                ":vartype: entry keeps producing its type xref. This stops instance/class variable "
                                "documentation from auto-linking to unrelated same-named objects, exactly as the "
                                "bug report expects."],
    ["Agent completed work?", "Yes — final answer produced in a single benchmark attempt. The agent reproduced the "
                              "bug first: parsing ':ivar: name:' + ':vartype: name:' at the base commit produced "
                              "pending_xref targets ['name', 'str'] (the unwanted auto-link to a same-named "
                              "object); after the fix only ['str'] remains. An F2P-equivalent assertion flipped "
                              "base-FAILED → fix-PASSED across git stash A/B; the temp test was removed so the "
                              "final diff is source-only."],
    ["Verifier result", "Official Docker harness not run → official resolved: N/A. Local verification: the official "
                        "FAIL_TO_PASS test (test_info_field_list_var) is added by the official test patch and is "
                        "not present at this base commit; no local test_patch_8638 mirror exists. An equivalent "
                        "assertion built from the bug semantics (only the :vartype: xref survives; no xref on the "
                        ":ivar: name) PASSED with the fix and FAILED at base. All 33 official PASS_TO_PASS cases "
                        "present at base PASSED with the fix (tests/test_domain_py.py: 34 passed / 0 failed). "
                        "Full tests/ A/B: failure sets identical after excluding network-flaky linkcheck tests "
                        "(27 failures, all pre-existing py3.12-era environment artifacts, byte-identical at base "
                        "and fix)."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification is recorded above; no official resolved:true is claimed."],
    ["Errors / interruptions", "Environment setup required compatibility pins for this 2021-era Sphinx base on "
                               "Python 3.12 (Jinja2 environmentfilter removed in 3.1; docutils roman module; "
                               "sphinxcontrib minimum-version guards). All dependency pins in the isolated venv; no "
                               "repository modifications."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified (1): <b>sphinx/domains/python.py</b> — new <b>PyTypedField.make_xrefs</b> override.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "+   def make_xrefs(self, rolename, domain, target, innernode=nodes.emphasis,<br/>"
    "+                contnode=None, env=None) -&gt; List[Node]:<br/>"
    "+       # :var:, :cvar: and :ivar: fields document a local variable; they must<br/>"
    "+       # not auto-link to an unrelated object of the same name elsewhere in<br/>"
    "+       # the project. The :vartype: entry still produces a type xref.<br/>"
    "+       if rolename in ('obj', 'data') and self.names[0] in ('var', 'cvar', 'ivar'):<br/>"
    "+           return [contnode or innernode(target, target)]<br/>"
    "+       return super().make_xrefs(rolename, domain, target, innernode, contnode, env)", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8638-changes.zip — modified sphinx/domains/python.py"],
    ["Agent patch", "reports/agent-patch-8638.diff (full git diff vs base commit; 1 file, +13 lines)"],
    ["Timestamps evidence", "workspaces/task-411-START.txt (10:44:46Z), workspaces/task-411-END.txt (10:50:27Z)"],
    ["Test output", "xref targets before fix: ['name', 'str'] → after fix: ['str']; F2P-equivalent FAILED at base / PASSED with fix; test_domain_py.py 34/34; full-suite A/B identical (non-network)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
    "Missing information: official Docker-harness resolved flag (N/A); official test patch for 8638 not present in "
    "the local dataset mirror, so the FAIL_TO_PASS case was reproduced as an equivalent assertion from the "
    "bug-report semantics through the same restructuredtext.parse pipeline the official test uses (disclosed); UI "
    "screenshots (no tooling); displayed model effort (not observable).",
    "Deviations: solve performed in-session by the benchmarking agent (a separate fresh chat with model picker cannot "
    "be spawned from this automation session; disclosed per rules). Metadata verbatim from the official HF dataset "
    "(local parquet mirror + raw-order jsonl dump). No upstream fix or reference patch consulted during solving.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8638",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)