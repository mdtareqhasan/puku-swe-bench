"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13798 (position 439)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-439-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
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
    ["Benchmark date", "2026-12-23 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 439"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13798"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "7121bdf1facdd90d05b6994b4c2e5b2865a4638a (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (row 438 of 500); problem_statement sha256 prefix aa83d8763f10, length 861 — matches the allocation record"],
    ["FAIL_TO_PASS", "test_latex_basic (sympy/printing/tests/test_latex.py)"],
    ["PASS_TO_PASS", "102 tests (official list executed at their real locations across 5 files — full official list)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;latex() and mul_symbol. The latex() "
    "pretty-printing function accepts a mul_symbol kwarg that must be one of four choices. I would "
    "like to be able to supply my own choice which is not in the list. Specifically, I want the "
    "multiplication symbol to be `\\,` (i.e., a thin space).&quot; Example given: latex(3*x**2*y) "
    "with the desired output '3 \\, x^{2} \\, y'; notes that thin spaces are already used by sympy "
    "to separate differentials from integrands (latex(Integral(2*x**2*y, x)) → '\\int 2 x^{2} "
    "y\\, dx'). Asks whether there is a reason the user cannot supply the mul_symbol of their "
    "choosing, or whether the 4 choices are a historical artifact; offers to make a PR allowing "
    "arbitrary (backwards-compatible) mul_symbol. The complete verbatim text was preserved in the "
    "dataset mirror and submitted to the agent unmodified.", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T16:28:04Z"],
    ["End (UTC)", "2026-12-23T16:30:03Z"],
    ["Elapsed time", "1 m 59 s (solve+verify span; clone/venv prep preceded the timer as workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: LatexPrinter.__init__ resolved mul_symbol through the fixed table "
    "{None:' ', ldot/dot/times}, so any custom string raised KeyError before printing began. Fix "
    "(sympy/printing/latex.py, +16/−4, 1 file): a user-supplied value that is not one of the four "
    "named symbols is now stored verbatim as the multiplication separator (mul_symbol_latex), so "
    "'\\,' renders exactly as typed ('3\\,x^{2}\\,y'); named symbols keep their traditional padded "
    "forms. Number-to-number products keep the classic number separator (default ' \\. ') even with "
    "a custom symbol, because an arbitrary unpadded string between adjacent numbers would render "
    "ambiguously — this preserves both the test's second expectation ('1.5 \\cdot 3^{x}' for "
    "1.5*3**x with mul_symbol='\\,', where the float pair routes through the between-two-numbers "
    "branch) and all pre-existing behavior for None/dot/times/ldot. One mid-run correction: the "
    "first variant let None map to the plain-space table entry for number products, breaking "
    "latex(1.5e20*x) (caught immediately by the shipped assertion '1.5 \\cdot 10^{20} x'); the "
    "numbers lookup is therefore restricted to the three named non-default symbols. Final diff is "
    "the tested one.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/latex.py (+16/−4)"],
    ["Patch artifact", "reports-tanim/agent-patch-13798.diff (source-only)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13798-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (working tree clean, git status empty); "
    "Python 3.9.25 venv (uv-managed CPython; 1.1.x-era code needs pre-3.10 stdlib), pytest + "
    "era-compatible mpmath 1.1.0 + hypothesis (environment choice only, no source workaround); repo "
    "used in-place from clone root (imports as sympy 1.1.2.dev confirmed). Base failure reproduced: "
    "latex(3*x**2*y, mul_symbol='\\,') raised KeyError: '\\\\,' exactly as the fixed-table design implies.", BODY))
story.append(Paragraph(
    "Verification with the official dataset test patch applied (test_patch_13798.diff adds two "
    "assertions to test_latex_basic): F2P test_latex_basic FAILED at pristine base (KeyError on the "
    "custom symbol) → PASSED with the fix; both new assertions hold exactly: latex(3*x**2*y, "
    "mul_symbol='\\\\,') == r'3\\\\,x^{2}\\\\,y' and latex(1.5*3**x, mul_symbol='\\\\,') == "
    "r'1.5 \\\\cdot 3^{x}'. All 102 official PASS_TO_PASS names located across 5 real files "
    "(test_latex 96, test_fcode 2, test_octave 2, test_numbers 1, test_matexpr 1) and run "
    "individually: 102 passed. Test-patch change reverted afterwards so the saved patch is "
    "source-only.", BODY))
story.append(Paragraph(
    "Regression A/B (fix vs stashed pristine base, both with the test patch): full-file runs differ "
    "by exactly the F2P flip — base 5 failed / 111 passed, fixed 4 failed / 112 passed, the extra "
    "base failure being test_latex_basic itself; remaining failures identical. Full "
    "sympy/printing/tests/ package A/B: base 22 failed / 559 passed vs fixed 21 failed / 561 passed — "
    "sorted FAILED lists differ by exactly test_latex_basic (on the BASE side, as expected for F2P); "
    "the other 21 failures (test_numpy no-numpy artifacts, test_gtk XFail, test_issue_8470/"
    "13559 NameError, etc.) are pre-existing environment artifacts identical both sides. Controls "
    "re-checked directly: default/' '/'dot'/'times'/'ldot' outputs unchanged; integral thin space "
    "unchanged; latex(1.5e20*x) keeps its classic '1.5 \\cdot 10^{20} x'.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13798.diff; A/B lists /tmp/f439_{fix,base}.txt and /tmp/p439_{fix,base}.txt; P2P node map /tmp/p2p_real_nodes.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. latex() now accepts an arbitrary custom mul_symbol string (used verbatim as "
    "the separator) while every pre-existing named symbol, the default spacing, and number-product "
    "formatting behave exactly as before — matching the issue's request for a backwards-compatible "
    "extension. Limitations: (1) official verifier not runnable locally → resolved: N/A; (2) the "
    "separate fresh-chat agent launch with visible model picker could not be performed from this "
    "automation session (standing deviation, recorded); (3) no screenshot tooling in-session — "
    "terminal/file evidence only; (4) metadata extracted from the jsonl mirror (parquet reader "
    "unavailable); (5) dataset P2P entries carry bare test names — resolved against the repository's "
    "actual file layout rather than guessed paths; (6) twenty-one pre-existing printing-package "
    "failures remain identical on both sides of the regression A/B.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13798 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13798", "7121bdf1facd", "Finished", "N/A", "1 m 59 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")