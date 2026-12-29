"""Generate the SWE-bench Verified report PDF for task sympy__sympy-23534 (position 492)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-492-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 492"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-23534"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "832c24fec1046eaa544a4cab4c69e3af3e651759 (verified via git rev-parse HEAD and git cat-file -t in the fresh clone)"],
    ["Env setup commit", "9a6104eab0ea7ac191a09c24f3e2d79dcd66bda5"],
    ["Dataset version", "1.11"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (500 rows; raw order == instance_id-sorted order verified; 500 unique IDs); position 492 = sympy__sympy-23534; problem_statement sha256 prefix 400b9d6f7a87 (727 bytes) — matches the allocation record"],
    ["FAIL_TO_PASS", "1 test: test_symbols (sympy/core/tests/test_symbol.py)"],
    ["PASS_TO_PASS", "11 official tests in sympy/core/tests/test_symbol.py"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim, submitted unmodified):</b> &quot;Using symbols to create "
    "functions doesn't work if there is an extra layer of parentheses — Sympy version == 1.10.1. Using "
    "<font face='Courier'>symbols</font> to create symbol-like objects like instances of "
    "<font face='Courier'>Function</font> as shown in the documentation creates objects of class "
    "<font face='Courier'>Symbol</font> instead of <font face='Courier'>Function</font> if there is an "
    "extra layer of parentheses. The extra layer of parentheses are necessary to deconstruct the output as "
    "separate tuples. Running the code: "
    "<font face='Courier'>q, u = smp.symbols(('q:2', 'u:2'), cls=smp.Function); print(type(q[0]))</font>. "
    "Expected result: <font face='Courier'>&lt;class 'sympy.core.function.UndefinedFunction'&gt;</font>. "
    "Actual result: <font face='Courier'>&lt;class 'sympy.core.symbol.Symbol'&gt;</font>.&quot; "
    "The full verbatim text (727 bytes) was preserved in the dataset mirror and submitted to the agent "
    "unmodified — no hints, suggested solution or extra requirements were added.",
    BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-492/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "832c24fec1046eaa544a4cab4c69e3af3e651759 — `git rev-parse HEAD` matched, `git cat-file -t` reports `commit`, working tree clean at checkout (0 changes)"],
    ["Environment", "Python 3.9.25 venv (.venv), pytest 7.4.4, mpmath 1.1.0 (environment choices only, no source workaround); repo used in-place (imports as sympy 1.11.dev)."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-29T06:19:23Z"],
    ["End (UTC)", "2026-12-29T06:23:33Z"],
    ["Elapsed time", "4 m 10 s wall-clock span covering issue reproduction, root-cause tracing, the fix, local A/B verification, the wider regression runs and the official verifier run; clone/venv prep preceded the timer as a workspace step (prep started 2026-12-29T06:16:37Z); no interruption in this cycle."],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: one file, <font face='Courier'>sympy/core/symbol.py</font> (+4/−1). Root cause: "
    "<font face='Courier'>symbols()</font> has a keyword-only <font face='Courier'>cls=Symbol</font> "
    "parameter that is <b>not</b> part of <font face='Courier'>**args</font>. The sequence branch — taken "
    "whenever <font face='Courier'>names</font> is not a plain string, i.e. exactly the extra-parentheses "
    "case — recursed with <font face='Courier'>symbols(name, **args)</font>, dropping "
    "<font face='Courier'>cls</font> entirely. Every element of the sequence therefore fell back to the "
    "default <font face='Courier'>Symbol</font>, which is why <font face='Courier'>type(q[0])</font> "
    "returned <font face='Courier'>Symbol</font> while the string form "
    "<font face='Courier'>symbols('a:2', cls=Function)</font> worked correctly (there "
    "<font face='Courier'>cls</font> is still in scope in the same call). The fix forwards it: "
    "<font face='Courier'>symbols(name, cls=cls, **args)</font>. Because the recursion is per element, "
    "nested sequences are fixed at every depth. The string branch, the range/parenthesis parsing and the "
    "<font face='Courier'>type(names)(result)</font> container reconstruction are untouched.",
    BODY))
story.append(kv_table([
    ["Modified files", "sympy/core/symbol.py (+4/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-23534.diff (source-only, 1 file, md5 a40ecf7c1e27c195cf45dbdf0c4bcc79)"],
    ["Workspace", "workspaces-tanim/task-492/repo (sandbox identifier: task-492)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Issue reproduced before touching source: "
    "<font face='Courier'>q, u = smp.symbols(('q:2', 'u:2'), cls=smp.Function); type(q[0])</font> "
    "returned <font face='Courier'>&lt;class 'sympy.core.symbol.Symbol'&gt;</font> — the reported "
    "actual result — instead of "
    "<font face='Courier'>&lt;class 'sympy.core.function.UndefinedFunction'&gt;</font>. After the fix the "
    "verbatim reproduction returns <font face='Courier'>UndefinedFunction</font>, and the official assertion "
    "<font face='Courier'>type(symbols(('q:2', 'u:2'), cls=Function)[0][0]) == UndefinedFunction</font> "
    "holds, with the output structure preserved as "
    "<font face='Courier'>((q0, q1), (u0, u1))</font>. Unaffected behaviour re-checked: the string form "
    "<font face='Courier'>symbols('a:2', cls=Function)</font> → <font face='Courier'>(a0, a1)</font>; the "
    "default class is unchanged (<font face='Courier'>symbols(('t:2','v:2'))[0][0]</font> is still a "
    "<font face='Courier'>Symbol</font>); list input, single-element tuples, sets and nested tuples all "
    "yield <font face='Courier'>UndefinedFunction</font> with <font face='Courier'>cls=Function</font>; "
    "<font face='Courier'>seq=True</font> still works; and other keyword arguments keep propagating "
    "alongside <font face='Courier'>cls</font> — "
    "<font face='Courier'>symbols(('c:2','d:2'), cls=Function, real=True)</font> yields "
    "<font face='Courier'>UndefinedFunction</font> with <font face='Courier'>is_real True</font>, and "
    "<font face='Courier'>symbols(('e:2',), commutative=False)</font> yields "
    "<font face='Courier'>is_commutative False</font>.",
    BODY))
story.append(Paragraph(
    "Local A/B with the official test patch (pytest 7.4.4 on Python 3.9.25) over "
    "<font face='Courier'>sympy/core/tests/test_symbol.py</font>: fixed tree 13 passed / 0 failed (process "
    "exit 0) vs base (source fix reverted via git stash, official test patch applied) 1 failed / 12 passed "
    "(process exit 1), the single failure being <font face='Courier'>test_symbols</font> with "
    "<font face='Courier'>AssertionError: assert &lt;class 'sympy.core.symbol.Symbol'&gt; == "
    "UndefinedFunction</font> — exactly the FAIL_TO_PASS test. Wider regression on the fixed tree with the "
    "official test patch: full <font face='Courier'>sympy/core/tests/</font> — 1908 passed / 76 skipped / "
    "24 xfailed / 0 failed (process exit 0); extended run adding "
    "<font face='Courier'>sympy/utilities/tests/test_lambdify.py</font> + "
    "<font face='Courier'>sympy/printing/tests/test_pycode.py</font> + "
    "<font face='Courier'>sympy/printing/tests/test_str.py</font> — 2099 passed / 132 skipped / 24 xfailed "
    "/ 0 failed (process exit 0). With the official test patch reverted (source-only tree, as published) "
    "<font face='Courier'>sympy/core/tests/test_symbol.py</font> is 13 passed / 0 failed (process exit 0). "
    "The saved patch is source-only (git diff --stat reports 1 file changed, 4 insertions, 1 deletion) and "
    "was re-verified byte-identical to the working-tree diff after reverting the test patch.",
    BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku492, image swebench/sweb.eval.x86_64.sympy_1776_sympy-23534:latest)"],
    ["Verifier detail", "FAIL_TO_PASS: 1/1 success, 0 failure (test_symbols). PASS_TO_PASS: 11/11 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0, empty patches: 0. Official in-image run: 13 passed, exit code 0."],
    ["Verifier evidence", "reports-tanim/evidence-23534/ (report.json, test_output.txt, run_instance.log, eval.sh, patch.diff, puku-agent.puku492.json, predictions.json, run.json, meta.json, problem_statement.txt, official-test-patch.diff, agent-patch-23534.diff)"],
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
    "fresh clone (<font face='Courier'>git rev-parse HEAD</font>, "
    "<font face='Courier'>git cat-file -t</font>) rather than through a GitHub API status call; (6) the "
    "verifier was driven with the local copy of the official dataset mirror, which carries identical instance "
    "fields; (7) one extended regression invocation named a non-existent path "
    "(<font face='Courier'>sympy/simplify/tests/test_sympify.py</font>) and collected zero tests — it was "
    "re-run with valid paths and that second run (2099 passed / 132 skipped / 24 xfailed, exit 0) is the "
    "recorded result; the zero-test run is not counted as evidence; (8) the verifier left the evaluation "
    "image cached in Docker (reported as an unremoved image, not a failure); (9) no interruption occurred in "
    "this cycle, so the recorded span is the actual solve+verify span; (10) no browser journeys were "
    "requested or evidenced in this cycle.",
    SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20 * mm, rightMargin=20 * mm,
                        topMargin=16 * mm, bottomMargin=18 * mm,
                        title="SWE-bench Verified — sympy__sympy-23534 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-23534", "832c24fec104", "Finished", "resolved: true",
               "4 m 10 s", "1.110.29", "Puku-ai 2.7 Auto", "puku492",
               "test_symbols", "11/11"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
