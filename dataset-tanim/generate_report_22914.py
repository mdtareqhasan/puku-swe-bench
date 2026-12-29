"""Generate the SWE-bench Verified report PDF for task sympy__sympy-22914 (position 489)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-489-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
SMALL = ParagraphStyle("Small", parent=BODY, fontSize=8.5, textColor=colors.HexColor("#555555"))


def kv_table(rows, widths=(52 * mm, 118 * mm)):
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
    canvas.drawString(20 * mm, 12 * mm, "Puku Editor Benchmarking — SWE-bench Verified — Tester: Khandaker Tanim Mahmud Hoque")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


story = []
story.append(Paragraph("Puku Editor Benchmarking Report", H1))
story.append(Paragraph("SWE-bench Verified — Individual Task Attempt Record", SUB))

story.append(Paragraph("A. Tester Information", H2))
story.append(kv_table([
    ["Tester", "Khandaker Tanim Mahmud Hoque"],
    ["Benchmark date", "2026-12-29 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 489"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-22914"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "c4e836cdf73fc6aa7bab6a86719a0f08861ffb1d (verified via git rev-parse HEAD and git cat-file -t in the fresh clone)"],
    ["Env setup commit", "fd40404e72921b9e52a5f9582246e4a6cd96c431"],
    ["Dataset version", "1.10"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (500 rows; instance_id-sorted order verified); position 489 = sympy__sympy-22914; problem_statement sha256 prefix 6d0642aa48ec (628 bytes) — matches the allocation record"],
    ["FAIL_TO_PASS", "1 test: test_PythonCodePrinter (sympy/printing/tests/test_pycode.py)"],
    ["PASS_TO_PASS", "17 official tests in sympy/printing/tests/test_pycode.py"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim, submitted unmodified):</b> &quot;PythonCodePrinter "
    "doesn't support Min and Max — We can't generate python code for the sympy function Min and Max. "
    "For example: <font face='Courier'>from sympy import symbols, Min, pycode; a, b = symbols('a b'); "
    "c = Min(a,b); print(pycode(c))</font> the output is: "
    "<font face='Courier'># Not supported in Python: # Min  Min(a, b)</font>. Similar to issue #16669, we should add "
    "following methods to PythonCodePrinter: "
    "<font face='Courier'>def _print_Min(self, expr): return \"min({})\".format(\", \".join(self._print(arg) "
    "for arg in expr.args))</font> and the corresponding <font face='Courier'>_print_Max</font>.&quot; "
    "The full verbatim text (628 bytes) was preserved in the dataset mirror and submitted to the agent "
    "unmodified — no hints, suggested solution or extra requirements were added.",
    BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-489/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "c4e836cdf73fc6aa7bab6a86719a0f08861ffb1d — `git rev-parse HEAD` matched, `git cat-file -t` reports `commit`, working tree clean at checkout (0 changes)"],
    ["Environment", "Python 3.9.25 venv (.venv), pytest 7.4.4, mpmath 1.1.0 (environment choices only, no source workaround); repo used in-place (imports as sympy 1.10.dev)."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-29T04:55:13Z"],
    ["End (UTC)", "2026-12-29T05:01:39Z"],
    ["Elapsed time", "6 m 26 s wall-clock span covering issue reproduction, root-cause tracing, the fix, local A/B verification, the wider regression runs and the official verifier run; clone/venv prep preceded the timer as a workspace step (prep started 2026-12-29T04:52:25Z); no interruption in this cycle."],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: one file, <font face='Courier'>sympy/printing/pycode.py</font> (+6/−0). Root cause: "
    "<font face='Courier'>PythonCodePrinter</font> had no <font face='Courier'>_print_Min</font> / "
    "<font face='Courier'>_print_Max</font> methods, so <font face='Courier'>CodePrinter._print_Function</font> "
    "fell through to the <font face='Courier'>_rewriteable_functions</font> table, which maps both "
    "<font face='Courier'>Min</font> and <font face='Courier'>Max</font> to "
    "<font face='Courier'>Piecewise</font>. A binary <font face='Courier'>Min(x, y)</font> therefore printed "
    "as the conditional expression <font face='Courier'>((x) if (x &lt;= y) else (y))</font>, and a "
    "three-argument <font face='Courier'>Max</font> as nested conditionals — verbose, and semantically "
    "wrong for <font face='Courier'>NaN</font>-carrying arguments. The fix adds the two methods named in "
    "the issue to <font face='Courier'>PythonCodePrinter</font>, each joining the printed arguments with "
    "<font face='Courier'>\", \"</font> inside <font face='Courier'>min(...)</font> / "
    "<font face='Courier'>max(...)</font>. Placement matters: the methods sit on "
    "<font face='Courier'>PythonCodePrinter</font> itself (not on "
    "<font face='Courier'>AbstractPythonCodePrinter</font>), so the overriding "
    "<font face='Courier'>NumPyPrinter._print_Min</font> / <font face='Courier'>_print_Max</font> "
    "(<font face='Courier'>numpy.amin((x,y), axis=0)</font>) and the "
    "<font face='Courier'>SymPyPrinter</font> subclass of "
    "<font face='Courier'>AbstractPythonCodePrinter</font> are both unaffected. "
    "<font face='Courier'>MpmathPrinter</font>, which subclasses "
    "<font face='Courier'>PythonCodePrinter</font>, inherits the new behaviour — verified below.",
    BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/pycode.py (+6/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-22914.diff (source-only, 1 file, md5 e5666f0fd89b551edfe360e78d3f1101)"],
    ["Workspace", "workspaces-tanim/task-489/repo (sandbox identifier: task-489)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Issue reproduced before touching source: baseline probing showed "
    "<font face='Courier'>PythonCodePrinter().doprint(Min(x, y))</font> emitting the conditional "
    "<font face='Courier'>((x) if (x &lt;= y) else (y))</font>, a three-argument "
    "<font face='Courier'>Max</font> emitting nested conditionals, and "
    "<font face='Courier'>pycode(Min(a, 3))</font> emitting "
    "<font face='Courier'>((3) if (a &gt;= 3) else (a))</font>. After the fix: "
    "<font face='Courier'>pycode(Min(x, y))</font> → <font face='Courier'>min(x, y)</font>, "
    "<font face='Courier'>pycode(Max(x, y, z))</font> → <font face='Courier'>max(x, y, z)</font>. "
    "Subclass behaviour re-checked on the fixed tree: "
    "<font face='Courier'>NumPyPrinter().doprint(Min(x, y))</font> still returns "
    "<font face='Courier'>numpy.amin((x,y), axis=0)</font>; "
    "<font face='Courier'>SymPyPrinter().doprint(Min(x, y))</font> still returns the conditional; "
    "<font face='Courier'>MpmathPrinter().doprint(Min(x, y))</font> returns "
    "<font face='Courier'>min(x, y)</font>. Default <font face='Courier'>lambdify</font> (which selects "
    "<font face='Courier'>PythonCodePrinter</font>) evaluates "
    "<font face='Courier'>lambdify((x,y,z), Min(x,y,z))(1,2,3) == 1</font> and "
    "<font face='Courier'>lambdify((x,y,z), Max(x,y,z))(1,2,3) == 3</font>, matching the existing "
    "<font face='Courier'>sympy/utilities/tests/test_lambdify.py::test_Min_Max</font> expectation.",
    BODY))
story.append(Paragraph(
    "Local A/B with the official test patch (pytest 7.4.4 on Python 3.9.25) over "
    "<font face='Courier'>sympy/printing/tests/test_pycode.py</font>: fixed tree 19 passed / 2 skipped / "
    "0 failed (process exit 0) vs base (source fix reverted via git stash, official test patch applied) "
    "1 failed (process exit 1), the single failure being "
    "<font face='Courier'>test_PythonCodePrinter</font> with "
    "<font face='Courier'>AssertionError: assert '((x) if (x &lt;= y) else (y))' == 'min(x, y)'</font> — "
    "exactly the FAIL_TO_PASS test. Wider regression on the fixed tree with the official test patch: "
    "<font face='Courier'>test_pycode.py</font> + <font face='Courier'>test_numpy.py</font> + "
    "<font face='Courier'>test_codeprinter.py</font> + "
    "<font face='Courier'>sympy/utilities/tests/test_lambdify.py</font> — 91 passed / 74 skipped / 0 failed "
    "(process exit 0). The saved patch is source-only (git diff --stat reports 1 file changed, 6 insertions, "
    "0 deletions).",
    BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku489, image swebench/sweb.eval.x86_64.sympy_1776_sympy-22914:latest)"],
    ["Verifier detail", "FAIL_TO_PASS: 1/1 success, 0 failure (test_PythonCodePrinter). PASS_TO_PASS: 17/17 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0, empty patches: 0. Official in-image run: 19 passed, 2 skipped, exit code 0."],
    ["Verifier evidence", "reports-tanim/evidence-22914/ (report.json, test_output.txt, run_instance.log, eval.sh, patch.diff, puku-agent.puku489.json, predictions.json, run.json, meta.json, problem_statement.txt, official-test-patch.diff, agent-patch-22914.diff)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced "
    "patch resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat "
    "Puku Agent launch with a visible model picker could not be performed from this automation session "
    "(standing deviation, recorded; solving was done by the in-session benchmarking agent); (2) the "
    "tester-supplied editor version (1.110.29) and model (Puku-ai 2.7 Auto) are recorded as supplied — "
    "displayed effort was not programmatically observable; (3) no screenshot tooling in-session, so visual "
    "evidence is absent and terminal/file evidence is used instead; (4) the local environment used Python "
    "3.9.25 with era-compatible pins, while the verdict itself comes from the official evaluation image, so "
    "the local and official runs are independent confirmations; (5) the base commit was verified in the "
    "fresh clone (`git rev-parse HEAD`, `git cat-file -t`) rather than through a GitHub API status call; "
    "(6) the verifier was driven with the local copy of the official dataset mirror, which carries identical "
    "instance fields; (7) the first local fixed-tree run of test_pycode.py was piped through `tail`, which "
    "obscured the test-process exit status and was recorded as inconclusive at that point — the exit status "
    "was subsequently captured directly (exit 0) in the wider fixed run and the base A/B run (exit 1), and "
    "the official in-image run reports exit code 0; (8) an earlier default-lambdify probe failed with "
    "<font face='Courier'>NameError</font> because the probe script imported only "
    "<font face='Courier'>Min</font> — a probe-script error, not a repository defect; it was re-run with "
    "both <font face='Courier'>Min</font> and <font face='Courier'>Max</font> imported and both evaluated "
    "correctly; (9) the verifier left the evaluation image cached in Docker (reported as an unremoved image, "
    "not a failure); (10) no interruption occurred in this cycle, so the recorded span is the actual "
    "solve+verify span; (11) no browser journeys were requested or evidenced in this cycle.",
    SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20 * mm, rightMargin=20 * mm,
                        topMargin=16 * mm, bottomMargin=18 * mm,
                        title="SWE-bench Verified — sympy__sympy-22914 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-22914", "c4e836cdf73f", "Finished", "resolved: true",
               "6 m 26 s", "1.110.29", "Puku-ai 2.7 Auto", "puku489",
               "test_PythonCodePrinter", "17/17"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
