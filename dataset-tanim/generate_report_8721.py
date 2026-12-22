"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8721 (position 412)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8721_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 412"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8721"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "82ef497a8c88f0f6e50d84520e7276bfbf65025d (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "4f8cb861e3b29186b38248fe81e4944fd987fcce"],
    ["FAIL_TO_PASS", "tests/test_ext_viewcode.py::test_viewcode_epub_default (added by the official test patch; not present at base commit)"],
    ["PASS_TO_PASS", "tests/test_ext_viewcode.py::test_viewcode_epub_enabled, ::test_linkcode, ::test_local_source_files "
                     "(the first is also new; the latter two exist at base and pass)"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>viewcode creates pages for epub even if `viewcode_enable_epub=False` on "
    "`make html epub`</i> — running make html followed by make epub (sharing the pickled environment) packages the "
    "viewcode _modules pages into the epub even though the default config disables them for epub. Expected: module "
    "pages should not be created for epub by default. Full verbatim statement preserved in the dataset row.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3; local venv workspaces/task-412/.venv-test with compatibility pins for this 2021-era Sphinx base (Jinja2&lt;3.1, docutils 0.16, setuptools 68, pinned sphinxcontrib-*, html5lib)"],
    ["Benchmark workspace", "workspaces/task-412 (fresh clone, detached HEAD at exact base commit, clean tree verified)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T10:52:18Z"],
    ["End time (UTC)", "2026-12-22T11:00:55Z"],
    ["Total elapsed time", "8 m 37 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed in sphinx/ext/viewcode.py. The epub guard existed only in the "
                                "doctree-read handler, so a fresh epub build never populated _viewcode_modules — but "
                                "on incremental builds (the reported `make html epub` sequence) the pickled "
                                "environment already carried the modules collected by the html build, and "
                                "collect_pages emitted them into the epub regardless of viewcode_enable_epub. The "
                                "fix adds the same epub/config guard at the top of collect_pages, so epub builders "
                                "skip module-page generation unless the config explicitly enables them."],
    ["Agent completed work?", "Yes — final answer produced in a single benchmark attempt. The agent reproduced the "
                              "bug first with a real two-step build (html then epub sharing one doctrees dir): the "
                              "resulting Python.epub contained _modules/index.xhtml, _modules/spam/mod1.xhtml and "
                              "_modules/spam/mod2.xhtml despite the default config. After the fix the same sequence "
                              "produces an epub with zero _modules entries, while a build with "
                              "viewcode_enable_epub=True still includes them (control verified both ways)."],
    ["Verifier result", "Official Docker harness not run → official resolved: N/A. Local verification: the official "
                        "FAIL_TO_PASS test (test_viewcode_epub_default) is added by the official test patch and is "
                        "not present at this base commit; no local test_patch_8721 mirror exists. Equivalent "
                        "assertions on the built epub zip (default → no _modules entries; enabled → _modules "
                        "entries present) PASSED with the fix. PASS_TO_PASS cases present at base (test_linkcode, "
                        "test_local_source_files) PASS with the fix; the third P2P case "
                        "(test_viewcode_epub_enabled) is new in the official patch — its equivalent (enabled=True "
                        "still includes module pages) PASSED. The one pre-existing failure in tests/test_ext_viewcode.py "
                        "(test_viewcode, a pygments-markup artifact of the Python 3.12 environment) is present at "
                        "base too. Full tests/ A/B: failure sets identical after excluding network-flaky linkcheck "
                        "tests (27 pre-existing environment failures, byte-identical at base and fix)."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification is recorded above; no official resolved:true is claimed."],
    ["Errors / interruptions", "Environment setup required compatibility pins for this 2021-era Sphinx base on "
                               "Python 3.12 (Jinja2 environmentfilter removed in 3.1; docutils roman module; "
                               "sphinxcontrib minimum-version guards). Reproduction harness iterations were needed "
                               "to locate the epub output path and to distinguish fresh vs incremental builds — all "
                               "in throwaway scripts; the final diff is source-only."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified (1): <b>sphinx/ext/viewcode.py</b> — epub/config guard added at the top of "
    "<b>collect_pages</b>.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    " def collect_pages(app: Sphinx) -&gt; Generator[Tuple[str, Dict[str, Any], str], None, None]:<br/>"
    "     env = app.builder.env<br/>"
    "+    if app.builder.name.startswith(\"epub\") and not env.config.viewcode_enable_epub:<br/>"
    "+        # don't generate module pages for epub builders unless explicitly<br/>"
    "+        # enabled (ex. on incremental builds the environment may still carry<br/>"
    "+        # _viewcode_modules collected by a previous html build)<br/>"
    "+        return<br/>"
    "     if not hasattr(env, '_viewcode_modules'):<br/>"
    "         return", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8721-changes.zip — modified sphinx/ext/viewcode.py"],
    ["Agent patch", "reports/agent-patch-8721.diff (full git diff vs base commit; 1 file, +5 lines)"],
    ["Timestamps evidence", "workspaces/task-412-START.txt (10:52:18Z), workspaces/task-412-END.txt (11:00:55Z)"],
    ["Test output", "incremental epub build: before fix 3 _modules entries in Python.epub, after fix 0; enabled=True control still includes them; test_linkcode + test_local_source_files PASS; full-suite A/B identical (non-network)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
    "Missing information: official Docker-harness resolved flag (N/A); official test patch for 8721 not present in "
    "the local dataset mirror, so FAIL_TO_PASS was reproduced as equivalent epub-zip assertions through real two-step "
    "(html → epub, shared doctrees) builds (disclosed); UI screenshots (no tooling); displayed model effort (not "
    "observable).",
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
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8721",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)