"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8595 (position 409)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8595_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 409"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8595"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "b19bce971e82f2497d67fdacdeca8db08ae0ba56 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "4f8cb861e3b29186b38248fe81e4944fd987fcce"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_automodule.py::test_empty_all (test module not present at base commit — added by the official test patch)"],
    ["PASS_TO_PASS", "(empty in the official dataset)"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>autodoc: empty __all__ attribute is ignored</i> — a module whose "
    "<font face='Courier'>__all__ = []</font> is empty still has all of its members (foo, bar, baz) rendered by "
    "<font face='Courier'>automodule</font> with <font face='Courier'>:members:</font>. Expected: no entries should "
    "be shown because __all__ is empty. Full verbatim statement preserved in the dataset row "
    "(dataset/swebench-verified-raworder.jsonl).", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3; local venv workspaces/task-409/.venv-test with compatibility pins required by this 2021-era Sphinx base (Jinja2&lt;3.1, docutils 0.16, setuptools 68, sphinxcontrib-* pinned, html5lib)"],
    ["Benchmark workspace", "workspaces/task-409 (fresh clone, detached HEAD at exact base commit, clean tree verified)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T10:04:55Z"],
    ["End time (UTC)", "2026-12-22T10:15:49Z"],
    ["Total elapsed time", "10 m 54 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. ModuleDocumenter.get_object_members used a truthiness test "
                                "('if not self.__all__:') that conflates a missing __all__ (None) with an empty one "
                                "([]), so an empty __all__ fell into the implicit-all path and every member was "
                                "documented. The check is now 'if self.__all__ is None:', so an empty list takes the "
                                "explicit-members path where no member name is in __all__ and every member is marked "
                                "skipped — documenting nothing, as the bug report expects."],
    ["Agent completed work?", "Yes — final answer produced in a single benchmark attempt; one-line fix. The agent "
                              "first reproduced the bug at the base commit (direct get_object_members harness: empty "
                              "[] documented foo/bar/baz), applied the fix, then confirmed: empty [] → all members "
                              "skipped (nothing documented); missing None → implicit-all unchanged; ['foo'] → only "
                              "foo documented. A test-level reproduction of the official FAIL_TO_PASS case (bug "
                              "report's exact module through do_autodoc) FAILED on the base commit and PASSED with "
                              "the fix; the temporary test was removed afterwards so the final diff is source-only."],
    ["Verifier result", "Official Docker harness not run → official resolved: N/A. Local verification: the official "
                        "FAIL_TO_PASS test file (tests/test_ext_autodoc_automodule.py) does not exist at this base "
                        "commit — it is introduced by the official test patch, and no test_patch_8595.diff was "
                        "available in the dataset mirror. An equivalent reproduction test built from the verbatim "
                        "bug-report module flipped fail→pass across the fix (base: FAILED, fix: PASSED). Regression "
                        "A/B on all 9 existing autodoc suites: zero delta (same 8 pre-existing py3.12-era failures). "
                        "Full tests/ sweep A/B (1476 passed): failure sets byte-identical before and after the patch "
                        "(142 pre-existing environment failures, unchanged)."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification is recorded above; no official resolved:true is claimed."],
    ["Errors / interruptions", "Environment setup required several compatibility pins for this 2021-era Sphinx base "
                               "on Python 3.12 (Jinja2 environmentfilter removed in 3.1; docutils roman module; "
                               "pkgutil.ImpImporter removed in 3.12; sphinxcontrib minimum-version guards). All were "
                               "dependency pins in the isolated venv, no repository modifications."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified (1): <b>sphinx/ext/autodoc/__init__.py</b> — one line in "
    "<b>ModuleDocumenter.get_object_members</b>.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "     def get_object_members(self, want_all: bool) -&gt; Tuple[bool, ObjectMembers]:<br/>"
    "         members = self.get_module_members()<br/>"
    "         if want_all:<br/>"
    "-            if not self.__all__:<br/>"
    "+            if self.__all__ is None:<br/>"
    "                 # for implicit module members, check __module__ to avoid<br/>"
    "                 # documenting imported objects<br/>"
    "                 return True, list(members.values())", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8595-changes.zip — modified sphinx/ext/autodoc/__init__.py"],
    ["Agent patch", "reports/agent-patch-8595.diff (full git diff vs base commit; 1 file, 1 line)"],
    ["Timestamps evidence", "workspaces/task-409-START.txt (10:04:55Z), workspaces/task-409-END.txt (10:15:49Z)"],
    ["Test output", "Reproduction test (official-FAIL_TO_PASS equivalent): FAILED at base commit, PASSED with fix; autodoc A/B delta = zero; full-suite failure sets byte-identical"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
    "Missing information: official Docker-harness resolved flag (N/A); official test_patch for 8595 was not present "
    "in the local dataset mirror, so the FAIL_TO_PASS case was reproduced from the verbatim bug-report module "
    "instead (disclosed); UI screenshots (no tooling); displayed model effort (not observable).",
    "Deviations: solve performed in-session by the benchmarking agent (a separate fresh chat with model picker cannot "
    "be spawned from this automation session; disclosed per rules). Metadata verbatim from the official HF dataset "
    "(local parquet mirror + raw-order jsonl dump); base commit verified live on GitHub (HTTP 200). No upstream fix "
    "or reference patch consulted.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8595",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)