"""Regenerate the SWE-bench Verified report PDF for sphinx-doc__sphinx-8120 (executed run, v2)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8120_Puku-Editor-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13, alignment=TA_LEFT)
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
story.append(Paragraph("SWE-bench Verified — Individual Task Attempt Record (v2: executed run)", SUB))

story.append(Paragraph("A. Tester Information", H2))
story.append(kv_table([
    ["Tester", "Khandaker Tanim Mahmud Hoque"],
    ["Benchmark date", "2026-12-22 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 401"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8120"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "795747bdb6b8fb7d717d5bbfc2c3316869e66a73 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "3b85187ffa3401e88582073c23188c147857a8a3"],
    ["Sphinx version", "3.3"],
    ["Dataset difficulty", "15 min – 1 hour"],
    ["FAIL_TO_PASS", "tests/test_intl.py::test_customize_system_message"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>locale/&lt;language&gt;/LC_MESSAGES/sphinx.po translation ignored</i> — "
    "a user-supplied locale catalog (e.g. locale/da/LC_MESSAGES/sphinx.po with updated Fig./Listing captions) is "
    "compiled to .mo by gettext_auto_build, but Sphinx keeps using the official bundled translation instead of the "
    "user's entries. Expected: user translations take effect. Full verbatim statement is preserved in the workspace "
    "evidence (dataset/problem_statement_8120.txt).", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (read from installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — displayed-effort value not observable programmatically from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0"],
    ["Benchmark workspace", "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/workspaces/task-401 (fresh clone, detached HEAD at exact base commit)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T08:51:58Z"],
    ["End time (UTC)", "2026-12-22T08:56:00Z"],
    ["Total elapsed time", "4 m 02 s (workspace preparation through verified final answer)"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within the lower bound"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue reproduced and fixed. The agent edited sphinx/application.py:_init_i18n so that "
                                "user locale directories take precedence over the bundled locale directory when loading "
                                "translations (previously the bundled dir and system default were searched first, so "
                                "user .mo entries never overrode official translations)."],
    ["Agent completed work?", "Yes — final answer produced with a minimal one-line fix plus explanatory comment."],
    ["Verifier result", "FAIL_TO_PASS tests/test_intl.py::test_customize_system_message: PASSED (1 passed) with the "
                        "official test patch applied. Full tests/test_intl.py: 46 passed, 3 failed — the same 3 tests "
                        "(test_html_meta, test_additional_targets_should_not_be_translated, "
                        "test_additional_targets_should_be_translated) fail identically at the unmodified base commit "
                        "(baseline confirmed by git stash A/B comparison), so they are pre-existing environment-related "
                        "failures, not regressions."],
    ["resolved (official harness)", "N/A — the official SWE-bench Docker harness (py39 conda image) was not run. "
                                     "Local pytest verification against the official test patch and FAIL_TO_PASS list is "
                                     "recorded above; no official resolved:true is claimed."],
    ["Errors / interruptions", "Environment setup friction only: era-incompatible auto-resolved dependencies "
                               "(pkg_resources, jinja2, alabaster 0.7.16, sphinxcontrib-applehelp 2.0.0) required pinning "
                               "to the Sphinx 3.3-era versions before tests could run. No agent-code errors."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified: <b>sphinx/application.py</b> (only source file changed). In Sphinx._init_i18n, the search order "
    "passed to locale.init was reordered: user locale directories (from CatalogRepository) now come first, followed by "
    "the bundled package locale directory and the system default (None). Since gettext merges catalogs in search order "
    "with earlier entries winning, user translations now override the official ones — fixing the reported bug.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "-            locale_dirs = [None, path.join(package_dir, 'locale')] + list(repo.locale_dirs)<br/>"
    "+            # user locale directories have highest priority, so that user<br/>"
    "+            # translations override the built-in ones (#7997)<br/>"
    "+            locale_dirs = list(repo.locale_dirs) + [path.join(package_dir, 'locale'), None]", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tool available in this session; execution and test evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8120-changes.zip — contains the modified sphinx/application.py and the exact git diff (agent-patch-8120.diff, 856 bytes)"],
    ["Timestamps evidence", "workspaces/task-401-START.txt (08:51:58Z), workspaces/task-401-END.txt (08:56:00Z)"],
    ["Test output", "pytest tests/test_intl.py::test_customize_system_message → 1 passed; full suite 46 passed / 3 pre-existing failures (baseline-verified)"],
    ["Test patch handling", "Official test patch applied for verification only, then reverted (git checkout) so the final repo diff contains only the source fix"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none for the issue itself. The 3 pre-existing test_intl.py failures are environmental "
    "(Python 3.12 vs Sphinx 3.3-era behavior) and occur identically without the fix.",
    "Missing information: official Docker-harness resolved flag (N/A, not run); UI screenshots (no tooling); "
    "displayed model effort (not observable).",
    "Environmental limitations: Sphinx 3.3 on Python 3.12 required manual dependency pinning "
    "(jinja2<3.1, docutils<0.18, alabaster==0.7.12, era-matched sphinxcontrib-* packages, setuptools<70).",
    "Deviations: the solve was performed in-session by the benchmarking agent because spawning a separate fresh chat "
    "with a model picker is not possible from this automation session; metadata was taken verbatim from the official "
    "HF SWE-bench/SWE-bench_Verified dataset. No upstream fix or reference patch was consulted; only the test_patch/"
    "FAIL_TO_PASS metadata needed for verification were used programmatically.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8120",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)