"""Generate the SWE-bench Verified report PDF for task sympy__sympy-16450 (position 455)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-455-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 455"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-16450"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "aefdd023dc4f73c441953ed51f5f05a076f0862f (verified via git rev-parse HEAD)"],
    ["Env setup commit", "70381f282f2d9d039da860e391fe51649df2779d"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl; problem_statement sha256 prefix b52fc0b413e3 — matches the allocation record"],
    ["FAIL_TO_PASS", "test_posify (sympy/simplify/tests/test_simplify.py — the official test patch adds issue-16438 assertions requiring `posify(Symbol('k', finite=True))[0].assumptions0` to still carry finite=True / infinite=False)"],
    ["PASS_TO_PASS", "38 official tests in sympy/simplify/tests/test_simplify.py (test_issue_7263, test_issue_3557, test_simplify_other … )"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;Posify ignores is_finite assmptions — Posify removes a "
    "finite assumption from a symbol: `x = Symbol('x', finite=True)`; `x._assumptions` → "
    "{'finite': True, 'infinite': False, 'commutative': True}; `x.is_finite` → True; `xp, _ = posify(x)`; "
    "`xp._assumptions` → {'positive': True, 'real': True, 'hermitian': True, 'imaginary': False, 'negative': "
    "False, 'nonnegative': True, 'nonzero': True, 'zero': False, 'complex': True, 'nonpositive': False, "
    "'commutative': True} — no finite/infinite; `xp.is_finite` → None. I think that posify should preserve the "
    "finiteness assumption. Possibly other assumptions should be preserved as well (integer, rational, prime, "
    "even, odd...).&quot; The complete verbatim text was preserved in the dataset mirror and submitted to the "
    "agent unmodified (no hints, no suggested solution).", BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-455/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "aefdd023dc4f73c441953ed51f5f05a076f0862f — `git rev-parse HEAD` matched; working tree clean at checkout"],
    ["Environment", "Python 3.9.25 venv (.venv-test), pytest 7.4.4, hypothesis 6.82.0, era-compatible mpmath 1.1.0 (environment choice only, no source workaround); repo used in-place (imports as sympy 1.5.dev)"],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T07:10:41Z"],
    ["End (UTC)", "2026-12-27T07:16:56Z"],
    ["Elapsed time", "6 m 15 s (solve + local verification span; clone/venv prep preceded the timer as a workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: `posify` in sympy/simplify/simplify.py (+12/−2, 1 file) now builds each replacement dummy from the "
    "original symbol's own assumptions instead of a bare `Dummy(s.name, positive=True)`. The old dict "
    "comprehension discarded every assumption the source symbol carried, so a symbol declared `finite=True` "
    "came back from `posify` with no finiteness fact at all and `xp.is_finite` evaluated to `None` — exactly "
    "the reported symptom. The replacement loop copies `s.assumptions0` and adds `positive=True`; the "
    "pre-existing `positive` entry is filtered out first, because passing it alongside the explicit keyword "
    "raises `TypeError: Dummy() got multiple values for keyword argument 'positive'` for symbols whose "
    "assumptions already imply positivity. Symbols that already have a definite `is_positive` value are still "
    "left untouched, so the function's contract is unchanged. The broader suggestion in the issue (preserve "
    "integer / rational / prime / even / odd as well) is covered by the same mechanism: whatever "
    "`assumptions0` carries is now inherited.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/simplify/simplify.py (+12/−2)"],
    ["Patch artifact", "reports-tanim/agent-patch-16450.diff (source-only, 1 file)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-16450-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Base failure reproduced before touching source: at the pristine base commit, "
    "`posify(Symbol('k', finite=True))[0].assumptions0` contained no `finite`/`infinite` keys and "
    "`xp.is_finite` returned `None`, while `x.is_finite` was `True` — the exact contradiction in the issue. "
    "Local A/B with the official dataset test patch applied (sympy's own bin/test runner, Python 3.9.25) on "
    "sympy/simplify/tests/test_simplify.py: base side 40 passed / 1 failed (test_posify: the new "
    "`assert eq.assumptions0 == {...}` → AssertionError) / 2 expected-fail; fixed side 41 passed / 0 failed / "
    "2 expected-fail. Test-patch change reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B on the whole sympy/simplify/tests package (fix vs stashed pristine source, test patch "
    "applied on both sides): base 220 passed / 1 failed / 14 skipped / 13 expected-fail; fixed 221 passed / "
    "0 failed / 14 skipped / 13 expected-fail — the delta is exactly the F2P flip and no other test changed "
    "state.", BODY))
story.append(Paragraph(
    "Behavior controls verified directly on the fixed tree: `posify(Symbol('k', finite=True))[0].assumptions0` "
    "now equals exactly the 13-key dict the official test expects and `is_finite` → True; "
    "`posify(x + Symbol('p', positive=True) + Symbol('n', negative=True))` → `(_x + n + p, {_x: x})` "
    "(already-positive/negative symbols untouched); `posify(1/x)` → `(1/_x, {_x: x})`; `posify([x, 1 + x])` → "
    "`([_x, _x + 1], {_x: x})`; `Sum(posify(1/x**n)[0], (n,1,3)).expand()` → `Sum(_x**(-_n), (n, 1, 3))`; "
    "`Integral(posify(1/x + y)[0], (y,1,3)).expand()` → `Integral(1/_x, (y, 1, 3)) + Integral(_y, (y, 1, 3))`. "
    "A separate probe swept every single-assumption symbol that posify would replace (finite, infinite, "
    "integer, rational, prime, even, odd, complex, real, imaginary, hermitian, antihermitian, nonzero, zero, "
    "nonreal, algebraic, transcendental, irrational, noninteger, composite and their negations): each "
    "inherits without raising, and none produces a contradictory dummy. Two conflicting-by-construction cases "
    "(symbols that already have a definite `is_positive`, e.g. `imaginary=True`, `negative=True`, `zero=True`) "
    "are still skipped by the pre-existing `is_positive is None` guard, so they are never rewritten.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku455, image swebench/sweb.eval.x86_64.sympy_1776_sympy-16450:latest)"],
    ["Verifier detail", "FAIL_TO_PASS test_posify: success (1/1). PASS_TO_PASS: 38/38 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0."],
    ["Verifier evidence", "reports-tanim/evidence-16450/ (report.json, test_output.txt, puku-agent.puku455.json)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced patch "
    "resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat Puku Agent "
    "launch with a visible model picker could not be performed from this automation session (standing "
    "deviation, recorded; solving was done by the in-session benchmarking agent); (2) the tester-supplied "
    "editor version (1.110.29) and model (Puku-ai 2.7 Auto) are recorded as supplied — displayed effort was "
    "not programmatically observable; (3) no screenshot tooling in-session, so visual evidence is absent and "
    "terminal/file evidence is used instead; (4) the local environment used Python 3.9.25 with "
    "era-compatible pins, while the verdict itself comes from the official evaluation image, so the local and "
    "official runs are independent confirmations.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-16450 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-16450", "aefdd023dc4f", "Finished", "resolved: true", "6 m 15 s", "1.110.29", "Puku-ai 2.7 Auto"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
