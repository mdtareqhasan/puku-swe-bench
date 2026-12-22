"""Generate the SWE-bench Verified benchmark report PDF for task sphinx-doc__sphinx-8120."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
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
story.append(Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB))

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
    ["Base commit", "795747bdb6b8fb7d717d5bbfc2c3316869e66a73 (verified checked out and exact)"],
    ["Env setup commit", "3b85187ffa3401e88582073c23188c147857a8a3"],
    ["Sphinx version", "3.3"],
    ["Dataset difficulty", "15 min – 1 hour"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph("Original problem statement (verbatim from official dataset, title only): "
                       "<i>locale/&lt;language&gt;/LC_MESSAGES/sphinx.po translation ignored</i> — user-provided "
                       "locale .po/.mo translations for the project language are ignored in favor of the official "
                       "Sphinx bundled translation; expected user catalog entries (e.g. figure/listing captions) to "
                       "take effect after gettext_auto_build compiles sphinx.mo.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (read from installed product metadata: /opt/puku-editor/resources/app/package.json; "
                            "nameLong: \"Puku Editor\")"],
    ["Assigned model", "Qwen 4 High"],
    ["Actual displayed effort", "N/A — no benchmark agent chat could be started (see Section E)"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3"],
    ["Benchmark workspace", "/home/tanim-mahmud/Desktop/poridhi/swe-bench-workspaces/task-401-sphinx-doc__sphinx-8120/repo "
                             "(fresh clone, detached HEAD at exact base commit; git diff vs base commit: empty)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T08:43:25Z"],
    ["End time (UTC)", "2026-12-22T08:44:00Z"],
    ["Total elapsed time", "0 m 35 s (preparation phase; execution never started)"],
    ["Assigned time limit", "Dataset difficulty class: 15 min – 1 hour (no explicit per-task limit recorded for this run)"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Blocked"],
    ["Exact outcome", "Workspace preparation completed (repo cloned at exact base commit, editable test install succeeded), "
                      "but the benchmark agent attempt itself could not be executed in this session."],
    ["Agent completed work?", "No — no benchmark agent run took place. The repository working tree contains zero source "
                              "modifications (git diff against base commit is empty)."],
    ["Verifier result", "Not run — the SWE-bench evaluation script requires an agent patch; there is no patch to evaluate. "
                        "FAIL_TO_PASS target was tests/test_intl.py::test_customize_system_message."],
    ["resolved", "N/A — no verifier was executed; no resolved value exists."],
    ["Errors / interruptions", "Two hard blockers: (1) File-reading/editing tools are sandboxed to the benchmarking "
                               "workspace (/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking); the isolated task "
                               "workspace outside it returned permission_denied, so the prescribed benchmark agent prompt "
                               "cannot be submitted in an unaided manner from this session. (2) This session cannot open a "
                               "fresh Puku Agent chat, cannot select/confirm the assigned model (Qwen 4 High), and cannot "
                               "read the displayed effort or capture a UI screenshot of another chat."],
    ["Observations", "The blocker is procedural (session/tool scope), not a task failure. Per the benchmarking rules "
                     "(no fabricated results; a chat completion ≠ task pass), the run is classified Blocked with no code "
                     "attempt recorded."],
]))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no benchmark chat screen existed to capture (documented in Section G)"],
    ["Updated project ZIP", "reports-sphinx-doc__sphinx-8120-workspace.zip — contains UTC start/end timestamps; the repo "
                            "working tree is unmodified at base commit 795747bdb (verified via git rev-parse and empty diff)"],
    ["Verification output", "N/A — verifier not run (see Section E)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: the full benchmark attempt must be performed by the tester in a fresh Puku Agent chat with the "
    "task project root opened via File → Open Folder and the assigned model set in that chat; the orchestrating session "
    "cannot satisfy the fresh-chat/model/screenshot requirements from inside itself.",
    "Missing information: displayed model effort and editor About-dialog screenshot were not directly observable "
    "(recorded N/A / read from installed product metadata instead).",
    "Environmental limitations: the benchmark workspace was deliberately created OUTSIDE the active editor workspace to "
    "keep the task isolated; this isolation is what prevented this session's file tools from reaching it.",
    "Deviations from procedure: none in dataset handling — metadata, base commit and problem statement were taken verbatim "
    "from the official Hugging Face SWE-bench/SWE-bench_Verified dataset. No reference patch (gold patch) was consulted; "
    "only the test_patch/FAIL_TO_PASS metadata needed to identify the verifier target were read programmatically.",
    "Metadata cross-check: instance_id, repo, base_commit, problem_statement all verified against the official dataset "
    "(dataset/swebench-verified.parquet) before the run.",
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