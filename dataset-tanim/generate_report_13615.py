"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13615 (position 436)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-436-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 436"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13615"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "50d8a102f0735da8e165a0369bbb994c7d0592a6 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl)"],
    ["Version / difficulty", "1.1 / 15 min - 1 hour (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_Complement (sympy/sets/tests/test_sets.py) — extended by the official test patch (+4 lines; asserts Complement(FiniteSet(x, y, 2), Interval(-10, 10)) == Complement(FiniteSet(x, y), Interval(-10, 10)))"],
    ["PASS_TO_PASS", "70 tests across sympy/sets/tests; official list executed in full"],
    ["Problem statement", "sha256 prefix 0104f2ab13e8 (len 201); \"Complement doesn't work when input is a mixture of Symbols and numbers\" — Complement(FiniteSet(x, y, 2), Interval(-10, 10)) returned {x, y}, dropping the certainly-absent number 2 instead of yielding {x, y} \\ [-10, 10]. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T15:31:00Z"],
    ["End (UTC)", "2026-12-23T15:36:36Z"],
    ["Elapsed time", "5 m 36 s solve+verify span (timer started at environment readiness; clone/venv prep counted separately as workflow step 2)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: Complement.reduce(A, B) delegated to B._complement(A); for "
    "B = Interval the Set-level _complement fell into the base branch that builds "
    "FiniteSet(*[el for el in other if self.contains(el) != True]) — keeping elements whose "
    "membership is not provably true. That filter silently dropped nothing but also never "
    "removed 2 correctly... precisely: contains(2) is True so 2 was removed, while the "
    "conditional membership of x/y left them, producing FiniteSet {x, y} and losing the "
    "unevaluated difference entirely. Fix (+17, 1 file, sympy/sets/sets.py): Complement.reduce "
    "gains a mixed-FiniteSet-vs-Interval guard — elements are classified via B.contains(el) "
    "into definitely-inside (S.true), definitely-outside (S.false) and unknown; when the set "
    "mixes unknown-membership symbols with certainly-inside numbers, the result keeps only "
    "the unknown elements inside an unevaluated Complement({symbols}, B), preserving the "
    "original difference exactly: {x, y, 2} \\ [-10, 10] -> Complement({x, y}, [-10, 10]). "
    "The guard is scoped to isinstance(B, Interval) so finite-set subtractions (strings, "
    "numbers) keep their previous fast paths. Three earlier iterations were explored and "
    "rejected in-run (guard in Set._complement caused RecursionError-free but incomplete "
    "shapes; broader guards broke test_difference string case and test_issue_9808; the final "
    "diff passes all of them — detected via the official P2P list after each iteration).", BODY))
story.append(kv_table([
    ["Modified files", "sympy/sets/sets.py (+17)"],
    ["Patch artifact", "reports-tanim/agent-patch-13615.diff (28 lines, md5 24eacee28f57537dee77ce5ac92ff315)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13615-changes.zip (md5 727733deb4e6c695468eb750e43c2629)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (50d8a102f0, HEAD verified, clean "
    "tree); repo imports as sympy 1.1.2.dev under a Python 3.9.25 venv (.venv) with "
    "era-compatible mpmath 1.1.0 + pytest/hypothesis (environment choice only, no source "
    "workaround); repo used in-place from the clone root. Official dataset test patch "
    "(+4 lines) applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_Complement FAILED at base (AssertionError — got {x, y}, expected the "
    "unevaluated Complement shape). With the fix: PASSED; issue reproduction checked directly "
    "and object-equality against the official expectation confirmed. All 70 official "
    "PASS_TO_PASS plus the F2P case run individually against the fixed tree: 71 passed / "
    "0 failed (includes test_difference, test_complement, test_issue_9808, "
    "test_issue_Symbol_inter — the exact cases broken by earlier iterations).", BODY))
story.append(Paragraph(
    "Regression: full sympy/sets/tests/ package both sides: fixed tree 116 passed / 3 xfail "
    "vs base 116 passed / 3 xfail — identical result sets, zero regressions; standalone "
    "test_sets.py 72 passed / 2 xfail with the test patch (delta vs base = the new assertion "
    "passing). Test-patch change reverted afterwards so the saved patch is source-only.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13615.diff; sympy__sympy-13615-changes.zip; workspaces-tanim/task-436-{START,END}.txt timestamps; git diff output recorded in-session"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Complement of a mixed Symbol/number FiniteSet against an Interval now "
    "preserves every element (certainly-inside numbers removed, conditional symbols kept in "
    "an unevaluated difference), matching the official expectation exactly, with zero "
    "regressions across the whole sets package. Limitations: (1) official verifier not "
    "exercised → resolved: N/A; (2) the separate fresh-chat agent launch with visible model "
    "picker could not be performed from this automation session (standing deviation, "
    "recorded); (3) no screenshot tooling in-session — terminal/file evidence only; (4) the "
    "elapsed window measures the solve+verify span after environment readiness (clone and "
    "venv build ran before the timer, documented as workspace preparation); (5) several "
    "intermediate fix designs were tried and rejected in-run by the official P2P cases; the "
    "final diff is the tested one; (6) sympy's legacy module layout required importlib-based "
    "test invocation for the direct-case runs (tooling note, not a repo change).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13615 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13615", "50d8a102f0", "Finished", "N/A", "5 m 36 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")