"""Generate the SWE-bench Verified report PDF for task sympy__sympy-16766 (position 457)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-457-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 457"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-16766"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "b8fe457a02cc24b3470ff678d0099c350b7fef43 (verified via git rev-parse HEAD)"],
    ["Env setup commit", "70381f282f2d9d039da860e391fe51649df2779d"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl; problem_statement sha256 prefix c71bac3070c6 — matches the allocation record"],
    ["FAIL_TO_PASS", "test_PythonCodePrinter (sympy/printing/tests/test_pycode.py — the official test patch imports IndexedBase, creates p = IndexedBase(\"p\") and asserts prntr.doprint(p[0, 1]) == 'p[0, 1]')"],
    ["PASS_TO_PASS", "7 official tests in sympy/printing/tests/test_pycode.py (test_MpmathPrinter, test_NumPyPrinter, test_SciPyPrinter, test_pycode_reserved_words, test_printmethod, test_codegen_ast_nodes, test_issue_14283)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;PythonCodePrinter doesn't support Indexed — I use "
    "<font face='Courier'>lambdify()</font> to generate some functions and save the code for further use. But "
    "the generated code for <font face='Courier'>Indexed</font> operation has some warnings which can be "
    "confirmed by following code: <font face='Courier'>from sympy import *; p = IndexedBase(&quot;p&quot;); "
    "pycode(p[0])</font>. The output is <font face='Courier'># Not supported in Python: / # Indexed / "
    "p[0]</font>. We should add following method to <font face='Courier'>PythonCodePrinter</font>: "
    "<font face='Courier'>def _print_Indexed(self, expr): base, *index = expr.args; return "
    "&quot;{}[{}]&quot;.format(str(base), &quot;, &quot;.join([self._print(ind) for ind in index]))</font>&quot;. "
    "The complete verbatim text was preserved in the dataset mirror and submitted to the agent unmodified "
    "(no hints, no suggested solution beyond what the official problem statement itself contains).", BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-457/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "b8fe457a02cc24b3470ff678d0099c350b7fef43 — `git rev-parse HEAD` matched; working tree clean at checkout"],
    ["Environment", "Python 3.9 venv (.venv-test), pytest 7.4.4, hypothesis 6.82.0, py 1.11.0 shim (sympy 1.5 still calls py.test), era-compatible mpmath 1.1.0 (environment choices only, no source workaround); repo used in-place (imports as sympy 1.5.dev)"],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T07:45:34Z"],
    ["End (UTC)", "2026-12-27T07:56:31Z"],
    ["Elapsed time", "10 m 57 s (solve + local verification + official verifier span; clone/venv prep preceded the timer as a workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: <font face='Courier'>PythonCodePrinter._print_Indexed</font> was added to "
    "sympy/printing/pycode.py (+4/−0, 1 file). Before the change, an <font face='Courier'>Indexed</font> "
    "object had no printer method, so the generic <font face='Courier'>CodePrinter._print</font> fallback "
    "called <font face='Courier'>_print_not_supported</font>, which emitted a &quot;Not supported in "
    "Python: Indexed&quot; comment header above the string-form fallback — invalid-looking generated code "
    "for <font face='Courier'>lambdify</font> users. The new method unpacks "
    "<font face='Courier'>base, *index = expr.args</font> and returns "
    "<font face='Courier'>&quot;{}[{}]&quot;.format(str(base), &quot;, &quot;.join([self._print(ind) for ind "
    "in index]))</font>, so the base is rendered by name and each index goes through the printer (indices "
    "that are expressions, not just integers, are printed as code). Because "
    "<font face='Courier'>NumPyPrinter</font>, <font face='Courier'>SciPyPrinter</font> and "
    "<font face='Courier'>MpmathPrinter</font> all inherit from "
    "<font face='Courier'>PythonCodePrinter</font>, they gain the same support; the "
    "<font face='Courier'>IndexedBase</font> itself is printed via "
    "<font face='Courier'>str(base)</font>, which yields the bare name.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/pycode.py (+4/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-16766.diff (source-only, 1 file)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-16766-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Base failure reproduced before touching source: at the pristine base commit, "
    "<font face='Courier'>PythonCodePrinter().doprint(p[0])</font> returned "
    "<font face='Courier'>'  # Not supported in Python:\\n  # Indexed\\np[0]'</font> (and likewise for "
    "<font face='Courier'>p[0, 1]</font> and <font face='Courier'>p[x, y]</font>), and "
    "<font face='Courier'>pycode(p[0])</font> produced the same comment header. Local A/B with the official "
    "dataset test patch applied (pytest 7.4.4 on Python 3.9) on sympy/printing/tests/test_pycode.py: base "
    "side 8 passed / 1 failed (F2P test_PythonCodePrinter, AssertionError on the "
    "<font face='Courier'>p[0, 1]</font> assertion) vs fixed side 9 passed / 0 failed. Test-patch change "
    "reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B on the whole sympy/printing/tests package (fix vs stashed pristine source, official test "
    "patch applied on both sides): base 689 passed / 16 failed / 74 skipped / 8 expected-fail; fixed 690 "
    "passed / 15 failed / 74 skipped / 8 expected-fail. The delta is exactly the one F2P flip "
    "(test_PythonCodePrinter) and no other test changed state — the sorted failure lists of the two sides "
    "differ by that single line. The 15 remaining failures are all in test_mathml.py and are pre-existing at "
    "this base commit under this environment (identical on both sides).", BODY))
story.append(Paragraph(
    "Behavior controls verified directly on the fixed tree: "
    "<font face='Courier'>doprint(p[0])</font> → <font face='Courier'>'p[0]'</font>; "
    "<font face='Courier'>doprint(p[0, 1])</font> → <font face='Courier'>'p[0, 1]'</font>; "
    "<font face='Courier'>doprint(p[x, y])</font> → <font face='Courier'>'p[x, y]'</font>; "
    "<font face='Courier'>doprint(p[0] + 1)</font> → <font face='Courier'>'p[0] + 1'</font>; "
    "<font face='Courier'>doprint(2*sin(p[1]))</font> → <font face='Courier'>'2*math.sin(p[1])'</font>; "
    "a second base <font face='Courier'>IndexedBase('q')[x, 2]</font> → "
    "<font face='Courier'>'q[x, 2]'</font>; <font face='Courier'>pycode(p[0])</font> → "
    "<font face='Courier'>'p[0]'</font> with no comment header; "
    "<font face='Courier'>NumPyPrinter</font> and <font face='Courier'>MpmathPrinter</font> also return "
    "<font face='Courier'>'p[0, 1]'</font>.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku457, image swebench/sweb.eval.x86_64.sympy_1776_sympy-16766:latest)"],
    ["Verifier detail", "FAIL_TO_PASS test_PythonCodePrinter: success (1/1). PASS_TO_PASS: 7/7 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0. Official in-image run: 9 passed, test exit code 0."],
    ["Verifier evidence", "reports-tanim/evidence-16766/ (report.json, test_output.txt, run_instance.log, puku-agent.puku457.json, full_printing_base.txt, full_printing_fixed.txt)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced patch "
    "resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat Puku Agent "
    "launch with a visible model picker could not be performed from this automation session (standing "
    "deviation, recorded; solving was done by the in-session benchmarking agent); (2) the tester-supplied "
    "editor version (1.110.29) and model (Puku-ai 2.7 Auto) are recorded as supplied — displayed effort was "
    "not programmatically observable; (3) no screenshot tooling in-session, so visual evidence is absent and "
    "terminal/file evidence is used instead; (4) the original problem statement itself contains a suggested "
    "implementation — the agent received the statement verbatim as required by the protocol, so this task's "
    "difficulty profile differs from an unhinted task and the report does not claim otherwise; (5) the local "
    "environment used Python 3.9 with era-compatible pins, while the verdict itself comes from the official "
    "evaluation image, so the local and official runs are independent confirmations; (6) the 15 pre-existing "
    "test_mathml.py failures in the local regression run are unrelated to this change and were left untouched.",
    SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-16766 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-16766", "b8fe457a02cc", "Finished", "resolved: true", "10 m 57 s", "1.110.29", "Puku-ai 2.7 Auto"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
