"""Generate the SWE-bench Verified report PDF for task sympy__sympy-12096 (position 427)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-12096_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 427"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-12096"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "d7c3045115693e887bcd03599b7ca4650ac5f2cb (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "50b81f9f6be151014501ffac44e5dc6b2416938f"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "test_issue_12092 (1 test, in sympy/utilities/tests/test_lambdify.py; added by the official test patch)"],
    ["PASS_TO_PASS", "43 tests in sympy/utilities/tests/test_lambdify.py (official list executed in full)"],
]))

story.append(Paragraph(
    "<b>evalf does not call _imp_ recursively.</b> With implemented_function('f', lambda x: "
    "x**2) and implemented_function('g', lambda x: 2*x): f(2).evalf() gives 4.0, g(2).evalf() "
    "gives 4.0, but f(g(2)).evalf() returns unevaluated 'f(g(2))' instead of 16. The code for "
    "this is in Function._eval_evalf. It isn't calling evalf recursively on the return of "
    "_imp_. (Full verbatim statement preserved in the dataset mirror; the complete text was "
    "submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T12:08:07Z"],
    ["End (UTC)", "2026-12-23T12:28:21Z"],
    ["Elapsed time", "20 m 14 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: in sympy/core/function.py, Function._eval_evalf's fallback branch wraps the "
    "implemented function's return value directly — 'Float(self._imp_(*self.args), prec)'. When "
    "_imp_ itself returns a symbolic expression built from other implemented functions (e.g. "
    "f(g(2)) where g's implementation yields an applied Function object rather than a plain "
    "number), Float(...) receives a symbolic argument it cannot evaluate and the outer evalf "
    "stalls, printing 'f(g(2))' unevaluated. Fix (sympy/core/function.py, +1/−1, one line): "
    "the fallback evaluates the inner result first — 'Float(self._imp_(*self.args).evalf(prec), "
    "prec)' — so nested implemented-function compositions are evaluated recursively before the "
    "outer Float conversion. Non-symbolic scalar returns pass through .evalf() unchanged, so "
    "single-level behavior is identical.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/core/function.py (+1/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-12096.diff (528 B, md5 610f6d88a439ba0da1a446b9c9a8e734)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-12096-changes.zip (md5 80d3b6729cb323c2f0f825ae47563c7f)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (d7c3045115, HEAD verified); sympy 1.0 "
    "requires pre-3.10 stdlib semantics, so the venv (.venv-test) runs Python 3.9.25 with pytest "
    "+ era-compatible mpmath (1.1.0, pinned after unpinned mpmath 1.4.1 surfaced unrelated "
    "evalf formatting failures — environment choice only, no source workaround); repo used "
    "in-place from the clone root (sympy 1.0.1.dev imports confirmed). Official dataset test "
    "patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_issue_12092 FAILED at base ('assert f(f(2)...' — the composition stayed "
    "unevaluated). With the fix: PASSED. Bug-report reproduction exactly as written: f(2).evalf "
    "= 4.00000000000000, g(2).evalf = 4.00000000000000, and f(g(2)).evalf = 16.0000000000000 "
    "(was unevaluated 'f(g(2))'). All 43 official PASS_TO_PASS tests run in full: 43 passed. "
    "The test-patch change was reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: A/B of sympy/core/tests/test_evalf.py + sympy/utilities/tests/test_lambdify.py "
    "(fixed tree vs stashed pristine base): 28 failed / 90 passed on BOTH sides; diff of sorted "
    "FAILED lists reported IDENTICAL. Those 28 failures are pre-existing environment artifacts "
    "of running this 2017-era codebase without the official harness image — numpy-backed "
    "printer tests, tensorflow-availability guards, Indexed/numexpr support gaps, and complex "
    "evalf string-formatting drift — unrelated to this change.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-12096.diff; A/B failure lists /tmp/{base,fixed}_fail_427.txt (IDENTICAL)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Compositions of implemented functions now evaluate numerically under "
    "evalf, matching the expected 16.0 behavior from the bug report. Limitations: (1) official "
    "verifier not exercised → resolved: N/A; (2) the separate fresh-chat agent launch with "
    "visible model picker could not be performed from this automation session (standing "
    "deviation, recorded); (3) no screenshot tooling in-session — terminal/file evidence only; "
    "(4) the 28 identical suite failures are pre-existing py3.9/no-harness-image environment "
    "artifacts present identically at base; (5) the StackOverflow link referenced by the bug "
    "report was not fetched — the in-statement reproduction sufficed.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-12096 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-12096", "d7c304511569", "Finished", "N/A", "20 m 14 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")