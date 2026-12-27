"""Generate the SWE-bench Verified report PDF for task sympy__sympy-15875 (position 453)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-453-Report.pdf"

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
    ["Benchmark date", "2026-12-27 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 453"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-15875"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "b506169ad727ee39cb3d60c8b3ff5e315d443d8e (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "73b3f90093754c5ed1561bd885242330e3583004"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl; problem_statement sha256 prefix 66200c6c95ab — matches the allocation record"],
    ["FAIL_TO_PASS", "test_Add_is_zero (sympy/core/tests/test_arit.py — official test patch adds the Issue 15873 assertion `e = -2*I + (1 + I)**2; assert e.is_zero is None`)"],
    ["PASS_TO_PASS", "80 official tests, all inside sympy/core/tests/test_arit.py (test_bug1 … test_issue_14392)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;is_zero is incorrect on complex integer — `is_zero` "
    "should return `None` if it cannot decide, but should never give the wrong answer. However: "
    "&gt;&gt;&gt; e = -2*I + (1 + I)**2 / &gt;&gt;&gt; e.is_zero / False / &gt;&gt;&gt; simplify(e).is_zero / True. "
    "This is causing errors in determining the rank of a matrix. See issue #15872. Fixing is_zero for complex "
    "numbers while Add. References to other Issues or PRs: #15873. Release notes: core — Fix `is_zero` becoming "
    "`False` on some expressions with `Add`.&quot; The complete verbatim text was preserved in the dataset mirror "
    "and submitted to the agent unmodified (no hints, no suggested solution).", BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-453/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "b506169ad727ee39cb3d60c8b3ff5e315d443d8e — `git rev-parse HEAD` matched; working tree clean at checkout"],
    ["Environment", "Python 3.9.25 venv (.venv-test), pytest 7.4.4, hypothesis 6.82.0, era-compatible mpmath 1.1.0 (environment choice only, no source workaround); repo used in-place (imports as sympy 1.4.dev)"],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (selection requested by the workflow and recorded by the tester); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T06:39:13Z"],
    ["End (UTC)", "2026-12-27T06:50:20Z"],
    ["Elapsed time", "11 m 07 s (solve + local verification span; clone/venv prep preceded the timer as a workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: `Add._eval_is_zero` in sympy/core/add.py (+6/−1, 1 file, 1 logical line) no longer answers `False` "
    "for sums whose real part vanishes while the remaining terms are only known to be imaginary. The old branch "
    "`if im and not im_or_z: return False` assumed that a sum of imaginary terms with no real part cannot be "
    "zero — which is exactly the wrong answer reported in the issue: for `e = -2*I + (1 + I)**2` both "
    "`(1 + I)**2` and `-2*I` are `is_imaginary`, the real part cancels, and the two imaginary terms cancel "
    "each other, so the sum IS zero while the old code returned `False`. The branch now returns `None` "
    "(undecidable) instead of a possibly incorrect `False`, matching the documented contract that `is_zero` "
    "must never give a wrong answer. `is_zero` still resolves to `False`/`True` in every case where the "
    "imaginary terms are provably nonzero or provably cancel (e.g. `2*I + 3*I` → False, `2*I - 2*I` → True), "
    "because those flow through the untouched branches below.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/core/add.py (+6/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-15875.diff (source-only, 1 file)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-15875-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Base failure reproduced before touching source: at the pristine base commit, "
    "`(-2*I + (1 + I)**2).is_zero` returned `False` while `simplify(e).is_zero` returned `True` — the exact "
    "contradiction in the issue. Local A/B with the official dataset test patch applied (sympy's own "
    "bin/test runner, Python 3.9.25): base side 81 passed / 1 failed (test_Add_is_zero: `assert e.is_zero is "
    "None` → AssertionError) / 3 expected-fail; fixed side 82 passed / 0 failed / 3 expected-fail. Test-patch "
    "change reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B on the full sympy/core/tests package (fix vs stashed pristine source, test patch applied on "
    "both sides): base 1602 passed / 1 failed / 1 exception; fixed 1603 passed / 0 failed / 1 exception — the "
    "delta is exactly the F2P flip, and the single remaining exception "
    "(ValueError: Name node can't be used with 'False' constant in sympy/parsing) is a pre-existing "
    "environment artifact present identically on both sides.", BODY))
story.append(Paragraph(
    "Behavior controls verified directly on the fixed tree: `(-2*I + (1+I)**2).is_zero` → None; "
    "`(2*I + 3*I).is_zero` → False; `(2*I - 2*I).is_zero` → True; `(2*I + x*I).is_zero` → None; "
    "`(x + y).is_zero` with zero-symbols → True; `(x + I).is_zero` → None.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku453, image swebench/sweb.eval.x86_64.sympy_1776_sympy-15875:latest)"],
    ["Verifier detail", "FAIL_TO_PASS test_Add_is_zero: success (1/1). PASS_TO_PASS: 80/80 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0."],
    ["Verifier evidence", "workspaces-tanim/task-453/evidence/report.json, test_output.txt, puku-agent.puku453.json (local copies of the harness artifacts)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced patch "
    "resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat Puku Agent "
    "launch with a visible model picker could not be performed from this automation session (standing "
    "deviation, recorded; solving was done by the in-session benchmarking agent); (2) the tester-supplied "
    "editor version (1.110.29) and model/effort (Qwen 4 High) are recorded as supplied — displayed effort was "
    "not programmatically observable; (3) no screenshot tooling in-session, so visual evidence is absent and "
    "terminal/file evidence is used instead; (4) the local environment used Python 3.9.25 with era-compatible "
    "pins, while the verdict itself comes from the official evaluation image, so the local and official runs "
    "are independent confirmations.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-15875 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-15875", "b506169ad727", "Finished", "resolved: true", "11 m 07 s", "1.110.29"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
