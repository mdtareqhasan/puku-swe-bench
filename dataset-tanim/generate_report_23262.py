"""Generate the SWE-bench Verified report PDF for task sympy__sympy-23262 (position 490)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-490-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 490"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-23262"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "fdc707f73a65a429935c01532cd3970d3355eab6 (verified via git rev-parse HEAD and git cat-file -t in the fresh clone)"],
    ["Env setup commit", "9a6104eab0ea7ac191a09c24f3e2d79dcd66bda5"],
    ["Dataset version", "1.11"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (500 rows; raw order == instance_id-sorted order verified; 500 unique IDs); position 490 = sympy__sympy-23262; problem_statement sha256 prefix c0c0ac5aecba (1033 bytes) — matches the allocation record"],
    ["FAIL_TO_PASS", "1 test: test_issue_14941 (sympy/utilities/tests/test_lambdify.py)"],
    ["PASS_TO_PASS", "61 official tests in sympy/utilities/tests/test_lambdify.py"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim, submitted unmodified):</b> &quot;Python code printer not "
    "respecting tuple with one element — I'm trying to update my code to use SymPy 1.10 but ran into an "
    "issue with the Python code printer. MWE: "
    "<font face='Courier'>import inspect; from sympy import lambdify; "
    "inspect.getsource(lambdify([], tuple([1])))</font>. SymPy 1.9 and under outputs "
    "<font face='Courier'>'def _lambdifygenerated():\\n    return (1,)\\n'</font>. But SymPy 1.10 gives "
    "<font face='Courier'>'def _lambdifygenerated():\\n    return (1)\\n'</font>. Note the missing comma "
    "after <font face='Courier'>1</font> that causes an integer to be returned instead of a tuple. For "
    "tuples with two or more elements, the generated code is correct: "
    "<font face='Courier'>inspect.getsource(lambdify([], tuple([1, 2])))</font> outputs "
    "<font face='Courier'>'def _lambdifygenerated():\\n    return (1, 2)\\n'</font>. This result is "
    "expected. Not sure if this is a regression. As this breaks my program which assumes the return type "
    "to always be a tuple, could you suggest a workaround from the code generation side?&quot; "
    "The full verbatim text (1033 bytes) was preserved in the dataset mirror and submitted to the agent "
    "unmodified — no hints, suggested solution or extra requirements were added.",
    BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-490/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "fdc707f73a65a429935c01532cd3970d3355eab6 — `git rev-parse HEAD` matched, `git cat-file -t` reports `commit`, working tree clean at checkout (0 changes)"],
    ["Environment", "Python 3.9.25 venv (.venv), pytest 7.4.4, mpmath 1.1.0 (environment choices only, no source workaround); repo used in-place (imports as sympy 1.11.dev)."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-29T05:16:19Z"],
    ["End (UTC)", "2026-12-29T05:19:28Z"],
    ["Elapsed time", "3 m 09 s wall-clock span covering issue reproduction, root-cause tracing, the fix, local A/B verification, the wider regression runs and the official verifier run; clone/venv prep preceded the timer as a workspace step (prep started 2026-12-29T05:13:01Z); no interruption in this cycle."],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: one file, <font face='Courier'>sympy/utilities/lambdify.py</font> (+4/−0). Root cause: "
    "<font face='Courier'>lambdify</font> does not hand a plain Python tuple to the code printer — "
    "<font face='Courier'>_EvaluatorPrinter.doprint</font> passes the expression through "
    "<font face='Courier'>_recursive_to_string</font>, which rebuilds containers itself as "
    "<font face='Courier'>left + ', '.join(_recursive_to_string(doprint, e) for e in arg) + right</font>. "
    "For a one-element tuple that join yields no separator at all, so the output is "
    "<font face='Courier'>(1)</font> — Python reads the parentheses as grouping and the function returns "
    "the bare element instead of a tuple. This bypasses "
    "<font face='Courier'>StrPrinter._print_tuple</font>, which already emits the correct "
    "<font face='Courier'>(%s,)</font> form, which is why the printer itself was not at fault: "
    "<font face='Courier'>PythonCodePrinter().doprint(tuple([1]))</font> returned "
    "<font face='Courier'>(1,)</font> even at base. The fix adds an explicit one-element branch inside "
    "<font face='Courier'>_recursive_to_string</font> that emits "
    "<font face='Courier'>left + _recursive_to_string(doprint, arg[0]) + ',' + right</font>, so the "
    "trailing comma is produced at every nesting depth. Lists, empty tuples and multi-element tuples take "
    "the unchanged join path.",
    BODY))
story.append(kv_table([
    ["Modified files", "sympy/utilities/lambdify.py (+4/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-23262.diff (source-only, 1 file, md5 9660d369511efed4affd215b3aea4287)"],
    ["Workspace", "workspaces-tanim/task-490/repo (sandbox identifier: task-490)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Issue reproduced before touching source: "
    "<font face='Courier'>inspect.getsource(lambdify([], tuple([1])))</font> returned "
    "<font face='Courier'>'def _lambdifygenerated():\\n    return (1)\\n'</font> — the reported regression — "
    "while <font face='Courier'>tuple([1, 2])</font> returned the correct "
    "<font face='Courier'>return (1, 2)</font> and <font face='Courier'>tuple([])</font> returned "
    "<font face='Courier'>return ()</font>. After the fix every probed shape round-trips to a value equal "
    "to its input: <font face='Courier'>(1,)</font> → <font face='Courier'>return (1,)</font>, "
    "<font face='Courier'>(1, 2)</font> unchanged, <font face='Courier'>()</font> unchanged, "
    "<font face='Courier'>((1,),)</font> → <font face='Courier'>return ((1,),)</font>, "
    "<font face='Courier'>((1, 2),)</font> → <font face='Courier'>return ((1, 2),)</font>, "
    "<font face='Courier'>[(1,)]</font> → <font face='Courier'>return [(1,)]</font>, "
    "<font face='Courier'>[(1, 2)]</font> unchanged, <font face='Courier'>((1,), 2)</font> → "
    "<font face='Courier'>return ((1,), 2)</font>, plus symbol and list elements "
    "(<font face='Courier'>(x,)</font> → <font face='Courier'>return (x,)</font>, "
    "<font face='Courier'>([1],)</font> → <font face='Courier'>return ([1],)</font>). One probe of "
    "<font face='Courier'>(<font face='Courier'>'a'</font>,)</font> raised "
    "<font face='Courier'>NameError: name 'a' is not defined</font> — that is pre-existing "
    "<font face='Courier'>lambdify</font> behaviour for bare Python strings in an expression (a string is "
    "passed through verbatim as code), identical at base, and not part of this issue.",
    BODY))
story.append(Paragraph(
    "Local A/B with the official test patch (pytest 7.4.4 on Python 3.9.25) over "
    "<font face='Courier'>sympy/utilities/tests/test_lambdify.py</font>: fixed tree 63 passed / 54 skipped "
    "/ 0 failed (process exit 0) vs base (source fix reverted via git stash, official test patch applied) "
    "1 failed (process exit 1) on <font face='Courier'>test_issue_14941</font> with "
    "<font face='Courier'>assert 1 == (1,)</font> — exactly the FAIL_TO_PASS test. Wider regression on the "
    "fixed tree with the official test patch: <font face='Courier'>test_lambdify.py</font> + "
    "<font face='Courier'>test_pycode.py</font> + <font face='Courier'>test_numpy.py</font> + "
    "<font face='Courier'>test_codeprinter.py</font> + <font face='Courier'>test_str.py</font> — 201 passed "
    "/ 74 skipped / 0 failed (process exit 0). With the official test patch reverted (source-only tree, as "
    "published) <font face='Courier'>test_lambdify.py</font> + <font face='Courier'>test_pycode.py</font> + "
    "<font face='Courier'>test_str.py</font> gives 191 passed / 56 skipped / 0 failed (process exit 0). The "
    "saved patch is source-only (git diff --stat reports 1 file changed, 4 insertions, 0 deletions) and was "
    "re-verified byte-identical to the working-tree diff after reverting the test patch.",
    BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku490, image swebench/sweb.eval.x86_64.sympy_1776_sympy-23262:latest)"],
    ["Verifier detail", "FAIL_TO_PASS: 1/1 success, 0 failure (test_issue_14941). PASS_TO_PASS: 61/61 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0, empty patches: 0. Official in-image run: 63 passed, 54 skipped, exit code 0."],
    ["Verifier evidence", "reports-tanim/evidence-23262/ (report.json, test_output.txt, run_instance.log, eval.sh, patch.diff, puku-agent.puku490.json, predictions.json, run.json, meta.json, problem_statement.txt, official-test-patch.diff, agent-patch-23262.diff)"],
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
    "instance fields; (7) the <font face='Courier'>NameError</font> on a bare Python string element of a "
    "tuple is pre-existing lambdify behaviour, identical at base, and is not covered by this fix — the fix "
    "changes only the comma emission for one-element tuples; (8) the verifier left the evaluation image "
    "cached in Docker (reported as an unremoved image, not a failure); (9) no interruption occurred in this "
    "cycle, so the recorded span is the actual solve+verify span; (10) no browser journeys were requested "
    "or evidenced in this cycle.",
    SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20 * mm, rightMargin=20 * mm,
                        topMargin=16 * mm, bottomMargin=18 * mm,
                        title="SWE-bench Verified — sympy__sympy-23262 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-23262", "fdc707f73a65", "Finished", "resolved: true",
               "3 m 09 s", "1.110.29", "Puku-ai 2.7 Auto", "puku490",
               "test_issue_14941", "61/61"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
