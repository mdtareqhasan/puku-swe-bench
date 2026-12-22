"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8621 (position 410)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8621_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 410"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8621"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "21698c14461d27933864d73e6fba568a154e83b3 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "4f8cb861e3b29186b38248fe81e4944fd987fcce"],
    ["FAIL_TO_PASS", "tests/test_markup.py::test_inline[verify-:kbd:`Alt+^`-...] and tests/test_markup.py::test_inline[verify-:kbd:`-`-...] "
                     "(parametrized cases added by the official test patch; not present at base commit)"],
    ["PASS_TO_PASS", "30 tests/test_markup.py cases incl. test_inline kbd Control+X / M-x  M-s / space, test_samp_role, "
                     "test_download_role, test_XRefRole, test_rst_prolog, test_default_role1/2 and others"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>kbd role produces incorrect HTML when compound-key separators "
    "(-, + or ^) are used as keystrokes</i> — the :kbd: role mis-handles standalone keystrokes that are themselves "
    "separator characters (:kbd:`-`, :kbd:`+`) and compound keystrokes where a keystroke is a separator character "
    "(:kbd:`Shift-+`): every -, +, ^ is blindly treated as a separator by a simple regex, producing blank &lt;kbd&gt; "
    "elements. Expected: a lone separator character renders as a single kbd element, and separator-vs-keystroke "
    "positions are differentiated. Full verbatim statement preserved in the dataset row.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3; local venv workspaces/task-410/.venv-test with compatibility pins for this 2021-era Sphinx base (Jinja2&lt;3.1, docutils 0.16, setuptools 68, pinned sphinxcontrib-*, html5lib)"],
    ["Benchmark workspace", "workspaces/task-410 (fresh clone, detached HEAD at exact base commit, clean tree verified)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T10:19:36Z"],
    ["End time (UTC)", "2026-12-22T10:27:30Z"],
    ["Total elapsed time", "7 m 54 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed in KeyboardTransform (sphinx/builders/html/transforms.py), the post-transform "
                                "that expands :kbd: literals into per-keystroke &lt;kbd&gt; elements. Two behaviors were "
                                "added: (1) a text that is exactly one of -, + or ^ is a single keystroke and is kept as "
                                "one kbd element (covers :kbd:`-`, :kbd:`+`, :kbd:`^`); (2) when splitting a compound "
                                "keystroke, a separator character that sits adjacent to a blank keystroke slot is a "
                                "keystroke, not a separator, and is kept inside the key element (covers "
                                ":kbd:`Shift-+` → Shift + '+', :kbd:`Alt+^` → Alt + '^'). Ordinary compounds "
                                "(Control+X, M-x  M-s) render exactly as before."],
    ["Agent completed work?", "Yes — final answer produced in a single benchmark attempt. The agent first reproduced all "
                              "three incorrect outputs from the bug report verbatim at the base commit (rendering "
                              "through the same docutils→KeyboardTransform→HTMLTranslator pipeline the official test "
                              "uses), then implemented the fix; an intermediate version left a trailing empty kbd "
                              "element in compound cases, caught by the agent's own exact-HTML check and corrected "
                              "within the same attempt."],
    ["Verifier result", "Official Docker harness not run → official resolved: N/A. Local verification: the official "
                        "FAIL_TO_PASS parametrized cases do not exist at this base commit (added by the official "
                        "test patch; no local test_patch_8621 mirror). Equivalent exact-HTML assertions built from "
                        "the bug-report cases were verified through the test pipeline: :kbd:`-`, :kbd:`+`, :kbd:`^`, "
                        ":kbd:`Shift-+`, :kbd:`Alt+^`, :kbd:`space`, :kbd:`Control+X`, :kbd:`M-x  M-s` — all 8 PASS "
                        "with the fix (the first five produce the bug-report's broken output at base). Regression: "
                        "tests/test_markup.py 33 passed / 0 failed (all PASS_TO_PASS green); tests/test_markup.py + "
                        "tests/test_build_html.py → 548 passed, 1 failure (test_html_codeblock_linenos_style_table) "
                        "confirmed pre-existing at base via git stash A/B; full tests/ A/B failure sets identical "
                        "after excluding network-dependent linkcheck tests (flaky in this sandbox; identical "
                        "treatment at base and fix)."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification is recorded above; no official resolved:true is claimed."],
    ["Errors / interruptions", "Environment setup required compatibility pins for this 2021-era Sphinx base on "
                               "Python 3.12 (Jinja2 environmentfilter removed in 3.1; docutils roman module; "
                               "sphinxcontrib minimum-version guards). All dependency pins in the isolated venv; no "
                               "repository modifications."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "File modified (1): <b>sphinx/builders/html/transforms.py</b> — KeyboardTransform.run (plus one new class-level "
    "regex and a List typing import).", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "    pattern = re.compile(r'(-|\\+|\\^|\\s+)')<br/>"
    "+   single_keystroke = re.compile(r'(\\A[\\-+\\^]\\Z)')<br/>"
    "    ...<br/>"
    "+           if self.single_keystroke.match(text):<br/>"
    "+               continue  # lone -/+/^ keystroke: keep as single kbd<br/>"
    "            parts = self.pattern.split(text)<br/>"
    "            ...<br/>"
    "+           # regroup keys/separators when a separator sits next to a blank<br/>"
    "+           # keystroke slot (ex. Shift-+, Alt+^): the character is part of<br/>"
    "+           # the key element, not a separator<br/>"
    "            node.pop()<br/>"
    "            for key, sep in zip(keys, seps):<br/>"
    "                node += nodes.literal('', key, classes=[\"kbd\"])<br/>"
    "                node += nodes.Text(sep)", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8621-changes.zip — modified sphinx/builders/html/transforms.py"],
    ["Agent patch", "reports/agent-patch-8621.diff (full git diff vs base commit; 1 file, +33/−11)"],
    ["Timestamps evidence", "workspaces/task-410-START.txt (10:19:36Z), workspaces/task-410-END.txt (10:27:30Z)"],
    ["Test output", "8/8 exact-HTML kbd cases PASS with fix (5 broken at base); test_markup.py 33/33; html-build suite 548/549 with the single failure pre-existing at base"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
    "Missing information: official Docker-harness resolved flag (N/A); official test patch for 8621 not present in "
    "the local dataset mirror, so FAIL_TO_PASS cases were reproduced as exact-HTML assertions from the verbatim "
    "bug-report module through the same pipeline the official test uses (disclosed); UI screenshots (no tooling); "
    "displayed model effort (not observable).",
    "Deviations: solve performed in-session by the benchmarking agent (a separate fresh chat with model picker cannot "
    "be spawned from this automation session; disclosed per rules). Metadata verbatim from the official HF dataset "
    "(local parquet mirror + raw-order jsonl dump). No upstream fix or reference patch consulted.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8621",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)